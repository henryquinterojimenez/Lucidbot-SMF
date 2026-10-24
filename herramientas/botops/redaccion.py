"""Redacción de secretos y datos personales antes de escribir informes o logs."""
from __future__ import annotations

import re

_PARTE_PALABRA = re.compile(r"[a-z]{1,20}")
_PARTE_NUMERO = re.compile(r"\d{1,8}")


def _nombre_legible(token: str) -> bool:
    """Nombres de archivo del repositorio (0015-supervisor-de-ejecucion, test_marcadores_en_la_entrada):
    solo minúsculas; partes separadas por - o _; cada parte es una palabra de hasta 20 letras o un número
    corto, y hay al menos dos palabras de 2+ letras. Un token aleatorio mezcla letras y dígitos o mayúsculas
    en una misma parte (claves con prefijo, UUID, hex), así que sigue redactándose."""
    partes = re.split(r"[-_]", token)
    if len(partes) < 2 or not all(_PARTE_PALABRA.fullmatch(x) or _PARTE_NUMERO.fullmatch(x) for x in partes):
        return False
    return sum(1 for x in partes if len(x) >= 2 and x.isalpha()) >= 2


def _es_nombre_de_archivo(m: re.Match) -> bool:
    """Solo se conserva un nombre legible que además está en contexto de archivo: dentro de una ruta
    (precedido de /), con extensión (seguido de .md, .py…) o como nombre de prueba (test_…). Una frase
    de contraseña suelta en minúsculas con guiones no cumple el contexto y se sigue redactando."""
    token, texto = m.group(0), m.string
    contexto = (m.start() > 0 and texto[m.start() - 1] in "/\\") or token.startswith("test_") \
        or re.match(r"\.[A-Za-z0-9]{1,5}\b", texto[m.end():])
    return bool(contexto) and _nombre_legible(token)


_PATRONES = [
    # Cabeceras y asignaciones de credenciales: X-ACCESS-TOKEN: abc, token=abc, "api_key": "abc"
    (re.compile(r"(?i)(x-access-token|authorization|api[_-]?key|token|secret|password|contrase[ñn]a)"
                r"(\"?\s*[:=]\s*\"?)(bearer\s+)?([^\s\"',;]+)"), r"\1\2\3[SECRETO]"),
    # Cadenas largas tipo token (≥ 24 caracteres alfanuméricos), salvo nombres legibles de archivo
    (re.compile(r"\b[A-Za-z0-9_\-]{24,}\b"), lambda m: m.group(0) if _es_nombre_de_archivo(m) else "[SECRETO]"),
    # Correos
    (re.compile(r"\b([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b"), r"\1***@\2"),
    # Teléfonos (≥ 7 dígitos con separadores opcionales y prefijo +); conserva los 2 últimos.
    # No son teléfonos: fechas ISO (AAAA-MM-DD) ni ids de tarea (T-AAAAMMDD-NN).
    (re.compile(r"(?<![\w])(?<!T-)(?!\d{4}-\d{2}-\d{2}(?!\d))(\+?\d[\d\s\-().]{5,}\d)(?![\w])"),
     lambda m: "[TEL…" + re.sub(r"\D", "", m.group(1))[-2:] + "]"),
]


def redactar(texto: str) -> str:
    for patron, reemplazo in _PATRONES:
        texto = patron.sub(reemplazo, texto)
    return texto
