"""Pruebas del extractor de estructura n8n con exportaciones simuladas adversariales (datos sintéticos)."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from base import RAIZ
import extraer_estructura_n8n as ex

SCRIPT = RAIZ / "herramientas" / "extraer_estructura_n8n.py"

# Cada valor sensible sintético; ninguno puede aparecer como subcadena en la salida.
TOKEN_CABECERA = "tokCabecera9Xk2Qw7LmZp4Rt8VnB3"
TOKEN_QUERY = "tokQuery5Hd8Fg1JsKa6Ye2UcN9"
CLAVE_USERINFO = "passUserinfo7Zz3Mm1Qq"
USUARIO_USERINFO = "usuarioInfo42"
TELEFONO = "3001234567"
TELEFONO_FMT = "+57 300 123 4567"
CORREO = "persona.privada@ejemplo-sintetico.com"
SECRETO_CODE = "sk_live_CodeSecret0123456789abcdef"
SECRETO_AI = "AiTransformSecret0123456789xyz"
SECRETO_CMD = "CmdSecret0123456789abcdefghij"
SECRETO_SQL = "SqlSecret0123456789abcdefghij"
PIN_NOMBRE = "Maria Pinneada Sintetica"
PIN_DOC = "1020345678"
CRED_ID = "credId8a7b6c5d4e3f"
CRED_NOMBRE = "Cuenta Privada de Prueba Sintetica"
WEBHOOK_PATH = "ruta-secreta-del-webhook-9f8e7d6c"
SECRETO_EXPR = "exprSecret0123456789abcdefghij"
SECRETO_JSON = "jsonEnString0123456789abcdefgh"
NOTA = "Nota privada del sticky sintetica"
STATIC = "staticDataValor0123456789abcdef"
META = "metaInstanceIdValor0123456789ab"

SECRETOS = [
    TOKEN_CABECERA, TOKEN_QUERY, CLAVE_USERINFO, USUARIO_USERINFO, TELEFONO, "300 123 4567", CORREO,
    "persona.privada", SECRETO_CODE, SECRETO_AI, SECRETO_CMD, SECRETO_SQL, PIN_NOMBRE, PIN_DOC,
    CRED_ID, CRED_NOMBRE, WEBHOOK_PATH, SECRETO_EXPR, SECRETO_JSON, NOTA, STATIC, META,
    "Authorization", "Bearer", "/v1/clientes",
]


def exportacion_adversarial() -> dict:
    return {
        "id": "AbCd1234Ef",
        "name": f"Flujo de {CORREO}",
        "active": True,
        "pinData": {"Webhook": [{"json": {"nombre": PIN_NOMBRE, "cedula": PIN_DOC, "tel": TELEFONO}}]},
        "staticData": {"global": {"ultimo": STATIC}},
        "meta": {"instanceId": META},
        "shared": [{"role": "workflow:owner", "project": {"name": CORREO}}],
        "nodes": [
            {"name": "Webhook", "type": "n8n-nodes-base.webhook", "typeVersion": 2, "position": [0, 0],
             "webhookId": WEBHOOK_PATH,
             "parameters": {"httpMethod": "POST", "path": WEBHOOK_PATH, "options": {}}},
            {"name": "Consulta API", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2,
             "parameters": {
                 "method": "POST",
                 "url": f"https://{USUARIO_USERINFO}:{CLAVE_USERINFO}@api.secreta.example.com/v1/clientes"
                        f"?access_token={TOKEN_QUERY}",
                 "sendHeaders": True,
                 "headerParameters": {"parameters": [
                     {"name": "Authorization", "value": f"Bearer {TOKEN_CABECERA}"}]},
                 "sendBody": True,
                 "jsonBody": json.dumps({"clave": SECRETO_JSON, "nested": {"x": 1}}),
             },
             "credentials": {"httpHeaderAuth": {"id": CRED_ID, "name": CRED_NOMBRE}}},
            {"name": "Otra llamada", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4,
             "parameters": {"method": "={{ $json.m }}", "url": f"={{{{ 'https://x.com/' + '{SECRETO_EXPR}' }}}}"}},
            {"name": "Llamada token en query", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4,
             "parameters": {"method": "GET", "url": f"https://Api.Ejemplo.com:8443/ruta?key={TOKEN_QUERY}#{TOKEN_CABECERA}"}},
            {"name": f"Enviar a {TELEFONO}", "type": "n8n-nodes-base.set", "typeVersion": 3.4,
             "parameters": {"assignments": {"assignments": [
                 {"id": "a1", "name": "telefono", "value": TELEFONO_FMT, "type": "string"},
                 {"id": "a2", "name": "correo", "value": CORREO, "type": "string"},
                 {"id": "a3", "name": "calc", "value": f"={{{{ '{SECRETO_EXPR}' }}}}", "type": "string"}]}}},
            {"name": "Code", "type": "n8n-nodes-base.code", "typeVersion": 2,
             "parameters": {"jsCode": f"const k = '{SECRETO_CODE}';\nreturn items;"}},
            {"name": "AI Transform", "type": "n8n-nodes-base.aiTransform", "typeVersion": 1,
             "parameters": {"instructions": f"usa {SECRETO_AI}", "jsCode": f"// {SECRETO_AI}"}},
            {"name": "Ejecutar", "type": "n8n-nodes-base.executeCommand", "typeVersion": 1, "disabled": True,
             "parameters": {"command": f"curl -H 'X: {SECRETO_CMD}' http://x"}},
            {"name": "DB", "type": "n8n-nodes-base.postgres", "typeVersion": 2.5,
             "parameters": {"operation": "executeQuery", "query": f"select '{SECRETO_SQL}'"},
             "credentials": {"postgres": {"id": "pg1", "name": CRED_NOMBRE}}},
            {"name": "Nota", "type": "n8n-nodes-base.stickyNote", "typeVersion": 1,
             "notes": NOTA, "parameters": {"content": NOTA, "height": 100}},
            {"name": "Con claves dinamicas", "type": "n8n-nodes-base.set", "typeVersion": 1,
             "parameters": {"values": {CORREO: 1, f"{TELEFONO}": 2, "ok_campo": {"hondo": {"mas": {"y": {"z": {"w": {"v": 1}}}}}}}}},
        ],
        "connections": {
            "Webhook": {"main": [[{"node": "Consulta API", "type": "main", "index": 0}]]},
            "Consulta API": {"main": [[{"node": f"Enviar a {TELEFONO}", "type": "main", "index": 0},
                                       {"node": "Code", "type": "main", "index": 1}], []]},
            "Code": {"main": [[{"node": "DB", "type": "main", "index": 0}]],
                     "ai_tool": [[{"node": "AI Transform", "type": "ai_tool", "index": 0}]]},
        },
    }


def nodo(salida_wf, nombre):
    return next(n for n in salida_wf["nodes"] if n["name"] == nombre)


class ExtraccionTest(unittest.TestCase):
    def setUp(self):
        self.estructura, self.recuentos = ex.extraer(exportacion_adversarial())
        self.texto = json.dumps(self.estructura, ensure_ascii=False)
        self.wf = self.estructura["workflows"][0]

    def test_ningun_valor_sensible_en_la_salida(self):
        for secreto in SECRETOS:
            with self.subTest(secreto=secreto):
                self.assertNotIn(secreto, self.texto)

    def test_ningun_valor_sensible_ni_en_forma_escapada(self):
        escapado = json.dumps(self.estructura)
        for secreto in SECRETOS:
            self.assertNotIn(secreto, escapado)

    def test_estructura_basica(self):
        self.assertEqual(self.estructura["formato"], ex.FORMATO)
        self.assertEqual(self.wf["id"], "AbCd1234Ef")
        self.assertIs(self.wf["active"], True)
        self.assertEqual(len(self.wf["nodes"]), 11)
        n = nodo(self.wf, "Code")
        self.assertEqual(n["type"], "n8n-nodes-base.code")
        self.assertEqual(n["typeVersion"], 2)
        self.assertIs(n["disabled"], False)
        self.assertIs(nodo(self.wf, "Ejecutar")["disabled"], True)
        self.assertEqual(set(n), {"name", "type", "typeVersion", "disabled", "campos"})

    def test_campos_son_claves_ordenadas_sin_valores(self):
        webhook = nodo(self.wf, "Webhook")
        self.assertEqual(webhook["campos"], sorted(webhook["campos"]))
        self.assertIn("httpMethod", webhook["campos"])
        http = nodo(self.wf, "Consulta API")
        self.assertIn("headerParameters.parameters", http["campos"])
        self.assertIn("headerParameters.parameters.[].name", http["campos"])
        self.assertIn("url", http["campos"])

    def test_claves_dinamicas_y_profundidad(self):
        campos = nodo(self.wf, "Con claves dinamicas")["campos"]
        self.assertIn("values.<clave>", campos)
        self.assertIn("values.<clave>.hondo", campos)
        self.assertTrue(all(c.count(".") < ex.PROFUNDIDAD_MAX for c in campos))
        self.assertFalse([c for c in campos if c.endswith(".w") or c.endswith(".v")])

    def test_http_metodo_y_dominio(self):
        api = nodo(self.wf, "Consulta API")
        self.assertEqual(api["metodo"], "POST")
        self.assertEqual(api["dominio"], "*.example.com")
        self.assertEqual(set(api) - {"name", "type", "typeVersion", "disabled", "campos"},
                         {"metodo", "dominio"})

    def test_http_expresion_deja_vacio(self):
        otra = nodo(self.wf, "Otra llamada")
        self.assertEqual(otra["metodo"], "")
        self.assertEqual(otra["dominio"], "")

    def test_http_host_sin_ruta_query_puerto_ni_fragmento(self):
        n = nodo(self.wf, "Llamada token en query")
        self.assertEqual(n["dominio"], "*.ejemplo.com")
        self.assertEqual(n["metodo"], "GET")

    def test_webhook_solo_metodo_sin_path(self):
        w = nodo(self.wf, "Webhook")
        self.assertEqual(w["metodo"], "POST")
        self.assertEqual(w["dominio"], "")
        self.assertNotIn("path", w)
        self.assertNotIn(WEBHOOK_PATH, self.texto)

    def test_nodo_no_http_no_lleva_metodo_ni_dominio(self):
        self.assertNotIn("metodo", nodo(self.wf, "Code"))
        self.assertNotIn("dominio", nodo(self.wf, "Code"))

    def test_metodo_fuera_de_la_lista_blanca(self):
        self.assertEqual(ex._metodo("GET"), "GET")
        self.assertEqual(ex._metodo("post"), "POST")
        self.assertEqual(ex._metodo("SECRETO"), "")
        self.assertEqual(ex._metodo("={{ 'GET' }}"), "")
        self.assertEqual(ex._metodo(["POST", "GET"]), "GET,POST")
        self.assertEqual(ex._metodo(["POST", "X"]), "")
        self.assertEqual(ex._metodo(None), "")

    def test_host_casos_limite(self):
        casos = {
            "https://usuario:clave@host.com/x": "host.com",
            "https://a.b.host.com.co/x": "*.host.com.co",
            "https://host.com.co": "host.com.co",
            "https://10.0.0.5:5432/": "",
            "https://localhost/": "",
            "https://usuario:cl/ave@host.com/x": "",           # userinfo ambiguo
            "http://host.com\\@otro.com/": "",
            "https://{{ $json.d }}.com/x": "",
            "={{ $json.url }}": "",
            "api.com/x": "",
            "ftp://host.com": "",
            "https://josé-pérez.co/x": "",
            "https://hooksecret0123456789abcdefghij.example.com/x": "*.example.com",
            "https://a1b2c3d4e5f6tok.ngrok-free.app:8443/x": "*.ngrok-free.app",
            "https://[::1]/x": "",
            "https://Host.COM": "host.com",
            "https://xk3d9f0a1b2c.com/": "",
            "https://abcdefghijklmnopqrstuvwxyz.com/": "",
            "": "",
            None: "",
            7: "",
        }
        for url, esperado in casos.items():
            with self.subTest(url=url):
                self.assertEqual(ex._host(url), esperado)

    def test_aristas_con_nombres_de_nodo(self):
        aristas = self.wf["connections"]
        telefono_nodo = nodo(self.wf, f"Enviar a [TEL…67]")["name"]
        self.assertIn({"desde": "Webhook", "hacia": "Consulta API", "salida": "main:0", "entrada": "main:0"},
                      aristas)
        self.assertIn({"desde": "Consulta API", "hacia": telefono_nodo, "salida": "main:0", "entrada": "main:0"},
                      aristas)
        self.assertIn({"desde": "Consulta API", "hacia": "Code", "salida": "main:0", "entrada": "main:1"},
                      aristas)
        self.assertIn({"desde": "Code", "hacia": "AI Transform", "salida": "ai_tool:0", "entrada": "ai_tool:0"},
                      aristas)
        self.assertEqual(len(aristas), 5)
        nombres = {n["name"] for n in self.wf["nodes"]}
        for a in aristas:
            self.assertIn(a["desde"], nombres)
            self.assertIn(a["hacia"], nombres)
            self.assertEqual(set(a), {"desde", "hacia", "salida", "entrada"})

    def test_nombres_redactados_y_recortados(self):
        self.assertNotIn(TELEFONO, self.texto)
        self.assertIn("Enviar a [TEL…67]", [n["name"] for n in self.wf["nodes"]])
        self.assertNotIn("persona.privada", self.wf["name"])
        largo = exportacion_adversarial()
        largo["name"] = "Nombre largo " * 30
        largo["nodes"][0]["name"] = "nodo largo " * 30
        largo["connections"] = {"nodo largo " * 30: {"main": [[{"node": "nodo largo " * 30, "type": "main", "index": 0}]]}}
        est, _ = ex.extraer(largo)
        wf = est["workflows"][0]
        self.assertEqual(len(wf["name"]), ex.LONG_TEXTO)
        self.assertLessEqual(max(len(n["name"]) for n in wf["nodes"]), ex.LONG_TEXTO)
        self.assertEqual(wf["connections"][0]["desde"], wf["connections"][0]["hacia"])

    def test_nombres_que_colisionan_tras_redactar_siguen_distintos(self):
        wf = {"name": "w", "nodes": [
            {"name": "Llamar 3001234567", "type": "n8n-nodes-base.set", "typeVersion": 1, "parameters": {}},
            {"name": "Llamar 3009876567", "type": "n8n-nodes-base.set", "typeVersion": 1, "parameters": {}}],
            "connections": {"Llamar 3001234567": {"main": [[{"node": "Llamar 3009876567", "type": "main", "index": 0}]]}}}
        est, _ = ex.extraer(wf)
        nombres = [n["name"] for n in est["workflows"][0]["nodes"]]
        self.assertEqual(len(set(nombres)), 2)
        a = est["workflows"][0]["connections"][0]
        self.assertEqual((a["desde"], a["hacia"]), (nombres[0], nombres[1]))

    def test_credential_types_sin_id_ni_nombre(self):
        self.assertEqual(self.wf["credential_types"], ["httpHeaderAuth", "postgres"])
        for s in (CRED_ID, CRED_NOMBRE, "pg1"):
            self.assertNotIn(s, self.texto)

    def test_nodos_codigo_cuenta_y_longitud_sin_codigo(self):
        esperado = (len(f"const k = '{SECRETO_CODE}';\nreturn items;")
                    + len(f"usa {SECRETO_AI}") + len(f"// {SECRETO_AI}")
                    + len(f"curl -H 'X: {SECRETO_CMD}' http://x")
                    + len(f"select '{SECRETO_SQL}'"))
        self.assertEqual(self.wf["nodos_codigo"], {"cantidad": 4, "longitud_total": esperado})
        self.assertEqual(self.recuentos["codigo"], 4)

    def test_no_se_copian_claves_prohibidas(self):
        claves = set()

        def reunir(v):
            if isinstance(v, dict):
                claves.update(v)
                for x in v.values():
                    reunir(x)
            elif isinstance(v, list):
                for x in v:
                    reunir(x)
        reunir(self.estructura)
        for prohibida in ("pinData", "staticData", "meta", "shared", "credentials", "webhookId",
                          "parameters", "notes", "position", "path", "headers", "body", "code"):
            self.assertNotIn(prohibida, claves)
        self.assertLessEqual(claves, {"formato", "sin_nombres", "workflows", "name", "id", "active", "nodes", "type",
                                      "typeVersion", "disabled", "campos", "metodo", "dominio",
                                      "connections", "desde", "hacia", "salida", "entrada",
                                      "credential_types", "nodos_codigo", "cantidad", "longitud_total"})

    def test_tipo_y_version_no_confiables(self):
        wf = {"name": "w", "nodes": [{"name": "a", "type": f"raro {TOKEN_CABECERA}", "typeVersion": TOKEN_QUERY,
                                      "parameters": []}], "connections": []}
        est, _ = ex.extraer(wf)
        n = est["workflows"][0]["nodes"][0]
        self.assertEqual(n["type"], "<tipo>")
        self.assertIsNone(n["typeVersion"])
        self.assertEqual(n["campos"], [])
        self.assertNotIn(TOKEN_CABECERA, json.dumps(est))
        self.assertNotIn(TOKEN_QUERY, json.dumps(est))

    def test_credencial_con_clave_no_valida_se_descarta(self):
        wf = {"name": "w", "nodes": [{"name": "a", "type": "n8n-nodes-base.set", "typeVersion": 1,
                                      "parameters": {}, "credentials": {f"mal {TOKEN_CABECERA}": {}, "okApi": {}}}]}
        est, _ = ex.extraer(wf)
        self.assertEqual(est["workflows"][0]["credential_types"], ["okApi"])

    def test_formas_de_entrada(self):
        wf = exportacion_adversarial()
        for datos in (wf, [wf, copy.deepcopy(wf)], {"data": [wf]}):
            est, rec = ex.extraer(datos)
            self.assertEqual(rec["workflows"], len(est["workflows"]))
        self.assertEqual(len(ex.extraer([wf, wf])[0]["workflows"]), 2)
        with self.assertRaises(ex.ErrorEntrada):
            ex.extraer({"otra": 1})
        with self.assertRaises(ex.ErrorEntrada):
            ex.extraer("texto")
        est, rec = ex.extraer([wf, 5, "x"])
        self.assertEqual((rec["workflows"], rec["omitidos"]), (1, 2))


class EndurecimientoTest(unittest.TestCase):
    """Correcciones tras la evaluación adversarial: dominio, nombres, claves, tipos y límites."""

    def wf(self, nodos, **extra):
        d = {"name": "w", "nodes": nodos, "connections": {}}
        d.update(extra)
        return d

    def nodo(self, name="a", tipo="n8n-nodes-base.set", params=None, **kw):
        d = {"name": name, "type": tipo, "typeVersion": 1, "parameters": params or {}}
        d.update(kw)
        return d

    def salida(self, datos, **kw):
        return json.dumps(ex.extraer(datos, **kw)[0], ensure_ascii=False)

    def test_subdominios_con_token_se_sustituyen_por_asterisco(self):
        for url, esperado, secreto in (
                ("https://hooksecret0123456789abcdefghij.example.com/x", "*.example.com",
                 "hooksecret0123456789abcdefghij"),
                ("https://a1b2c3d4e5f6tok.ngrok-free.app:8443/x", "*.ngrok-free.app", "a1b2c3d4e5f6tok"),
                ("https://tokensub9.otro.com.co/x", "*.otro.com.co", "tokensub9")):
            with self.subTest(url=url):
                datos = self.wf([self.nodo(tipo="n8n-nodes-base.httpRequest", params={"url": url, "method": "GET"})])
                texto = self.salida(datos)
                self.assertNotIn(secreto, texto)
                self.assertEqual(ex.extraer(datos)[0]["workflows"][0]["nodes"][0]["dominio"], esperado)

    def test_dominio_registrable_sospechoso_queda_vacio(self):
        for host in ("tok9876543210abc.com", "a1b2c3d4e5f6.com", "xk3d9f0a1b2c.com.co",
                     "qwertyuiopasdfghjklz.net", "sub.zxcvbnm1234.org"):
            with self.subTest(host=host):
                self.assertEqual(ex._host(f"https://{host}/"), "")

    def test_sin_nombres_sustituye_todo_texto_del_usuario(self):
        datos = exportacion_adversarial()
        datos["name"] = "Bot de Pedro Perez"
        datos["nodes"][0]["name"] = "Llamar a Pedro Perez"
        datos["connections"]["Llamar a Pedro Perez"] = {"main": [[{"node": "Consulta API", "type": "main", "index": 0}]]}
        est, _ = ex.extraer(datos, sin_nombres=True)
        texto = json.dumps(est, ensure_ascii=False)
        self.assertNotIn("Pedro", texto)
        self.assertNotIn("Perez", texto)
        wf = est["workflows"][0]
        self.assertEqual(wf["name"], "workflow#1")
        self.assertEqual(wf["nodes"][0]["name"], "webhook#1")
        self.assertEqual(wf["nodes"][1]["name"], "httpRequest#2")
        nombres = [n["name"] for n in wf["nodes"]]
        self.assertEqual(len(set(nombres)), len(nombres))
        for a in wf["connections"]:
            self.assertRegex(a["desde"] + a["hacia"], r"^[A-Za-z<>]+#\d+[A-Za-z<>]+#\d+$")
        self.assertIn({"desde": "webhook#1", "hacia": "httpRequest#2", "salida": "main:0", "entrada": "main:0"},
                      wf["connections"])
        self.assertIs(est["sin_nombres"], True)
        for s in SECRETOS:
            self.assertNotIn(s, texto)

    def test_sin_nombres_por_cli_y_ayuda(self):
        with tempfile.TemporaryDirectory() as d:
            ent, sal = Path(d) / "e.json", Path(d) / "s.json"
            ent.write_text(json.dumps(exportacion_adversarial()), encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--sin-nombres", str(ent), str(sal)],
                               capture_output=True, text=True, errors="replace")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("workflow#1", sal.read_text(encoding="utf-8"))
            self.assertNotIn("Webhook", sal.read_text(encoding="utf-8"))
            ayuda = subprocess.run([sys.executable, "-I", str(SCRIPT), "--help"], capture_output=True,
                                   text=True, errors="replace")
            self.assertEqual(ayuda.returncode, 0)
            self.assertIn("--sin-nombres", ayuda.stdout)
            self.assertIn("MAS SEGURA", ayuda.stdout)
        self.assertIn("nombres de persona", ex.__doc__)
        self.assertIn("--sin-nombres", ex.__doc__)

    def test_nombres_sin_la_opcion_quitan_correo_dominio_y_tokens_mixtos(self):
        datos = self.wf([self.nodo(name="Enviar a ana.ficticia@tiendaficticia.com.co"),
                         self.nodo(name="Clave Xy7Qw9Lp en tiendaficticia.com.co"),
                         self.nodo(name="Llamar a Pedro Perez Gomez")],
                        name="Bot de juan@gmail.com")
        texto = self.salida(datos)
        for s in ("ana.ficticia", "tiendaficticia", "com.co", "Xy7Qw9Lp", "juan", "gmail", "Pedro", "Perez", "Gomez"):
            self.assertNotIn(s, texto)

    def test_claves_que_no_son_camelcase_se_sustituyen(self):
        datos = self.wf([self.nodo(params={"v": {"Carlos_Ramirez": 1, "sk_live_short12": 2, "Tk9fQ2xpZW50ZQ": 3,
                                               "campoValido": 4, "a1234": 5}})])
        campos = ex.extraer(datos)[0]["workflows"][0]["nodes"][0]["campos"]
        self.assertEqual(campos, ["v", "v.<clave>", "v.campoValido"])
        texto = self.salida(datos)
        for s in ("Carlos", "sk_live", "Tk9f"):
            self.assertNotIn(s, texto)

    def test_validacion_del_tipo(self):
        for bueno in ("n8n-nodes-base.set", "@n8n/n8n-nodes-langchain.agent", "n8n-nodes-base.httpRequest"):
            self.assertEqual(ex._tipo(bueno), bueno)
        for malo in ("juan.perez@gmail.com", "Set", "n8n-nodes-base", "a b.c", "N8N.set", None, 5, "x" * 200):
            self.assertEqual(ex._tipo(malo), "<tipo>", malo)

    def test_type_version_solo_numeros_finitos_y_razonables(self):
        for bueno in (0, 1, 4.2, 100):
            self.assertEqual(ex._numero(bueno), bueno)
        for malo in (float("nan"), float("inf"), -1, 101, 3001234567, True, "2", None):
            self.assertIsNone(ex._numero(malo), malo)

    def test_id_del_workflow_solo_si_parece_un_id(self):
        for id_, esperado in (("AbCd1234Ef", True), ("3115556677", False), ("abc", False), (3115556677, False),
                              ("a" * 30, False), ("juan@gmail.com", False)):
            est, _ = ex.extraer(self.wf([], id=id_))
            self.assertEqual("id" in est["workflows"][0], esperado, id_)

    def test_tipos_de_conexion_en_lista_blanca(self):
        datos = self.wf([self.nodo()], connections={"a": {
            "main": [[{"node": "a", "type": "tokTipoConn", "index": 0}]],
            "tokSalida9": [[{"node": "a"}]],
            "ai_tool": [[{"node": "a", "type": "ai_tool", "index": 2}]]}})
        est, _ = ex.extraer(datos)
        self.assertNotIn("tokTipoConn", json.dumps(est))
        self.assertNotIn("tokSalida9", json.dumps(est))
        entradas = sorted(a["entrada"] for a in est["workflows"][0]["connections"])
        self.assertEqual(entradas, ["<tipo>:0", "ai_tool:2"])

    def test_recursion_y_nan_no_rompen_ni_filtran(self):
        profundo = "[" * 100000 + "]" * 100000
        with tempfile.TemporaryDirectory() as d:
            ent, sal = Path(d) / "e.json", Path(d) / "s.json"
            ent.write_text(profundo, encoding="utf-8")
            with self.assertRaises(ex.ErrorEntrada) as cm:
                ex.procesar(ent, sal)
            self.assertNotIn("[", str(cm.exception))
            self.assertFalse(sal.exists())
            ent.write_text('{"name": "w", "nodes": [{"name": "a", "type": "n8n-nodes-base.set", '
                           '"typeVersion": NaN, "parameters": {}}], "connections": {}}', encoding="utf-8")
            ex.procesar(ent, sal)
            self.assertNotIn("NaN", sal.read_text(encoding="utf-8"))
            self.assertIsNone(json.loads(sal.read_text(encoding="utf-8"))["workflows"][0]["nodes"][0]["typeVersion"])
        with self.assertRaises(ValueError):
            json.dumps({"x": float("nan")}, allow_nan=False)


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.entrada = self.dir / "export.json"
        self.entrada.write_text(json.dumps({"data": [exportacion_adversarial()]}), encoding="utf-8")
        self.salida = self.dir / "estructura.json"

    def tearDown(self):
        self.tmp.cleanup()

    def ejecutar(self, *args):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *args], capture_output=True,
                              text=True, encoding="utf-8", errors="replace",
                              cwd=self.dir)

    def test_cli_escribe_salida_sin_secretos_e_imprime_solo_recuentos(self):
        r = self.ejecutar(str(self.entrada), str(self.salida))
        self.assertEqual(r.returncode, 0, r.stderr)
        contenido = self.salida.read_text(encoding="utf-8")
        for s in SECRETOS:
            self.assertNotIn(s, contenido)
            self.assertNotIn(s, r.stdout + r.stderr)
        self.assertNotIn("Webhook", r.stdout)
        self.assertIn("workflows: 1", r.stdout)
        self.assertIn("nodos: 11", r.stdout)
        self.assertEqual(json.loads(contenido)["formato"], ex.FORMATO)

    def test_no_sobrescribe_salida_existente(self):
        self.salida.write_text("ORIGINAL", encoding="utf-8")
        r = self.ejecutar(str(self.entrada), str(self.salida))
        self.assertEqual(r.returncode, 1)
        self.assertEqual(self.salida.read_text(encoding="utf-8"), "ORIGINAL")
        with self.assertRaises(ex.ErrorEntrada):
            ex.procesar(self.entrada, self.salida)
        self.assertEqual(self.salida.read_text(encoding="utf-8"), "ORIGINAL")

    def test_json_invalido_no_filtra_contenido(self):
        self.entrada.write_text(f'{{"x": "{TOKEN_CABECERA}" ', encoding="utf-8")
        r = self.ejecutar(str(self.entrada), str(self.salida))
        self.assertEqual(r.returncode, 1)
        self.assertNotIn(TOKEN_CABECERA, r.stdout + r.stderr)
        self.assertFalse(self.salida.exists())

    def test_formato_no_reconocido_no_crea_salida(self):
        self.entrada.write_text(json.dumps({"x": TOKEN_CABECERA}), encoding="utf-8")
        r = self.ejecutar(str(self.entrada), str(self.salida))
        self.assertEqual(r.returncode, 1)
        self.assertNotIn(TOKEN_CABECERA, r.stdout + r.stderr)
        self.assertFalse(self.salida.exists())

    def test_argumentos_incorrectos(self):
        self.assertEqual(self.ejecutar(str(self.entrada)).returncode, 2)
        self.assertEqual(self.ejecutar(str(self.dir / "no-existe.json"), str(self.salida)).returncode, 1)

    def test_el_script_no_importa_red(self):
        fuente = SCRIPT.read_text(encoding="utf-8")
        for modulo in ("socket", "urllib.request", "http.client", "requests", "subprocess"):
            self.assertNotIn(f"import {modulo}", fuente)


if __name__ == "__main__":
    unittest.main()
