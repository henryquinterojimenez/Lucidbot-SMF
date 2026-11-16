"""Pruebas del vigía semanal de Skool: cuándo toca revisar y qué cambió entre dos índices."""
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "herramientas"))

from botops import vigia_skool  # noqa: E402

SABADO = date(2026, 11, 14)
DOMINGO = date(2026, 11, 15)
LUNES = date(2026, 11, 16)


class TocaRevisar(unittest.TestCase):
    def test_ultimo_domingo(self):
        self.assertEqual(vigia_skool.ultimo_domingo(DOMINGO), DOMINGO)
        self.assertEqual(vigia_skool.ultimo_domingo(LUNES), DOMINGO)
        self.assertEqual(vigia_skool.ultimo_domingo(SABADO), date(2026, 11, 8))

    def test_nunca_revisado_toca(self):
        self.assertTrue(vigia_skool.toca_revisar(SABADO, None))

    def test_revisado_el_sabado_no_toca_ese_sabado(self):
        self.assertFalse(vigia_skool.toca_revisar(SABADO, SABADO))

    def test_revisado_el_sabado_toca_el_domingo(self):
        self.assertTrue(vigia_skool.toca_revisar(DOMINGO, SABADO))

    def test_domingo_perdido_se_recupera_el_lunes(self):
        self.assertTrue(vigia_skool.toca_revisar(LUNES, SABADO))

    def test_revisado_el_domingo_no_toca_hasta_el_siguiente(self):
        self.assertFalse(vigia_skool.toca_revisar(DOMINGO, DOMINGO))
        self.assertFalse(vigia_skool.toca_revisar(date(2026, 11, 21), DOMINGO))
        self.assertTrue(vigia_skool.toca_revisar(date(2026, 11, 22), DOMINGO))


class Comparar(unittest.TestCase):
    BASE = {"c1": {"a": "h1", "b": "h2"}, "c2": {"x": "h9"}}

    def test_sin_cambios(self):
        r = vigia_skool.comparar(self.BASE, json.loads(json.dumps(self.BASE)))
        self.assertEqual(r, {"nuevas": [], "cambiadas": [], "retiradas": [],
                             "cursos_nuevos": [], "cursos_retirados": []})

    def test_leccion_nueva_cambiada_y_retirada(self):
        actual = {"c1": {"a": "h1", "b": "OTRA", "n": "h3"}, "c2": {}}
        r = vigia_skool.comparar(self.BASE, actual)
        self.assertEqual(r["nuevas"], [("c1", "n")])
        self.assertEqual(r["cambiadas"], [("c1", "b")])
        self.assertEqual(r["retiradas"], [("c2", "x")])

    def test_curso_nuevo_y_retirado(self):
        actual = {"c1": self.BASE["c1"], "c3": {"z": "h"}}
        r = vigia_skool.comparar(self.BASE, actual)
        self.assertEqual(r["cursos_nuevos"], ["c3"])
        self.assertEqual(r["cursos_retirados"], ["c2"])
        self.assertEqual(r["nuevas"], [("c3", "z")])
        self.assertEqual(r["retiradas"], [("c2", "x")])


class Estado(unittest.TestCase):
    def test_sin_archivo_no_avisa(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(vigia_skool.aviso_inicio(Path(d), DOMINGO), "")
            self.assertIsNone(vigia_skool.ultima_revision(Path(d)))

    def test_marcar_y_aviso(self):
        with tempfile.TemporaryDirectory() as d:
            raiz = Path(d)
            (raiz / "tareas").mkdir()
            (raiz / vigia_skool.ESTADO).write_text('{"material": "../material"}', encoding="utf-8")
            self.assertIn("nunca", vigia_skool.aviso_inicio(raiz, SABADO))
            estado = vigia_skool.marcar(raiz, SABADO, "sin novedades")
            self.assertEqual(estado["material"], "../material")
            self.assertEqual(vigia_skool.ultima_revision(raiz), SABADO)
            self.assertEqual(vigia_skool.aviso_inicio(raiz, SABADO), "")
            aviso = vigia_skool.aviso_inicio(raiz, DOMINGO)
            self.assertIn("2026-11-14", aviso)
            self.assertIn("revisar-skool", aviso)
            self.assertTrue(aviso.isascii())

    def test_estado_corrupto_se_trata_como_nunca(self):
        with tempfile.TemporaryDirectory() as d:
            raiz = Path(d)
            (raiz / "tareas").mkdir()
            (raiz / vigia_skool.ESTADO).write_text("{no es json", encoding="utf-8")
            self.assertIsNone(vigia_skool.ultima_revision(raiz))
            self.assertIn("nunca", vigia_skool.aviso_inicio(raiz, SABADO))


if __name__ == "__main__":
    unittest.main()
