"""`cli.py permitir` con un cliente sin politica.json: bloquea con motivo, sin traza."""
import os
import subprocess
import sys
import unittest

from base import RAIZ

CLI = RAIZ / "herramientas" / "botops" / "cli.py"


class PoliticaAusente(unittest.TestCase):
    def test_bloquea_sin_traza(self):
        cliente = "cliente-sin-politica-inexistente"
        self.assertFalse((RAIZ / "clientes" / cliente).exists())
        env = dict(os.environ)
        env.pop("BOTOPS_CLIENTE", None)
        r = subprocess.run([sys.executable, str(CLI), "permitir", cliente, "prueba_sintetica"],
                           capture_output=True, encoding="utf-8", env=env, stdin=subprocess.DEVNULL)
        self.assertEqual(r.returncode, 1)
        self.assertIn("BLOQUEADO", r.stdout)
        self.assertIn("politica.json", r.stdout)
        self.assertNotIn("Traceback", r.stderr)


if __name__ == "__main__":
    unittest.main()
