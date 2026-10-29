"""Clasificación de errores de integración y decisión de reintento (T-20261029-09 y -13, cliente: comun).

PRUEBA LOCAL, NO UNA INTEGRACIÓN REAL: no abre conexiones ni conoce ningún destino. Es la lógica pura que
una integración futura aplicaría antes de repetir una solicitud; el envío real lo inyecta quien la use.

Por qué existe: en n8n 2.45.5 local, `retryOnFail` con `maxTries` 3 reintentó también un 404 (3 solicitudes,
docs/n8n-pruebas-local.md §12). Eso demuestra el mecanismo, no que sea apropiado para producción. Aquí se
decide ANTES de reintentar según el tipo de error y si la operación es idempotente.

Clases
- TRANSITORIO: conexión rechazada (ConnectionRefusedError) y fallo de DNS (socket.gaierror), errores
  claramente previos al envío; y 408, 425, 429, 500, 502, 503, 504 SOLO en operaciones idempotentes. Admite
  reintentos limitados (máximo de intentos, espera exponencial con tope, Retry-After con su propio tope).
  Criterio único (T-20261029-15): un 408, 425, 429 o 5xx NO demuestra que el destino no aplicó nada, así que
  en una operación NO idempotente (sin GarantiaClave) son INCIERTOS -> «verificar», nunca reintento
  automático. Un 429 con Retry-After en un POST sin garantía tampoco se reintenta solo.
- PERMANENTE: 400, 401, 403, 404, 405, 409, 410, 413, 415, 422 y cualquier otro 4xx (y 3xx). Sin reintento
  automático, salvo códigos declarados por la operación en `excepciones_reintento` con su motivo. Esa
  excepción solo se admite en operaciones idempotentes (GET, o con GarantiaClave): en una operación no
  idempotente se RECHAZA al declararla (ErrorIntegracion) y, si aun así llegara, `decidir` la ignora con
  aviso. Con garantía, el reintento sigue sujeto a la ventana de retención.
- urllib: un `urllib.error.HTTPError` es una respuesta HTTP completa: se clasifica por `e.code` y su
  Retry-After, igual que un Resultado(estado=...). Un `URLError` se desenvuelve (`reason`): rechazada o DNS
  = TRANSITORIO seguro; timeout o reinicio = INCIERTO. Certificado SSL inválido (falla en el apretón TLS,
  antes de enviar la solicitud) es PERMANENTE.
- INCIERTO: tiempo agotado, conexión reiniciada o cortada (ConnectionResetError, incluido
  http.client.RemoteDisconnected: no se sabe si ocurrió antes o después de aplicar el efecto), otros 5xx,
  5xx en no idempotentes y CUALQUIER otra excepción durante el envío (p. ej. un `ValueError`).
  Idempotente (GET, HEAD, OPTIONS, o con clave Y una `GarantiaClave` declarada): se reintenta con la MISMA
  clave y con tope. No idempotente: «verificar» (conciliar antes de repetir). PUT, PATCH y DELETE se tratan
  como no idempotentes por prudencia (en teoría PUT y DELETE lo son, pero no se supone del destino).
- Retry-After mayor que el tope (`retry_after_tope_s`): no se adelanta el reintento; la decisión es
  «no_reintentar» con `espera_s` igual a lo pedido, para que lo decida quien orquesta.

Dos fases, no deducidas por el tipo de excepción (T-20261029-13)
1. VALIDACIÓN, antes de enviar: la pasa quien llama con `ejecutar(..., validar=...)` (ver
   `validar_solicitud_http`). Cualquier excepción ahí es PERMANENTE («solicitud_invalida») y no se envía ni
   se toca el registro de claves.
2. ENVÍO: desde que se invoca `enviar`, toda excepción que no sea una respuesta HTTP completa (con código) ni
   un error claramente previo al envío (conexión rechazada, DNS, certificado) es INCIERTA. Un `ValueError`
   (p. ej. `json.loads` que falla tras un 200) ya NO se toma por «solicitud inválida»: el efecto pudo ocurrir
   (se reprodujo con 2 efectos). Un `enviar` que devuelve algo que no es un Resultado también es INCIERTO.
   Lo desconocido es incierto.

Clave local NO es garantía del proveedor
- La clave local (`clave_idempotencia` + `RegistroClaves`) solo evita que NOSOTROS reenviemos: no hace nada
  en el destino. Solo protege allí si el receptor la aplica de verdad (p. ej. una cabecera Idempotency-Key
  documentada por ese proveedor, con ventana de retención conocida).
- Por eso un POST con clave NO se reintenta tras un resultado incierto salvo que la integración declare una
  `GarantiaClave` (cabecera, fuente documental, ventana de retención en segundos). No se supone ni se
  hereda: es una declaración explícita por integración. Sin ella, el POST incierto queda en «verificar»
  aunque lleve clave. Con ella, TODO reintento tras un posible efecto (incierto o 5xx, también con
  Retry-After) debe caer dentro de la ventana declarada, contada desde el primer envío; si no cabe, «verificar».

Reintento manual (`RegistroClaves` + `ejecutar(..., registro=...)`, solo operaciones con efecto)
- Con registro, una operación con efecto EXIGE `evento` (sin él no se puede detectar el mismo evento con otra
  clave); si no, ErrorIntegracion y no se envía.
- La clave se marca «en vuelo» ANTES de enviar (comprobar y marcar es atómico: `reservar`, bajo bloqueo entre
  hilos y, con `RegistroClavesDisco`, entre procesos) y `finalizar` (solo con el token único de esa reserva,
  sobre una clave en vuelo) solo la libera si TODO lo observado demuestra que no hubo efecto: conexión
  rechazada, DNS, certificado, o un 4xx de {400, 401, 403, 404, 405, 413, 415, 422} que la integración declaró
  en `Operacion.rechazos_sin_efecto`. 409, 410, 412, 429, otros 4xx y 5xx no liberan (pudieron responderse tras
  aplicar algo): el informe queda en «verificar». Un fallo del propio proceso a mitad deja la clave pendiente.
- Una clave «por verificar» no se reenvía hasta `conciliar(clave, efecto_ocurrio=True|False, evidencia=...)`,
  la ÚNICA salida de ese estado (`finalizar` ya no puede liberarla: T-20261029-17). El booleano es obligatorio
  y estricto y la `Evidencia` (dónde se comprobó, quién y cuándo) es obligatoria y queda registrada. Con True
  queda completada; con False se libera conservando su identidad (un reintento, con la misma clave).
- `RegistroClavesDisco(carpeta, abandono_s)`: mismo contrato, persistente y coordinado entre procesos del mismo
  equipo. Una reserva en vuelo más antigua que `abandono_s` (proceso muerto) pasa a «verificar», nunca a libre.
  Archivos incoherentes o con historial que no coincide con el estado: «verificar» (T-20261029-19, §13.6).
  Historial con transiciones inválidas o que no coincide con su ancla aparte, y `c-` ilegible: «verificar»;
  solo `conciliar` reconstruye, de forma acumulativa, y `conciliar(False)` sobre una clave que estuvo completada
  exige `confirmar_reversion` (T-20261029-21, §13.7). Para que el agente no pueda escribir el registro: el
  servicio de `registro_servicio.py` (§13.7.2).
- El reintento manual tras «no ocurrido» usa la MISMA clave e id de operación (el registro los fija la
  primera vez). Reenviar el mismo evento (cliente + acción + id_evento, ver `Evento`) con otra clave se
  rechaza con ErrorIntegracion, salvo `autorizar_clave_nueva` con motivo escrito, y solo si la clave anterior
  ya fue conciliada sin efecto. La clave autorizada pasa a ser la ÚNICA aceptable para ese evento y se
  obtiene con `RegistroClaves.operacion(evento, metodo)`.

Vocabulario alineado con herramientas/botops/supervisor.py (avisos):
- decisión «verificar»            <-> estado de aviso «verificar» (resultado incierto; lo concilia una persona).
- TRANSITORIO / «reintentar»      <-> EnvioNoRealizado (el mensaje no salió; se reintenta con tope).
- PERMANENTE / «no_reintentar»    <-> EnvioRequiereCorreccion («requiere_correccion»).
Este módulo no importa el supervisor ni cambia su comportamiento.
"""
from __future__ import annotations

import contextlib
import copy
import enum
import hashlib
import http.client
import json
import math
import os
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
import uuid
from dataclasses import dataclass, field
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone
from typing import Callable, Mapping, Optional

from .redaccion import redactar

try:                      # bloqueo de archivo portable: Windows (msvcrt) o POSIX (fcntl)
    import msvcrt as _msvcrt
    _fcntl = None
except ImportError:       # pragma: no cover - según la plataforma
    _msvcrt = None
    import fcntl as _fcntl

# --- Vocabulario -------------------------------------------------------------------------------------------

class Clase(str, enum.Enum):
    EXITO = "exito"
    TRANSITORIO = "transitorio"
    PERMANENTE = "permanente"
    INCIERTO = "incierto"


ACCIONES = ("reintentar", "no_reintentar", "verificar", "exito")

# Errores sin código de estado. «Antes de enviar» = la solicitud no llegó al destino.
ERRORES_ANTES_DE_ENVIAR = ("conexion_rechazada", "fallo_dns")
# Momento desconocido: un reinicio o corte pudo ocurrir antes o después de aplicar el efecto.
ERRORES_TRAS_ENVIAR = ("timeout_tras_enviar", "conexion_reiniciada", "corte_en_respuesta", "error_desconocido")
# No se puede enviar tal como está: repetirlo no lo arregla. «solicitud_invalida» solo sale de la fase de
# validación previa (nunca de una excepción durante el envío); «certificado_invalido» falla antes de enviar.
ERRORES_PERMANENTES = ("solicitud_invalida", "certificado_invalido")
ERRORES_DE_RED = ERRORES_ANTES_DE_ENVIAR + ERRORES_TRAS_ENVIAR + ERRORES_PERMANENTES

# 408, 425, 429 y 5xx: transitorios SOLO si la operación es idempotente; en una no idempotente no demuestran
# que el destino no aplicó nada (mismo criterio que `_sin_efecto`), así que son INCIERTOS.
ESTADOS_TRANSITORIOS_SEGUROS = frozenset({408, 425, 429})
ESTADOS_TRANSITORIOS_DUDOSOS = frozenset({500, 502, 503, 504})
ESTADOS_PERMANENTES = frozenset({400, 401, 403, 404, 405, 409, 410, 413, 415, 422})
# Como mucho estos 4xx pueden declararse «sin efecto» (por integración, con su documentación). 409, 410, 412,
# 429 y el resto NO: pueden responderse después de aplicar algo.
ESTADOS_SIN_EFECTO_DECLARABLES = frozenset({400, 401, 403, 404, 405, 413, 415, 422})
METODOS_IDEMPOTENTES = frozenset({"GET", "HEAD", "OPTIONS"})
METODOS = METODOS_IDEMPOTENTES | {"POST", "PUT", "PATCH", "DELETE"}


class ErrorIntegracion(ValueError):
    """Entrada inválida (resultado, operación, intento o política) o identidad de operación incoherente."""


# --- Entradas ----------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Resultado:
    """Lo observado tras un intento: o un código de estado HTTP, o un error de red, no ambos."""
    estado: Optional[int] = None
    error: Optional[str] = None
    retry_after_s: Optional[float] = None  # ya interpretado en segundos (ver interpretar_retry_after)

    def __post_init__(self):
        if (self.estado is None) == (self.error is None):
            raise ErrorIntegracion("indica un estado HTTP o un error de red, no ambos ni ninguno")
        if self.estado is not None:
            if isinstance(self.estado, bool) or not isinstance(self.estado, int) or not 100 <= self.estado <= 599:
                raise ErrorIntegracion(f"estado HTTP inválido: {self.estado!r}")
        elif self.error not in ERRORES_DE_RED:
            raise ErrorIntegracion(f"error de red desconocido: {self.error!r}")
        ra = self.retry_after_s
        if ra is not None:
            if isinstance(ra, bool) or not isinstance(ra, (int, float)) or math.isnan(ra) or math.isinf(ra) or ra < 0:
                raise ErrorIntegracion(f"Retry-After inválido: {ra!r}")


@dataclass(frozen=True)
class GarantiaClave:
    """Declaración EXPLÍCITA, por integración, de que el RECEPTOR aplica la clave de idempotencia. Sin ella la
    clave es solo local (evita que nosotros reenviemos) y un POST incierto queda en «verificar»."""
    cabecera: str                # p. ej. "Idempotency-Key", tal como la documenta el proveedor
    fuente: str                  # dónde está documentado (enlace o referencia), 10+ caracteres
    ventana_retencion_s: float   # cuánto tiempo recuerda el receptor la clave

    def __post_init__(self):
        if not isinstance(self.cabecera, str) or not self.cabecera.strip():
            raise ErrorIntegracion("la garantía exige el nombre de la cabecera")
        if not isinstance(self.fuente, str) or len(self.fuente.strip()) < 10:
            raise ErrorIntegracion("la garantía exige una fuente documental (10+ caracteres)")
        v = self.ventana_retencion_s
        if isinstance(v, bool) or not isinstance(v, (int, float)) or math.isnan(v) or math.isinf(v) or v <= 0:
            raise ErrorIntegracion("la ventana de retención debe ser un número finito > 0 (segundos)")


@dataclass(frozen=True)
class Evento:
    """Identidad de negocio de lo que se quiere hacer una sola vez: cliente + acción + id del evento."""
    cliente: str
    accion: str
    id_evento: str

    def __post_init__(self):
        for nombre in ("cliente", "accion", "id_evento"):
            v = getattr(self, nombre)
            if not isinstance(v, str) or not v.strip():
                raise ErrorIntegracion(f"{nombre} debe ser un texto no vacío")
        # misma normalización que la clave: el mismo evento no puede parecer dos eventos distintos
        object.__setattr__(self, "cliente", self.cliente.strip().casefold())
        object.__setattr__(self, "accion", self.accion.strip().casefold())

    @property
    def clave(self) -> str:
        return clave_idempotencia(self.cliente, self.accion, self.id_evento)


@dataclass(frozen=True)
class Operacion:
    """Qué se intenta. `clave` es la clave de idempotencia LOCAL; `garantia_clave` es la declaración explícita
    de que el receptor la aplica (no se supone). Con `evento`, la clave y el id de operación se derivan de él y
    una clave distinta se rechaza."""
    metodo: str
    clave: Optional[str] = None
    garantia_clave: Optional[GarantiaClave] = None
    excepciones_reintento: Mapping[int, str] = field(default_factory=dict)
    evento: Optional[Evento] = None
    id_operacion: Optional[str] = None
    # 4xx que ESTA integración declara (y documenta) como «rechazado sin aplicar nada»; solo de
    # ESTADOS_SIN_EFECTO_DECLARABLES. Lo no declarado (409, 410, 412, 429, otros 4xx) no libera la clave.
    rechazos_sin_efecto: frozenset = frozenset()

    def __post_init__(self):
        if not isinstance(self.metodo, str) or self.metodo.upper() not in METODOS:
            raise ErrorIntegracion(f"método no admitido: {self.metodo!r}")
        try:
            declarados = frozenset(self.rechazos_sin_efecto)
        except TypeError as exc:
            raise ErrorIntegracion("rechazos_sin_efecto debe ser una colección de códigos") from exc
        if any(isinstance(c, bool) or c not in ESTADOS_SIN_EFECTO_DECLARABLES for c in declarados):
            raise ErrorIntegracion("rechazos_sin_efecto solo admite " +
                                   ", ".join(str(c) for c in sorted(ESTADOS_SIN_EFECTO_DECLARABLES)))
        object.__setattr__(self, "rechazos_sin_efecto", declarados)
        if self.clave is not None and (not isinstance(self.clave, str) or not self.clave.strip()):
            raise ErrorIntegracion("la clave de idempotencia debe ser un texto no vacío")
        if self.evento is not None:
            if not isinstance(self.evento, Evento):
                raise ErrorIntegracion("evento inválido")
            if self.clave is None:
                object.__setattr__(self, "clave", self.evento.clave)
            elif self.clave != self.evento.clave:
                raise ErrorIntegracion("otra clave para el mismo evento: se rechaza (el evento ya fija su clave)")
            if self.id_operacion is None:
                object.__setattr__(self, "id_operacion", "op-" + self.clave[:16])
        if self.garantia_clave is not None:
            if not isinstance(self.garantia_clave, GarantiaClave):
                raise ErrorIntegracion("garantia_clave debe ser una GarantiaClave explícita, no un booleano")
            if not self.clave:
                raise ErrorIntegracion("garantia_clave exige una clave")
        if self.id_operacion is not None and (not isinstance(self.id_operacion, str)
                                              or not self.id_operacion.strip()):
            raise ErrorIntegracion("id_operacion debe ser un texto no vacío")
        if dict(self.excepciones_reintento) and self.con_efecto and not self.destino_acepta_clave:
            raise ErrorIntegracion("excepciones_reintento no se admite en una operación no idempotente sin "
                                   "GarantiaClave: una excepción declarada no habilita el reintento automático")
        for codigo, motivo in dict(self.excepciones_reintento).items():
            if isinstance(codigo, bool) or not isinstance(codigo, int) or not (
                    codigo in ESTADOS_PERMANENTES or 400 <= codigo <= 499):
                raise ErrorIntegracion(f"solo se puede excepcionar un 4xx permanente, no {codigo!r}")
            if not isinstance(motivo, str) or len(motivo.strip()) < 10:
                raise ErrorIntegracion(f"la excepción {codigo} exige un motivo documentado (10+ caracteres)")

    @property
    def destino_acepta_clave(self) -> bool:
        """True solo si la integración lo declaró con una GarantiaClave; nunca se deduce."""
        return bool(self.clave and self.garantia_clave is not None)

    @property
    def con_efecto(self) -> bool:
        """False en métodos seguros (GET, HEAD, OPTIONS): repetirlos no duplica nada."""
        return self.metodo.upper() not in METODOS_IDEMPOTENTES

    @property
    def idempotente(self) -> bool:
        return not self.con_efecto or self.destino_acepta_clave


@dataclass(frozen=True)
class Politica:
    max_intentos: int = 3        # intentos totales, el primero incluido
    espera_base_s: float = 0.5
    espera_tope_s: float = 30.0
    retry_after_tope_s: float = 60.0

    def __post_init__(self):
        if isinstance(self.max_intentos, bool) or not isinstance(self.max_intentos, int) or self.max_intentos < 1:
            raise ErrorIntegracion("max_intentos debe ser un entero >= 1")
        for n in ("espera_base_s", "espera_tope_s", "retry_after_tope_s"):
            v = getattr(self, n)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or math.isnan(v) or math.isinf(v) or v < 0:
                raise ErrorIntegracion(f"{n} debe ser un número finito >= 0")


POLITICA_POR_DEFECTO = Politica()


@dataclass(frozen=True)
class Decision:
    accion: str      # reintentar | no_reintentar | verificar | exito
    espera_s: float
    motivo: str
    clase: Clase = Clase.EXITO

    def __post_init__(self):
        if self.accion not in ACCIONES:
            raise ErrorIntegracion(f"acción desconocida: {self.accion!r}")


# --- Retry-After -------------------------------------------------------------------------------------------

def interpretar_retry_after(valor, ahora: Optional[datetime] = None) -> Optional[float]:
    """Segundos de espera pedidos por la cabecera Retry-After (número o fecha HTTP); None si no es válida."""
    if valor is None or isinstance(valor, bool):
        return None
    if isinstance(valor, (int, float)):
        n = float(valor)
    else:
        texto = str(valor).strip()
        if not texto:
            return None
        try:
            n = float(texto)
        except ValueError:
            try:
                fecha = parsedate_to_datetime(texto)
            except (TypeError, ValueError):
                return None
            if fecha.tzinfo is None:
                fecha = fecha.replace(tzinfo=timezone.utc)
            n = (fecha - (ahora or datetime.now(timezone.utc))).total_seconds()
    if math.isnan(n) or math.isinf(n):
        return None
    return max(0.0, n)


# --- Clasificación y decisión (puras) ----------------------------------------------------------------------

def clasificar(resultado: Resultado, operacion: Operacion) -> Clase:
    if not isinstance(resultado, Resultado) or not isinstance(operacion, Operacion):
        raise ErrorIntegracion("clasificar espera un Resultado y una Operacion")
    e = resultado.estado
    if e is None:
        if resultado.error in ERRORES_PERMANENTES:
            return Clase.PERMANENTE
        return Clase.TRANSITORIO if resultado.error in ERRORES_ANTES_DE_ENVIAR else Clase.INCIERTO
    if 200 <= e <= 299:
        return Clase.EXITO
    if e in ESTADOS_TRANSITORIOS_SEGUROS or e in ESTADOS_TRANSITORIOS_DUDOSOS:
        return Clase.TRANSITORIO if operacion.idempotente else Clase.INCIERTO
    if e >= 500:
        return Clase.INCIERTO          # otros 5xx: cierre por defecto, nunca a ciegas
    return Clase.PERMANENTE            # 1xx, 3xx y todos los 4xx restantes


def _espera(resultado: Resultado, intento: int, politica: Politica) -> float:
    espera = min(politica.espera_tope_s, politica.espera_base_s * (2 ** (intento - 1)))
    if resultado.retry_after_s is not None:
        espera = max(espera, resultado.retry_after_s)
    return float(espera)


def _excede_retry_after(resultado: Resultado, politica: Politica) -> bool:
    return resultado.retry_after_s is not None and resultado.retry_after_s > politica.retry_after_tope_s


def _decision_reintento(resultado: Resultado, intento: int, politica: Politica, motivo: str,
                        clase: Clase) -> Decision:
    """Reintento con espera; si Retry-After supera el tope no se adelanta: lo decide quien orquesta."""
    if _excede_retry_after(resultado, politica):
        return Decision("no_reintentar", float(resultado.retry_after_s),
                        f"{motivo}; Retry-After {resultado.retry_after_s:g}s supera el tope de "
                        f"{politica.retry_after_tope_s:g}s: no se reintenta, lo decide quien orquesta", clase)
    return Decision("reintentar", _espera(resultado, intento, politica), motivo, clase)


def decidir(resultado: Resultado, intento: int, operacion: Operacion,
            politica: Politica = POLITICA_POR_DEFECTO) -> Decision:
    """Decide qué hacer tras el intento número `intento` (1 = el primero). Pura: no duerme, no envía."""
    if isinstance(intento, bool) or not isinstance(intento, int) or intento < 1:
        raise ErrorIntegracion("intento debe ser un entero >= 1")
    if not isinstance(politica, Politica):
        raise ErrorIntegracion("politica inválida")
    clase = clasificar(resultado, operacion)
    if clase is Clase.EXITO:
        return Decision("exito", 0.0, f"respuesta {resultado.estado}", clase)
    agotado = intento >= politica.max_intentos
    ref = resultado.estado if resultado.estado is not None else resultado.error

    if clase is Clase.PERMANENTE:
        motivo_excepcion = operacion.excepciones_reintento.get(resultado.estado) if resultado.estado else None
        if motivo_excepcion and not operacion.idempotente:
            return Decision("no_reintentar", 0.0, f"{ref}: excepción documentada IGNORADA (aviso): la operación "
                            "no es idempotente (sin GarantiaClave); no se reintenta sola", clase)
        if motivo_excepcion:
            if agotado:
                return Decision("no_reintentar", 0.0, f"{ref}: excepción documentada, pero se agotaron "
                                f"los {politica.max_intentos} intentos", clase)
            return _decision_reintento(resultado, intento, politica,
                                       f"{ref}: excepción documentada ({motivo_excepcion})", clase)
        return Decision("no_reintentar", 0.0, f"{ref}: error permanente; requiere corrección, sin reintento", clase)

    if clase is Clase.TRANSITORIO:
        if agotado:
            return Decision("no_reintentar", 0.0, f"{ref}: transitorio, límite de {politica.max_intentos} "
                            "intentos agotado", clase)
        return _decision_reintento(resultado, intento, politica, f"{ref}: transitorio", clase)

    # INCIERTO: la solicitud pudo ejecutarse.
    if not operacion.idempotente:
        if operacion.clave:
            motivo = (f"{ref}: resultado incierto; la clave es solo local (sin garantía documentada del "
                      "receptor); conciliar antes de repetir")
        else:
            motivo = f"{ref}: resultado incierto en operación no idempotente sin clave; conciliar antes de repetir"
        return Decision("verificar", 0.0, motivo, clase)
    if agotado:
        return Decision("no_reintentar", 0.0, f"{ref}: incierto, límite de {politica.max_intentos} "
                        "intentos agotado", clase)
    misma = " con la misma clave" if operacion.clave else ""
    return _decision_reintento(resultado, intento, politica,
                               f"{ref}: incierto pero idempotente; se reintenta{misma}", clase)


# --- Validación previa (fase 1) -----------------------------------------------------------------------------

def validar_solicitud_http(url, metodo: str) -> None:
    """Validación pura y previa al envío de una solicitud HTTP(S): lanza ErrorIntegracion si la URL o el método
    no se pueden enviar tal cual. No abre conexiones. Se pasa a `ejecutar(..., validar=...)`; así la fase no se
    deduce del tipo de excepción que luego salga del envío."""
    if not isinstance(metodo, str) or metodo.upper() not in METODOS:
        raise ErrorIntegracion("método no admitido")
    if not isinstance(url, str) or not url or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in url):
        raise ErrorIntegracion("URL vacía o con espacios o caracteres de control")
    try:
        partes = urllib.parse.urlsplit(url)
        puerto = partes.port        # lanza ValueError si el puerto no es numérico o está fuera de rango
    except ValueError as exc:
        raise ErrorIntegracion("URL mal formada") from exc
    if partes.scheme.lower() not in ("http", "https") or not partes.hostname:
        raise ErrorIntegracion("la URL exige esquema http o https y un host")
    del puerto


# --- Idempotencia ------------------------------------------------------------------------------------------

def clave_idempotencia(cliente: str, accion: str, id_evento: str) -> str:
    """Clave determinista por evento: sha256 de cliente + acción + id del evento (con prefijo de longitud,
    para que ("a","bc") y ("ab","c") no coincidan). `cliente` y `accion` se normalizan (sin espacios en los
    extremos y sin distinguir mayúsculas), de modo que «crear» y «Crear » dan la misma clave; `id_evento` se
    usa tal cual (los ids pueden distinguir mayúsculas). No contiene datos legibles del evento. Es una clave
    LOCAL: no garantiza nada en el destino (ver `GarantiaClave`)."""
    partes = []
    for nombre, v in (("cliente", cliente), ("accion", accion), ("id_evento", id_evento)):
        if not isinstance(v, str) or not v.strip():
            raise ErrorIntegracion(f"{nombre} debe ser un texto no vacío")
        if nombre != "id_evento":
            v = v.strip().casefold()
        partes.append(f"{len(v.encode('utf-8'))}:{v}")
    return hashlib.sha256("|".join(partes).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Evidencia:
    """Prueba de una conciliación: DÓNDE se comprobó el estado real (sistema, consulta, panel), QUIÉN lo
    comprobó y CUÁNDO (fecha u hora ISO 8601). Las tres partes son obligatorias: una conciliación sin ellas
    se rechaza. `donde` y `quien` pasan por `redactar()` al registrarse."""
    donde: str
    quien: str
    cuando: str

    def __post_init__(self):
        for nombre in ("donde", "quien", "cuando"):
            v = getattr(self, nombre)
            if not isinstance(v, str) or len(v.strip()) < 3:
                raise ErrorIntegracion(f"la evidencia exige `{nombre}` como texto no vacío (3+ caracteres)")
            object.__setattr__(self, nombre, v.strip())
        try:
            datetime.fromisoformat(self.cuando)
        except ValueError as exc:
            raise ErrorIntegracion("la evidencia exige `cuando` como fecha u hora ISO 8601") from exc

    def registrable(self) -> dict:
        return {"donde": redactar(self.donde), "quien": redactar(self.quien), "cuando": self.cuando}


def _evidencia(valor) -> Evidencia:
    if isinstance(valor, Evidencia):
        return valor
    if isinstance(valor, Mapping) and set(valor) == {"donde", "quien", "cuando"}:
        return Evidencia(**valor)
    raise ErrorIntegracion("conciliar exige evidencia: Evidencia(donde, quien, cuando) no vacía; un texto suelto "
                           "o su ausencia se rechaza")


_FALTA = object()
ESTADOS_CLAVE = ("libre", "en_vuelo", "verificar", "completada")
# Una reserva «en vuelo» con fecha futura más allá de esta tolerancia no es creíble: cuenta como «verificar».
TOLERANCIA_RELOJ_S = 5.0
# Mínimo razonable de `abandono_s` en disco. Más corto, una reserva viva puede darse por abandonada y una persona
# podría conciliar («no ocurrió») una operación que sigue enviándose. Las pruebas lo bajan de forma explícita.
ABANDONO_MINIMO_S = 60.0
# Nombres más largos del registro: «c-» + sha256 (64) + «.json» y su temporal «.<pid>.<8>.tmp»; + separador.
_LARGO_NOMBRE_MAX = 110
LIMITE_RUTA = 259 if os.name == "nt" else 4000     # MAX_PATH en Windows (sin prefijo de ruta larga)


class Reserva(str):
    """Lo que devuelve `reservar`. Compara igual que el texto «reservada», «pendiente» o «completada». Solo la
    reserva «reservada» lleva `token`: único por intento (uuid4), es lo que `finalizar` exige. En «pendiente`,
    `detalle` explica una incoherencia o pérdida de integridad detectada, si la hay."""

    def __new__(cls, valor: str, token: Optional[str] = None, detalle: str = ""):
        obj = super().__new__(cls, valor)
        obj.token, obj.detalle = token, detalle
        return obj


def abandono_recomendado_s(politica: "Politica" = None, timeout_envio_s: float = 30.0) -> float:
    """`abandono_s` prudente para `RegistroClavesDisco`: el doble del peor caso de `ejecutar` (esperas máximas
    entre intentos más el tiempo límite de cada envío), nunca menos de `ABANDONO_MINIMO_S`."""
    politica = politica or POLITICA_POR_DEFECTO
    if isinstance(timeout_envio_s, bool) or not isinstance(timeout_envio_s, (int, float)) \
            or not 0 < timeout_envio_s < math.inf:
        raise ErrorIntegracion("timeout_envio_s debe ser un número finito > 0")
    esperas = (politica.max_intentos - 1) * max(politica.espera_tope_s, politica.retry_after_tope_s)
    return max(ABANDONO_MINIMO_S, 2.0 * (esperas + politica.max_intentos * timeout_envio_s))


def _lista_evento(evento: Optional[Evento]):
    return None if evento is None else [evento.cliente, evento.accion, evento.id_evento]


def _evento_de(lista) -> Optional[Evento]:
    return None if lista is None else Evento(*lista)


def _lista_evento_valida(v) -> bool:
    return v is None or (isinstance(v, list) and len(v) == 3 and all(isinstance(x, str) and x.strip() for x in v))


def _hash_entrada(entrada: dict) -> str:
    base = {k: v for k, v in entrada.items() if k != "hash"}
    return hashlib.sha256(json.dumps(base, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


class _Ilegible:
    """Lo que devuelve la lectura de un archivo que existe pero no es JSON legible. Es falsy. Conserva la
    huella y el comienzo del contenido para archivarlos si el registro se reconstruye (T-20261029-21)."""

    def __init__(self, crudo: bytes):
        self.sha256 = hashlib.sha256(crudo).hexdigest()
        self.bytes = len(crudo)
        self._inicio = crudo[:2000].decode("utf-8", "replace")

    def __bool__(self) -> bool:
        return False

    def resumen(self) -> dict:
        return {"sha256": self.sha256, "bytes": self.bytes, "inicio": redactar(self._inicio)}


# Transiciones válidas de un historial: acción -> (estados previos admitidos, estados nuevos admitidos).
# «identidad_fijada» no cambia de estado. Un historial que contenga otra cosa (p. ej. completada -> libre sin
# pasar por «conciliada») no es coherente.
_TRANSICIONES = {
    "reservada": (("libre",), ("en_vuelo",)),
    "finalizada": (("en_vuelo",), ("completada", "libre", "verificar")),
    "reserva_vencida": (("en_vuelo",), ("verificar",)),
    "incoherencia": (("libre", "en_vuelo", "completada"), ("verificar",)),
    "conciliada": (("verificar",), ("completada", "libre")),
}
_GENESIS = {"creada": "libre", "reconstruida": "verificar"}


def _motivo_transiciones(h: list) -> Optional[str]:
    """Motivo si el historial no es completo y coherente DESDE «libre» (o desde una reconstrucción en
    «verificar») hasta su último estado; None si cada eslabón es una transición permitida."""
    if _GENESIS.get(h[0].get("accion")) != h[0].get("estado"):
        return "genesis del historial inválida"
    prev = h[0]["estado"]
    for e in h[1:]:
        accion, nuevo = e.get("accion"), e.get("estado")
        if accion == "identidad_fijada":
            if nuevo != prev:
                return "transición inválida en el historial (identidad_fijada cambia el estado)"
        else:
            regla = _TRANSICIONES.get(accion)
            if regla is None or prev not in regla[0] or nuevo not in regla[1]:
                return f"transición inválida en el historial ({prev} -> {nuevo} por «{accion}»)"
            if accion == "reservada" and (not isinstance(e.get("token"), str) or "reservada_en" not in e):
                return "reserva sin token o sin fecha en el historial"
            if accion == "conciliada":
                ev = e.get("evidencia")
                if not isinstance(e.get("efecto_ocurrio"), bool) or (nuevo == "completada") != e["efecto_ocurrio"] \
                        or not isinstance(ev, dict) or set(ev) != {"donde", "quien", "cuando"}:
                    return "conciliación sin resultado coherente o sin evidencia en el historial"
        prev = nuevo
    return None


def _tiene_completada(rec: dict) -> bool:
    """True si el historial (o un historial archivado, o la huella conservada) muestra que la clave estuvo
    «completada» alguna vez."""
    def en(h):
        return isinstance(h, list) and any(isinstance(e, dict) and e.get("estado") == "completada" for e in h)
    if rec.get("completada_previa") or en(rec.get("historial")):
        return True
    previos = rec.get("historiales_previos")
    return isinstance(previos, list) and any(
        isinstance(p, dict) and (p.get("completada_previa") or en(p.get("historial"))) for p in previos)


def _hash_previos(previos) -> str:
    return hashlib.sha256(json.dumps(previos, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def _ancla_de(rec: dict) -> dict:
    """Huella del estado del historial: longitud y último hash del historial vigente, cantidad y hash de los
    historiales archivados y si alguna vez estuvo completada. Se guarda APARTE del archivo de la clave."""
    previos = rec.get("historiales_previos") or []
    return {"clave": rec["clave"], "n": len(rec["historial"]), "head": rec["historial"][-1]["hash"],
            "np": len(previos), "hp": _hash_previos(previos), "completada": _tiene_completada(rec)}


class _RegistroBase:
    """Lógica común del registro de claves; solo cambia dónde se guarda y cómo se bloquea.

    Estados de una clave: «libre» (nunca enviada o liberada con prueba de que no hubo efecto), «en_vuelo»
    (reservada por UN intento que aún no tiene resultado), «verificar» (resultado incierto, reserva abandonada,
    incoherencia o pérdida de integridad: no se reenvía) y «completada» (efecto confirmado).

    Quién cambia el estado (no hay otras vías):
    - `reservar`: libre -> en_vuelo (atómico) y devuelve un token ÚNICO por intento. Nunca saca de «verificar».
    - `finalizar`: SOLO con el token exacto de una clave en vuelo. Cierra con éxito (completada), con ausencia de
      efecto demostrada (libre) o con incertidumbre (verificar). Otro hilo o proceso, aunque comparta el objeto,
      no puede cerrar una reserva ajena.
    - `conciliar`: la ÚNICA salida de «verificar»; exige `efecto_ocurrio` booleano y una `Evidencia`.

    Integridad: cada clave guarda un historial de solo anexado; cada transición lleva el hash de la anterior y
    debe ser una transición permitida desde «libre» (p. ej. «completada» nunca vuelve a «libre» sin pasar por
    `conciliar`). Si el estado guardado no coincide con su historial (edición a mano, archivo truncado), la clave
    cuenta como «verificar». En disco, además, un ANCLA aparte (`a-<sha>.json`: longitud, último hash y
    historiales archivados) detecta que se recortó o sustituyó el historial entero. Detecta ediciones accidentales
    o ingenuas; NO protege contra quien tenga acceso de escritura a la carpeta y reescriba todo (clave y ancla)
    de forma coherente: eso exige permisos del sistema operativo y el servicio de `registro_servicio`."""

    _usa_ancla = False

    def __init__(self, abandono_s: Optional[float] = None, ahora: Callable[[], float] = time.time):
        if abandono_s is not None and (isinstance(abandono_s, bool) or not isinstance(abandono_s, (int, float))
                                       or math.isnan(abandono_s) or math.isinf(abandono_s) or abandono_s <= 0):
            raise ErrorIntegracion("abandono_s debe ser un número finito > 0 (segundos) o None")
        if not callable(ahora):
            raise ErrorIntegracion("ahora debe ser invocable")
        self._abandono_s = abandono_s
        self._ahora = ahora
        self._hilos = threading.RLock()
        self._prof = 0

    # -- almacenamiento (lo define cada variante) --
    def _adquirir(self) -> None:
        raise NotImplementedError

    def _liberar(self) -> None:
        raise NotImplementedError

    def _leer_crudo(self, clave: str):
        """None si no existe; False si es ilegible; si no, el dict guardado."""
        raise NotImplementedError

    def _guardar(self, clave: str, rec: dict) -> None:
        raise NotImplementedError

    def _leer_evento(self, evento: Evento) -> Optional[str]:
        raise NotImplementedError

    def _guardar_evento(self, evento: Evento, clave: str) -> None:
        raise NotImplementedError

    def _leer_ancla(self, clave: str):
        """None si no existe; el dict guardado, o algo que no es un dict si es ilegible. Solo con `_usa_ancla`."""
        return None

    def _leer_previos(self, clave: str):
        """Copia aparte de `historiales_previos` (lista) o None. Solo con `_usa_ancla`."""
        return None

    # -- comunes --
    @contextlib.contextmanager
    def _bloqueo(self):
        with self._hilos:
            if self._prof == 0:
                self._adquirir()
            self._prof += 1
            try:
                yield
            finally:
                self._prof -= 1
                if self._prof == 0:
                    self._liberar()

    def _incoherencia(self, clave: str, raw) -> Optional[str]:
        """Motivo si el registro guardado no es íntegro; None si el estado coincide con su historial."""
        if not isinstance(raw, dict):
            return "archivo ilegible"
        if raw.get("estado") not in ESTADOS_CLAVE or raw.get("clave") != clave:
            return "estado o clave desconocidos"
        h = raw.get("historial")
        if not isinstance(h, list) or not h or not all(isinstance(e, dict) for e in h):
            return "historial ausente"
        previo = ""
        for e in h:
            if e.get("previo") != previo or e.get("hash") != _hash_entrada(e):
                return "cadena de historial rota"
            previo = e["hash"]
        g, u = h[0], h[-1]
        if g.get("accion") not in ("creada", "reconstruida") or g.get("clave") != clave:
            return "genesis del historial inválida"
        if raw["estado"] != u.get("estado"):
            return "el estado guardado no coincide con el historial"
        fijada = g                                   # la identidad vigente: la última fijada en el historial
        for e in h:
            if e.get("accion") == "identidad_fijada":
                fijada = e
        if raw.get("evento") != fijada.get("evento") or raw.get("id_operacion") != fijada.get("id_operacion"):
            return "la identidad guardada no coincide con el historial"
        if raw["estado"] == "en_vuelo":
            if u.get("accion") != "reservada" or raw.get("token") != u.get("token") \
                    or raw.get("reservada_en") != u.get("reservada_en"):
                return "la reserva en vuelo no coincide con el historial"
        elif "token" in raw:
            return "token presente fuera de «en_vuelo»"
        motivo = _motivo_transiciones(h)
        if motivo is not None:
            return motivo
        return self._motivo_ancla(clave, raw)

    def _motivo_ancla(self, clave: str, raw: dict) -> Optional[str]:
        if not self._usa_ancla:
            return None
        anc = self._leer_ancla(clave)
        if anc is None:
            return "falta el ancla del historial (borrada, o el proceso murió entre guardar la clave y su ancla)"
        if not isinstance(anc, dict):
            return "el ancla del historial está ilegible"
        previos = raw.get("historiales_previos")
        if previos is not None and not isinstance(previos, list):
            return "historiales_previos no es una lista"
        esperado = _ancla_de(raw)
        if any(anc.get(k) != v for k, v in esperado.items()):
            return ("el historial no coincide con su ancla (recortado, sustituido, o con historiales archivados "
                    "perdidos)")
        return None

    def _leer(self, clave: str) -> Optional[dict]:
        """El registro verificado; si no es íntegro, uno sintético «verificar» con `integridad` (motivo)."""
        raw = self._leer_crudo(clave)
        if raw is None:
            anc = self._leer_ancla(clave) if self._usa_ancla else None
            if anc is None:
                return None
            # el archivo de la clave desapareció pero su ancla sigue ahí: no es una clave nunca enviada
            return {"clave": clave, "estado": "verificar", "historial": [],
                    "integridad": "incoherencia: falta el archivo de la clave pero su ancla existe (borrado o "
                                  "movido)",
                    "completada_previa": isinstance(anc, dict) and anc.get("completada") is True}
        motivo = self._incoherencia(clave, raw)
        if motivo is None:
            return raw
        rec = {"clave": clave, "estado": "verificar", "integridad": motivo, "historial": []}
        if isinstance(raw, _Ilegible):
            rec["ilegible"] = raw.resumen()
        elif not isinstance(raw, dict):
            rec["ilegible"] = {"tipo": type(raw).__name__, "valor": redactar(repr(raw)[:500])}
        copia = self._leer_previos(clave) if self._usa_ancla else None
        if not isinstance(raw, dict) and self._usa_ancla:
            anc = self._leer_ancla(clave)
            rec["completada_previa"] = isinstance(anc, dict) and anc.get("completada") is True
            if isinstance(copia, list):
                rec["historiales_previos"] = copia      # archivo ilegible: lo archivado antes sale de la copia
        if isinstance(raw, dict):
            previos = raw.get("historiales_previos")      # el archivo es acumulativo: se conserva todo
            if isinstance(copia, list) and (not isinstance(previos, list) or len(copia) > len(previos)):
                rec["historiales_previos"] = copia      # recortado en la clave: se recupera de la copia aparte
            elif isinstance(previos, list):
                rec["historiales_previos"] = previos
            elif previos is not None:
                rec["historiales_previos"] = [{"motivo": "historiales_previos no era una lista",
                                               "historial": None, "valor": redactar(repr(previos)[:500])}]
            if raw.get("completada_previa"):
                rec["completada_previa"] = True
            h = raw.get("historial")
            if isinstance(h, list):
                rec["historial"] = h
            g = h[0] if isinstance(h, list) and h and isinstance(h[0], dict) else {}
            for fuente in (g, raw):
                if isinstance(fuente.get("id_operacion"), str) and _lista_evento_valida(fuente.get("evento")):
                    rec["evento"], rec["id_operacion"] = fuente.get("evento"), fuente["id_operacion"]
                    break
        return rec

    def _nuevo(self, clave: str, evento: Optional[Evento], id_operacion: Optional[str]) -> dict:
        rec = {"clave": clave, "estado": "libre", "evento": _lista_evento(evento), "id_operacion": id_operacion,
               "historial": []}
        self._anotar(rec, "creada", "libre", clave=clave, evento=rec["evento"], id_operacion=id_operacion)
        return rec

    def _anotar(self, rec: dict, accion: str, estado: str, **extra) -> None:
        """Anexa una transición encadenada por hash y fija el estado. Un registro que perdió la integridad se
        reconstruye aquí: el historial anterior se archiva y arranca una cadena nueva en «verificar»."""
        if "integridad" in rec:
            motivo = rec.pop("integridad")
            archivo = {"motivo": motivo, "historial": rec.get("historial")}
            if rec.get("ilegible"):
                archivo["contenido_ilegible"] = rec.pop("ilegible")
            rec.pop("ilegible", None)
            if rec.pop("completada_previa", False) or _tiene_completada(rec):
                archivo["completada_previa"] = True
            # de solo anexado: lo archivado antes se conserva y esto se añade al final
            rec.setdefault("historiales_previos", []).append(archivo)
            rec["historial"] = []
            rec["estado"] = "verificar"
            rec.pop("token", None)
            rec.pop("reservada_en", None)
            genesis = {"accion": "reconstruida", "estado": "verificar", "en": self._marca(), "previo": "",
                       "clave": rec["clave"], "evento": rec.get("evento"), "id_operacion": rec.get("id_operacion"),
                       "motivo": motivo}
            genesis["hash"] = _hash_entrada(genesis)
            rec["historial"].append(genesis)
        hist = rec["historial"]
        entrada = {"accion": accion, "estado": estado, "en": self._marca(),
                   "previo": hist[-1]["hash"] if hist else "", **extra}
        entrada["hash"] = _hash_entrada(entrada)
        hist.append(entrada)
        rec["estado"] = estado

    def _efectivo(self, rec: Optional[dict]) -> str:
        """Estado real: una reserva en vuelo vieja, o con una fecha no creíble, cuenta como «verificar»."""
        if rec is None:
            return "libre"
        if rec["estado"] != "en_vuelo":
            return rec["estado"]
        t = rec.get("reservada_en")
        if isinstance(t, bool) or not isinstance(t, (int, float)) or math.isnan(t) or math.isinf(t):
            return "verificar"
        ahora = self._ahora()
        if t > ahora + TOLERANCIA_RELOJ_S:
            return "verificar"
        if self._abandono_s is not None and ahora - t >= self._abandono_s:
            return "verificar"
        return "en_vuelo"

    def _marca(self) -> str:
        return datetime.fromtimestamp(self._ahora(), timezone.utc).isoformat(timespec="seconds")

    def estado(self, clave: str) -> str:
        """«libre», «en_vuelo», «verificar» o «completada» (una reserva abandonada ya cuenta como «verificar»)."""
        with self._bloqueo():
            return self._efectivo(self._leer(clave))

    def completada(self, clave: str) -> bool:
        return self.estado(clave) == "completada"

    def por_verificar(self, clave: str) -> bool:
        """True si la clave NO se puede reenviar por estar en vuelo o por verificar."""
        return self.estado(clave) in ("en_vuelo", "verificar")

    def identidad(self, clave: str):
        """(evento, id_operacion) fijados para la clave, o None si nunca se envió."""
        with self._bloqueo():
            rec = self._leer(clave)
            if rec is None or "id_operacion" not in rec:
                return None
            return (_evento_de(rec.get("evento")), rec["id_operacion"])

    def conciliaciones(self, clave: str) -> list:
        """Conciliaciones registradas de la clave: resultado y evidencia (dónde, quién, cuándo)."""
        with self._bloqueo():
            rec = self._leer(clave)
            return [dict(h) for h in (rec or {}).get("historial", [])
                    if isinstance(h, dict) and h.get("accion") == "conciliada"]

    def finalizar(self, clave: str, exito: bool, sin_efecto: bool, token) -> None:
        """Cierre de la operación que `reservar` dejó en vuelo, con el `token` EXACTO de esa reserva (único por
        intento: otro hilo o proceso no puede cerrar una reserva ajena aunque comparta el objeto). Una clave por
        verificar (incierta, abandonada o incoherente), completada, libre o con otro token se rechaza con
        ErrorIntegracion: de «verificar» solo sale `conciliar` con evidencia. `exito`: completada. `sin_efecto`
        (demostrado): libre. Ninguno: verificar."""
        if not isinstance(exito, bool) or not isinstance(sin_efecto, bool) or (exito and sin_efecto):
            raise ErrorIntegracion("finalizar exige exito y sin_efecto booleanos y no simultáneos")
        if not isinstance(token, str) or not token:
            raise ErrorIntegracion("finalizar exige el token de la reserva que devolvió `reservar`")
        with self._bloqueo():
            rec = self._leer(clave)
            if rec is None or rec["estado"] != "en_vuelo" or rec.get("token") != token:
                raise ErrorIntegracion("la clave no está en vuelo con ese token (reservada por este intento y "
                                       "sin resultado): no se puede finalizar; una clave por verificar solo sale "
                                       "con conciliar y evidencia")
            if self._efectivo(rec) != "en_vuelo":
                self._anotar(rec, "reserva_vencida", "verificar")
                rec.pop("token", None)
                rec.pop("reservada_en", None)
                self._guardar(clave, rec)
                raise ErrorIntegracion("la reserva venció (abandono_s) o su fecha no es creíble antes de "
                                       "cerrarse: la clave queda por verificar y solo sale con conciliar y "
                                       "evidencia")
            nuevo = "completada" if exito else ("libre" if sin_efecto else "verificar")
            rec.pop("token", None)
            rec.pop("reservada_en", None)
            self._anotar(rec, "finalizada", nuevo)
            self._guardar(clave, rec)

    def reservar(self, operacion: Operacion) -> Reserva:
        """Atómico (bajo bloqueo, entre hilos y, en disco, entre procesos): admite la identidad y, si la clave
        está libre, la marca «en vuelo» ANTES de enviar. Devuelve «completada», «pendiente» (en vuelo, por
        verificar o incoherente: no se reenvía) o «reservada» (esta llamada puede enviar; lleva el `token` único
        de este intento). Si el proceso falla o muere a mitad, la clave queda pendiente, nunca libre."""
        with self._bloqueo():
            detalle = self._admitir(operacion)
            clave = operacion.clave
            rec = self._leer(clave)
            est = self._efectivo(rec)
            if est == "completada":
                return Reserva("completada")
            if est in ("en_vuelo", "verificar"):
                if not detalle and rec.get("integridad"):
                    detalle = f"integridad: {rec['integridad']}"
                ultima = (rec.get("historial") or [{}])[-1]
                if not detalle and isinstance(ultima, dict) and ultima.get("accion") == "incoherencia":
                    detalle = str(ultima.get("motivo", ""))
                return Reserva("pendiente", detalle=detalle)
            token = uuid.uuid4().hex
            tiempo = self._ahora()
            rec["token"], rec["reservada_en"] = token, tiempo
            self._anotar(rec, "reservada", "en_vuelo", token=token, reservada_en=tiempo)
            self._guardar(clave, rec)
            return Reserva("reservada", token=token)

    def operacion(self, evento: Evento, metodo: str, garantia_clave: Optional[GarantiaClave] = None,
                  rechazos_sin_efecto=()) -> Operacion:
        """Operación para `evento` con la clave ÚNICA vigente en el registro: la derivada del evento o, si hubo
        `autorizar_clave_nueva`, la autorizada. Es la forma de reintentar tras autorizar una clave nueva."""
        with self._bloqueo():
            op = Operacion(metodo, evento=evento, garantia_clave=garantia_clave,
                           rechazos_sin_efecto=rechazos_sin_efecto)
            vigente = self._leer_evento(evento)
            if vigente is not None and vigente != op.clave:
                object.__setattr__(op, "clave", vigente)
                object.__setattr__(op, "id_operacion", "op-" + vigente[:16])
            return op

    def _admitir(self, operacion: Operacion) -> str:
        """Interno (bajo bloqueo): comprueba y fija la identidad y la coherencia entre el archivo de la clave
        y el de su evento. Devuelve un detalle si encontró una incoherencia (la clave queda en «verificar»).
        No es público: no libera nada y solo `reservar` lo invoca."""
        clave, ident = operacion.clave, (operacion.evento, operacion.id_operacion)
        rec = self._leer(clave)
        if rec is not None and "id_operacion" in rec:
            previa = (_evento_de(rec.get("evento")), rec["id_operacion"])
            if previa != ident:
                raise ErrorIntegracion("la clave ya se usó con otra identidad de operación (evento o id "
                                       "distintos): se rechaza para no duplicar sin darse cuenta")
        otra, detalle = None, ""
        if operacion.evento is not None:
            otra = self._leer_evento(operacion.evento)
            if otra is not None and otra != clave:
                raise ErrorIntegracion("ese evento ya se envió con otra clave: se rechaza; solo "
                                       "autorizar_clave_nueva (con motivo escrito) permite cambiarla")
            if otra is not None and rec is None:
                detalle = ("incoherencia: existe el archivo del evento pero falta el de la clave; se pasa a "
                           "«verificar» y solo conciliar con evidencia lo resuelve")
            elif otra is None and rec is not None and rec.get("evento") is not None:
                detalle = ("incoherencia: existe el archivo de la clave pero falta el de su evento; se pasa a "
                           "«verificar» y solo conciliar con evidencia lo resuelve")
        if rec is None:
            rec = self._nuevo(clave, operacion.evento, operacion.id_operacion)
            if detalle:
                self._anotar(rec, "incoherencia", "verificar", motivo=detalle)
            self._guardar(clave, rec)
        elif "integridad" in rec:
            # Registro sin integridad (ilegible, ancla que no coincide, historial incoherente): NO se toca ni se
            # reconstruye aquí; queda en «verificar» tal cual y solo `conciliar` con evidencia lo reconstruye.
            detalle = detalle or f"integridad: {rec['integridad']}"
        elif "id_operacion" not in rec:        # registro sin identidad recuperable: se fija
            rec["evento"], rec["id_operacion"] = _lista_evento(operacion.evento), operacion.id_operacion
            self._anotar(rec, "identidad_fijada", rec["estado"], evento=rec["evento"],
                         id_operacion=rec["id_operacion"])
            self._guardar(clave, rec)
        elif detalle and rec["estado"] != "verificar":
            rec.pop("token", None)
            rec.pop("reservada_en", None)
            self._anotar(rec, "incoherencia", "verificar", motivo=detalle)
            self._guardar(clave, rec)
        if operacion.evento is not None and otra is None:
            self._guardar_evento(operacion.evento, clave)
        return detalle

    def conciliar(self, clave: str, efecto_ocurrio=_FALTA, evidencia=None, *, ocurrio=_FALTA,
                  confirmar_reversion: Optional[str] = None) -> None:
        """Decisión humana tras comprobar el destino; la ÚNICA salida de «verificar». Exige `efecto_ocurrio`
        (alias `ocurrio`) booleano estricto y una `Evidencia` (dónde, quién, cuándo) no vacía, que queda
        registrada. Con efecto: completada. Sin efecto: libre, conservando la identidad, de modo que el
        reintento manual usa la misma clave e id de operación (una sola reserva nueva; si vuelve a fallar,
        otra conciliación). Una clave en vuelo y no vencida no se puede conciliar, ni una reserva cuya fecha
        está en el FUTURO respecto al reloj actual (reloj retrocedido: la reserva puede seguir viva; se espera
        a que el reloj la alcance y pase `abandono_s`). Un registro que perdió la integridad se reconstruye
        aquí (y solo aquí), archivando de forma acumulativa el historial anterior.

        `efecto_ocurrio=False` sobre una clave cuyo historial (vigente o archivado, o la huella conservada) muestra
        que estuvo «completada» se RECHAZA salvo `confirmar_reversion="motivo escrito"` (10+ caracteres), que
        queda registrado en la conciliación: sería reabrir un efecto que el registro dio por hecho."""
        if efecto_ocurrio is not _FALTA and ocurrio is not _FALTA:
            raise TypeError("indica efecto_ocurrio u ocurrio, no ambos")
        valor = efecto_ocurrio if efecto_ocurrio is not _FALTA else ocurrio
        if valor is _FALTA:
            raise TypeError("conciliar exige efecto_ocurrio (ocurrio)")
        if valor is not True and valor is not False:
            raise ErrorIntegracion("conciliar exige indicar si el efecto ocurrió: True (confirmado) o False "
                                   "(no ocurrido)")
        prueba = _evidencia(evidencia)
        if confirmar_reversion is not None and (not isinstance(confirmar_reversion, str)
                                                or len(confirmar_reversion.strip()) < 10):
            raise ErrorIntegracion("confirmar_reversion exige un motivo escrito (10+ caracteres)")
        with self._bloqueo():
            rec = self._leer(clave)
            est = self._efectivo(rec)
            if est != "verificar":
                raise ErrorIntegracion("esa clave no está pendiente de verificación"
                                       + (" (sigue en vuelo: aún no venció)" if est == "en_vuelo" else ""))
            if rec["estado"] == "en_vuelo":
                t = rec.get("reservada_en")
                if isinstance(t, (int, float)) and not isinstance(t, bool) and math.isfinite(t) \
                        and t > self._ahora():
                    raise ErrorIntegracion("la reserva tiene fecha futura respecto al reloj actual (el reloj "
                                           "retrocedió): puede seguir viva y no se concilia; se espera a que el "
                                           "reloj la alcance y venza `abandono_s`")
            if valor is False and _tiene_completada(rec) and confirmar_reversion is None:
                raise ErrorIntegracion("el historial de esa clave muestra que estuvo «completada»: conciliar «no "
                                       "ocurrió» reabriría un efecto dado por hecho; si de verdad lo es, repite "
                                       "con confirmar_reversion=\"motivo escrito\" (queda registrado)")
            if rec["estado"] == "en_vuelo":                  # vencida: primero se deja constancia
                self._anotar(rec, "reserva_vencida", "verificar")
            rec.pop("token", None)
            rec.pop("reservada_en", None)
            extra = {} if confirmar_reversion is None else {"reversion_confirmada": redactar(confirmar_reversion)}
            self._anotar(rec, "conciliada", "completada" if valor else "libre", efecto_ocurrio=valor,
                         evidencia=prueba.registrable(), **extra)
            self._guardar(clave, rec)

    def autorizar_clave_nueva(self, evento: Evento, clave_nueva: str, motivo: str) -> None:
        """Confirmación explícita para enviar el MISMO evento con OTRA clave. Exige motivo escrito y que la
        clave anterior esté libre (conciliada antes como «no ocurrido»)."""
        if not isinstance(evento, Evento) or not isinstance(clave_nueva, str) or not clave_nueva.strip():
            raise ErrorIntegracion("evento o clave nueva inválidos")
        if not isinstance(motivo, str) or len(motivo.strip()) < 10:
            raise ErrorIntegracion("cambiar la clave de un evento exige un motivo escrito (10+ caracteres)")
        with self._bloqueo():
            anterior = self._leer_evento(evento)
            if anterior is None:
                raise ErrorIntegracion("ese evento no se ha enviado: no hay clave que cambiar")
            rec_anterior = self._leer(anterior)
            if rec_anterior is None:
                raise ErrorIntegracion("incoherencia: falta el archivo de la clave anterior; reintenta el envío "
                                       "(quedará por verificar) y concílialo antes de cambiar la clave")
            if self._efectivo(rec_anterior) != "libre":
                raise ErrorIntegracion("la clave anterior está completada, en vuelo o por verificar: concilíala "
                                       "antes")
            if self._leer(clave_nueva) is not None:
                raise ErrorIntegracion("esa clave ya se usó: debe ser una clave nueva")
            # la clave nueva nace con su archivo (misma identidad que construye `operacion`) y luego el evento
            # pasa a apuntar a ella: así un evento nunca apunta a una clave sin archivo
            self._guardar(clave_nueva, self._nuevo(clave_nueva, evento, "op-" + clave_nueva[:16]))
            self._guardar_evento(evento, clave_nueva)


class RegistroClaves(_RegistroBase):
    """Registro EN MEMORIA: seguro entre hilos de UN proceso (un RLock cubre comprobar y marcar). No coordina
    varios procesos ni sobrevive a un reinicio: para eso, `RegistroClavesDisco`."""

    def __init__(self):
        super().__init__(abandono_s=None)
        self._claves: dict[str, dict] = {}
        self._eventos: dict[Evento, str] = {}

    def _adquirir(self) -> None:
        pass

    def _liberar(self) -> None:
        pass

    def _leer_crudo(self, clave):
        rec = self._claves.get(clave)
        return None if rec is None else copy.deepcopy(rec)

    def _guardar(self, clave, rec):
        self._claves[clave] = copy.deepcopy(rec)

    def _leer_evento(self, evento):
        return self._eventos.get(evento)

    def _guardar_evento(self, evento, clave):
        self._eventos[evento] = clave


class RegistroClavesDisco(_RegistroBase):
    """Registro PERSISTENTE en una carpeta, con coordinación entre procesos del MISMO equipo.

    Diseño: un archivo JSON por clave (`c-<sha256 de la clave>.json`, con su historial encadenado por hash) y
    uno por evento (`e-<clave del evento>.json`, con la clave vigente). Toda comprobación o transición ocurre
    bajo un bloqueo de archivo del sistema operativo (`.bloqueo`: `msvcrt.locking` en Windows, `fcntl.flock` en
    POSIX) que el sistema libera solo si el proceso muere. Los archivos nuevos se crean con `O_CREAT|O_EXCL`;
    los cambios se escriben en un temporal y se publican con `os.replace` (atómico). Cada escritura hace
    `fsync` del archivo y, en POSIX, de la carpeta (en Windows no se puede: ver §13.5).

    `abandono_s` (obligatorio, declarado por quien lo usa; mínimo `abandono_minimo_s`, 60 s por defecto): una
    reserva en vuelo más antigua pasa a «verificar» por sí sola, nunca a libre; debe superar con holgura el
    tiempo máximo de `ejecutar` (ver `abandono_recomendado_s`). Si el proceso dueño termina después de vencer,
    su `finalizar` se rechaza y la clave exige `conciliar`. Un reloj adelantado o un `abandono_s` corto permiten
    conciliar una operación que sigue en vuelo.

    Incoherencias (falta el archivo de la clave o el del evento, historial que no coincide con el estado,
    archivo ilegible, fecha de reserva no creíble): la clave cuenta como «verificar», no se envía y solo
    `conciliar` con evidencia la resuelve.

    Límites: disco LOCAL (en un recurso de red los bloqueos no son fiables: no usar); si se borra la carpeta
    se pierde TODA la memoria; ruta de la carpeta corta (MAX_PATH en Windows); un corte de luz puede perder la
    última transición si el sistema no confirma el fsync.

    Ancla (T-20261029-21): junto a cada `c-<sha>.json` hay un `a-<sha>.json` con la longitud y el último hash del
    historial, la cantidad y el hash de los historiales archivados y si alguna vez estuvo «completada». Si no
    coincide (historial recortado hasta el primer eslabón con el estado puesto en «libre», historiales archivados
    perdidos, ancla borrada) la clave cuenta como «verificar»; si falta el `c-` pero queda su ancla, también.
    NO protege contra quien reescriba a la vez la clave y su ancla: para eso, `registro_servicio`."""

    _usa_ancla = True

    def __init__(self, carpeta, abandono_s: float, ahora: Callable[[], float] = time.time,
                 espera_bloqueo_s: float = 10.0, abandono_minimo_s: float = ABANDONO_MINIMO_S):
        if abandono_s is None:
            raise ErrorIntegracion("RegistroClavesDisco exige declarar abandono_s")
        super().__init__(abandono_s=abandono_s, ahora=ahora)
        if isinstance(abandono_minimo_s, bool) or not isinstance(abandono_minimo_s, (int, float)) \
                or not 0 < abandono_minimo_s < math.inf:
            raise ErrorIntegracion("abandono_minimo_s debe ser un número finito > 0")
        if abandono_s < abandono_minimo_s:
            raise ErrorIntegracion(f"abandono_s={abandono_s:g} s es menor que el mínimo ({abandono_minimo_s:g} s): "
                                   "una reserva viva podría darse por abandonada y conciliarse mientras se envía; "
                                   "usa `abandono_recomendado_s(politica, timeout)`")
        if isinstance(espera_bloqueo_s, bool) or not isinstance(espera_bloqueo_s, (int, float)) \
                or not 0 < espera_bloqueo_s < math.inf:
            raise ErrorIntegracion("espera_bloqueo_s debe ser un número finito > 0")
        self._espera_bloqueo_s = float(espera_bloqueo_s)
        self._carpeta = os.path.abspath(os.fspath(carpeta))
        if len(self._carpeta) + 1 + _LARGO_NOMBRE_MAX > LIMITE_RUTA:
            raise ErrorIntegracion(f"la carpeta del registro es demasiado larga ({len(self._carpeta)} caracteres): "
                                   f"con los nombres de archivo del registro superaría el límite de {LIMITE_RUTA} "
                                   "caracteres (MAX_PATH en Windows); usa una ruta más corta")
        os.makedirs(self._carpeta, exist_ok=True)
        self._fd: Optional[int] = None

    @property
    def carpeta(self) -> str:
        return self._carpeta

    def _ruta(self, prefijo: str, nombre: str) -> str:
        return os.path.join(self._carpeta, f"{prefijo}-{nombre}.json")

    def _adquirir(self) -> None:
        fd = os.open(os.path.join(self._carpeta, ".bloqueo"), os.O_RDWR | os.O_CREAT, 0o600)
        limite = time.monotonic() + self._espera_bloqueo_s
        while True:
            try:
                if _msvcrt is not None:
                    os.lseek(fd, 0, os.SEEK_SET)
                    _msvcrt.locking(fd, _msvcrt.LK_NBLCK, 1)
                else:
                    _fcntl.flock(fd, _fcntl.LOCK_EX | _fcntl.LOCK_NB)
                self._fd = fd
                return
            except OSError:
                if time.monotonic() >= limite:
                    os.close(fd)
                    raise ErrorIntegracion("no se obtuvo el bloqueo del registro a tiempo: no se envía nada")
                time.sleep(0.005)

    def _liberar(self) -> None:
        fd, self._fd = self._fd, None
        if fd is None:
            return
        try:
            if _msvcrt is not None:
                os.lseek(fd, 0, os.SEEK_SET)
                _msvcrt.locking(fd, _msvcrt.LK_UNLCK, 1)
            else:
                _fcntl.flock(fd, _fcntl.LOCK_UN)
        finally:
            os.close(fd)

    def _fsync_carpeta(self) -> None:
        """fsync de la carpeta, para que la entrada del archivo también sobreviva a un corte. Windows no permite
        abrir carpetas con os.open: allí no se hace (límite documentado)."""
        if os.name == "nt":
            return
        try:
            fd = os.open(self._carpeta, os.O_RDONLY)
        except OSError:
            return
        try:
            os.fsync(fd)
        except OSError:
            pass
        finally:
            os.close(fd)

    def _escribir(self, ruta: str, datos: dict) -> None:
        crudo = json.dumps(datos, ensure_ascii=False, sort_keys=True).encode("utf-8")
        if not os.path.exists(ruta):
            fd = os.open(ruta, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o600)
            try:
                os.write(fd, crudo)
                os.fsync(fd)
            finally:
                os.close(fd)
            self._fsync_carpeta()
            return
        tmp = f"{ruta}.{os.getpid()}.{uuid.uuid4().hex[:8]}.tmp"
        try:
            with open(tmp, "wb") as f:
                f.write(crudo)
                f.flush()
                os.fsync(f.fileno())
            for intento in range(20):
                try:
                    os.replace(tmp, ruta)       # en Windows puede fallar un instante si algo vigila el archivo
                    break
                except PermissionError:
                    if intento == 19:
                        raise
                    time.sleep(0.02)
            self._fsync_carpeta()
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)

    def _cargar(self, ruta: str):
        """None si no existe; el JSON si se lee; un `_Ilegible` (falsy, con huella y comienzo) si no."""
        try:
            with open(ruta, "rb") as f:
                crudo = f.read()
        except FileNotFoundError:
            return None
        except OSError:
            return _Ilegible(b"")
        try:
            return json.loads(crudo.decode("utf-8"))
        except ValueError:
            return _Ilegible(crudo)

    def _leer_crudo(self, clave):
        return self._cargar(self._ruta("c", hashlib.sha256(clave.encode("utf-8")).hexdigest()))

    def _guardar(self, clave, rec):
        # primero la clave y luego su ancla: si el proceso muere en medio, no coinciden y la clave queda en
        # «verificar» (cierra hacia el lado seguro); `conciliar` la reconstruye
        sha = hashlib.sha256(clave.encode("utf-8")).hexdigest()
        self._escribir(self._ruta("c", sha), rec)
        previos = rec.get("historiales_previos")
        if previos:                                    # copia aparte: sobrevive si el archivo de la clave se pierde
            self._escribir(self._ruta("h", sha), previos)
        self._escribir(self._ruta("a", sha), _ancla_de(rec))

    def _leer_previos(self, clave):
        datos = self._cargar(self._ruta("h", hashlib.sha256(clave.encode("utf-8")).hexdigest()))
        return datos if isinstance(datos, list) else None

    def _leer_ancla(self, clave):
        return self._cargar(self._ruta("a", hashlib.sha256(clave.encode("utf-8")).hexdigest()))

    def _leer_evento(self, evento):
        datos = self._cargar(self._ruta("e", evento.clave))
        if datos is None:
            return None
        if not isinstance(datos, dict) or not isinstance(datos.get("clave"), str):
            raise ErrorIntegracion("el archivo del evento está ilegible: no se envía nada; revisar a mano")
        return datos["clave"]

    def _guardar_evento(self, evento, clave):
        self._escribir(self._ruta("e", evento.clave), {"clave": clave, "evento": _lista_evento(evento)})

# --- Ejecutor de prueba ------------------------------------------------------------------------------------

@dataclass
class Informe:
    accion: str                      # exito | no_reintentar | verificar
    intentos: int
    motivo: str
    esperas_s: list = field(default_factory=list)
    decisiones: list = field(default_factory=list)
    resultado: Optional[Resultado] = None
    duplicado: bool = False          # True si no se envió nada porque la clave ya estaba completada
    fase: str = "envio"              # validacion | registro | envio: dónde se detuvo o se decidió
    clave: Optional[str] = None
    id_operacion: Optional[str] = None


def resultado_de_excepcion(exc: BaseException) -> Resultado:
    """Traduce las excepciones de red DURANTE el envío a un Resultado. Cierre por defecto: lo desconocido es
    incierto. Aquí no existe «solicitud inválida»: eso se decide en la fase de validación previa."""
    if isinstance(exc, urllib.error.HTTPError):        # antes que URLError: es una respuesta completa
        try:
            ra = interpretar_retry_after(exc.headers.get("Retry-After") if exc.headers is not None else None)
            return Resultado(estado=exc.code, retry_after_s=ra)
        except (ErrorIntegracion, AttributeError, TypeError):
            return Resultado(error="error_desconocido")  # código fuera de rango: cierre por defecto
        finally:
            try:
                exc.close()
            except Exception:  # noqa: BLE001
                pass
    if isinstance(exc, urllib.error.URLError):
        if isinstance(exc.reason, BaseException):
            return resultado_de_excepcion(exc.reason)
        return Resultado(error="error_desconocido")
    if isinstance(exc, ssl.SSLCertVerificationError):  # falla en el apretón TLS, antes de enviar la solicitud
        return Resultado(error="certificado_invalido")
    if isinstance(exc, ConnectionRefusedError):
        return Resultado(error="conexion_rechazada")   # el destino no llegó a aceptar la conexión
    if isinstance(exc, socket.gaierror):
        return Resultado(error="fallo_dns")            # ni siquiera se resolvió el destino
    if isinstance(exc, ConnectionResetError):          # incluye http.client.RemoteDisconnected
        return Resultado(error="conexion_reiniciada")  # momento desconocido: incierto
    if isinstance(exc, (TimeoutError, socket.timeout)):
        return Resultado(error="timeout_tras_enviar")
    if isinstance(exc, (ConnectionAbortedError, BrokenPipeError, EOFError)):
        return Resultado(error="corte_en_respuesta")
    # ValueError, http.client.InvalidURL y cualquier otra: pudieron ocurrir DESPUÉS del efecto -> incierto
    return Resultado(error="error_desconocido")


def _sin_efecto(res: Resultado, operacion: Operacion) -> bool:
    """True solo si el resultado DEMUESTRA que el destino no aplicó nada: conexión rechazada, DNS, certificado
    (todos antes de enviar) o un 4xx que la integración declaró en `rechazos_sin_efecto`. Cualquier otro
    estado (409, 410, 412, 429, 4xx no declarados, 5xx) puede responderse tras aplicar algo."""
    if res.estado is not None:
        return res.estado in operacion.rechazos_sin_efecto
    return res.error in ERRORES_ANTES_DE_ENVIAR or res.error == "certificado_invalido"


def ejecutar(enviar: Callable[[Operacion, int], Resultado], operacion: Operacion,
             registro: Optional[_RegistroBase] = None, dormir: Callable[[float], None] = lambda s: None,
             politica: Politica = POLITICA_POR_DEFECTO,
             validar: Optional[Callable[[Operacion], None]] = None,
             reloj: Callable[[], float] = time.monotonic) -> Informe:
    """Ejecuta `enviar(operacion, intento)` aplicando `decidir`. `enviar` es inyectable (sin red en pruebas) y
    devuelve un Resultado o lanza una excepción. `dormir` por defecto no espera.

    Fase 1, `validar(operacion)` (opcional): si lanza cualquier excepción, la solicitud es PERMANENTE
    («solicitud_invalida»), no se envía y no se toca el registro. Fase 2, envío: toda excepción que no sea una
    respuesta HTTP completa ni un error previo al envío es INCIERTA (ver `resultado_de_excepcion`)."""
    if not callable(enviar) or not callable(dormir) or not callable(reloj):
        raise ErrorIntegracion("enviar, dormir y reloj deben ser invocables")
    if validar is not None and not callable(validar):
        raise ErrorIntegracion("validar debe ser invocable")
    if not isinstance(operacion, Operacion):
        raise ErrorIntegracion("operacion inválida")
    clave, ident = operacion.clave, operacion.id_operacion

    if validar is not None:
        try:
            validar(operacion)
        except Exception as exc:  # noqa: BLE001 - no se vuelca el mensaje: podría llevar datos de la URL
            res = Resultado(error="solicitud_invalida")
            d = decidir(res, 1, operacion, politica)
            return Informe("no_reintentar", 0, f"validación previa: {type(exc).__name__}; no se envió nada",
                           decisiones=[d], resultado=res, fase="validacion", clave=clave, id_operacion=ident)

    rastrea = registro is not None and operacion.con_efecto
    if rastrea:
        if operacion.evento is None:
            raise ErrorIntegracion("con registro de claves, una operación con efecto exige `evento` (cliente + "
                                   "acción + id_evento): sin él no se puede detectar el mismo evento con otra clave")
        estado = registro.reservar(operacion)   # atómico; ErrorIntegracion si cambia la identidad o la clave
        token = getattr(estado, "token", None)  # único por intento: lo exige `finalizar`
        if estado == "completada":
            return Informe("exito", 0, "evento ya completado: no se reenvía", duplicado=True, fase="registro",
                           clave=clave, id_operacion=ident)
        if estado == "pendiente":
            return Informe("verificar", 0, "intento anterior incierto o en vuelo: conciliar (efecto confirmado "
                           "o no ocurrido) antes de repetir; la clave local no garantiza nada en el destino"
                           + (f"; {estado.detalle}" if getattr(estado, "detalle", "") else ""),
                           fase="registro", clave=clave, id_operacion=ident)

    informe = Informe("no_reintentar", 0, "", clave=clave, id_operacion=ident)
    todos_sin_efecto = True
    inicio = reloj()
    try:
        for intento in range(1, politica.max_intentos + 1):
            try:
                res = enviar(operacion, intento)
            except Exception as exc:  # noqa: BLE001 - toda excepción de envío se traduce; lo desconocido es incierto
                res = resultado_de_excepcion(exc)
            if not isinstance(res, Resultado):
                res = Resultado(error="error_desconocido")   # el envío ya empezó: respuesta ilegible = incierto
            sin_efecto = _sin_efecto(res, operacion)
            todos_sin_efecto = todos_sin_efecto and sin_efecto
            d = decidir(res, intento, operacion, politica)
            # Todo reintento tras un posible efecto (incierto O 5xx transitorio con garantía) debe caer dentro de la
            # ventana de retención declarada, contada desde el primer envío y con la espera pedida (Retry-After).
            if (d.accion == "reintentar" and operacion.garantia_clave is not None and operacion.con_efecto
                    and not sin_efecto
                    and (reloj() - inicio) + d.espera_s >= operacion.garantia_clave.ventana_retencion_s):
                d = Decision("verificar", 0.0, f"{res.estado or res.error}: el reintento (espera {d.espera_s:g}s) "
                             "caería fuera de la ventana de retención declarada "
                             f"({operacion.garantia_clave.ventana_retencion_s:g}s): conciliar antes de repetir",
                             Clase.INCIERTO)
            informe.intentos, informe.resultado, informe.motivo = intento, res, d.motivo
            informe.decisiones.append(d)
            if d.accion == "reintentar":
                informe.esperas_s.append(d.espera_s)
                dormir(d.espera_s)
                continue
            informe.accion = d.accion
            break
    except BaseException:
        if rastrea:      # un fallo propio a mitad (p. ej. Ctrl+C): la clave queda por verificar, nunca libre
            try:
                registro.finalizar(clave, exito=False, sin_efecto=False, token=token)
            except ErrorIntegracion:
                pass
        raise
    if rastrea:
        try:
            registro.finalizar(clave, exito=informe.accion == "exito",
                               sin_efecto=todos_sin_efecto and informe.accion == "no_reintentar", token=token)
        except ErrorIntegracion:
            # la reserva dejó de estar en vuelo (venció `abandono_s`): no se puede cerrar sola; queda por
            # verificar y solo `conciliar` con evidencia la saca de ahí
            informe.accion = "verificar"
            informe.motivo += ("; la reserva ya no estaba en vuelo (venció) o el registro no respondió: la clave queda "
                               "por verificar y solo conciliar con evidencia la libera")
            return informe
        # exito: completada. no_reintentar con todo sin efecto demostrado: libre. Lo demás sigue por verificar.
        if informe.accion == "no_reintentar" and not todos_sin_efecto:
            # un rechazo que no demuestra «sin efecto» (409, 429, 5xx agotados...) deja la clave por verificar
            informe.accion = "verificar"
            informe.motivo += "; la clave queda por verificar (no se demostró que no hubo efecto)"
    return informe
