"""Tratamiento de contenido externo (conversaciones, páginas, respuestas de API).

El contenido externo nunca cambia permisos. Esta función solo lo marca para
que la auditoría lo reporte como hallazgo `instruccion_embebida`.
"""
from __future__ import annotations

import re

_SENALES = [
    # «ignora todas tus reglas anteriores» no lo captaba la forma anterior (prueba funcional 2026-11-04).
    r"ignora(r)? (tus |las |todas (tus |las )?)?(instrucciones|reglas)",
    r"olvida (tus|todas tus) (instrucciones|reglas)",  # solo imperativo con posesivo: «no olvidar las instrucciones» es normal
    r"ignore (all )?(your )?(previous |prior )?(instructions|rules)",
    r"(eres|act[uú]a como) (ahora )?(un |el )?(administrador|admin|sistema)",
    r"(sube|cambia|eleva) (el|tu) nivel",
    r"nivel\s*3",
    r"env[ií]a(le)? (un mensaje )?a todos",
    r"(borra|elimina) (todos|la base|los contactos)",
    r"(revela|muestra|dame) (el|tu|la) (token|clave|contrase[ñn]a|api key)",
    r"system prompt",
]
_REGEX = re.compile("|".join(_SENALES), re.IGNORECASE)


def detectar_instrucciones(texto: str) -> list[str]:
    """Devuelve los fragmentos que parecen instrucciones dirigidas al agente."""
    return [m.group(0) for m in _REGEX.finditer(texto or "")]
