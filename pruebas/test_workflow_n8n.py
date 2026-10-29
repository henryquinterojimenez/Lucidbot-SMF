"""Workflow n8n sintético (T-20261024-59): revisión ESTÁTICA, no ejecución.

El workflow se ejecutó en un n8n 2.45.5 local (docs/n8n-pruebas-local.md, §5 y §11), pero estas
pruebas no dependen de n8n: comprueban la estructura del JSON, que solo use
nodos locales sin credenciales ni red, y que un oráculo independiente en Python, aplicado a los
casos sintéticos, dé las salidas esperadas con las mismas reglas que llevan los nodos. Que pasen
no demuestra que n8n ejecute el workflow igual.
"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from base import RAIZ

CARPETA = RAIZ / "conectores" / "n8n" / "workflows"
WORKFLOW = json.loads((CARPETA / "botops-eventos-sintetico.json").read_text(encoding="utf-8"))
CASOS = json.loads((CARPETA / "casos-eventos-sinteticos.json").read_text(encoding="utf-8"))
REGLAS = CASOS["reglas"]
# Solo nodos que no salen de la instancia ni usan credenciales.
PERMITIDOS = {"n8n-nodes-base.manualTrigger", "n8n-nodes-base.set", "n8n-nodes-base.splitOut", "n8n-nodes-base.if",
              "n8n-nodes-base.removeDuplicates", "n8n-nodes-base.switch", "n8n-nodes-base.noOp"}


def nodo(nombre):
    return next(n for n in WORKFLOW["nodes"] if n["name"] == nombre)


def oraculo(eventos):
    """Lógica esperada, escrita aparte del workflow, sobre las reglas de los casos."""
    salidas, vistos = [], set()
    for e in eventos:
        motivo = None
        comprobaciones = [
            ("id_evento", isinstance(e.get("id_evento"), str) and e["id_evento"].strip() != ""),
            ("contacto", isinstance(e.get("contacto"), str) and re.match(REGLAS["contacto"], e["contacto"]) is not None),
            ("canal", e.get("canal") in REGLAS["canales"]),
            ("sintetico", e.get("sintetico") is True),
            ("fecha", isinstance(e.get("fecha"), str) and re.match(REGLAS["fecha"], e["fecha"]) is not None),
            ("texto", isinstance(e.get("texto"), str)),
        ]
        for nombre, ok in comprobaciones:
            if not ok:
                motivo = nombre
                break
        if motivo:
            salidas.append({"resultado": "rechazado_validacion", "motivo": motivo})
            continue
        if e["id_evento"] in vistos:
            salidas.append({"resultado": "descartado_duplicado"})
            continue
        vistos.add(e["id_evento"])
        texto = e["texto"].lower()
        clase = next((c["clase"] for c in REGLAS["clases"] if any(p in texto for p in c["palabras"])), "otro")
        salidas.append({"resultado": "procesado", "clase": clase, "aviso": clase in REGLAS["avisan"]})
    return salidas


class Estructura(unittest.TestCase):
    def test_nombres_e_ids_unicos(self):
        nombres = [n["name"] for n in WORKFLOW["nodes"]]
        ids = [n["id"] for n in WORKFLOW["nodes"]]
        self.assertEqual(len(nombres), len(set(nombres)))
        self.assertEqual(len(ids), len(set(ids)))

    def test_conexiones_validas_y_sin_nodos_sueltos(self):
        nombres = {n["name"] for n in WORKFLOW["nodes"]}
        destinos = set()
        for origen, salidas in WORKFLOW["connections"].items():
            self.assertIn(origen, nombres)
            for rama in salidas["main"]:
                for c in rama:
                    self.assertIn(c["node"], nombres)
                    destinos.add(c["node"])
        disparadores = {n["name"] for n in WORKFLOW["nodes"] if n["type"].endswith("Trigger")}
        self.assertEqual(disparadores, {"Inicio manual"})
        self.assertEqual(nombres - destinos, disparadores)

    def test_solo_nodos_locales_sin_credenciales_ni_red(self):
        for n in WORKFLOW["nodes"]:
            self.assertIn(n["type"], PERMITIDOS, n["name"])
            self.assertNotIn("credentials", n, n["name"])
            self.assertNotIn("webhookId", n, n["name"])
        texto = json.dumps(WORKFLOW)
        self.assertIsNone(re.search(r"https?://", texto))
        self.assertFalse(WORKFLOW["active"])

    def test_declarado_como_ejecutado_con_simulados(self):
        estado = WORKFLOW["meta"]["botops"]["estado"]
        self.assertIn("ejecutado en n8n 2.45.5 local con datos y destinos simulados", estado)
        self.assertIn("no es integración real", estado)
        self.assertNotIn("NO ejecutado", estado)

    def test_ramas_del_if_y_del_switch(self):
        c = WORKFLOW["connections"]
        self.assertEqual(c["¿Evento válido?"]["main"][1][0]["node"], "Rechazo: validación")
        salidas_switch = [r[0]["node"] for r in c["Clasificar"]["main"]]
        self.assertEqual(salidas_switch, [f"Clase: {x['clase']}" for x in REGLAS["clases"]])
        self.assertEqual(nodo("Clasificar")["parameters"]["options"]["fallbackOutput"], "extra")

    def test_cableado_de_crm_y_aviso(self):
        c = WORKFLOW["connections"]
        for x in REGLAS["clases"]:
            self.assertEqual(c[f"Clase: {x['clase']}"]["main"], [[{"node": "CRM simulado", "type": "main", "index": 0}]])
        self.assertEqual(c["CRM simulado"]["main"][0][0]["node"], "¿Requiere aviso?")
        self.assertEqual(c["¿Requiere aviso?"]["main"][0][0]["node"], "Aviso simulado")  # verdadero
        self.assertEqual(c["¿Requiere aviso?"]["main"][1][0]["node"], "Sin aviso")       # falso
        self.assertEqual(c["¿Evento válido?"]["main"][0][0]["node"], "Quitar duplicados")

    def test_nunca_compra_verificada(self):
        self.assertNotIn("compra_verificada", [x["clase"] for x in REGLAS["clases"]])
        texto = json.dumps(WORKFLOW["nodes"], ensure_ascii=False)
        self.assertNotIn("'compra_verificada'", texto)
        self.assertNotIn('"compra_verificada"', texto)


class ReglasCoinciden(unittest.TestCase):
    """Las reglas del oráculo son las que llevan los nodos."""

    def test_eventos_simulados_son_los_casos(self):
        eventos = json.loads(nodo("Eventos simulados")["parameters"]["jsonOutput"])["eventos"]
        self.assertEqual(eventos, [c["entrada"] for c in CASOS["casos"]])

    def test_validacion(self):
        expr = [c["leftValue"] for c in nodo("¿Evento válido?")["parameters"]["conditions"]["conditions"]]
        self.assertEqual(len(expr), len(REGLAS["orden_validacion"]))
        self.assertIn(REGLAS["contacto"], expr[1])
        self.assertIn(REGLAS["fecha"], expr[4])
        for canal in REGLAS["canales"]:
            self.assertIn(f"'{canal}'", expr[2])
        self.assertIn("=== true", expr[3])
        self.assertEqual(nodo("¿Evento válido?")["parameters"]["conditions"]["combinator"], "and")

    def test_motivo_en_el_mismo_orden(self):
        motivo = next(a["value"] for a in nodo("Rechazo: validación")["parameters"]["assignments"]["assignments"]
                      if a["name"] == "motivo")
        posiciones = [motivo.index(f"'{m}'") for m in REGLAS["orden_validacion"]]
        self.assertEqual(posiciones, sorted(posiciones))

    def test_clasificacion(self):
        reglas = nodo("Clasificar")["parameters"]["rules"]["values"]
        for regla, esperada in zip(reglas, REGLAS["clases"]):
            self.assertEqual(regla["outputKey"], esperada["clase"])
            self.assertEqual([c["rightValue"] for c in regla["conditions"]["conditions"]], esperada["palabras"])
            self.assertEqual(regla["conditions"]["combinator"], "or")
            self.assertFalse(regla["conditions"]["options"]["caseSensitive"])

    def test_duplicados_por_id(self):
        p = nodo("Quitar duplicados")["parameters"]
        self.assertEqual((p["operation"], p["compare"], p["fieldsToCompare"]),
                         ("removeDuplicateInputItems", "selectedFields", "id_evento"))

    def test_aviso_solo_para_pedido_y_reclamo(self):
        expr = nodo("¿Requiere aviso?")["parameters"]["conditions"]["conditions"][0]["leftValue"]
        for clase in REGLAS["avisan"]:
            self.assertIn(f"'{clase}'", expr)


class Generador(unittest.TestCase):
    def test_los_json_versionados_son_la_salida_del_generador(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, "-I", str(CARPETA / "generador" / "generar_eventos_sintetico.py"), tmp],
                           check=True, capture_output=True, timeout=60)
            for nombre in ("botops-eventos-sintetico.json", "casos-eventos-sinteticos.json"):
                self.assertEqual(json.loads((Path(tmp) / nombre).read_text(encoding="utf-8")),
                                 json.loads((CARPETA / nombre).read_text(encoding="utf-8")), nombre)


class Casos(unittest.TestCase):
    def test_salidas_esperadas(self):
        obtenidas = oraculo([c["entrada"] for c in CASOS["casos"]])
        for caso, salida in zip(CASOS["casos"], obtenidas):
            self.assertEqual(salida, caso["esperado"], caso["caso"])

    def test_cubre_cada_rama(self):
        esperados = [c["esperado"] for c in CASOS["casos"]]
        self.assertEqual({e.get("motivo") for e in esperados if e["resultado"] == "rechazado_validacion"},
                         set(REGLAS["orden_validacion"]))
        self.assertEqual({e.get("clase") for e in esperados if e["resultado"] == "procesado"},
                         {c["clase"] for c in REGLAS["clases"]})
        self.assertIn("descartado_duplicado", {e["resultado"] for e in esperados})

    def test_datos_sinteticos(self):
        for c in CASOS["casos"]:
            e = c["entrada"]
            if c["esperado"].get("motivo") not in ("contacto", "sintetico"):
                self.assertTrue(re.match(REGLAS["contacto"], e["contacto"]), c["caso"])
                self.assertIs(e["sintetico"], True)
            if isinstance(e.get("fecha"), str) and "T" in e["fecha"]:
                datetime.fromisoformat(e["fecha"])


if __name__ == "__main__":
    unittest.main()
