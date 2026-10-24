"""Puertas de publicación (docs/politica-autonomia.md, sección «Puertas»)."""
from __future__ import annotations

from datetime import datetime, timedelta

from .politica import ETAPA_NIVEL_MAXIMO, Decision, permitir

VIGENCIA_RESPALDO = timedelta(hours=24)


def puede_publicar(
    politica: dict,
    cambio: dict,
    autorizacion: dict | None,
    respaldo: dict | None,
    hash_vigente: str | None,
    evaluacion: dict | None,
    reversion: dict | None,
    ahora: datetime,
    etapa_maxima: int = ETAPA_NIVEL_MAXIMO,
) -> Decision:
    """Comprueba TODAS las puertas; devuelve la primera que falla.

    cambio:      {"recursos": [...]}  recursos que el cambio modifica
    respaldo:    {"tomado": datetime, "hash": str, "recursos": [...]}
    evaluacion:  {"aprobado": bool, "recursos": [...]}
    reversion:   {"tipo": "api"|"manual", "responsable": str, "verificada": bool}
    """
    recursos = cambio.get("recursos") or []
    if not recursos:
        return Decision(False, "el cambio no declara recursos")

    # 1-2. Autorización y alcance (por recurso), más nivel y etapa.
    for recurso in recursos:
        d = permitir(politica, "publicacion", recurso, autorizacion, etapa_maxima)
        if not d:
            return d
    if autorizacion.get("vence") and ahora > autorizacion["vence"]:
        return Decision(False, "la autorización está vencida")

    # 3. Respaldo reciente que cubra los recursos.
    if not respaldo:
        return Decision(False, "no hay respaldo de la configuración vigente")
    if ahora - respaldo["tomado"] > VIGENCIA_RESPALDO:
        return Decision(False, "el respaldo tiene más de 24 h")
    if not set(recursos) <= set(respaldo.get("recursos", [])):
        return Decision(False, "el respaldo no cubre todos los recursos del cambio")

    # 4. Nadie cambió la configuración después del respaldo.
    if not hash_vigente or hash_vigente != respaldo.get("hash"):
        return Decision(False, "la versión vigente difiere del respaldo (o no se pudo leer)")

    # 5. Pruebas aprobadas para estos recursos.
    if not evaluacion or evaluacion.get("aprobado") is not True:
        return Decision(False, "la evaluación no está aprobada")
    if not set(recursos) <= set(evaluacion.get("recursos", [])):
        return Decision(False, "la evaluación no cubre todos los recursos del cambio")

    # 6. Reversión real.
    if not reversion or not reversion.get("verificada"):
        return Decision(False, "no hay procedimiento de reversión verificado")
    if reversion.get("tipo") == "manual" and not reversion.get("responsable"):
        return Decision(False, "la reversión manual no tiene responsable")

    return Decision(True, "todas las puertas de publicación se cumplen")
