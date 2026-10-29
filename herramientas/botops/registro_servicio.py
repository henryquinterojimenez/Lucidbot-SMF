"""Servicio local del registro de claves y su cliente (T-20261029-21, cliente: comun).

PRUEBA LOCAL, NO UNA INTEGRACIÓN REAL: solo abre un puerto en 127.0.0.1; no conoce ningún destino.

Para qué sirve: `RegistroClavesDisco` (errores_integracion.py) protege contra ediciones accidentales, pero no
contra quien pueda ESCRIBIR en su carpeta (§13.6). La separación real es que el agente no tenga permiso de
escritura sobre esa carpeta y que un proceso distinto sea su único dueño. Este módulo es ese proceso:

- `ServicioRegistro`: dueño de la carpeta. Expone SOLO operaciones de alto nivel (reservar, finalizar con token,
  conciliar con evidencia, consultar), nunca una escritura de archivos.
- `RegistroClavesRemoto`: cliente con la misma interfaz que `RegistroClaves` (sirve en `ejecutar(registro=...)`).
  El agente solo usa el cliente: no recibe la ruta de la carpeta y ninguna respuesta la incluye.

Canal: socket TCP SOLO en 127.0.0.1 (el cliente rechaza cualquier otro host). Un mensaje = 4 bytes (entero sin
signo, big endian) con el largo + un objeto JSON UTF-8, de como máximo `MAX_MENSAJE` bytes (un mensaje mayor se
rechaza sin leerlo). Una conexión = una petición. Validación estricta: JSON válido (sin NaN ni claves
repetidas), objeto con exactamente las claves esperadas, tipos exactos (un bool no es un int), textos acotados,
operación conocida. Cualquier incumplimiento se responde con error y se cierra la conexión; el servicio sigue.

Autenticación y roles. Al arrancar se generan DOS secretos aleatorios (256 bits) que valen solo para ese
arranque (un reinicio los invalida): `secreto_agente` (reservar, finalizar, consultar) y `secreto_operador`
(además, `conciliar` y `autorizar_clave_nueva`, que son decisiones humanas). El secreto no viaja: el servidor
manda un nonce por conexión y el cliente responde con HMAC-SHA256(secreto, nonce + petición canónica), que
además liga la firma a esa petición. El agente solo debe recibir el secreto de agente: con él, `conciliar` se
rechaza («permiso»), de modo que no puede liberar sus propias claves.

LÍMITE HONESTO. Si el servicio corre con el MISMO usuario de Windows que el agente, éste puede leer y escribir la
carpeta igualmente, y leer el secreto de la memoria o del entorno del proceso: esto NO lo separa. La separación
real exige ejecutar el servicio con OTRO usuario o como servicio del sistema, con ACL que nieguen la escritura
(y la lectura de los secretos) a la cuenta del agente. Pasos: docs/n8n-pruebas-local.md §13.7.

Arranque como proceso aparte (desde la carpeta `herramientas`):
    python -m botops.registro_servicio --carpeta RUTA --abandono-s 120 [--puerto N]
                                       [--archivo-agente F] [--archivo-operador F]
Imprime una línea JSON con el puerto (y los secretos, salvo que se indiquen los archivos, que se crean con
O_EXCL y modo 0600). El cliente lee `BOTOPS_REGISTRO_PUERTO` y `BOTOPS_REGISTRO_SECRETO` con `desde_entorno()`.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import math
import os
import secrets
import socket
import socketserver
import struct
import sys
import threading
import time
from typing import Callable, Optional

from .errores_integracion import (ABANDONO_MINIMO_S, ErrorIntegracion, Evento, Evidencia, GarantiaClave, Operacion,
                                  RegistroClavesDisco, Reserva, _evidencia)
from .redaccion import redactar

HOST = "127.0.0.1"
MAX_MENSAJE = 16 * 1024            # bytes por petición
MAX_RESPUESTA = 1024 * 1024        # lo máximo que el cliente acepta de vuelta
MAX_TEXTO = 2048                   # caracteres por texto de una petición
MAX_CONEXIONES = 64
ESPERA_E_S_S = 5.0                 # tiempo máximo por lectura/escritura del servidor: sin conexiones colgadas
TIMEOUT_CLIENTE_S = 15.0

# operación -> (rol mínimo, {clave de la petición: tipo}); «dict|None», «list|None», «str|None» admiten null.
_ESQUEMAS = {
    "reservar": ("agente", {"operacion": "dict"}),
    "finalizar": ("agente", {"clave": "str", "exito": "bool", "sin_efecto": "bool", "token": "str"}),
    "estado": ("agente", {"clave": "str"}),
    "identidad": ("agente", {"clave": "str"}),
    "conciliaciones": ("agente", {"clave": "str"}),
    "operacion": ("agente", {"evento": "list", "metodo": "str", "garantia_clave": "dict|None",
                             "rechazos_sin_efecto": "list"}),
    "conciliar": ("operador", {"clave": "str", "efecto_ocurrio": "bool", "evidencia": "dict",
                               "confirmar_reversion": "str|None"}),
    "autorizar_clave_nueva": ("operador", {"evento": "list", "clave_nueva": "str", "motivo": "str"}),
}
_CLAVES_OPERACION = {"metodo", "clave", "id_operacion", "evento", "garantia_clave", "excepciones_reintento",
                     "rechazos_sin_efecto"}


class _Protocolo(Exception):
    """Mensaje mal formado, demasiado grande, incompleto o no válido."""


def _canonico(obj) -> bytes:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _firma(secreto: str, nonce: str, peticion: dict) -> str:
    return hmac.new(secreto.encode("utf-8"), nonce.encode("ascii") + b"|" + _canonico(peticion),
                    hashlib.sha256).hexdigest()


def _enviar(sock: socket.socket, obj) -> None:
    cuerpo = _canonico(obj)
    sock.sendall(struct.pack(">I", len(cuerpo)) + cuerpo)


def _leer_exacto(sock: socket.socket, n: int) -> bytes:
    trozos, falta = [], n
    while falta:
        t = sock.recv(min(falta, 65536))
        if not t:
            raise _Protocolo("mensaje incompleto")
        trozos.append(t)
        falta -= len(t)
    return b"".join(trozos)


def _sin_constantes(c):
    raise ValueError(f"constante JSON no admitida: {c}")


def _sin_repetidas(pares):
    d = {}
    for k, v in pares:
        if k in d:
            raise ValueError("clave JSON repetida")
        d[k] = v
    return d


def _recibir(sock: socket.socket, maximo: int):
    """Lee un mensaje: valida el largo ANTES de leer el cuerpo y el JSON de forma estricta."""
    (largo,) = struct.unpack(">I", _leer_exacto(sock, 4))
    if largo == 0 or largo > maximo:
        raise _Protocolo("mensaje vacío o demasiado grande")
    cuerpo = _leer_exacto(sock, largo)
    try:
        return json.loads(cuerpo.decode("utf-8"), parse_constant=_sin_constantes, object_pairs_hook=_sin_repetidas)
    except (ValueError, RecursionError) as exc:
        raise _Protocolo("JSON no válido") from exc


# --- Validación estricta de la petición ---------------------------------------------------------------------

def _tipo_ok(v, tipo: str) -> bool:
    for t in tipo.split("|"):
        if t == "None" and v is None:
            return True
        if t == "str" and type(v) is str and 0 < len(v) <= MAX_TEXTO:
            return True
        if t == "bool" and type(v) is bool:
            return True
        if t == "dict" and type(v) is dict:
            return True
        if t == "list" and type(v) is list and len(v) <= 64:
            return True
    return False


def _validar_peticion(p) -> tuple:
    """(nombre de la operación, rol mínimo); ErrorIntegracion si la petición no cumple el esquema exacto."""
    if type(p) is not dict or type(p.get("op")) is not str or p["op"] not in _ESQUEMAS:
        raise ErrorIntegracion("operación desconocida")
    rol, esquema = _ESQUEMAS[p["op"]]
    if set(p) != set(esquema) | {"op"}:
        raise ErrorIntegracion("la petición debe llevar exactamente las claves de la operación")
    for k, tipo in esquema.items():
        if not _tipo_ok(p[k], tipo):
            raise ErrorIntegracion(f"campo inválido: {k}")
    return p["op"], rol


def _evento_de(lista) -> Evento:
    if type(lista) is not list or len(lista) != 3 or not all(type(x) is str and 0 < len(x) <= MAX_TEXTO
                                                              for x in lista):
        raise ErrorIntegracion("evento inválido")
    return Evento(*lista)


def _garantia_de(d) -> Optional[GarantiaClave]:
    if d is None:
        return None
    if type(d) is not dict or set(d) != {"cabecera", "fuente", "ventana_retencion_s"}:
        raise ErrorIntegracion("garantía inválida")
    v = d["ventana_retencion_s"]
    if type(d["cabecera"]) is not str or type(d["fuente"]) is not str or type(v) not in (int, float):
        raise ErrorIntegracion("garantía inválida")
    return GarantiaClave(d["cabecera"], d["fuente"], v)


def _rechazos_de(lista) -> frozenset:
    if type(lista) is not list or any(type(c) is not int for c in lista):
        raise ErrorIntegracion("rechazos_sin_efecto inválido")
    return frozenset(lista)


# --- Servidor -----------------------------------------------------------------------------------------------

class _Servidor(socketserver.ThreadingTCPServer):
    allow_reuse_address = False       # en Windows SO_REUSEADDR permitiría que otro proceso compartiera el puerto
    daemon_threads = True
    request_queue_size = 128

    def __init__(self, servicio, puerto):
        self.servicio = servicio
        super().__init__((HOST, puerto), _Manejador)


class _Manejador(socketserver.BaseRequestHandler):
    def handle(self):
        servicio = self.server.servicio
        sock = self.request
        sock.settimeout(ESPERA_E_S_S)
        if not servicio._cupo.acquire(blocking=False):
            self._error("ocupado", "demasiadas conexiones")
            return
        try:
            nonce = secrets.token_hex(16)
            _enviar(sock, {"nonce": nonce})
            marco = _recibir(sock, MAX_MENSAJE)
            if type(marco) is not dict or set(marco) != {"mac", "peticion"} or type(marco["mac"]) is not str \
                    or type(marco["peticion"]) is not dict:
                raise _Protocolo("marco inválido")
            rol = servicio._autenticar(nonce, marco["mac"], marco["peticion"])
            if rol is None:
                self._error("autenticacion", "autenticación fallida")
                return
            try:
                op, minimo = _validar_peticion(marco["peticion"])
                if minimo == "operador" and rol != "operador":
                    self._error("permiso", f"«{op}» exige el rol de operador")
                    return
                _enviar(sock, {"ok": True, "resultado": servicio._despachar(op, marco["peticion"])})
            except ErrorIntegracion as exc:
                self._error("ErrorIntegracion", redactar(str(exc))[:500])
        except _Protocolo as exc:
            self._error("protocolo", str(exc))
        except (OSError, TimeoutError):
            pass                                    # el cliente se fue o tardó demasiado: se cierra
        except Exception as exc:                     # noqa: BLE001 - nada interno (rutas, trazas) sale al cliente
            print(f"registro_servicio: error interno {type(exc).__name__}", file=sys.stderr, flush=True)
            self._error("interno", "error interno del servicio")
        finally:
            servicio._cupo.release()

    def _error(self, tipo: str, texto: str) -> None:
        try:
            _enviar(self.request, {"ok": False, "tipo": tipo, "error": texto})
        except OSError:
            pass


class ServicioRegistro:
    """Dueño de la carpeta del registro. `iniciar()` lo sirve en un hilo (para pruebas); `servir()` bloquea."""

    def __init__(self, carpeta, abandono_s: float, *, puerto: int = 0, secreto_agente: Optional[str] = None,
                 secreto_operador: Optional[str] = None, ahora: Callable[[], float] = time.time,
                 abandono_minimo_s: float = ABANDONO_MINIMO_S):
        if isinstance(puerto, bool) or not isinstance(puerto, int) or not 0 <= puerto <= 65535:
            raise ErrorIntegracion("puerto inválido")
        self._registro = RegistroClavesDisco(carpeta, abandono_s=abandono_s, ahora=ahora,
                                             abandono_minimo_s=abandono_minimo_s)
        self.secreto_agente = secreto_agente or secrets.token_hex(32)
        self.secreto_operador = secreto_operador or secrets.token_hex(32)
        if self.secreto_agente == self.secreto_operador:
            raise ErrorIntegracion("los secretos de agente y de operador deben ser distintos")
        self._cupo = threading.BoundedSemaphore(MAX_CONEXIONES)
        self._servidor = _Servidor(self, puerto)
        self._hilo: Optional[threading.Thread] = None

    @property
    def puerto(self) -> int:
        return self._servidor.server_address[1]

    def iniciar(self) -> "ServicioRegistro":
        self._hilo = threading.Thread(target=self._servidor.serve_forever, kwargs={"poll_interval": 0.1},
                                      daemon=True)
        self._hilo.start()
        return self

    def servir(self) -> None:
        self._servidor.serve_forever(poll_interval=0.1)

    def detener(self) -> None:
        if self._hilo is not None:          # shutdown() bloquea si serve_forever no está en marcha
            self._servidor.shutdown()
            self._hilo.join(5)
        self._servidor.server_close()

    def _autenticar(self, nonce: str, mac: str, peticion: dict) -> Optional[str]:
        """Rol del secreto con que se firmó la petición, o None. Se calculan siempre ambos (sin atajos)."""
        try:
            ok_op = hmac.compare_digest(mac, _firma(self.secreto_operador, nonce, peticion))
            ok_ag = hmac.compare_digest(mac, _firma(self.secreto_agente, nonce, peticion))
        except (TypeError, ValueError):
            return None
        return "operador" if ok_op else ("agente" if ok_ag else None)

    # -- operaciones (la validación de forma ya pasó; aquí la semántica la impone el registro) --
    def _operacion_valida(self, d: dict) -> Operacion:
        if set(d) != _CLAVES_OPERACION:
            raise ErrorIntegracion("la operación debe llevar exactamente sus campos")
        if type(d["metodo"]) is not str or type(d["clave"]) is not str or d["evento"] is None:
            raise ErrorIntegracion("el servicio exige un evento (cliente, acción, id_evento) en la operación")
        evento = _evento_de(d["evento"])
        exc = d["excepciones_reintento"]
        if type(exc) is not dict or any(type(k) is not str or not k.isdigit() or type(v) is not str
                                        for k, v in exc.items()):
            raise ErrorIntegracion("excepciones_reintento inválido")
        ident = d["id_operacion"]
        if ident is not None and (type(ident) is not str or not ident.strip() or len(ident) > MAX_TEXTO):
            raise ErrorIntegracion("id_operacion inválido")
        garantia, rechazos = _garantia_de(d["garantia_clave"]), _rechazos_de(d["rechazos_sin_efecto"])
        op = Operacion(d["metodo"], garantia_clave=garantia, excepciones_reintento={int(k): v for k, v in exc.items()},
                       evento=evento, id_operacion=ident, rechazos_sin_efecto=rechazos)
        vigente = self._registro.operacion(evento, d["metodo"], garantia, rechazos)   # la clave vigente MANDA
        if d["clave"] != vigente.clave:
            raise ErrorIntegracion("esa clave no es la vigente para el evento: se rechaza")
        object.__setattr__(op, "clave", vigente.clave)
        return op

    def _despachar(self, op: str, p: dict):
        reg = self._registro
        if op == "reservar":
            r = reg.reservar(self._operacion_valida(p["operacion"]))
            return {"valor": str.__str__(r), "token": r.token, "detalle": redactar(r.detalle or "")}
        if op == "finalizar":
            reg.finalizar(p["clave"], p["exito"], p["sin_efecto"], p["token"])
            return None
        if op == "estado":
            return reg.estado(p["clave"])
        if op == "identidad":
            ident = reg.identidad(p["clave"])
            if ident is None:
                return None
            ev, ident_op = ident
            return {"evento": None if ev is None else [ev.cliente, ev.accion, ev.id_evento],
                    "id_operacion": ident_op}
        if op == "conciliaciones":
            return reg.conciliaciones(p["clave"])
        if op == "operacion":
            o = reg.operacion(_evento_de(p["evento"]), p["metodo"], _garantia_de(p["garantia_clave"]),
                              _rechazos_de(p["rechazos_sin_efecto"]))
            return {"clave": o.clave, "id_operacion": o.id_operacion}
        if op == "conciliar":
            ev = p["evidencia"]
            if set(ev) != {"donde", "quien", "cuando"} or not all(type(v) is str for v in ev.values()):
                raise ErrorIntegracion("evidencia inválida")
            reg.conciliar(p["clave"], efecto_ocurrio=p["efecto_ocurrio"], evidencia=Evidencia(**ev),
                          confirmar_reversion=p["confirmar_reversion"])
            return None
        if op == "autorizar_clave_nueva":
            reg.autorizar_clave_nueva(_evento_de(p["evento"]), p["clave_nueva"], p["motivo"])
            return None
        raise ErrorIntegracion("operación desconocida")          # inalcanzable: ya se validó


# --- Cliente ------------------------------------------------------------------------------------------------

class RegistroClavesRemoto:
    """Misma interfaz que `RegistroClaves`, contra el servicio. NO conoce la carpeta (nunca la recibe) y falla
    CERRADO: si el servicio no responde, el mensaje no es válido o la firma no coincide, lanza ErrorIntegracion
    y `ejecutar` no envía nada (en `reservar`) o deja la clave por verificar (en `finalizar`)."""

    def __init__(self, puerto: int, secreto: str, host: str = HOST, timeout_s: float = TIMEOUT_CLIENTE_S):
        if host != HOST:
            raise ErrorIntegracion("el registro remoto solo admite 127.0.0.1 (nada sale de este equipo)")
        if isinstance(puerto, bool) or not isinstance(puerto, int) or not 1 <= puerto <= 65535:
            raise ErrorIntegracion("puerto inválido")
        if not isinstance(secreto, str) or len(secreto) < 32:
            raise ErrorIntegracion("secreto inválido (32+ caracteres)")
        if isinstance(timeout_s, bool) or not isinstance(timeout_s, (int, float)) \
                or not 0 < timeout_s < math.inf:
            raise ErrorIntegracion("timeout_s debe ser un número finito > 0")
        self._puerto, self._secreto, self._timeout_s = puerto, secreto, float(timeout_s)

    @classmethod
    def desde_entorno(cls, prefijo: str = "BOTOPS_REGISTRO") -> "RegistroClavesRemoto":
        """Lee `<prefijo>_PUERTO` y `<prefijo>_SECRETO` del entorno (el secreto no va en la línea de comandos)."""
        try:
            return cls(int(os.environ[prefijo + "_PUERTO"]), os.environ[prefijo + "_SECRETO"])
        except (KeyError, ValueError) as exc:
            raise ErrorIntegracion(f"faltan o no son válidas {prefijo}_PUERTO y {prefijo}_SECRETO") from exc

    def __repr__(self) -> str:                   # nunca el secreto
        return f"RegistroClavesRemoto(puerto={self._puerto})"

    def _llamar(self, peticion: dict):
        try:
            if len(_canonico(peticion)) > MAX_MENSAJE - 200:
                raise ErrorIntegracion("la petición es demasiado grande")
            with socket.create_connection((HOST, self._puerto), timeout=self._timeout_s) as sock:
                sock.settimeout(self._timeout_s)
                saludo = _recibir(sock, MAX_MENSAJE)
                if type(saludo) is not dict or set(saludo) != {"nonce"} or type(saludo["nonce"]) is not str:
                    raise _Protocolo("saludo inválido")
                _enviar(sock, {"mac": _firma(self._secreto, saludo["nonce"], peticion), "peticion": peticion})
                resp = _recibir(sock, MAX_RESPUESTA)
        except ErrorIntegracion:
            raise
        except (OSError, _Protocolo, struct.error) as exc:
            raise ErrorIntegracion("el servicio del registro no está disponible o respondió mal: no se envía "
                                   f"nada ({type(exc).__name__})") from None
        if type(resp) is not dict or type(resp.get("ok")) is not bool:
            raise ErrorIntegracion("respuesta inválida del servicio del registro: no se envía nada")
        if not resp["ok"]:
            raise ErrorIntegracion(f"{resp.get('tipo', 'error')}: {str(resp.get('error', ''))[:500]}")
        return resp.get("resultado")

    # -- la interfaz de RegistroClaves --
    @staticmethod
    def _serializar(operacion: Operacion) -> dict:
        if not isinstance(operacion, Operacion):
            raise ErrorIntegracion("operacion inválida")
        g = operacion.garantia_clave
        e = operacion.evento
        return {"metodo": operacion.metodo, "clave": operacion.clave, "id_operacion": operacion.id_operacion,
                "evento": None if e is None else [e.cliente, e.accion, e.id_evento],
                "garantia_clave": None if g is None else {"cabecera": g.cabecera, "fuente": g.fuente,
                                                          "ventana_retencion_s": g.ventana_retencion_s},
                "excepciones_reintento": {str(k): v for k, v in dict(operacion.excepciones_reintento).items()},
                "rechazos_sin_efecto": sorted(operacion.rechazos_sin_efecto)}

    def reservar(self, operacion: Operacion) -> Reserva:
        r = self._llamar({"op": "reservar", "operacion": self._serializar(operacion)})
        if type(r) is not dict or r.get("valor") not in ("reservada", "pendiente", "completada") \
                or not (r.get("token") is None or type(r["token"]) is str):
            raise ErrorIntegracion("respuesta inválida a reservar: no se envía nada")
        if (r["valor"] == "reservada") != (r["token"] is not None):
            raise ErrorIntegracion("respuesta incoherente a reservar: no se envía nada")
        return Reserva(r["valor"], r["token"], str(r.get("detalle") or ""))

    def finalizar(self, clave: str, exito: bool, sin_efecto: bool, token) -> None:
        if not isinstance(exito, bool) or not isinstance(sin_efecto, bool) or (exito and sin_efecto):
            raise ErrorIntegracion("finalizar exige exito y sin_efecto booleanos y no simultáneos")
        if not isinstance(token, str) or not token:
            raise ErrorIntegracion("finalizar exige el token de la reserva que devolvió `reservar`")
        self._llamar({"op": "finalizar", "clave": clave, "exito": exito, "sin_efecto": sin_efecto, "token": token})

    def estado(self, clave: str) -> str:
        r = self._llamar({"op": "estado", "clave": clave})
        if r not in ("libre", "en_vuelo", "verificar", "completada"):
            raise ErrorIntegracion("respuesta inválida a estado")
        return r

    def completada(self, clave: str) -> bool:
        return self.estado(clave) == "completada"

    def por_verificar(self, clave: str) -> bool:
        return self.estado(clave) in ("en_vuelo", "verificar")

    def identidad(self, clave: str):
        r = self._llamar({"op": "identidad", "clave": clave})
        if r is None:
            return None
        if type(r) is not dict or type(r.get("id_operacion")) is not str:
            raise ErrorIntegracion("respuesta inválida a identidad")
        return (None if r.get("evento") is None else Evento(*r["evento"]), r["id_operacion"])

    def conciliaciones(self, clave: str) -> list:
        r = self._llamar({"op": "conciliaciones", "clave": clave})
        if type(r) is not list:
            raise ErrorIntegracion("respuesta inválida a conciliaciones")
        return r

    def operacion(self, evento: Evento, metodo: str, garantia_clave: Optional[GarantiaClave] = None,
                  rechazos_sin_efecto=()) -> Operacion:
        op = Operacion(metodo, evento=evento, garantia_clave=garantia_clave, rechazos_sin_efecto=rechazos_sin_efecto)
        r = self._llamar({"op": "operacion", "evento": [evento.cliente, evento.accion, evento.id_evento],
                          "metodo": metodo, "garantia_clave": self._serializar(op)["garantia_clave"],
                          "rechazos_sin_efecto": sorted(op.rechazos_sin_efecto)})
        if type(r) is not dict or type(r.get("clave")) is not str or type(r.get("id_operacion")) is not str:
            raise ErrorIntegracion("respuesta inválida a operacion")
        if r["clave"] != op.clave:
            object.__setattr__(op, "clave", r["clave"])
            object.__setattr__(op, "id_operacion", r["id_operacion"])
        return op

    def conciliar(self, clave: str, efecto_ocurrio=None, evidencia=None, *, ocurrio=None,
                  confirmar_reversion: Optional[str] = None) -> None:
        """Requiere el secreto de OPERADOR: con el de agente el servicio responde «permiso»."""
        if efecto_ocurrio is not None and ocurrio is not None:
            raise TypeError("indica efecto_ocurrio u ocurrio, no ambos")
        valor = efecto_ocurrio if efecto_ocurrio is not None else ocurrio
        if valor is None:
            raise TypeError("conciliar exige efecto_ocurrio (ocurrio)")
        if valor is not True and valor is not False:
            raise ErrorIntegracion("conciliar exige indicar si el efecto ocurrió: True (confirmado) o False "
                                   "(no ocurrido)")
        prueba = _evidencia(evidencia)
        self._llamar({"op": "conciliar", "clave": clave, "efecto_ocurrio": valor,
                      "evidencia": {"donde": prueba.donde, "quien": prueba.quien, "cuando": prueba.cuando},
                      "confirmar_reversion": confirmar_reversion})

    def autorizar_clave_nueva(self, evento: Evento, clave_nueva: str, motivo: str) -> None:
        if not isinstance(evento, Evento):
            raise ErrorIntegracion("evento inválido")
        self._llamar({"op": "autorizar_clave_nueva", "evento": [evento.cliente, evento.accion, evento.id_evento],
                      "clave_nueva": clave_nueva, "motivo": motivo})


# --- Arranque como proceso aparte ---------------------------------------------------------------------------

def _escribir_secreto(ruta: str, secreto: str) -> None:
    fd = os.open(ruta, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o600)
    try:
        os.write(fd, secreto.encode("ascii"))
    finally:
        os.close(fd)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="registro_servicio", description=__doc__.split("\n")[0])
    ap.add_argument("--carpeta", required=True, help="carpeta del registro (el servicio es su único dueño)")
    ap.add_argument("--abandono-s", type=float, required=True)
    ap.add_argument("--abandono-minimo-s", type=float, default=ABANDONO_MINIMO_S)
    ap.add_argument("--puerto", type=int, default=0, help="0 = el sistema elige uno libre")
    ap.add_argument("--archivo-agente", help="escribe aquí el secreto de agente (se crea; falla si existe)")
    ap.add_argument("--archivo-operador", help="escribe aquí el secreto de operador (se crea; falla si existe)")
    a = ap.parse_args(argv)
    try:
        servicio = ServicioRegistro(a.carpeta, a.abandono_s, puerto=a.puerto, abandono_minimo_s=a.abandono_minimo_s)
        salida = {"puerto": servicio.puerto}
        for ruta, secreto, nombre in ((a.archivo_agente, servicio.secreto_agente, "secreto_agente"),
                                      (a.archivo_operador, servicio.secreto_operador, "secreto_operador")):
            if ruta:
                _escribir_secreto(ruta, secreto)
            else:
                salida[nombre] = secreto
    except (ErrorIntegracion, OSError) as exc:
        print(f"registro_servicio: no arrancó: {type(exc).__name__}", file=sys.stderr, flush=True)
        return 2
    print(json.dumps(salida), flush=True)
    try:
        servicio.servir()
    except KeyboardInterrupt:
        pass
    finally:
        servicio._servidor.server_close()
    return 0


if __name__ == "__main__":      # pragma: no cover - python -m botops.registro_servicio
    sys.exit(main())
