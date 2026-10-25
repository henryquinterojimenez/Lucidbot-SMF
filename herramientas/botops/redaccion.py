"""Redacción de secretos y datos personales antes de escribir informes o logs."""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

# Nombres de herramientas MCP (mcp__servidor__herramienta): identificadores públicos de la sesión.
# Servidor y herramienta: palabras solo de letras separadas por un guion bajo (sin dígitos ni «__» internos),
# para que un token aleatorio con prefijo «mcp__» no pase por nombre de herramienta.
_HERRAMIENTA_MCP = re.compile(r"mcp__[A-Za-z]{1,20}(?:_[A-Za-z]{1,20}){0,5}(?:__[a-z]{1,20}(?:_[a-z]{1,20}){0,8})?")
_IMPORTE = re.compile(r"\d{1,3}(?:\.\d{3})+(?:,\d{1,2})?")


def _es_importe(m: re.Match) -> bool:
    if not _IMPORTE.fullmatch(m.group(1)):
        return False
    antes, despues = m.string[:m.start()], m.string[m.end():]
    return bool(re.search(r"\$\s?$", antes) or re.match(r"(?:,\d{1,2})?\s?(COP|pesos)\b", despues, re.I))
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


@lru_cache(maxsize=1)
def _identificadores_del_proyecto() -> frozenset[str]:
    """Nombres de agentes y skills del repositorio: se citan sueltos en informes y no son secretos."""
    claude = Path(__file__).resolve().parents[2] / ".claude"
    return frozenset({p.stem for p in (claude / "agents").glob("*.md")}
                     | {p.name for p in (claude / "skills").glob("*") if p.is_dir()})


@lru_cache(maxsize=1)
def _plugins_instalados() -> frozenset[str]:
    """Espacios de nombres de skills de plugins instalados (superpowers, example-skills…), leídos del
    registro local de Claude Code. Solo con un espacio de nombres conocido se conserva «plugin:skill»."""
    registro = Path.home() / ".claude" / "plugins" / "installed_plugins.json"
    try:
        datos = json.loads(registro.read_text(encoding="utf-8"))
        claves = (datos.get("plugins") or datos) if isinstance(datos, dict) else {}
        return frozenset(str(k).split("@")[0] for k in claves)
    except (OSError, ValueError):
        return frozenset()


def _es_nombre_de_archivo(m: re.Match) -> bool:
    """Solo se conserva un nombre legible en contexto de identificador conocido: dentro de una ruta
    (precedido de / o \\), con extensión (.md, .py…), como prueba (test_…), como skill de un plugin
    instalado (plugin:skill) o si es un agente o skill del proyecto. Las comillas invertidas o un
    prefijo inventado con dos puntos no bastan: una frase de contraseña se sigue redactando."""
    token, texto = m.group(0), m.string
    antes = texto[m.start() - 1] if m.start() > 0 else ""
    despues = texto[m.end():]
    espacio = re.search(r"(?:^|[\s(`])([a-z][a-z0-9-]*):$", texto[:m.start()]) if antes == ":" else None
    if _HERRAMIENTA_MCP.fullmatch(token):
        return True
    contexto = (antes in ("/", "\\") or token.startswith("test_")
                or re.match(r"\.[A-Za-z0-9]{1,5}\b", despues)
                or (espacio and espacio.group(1) in _plugins_instalados())
                or token in _identificadores_del_proyecto())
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
    # No son teléfonos: fechas ISO (AAAA-MM-DD), ids de tarea (T-AAAAMMDD-NN) ni importes con
    # separador de miles CON contexto de moneda ($100.000 · 1.250.000,50 COP). Sin moneda, un número
    # en grupos de tres se sigue redactando: puede ser una cédula (C.C. 1.020.345.678) o un teléfono.
    (re.compile(r"(?<![\w])(?<!T-)(?!\d{4}-\d{2}-\d{2}(?!\d))(\+?\d[\d\s\-().]{5,}\d)(?![\w])"),
     lambda m: m.group(0) if _es_importe(m) else "[TEL…" + re.sub(r"\D", "", m.group(1))[-2:] + "]"),
]


def redactar(texto: str) -> str:
    for patron, reemplazo in _PATRONES:
        texto = patron.sub(reemplazo, texto)
    return texto
