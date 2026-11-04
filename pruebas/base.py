"""Utilidades comunes de prueba: árbol temporal con dos clientes sintéticos."""
import json
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "herramientas"))
sys.path.insert(0, str(RAIZ / "herramientas" / "hooks"))

DATOS = RAIZ / "pruebas" / "datos-sinteticos"
# Algunas pruebas comprueban contenido que solo existe en el repositorio principal (clientes reales,
# registro de tareas, fichas con rutas personales). En la distribución del equipo se omiten de forma visible.
REPO_PRINCIPAL = (RAIZ / "tareas" / "registro.md").is_file()
MOTIVO_REPO_PRINCIPAL = "requiere el repositorio principal (cliente real o registro de tareas)"


def politica(cliente="cliente-alfa", nivel=2, **extra):
    base = {
        "cliente": cliente,
        "nivel": nivel,
        "prefijo_entorno": cliente.replace("-", "").upper() + "_",
        "recursos_sandbox": [],
        "operaciones_deshabilitadas": [],
        "aprobadores": ["aprobador@sintetico"],
    }
    base.update(extra)
    return base


def arbol_dos_clientes():
    """Crea un repositorio temporal con cliente-alfa y cliente-beta."""
    tmp = tempfile.TemporaryDirectory()
    raiz = Path(tmp.name)
    for cliente in ("cliente-alfa", "cliente-beta"):
        carpeta = raiz / "clientes" / cliente
        (carpeta / "privado").mkdir(parents=True)
        (carpeta / "politica.json").write_text(json.dumps(politica(cliente)), encoding="utf-8")
        (carpeta / "privado" / "dato.txt").write_text(f"secreto de {cliente}", encoding="utf-8")
    return tmp, raiz
