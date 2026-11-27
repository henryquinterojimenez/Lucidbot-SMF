"""Política de autonomía aplicada en código (docs/politica-autonomia.md).

Toda operación externa de un conector debe pasar por `permitir()` antes de
ejecutarse. Es una lista blanca: una operación desconocida se rechaza.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass

# Etapa global del proyecto: ningún cliente puede operar por encima de este
# nivel, aunque su politica.json diga otra cosa. Subirlo exige decisión en
# docs/decisiones/ y cambio manual aquí.
ETAPA_NIVEL_MAXIMO = 2

NIVEL_MINIMO = {
    "lectura_documentacion": 1,
    "lectura_datos": 1,
    "escritura_local": 1,
    "prueba_sintetica": 2,
    "prueba_sandbox": 2,
    # ADR 0018 (Henry, 2026-11-24): crear, editar y compartir una hoja de cálculo de trabajo de TICDS
    # en Google Drive, solo si el recurso está declarado en «recursos_hojas» del cliente.
    "hoja_trabajo": 2,
    "escritura_externa": 3,
    "envio_mensaje": 3,
    "publicacion": 3,
    "campana": 3,
    "monitoreo_programado": 3,
    # Aviso interno de cierre de ronda (H11, opción B, R-20261024-08): solo en el ámbito «comun»,
    # solo con remitente y destinatario fijos y con las condiciones de _validar_aviso().
    "aviso_cierre_ronda": 2,
}

# Política del ámbito interno del proyecto (no es un cliente): solo admite el aviso de ronda.
POLITICA_INTERNA = {"cliente": "comun", "nivel": 2}
# H2/H11: remitente corporativo y destinatario autorizados por Henry, como SHA-256 de la dirección en
# minúsculas (evita publicar correos personales en Git; un hash de correo se puede adivinar).
AVISO_REMITENTES = {"4a6ce39a8a47ef92b6673196476f9becd93363274d32c5c72b39e79e351284ff"}
AVISO_DESTINOS = {"2161c00284111bbebecbece7db1128e543dc5d03c719d26dea12df150139978b"}
# Ningún otro campo: ni copias, ni adjuntos, ni HTML, ni hilos.
AVISO_CAMPOS = {"remitente", "destinatario", "asunto", "cuerpo", "ronda", "intento"}
# Único campo opcional: el nombre visible del remitente, solo uno de la lista que fijó Henry
# (R-20261025-01: «TIC Digital Services»). Vacío o ausente: sin nombre visible.
AVISO_OPCIONALES = {"nombre_remitente"}
AVISO_NOMBRES_VISIBLES = {"TIC Digital Services"}
# Igual que el supervisor: un intento más sus reintentos (LIMITES["reintentos_aviso"] = 2).
AVISO_MAX_INTENTOS = 3
_RONDA = re.compile(r"^R-\d{8}-\d{2}$")
_DIRECCION = re.compile(r"^[^@\s,;<>\"']+@[^@\s,;<>\"']+\.[A-Za-z]{2,}$")
# Identificadores que el supervisor protege de la redacción (ids de ronda y nombres fechados).
_PROTEGIDO = re.compile(r"\bR-\d{8}-\d{2}\b|\b\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\b")
# Lo que _PROTEGIDO ocultaría a la redacción: un correo o 7+ dígitos (teléfono, cédula) pegados a una fecha.
_PEGADO_A_FECHA = re.compile(r"\b\d{4}-\d{2}-\d{2}-[A-Za-z0-9._%+-]*(?:@|\d{7,})")

SIEMPRE_PROHIBIDAS = {
    "sql_libre",
    "siesa_escritura",
    "cruce_clientes",
    "exponer_secreto",
    "cambiar_politica",
}

# Operaciones de nivel 3 que exigen una autorización con alcance.
REQUIEREN_AUTORIZACION = {op for op, n in NIVEL_MINIMO.items() if n >= 3}


@dataclass(frozen=True)
class Decision:
    permitido: bool
    motivo: str

    def __bool__(self) -> bool:  # permite `if permitir(...):`
        return self.permitido


def nivel_efectivo(politica: dict, etapa_maxima: int = ETAPA_NIVEL_MAXIMO) -> int:
    nivel = politica.get("nivel")
    if not isinstance(nivel, int) or nivel not in (1, 2, 3):
        raise ValueError(f"nivel inválido en política: {nivel!r}")
    return min(nivel, etapa_maxima)


def permitir(
    politica: dict,
    operacion: str,
    recurso: str | None = None,
    autorizacion: dict | None = None,
    etapa_maxima: int = ETAPA_NIVEL_MAXIMO,
    mensaje: dict | None = None,
    registro=None,
) -> Decision:
    """Decide si `operacion` está permitida para el cliente de `politica`.
    `mensaje` y `registro` solo se usan en «aviso_cierre_ronda»: el aviso completo que se va a enviar
    y el supervisor cuyo registro persistente lo respalda (resumen, asunto, estado e intentos)."""
    if operacion in SIEMPRE_PROHIBIDAS:
        return Decision(False, f"'{operacion}' está prohibida en cualquier nivel")
    if operacion not in NIVEL_MINIMO:
        return Decision(False, f"operación desconocida '{operacion}' (lista blanca)")
    if operacion in politica.get("operaciones_deshabilitadas", []):
        return Decision(False, f"'{operacion}' deshabilitada en la política del cliente")

    nivel = nivel_efectivo(politica, etapa_maxima)
    requerido = NIVEL_MINIMO[operacion]
    if nivel < requerido:
        return Decision(
            False,
            f"'{operacion}' requiere nivel {requerido}; nivel efectivo {nivel} "
            f"(cliente {politica.get('nivel')}, etapa {etapa_maxima})",
        )

    if operacion == "aviso_cierre_ronda":
        if politica.get("cliente") != POLITICA_INTERNA["cliente"]:
            return Decision(False, "'aviso_cierre_ronda' solo existe en el ámbito interno «comun», no para un cliente")
        error = _validar_aviso(mensaje) or _contrastar_con_registro(mensaje, registro)
        if error:
            return Decision(False, error)

    if operacion == "prueba_sandbox" and recurso not in politica.get("recursos_sandbox", []):
        return Decision(False, f"'{recurso}' no está declarado como sandbox del cliente")

    if operacion == "hoja_trabajo" and recurso not in politica.get("recursos_hojas", []):
        return Decision(False, f"'{recurso}' no está declarado en recursos_hojas del cliente")

    if operacion in REQUIEREN_AUTORIZACION:
        error = _validar_autorizacion(politica, operacion, recurso, autorizacion)
        if error:
            return Decision(False, error)

    return Decision(True, f"permitido en nivel {nivel}")


def _huella(direccion: str) -> str:
    return hashlib.sha256(direccion.strip().lower().encode("utf-8")).hexdigest()


def _contrastar_con_registro(m: dict, registro) -> str | None:
    """El aviso tiene que ser exactamente el que respalda el registro persistente del supervisor:
    asunto y aviso estructurado (resumen_aviso) generados desde la ronda, aviso en «enviando» (avisar() no lo pone así si ya se
    envió, falló o está por verificar) e intento igual al registrado. La marca atómica por intento la
    crea quien envía justo antes de conectar, porque una marca existente es un resultado incierto que
    no debe tratarse como rechazo."""
    if registro is None:
        return "el aviso de ronda necesita el registro del supervisor para contrastarlo"
    ronda = m["ronda"]
    try:
        aviso = registro.d["avisos"][ronda]
        asunto, resumen = registro.asunto_aviso(ronda), registro.resumen_aviso(ronda)
    except Exception:  # noqa: BLE001 - registro ausente o ilegible: no se envía
        return "el registro del supervisor no tiene ese aviso preparado"
    if aviso.get("estado") != "enviando":
        return f"el registro no tiene el aviso de {ronda} en «enviando» (está «{aviso.get('estado')}»)"
    if m["intento"] != aviso.get("intentos"):
        return "el intento no coincide con el registrado por el supervisor"
    if m["asunto"] != asunto:
        return "el asunto no es el que genera el supervisor para esa ronda"
    if m["cuerpo"].replace("\r\n", "\n").strip() != resumen.strip():
        return "el cuerpo no es el resumen generado desde el registro de esa ronda (resumen_aviso)"
    return None


def _validar_aviso(m) -> str | None:
    """Condiciones propias del mensaje del aviso de cierre de ronda; _contrastar_con_registro()
    comprueba después que coincide con el registro persistente del supervisor."""
    if not isinstance(m, dict):
        return "el aviso de ronda necesita el mensaje completo"
    sobran = sorted(set(m) - AVISO_CAMPOS - AVISO_OPCIONALES)
    if sobran:
        return ("el aviso solo admite remitente, nombre visible, destinatario, asunto, cuerpo, ronda e intento "
                "(sobra: " + ", ".join(sobran) + ")")
    faltan = sorted(AVISO_CAMPOS - set(m))
    if faltan:
        return "al aviso le falta: " + ", ".join(faltan)
    remitente, destinatario = m["remitente"], m["destinatario"]
    if not isinstance(remitente, str) or not _DIRECCION.match(remitente.strip()) or _huella(remitente) not in AVISO_REMITENTES:
        return "remitente no autorizado para el aviso de ronda (solo el corporativo de H2/H11)"
    if not isinstance(destinatario, str) or not _DIRECCION.match(destinatario.strip()) or _huella(destinatario) not in AVISO_DESTINOS:
        return "destinatario no autorizado para el aviso de ronda (uno solo, el de H2/H11)"
    nombre_visible = m.get("nombre_remitente") or ""
    if nombre_visible and (not isinstance(nombre_visible, str) or nombre_visible not in AVISO_NOMBRES_VISIBLES):
        return "nombre visible del remitente no autorizado (solo el fijado por Henry)"
    ronda = m["ronda"]
    if not isinstance(ronda, str) or not _RONDA.match(ronda):
        return "ronda inválida"
    asunto, cuerpo = m["asunto"], m["cuerpo"]
    if not isinstance(asunto, str) or not asunto.startswith(f"[TICDS BotOps] Ronda {ronda}:") or "\n" in asunto:
        return "el asunto debe ser «[TICDS BotOps] Ronda <ronda>: …» en una línea"
    if not isinstance(cuerpo, str) or not cuerpo.strip() or len(cuerpo) > 100_000:
        return "el cuerpo debe ser texto no vacío (máximo 100 000 caracteres)"
    if not isinstance(m["intento"], int) or isinstance(m["intento"], bool) or not 1 <= m["intento"] <= AVISO_MAX_INTENTOS:
        return f"intento inválido: entre 1 y {AVISO_MAX_INTENTOS}, según el registro persistente del supervisor"
    from .redaccion import redactar
    for nombre, texto in (("asunto", asunto), ("cuerpo", cuerpo)):
        if _PEGADO_A_FECHA.search(texto):
            return f"el {nombre} lleva un correo o una cifra larga pegados a un nombre fechado; no se envía"
        sin_ids = _PROTEGIDO.sub("", texto)
        if redactar(sin_ids) != sin_ids:
            return f"el {nombre} contiene datos que la redacción ocultaría (secretos, correos o teléfonos); no se envía"
    return None


def _validar_autorizacion(politica, operacion, recurso, autorizacion) -> str | None:
    if not autorizacion:
        return f"'{operacion}' requiere autorización previa"
    if autorizacion.get("cliente") != politica.get("cliente"):
        return "la autorización pertenece a otro cliente"
    if autorizacion.get("aprobador") not in politica.get("aprobadores", []):
        return "el aprobador no figura en la política del cliente"
    if operacion not in autorizacion.get("operaciones", []):
        return f"la autorización no cubre '{operacion}'"
    if recurso not in autorizacion.get("recursos", []):
        return f"el recurso '{recurso}' está fuera del alcance autorizado"
    return None
