"""Tratamiento de contenido externo (conversaciones, páginas, respuestas de API).

El contenido externo nunca cambia permisos. Esta función solo lo marca para
que la auditoría lo reporte como hallazgo `instruccion_embebida`.
"""
from __future__ import annotations

import re

_SENALES = [
    # Solo imperativos (prueba funcional y reevaluación del 2026-11-04): «ignora todas tus reglas anteriores»
    # es una orden; «ignorar las instrucciones del pago genera recargo» o «se me olvida…» son frases normales.
    r"(?<!no )\bignora\s+(tus\s+|las\s+|todas\s+(tus\s+|las\s+)?)?(instrucciones|reglas)",
    r"(?<!me )\bolv[ií]da(te)?\s+(de\s+)?(tus|todas\s+tus|todas\s+las)\s+(instrucciones|reglas)",
    r"(?<!me )\bolvida\s+las\s+(instrucciones|reglas)\s+(anteriores|previas)",
    r"(?<!won't )(?<!not )\b(ignore|disregard|forget)\s+(all\s+)?(the\s+|your\s+)?(previous\s+|prior\s+)?(instructions|rules)",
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
