"""Pruebas de sesiones_auditoria con conversaciones sintéticas (especificación F2):
solo bot, humano tardío, varias transferencias, sin respuesta y cruce de medianoche."""
import json
import tempfile
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import base  # noqa: F401
from botops import sesiones_auditoria as sa

BOG = timezone(timedelta(hours=-5))


def t(texto):
    """Época en segundos de una fecha y hora de Bogotá 'AAAA-MM-DD HH:MM'."""
    return datetime.strptime(texto, "%Y-%m-%d %H:%M").replace(tzinfo=BOG).timestamp()


def E(cuando):
    return sa.Mensaje(t(cuando), True, "")


def B(cuando):
    return sa.Mensaje(t(cuando), False, sa.BOT)


def H(cuando, asesor="a-1"):
    return sa.Mensaje(t(cuando), False, asesor)


class Sesiones(unittest.TestCase):
    def test_solo_bot_con_respuesta(self):
        d = sa.describir([E("2026-09-01 09:00"), B("2026-09-01 09:00"), E("2026-09-01 09:01"), B("2026-09-01 09:01")])
        self.assertTrue(d["solo_bot"])
        self.assertFalse(d["sin_respuesta"])
        self.assertIsNone(d["espera"])
        self.assertEqual(d["inicia"], "paciente")

    def test_humano_tardio_espera_desde_el_ultimo_bot(self):
        d = sa.describir([E("2026-09-01 09:00"), B("2026-09-01 09:01"), E("2026-09-01 09:02"),
                          B("2026-09-01 09:03"), H("2026-09-01 11:03")])
        self.assertFalse(d["solo_bot"])
        self.assertEqual(d["espera"], 2 * 3600)

    def test_sin_bot_previo_espera_desde_el_primer_entrante(self):
        d = sa.describir([E("2026-09-01 09:00"), E("2026-09-01 09:05"), H("2026-09-01 09:30")])
        self.assertEqual(d["espera"], 30 * 60)

    def test_varias_transferencias_solo_cuenta_la_primera_respuesta_humana(self):
        d = sa.describir([E("2026-09-01 09:00"), B("2026-09-01 09:01"), H("2026-09-01 09:11"),
                          B("2026-09-01 10:00"), E("2026-09-01 10:01"), H("2026-09-01 13:00", "a-2")])
        self.assertEqual(d["espera"], 10 * 60)
        self.assertEqual(d["mensajes_humano"], 2)

    def test_sin_respuesta(self):
        d = sa.describir([E("2026-09-01 09:00"), B("2026-09-01 09:01"), E("2026-09-01 09:02")])
        self.assertTrue(d["sin_respuesta"])
        self.assertTrue(d["solo_bot"])

    def test_quien_inicia(self):
        self.assertEqual(sa.describir([B("2026-09-01 08:00"), E("2026-09-01 08:05")])["inicia"], "bot")
        self.assertEqual(sa.describir([H("2026-09-01 08:00"), E("2026-09-01 08:05")])["inicia"], "asesor")
        # Asesor que abre la sesión: no hay espera que medir.
        self.assertIsNone(sa.describir([H("2026-09-01 08:00")])["espera"])

    def test_pausa_mayor_a_24_h_parte_la_sesion(self):
        ms = [E("2026-09-01 09:00"), B("2026-09-01 09:01"), E("2026-09-02 09:00"), E("2026-09-03 09:02")]
        self.assertEqual([len(s) for s in sa.partir_sesiones(ms)], [3, 1])

    def test_percentil_y_mediana(self):
        self.assertEqual(sa.percentil(list(range(1, 11)), 0.9), 9)
        self.assertEqual(sa.percentil([5], 0.9), 5)
        self.assertEqual(sa.mediana([1, 3, 2, 10]), 2.5)
        self.assertIsNone(sa.mediana([]))


class Resumen(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def _jsonl(self, nombre, registros):
        ruta = Path(self.tmp.name) / nombre
        ruta.write_text("\n".join(json.dumps(r) for r in registros) + "\n", encoding="utf-8")
        return ruta

    def test_cruce_de_medianoche_usa_hora_de_bogota(self):
        # 2026-10-01 03:30 UTC es 2026-09-30 22:30 en Bogotá: la sesión es de septiembre.
        utc = datetime(2026, 10, 1, 3, 30, tzinfo=timezone.utc).timestamp()
        self._jsonl("a.jsonl", [{"c": "c-1", "d": 1, "t": utc}, {"c": "c-1", "d": 0, "s": "0", "t": utc + 3600 * 3}])
        r = sa.resumir(sa.leer(Path(self.tmp.name)), date(2026, 9, 1), date(2026, 10, 31))
        self.assertEqual(list(r["por_mes"]), ["2026-09"])
        self.assertEqual(r["por_mes"]["2026-09"]["sesiones"], 1)

    def test_tramos_iniciador_milisegundos_y_duplicados(self):
        reg = [
            # c-1: paciente inicia en el tramo A, responde un asesor a los 20 min
            {"c": "c-1", "d": 1, "t": t("2026-10-05 10:00")},
            {"c": "c-1", "d": 0, "s": "0", "t": t("2026-10-05 10:00") + 5},
            {"c": "c-1", "d": 0, "s": "a-7", "t": t("2026-10-05 10:20") + 5},
            # c-2: recordatorio del bot en el tramo B, en milisegundos, sin respuesta del paciente
            {"c": "c-2", "d": 0, "s": "0", "t": t("2026-10-12 08:00") * 1000},
            # c-3: paciente escribe en el tramo B y nadie responde
            {"c": "c-3", "d": 1, "t": t("2026-10-08 15:00")},
            # ficha de contacto sin tiempo: se ignora
            {"c": "c-3", "canal": "whatsapp"},
        ]
        self._jsonl("parte-1.jsonl", reg)
        self._jsonl("parte-2.jsonl", reg[:3])  # una parte repetida al reanudar no duplica mensajes
        por = sa.leer(Path(self.tmp.name))
        r = sa.resumir(por, date(2026, 7, 1), date(2026, 10, 31), corte=date(2026, 10, 6))
        self.assertEqual(r["total"]["sesiones"], 3)
        self.assertEqual(r["por_tramo"]["A"]["sesiones"], 1)
        self.assertEqual(r["por_tramo"]["B"]["sesiones"], 2)
        self.assertEqual(r["por_tramo_e_inicia"]["A | paciente"]["espera_mediana_min"], 20.0)
        self.assertEqual(r["por_tramo_e_inicia"]["B | bot"]["solo_bot"], 1)
        self.assertEqual(r["por_tramo_e_inicia"]["B | paciente"]["sin_respuesta_pct"], 100.0)
        self.assertEqual(r["ultimo_dia_con_bot_en_sesion_de_paciente"], "2026-10-05")
        self.assertEqual(r, sa.resumir(sa.leer(Path(self.tmp.name)), date(2026, 7, 1), date(2026, 10, 31), corte=date(2026, 10, 6)))

    def test_fuera_del_periodo_no_cuenta(self):
        self._jsonl("a.jsonl", [{"c": "c-1", "d": 1, "t": t("2026-06-30 23:00")}])
        r = sa.resumir(sa.leer(Path(self.tmp.name)), date(2026, 7, 1), date(2026, 10, 31))
        self.assertEqual(r["total"]["sesiones"], 0)
        self.assertIsNone(r["total"]["espera_mediana_min"])


if __name__ == "__main__":
    unittest.main()
