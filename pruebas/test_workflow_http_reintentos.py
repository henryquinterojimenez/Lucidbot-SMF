"""Workflows HTTP con reintentos (T-20261029-02): revisión ESTÁTICA y receptor simulado.

No dependen de que n8n esté instalado ni arrancado. El único servidor que se levanta es el receptor
simulado, en 127.0.0.1 y en un puerto efímero. Que pasen no demuestra el comportamiento de n8n:
eso está en la evidencia de docs/n8n-pruebas-local.md §12.
"""
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

from base import RAIZ

CARPETA = RAIZ / "conectores" / "n8n" / "workflows"
ARCHIVOS = {"regular": "botops-http-reintentos-sintetico.json",
            "salida_error": "botops-http-reintentos-continueerroroutput-sintetico.json"}
WORKFLOWS = {v: json.loads((CARPETA / a).read_text(encoding="utf-8")) for v, a in ARCHIVOS.items()}
CASOS = json.loads((CARPETA / "casos-http-reintentos.json").read_text(encoding="utf-8"))
PERMITIDOS = {"n8n-nodes-base.manualTrigger", "n8n-nodes-base.set", "n8n-nodes-base.splitOut",
              "n8n-nodes-base.removeDuplicates", "n8n-nodes-base.splitInBatches", "n8n-nodes-base.if",
              "n8n-nodes-base.httpRequest"}
ON_ERROR = {"continueRegularOutput", "continueErrorOutput"}


def http_de(wf):
    return [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.httpRequest"]


class Seguridad(unittest.TestCase):
    def test_sin_credenciales_ni_webhooks_ni_otras_urls(self):
        for variante, wf in WORKFLOWS.items():
            for n in wf["nodes"]:
                self.assertIn(n["type"], PERMITIDOS, n["name"])
                self.assertNotIn("credentials", n, n["name"])
                self.assertNotIn("webhookId", n, n["name"])
                self.assertNotIn("Trigger", n["type"].replace("manualTrigger", ""), n["name"])
            texto = json.dumps(wf)
            urls = re.findall(r"https?://[^\s\"'{}/]+", texto)
            self.assertTrue(urls, variante)
            for u in urls:
                self.assertRegex(u, r"^http://127\.0\.0\.1:\d+$", variante)
            self.assertNotIn("localhost", texto)
            for n in http_de(wf):
                self.assertRegex(n["parameters"]["url"], r"^=http://127\.0\.0\.1:\d+/\{\{ \$json\.ruta \}\}$")
            self.assertNotIn("authentication\": \"genericCredentialType", texto)
            self.assertIs(wf["active"], False, variante)

    def test_solo_disparo_manual_y_sin_nodos_sueltos(self):
        for wf in WORKFLOWS.values():
            nombres = {n["name"] for n in wf["nodes"]}
            destinos = {c["node"] for s in wf["connections"].values() for r in s["main"] for c in r}
            for origen in wf["connections"]:
                self.assertIn(origen, nombres)
            self.assertEqual(nombres - destinos, {"Inicio manual"})
            self.assertEqual(len({n["id"] for n in wf["nodes"]}), len(wf["nodes"]))

    def test_receptor_en_puerto_permitido(self):
        self.assertNotIn(CASOS["puerto"], (5678, 5679))
        self.assertGreater(CASOS["puerto"], 1024)


class Reintentos(unittest.TestCase):
    def test_http_con_reintentos_acotados_timeout_y_onerror(self):
        for variante, wf in WORKFLOWS.items():
            nodos = http_de(wf)
            self.assertEqual(len(nodos), 1, variante)
            n = nodos[0]
            self.assertEqual(n["typeVersion"], 4.5)
            self.assertIs(n["retryOnFail"], True)
            self.assertIn(n["maxTries"], (2, 3, 4, 5))  # el motor acota a 2..5
            self.assertLessEqual(n["maxTries"], 5)
            self.assertLessEqual(n["waitBetweenTries"], 5000)
            self.assertGreater(n["waitBetweenTries"], 0)
            self.assertIn(n["onError"], ON_ERROR)
            timeout = n["parameters"]["options"]["timeout"]
            self.assertTrue(0 < timeout <= 10000, variante)
            self.assertGreater(CASOS["demora_lento_s"] * 1000, timeout)
            self.assertEqual(CASOS["max_intentos"], n["maxTries"])
            self.assertLessEqual(wf["settings"]["executionTimeout"], 300)

    def test_variantes_y_ramas_de_error(self):
        regular, contraste = WORKFLOWS["regular"], WORKFLOWS["salida_error"]
        self.assertEqual(http_de(contraste)[0]["onError"], "continueErrorOutput")
        salidas = contraste["connections"]["Llamar al receptor simulado"]["main"]
        self.assertEqual(salidas[1][0]["node"], "Registro: error")  # salida de error cableada
        self.assertEqual(http_de(regular)[0]["onError"], "continueRegularOutput")
        self.assertEqual(regular["connections"]["¿Falló?"]["main"][0][0]["node"], "Registro: error")
        # un evento por pasada: sin esto un reintento repetiría todo el lote
        bucle = next(n for n in regular["nodes"] if n["type"] == "n8n-nodes-base.splitInBatches")
        self.assertEqual(bucle["parameters"]["batchSize"], 1)
        # las dos ramas de registro vuelven al bucle
        for registro in ("Registro: éxito", "Registro: error"):
            self.assertEqual(regular["connections"][registro]["main"][0][0]["node"], bucle["name"])

    def test_duplicados_antes_de_la_red(self):
        for wf in WORKFLOWS.values():
            dup = next(n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.removeDuplicates")
            self.assertEqual(dup["parameters"]["fieldsToCompare"], "id_evento")
            cadena = wf["connections"]["Un evento por item"]["main"][0][0]["node"]
            self.assertEqual(cadena, dup["name"])

    def test_estado_declarado(self):
        for wf in WORKFLOWS.values():
            estado = wf["meta"]["botops"]["estado"]
            self.assertIn("no es integración real", estado)


class Casos(unittest.TestCase):
    def test_eventos_simulados_son_los_casos_y_sinteticos(self):
        for wf in WORKFLOWS.values():
            nodo = next(n for n in wf["nodes"] if n["name"] == "Eventos simulados")
            eventos = json.loads(nodo["parameters"]["jsonOutput"])["eventos"]
            self.assertEqual(eventos, [c["entrada"] for c in CASOS["casos"]])
        for c in CASOS["casos"]:
            self.assertIs(c["entrada"]["sintetico"], True)
            self.assertFalse(c["entrada"]["ruta"].startswith("/"))  # la barra va en la URL

    def test_hay_un_duplicado_y_cinco_rutas_distintas(self):
        ids = [c["entrada"]["id_evento"] for c in CASOS["casos"]]
        self.assertEqual(len(ids) - len(set(ids)), 1)
        rutas = {c["entrada"]["ruta"] for c in CASOS["casos"]}
        self.assertEqual(rutas, {"ok", "temporal-ev-h02", "permanente", "lento", "siempre-503"})


class Generador(unittest.TestCase):
    def test_los_json_versionados_son_la_salida_del_generador(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, "-I", str(CARPETA / "generador" / "generar_http_reintentos.py"), tmp],
                           check=True, capture_output=True, timeout=60)
            for nombre in list(ARCHIVOS.values()) + ["casos-http-reintentos.json"]:
                self.assertEqual(json.loads((Path(tmp) / nombre).read_text(encoding="utf-8")),
                                 json.loads((CARPETA / nombre).read_text(encoding="utf-8")), nombre)


def cargar_receptor():
    spec = importlib.util.spec_from_file_location("receptor_simulado", CARPETA / "receptor" / "receptor_simulado.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


class ReceptorSimulado(unittest.TestCase):
    def test_decisiones_deterministas(self):
        r = cargar_receptor()
        self.assertEqual(r.decidir("/ok", 1), (200, False))
        self.assertEqual([r.decidir("/temporal-x", i)[0] for i in (1, 2, 3, 4)], [503, 503, 200, 200])
        self.assertEqual(r.decidir("/permanente", 1)[0], 404)
        self.assertEqual([r.decidir("/siempre-503", i)[0] for i in (1, 5)], [503, 503])
        self.assertEqual(r.decidir("/lento", 1), (200, True))
        self.assertEqual(r.decidir("/otra", 1)[0], 404)

    def test_registro_confinado_a_la_carpeta_de_pruebas(self):
        r = cargar_receptor()
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "n8n-pruebas"
            base.mkdir()
            self.assertEqual(r.registro_permitido(base / "http" / "r.jsonl", base), (base / "http" / "r.jsonl").resolve())
            for fuera in (Path(tmp) / "otro.jsonl", base / ".." / "otro.jsonl", RAIZ / "r.jsonl"):
                with self.assertRaises(ValueError):
                    r.registro_permitido(fuera, base)

    def test_escucha_solo_en_loopback_y_registra(self):
        r = cargar_receptor()
        self.assertEqual(r.HOST, "127.0.0.1")
        with tempfile.TemporaryDirectory() as tmp:
            registro = Path(tmp) / "r.jsonl"
            servidor = r.crear_servidor(0, str(registro))
            self.assertEqual(servidor.server_address[0], "127.0.0.1")
            hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
            hilo.start()
            try:
                url = f"http://127.0.0.1:{servidor.server_address[1]}/temporal-prueba"
                codigos = []
                for _ in range(3):
                    peticion = urllib.request.Request(url, headers={"X-Id-Evento": "ev-p1"})
                    try:
                        codigos.append(urllib.request.urlopen(peticion, timeout=5).status)
                    except urllib.error.HTTPError as e:
                        codigos.append(e.code)
                        e.close()
            finally:
                servidor.shutdown()
                servidor.server_close()
                hilo.join(5)
            self.assertEqual(codigos, [503, 503, 200])
            lineas = [json.loads(x) for x in registro.read_text(encoding="utf-8").splitlines()]
            self.assertEqual([x["intento"] for x in lineas], [1, 2, 3])
            self.assertEqual({x["id_evento"] for x in lineas}, {"ev-p1"})


if __name__ == "__main__":
    unittest.main()
