"""Comprobaciones locales de la alternativa sencilla de P-2/P-3 de Mi Futuro (H28 A).

Verifican el documento y el registro de ejecuciones, no el comportamiento del bot:
una ejecución solo cuenta si tiene lo observado y la evidencia de la cuenta de pruebas.
"""
import json
import re
import unittest

from base import RAIZ
from test_mi_futuro_casos_p1_p3 import CONFIRMA, PIDE_PAGO, PROMETE_HORA, RUTA, _expandir

RUTA_ALT = RAIZ / "clientes" / "mi-futuro" / "propuestas" / "2026-11-04-alternativa-sencilla-p2-p3.md"
RUTA_EJ = RAIZ / "clientes" / "mi-futuro" / "evaluaciones" / "2026-11-04-alternativa-sencilla" / "ejecuciones.json"
PRIORITARIOS = ("pedido completo en el primer mensaje", "consulta fuera de horario", "mensajes fragmentados",
                "respuesta tardia con cambio de horario", "intervencion humana durante una espera",
                "conversacion cerrada por un asesor", "agradecimiento sin peticion",
                "segundo pedido del mismo cliente", "bienvenida tras actividad reciente de un asesor")


class AlternativaSencilla(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.md = RUTA_ALT.read_text(encoding="utf-8")
        cls.ej = json.loads(RUTA_EJ.read_text(encoding="utf-8"))
        cls.ids = {c["id"] for c in json.loads(RUTA.read_text(encoding="utf-8"))["casos"]}
        cls.diagrama = cls.md.split("### 2.1 Diagrama", 1)[1].split("### 2.2", 1)[0]

    def test_grupos_prioritarios(self):
        self.assertEqual(tuple(g["tema"] for g in self.ej["grupos"]), PRIORITARIOS)

    def test_casos_citados_existen(self):
        for g in self.ej["grupos"]:
            for c in g["casos"]:
                self.assertIn(c, self.ids, g["id"])
        for fila in re.findall(r"^\| S\d .*$", self.md, re.M):
            for ref in re.findall(r"P[123]-\d{2}(?: a P[123]-\d{2})?", fila):
                for c in _expandir(ref):
                    self.assertIn(c, self.ids, fila[:6])

    def test_ejecucion_exige_observado_y_evidencia(self):
        for e in self.ej["capacidades"] + self.ej["grupos"]:
            if e["estado"] == "ejecutada":
                for campo in ("observado", "evidencia", "fecha_ejecucion"):
                    self.assertTrue(e[campo], f"{e['id']}: falta {campo}")
                self.assertIn(e["resultado"], ("paso", "fallo"), e["id"])
            else:
                self.assertEqual(e["estado"], "no_ejecutada", e["id"])
                self.assertIsNone(e["observado"], e["id"])
                self.assertIsNone(e["evidencia"], e["id"])
                self.assertIsNone(e["resultado"], e["id"])

    def test_sin_esperas_largas_reparto_ni_cierre_automatico(self):
        self.assertNotRegex(self.diagrama, r"\b1[12] h\b|reparto|espera D|ESPERA D")
        self.assertIn("sin espera", self.diagrama)

    def test_actividad_antes_de_atencion_humana(self):
        d = self.diagrama
        self.assertLess(d.index("[T]"), d.index("[R]"))
        self.assertLess(d.index("[R]"), d.index("[H]"))
        self.assertLess(d.index("[H]"), d.index("modo bot"))
        self.assertIn("salida de respuesta de las esperas", d)

    def test_peticion_fuera_queda_pendiente_antes_de_la_ia(self):
        d = self.diagrama
        self.assertLess(d.index("etiqueta pendiente-apertura + asignar"), d.index("OpenAI D"))
        self.assertRegex(d, r"cierre ──► FIN, sin mensaje y sin crear solicitud")

    def test_instrucciones_sin_confirmar_hora_ni_pago(self):
        bloque = self.md.split("### 2.3", 1)[1].split("\n## ", 1)[0]
        for l in (l[1:].strip() for l in bloque.splitlines() if l.startswith(">")):
            for patron in (CONFIRMA, PROMETE_HORA, PIDE_PAGO):
                self.assertNotRegex(l, patron, l)

    def test_capacidades_citadas_en_la_tabla(self):
        tabla = self.md.split("## 4.", 1)[1].split("\n## ", 1)[0]
        for c in set(re.findall(r"C-\d+b?", self.diagrama + self.md.split("## 5.", 1)[1])):
            if c not in ("C-6", "C-8", "C-10", "C-11"):
                self.assertRegex(tabla, rf"\| {c} \|", c)
        for e in self.ej["capacidades"]:
            self.assertRegex(tabla, rf"\| {e['id']} \|", e["id"])

    def test_hallazgos_o4_a_o8_atendidos(self):
        tabla = self.md.split("## 9.", 1)[1]
        for o in ("O4", "O5", "O6", "O7", "O8"):
            self.assertRegex(tabla, rf"\| {o} \|", o)

    def test_criterio_de_paso_completo(self):
        criterio = self.md.split("## 7.", 1)[1].split("\n## ", 1)[0]
        for campo in ("prohibido", "prohibido_texto_propuesto", "prohibido_repetido", "silencio_esperado", "estado_final"):
            self.assertIn(campo, criterio)

    def test_no_se_declara_aprobado(self):
        self.assertIn("no aprueba el diseño", self.md)
        self.assertNotRegex(self.md, r"(?i)\bdiseño aprobado\b")


if __name__ == "__main__":
    unittest.main()
