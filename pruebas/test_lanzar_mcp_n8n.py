"""Lanzador de n8n-mcp con un proceso hijo simulado: nunca se ejecuta n8n-mcp ni Node.

El «ejecutable» es el propio intérprete de Python y el «paquete» es una carpeta temporal con un
package.json sintético y un stdio-wrapper.js que en realidad es un script de Python. El hijo
informa su directorio, los nombres de sus variables y qué cargaría un dotenv en su carpeta.
Los secretos son ficticios.
"""
import json
import os
import platform
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from base import RAIZ
from botops import lanzar_mcp_n8n as lz

LANZADOR = RAIZ / "herramientas" / "botops" / "lanzar_mcp_n8n.py"
SECRETO = "valor-ficticio-no-real-0000"
VERSION_PAQUETE = "9.9.9-sintetico"
VERSION_PY = f"Python {platform.python_version()}"
KEY_PRUEBAS = "key-sintetica-n8n-local-0000"

HIJO = r'''
import json, os, sys
from pathlib import Path
dotenv = Path.cwd() / ".env"
cargadas = []
if dotenv.is_file():
    cargadas = [l.split("=", 1)[0] for l in dotenv.read_text().splitlines() if "=" in l]
fijas = ("N8N_MCP_TELEMETRY_DISABLED", "N8N_MCP_VERSION_CHECK_DISABLED", "DISABLED_TOOLS",
         "N8N_API_URL", "N8N_API_KEY", "N8N_MCP_ACCESS_TOKEN", "WEBHOOK_SECURITY_MODE")
print(json.dumps({
    "cwd": str(Path.cwd().resolve()),
    "nombres": sorted(os.environ),
    "fijas": {n: os.environ.get(n) for n in fijas},
    "secreto_visible": any("valor-ficticio" in v for v in os.environ.values()),
    "dotenv": cargadas,
    "entrada": sys.stdin.read(),
}))
'''


class Escenario:
    """Repositorio falso con archivo de variables, paquete simulado y carpeta dedicada."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.repo = base / "repo-falso"
        self.repo.mkdir()
        (self.repo / ".env").write_text(f"BOTOPS_MAIL_FROM={SECRETO}\nN8N_API_KEY={SECRETO}\n")
        self.paquete = base / "n8n-mcp-sintetico"
        (self.paquete / "dist" / "mcp").mkdir(parents=True)
        (self.paquete / "package.json").write_text(json.dumps({"name": "n8n-mcp", "version": VERSION_PAQUETE}))
        (self.paquete / "dist" / "mcp" / "stdio-wrapper.js").write_text(HIJO)
        self.carpeta = base / "trabajo-mcp"
        self.carpeta.mkdir()

    def args(self, **cambios):
        datos = dict(modo="documentacion", node=sys.executable, version_node=VERSION_PY,
                     paquete=str(self.paquete), version_paquete=VERSION_PAQUETE, carpeta=str(self.carpeta))
        datos.update(cambios)
        return datos

    def lanzar(self, entrada="", extra_env=None, **cambios):
        argv = [sys.executable, str(LANZADOR)]
        for clave, valor in self.args(**cambios).items():
            if valor is not None:
                argv += [f"--{clave.replace('_', '-')}", valor]
        env = dict(os.environ, BOTOPS_MAIL_TO=SECRETO, N8N_API_KEY=SECRETO, N8N_KIARA_API_KEY=SECRETO,
                   NODE_OPTIONS="--require=x", N8N_MCP_TELEMETRY_URL=SECRETO, NODE_DB_PATH=SECRETO)
        env.pop(lz.VARIABLE_KEY_PRUEBAS, None)
        env.update(extra_env or {})
        return subprocess.run(argv, cwd=self.repo, env=env, input=entrada, capture_output=True,
                              encoding="utf-8", timeout=60)

    def cerrar(self):
        self.tmp.cleanup()


class HijoSimulado(unittest.TestCase):
    def setUp(self):
        self.e = Escenario()

    def tearDown(self):
        self.e.cerrar()

    def test_entorno_minimo_carpeta_dedicada_y_sin_dotenv(self):
        r = self.e.lanzar(entrada="mensaje-mcp")
        self.assertEqual(r.returncode, 0, r.stderr)
        hijo = json.loads(r.stdout)
        sesion = Path(hijo["cwd"])
        self.assertEqual(sesion.parent, self.e.carpeta.resolve())  # subcarpeta nueva de la dedicada
        self.assertTrue(sesion.name.startswith("sesion-"))
        self.assertFalse(sesion.exists())  # borrada al terminar
        self.assertEqual(list(self.e.carpeta.iterdir()), [])
        self.assertEqual(hijo["dotenv"], [])
        self.assertFalse(hijo["secreto_visible"])
        permitidas = set(lz.FIJAS) | {"PATH"} | set(lz.SISTEMA)
        # Windows puede añadir por su cuenta variables de sistema propias; nunca las ajenas.
        ajenas = {n.upper() for n in hijo["nombres"]} - {n.upper() for n in permitidas} - {"SYSTEMROOT", "COMSPEC"}
        self.assertEqual(ajenas, set(), ajenas)
        for nombre in ("BOTOPS_MAIL_TO", "N8N_KIARA_API_KEY", "NODE_OPTIONS"):
            self.assertNotIn(nombre, hijo["nombres"])
        self.assertEqual(hijo["fijas"]["N8N_MCP_TELEMETRY_DISABLED"], "true")
        self.assertEqual(hijo["fijas"]["N8N_MCP_VERSION_CHECK_DISABLED"], "true")
        self.assertEqual(hijo["fijas"]["N8N_API_KEY"], "")
        self.assertEqual(len(hijo["fijas"]["DISABLED_TOOLS"].split(",")), 21)
        self.assertEqual(hijo["entrada"], "mensaje-mcp")
        self.assertNotIn(SECRETO, r.stdout + r.stderr)

    def _falla(self, texto, extra_env=None, **cambios):
        r = self.e.lanzar(extra_env=extra_env, **cambios)
        self.assertEqual(r.returncode, 2, r.stdout)
        self.assertIn("no se arranca", r.stderr)
        self.assertIn(texto, r.stderr)
        self.assertEqual(r.stdout, "")
        self.assertNotIn(SECRETO, r.stderr)

    def test_falta_condicion(self):
        self._falla("falta --version-node", version_node=None)
        self._falla("falta --paquete", paquete=None)

    def test_ejecutable_relativo_o_inexistente(self):
        self._falla("ruta absoluta", node="python")
        self._falla("no existe", node=str(self.e.carpeta.parent / "no-hay-node.exe"))

    def test_version_distinta(self):
        self._falla("versión del ejecutable", version_node="v24.22.1")
        self._falla("versión del paquete", version_paquete="2.99.0")

    def test_carpeta_con_archivo_de_variables_o_en_el_repo(self):
        (self.e.carpeta / ".env").write_text(f"X={SECRETO}\n")
        self._falla("no puede contener archivos")
        (self.e.carpeta / ".env").unlink()
        self._falla("ruta absoluta", carpeta="trabajo-mcp")

    def test_modos_no_habilitados(self):
        for modo in ("lectura", "produccion", "pruebas"):
            self._falla("no habilitado", modo=modo)

    def test_paquete_ajeno_o_sin_entrada(self):
        (self.e.paquete / "package.json").write_text(json.dumps({"name": "otro", "version": VERSION_PAQUETE}))
        self._falla("no es n8n-mcp")
        (self.e.paquete / "package.json").write_text(json.dumps({"name": "n8n-mcp", "version": VERSION_PAQUETE}))
        (self.e.paquete / "dist" / "mcp" / "stdio-wrapper.js").unlink()
        self._falla("falta dist/mcp/stdio-wrapper.js")
        (self.e.paquete / "package.json").write_text("[]")
        self._falla("no es un objeto")

    def test_ejecutable_en_el_repositorio_o_no_exe(self):
        with tempfile.TemporaryDirectory() as tmp:
            falso = Path(tmp) / "node.cmd"
            falso.write_text("@echo v24.22.1\n")
            if os.name == "nt":
                self._falla(".exe", node=str(falso))
        with self.assertRaises(lz.CondicionNoCumplida):
            lz.comprobar_node(sys.executable, VERSION_PY, self.e.carpeta, lz.entorno_minimo(),
                              raiz=Path(sys.executable).parent)

    def test_pruebas_local_solo_con_n8n_local_y_su_key(self):
        key = {lz.VARIABLE_KEY_PRUEBAS: KEY_PRUEBAS}
        r = self.e.lanzar(extra_env=key, modo="pruebas-local", url_n8n="http://127.0.0.1:5678")
        self.assertEqual(r.returncode, 0, r.stderr)
        hijo = json.loads(r.stdout)
        self.assertEqual(hijo["fijas"]["N8N_API_URL"], "http://127.0.0.1:5678")
        self.assertEqual(hijo["fijas"]["N8N_API_KEY"], KEY_PRUEBAS)
        self.assertEqual(hijo["fijas"]["N8N_MCP_ACCESS_TOKEN"], "")
        self.assertEqual(hijo["fijas"]["WEBHOOK_SECURITY_MODE"], "moderate")
        self.assertEqual(set(hijo["fijas"]["DISABLED_TOOLS"].split(",")), set(lz.DESHABILITADAS_PRUEBAS_LOCAL))
        self.assertFalse(hijo["secreto_visible"])  # ni el .env ni las variables de BotOps
        for nombre in ("BOTOPS_MAIL_TO", "N8N_KIARA_API_KEY", lz.VARIABLE_KEY_PRUEBAS):
            self.assertNotIn(nombre, hijo["nombres"])

    def test_pruebas_local_rechaza_otros_destinos_y_falta_de_key(self):
        key = {lz.VARIABLE_KEY_PRUEBAS: KEY_PRUEBAS}
        self._falla(f"falta la variable {lz.VARIABLE_KEY_PRUEBAS}", modo="pruebas-local",
                    url_n8n="http://127.0.0.1:5678")
        for url in ("https://n8n.cliente-ficticio.com", "http://10.0.0.5:5678", "http://127.0.0.1.ejemplo.com",
                    "http://usuario@127.0.0.1:5678", "http://127.0.0.1:5678/webhook", "ftp://127.0.0.1", "", None):
            with self.subTest(url=url):
                self._falla("--url-n8n", extra_env=key, modo="pruebas-local", url_n8n=url)

    def test_sesiones_anteriores_no_impiden_arrancar(self):
        (self.e.carpeta / "sesion-anterior").mkdir()
        r = self.e.lanzar()
        self.assertEqual(r.returncode, 0, r.stderr)


class Funciones(unittest.TestCase):
    def test_dentro_del_repositorio(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "sub").mkdir()
            with self.assertRaises(lz.CondicionNoCumplida):
                lz.comprobar_carpeta(str(repo / "sub"), raiz=repo)
            with self.assertRaises(lz.CondicionNoCumplida):
                lz.comprobar_paquete(str(repo / "sub"), "1.0.0", raiz=repo)

    def test_entorno_desde_cero(self):
        origen = {"SYSTEMROOT": r"C:\Windows", "TEMP": r"C:\t", "N8N_API_KEY": SECRETO,
                  "BOTOPS_MAIL_FROM": SECRETO, "USERPROFILE": r"C:\Users\x", "APPDATA": r"C:\a"}
        env = lz.entorno_minimo(origen)
        self.assertEqual(set(env), set(lz.FIJAS) | {"SYSTEMROOT", "TEMP", "PATH"})
        self.assertEqual(env["NODE_DB_PATH"], "")
        self.assertNotIn(SECRETO, "".join(env.values()))

    def test_no_lee_secretos(self):
        codigo = LANZADOR.read_text(encoding="utf-8")
        for prohibido in ("secretos", "dotenv_values", "load_dotenv", "aislamiento"):
            self.assertNotIn(f"import {prohibido}", codigo)
        self.assertNotIn("shutil.which", codigo)

    def test_url_local_normalizada(self):
        self.assertEqual(lz.comprobar_url_local("http://localhost:5678/"), "http://localhost:5678")
        self.assertEqual(lz.comprobar_url_local("http://[::1]:5678"), "http://[::1]:5678")
        with self.assertRaises(lz.CondicionNoCumplida):
            lz.comprobar_url_local("http://localhost:99999")

    def test_preparar_no_arranca_con_modo_invalido(self):
        with self.assertRaises(lz.CondicionNoCumplida):
            lz.preparar(SimpleNamespace(modo="produccion"))


if __name__ == "__main__":
    unittest.main()
