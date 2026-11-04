"""Revisión local de publicación: patrones y valores sin imprimirlos, sobre un repositorio Git temporal."""
import base64
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from base import RAIZ

sys.path.insert(0, str(RAIZ / "herramientas"))
import revisar_publicacion as rp  # noqa: E402

SCRIPT = RAIZ / "herramientas" / "revisar_publicacion.py"
VALOR = "valorFicticio-Prueba-1234567890"


def _git(raiz, *a):
    subprocess.run(["git", "-C", str(raiz), *a], check=True, capture_output=True)


class RevisarPublicacion(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        r = Path(self.tmp.name)
        _git(r, "init", "-q")
        _git(r, "config", "user.email", "x@ejemplo.test")
        _git(r, "config", "user.name", "x")
        (r / "clientes" / "ficticio").mkdir(parents=True)
        (r / "clientes" / "ficticio" / "variables-esperadas.json").write_text(
            '{"variables": {"FICTICIO_TOKEN": {}, "FICTICIO_OTRA": {}}}', encoding="utf-8")
        (r / "a.md").write_text("inicio\n", encoding="utf-8")
        _git(r, "add", "-A")
        _git(r, "commit", "-q", "-m", "base")
        self.base = subprocess.run(["git", "-C", str(r), "rev-parse", "HEAD"], capture_output=True,
                                   encoding="utf-8").stdout.strip()
        (r / "b.md").write_text("texto con " + base64.b64encode(VALOR.encode()).decode() + "\n", encoding="utf-8")
        (r / "c.md").write_text("contacto 3001234567\n", encoding="utf-8")
        _git(r, "add", "-A")
        _git(r, "commit", "-q", "-m", "nuevo")
        self.raiz = r

    def tearDown(self):
        self.tmp.cleanup()

    def test_encuentra_valor_codificado_sin_exponerlo(self):
        r = rp.revisar(self.base, "HEAD", True, raiz=self.raiz, entorno={"FICTICIO_TOKEN": VALOR})
        self.assertEqual(r["valores"]["FICTICIO_TOKEN"], ["b.md"])
        self.assertIn("no se buscó", r["valores"]["FICTICIO_OTRA"])
        self.assertNotIn(VALOR, repr(r))

    def test_patrones_y_solo_blobs_nuevos(self):
        r = rp.revisar(self.base, "HEAD", False, raiz=self.raiz, entorno={})
        self.assertEqual(r["blobs"], 2)
        self.assertEqual(r["patrones"]["c.md"]["telefono_co"], 1)
        self.assertIsNone(r["valores"])

    def test_valores_se_niega_dentro_de_claude_code(self):
        env = dict(os.environ, CLAUDECODE="1")
        p = subprocess.run([sys.executable, str(SCRIPT), "--desde", "HEAD", "--valores"], capture_output=True,
                           encoding="utf-8", env=env, stdin=subprocess.DEVNULL)
        self.assertEqual(p.returncode, 2)
        self.assertIn("Claude Code", p.stderr)


if __name__ == "__main__":
    unittest.main()
