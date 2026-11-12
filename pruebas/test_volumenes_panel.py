"""Pruebas de volumenes_panel con series sintéticas (ningún dato real)."""
import tempfile
import unittest
from datetime import date
from pathlib import Path

import base  # noqa: F401  (añade herramientas/ a sys.path)
from botops import volumenes_panel as vp


def _csv(carpeta, nombre, lineas):
    ruta = Path(carpeta) / nombre
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return ruta


class VolumenesPanel(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_suma_por_mes_y_respeta_el_periodo(self):
        ruta = _csv(self.tmp.name, "a.csv", ['"date","total"', "2026-07-31,9", "2026-08-01,2", "2026-08-31,3",
                                              "2026-09-15,4", "2026-11-01,7"])
        columnas, serie = vp.leer_serie(ruta)
        r = vp.resumir(columnas, serie, date(2026, 8, 1), date(2026, 10, 31))["columnas"]["total"]
        self.assertEqual(r["meses"]["2026-08"]["total"], 5)
        self.assertEqual(r["meses"]["2026-09"]["total"], 4)
        self.assertNotIn("2026-07", r["meses"])
        self.assertNotIn("2026-11", r["meses"])
        self.assertEqual(r["total_periodo"], 9)

    def test_mes_parcial_y_mes_sin_dato_no_son_cero(self):
        ruta = _csv(self.tmp.name, "b.csv", ["date,bot,human", "2026-07-10,0,0", "2026-08-10,0,0",
                                              "2026-08-24,1,5", "2026-09-01,2,0"])
        columnas, serie = vp.leer_serie(ruta)
        r = vp.resumir(columnas, serie, date(2026, 7, 1), date(2026, 9, 30))["columnas"]
        self.assertEqual(r["human"]["primer_dia_con_dato"], "2026-08-24")
        self.assertEqual(r["human"]["meses"]["2026-07"]["estado"], "sin dato")
        self.assertIsNone(r["human"]["meses"]["2026-07"]["total"])
        self.assertEqual(r["human"]["meses"]["2026-08"]["estado"], "parcial desde 2026-08-24")
        self.assertEqual(r["human"]["meses"]["2026-09"]["estado"], "completo")
        self.assertEqual(r["human"]["meses"]["2026-09"]["total"], 0)  # dentro de cobertura: cero real
        self.assertEqual(r["bot"]["total_periodo"], 3)

    def test_columna_siempre_en_cero_queda_sin_dato(self):
        ruta = _csv(self.tmp.name, "c.csv", ["date,total", "2026-08-01,0", "2026-09-01,"])
        columnas, serie = vp.leer_serie(ruta)
        r = vp.resumir(columnas, serie, date(2026, 8, 1), date(2026, 9, 30))["columnas"]["total"]
        self.assertIsNone(r["primer_dia_con_dato"])
        self.assertIsNone(r["total_periodo"])
        self.assertEqual(r["meses"]["2026-08"]["estado"], "sin dato")

    def test_carpeta_omite_archivos_sin_serie_diaria_y_es_reproducible(self):
        _csv(self.tmp.name, "serie.csv", ["date,total", "2026-08-01,1"])
        _csv(self.tmp.name, "totales.csv", ['"type","total"', '"bot","10"'])
        a = vp.resumir_carpeta(Path(self.tmp.name), date(2026, 8, 1), date(2026, 8, 31))
        b = vp.resumir_carpeta(Path(self.tmp.name), date(2026, 8, 1), date(2026, 8, 31))
        self.assertEqual(a, b)
        self.assertEqual(a["sin_serie_diaria"], ["totales.csv"])
        self.assertEqual(list(a["archivos"]), ["serie.csv"])


if __name__ == "__main__":
    unittest.main()
