"""Pruebas de la línea de protección (datos sintéticos)."""
import unittest

import base  # noqa: F401  (prepara la ruta de importación)
from botops import linea_proteccion as lp

BASE = {"cliente": "sintetico", "flujos_protegidos": [{"id": "11", "nombre": "Recordatorio"},
                                                      {"id": "22", "nombre": "Cancelación"}]}


class LineaProteccion(unittest.TestCase):
    def test_intactos(self):
        r = lp.comparar(BASE, {"data": [{"id": 11, "name": "Recordatorio"}, {"id": 22, "name": "Cancelación"},
                                        {"id": 33, "name": "Otro"}]})
        self.assertTrue(r["ok"])
        self.assertEqual(r["intactos"], ["11", "22"])
        self.assertEqual(r["total_flujos_en_la_cuenta"], 3)

    def test_falta_uno(self):
        r = lp.comparar(BASE, [{"id": 11, "name": "Recordatorio"}])
        self.assertFalse(r["ok"])
        self.assertEqual(r["faltan"], ["22"])

    def test_renombrado(self):
        r = lp.comparar(BASE, [{"id": 11, "name": "Recordatorio v2"}, {"id": 22, "name": "Cancelación"}])
        self.assertFalse(r["ok"])
        self.assertEqual(r["renombrados"], ["11"])

    def test_respuesta_inesperada_no_da_por_bueno(self):
        self.assertFalse(lp.comparar(BASE, {"error": "x"})["ok"])


if __name__ == "__main__":
    unittest.main()
