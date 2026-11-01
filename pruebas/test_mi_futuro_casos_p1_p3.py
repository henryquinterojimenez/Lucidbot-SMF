"""Comprobaciones locales del conjunto de casos P-1 a P-3 de Mi Futuro.

Verifican el documento de casos, no el comportamiento del bot: las pruebas de
comportamiento requieren un bot o sandbox de pruebas y siguen sin ejecutarse.
"""
import json
import re
import unittest

from base import RAIZ

RUTA = RAIZ / "clientes" / "mi-futuro" / "propuestas" / "2026-10-31-pruebas-p1-p3.json"
CAMPOS = ("id", "propuesta", "momento", "entrada", "esperado", "origen",
          "tipo_prueba", "estado_ejecucion")
NUEVOS = ("P1-05", "P2-05", "P2-06", "P3-06", "P3-07")


def _textos(caso):
    yield from caso["entrada"]
    yield caso["momento"]
    yield caso["esperado"]
    yield caso.get("nota_entrada", "")


class CasosP1P3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.datos = json.loads(RUTA.read_text(encoding="utf-8"))
        cls.casos = cls.datos["casos"]

    def test_cliente_unico(self):
        self.assertEqual(self.datos["cliente"], "mi-futuro")

    def test_campos_obligatorios(self):
        for caso in self.casos:
            for campo in CAMPOS:
                self.assertIn(campo, caso, f"{caso.get('id')}: falta {campo}")
            self.assertIsInstance(caso["entrada"], list)
            self.assertTrue(caso["entrada"], caso["id"])

    def test_ids_unicos_y_formato(self):
        ids = [c["id"] for c in self.casos]
        self.assertEqual(len(ids), len(set(ids)))
        for i in ids:
            self.assertRegex(i, r"^P[123]-\d{2}$")

    def test_incluye_casos_nuevos(self):
        ids = {c["id"] for c in self.casos}
        for i in NUEVOS:
            self.assertIn(i, ids)

    def test_prefijo_coincide_con_propuesta(self):
        for caso in self.casos:
            self.assertEqual(caso["id"][:2], caso["propuesta"].replace("-", ""))

    def test_comportamiento_no_declarado_ejecutado(self):
        for caso in self.casos:
            self.assertEqual(caso["tipo_prueba"], "comportamiento", caso["id"])
            self.assertEqual(caso["estado_ejecucion"], "no_ejecutada", caso["id"])

    def test_separacion_declarada(self):
        sep = self.datos["separacion"]
        self.assertIn("comprobaciones_locales", sep)
        self.assertIn("pruebas_de_comportamiento", sep)

    def test_datos_sinteticos(self):
        textos = [(c["id"], t) for c in self.casos for t in (*_textos(c), c["origen"])]
        textos += list(self.datos["textos_propuestos_p3"].items())
        for nombre, texto in textos:
            self.assertNotIn("@", texto, nombre)
            sin_fechas = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", "", texto)
            self.assertIsNone(re.search(r"\d{7,}", re.sub(r"[\s.\-()]", "", sin_fechas)),
                              f"{nombre}: posible telefono o documento")

    def test_textos_propuestos_sin_frases_prohibidas(self):
        prohibidas = {p.lower() for c in self.casos for p in c.get("prohibido", [])}
        self.assertTrue(prohibidas)
        for nombre, texto in self.datos["textos_propuestos_p3"].items():
            for frase in prohibidas:
                self.assertNotIn(frase, texto.lower(), f"{nombre}: contiene «{frase}»")

    def test_textos_propuestos_no_confirman_sin_asesor(self):
        # Los mensajes del bot no confirman existencias, precio ni entrega.
        for nombre, texto in self.datos["textos_propuestos_p3"].items():
            self.assertIsNone(re.search(
                r"\b(confirmad[oa]|hay existencias|s[ií] (hay|tenemos)|tenemos disponible|"
                r"est[aá] listo|llega hoy|ya sali[oó]|abierto hoy|el precio es|vale \$?\d)",
                texto.lower()), nombre)

    def test_textos_p2_cumplen_reglas_de_henry(self):
        # Reglas 3 y 4 de la decision de P-2 (2026-11-01): sin confirmar ni prometer hora.
        textos = list(self.datos["textos_propuestos_p2"].items())
        textos += list(self.datos["textos_propuestos_p3"].items())
        for nombre, texto in textos:
            t = texto.lower()
            self.assertIsNone(re.search(
                r"\b(confirmad[oa]|s[ií] (hay|tenemos)|est[aá] listo|llega hoy|ya sali[oó]|"
                r"pago (recibido|confirmado))", t), nombre)
            self.assertIsNone(re.search(
                r"\b(a las \d|en \d+ (minutos|horas?)|mañana|en breve|pronto)\b", t), nombre)
            self.assertNotIn("vuelve a escribirnos", t, nombre)

    def test_cada_regla_de_henry_tiene_caso(self):
        cubiertas = {r for c in self.casos for r in c.get("regla_henry", [])}
        self.assertEqual(cubiertas, {1, 2, 3, 4, 5, 6})
        # Datos minimos fuera de horario (Henry, 2026-11-01).
        datos = {r for c in self.casos for r in c.get("regla_datos", [])}
        self.assertEqual(datos, {1, 2, 3, 4, 5, 6})

    def test_respuesta_tardia_reevalua_horario(self):
        ids = {c["id"] for c in self.casos}
        self.assertTrue({"P2-05", "P2-16", "P3-13"} <= ids)

    def test_casos_p3_nuevos_y_uso_de_textos(self):
        ids = {c["id"] for c in self.casos}
        for i in ("P3-08", "P3-09", "P3-10", "P3-11", "P3-12"):
            self.assertIn(i, ids)
        self.assertIn("dentro de horario", self.datos["uso_textos_propuestos_p3"])


if __name__ == "__main__":
    unittest.main()
