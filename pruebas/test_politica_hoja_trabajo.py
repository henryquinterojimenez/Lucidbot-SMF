"""Operación «hoja_trabajo» (ADR 0018): hoja de cálculo de trabajo en Google Drive, solo si el recurso
está declarado en «recursos_hojas» del cliente. Política y recursos ficticios."""
import unittest

from base import RAIZ  # noqa: F401  (añade herramientas/ al path)
from botops.politica import NIVEL_MINIMO, permitir

HOJA = "drive:hoja:CLIENTE-FICTICIO-DATOS"
POLITICA = {"cliente": "cliente-ficticio", "nivel": 2, "recursos_hojas": [HOJA]}


class HojaTrabajo(unittest.TestCase):
    def test_nivel_2(self):
        self.assertEqual(NIVEL_MINIMO["hoja_trabajo"], 2)

    def test_permitida_solo_con_recurso_declarado(self):
        self.assertTrue(permitir(POLITICA, "hoja_trabajo", HOJA))
        for otro in ("drive:hoja:OTRA", "drive", "drive:hoja:cliente-ficticio-datos", HOJA + " ", None):
            self.assertFalse(permitir(POLITICA, "hoja_trabajo", otro), otro)

    def test_sin_lista_bloquea(self):
        self.assertFalse(permitir({"cliente": "cliente-ficticio", "nivel": 2}, "hoja_trabajo", HOJA))

    def test_nivel_1_bloquea(self):
        self.assertFalse(permitir(dict(POLITICA, nivel=1), "hoja_trabajo", HOJA))

    def test_deshabilitable(self):
        self.assertFalse(permitir(dict(POLITICA, operaciones_deshabilitadas=["hoja_trabajo"]), "hoja_trabajo", HOJA))

    def test_no_abre_nivel_3(self):
        for op in ("escritura_externa", "envio_mensaje", "publicacion", "campana"):
            self.assertFalse(permitir(POLITICA, op, HOJA), op)

    def test_la_hoja_no_es_sandbox_ni_al_reves(self):
        self.assertFalse(permitir(POLITICA, "prueba_sandbox", HOJA))
        sandbox = {"cliente": "cliente-ficticio", "nivel": 2, "recursos_sandbox": [HOJA]}
        self.assertFalse(permitir(sandbox, "hoja_trabajo", HOJA))


if __name__ == "__main__":
    unittest.main()
