"""Alcance real de un recurso de prueba tipo «carpeta en una cuenta real» (2026-11-04).

Documenta con una política y recursos ficticios lo que `politica.permitir` controla y lo que no:
el recurso es una cadena opaca comparada de forma exacta; no se interpreta la cuenta ni la carpeta.
"""
import unittest

from base import RAIZ  # noqa: F401  (añade herramientas/ al path)
from botops.politica import permitir

CARPETA = "lucidbot:9999999:carpeta:PRUEBAS-FICTICIAS"
POLITICA = {"cliente": "cliente-ficticio", "nivel": 2, "recursos_sandbox": [CARPETA]}


class AlcanceRecursoCarpeta(unittest.TestCase):
    def test_solo_coincidencia_exacta_de_la_cadena(self):
        self.assertTrue(permitir(POLITICA, "prueba_sandbox", CARPETA))
        for otro in ("lucidbot:9999999:carpeta:OTRA",          # otra carpeta de la misma cuenta
                     "lucidbot:9999999",                        # la cuenta entera
                     "lucidbot:9999999:carpeta:pruebas-ficticias",  # mayúsculas distintas
                     CARPETA + " ", CARPETA + "/flujo", None):
            self.assertFalse(permitir(POLITICA, "prueba_sandbox", otro), otro)

    def test_no_interpreta_cuenta_ni_carpeta(self):
        # La misma cadena con otro número de cuenta solo se rechaza porque no es idéntica:
        # el código no extrae ni compara el Account ID ni el id de la carpeta.
        ajena = {"cliente": "cliente-ficticio", "nivel": 2, "recursos_sandbox": ["lucidbot:1:carpeta:X"]}
        self.assertTrue(permitir(ajena, "prueba_sandbox", "lucidbot:1:carpeta:X"))
        self.assertFalse(permitir(ajena, "prueba_sandbox", "lucidbot:2:carpeta:X"))

    def test_el_recurso_no_abre_operaciones_de_nivel_3(self):
        for op in ("escritura_externa", "envio_mensaje", "publicacion", "campana"):
            d = permitir(POLITICA, op, CARPETA)
            self.assertFalse(d, op)
            self.assertIn("nivel 3", d.motivo)

    def test_prueba_sandbox_no_distingue_lo_que_hace_el_flujo(self):
        # La operación no lleva detalle: un flujo que llamara a una API externa, enviara a otro contacto
        # o transfiriera a un asesor real pasaría la misma comprobación. Eso solo lo controla el procedimiento.
        self.assertEqual(permitir(POLITICA, "prueba_sandbox", CARPETA).motivo, "permitido en nivel 2")

    def test_politica_vacia_bloquea(self):
        vacia = {"cliente": "cliente-ficticio", "nivel": 2, "recursos_sandbox": []}
        self.assertFalse(permitir(vacia, "prueba_sandbox", CARPETA))

    def test_nivel_1_bloquea_aunque_el_recurso_este_declarado(self):
        self.assertFalse(permitir(dict(POLITICA, nivel=1), "prueba_sandbox", CARPETA))


if __name__ == "__main__":
    unittest.main()
