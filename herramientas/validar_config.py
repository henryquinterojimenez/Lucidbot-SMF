"""Valida la configuración de Claude Code del proyecto (agentes, skills, settings).

Uso: python herramientas/validar_config.py   → exit 0 si todo es válido.
Comprobaciones según conocimiento/claude-code/configuracion.md.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
NOMBRE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HERRAMIENTAS = {"Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "Bash", "PowerShell",
                "WebFetch", "WebSearch", "NotebookEdit", "Agent", "Skill"}
# Rutas del repositorio citadas entre backticks en los cuerpos.
RUTA_CITADA = re.compile(r"`((?:docs|herramientas|conocimiento|conectores|motores|pruebas|tareas)/[^`*<>\s]+?)`")
# Skills de terceros incorporadas sin editar (ADR 0014): huellas y procedencia registradas aquí.
TERCEROS = RAIZ / "conocimiento" / "herramientas-externas" / "skills-terceros.json"
errores: list[str] = []
avisos: list[str] = []


def skills_terceros() -> dict[str, dict[str, str]]:
    """{carpeta: {archivo: sha256}} de las skills de terceros registradas."""
    if not TERCEROS.is_file():
        return {}
    try:
        datos = json.loads(TERCEROS.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        errores.append(f"skills-terceros.json inválido: {e}")
        return {}
    return {nombre: archivos for paquete in datos.get("paquetes", [])
            for nombre, archivos in paquete.get("skills", {}).items()}


def comprobar_huellas(carpeta: Path, esperadas: dict[str, str]) -> None:
    """Una skill de terceros debe coincidir archivo por archivo con lo revisado: ni cambios ni añadidos."""
    # Recorre también las subcarpetas: un hook o script anidado cuenta como archivo añadido.
    reales = {f.relative_to(carpeta).as_posix() for f in carpeta.rglob("*") if f.is_file()}
    for nombre in sorted(reales - set(esperadas)):
        errores.append(f"skills/{carpeta.name}: archivo no registrado {nombre}")
    for nombre, sha in sorted(esperadas.items()):
        ruta = carpeta / nombre
        if not ruta.is_file():
            errores.append(f"skills/{carpeta.name}: falta el archivo registrado {nombre}")
        elif hashlib.sha256(ruta.read_bytes()).hexdigest() != sha:
            errores.append(f"skills/{carpeta.name}: {nombre} no coincide con la huella revisada")


def frontmatter(ruta: Path) -> tuple[dict, str]:
    texto = ruta.read_text(encoding="utf-8")
    if not texto.startswith("---\n"):
        errores.append(f"{ruta}: '---' debe ser la primera línea")
        return {}, texto
    fin = texto.find("\n---\n", 4)
    if fin < 0:
        errores.append(f"{ruta}: frontmatter sin cierre")
        return {}, texto
    datos = {}
    for n, linea in enumerate(texto[4:fin].splitlines(), 2):
        if not linea.strip():
            continue
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", linea)
        if not m:
            errores.append(f"{ruta}:{n}: línea de frontmatter no válida: {linea!r}")
            continue
        datos[m.group(1)] = m.group(2).strip()
    return datos, texto[fin + 5:]


# Registros propios de cada instalación: en una instalación nueva (paquete del equipo) aún no existen.
REGISTROS_DE_INSTALACION = {"tareas/registro.md", "docs/estado.md", "docs/estado-maestro.md",
                            "tareas/supervisor/estado.json", "tareas/entrevista-fase2.md"}


def rutas_citadas(ruta: Path, cuerpo: str) -> None:
    for citada in RUTA_CITADA.findall(cuerpo):
        if citada.rstrip("/") in REGISTROS_DE_INSTALACION:
            continue
        if not (RAIZ / citada.rstrip("/")).exists():
            errores.append(f"{ruta.relative_to(RAIZ)}: cita una ruta inexistente: {citada}")


def validar_agentes() -> list[str]:
    nombres = []
    for ruta in sorted((RAIZ / ".claude" / "agents").glob("*.md")):
        fm, cuerpo = frontmatter(ruta)
        nombre = fm.get("name", "")
        if not NOMBRE.match(nombre):
            errores.append(f"{ruta.name}: name inválido o ausente: {nombre!r}")
        if len(fm.get("description", "")) < 40:
            errores.append(f"{ruta.name}: description ausente o demasiado corta")
        for h in filter(None, (t.strip() for t in fm.get("tools", "").split(","))):
            if h not in HERRAMIENTAS:
                errores.append(f"{ruta.name}: herramienta desconocida {h!r}")
        if fm.get("model", "inherit") not in ("inherit", "sonnet", "opus", "haiku", "fable"):
            errores.append(f"{ruta.name}: model no reconocido")
        if fm.get("effort", "medium") not in ("low", "medium", "high", "xhigh", "max"):
            errores.append(f"{ruta.name}: effort no reconocido")
        rutas_citadas(ruta, cuerpo)
        nombres.append(nombre)
    duplicados = {n for n in nombres if nombres.count(n) > 1}
    if duplicados:
        errores.append(f"agentes duplicados: {sorted(duplicados)}")
    return nombres


def validar_skills() -> list[str]:
    nombres = []
    terceros = skills_terceros()
    for carpeta in sorted(p for p in (RAIZ / ".claude" / "skills").iterdir() if p.is_dir()):
        ruta = carpeta / "SKILL.md"
        if not ruta.is_file():
            errores.append(f"skills/{carpeta.name}: falta SKILL.md")
            continue
        fm, cuerpo = frontmatter(ruta)
        nombre = fm.get("name", carpeta.name)
        if nombre != carpeta.name or not NOMBRE.match(nombre):
            errores.append(f"skills/{carpeta.name}: name {nombre!r} no coincide con la carpeta o es inválido")
        desc = fm.get("description", "")
        if not 40 <= len(desc) + len(fm.get("when_to_use", "")) <= 1536:
            errores.append(f"skills/{carpeta.name}: description fuera de 40-1536 caracteres")
        if fm.get("disable-model-invocation", "false") not in ("true", "false"):
            errores.append(f"skills/{carpeta.name}: disable-model-invocation debe ser true/false")
        if carpeta.name in terceros:
            # Contenido revisado que no se edita: el estilo propio es aviso; la integridad, error.
            comprobar_huellas(carpeta, terceros[carpeta.name])
            if len(cuerpo.splitlines()) > 500:
                avisos.append(f"skills/{carpeta.name}: SKILL.md de terceros supera 500 líneas")
        else:
            if len(cuerpo.splitlines()) > 500:
                errores.append(f"skills/{carpeta.name}: SKILL.md supera 500 líneas")
            rutas_citadas(ruta, cuerpo)
        nombres.append(nombre)
    return nombres


def validar_settings() -> None:
    ruta = RAIZ / ".claude" / "settings.json"
    try:
        cfg = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errores.append(f"settings.json inválido: {e}")
        return
    for grupo in cfg.get("hooks", {}).values():
        for entrada in grupo:
            for hook in entrada.get("hooks", []):
                m = re.search(r"\$CLAUDE_PROJECT_DIR/([^\"]+)", hook.get("command", ""))
                if m and not (RAIZ / m.group(1)).is_file():
                    errores.append(f"settings.json: hook apunta a archivo inexistente {m.group(1)}")


def main() -> int:
    agentes = validar_agentes()
    skills = validar_skills()
    validar_settings()
    for archivo in ("CLAUDE.md", "AGENTS.md"):
        if not (RAIZ / archivo).is_file():
            errores.append(f"falta {archivo}")
    if "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8"):
        errores.append("CLAUDE.md no importa @AGENTS.md")
    print(f"Agentes ({len(agentes)}): {', '.join(agentes)}")
    print(f"Skills ({len(skills)}): {', '.join(skills)}")
    if avisos:
        print(f"\n{len(avisos)} AVISO(S):")
        print("\n".join(" - " + a for a in avisos))
    if errores:
        print(f"\n{len(errores)} ERROR(ES):")
        print("\n".join(" - " + e for e in errores))
        return 1
    print("\nConfiguración válida.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
