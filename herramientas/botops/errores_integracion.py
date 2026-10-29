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
- La clave se marca «por verificar» ANTES de enviar (comprobar y marcar es atómico: `reservar`, bajo bloqueo
  entre hilos de un proceso) y solo se libera si TODO lo observado demuestra que no hubo efecto: conexión
  rechazada, DNS, certificado, o un 4xx de {400, 401, 403, 404, 405, 413, 415, 422} que la integración declaró
  en `Operacion.rechazos_sin_efecto`. 409, 410, 412, 429, otros 4xx y 5xx no liberan (pudieron responderse tras
  aplicar algo): el informe queda en «verificar». Un fallo del propio proceso a mitad deja la clave pendiente.
- Una clave «por verificar» no se reenvía hasta `conciliar(clave, efecto_ocurrio=True|False)`; el booleano
  es obligatorio y estricto. Con True queda completada; con False se libera conservando su identidad.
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

import enum
import hashlib
import http.client
import math
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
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


class RegistroClaves:
    """Claves completadas (efecto confirmado), por verificar (en vuelo o inciertas) e identidad de cada una
    (evento + id de operación). En memoria: una integración real necesitaría persistirlo; aquí solo se prueba
    la lógica. Seguro entre hilos de UN proceso (un RLock cubre comprobar y marcar, ver `reservar`); no
    coordina varios procesos: eso exigiría persistencia con bloqueo."""

    def __init__(self):
        self._lock = threading.RLock()
        self._completadas: dict[str, str] = {}
        self._por_verificar: set[str] = set()
        self._identidad: dict[str, tuple] = {}      # clave -> (evento, id_operacion), fijada en el primer envío
        self._evento_clave: dict[Evento, str] = {}  # evento -> la única clave con la que se envía

    def completada(self, clave: str) -> bool:
        return clave in self._completadas

    def por_verificar(self, clave: str) -> bool:
        return clave in self._por_verificar

    def identidad(self, clave: str):
        """(evento, id_operacion) fijados para la clave, o None si nunca se envió."""
        return self._identidad.get(clave)

    def _marcar_completada(self, clave: str, referencia: str = "") -> None:
        with self._lock:
            self._completadas[clave] = referencia
            self._por_verificar.discard(clave)

    def finalizar(self, clave: str, exito: bool, sin_efecto: bool) -> None:
        """Cierre de una operación que `reservar` dejó en vuelo. Exige que la clave esté «por verificar» (en
        vuelo) y no completada; si no, ErrorIntegracion. `exito`: queda completada. `sin_efecto` (demostrado):
        se libera. Cualquier otro caso queda por verificar hasta `conciliar`. No hay otra forma pública de
        completar o liberar una clave."""
        if not isinstance(exito, bool) or not isinstance(sin_efecto, bool) or (exito and sin_efecto):
            raise ErrorIntegracion("finalizar exige exito y sin_efecto booleanos y no simultáneos")
        with self._lock:
            if clave in self._completadas or clave not in self._por_verificar:
                raise ErrorIntegracion("la clave no está en vuelo (reservada): no se puede finalizar")
            if exito:
                self._marcar_completada(clave)
            elif sin_efecto:
                self._por_verificar.discard(clave)

    def reservar(self, operacion: Operacion) -> str:
        """Atómico (bajo bloqueo): admite la identidad y, si la clave está libre, la marca «por verificar» ANTES
        de enviar. Devuelve «completada», «pendiente» (por verificar o en vuelo: no se reenvía) o «reservada»
        (esta llamada puede enviar). Si el proceso falla a mitad, la clave queda pendiente, nunca libre."""
        with self._lock:
            self.admitir(operacion)
            if operacion.clave in self._completadas:
                return "completada"
            if operacion.clave in self._por_verificar:
                return "pendiente"
            self._por_verificar.add(operacion.clave)
            return "reservada"

    def operacion(self, evento: Evento, metodo: str, garantia_clave: Optional[GarantiaClave] = None,
                  rechazos_sin_efecto=()) -> Operacion:
        """Operación para `evento` con la clave ÚNICA vigente en el registro: la derivada del evento o, si hubo
        `autorizar_clave_nueva`, la autorizada. Es la forma de reintentar tras autorizar una clave nueva."""
        with self._lock:
            op = Operacion(metodo, evento=evento, garantia_clave=garantia_clave,
                           rechazos_sin_efecto=rechazos_sin_efecto)
            vigente = self._evento_clave.get(evento)
            if vigente is not None and vigente != op.clave:
                object.__setattr__(op, "clave", vigente)
                object.__setattr__(op, "id_operacion", "op-" + vigente[:16])
            return op

    def admitir(self, operacion: Operacion) -> None:
        """Comprueba (y fija la primera vez) la identidad de la operación; lanza ErrorIntegracion si cambia."""
        with self._lock:
            self._admitir(operacion)

    def _admitir(self, operacion: Operacion) -> None:
        clave, ident = operacion.clave, (operacion.evento, operacion.id_operacion)
        previa = self._identidad.get(clave)
        if previa is not None and previa != ident:
            raise ErrorIntegracion("la clave ya se usó con otra identidad de operación (evento o id distintos): "
                                   "se rechaza para no duplicar sin darse cuenta")
        if operacion.evento is not None:
            otra = self._evento_clave.get(operacion.evento)
            if otra is not None and otra != clave:
                raise ErrorIntegracion("ese evento ya se envió con otra clave: se rechaza; solo "
                                       "autorizar_clave_nueva (con motivo escrito) permite cambiarla")
        self._identidad[clave] = ident
        if operacion.evento is not None:
            self._evento_clave[operacion.evento] = clave

    def conciliar(self, clave: str, efecto_ocurrio: bool, evidencia: str = "") -> None:
        """Decisión humana tras comprobar el destino. `efecto_ocurrio` es obligatorio y debe ser True o False
        (no un valor «parecido»): con efecto queda completada; sin efecto se libera conservando su identidad
        para que el reintento manual use la misma clave e id de operación."""
        if efecto_ocurrio is not True and efecto_ocurrio is not False:
            raise ErrorIntegracion("conciliar exige indicar si el efecto ocurrió: True (confirmado) o False "
                                   "(no ocurrido)")
        with self._lock:
            if clave not in self._por_verificar:
                raise ErrorIntegracion("esa clave no está pendiente de verificación")
            if efecto_ocurrio:
                self._marcar_completada(clave, evidencia.strip() if isinstance(evidencia, str) and evidencia.strip()
                                       else "conciliada")
            else:
                self._por_verificar.discard(clave)

    def autorizar_clave_nueva(self, evento: Evento, clave_nueva: str, motivo: str) -> None:
        """Confirmación explícita para enviar el MISMO evento con OTRA clave. Exige motivo escrito y que la
        clave anterior no esté completada ni pendiente (conciliada antes como «no ocurrido»)."""
        if not isinstance(evento, Evento) or not isinstance(clave_nueva, str) or not clave_nueva.strip():
            raise ErrorIntegracion("evento o clave nueva inválidos")
        if not isinstance(motivo, str) or len(motivo.strip()) < 10:
            raise ErrorIntegracion("cambiar la clave de un evento exige un motivo escrito (10+ caracteres)")
        with self._lock:
            anterior = self._evento_clave.get(evento)
            if anterior is None:
                raise ErrorIntegracion("ese evento no se ha enviado: no hay clave que cambiar")
            if anterior in self._completadas or anterior in self._por_verificar:
                raise ErrorIntegracion("la clave anterior está completada o por verificar: concilíala antes")
            if clave_nueva in self._identidad:
                raise ErrorIntegracion("esa clave ya se usó: debe ser una clave nueva")
            # desde aquí es la ÚNICA clave aceptable para el evento (se obtiene con `RegistroClaves.operacion`)
            self._evento_clave[evento] = clave_nueva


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
             registro: Optional[RegistroClaves] = None, dormir: Callable[[float], None] = lambda s: None,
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
        if estado == "completada":
            return Informe("exito", 0, "evento ya completado: no se reenvía", duplicado=True, fase="registro",
                           clave=clave, id_operacion=ident)
        if estado == "pendiente":
            return Informe("verificar", 0, "intento anterior incierto o en vuelo: conciliar (efecto confirmado "
                           "o no ocurrido) antes de repetir; la clave local no garantiza nada en el destino",
                           fase="registro", clave=clave, id_operacion=ident)

    informe = Informe("no_reintentar", 0, "", clave=clave, id_operacion=ident)
    todos_sin_efecto = True
    inicio = reloj()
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
    if rastrea:
        registro.finalizar(clave, exito=informe.accion == "exito",
                           sin_efecto=todos_sin_efecto and informe.accion == "no_reintentar")
        # exito: completada. no_reintentar con todo sin efecto demostrado: liberada. Lo demás sigue pendiente.
        if informe.accion == "no_reintentar" and not todos_sin_efecto:
            # un rechazo que no demuestra «sin efecto» (409, 429, 5xx agotados...) deja la clave pendiente
            informe.accion = "verificar"
            informe.motivo += "; la clave queda por verificar (no se demostró que no hubo efecto)"
        # en cualquier caso no liberado, la clave queda por verificar hasta conciliar
    return informe
