"""T-20261025-16: presencia y formato de las credenciales de un cliente, solo con valores ficticios.

Ninguna prueba lee el archivo local de variables ni conecta con nada: el proveedor es un diccionario.
"""
import io
import json
import tempfile
import unittest

from base import REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import base  # noqa: F401  (rutas de importación)
from botops import cli, secretos
from botops.secretos import ProveedorEncadenado, estado_credenciales

RAIZ_REAL = Path(__file__).resolve().parents[1]
TOKEN_A = "TkA-0123456789abcdefGHIJ"
TOKEN_B = "TkB-0123456789abcdefGHIJ"
CATALOGO = {
    "cliente": "cliente-prueba",
    "variables": {
        "PRUEBA_API_TOKEN": {"servicio": "API A", "tipo": "secreto", "formato": "token", "requerida_por": ["conector"]},
        "PRUEBA_OTRO_TOKEN": {"servicio": "API B", "tipo": "secreto", "formato": "token"},
        "PRUEBA_CLAVE_RARA": {"servicio": "sin identificar", "tipo": "desconocida", "formato": "token"},
        "PRUEBA_CUENTA": {"servicio": "API A", "tipo": "identificador", "formato": "entero"},
        "PRUEBA_PANEL": {"servicio": "panel", "tipo": "configuracion", "formato": "url_https", "host": "panel.ejemplo.test",
                         "consulta_igual_a": {"acc": "PRUEBA_CUENTA"}},
        "PRUEBA_MCP_URL": {"servicio": "MCP", "tipo": "configuracion", "formato": "url_https", "host": "n8n.ejemplo.test",
                           "ruta": "/mcp-server/http"},
        "PRUEBA_MODO": {"servicio": "local", "tipo": "sobrante"},
    },
}
BUENOS = {"PRUEBA_API_TOKEN": TOKEN_A, "PRUEBA_OTRO_TOKEN": TOKEN_B, "PRUEBA_CLAVE_RARA": "Rr-9876543210zyxwvuTSRQ",
          "PRUEBA_CUENTA": "4242", "PRUEBA_PANEL": "https://panel.ejemplo.test/en/dashboard?acc=4242",
          "PRUEBA_MCP_URL": "https://n8n.ejemplo.test/mcp-server/http", "PRUEBA_MODO": "stdio"}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        carpeta = self.raiz / "clientes" / "cliente-prueba"
        carpeta.mkdir(parents=True)
        (carpeta / "politica.json").write_text(json.dumps({"cliente": "cliente-prueba", "prefijo_entorno": "PRUEBA_"}),
                                               encoding="utf-8")
        self.catalogo = carpeta / "variables-esperadas.json"
        self.catalogo.write_text(json.dumps(CATALOGO), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def estado(self, **cambios):
        valores = {**BUENOS, **cambios}
        return estado_credenciales("cliente-prueba", self.raiz, ProveedorEncadenado([valores]))["variables"]


class PresenciaYFormato(Base):
    def test_todo_correcto_sin_mostrar_valores(self):
        r = self.estado()
        self.assertTrue(all(v["presente"] for v in r.values()))
        self.assertTrue(all(v["formato"] in ("ok", None) for v in r.values()), r)
        texto = json.dumps(r)
        for valor in BUENOS.values():
            self.assertNotIn(valor, texto)

    def test_ausente(self):
        r = self.estado(PRUEBA_API_TOKEN="")
        self.assertEqual((r["PRUEBA_API_TOKEN"]["presente"], r["PRUEBA_API_TOKEN"]["formato"]), (False, None))

    def test_formatos_invalidos(self):
        casos = {
            "PRUEBA_API_TOKEN": ("valor-ficticio-reemplazar", "ejemplo"),
            "PRUEBA_OTRO_TOKEN": ("corto123", "corto"),
            "PRUEBA_CLAVE_RARA": ("con espacio 0123456789abc", "espacios"),
            "PRUEBA_CUENTA": ("42a", "entero"),
            "PRUEBA_MCP_URL": ("https://otro.ejemplo.test/mcp-server/http", "host"),
        }
        for nombre, (valor, motivo) in casos.items():
            r = self.estado(**{nombre: valor})
            self.assertIn(motivo, r[nombre]["formato"], nombre)
            self.assertNotIn(valor, json.dumps(r))
        self.assertIn("https", self.estado(PRUEBA_MCP_URL="http://n8n.ejemplo.test/mcp-server/http")["PRUEBA_MCP_URL"]["formato"])
        self.assertIn("ruta", self.estado(PRUEBA_MCP_URL="https://n8n.ejemplo.test/otra")["PRUEBA_MCP_URL"]["formato"])
        self.assertIn("credenciales", self.estado(
            PRUEBA_MCP_URL="https://u:p@n8n.ejemplo.test/mcp-server/http")["PRUEBA_MCP_URL"]["formato"])
        self.assertIn("acc", self.estado(PRUEBA_PANEL="https://panel.ejemplo.test/x?acc=1")["PRUEBA_PANEL"]["formato"])

    def test_mismo_secreto_en_dos_variables_por_nombre(self):
        r = self.estado(PRUEBA_CLAVE_RARA=TOKEN_A)
        self.assertEqual(r["PRUEBA_API_TOKEN"]["mismo_valor_que"], ["PRUEBA_CLAVE_RARA"])
        self.assertNotIn(TOKEN_A, json.dumps(r))
        self.assertNotIn("mismo_valor_que", self.estado()["PRUEBA_API_TOKEN"])


class Aislamiento(Base):
    def test_no_lee_variables_de_otro_prefijo(self):
        proveedor = ProveedorEncadenado([{**BUENOS, "BOTOPS_MAIL_CLAVE": "clave-correo-ficticia-123456",
                                          "OTRO_API_TOKEN": "OtroCliente-0123456789abc"}])
        with mock.patch.object(proveedor, "get", wraps=proveedor.get) as get:
            r = estado_credenciales("cliente-prueba", self.raiz, proveedor)
        self.assertTrue(all(c.args[0].startswith("PRUEBA_") for c in get.call_args_list))
        self.assertEqual(set(r["variables"]), set(CATALOGO["variables"]))

    def test_catalogo_con_nombre_ajeno_se_rechaza(self):
        otro = {**CATALOGO, "variables": {**CATALOGO["variables"], "BOTOPS_MAIL_CLAVE": {"tipo": "secreto"}}}
        self.catalogo.write_text(json.dumps(otro), encoding="utf-8")
        with self.assertRaises(ValueError):
            estado_credenciales("cliente-prueba", self.raiz, ProveedorEncadenado([BUENOS]))

    def test_catalogo_de_otro_cliente_se_rechaza(self):
        self.catalogo.write_text(json.dumps({**CATALOGO, "cliente": "otro"}), encoding="utf-8")
        with self.assertRaises(ValueError):
            estado_credenciales("cliente-prueba", self.raiz, ProveedorEncadenado([BUENOS]))


class PrefijoYProveedor(Base):
    def test_prefijo_vacio_o_invalido_se_rechaza(self):
        politica = self.raiz / "clientes" / "cliente-prueba" / "politica.json"
        for prefijo in ("", "prueba", "PRUEBA"):
            politica.write_text(json.dumps({"cliente": "cliente-prueba", "prefijo_entorno": prefijo}), encoding="utf-8")
            with self.assertRaises(ValueError, msg=prefijo):
                estado_credenciales("cliente-prueba", self.raiz, ProveedorEncadenado([BUENOS]))

    def test_proveedor_vacio_no_cae_en_el_real(self):
        with mock.patch.object(secretos, "proveedor_por_defecto", side_effect=AssertionError("proveedor real")):
            r = estado_credenciales("cliente-prueba", self.raiz, ProveedorEncadenado([{}]))
        self.assertFalse(any(v["presente"] for v in r["variables"].values()))


@unittest.skipUnless(REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL)
class CatalogoDeMiFuturo(unittest.TestCase):
    """Solo lee el catálogo y la política (sin valores): el proveedor es un diccionario vacío."""

    def test_el_catalogo_se_puede_versionar(self):
        import subprocess
        r = subprocess.run(["git", "-C", str(RAIZ_REAL), "check-ignore", "-q",
                            "clientes/mi-futuro/variables-esperadas.json"], capture_output=True)
        self.assertEqual(r.returncode, 1, "el catálogo no debe estar excluido por .gitignore")

    def test_nombres_con_prefijo_y_un_solo_requerido_por_conector(self):
        r = estado_credenciales("mi-futuro", RAIZ_REAL, ProveedorEncadenado([{}]))["variables"]
        self.assertTrue(all(n.startswith("MIFUTURO_") for n in r))
        requeridas = {n for n, v in r.items() if v["requerida_por"]}
        self.assertEqual(requeridas, {"MIFUTURO_LUCIDBOT_TOKEN"})
        self.assertFalse(any(v["presente"] for v in r.values()))
        self.assertFalse(any(n.startswith("MIFUTURO_") and "MAIL" in n for n in r))


class Cli(Base):
    def test_cli_usa_el_proveedor_y_no_muestra_valores(self):
        salida = io.StringIO()
        with mock.patch.object(secretos, "estado_credenciales",
                               lambda c: estado_credenciales(c, self.raiz, ProveedorEncadenado([BUENOS]))), \
                redirect_stdout(salida):
            self.assertEqual(cli.main(["credenciales", "cliente-prueba"]), 0)
        texto = salida.getvalue()
        self.assertIn("PRUEBA_API_TOKEN", texto)
        for valor in BUENOS.values():
            self.assertNotIn(valor, texto)


if __name__ == "__main__":
    unittest.main()
