"""Consulta local del conocimiento de LucidBot, con una base ficticia."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from base import RAIZ
from botops import consultar_conocimiento as cc

SCRIPT = RAIZ / "herramientas" / "botops" / "consultar_conocimiento.py"


class Consulta(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name) / "conocimiento" / "lucidbot"
        (self.base / "sub").mkdir(parents=True)
        (self.base / "a.md").write_text("Enviar flujo desde la bandeja [Documentada] R2-15\n"
                                        "otra línea sin relación\n", encoding="utf-8")
        (self.base / "sub" / "b.md").write_text("Se puede ENVIAR un FLUJO a mano\n", encoding="utf-8")
        (self.base / "c.txt").write_text("enviar flujo en un txt que no se lee\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_todos_los_terminos_en_la_linea_y_marcadas_primero(self):
        r = cc.buscar("enviar flujo", self.base)
        self.assertEqual([(h["archivo"], h["linea"]) for h in r],
                         [("conocimiento/lucidbot/a.md", 1), ("conocimiento/lucidbot/sub/b.md", 1)])
        self.assertTrue(r[0]["con_estado"])
        self.assertFalse(r[1]["con_estado"])

    def test_ignora_tildes_y_mayusculas(self):
        self.assertEqual(len(cc.buscar("línea RELACIÓN", self.base)), 1)

    def test_parciales_detras_y_plural(self):
        r = cc.buscar("enviar flujos contacto bandeja", self.base)
        self.assertEqual(r[0]["archivo"], "conocimiento/lucidbot/a.md")  # 3 de 4: «enviar», «flujo», «bandeja»
        self.assertFalse(any(h["completa"] for h in r))
        self.assertEqual(len(r), 2)  # b.md tiene 2 de 4, la mitad

    def test_excluye_material_restringido(self):
        for carpeta in ("skool", "lucid-academy", "notebook-c2"):
            (self.base / carpeta).mkdir()
            (self.base / carpeta / "x.md").write_text("enviar flujo restringido\n", encoding="utf-8")
        self.assertFalse(any("restringido" in h["texto"] for h in cc.buscar("enviar flujo", self.base)))
        # Tampoco apuntando --raiz directamente a la carpeta restringida.
        self.assertEqual(cc.buscar("enviar flujo", self.base / "skool"), [])

    def test_palabras_vacias_no_cuentan(self):
        self.assertEqual(cc.buscar("como se enviar un flujo", self.base)[0]["archivo"], "conocimiento/lucidbot/a.md")
        with self.assertRaises(ValueError):
            cc.buscar("de la que se", self.base)

    def test_limite(self):
        self.assertEqual(len(cc.buscar("flujo", self.base, limite=1)), 1)

    def test_consulta_vacia_o_base_inexistente(self):
        with self.assertRaises(ValueError):
            cc.buscar("   ", self.base)
        with self.assertRaises(FileNotFoundError):
            cc.buscar("x", self.base / "no-existe")

    def test_cli_sin_resultados_no_afirma_inexistencia(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "palabra-inexistente", "--raiz", str(self.base)],
                           capture_output=True, encoding="utf-8")
        self.assertEqual(r.returncode, 1)
        self.assertIn("Por comprobar", r.stdout)

    def test_cli_con_resultados(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "enviar flujo", "--raiz", str(self.base)],
                           capture_output=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0)
        self.assertIn("lucidbot/a.md:1:", r.stdout)

    def test_base_real_existe_y_responde(self):
        self.assertTrue(cc.buscar("enviar flujo"))


if __name__ == "__main__":
    unittest.main()
