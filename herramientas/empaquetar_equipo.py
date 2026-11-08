"""Prepara la distribución interna de TICDS BotOps para el equipo, en una carpeta local.

  python herramientas/empaquetar_equipo.py --destino <carpeta-nueva-fuera-del-repositorio>

Copia solo una lista blanca (agentes, skills, herramientas, conectores, conocimiento propio,
plantilla y cliente ficticio, documentación común y pruebas que no dependen de un cliente real).
Nunca copia: clientes reales, tareas/traspasos/supervisor, estado del proyecto, material restringido
de cursos, comprobaciones de cuentas reales, privado/, .git ni cachés. Aborta si un archivo copiado
contiene un identificador personal o de producción (MARCAS). No publica nada ni toca Git.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]

INCLUIR = [
    "AGENTS.md", "CLAUDE.md", ".gitignore", ".claude/settings.json", ".claude/agents", ".claude/skills",
    "herramientas/botops", "herramientas/hooks", "herramientas/validar_config.py",
    "herramientas/extraer_estructura_n8n.py", "herramientas/revisar_publicacion.py",
    "conectores", "motores",
    "conocimiento/claude-code", "conocimiento/herramientas-externas",
    "conocimiento/lucidbot/capacidades.md", "conocimiento/lucidbot/fuentes.md",
    "conocimiento/lucidbot/cobertura-2026-10-25.md", "conocimiento/lucidbot/cobertura-2026-10-27.md",
    "conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md", "conocimiento/lucidbot/sintesis-plataforma-api-crm.md",
    "conocimiento/lucidbot/api-swagger.md", "conocimiento/lucidbot/api-panel-2026-10-27.md",
    "conocimiento/lucidbot/api-voice-2026-10-27.md", "conocimiento/lucidbot/swagger-variantes.md",
    "conocimiento/lucidbot/tienda-y-herramientas.md", "conocimiento/lucidbot/ecosistema",
    "conocimiento/lucidbot/especificaciones",
    "docs/arquitectura.md", "docs/contrato-tareas.md", "docs/modelo-comercial.md", "docs/monitoreo.md",
    "docs/politica-autonomia.md", "docs/playbooks.md", "docs/formato-conversaciones.md",
    "docs/aislamiento-clientes.md", "docs/decisiones", "docs/equipo.md",
    "clientes/_plantilla", "clientes/demo-ficticio",
    "pruebas",
]
# Dentro de lo incluido, nunca: pruebas o datos ligados a un cliente real, cachés.
EXCLUIR_PARTES = {"__pycache__", "privado", ".git"}
EXCLUIR_NOMBRES_PREFIJO = ("test_mi_futuro_",)
# Archivos concretos con rutas o cuentas personales del operador (revisados el 2026-11-04).
EXCLUIR_RUTAS = {"conocimiento/herramientas-externas/claude-video/instalacion-2026-10-24.md",
                 "conocimiento/herramientas-externas/n8n/inventario-2026-10-24.md",
                 "docs/decisiones/0008-repositorio-github.md",
                 # Decisión específica de las pruebas de un cliente real (cuenta y carpeta); no es común.
                 "docs/decisiones/0017-pruebas-carpeta-cuenta-real.md"}
# Identificadores personales o de producción que no pueden salir en la distribución.
# Este script no se distribuye: es la herramienta del mantenedor y contiene la propia lista.
MARCAS = ("henryquintero", "h.quintero", "1207246", "smfautomatic", "@mifuturo", "laura.diaz")
TEXTO = {".md", ".py", ".json", ".sh", ".txt", ".yml", ".yaml", ".toml"}


def _excluido(rel: Path) -> bool:
    return (bool(EXCLUIR_PARTES & set(rel.parts)) or rel.name.startswith(EXCLUIR_NOMBRES_PREFIJO)
            or rel.as_posix() in EXCLUIR_RUTAS)


def archivos() -> list[Path]:
    salida = []
    for entrada in INCLUIR:
        ruta = RAIZ / entrada
        if ruta.is_file():
            salida.append(ruta.relative_to(RAIZ))
        elif ruta.is_dir():
            salida += [p.relative_to(RAIZ) for p in sorted(ruta.rglob("*")) if p.is_file()]
        else:
            raise FileNotFoundError(f"falta en la lista blanca: {entrada}")
    return [r for r in salida if not _excluido(r)]


def marcas_en(ruta: Path) -> list[str]:
    if ruta.suffix.lower() not in TEXTO:
        return []
    texto = ruta.read_text(encoding="utf-8", errors="replace").lower()
    return [m for m in MARCAS if m in texto]


def construir(destino: Path) -> dict:
    destino = destino.resolve()
    if RAIZ in destino.parents or destino == RAIZ:
        raise ValueError("el destino tiene que estar fuera del repositorio")
    if destino.exists() and any(destino.iterdir()):
        raise ValueError("el destino ya existe y no está vacío: no se sobrescribe")
    lista = archivos()
    problemas = {r.as_posix(): m for r in lista if (m := marcas_en(RAIZ / r))}
    if problemas:
        raise ValueError("contenido no distribuible: " + json.dumps(problemas, ensure_ascii=False))
    manifiesto = {}
    for rel in lista:
        dst = destino / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ / rel, dst)
        manifiesto[rel.as_posix()] = hashlib.sha256(dst.read_bytes()).hexdigest()
    for vacia in ("clientes/_plantilla/privado", "tareas/traspasos"):
        (destino / vacia).mkdir(parents=True, exist_ok=True)
    # Registros propios de cada instalación, vacíos: las skills (p. ej. traspaso) los citan.
    for rel, cabecera in (("tareas/registro.md", "# Registro de tareas\n\n| # | Tarea | Pendiente |\n|---|---|---|\n"),
                          ("docs/estado-maestro.md", "# Estado maestro\n\nInstalación nueva: sin trabajo registrado todavía.\n")):
        if not (destino / rel).exists():
            (destino / rel).parent.mkdir(parents=True, exist_ok=True)
            (destino / rel).write_text(cabecera, encoding="utf-8")
    try:
        commit = subprocess.run(["git", "-C", str(RAIZ), "rev-parse", "HEAD"], capture_output=True,
                                encoding="utf-8", check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        commit = "desconocido"
    datos = {"origen_commit": commit, "archivos": len(manifiesto), "sha256": manifiesto,
             "nota": "Los cambios sin commit del origen también se copian; el commit es la referencia de partida."}
    (destino / "MANIFIESTO.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    return datos


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--destino", type=Path, required=True)
    p.add_argument("--listar", action="store_true", help="solo lista lo que se copiaría")
    a = p.parse_args(argv)
    try:
        if a.listar:
            for r in archivos():
                print(r.as_posix())
            return 0
        d = construir(a.destino)
    except (ValueError, FileNotFoundError) as e:
        print(f"empaquetar_equipo: {e}", file=sys.stderr)
        return 2
    print(f"{d['archivos']} archivos en {a.destino} (origen {d['origen_commit'][:12]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
