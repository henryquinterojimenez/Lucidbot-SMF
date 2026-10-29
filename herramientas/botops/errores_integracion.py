"""Clasificación de errores de integración y decisión de reintento (T-20261029-09, cliente: comun).

PRUEBA LOCAL, NO UNA INTEGRACIÓN REAL: no abre conexiones ni conoce ningún destino. Es la lógica pura que
una integración futura aplicaría antes de repetir una solicitud; el envío real lo inyecta quien la use.

Por qué existe: en n8n 2.45.5 local, `retryOnFail` con `maxTries` 3 reintentó también un 404 (3 solicitudes,
docs/n8n-pruebas-local.md §12). Eso demuestra el mecanismo, no que sea apropiado para producción. Aquí se
decide ANTES de reintentar según el tipo de error y si la operación es idempotente.

Clases
- TRANSITORIO: 408, 425, 429, 500, 502, 503, 504, conexión rechazada (ConnectionRefusedError) y fallo de
  DNS (socket.gaierror), errores claramente previos al envío. Admite reintentos limitados (máximo de
  intentos, espera exponencial con tope, Retry-After con su propio tope).
  Excepción: 500, 502, 503 y 504 en una operación NO idempotente son INCIERTOS (pudo ejecutarse).
- PERMANENTE: 400, 401, 403, 404, 405, 409, 410, 413, 415, 422 y cualquier otro 4xx (y 3xx). Sin reintento
  automático, salvo códigos declarados por la operación en `excepciones_reintento` con su motivo.
- urllib: un `urllib.error.HTTPError` es una respuesta HTTP completa: se clasifica por `e.code` y su
  Retry-After, igual que un Resultado(estado=...). Un `URLError` se desenvuelve (`reason`): rechazada o DNS
  = TRANSITORIO seguro; timeout o reinicio = INCIERTO. Certificado SSL inválido y URL inválida
  (`http.client.InvalidURL`, `ValueError`) son PERMANENTES y no se reintentan.
- INCIERTO: tiempo agotado, conexión reiniciada o cortada (ConnectionResetError, incluido
  http.client.RemoteDisconnected: no se sabe si ocurrió antes o después de aplicar el efecto), otros 5xx y
  5xx en no idempotentes.
  Idempotente (GET, HEAD, OPTIONS, o con clave que el destino acepta): se reintenta con la MISMA clave y
  con tope. No idempotente: «verificar» (conciliar antes de repetir). PUT, PATCH y DELETE se tratan como
  no idempotentes por prudencia (en teoría PUT y DELETE lo son, pero no se supone del destino).
- Retry-After mayor que el tope (`retry_after_tope_s`): no se adelanta el reintento; la decisión es
  «no_reintentar» con `espera_s` igual a lo pedido, para que lo decida quien orquesta.

Vocabulario alineado con herramientas/botops/supervisor.py (avisos):
- decisión «verificar»            <-> estado de aviso «verificar» (resultado incierto; lo concilia una persona).
- TRANSITORIO / «reintentar»      <-> EnvioNoRealizado (el mensaje no salió; se reintenta con tope).
- PERMANENTE / «no_reintentar»    <-> EnvioRequiereCorreccion («requiere_correccion»).
Este módulo no importa el supervisor ni cambia su comportamiento.
"""
from __future__ import annotations

import enum
import hashlib
import http.client
import math
import socket
import ssl
import urllib.error
from dataclasses import dataclass, field
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone
from typing import Callable, Mapping, Optional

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
# La solicitud no se puede enviar tal como está (URL o certificado inválidos): repetirla no lo arregla.
ERRORES_PERMANENTES = ("solicitud_invalida", "certificado_invalido")
ERRORES_DE_RED = ERRORES_ANTES_DE_ENVIAR + ERRORES_TRAS_ENVIAR + ERRORES_PERMANENTES

ESTADOS_TRANSITORIOS_SEGUROS = frozenset({408, 425, 429})   # el destino declara que no procesó la solicitud
ESTADOS_TRANSITORIOS_DUDOSOS = frozenset({500, 502, 503, 504})  # transitorios solo si es idempotente
ESTADOS_PERMANENTES = frozenset({400, 401, 403, 404, 405, 409, 410, 413, 415, 422})
METODOS_IDEMPOTENTES = frozenset({"GET", "HEAD", "OPTIONS"})
METODOS = METODOS_IDEMPOTENTES | {"POST", "PUT", "PATCH", "DELETE"}


class ErrorIntegracion(ValueError):
    """Entrada inválida (resultado, operación, intento o política)."""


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
class Operacion:
    """Qué se intenta. `clave` es la clave de idempotencia; `destino_acepta_clave` indica que el destino la
    honra (declarado por la integración, no supuesto)."""
    metodo: str
    clave: Optional[str] = None
    destino_acepta_clave: bool = False
    excepciones_reintento: Mapping[int, str] = field(default_factory=dict)

    def __post_init__(self):
        if not isinstance(self.metodo, str) or self.metodo.upper() not in METODOS:
            raise ErrorIntegracion(f"método no admitido: {self.metodo!r}")
        if self.clave is not None and (not isinstance(self.clave, str) or not self.clave.strip()):
            raise ErrorIntegracion("la clave de idempotencia debe ser un texto no vacío")
        if self.destino_acepta_clave and not self.clave:
            raise ErrorIntegracion("destino_acepta_clave exige una clave")
        for codigo, motivo in dict(self.excepciones_reintento).items():
            if isinstance(codigo, bool) or not isinstance(codigo, int) or not (
                    codigo in ESTADOS_PERMANENTES or 400 <= codigo <= 499):
                raise ErrorIntegracion(f"solo se puede excepcionar un 4xx permanente, no {codigo!r}")
            if not isinstance(motivo, str) or len(motivo.strip()) < 10:
                raise ErrorIntegracion(f"la excepción {codigo} exige un motivo documentado (10+ caracteres)")

    @property
    def idempotente(self) -> bool:
        return self.metodo.upper() in METODOS_IDEMPOTENTES or bool(self.clave and self.destino_acepta_clave)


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
    if e in ESTADOS_TRANSITORIOS_SEGUROS:
        return Clase.TRANSITORIO
    if e in ESTADOS_TRANSITORIOS_DUDOSOS:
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
        if operacion.clave and not operacion.destino_acepta_clave:
            motivo = f"{ref}: resultado incierto; el destino no acepta la clave; conciliar antes de repetir"
        else:
            motivo = f"{ref}: resultado incierto en operación no idempotente sin clave; conciliar antes de repetir"
        return Decision("verificar", 0.0, motivo, clase)
    if agotado:
        return Decision("no_reintentar", 0.0, f"{ref}: incierto, límite de {politica.max_intentos} "
                        "intentos agotado", clase)
    misma = " con la misma clave" if operacion.clave else ""
    return _decision_reintento(resultado, intento, politica,
                               f"{ref}: incierto pero idempotente; se reintenta{misma}", clase)


# --- Idempotencia ------------------------------------------------------------------------------------------

def clave_idempotencia(cliente: str, accion: str, id_evento: str) -> str:
    """Clave determinista por evento: sha256 de cliente + acción + id del evento (con prefijo de longitud,
    para que ("a","bc") y ("ab","c") no coincidan). No contiene datos legibles del evento."""
    partes = []
    for nombre, v in (("cliente", cliente), ("accion", accion), ("id_evento", id_evento)):
        if not isinstance(v, str) or not v.strip():
            raise ErrorIntegracion(f"{nombre} debe ser un texto no vacío")
        partes.append(f"{len(v.encode('utf-8'))}:{v}")
    return hashlib.sha256("|".join(partes).encode("utf-8")).hexdigest()


class RegistroClaves:
    """Claves ya completadas (efecto confirmado) y claves por verificar. En memoria: una integración real
    necesitaría persistirlo; aquí solo se prueba la lógica."""

    def __init__(self):
        self._completadas: dict[str, str] = {}
        self._por_verificar: set[str] = set()

    def completada(self, clave: str) -> bool:
        return clave in self._completadas

    def por_verificar(self, clave: str) -> bool:
        return clave in self._por_verificar

    def marcar_completada(self, clave: str, referencia: str = "") -> None:
        self._completadas[clave] = referencia
        self._por_verificar.discard(clave)

    def marcar_por_verificar(self, clave: str) -> None:
        if clave not in self._completadas:
            self._por_verificar.add(clave)

    def conciliar(self, clave: str, efecto_ocurrio: bool) -> None:
        """Decisión humana tras comprobar el destino: con efecto, queda completada; sin efecto, se libera."""
        if clave not in self._por_verificar:
            raise ErrorIntegracion("esa clave no está pendiente de verificación")
        if efecto_ocurrio:
            self.marcar_completada(clave, "conciliada")
        else:
            self._por_verificar.discard(clave)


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


def resultado_de_excepcion(exc: BaseException) -> Resultado:
    """Traduce las excepciones habituales de red a un Resultado (cierre por defecto: lo desconocido es incierto)."""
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
        motivo = str(exc.reason).lower()
        if motivo.startswith(("unknown url type", "no host given")):
            return Resultado(error="solicitud_invalida")
        return Resultado(error="error_desconocido")
    if isinstance(exc, ssl.SSLCertVerificationError):  # antes que ValueError, de la que también hereda
        return Resultado(error="certificado_invalido")
    if isinstance(exc, (http.client.InvalidURL, ValueError)):
        return Resultado(error="solicitud_invalida")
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
    return Resultado(error="error_desconocido")


def ejecutar(enviar: Callable[[Operacion, int], Resultado], operacion: Operacion,
             registro: Optional[RegistroClaves] = None, dormir: Callable[[float], None] = lambda s: None,
             politica: Politica = POLITICA_POR_DEFECTO) -> Informe:
    """Ejecuta `enviar(operacion, intento)` aplicando `decidir`. `enviar` es inyectable (sin red en pruebas) y
    devuelve un Resultado o lanza una excepción de red. `dormir` por defecto no espera."""
    if not callable(enviar) or not callable(dormir):
        raise ErrorIntegracion("enviar y dormir deben ser invocables")
    if not isinstance(operacion, Operacion):
        raise ErrorIntegracion("operacion inválida")
    clave = operacion.clave
    if registro is not None and clave:
        if registro.completada(clave):
            return Informe("exito", 0, "evento ya completado: no se reenvía", duplicado=True)
        if registro.por_verificar(clave) and not operacion.idempotente:
            return Informe("verificar", 0, "intento anterior incierto sin garantía de idempotencia: "
                           "conciliar antes de repetir")
    informe = Informe("no_reintentar", 0, "")
    for intento in range(1, politica.max_intentos + 1):
        try:
            res = enviar(operacion, intento)
        except Exception as exc:  # noqa: BLE001 - toda excepción de envío se traduce; lo desconocido es incierto
            res = resultado_de_excepcion(exc)
        if not isinstance(res, Resultado):
            raise ErrorIntegracion("enviar debe devolver un Resultado")
        d = decidir(res, intento, operacion, politica)
        informe.intentos, informe.resultado, informe.motivo = intento, res, d.motivo
        informe.decisiones.append(d)
        if d.accion == "reintentar":
            informe.esperas_s.append(d.espera_s)
            dormir(d.espera_s)
            continue
        informe.accion = d.accion
        break
    if registro is not None and clave:
        if informe.accion == "exito":
            registro.marcar_completada(clave)
        elif informe.accion == "verificar" or (informe.resultado is not None
                                                and clasificar(informe.resultado, operacion) is Clase.INCIERTO):
            registro.marcar_por_verificar(clave)
    return informe
