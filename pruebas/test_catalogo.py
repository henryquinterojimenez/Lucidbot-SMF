"""Catálogo de herramientas externas (ADR 0014): fichas existentes, estados válidos
y aprobaciones ligadas a un commit completo."""
import re
import unittest

from base import REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CATALOGO = RAIZ / "conocimiento" / "herramientas-externas"
ESTADOS = {
    "en revisión",
    "pendiente de aclaración",
    "revisada — instalación pendiente de autorización",
    "aprobada",
    "descartada",
    "retirada",
}


def filas():
    texto = (CATALOGO / "README.md").read_text(encoding="utf-8")
    seccion = texto.split("## Catálogo", 1)[1]
    for linea in seccion.splitlines():
        if not linea.startswith("|") or linea.startswith("|---") or "Herramienta |" in linea:
            continue
        celdas = [c.strip() for c in linea.strip("|").split("|")]
        yield dict(zip(["herramienta", "tipo", "ficha", "version", "licencia", "estado", "aprobada"], celdas))


class Catalogo(unittest.TestCase):
    def test_hay_filas(self):
        self.assertTrue(list(filas()))

    def test_estados_validos(self):
        for f in filas():
            estado = f["estado"].split(" (")[0]
            self.assertIn(estado, ESTADOS, f["herramienta"])

    @unittest.skipUnless(REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL)
    def test_fichas_existen(self):
        for f in filas():
            for ruta in re.findall(r"`([^`]+\.md)`", f["ficha"]):
                self.assertTrue((CATALOGO / ruta).is_file(), ruta)

    def test_aprobada_exige_commit_y_uso(self):
        for f in filas():
            if f["estado"].startswith("aprobada"):
                self.assertRegex(f["version"], r"\b[0-9a-f]{40}\b", f["herramienta"])
                self.assertNotIn(f["aprobada"], ("", "—"), f["herramienta"])

    def test_plantilla_tiene_campos_obligatorios(self):
        texto = (CATALOGO / "plantilla-ficha.md").read_text(encoding="utf-8")
        for campo in ("Procedencia y responsable", "Licencia", "Versión", "Dependencias, hooks y scripts",
                      "Permisos, credenciales y destinos de datos", "Hallazgos", "Reversión", "Recomendación",
                      "entorno separado"):
            self.assertIn(campo, texto)


if __name__ == "__main__":
    unittest.main()
