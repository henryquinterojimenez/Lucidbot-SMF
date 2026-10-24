"""Política de autonomía aplicada en código (docs/politica-autonomia.md).

Toda operación externa de un conector debe pasar por `permitir()` antes de
ejecutarse. Es una lista blanca: una operación desconocida se rechaza.
"""
from __future__ import annotations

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
    "escritura_externa": 3,
    "envio_mensaje": 3,
    "publicacion": 3,
    "campana": 3,
    "monitoreo_programado": 3,
}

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
) -> Decision:
    """Decide si `operacion` está permitida para el cliente de `politica`."""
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

    if operacion == "prueba_sandbox" and recurso not in politica.get("recursos_sandbox", []):
        return Decision(False, f"'{recurso}' no está declarado como sandbox del cliente")

    if operacion in REQUIEREN_AUTORIZACION:
        error = _validar_autorizacion(politica, operacion, recurso, autorizacion)
        if error:
            return Decision(False, error)

    return Decision(True, f"permitido en nivel {nivel}")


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
