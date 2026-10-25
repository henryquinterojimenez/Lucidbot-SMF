"""CLI del supervisor: la entrada JSON se lee en UTF-8 aunque la consola de Windows use cp1252."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


class EntradaUtf8(unittest.TestCase):
    def test_acentos_de_ida_y_vuelta(self):
        codigo = (
            "import sys, json; sys.path.insert(0, sys.argv[1]); "
            "from botops import cli, supervisor; "
            "from pathlib import Path; raiz = Path(sys.argv[2]); "
            "orig = supervisor.Supervisor.abrir; supervisor.Supervisor.abrir = lambda *a, **k: orig(raiz); "
            "sys.exit(cli.main(['supervisor', 'decision']))"
        )
        with tempfile.TemporaryDirectory() as tmp:
            datos = {"titulo": "Barrera técnica: envían, compañía", "motivo": "Están", "recomendacion": "Añadir",
                     "alternativas": ["sí"]}
            entorno = {**os.environ, "PYTHONIOENCODING": "cp1252"}
            r = subprocess.run([sys.executable, "-c", codigo, str(RAIZ / "herramientas"), tmp],
                               input=json.dumps(datos, ensure_ascii=False).encode("utf-8"),
                               capture_output=True, env=entorno)
            self.assertEqual(r.returncode, 0, r.stderr.decode("utf-8", "replace"))
            estado = json.loads((Path(tmp) / "tareas" / "supervisor" / "estado.json").read_text(encoding="utf-8"))
            self.assertEqual(estado["decisiones"]["H1"]["titulo"], datos["titulo"])


if __name__ == "__main__":
    unittest.main()
