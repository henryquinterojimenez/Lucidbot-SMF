"""Pruebas del motor de indicadores de atención (datos sintéticos, calculados a mano)."""
import csv
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # también con «python -m unittest pruebas.…»
from base import DATOS, RAIZ  # noqa: E402
from botops import metricas_atencion as ma
from botops.metricas_atencion import ErrorEntrada, ejecutar

CORTE = "2026-11-10T12:00:00-05:00"
COB_TODA = [("exp.csv", "2025-11-01", CORTE)]
CABECERA = ["contacto", "conversacion", "canal", "ts", "tipo", "actor", "equipo", "valor", "fuente"]


def ev(contacto, conv, ts, tipo, actor="", canal="whatsapp", equipo="", valor="", fuente="exp.csv"):
    return [contacto, conv, canal, ts if "T" not in ts or ts[-6] in "+-" or ts.endswith("Z") else ts + "-05:00",
            tipo, actor, equipo, valor, fuente]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="metricas-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def correr(self, filas, cobertura=COB_TODA, cabecera=CABECERA, extra=None, corte=CORTE, **kw):
        ent = self.tmp / "in"
        ent.mkdir(exist_ok=True)
        with open(ent / "eventos.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(cabecera)
            w.writerows(filas)
        with open(ent / "cobertura.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["fuente", "desde", "hasta"])
            w.writerows(cobertura)
        for nombre, contenido in (extra or {}).items():
            (ent / nombre).write_text(contenido, encoding="utf-8")
        return ejecutar(ent, self.tmp / "out", corte, **kw)


class TestEstadisticos(unittest.TestCase):
    def test_p90_rango_mas_cercano(self):
        self.assertEqual(ma.percentil90(range(1, 11)), 9)        # ⌈9⌉ = 9
        self.assertEqual(ma.percentil90(range(1, 12)), 10)       # ⌈9,9⌉ = 10
        self.assertEqual(ma.percentil90([7]), 7)
        self.assertEqual(ma.percentil90([5, 1, 3]), 5)           # ⌈2,7⌉ = 3
        self.assertIsNone(ma.percentil90([]))

    def test_estadisticos_con_n(self):
        self.assertEqual(ma.estadisticos([10, 20, 30, 100]),
                         {"n": 4, "mediana": 25.0, "promedio": 40.0, "p90": 100})
        self.assertEqual(ma.estadisticos([]), {"n": 0, "mediana": None, "promedio": None, "p90": None})

    def test_intervalos_limite_inferior_incluido(self):
        casos = {0: "<1 min", 59.9: "<1 min", 60: "1-5 min", 299: "1-5 min", 300: "5-15 min",
                 900: "15-60 min", 3599: "15-60 min", 3600: "1-4 h", 14400: "4-24 h",
                 86399: "4-24 h", 86400: ">24 h", 10 ** 7: ">24 h"}
        for s, etiqueta in casos.items():
            self.assertEqual(ma.intervalo(s), etiqueta, s)

    def test_variacion(self):
        meses = ["a", "b", "c", "d", "e"]
        v = ma.variacion({"a": 10, "b": 15, "c": 0, "d": 5, "e": None}, meses)
        self.assertEqual(v, {"a": None, "b": 0.5, "c": -1.0, "d": None, "e": None})


class TestCoberturaYMeses(Base):
    def test_fuera_de_cobertura_null_dentro_sin_eventos_cero(self):
        r = self.correr([ev("c-1", "v-1", "2026-02-10T10:00:00", "entrante")],
                        cobertura=[("exp.csv", "2026-01-01", CORTE)])
        v01 = r["indicadores"]["V01"]["mensual"]
        self.assertIsNone(v01["2025-11"])
        self.assertIsNone(v01["2025-12"])
        self.assertEqual(v01["2026-01"], 0)
        self.assertEqual(v01["2026-02"], 1)
        self.assertEqual(r["indicadores"]["V01"]["meses_con_dato"], 10)
        self.assertEqual(r["meta"]["meses_sin_cobertura"], ["2025-11", "2025-12"])

    def test_mes_cubierto_en_parte_queda_sin_dato(self):
        r = self.correr([ev("c-1", "v-1", "2025-11-20T10:00:00", "entrante")],
                        cobertura=[("exp.csv", "2025-11-15", CORTE)])
        self.assertIsNone(r["indicadores"]["V01"]["mensual"]["2025-11"])
        self.assertEqual(r["meta"]["meses_cobertura_parcial"], ["2025-11"])

    def test_mes_incompleto_aparte_y_fuera_del_total(self):
        r = self.correr([ev("c-1", "v-1", "2026-10-31T23:59:00", "entrante"),
                         ev("c-2", "v-2", "2026-11-01T00:00:00", "entrante"),
                         ev("c-3", "v-3", "2026-11-05T10:00:00", "entrante")])
        v04 = r["indicadores"]["V04"]
        self.assertEqual(r["meta"]["mes_incompleto"], "2026-11")
        self.assertEqual(v04["mensual"]["2026-10"], 1)
        self.assertEqual(v04["incompleto"], 2)
        self.assertEqual(v04["total"], 1)
        self.assertNotIn("2026-11", v04["mensual"])

    def test_zona_bogota_asigna_mes(self):
        # 2026-01-01T03:00Z = 2025-12-31 22:00 en Bogotá
        r = self.correr([ev("c-1", "v-1", "2026-01-01T03:00:00Z", "entrante")])
        self.assertEqual(r["indicadores"]["V04"]["mensual"]["2025-12"], 1)
        self.assertEqual(r["indicadores"]["V04"]["mensual"]["2026-01"], 0)

    def test_eventos_posteriores_al_corte_se_excluyen(self):
        r = self.correr([ev("c-1", "v-1", "2026-11-10T11:00:00", "entrante"),
                         ev("c-1", "v-1", "2026-11-10T13:00:00", "entrante")])
        self.assertEqual(r["indicadores"]["V04"]["incompleto"], 1)
        self.assertEqual(r["meta"]["eventos_posteriores_al_corte"], 1)

    def test_promedio_diario_mes_incompleto_con_dias_transcurridos(self):
        filas = [ev("c-1", "v-1", "2026-11-02T10:00:00", "entrante"),
                 ev("c-2", "v-2", "2026-11-03T10:00:00", "entrante"),
                 ev("c-3", "v-3", "2026-10-03T10:00:00", "entrante")]
        r = self.correr(filas)
        pd = r["indicadores"]["V04"]["promedio_diario"]
        self.assertAlmostEqual(pd["incompleto"], round(2 / 9.5, 4))   # 9 días y 12 h hasta el corte
        self.assertAlmostEqual(pd["mensual"]["2026-10"], round(1 / 31, 4))
        self.assertEqual(pd["mensual"]["2026-02"], 0)

    def test_fuente_sin_cobertura_declarada(self):
        with self.assertRaises(ErrorEntrada):
            self.correr([ev("c-1", "v-1", "2026-02-10T10:00:00", "entrante", fuente="otra.csv")])


class TestTiempos(Base):
    def test_primera_respuesta_humana_ignora_bot_y_sin_clasificar(self):
        r = self.correr([
            ev("c-1", "v-1", "2026-03-04T10:00:00", "entrante"),
            ev("c-1", "v-1", "2026-03-04T10:01:00", "saliente_bot"),
            ev("c-1", "v-1", "2026-03-04T10:02:00", "saliente_sin_clasificar"),
            ev("c-1", "v-1", "2026-03-04T10:05:00", "saliente_humano", "a-01"),
        ])
        t = r["tiempos"]
        self.assertEqual(t["A03"]["total"]["mediana"], 300)
        self.assertEqual(t["A02"]["total"]["mediana"], 60)
        self.assertEqual(t["A03"]["mensual"]["2026-03"]["n"], 1)
        self.assertEqual(t["A03"]["intervalos"]["5-15 min"], 1)

    def test_sin_humanos_clasificados_a03_no_disponible(self):
        r = self.correr([ev("c-1", "v-1", "2026-03-04T10:00:00", "entrante"),
                         ev("c-1", "v-1", "2026-03-04T10:02:00", "saliente_sin_clasificar")])
        self.assertEqual(r["tiempos"]["A03"]["estado"], "no_disponible")
        self.assertEqual(r["tiempos"]["A02"]["estado"], "no_disponible")
        self.assertEqual(r["atencion"]["mensual"]["2026-03"]["no_clasificable"], 1)
        self.assertEqual(r["atencion"]["mensual"]["2026-03"]["solo_bot"], 0)

    def test_sin_derivacion_asignacion_cierre_no_disponible(self):
        r = self.correr([ev("c-1", "v-1", "2026-03-04T10:00:00", "entrante"),
                         ev("c-1", "v-1", "2026-03-04T10:05:00", "saliente_humano", "a-01"),
                         ev("c-1", "v-1", "2026-03-05T10:00:00", "archivado")])
        for k in ("A04", "A05", "A09"):
            self.assertEqual(r["tiempos"][k]["estado"], "no_disponible", k)
            self.assertTrue(r["tiempos"][k]["motivo"])
        for k in ("R02", "R04_manual", "R04_automatico"):
            self.assertEqual(r["indicadores"][k]["estado"], "no_disponible", k)
            self.assertIsNone(r["indicadores"][k]["mensual"]["2026-03"])
        self.assertEqual(r["indicadores"]["R04_archivado"]["mensual"]["2026-03"], 1)

    def test_derivacion_y_asignacion_hasta_siguiente_humano(self):
        r = self.correr([
            ev("c-1", "v-1", "2026-03-04T10:00:00", "entrante"),
            ev("c-1", "v-1", "2026-03-04T10:01:00", "derivacion"),
            ev("c-1", "v-1", "2026-03-04T10:03:00", "asignacion", "a-02"),
            ev("c-1", "v-1", "2026-03-04T10:04:00", "saliente_bot"),
            ev("c-1", "v-1", "2026-03-04T10:11:00", "saliente_humano", "a-02"),
            ev("c-1", "v-1", "2026-03-04T11:00:00", "cierre_manual", "a-02"),
            ev("c-2", "v-2", "2026-03-05T10:00:00", "derivacion"),
        ])
        t = r["tiempos"]
        self.assertEqual(t["A04"]["total"], {"n": 1, "mediana": 600, "promedio": 600, "p90": 600})
        self.assertEqual(t["A04"]["sin_respuesta"], 1)
        self.assertEqual(t["A05"]["total"]["mediana"], 480)
        self.assertEqual(t["A09"]["total"]["mediana"], 3600)
        self.assertEqual(r["indicadores"]["R02"]["mensual"]["2026-03"], 2)
        self.assertEqual(r["indicadores"]["R04_manual"]["mensual"]["2026-03"], 1)


class TestReglasDeNegocio(Base):
    def test_archivado_no_es_resuelto(self):
        r = self.correr([ev("c-1", "v-1", "2026-03-04T10:00:00", "entrante"),
                         ev("c-1", "v-1", "2026-03-04T10:05:00", "archivado"),
                         ev("c-1", "v-1", "2026-03-04T10:06:00", "cierre_automatico")])
        r05 = r["indicadores"]["R05"]
        self.assertEqual(r05["estado"], "no_disponible")
        self.assertIn("archivado", r05["motivo"])
        self.assertIsNone(r05["total"])

    def test_cita_solicitada_no_es_confirmada(self):
        r = self.correr([ev("c-1", "v-1", "2026-03-04T10:00:00", "cita_solicitada"),
                         ev("c-2", "v-2", "2026-03-04T11:00:00", "cita_solicitada")])
        self.assertEqual(r["indicadores"]["R06_solicitada"]["mensual"]["2026-03"], 2)
        self.assertEqual(r["indicadores"]["R06_confirmada"]["estado"], "no_disponible")

    def test_tipo_de_atencion(self):
        r = self.correr([
            ev("c-1", "v-1", "2026-03-01T10:00:00", "entrante"),
            ev("c-1", "v-1", "2026-03-01T10:01:00", "saliente_bot"),
            ev("c-2", "v-2", "2026-03-01T10:00:00", "entrante"),
            ev("c-2", "v-2", "2026-03-01T10:01:00", "saliente_humano", "a-01"),
            ev("c-3", "v-3", "2026-03-01T10:00:00", "entrante"),
            ev("c-3", "v-3", "2026-03-01T10:01:00", "saliente_bot"),
            ev("c-3", "v-3", "2026-03-01T10:02:00", "saliente_humano", "a-01"),
            ev("c-4", "v-4", "2026-03-01T10:00:00", "entrante"),
            ev("c-5", "v-5", "2026-03-01T10:00:00", "entrante"),
            ev("c-5", "v-5", "2026-03-01T10:01:00", "saliente_bot"),
            ev("c-5", "v-5", "2026-03-01T10:02:00", "saliente_sin_clasificar"),
        ])
        self.assertEqual(r["atencion"]["mensual"]["2026-03"],
                         {"solo_bot": 1, "solo_humanos": 1, "mixta": 1, "sin_respuesta": 1, "no_clasificable": 1})
        self.assertEqual(r["indicadores"]["A01"]["mensual"]["2026-03"], 1)
        self.assertEqual(r["indicadores"]["V01"]["mensual"]["2026-03"], 5)

    def test_pendientes_al_corte(self):
        r = self.correr([
            ev("c-1", "v-1", "2026-11-10T11:00:00", "entrante"),                  # 1 h → 1-4 h
            ev("c-2", "v-2", "2026-11-10T10:00:00", "entrante"),
            ev("c-2", "v-2", "2026-11-10T10:01:00", "saliente_bot"),               # respondida
            ev("c-3", "v-3", "2026-11-08T10:00:00", "entrante"),
            ev("c-3", "v-3", "2026-11-08T10:05:00", "saliente_humano", "a-01"),
            ev("c-3", "v-3", "2026-11-10T11:59:30", "entrante"),                  # 30 s → <1 min
            ev("c-3", "v-3", "2026-11-10T11:59:40", "derivacion"),                # no es mensaje
        ])
        p = r["pendientes"]
        self.assertEqual(p["total"], 2)
        self.assertEqual(p["intervalos"]["1-4 h"], 1)
        self.assertEqual(p["intervalos"]["<1 min"], 1)
        self.assertEqual(p["con_derivacion"], 1)
        self.assertEqual(sorted([p["antiguedad"]["mediana"]]), [1815.0])

    def test_pendientes_cerradas_se_informan_aparte(self):
        r = self.correr([
            ev("c-1", "v-1", "2026-11-09T10:00:00", "entrante"),
            ev("c-1", "v-1", "2026-11-09T12:00:00", "archivado"),
            ev("c-2", "v-2", "2026-11-09T10:00:00", "entrante"),
        ])
        p = r["pendientes"]
        self.assertEqual((p["total"], p["abiertas"], p["cerradas_o_archivadas_sin_respuesta"]), (2, 1, 1))
        self.assertIn("no incluyen la espera final", p["nota"])

    def test_response_time_negativo_se_rechaza(self):
        resp = ("actor,contacto,contact_message_at,agent_reply_at,response_time,msg_en_horario,resp_en_horario\n"
                "a-01,c-1,2026-03-01T10:00:00-05:00,,-30,,\n")
        with self.assertRaises(ErrorEntrada):
            self.correr([ev("c-1", "v-1", "2026-03-01T10:00:00", "entrante")],
                        extra={"respuestas_humanas.csv": resp})

    def test_pendientes_sin_cobertura_hasta_el_corte(self):
        r = self.correr([ev("c-1", "v-1", "2026-03-01T10:00:00", "entrante")],
                        cobertura=[("exp.csv", "2025-11-01", "2026-10-31")])
        self.assertEqual(r["pendientes"]["estado"], "no_disponible")
        self.assertEqual(r["meta"]["mes_incompleto"], "2026-11")
        self.assertIsNone(r["indicadores"]["V04"]["incompleto"])

    def test_v08_sin_horario_no_disponible_y_con_horario_calculado(self):
        filas = [ev("c-1", "v-1", "2026-03-02T09:00:00", "entrante"),     # lunes, dentro
                 ev("c-1", "v-1", "2026-03-02T18:00:00", "entrante"),     # lunes 18:00, fuera (fin excluido)
                 ev("c-2", "v-2", "2026-03-01T10:00:00", "entrante")]     # domingo, fuera
        r = self.correr(filas)
        self.assertEqual(r["indicadores"]["V08_dentro"]["estado"], "no_disponible")
        self.assertIn("horario", r["indicadores"]["V08_dentro"]["motivo"])
        horario = json.dumps({"confirmado": True, "franjas": {"lunes": [["08:00", "18:00"]]}})
        r = self.correr(filas, extra={"horario.json": horario})
        self.assertEqual(r["indicadores"]["V08_dentro"]["mensual"]["2026-03"], 1)
        self.assertEqual(r["indicadores"]["V08_fuera"]["mensual"]["2026-03"], 2)
        no_conf = json.dumps({"confirmado": False, "franjas": {"lunes": [["08:00", "18:00"]]}})
        r = self.correr(filas, extra={"horario.json": no_conf})
        self.assertEqual(r["indicadores"]["V08_dentro"]["estado"], "no_disponible")

    def test_contactos_nuevos_primer_mes_de_cobertura_null(self):
        filas = [ev("c-1", "v-1", "2025-11-05T10:00:00", "entrante"),
                 ev("c-1", "v-2", "2025-12-05T10:00:00", "entrante"),
                 ev("c-2", "v-3", "2025-12-06T10:00:00", "entrante")]
        r = self.correr(filas)
        nu, re_ = r["indicadores"]["V03_nuevos"], r["indicadores"]["V03_recurrentes"]
        self.assertIsNone(nu["mensual"]["2025-11"])
        self.assertIn("2025-11", nu["motivo"])
        self.assertEqual(nu["mensual"]["2025-12"], 1)
        self.assertEqual(re_["mensual"]["2025-12"], 1)
        # Con cobertura previa al periodo, el primer mes sí se distingue.
        r = self.correr(filas, cobertura=[("exp.csv", "2025-10-01", CORTE)])
        self.assertEqual(r["indicadores"]["V03_nuevos"]["mensual"]["2025-11"], 1)
        self.assertIsNone(r["indicadores"]["V03_nuevos"]["motivo"])

    def test_sesiones_si_no_hay_conversacion(self):
        filas = [ev("c-1", "", "2026-03-01T10:00:00", "entrante"),
                 ev("c-1", "", "2026-03-02T09:59:59", "entrante"),   # 23:59:59 después → misma sesión
                 ev("c-1", "", "2026-03-03T09:59:59", "entrante"),   # exactamente 24 h → nueva
                 ev("c-2", "", "2026-03-03T10:00:00", "entrante")]
        r = self.correr(filas)
        self.assertEqual(r["meta"]["unidad_conversacion"], "sesion")
        self.assertEqual(r["indicadores"]["V01"]["unidad"], "sesion")
        self.assertTrue(r["indicadores"]["V01"]["nombre"].startswith("Sesiones"))
        self.assertEqual(r["indicadores"]["V01"]["mensual"]["2026-03"], 3)
        r = self.correr(filas, ventana_horas=48)
        self.assertEqual(r["indicadores"]["V01"]["mensual"]["2026-03"], 2)
        # Si solo algunas filas traen conversación, no se mezclan unidades: todo pasa a sesiones.
        r = self.correr([ev("c-1", "v-9", "2026-03-01T10:00:00", "entrante")] + filas[1:])
        self.assertEqual(r["meta"]["unidad_conversacion"], "sesion")

    def test_variacion_null_si_anterior_cero_o_sin_dato(self):
        r = self.correr([ev("c-1", "v-1", "2026-02-10T10:00:00", "entrante"),
                         ev("c-2", "v-2", "2026-03-10T10:00:00", "entrante"),
                         ev("c-3", "v-3", "2026-03-11T10:00:00", "entrante")],
                        cobertura=[("exp.csv", "2026-01-01", CORTE)])
        var = r["indicadores"]["V01"]["variacion_mensual"]
        self.assertIsNone(var["2026-01"])   # anterior sin dato
        self.assertIsNone(var["2026-02"])   # anterior = 0
        self.assertEqual(var["2026-03"], 1.0)
        self.assertEqual(var["2026-04"], -1.0)

    def test_conciliacion_marca_explicar_si_supera_2_por_ciento(self):
        filas = [ev(f"c-{i}", f"v-{i}", "2026-03-10T10:00:00", "entrante") for i in range(100)]
        panel = "mes,indicador,valor\n2026-03,V01,103\n2026-03,V04,101\n2026-04,V01,0\n2026-05,X99,5\n"
        r = self.correr(filas, extra={"panel_totales.csv": panel})
        c = {(x["mes"], x["indicador"]): x for x in r["conciliacion"]}
        self.assertEqual(c[("2026-03", "V01")]["dif"], -3)
        self.assertEqual(c[("2026-03", "V01")]["dif_pct"], -2.91)
        self.assertTrue(c[("2026-03", "V01")]["explicar"])
        self.assertFalse(c[("2026-03", "V04")]["explicar"])
        self.assertFalse(c[("2026-04", "V01")]["explicar"])       # 0 frente a 0
        self.assertTrue(c[("2026-05", "X99")]["explicar"])         # sin cálculo comparable


class TestSeguridadEntrada(Base):
    def test_columna_no_prevista_se_rechaza_sin_mostrar_valores(self):
        fila = ev("c-1", "v-1", "2026-03-01T10:00:00", "entrante") + ["Hola soy Pepita 3001234567"]
        with self.assertRaises(ErrorEntrada) as cm:
            self.correr([fila], cabecera=CABECERA + ["texto"])
        self.assertIn("texto", str(cm.exception))
        self.assertNotIn("Pepita", str(cm.exception))
        self.assertNotIn("3001234567", str(cm.exception))
        for col in ("nombre", "telefono"):
            with self.assertRaises(ErrorEntrada):
                self.correr([fila], cabecera=CABECERA + [col])

    def test_contacto_y_actor_fuera_de_formato(self):
        with self.assertRaises(ErrorEntrada) as cm:
            self.correr([ev("+573001234567", "v-1", "2026-03-01T10:00:00", "entrante")])
        self.assertNotIn("3001234567", str(cm.exception))
        self.assertIn("contacto", str(cm.exception))
        with self.assertRaises(ErrorEntrada) as cm:
            self.correr([ev("c-1", "v-1", "2026-03-01T10:00:00", "saliente_humano", "Laura Gomez")])
        self.assertNotIn("Laura", str(cm.exception))
        self.assertIn("actor", str(cm.exception))

    def test_valor_solo_en_encuesta_y_ts_con_desfase(self):
        with self.assertRaises(ErrorEntrada):
            self.correr([ev("c-1", "v-1", "2026-03-01T10:00:00", "entrante", valor="texto libre")])
        with self.assertRaises(ErrorEntrada):
            self.correr([["c-1", "v-1", "whatsapp", "2026-03-01T10:00:00", "entrante", "", "", "", "exp.csv"]])

    def test_cli_error_sin_imprimir_filas(self):
        ent = self.tmp / "cli"
        ent.mkdir()
        (ent / "eventos.csv").write_text(",".join(CABECERA) + "\nc-1,v-1,whatsapp,2026-03-01T10:00:00-05:00,"
                                         "entrante,Secreto Nombre,,,exp.csv\n", encoding="utf-8")
        (ent / "cobertura.csv").write_text("fuente,desde,hasta\nexp.csv,2025-11-01,2026-11-10\n", encoding="utf-8")
        p = subprocess.run([sys.executable, "-m", "herramientas.botops.metricas_atencion", "--entrada", str(ent),
                            "--salida", str(self.tmp / "o"), "--corte", CORTE],
                           cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(p.returncode, 2)
        self.assertNotIn("Secreto", p.stdout + p.stderr)
        self.assertIn("actor", p.stderr)
        self.assertFalse((self.tmp / "o").exists())


class TestExtremoAExtremo(Base):
    """Datos sintéticos de pruebas/datos-sinteticos/metricas-*; valores calculados a mano."""

    def setUp(self):
        super().setUp()
        self.ent = self.tmp / "entrada"
        self.ent.mkdir()
        for origen, destino in (("metricas-eventos.csv", "eventos.csv"), ("metricas-cobertura.csv", "cobertura.csv"),
                                ("metricas-respuestas.csv", "respuestas_humanas.csv"),
                                ("metricas-panel.csv", "panel_totales.csv"), ("metricas-horario.json", "horario.json")):
            shutil.copy(DATOS / origen, self.ent / destino)
        self.sal = self.tmp / "salida"
        p = subprocess.run([sys.executable, "-m", "herramientas.botops.metricas_atencion", "--entrada", str(self.ent),
                            "--salida", str(self.sal), "--corte", CORTE],
                           cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertNotIn("c-0", p.stdout + p.stderr)
        self.r = json.loads((self.sal / "resultados.json").read_text(encoding="utf-8"))

    def test_meta(self):
        m = self.r["meta"]
        self.assertEqual(len(m["meses"]), 12)
        self.assertEqual(m["mes_incompleto"], "2026-11")
        self.assertEqual(m["unidad_conversacion"], "conversacion")
        self.assertEqual(m["meses_sin_cobertura"], ["2025-11"])
        self.assertEqual(m["eventos_posteriores_al_corte"], 1)
        self.assertEqual(m["generado_por"], "metricas_atencion")

    def test_indicadores(self):
        i = self.r["indicadores"]
        self.assertEqual([i["V01"]["mensual"][m] for m in ("2025-11", "2025-12", "2026-01", "2026-02", "2026-03")],
                         [None, 2, 2, 0, 1])
        self.assertEqual((i["V01"]["total"], i["V01"]["incompleto"]), (5, 2))
        self.assertEqual((i["V02"]["total"], i["V04"]["total"], i["V04"]["incompleto"]), (3, 6, 3))
        self.assertIsNone(i["V03_nuevos"]["mensual"]["2025-12"])          # primer mes de cobertura
        self.assertEqual(i["V03_nuevos"]["mensual"]["2026-01"], 1)
        self.assertEqual(i["V03_recurrentes"]["total"], 2)
        self.assertEqual(i["V08_dentro"]["total"], 3)
        self.assertEqual(i["V08_fuera"]["total"], 3)
        self.assertEqual(i["A01"]["total"], 1)
        self.assertEqual(i["R08_promedio"]["mensual"]["2026-03"], 5.0)
        self.assertEqual(i["R05"]["estado"], "no_disponible")
        self.assertEqual(i["R06_confirmada"]["estado"], "no_disponible")

    def test_tiempos_pendientes_asesores(self):
        t = self.r["tiempos"]
        self.assertEqual(t["A02"]["total"], {"n": 3, "mediana": 30.0, "promedio": 51.67, "p90": 120.0})
        self.assertEqual(t["A03"]["total"], {"n": 3, "mediana": 1200.0, "promedio": 1720.0, "p90": 3600.0})
        self.assertEqual(t["A09"]["intervalos"][">24 h"], 1)
        p = self.r["pendientes"]
        self.assertEqual((p["total"], p["intervalos"]["1-4 h"], p["intervalos"][">24 h"]), (2, 1, 1))
        self.assertEqual(self.r["asesores"]["filas"]["a-01"]["n"], 2)       # la de noviembre queda fuera
        self.assertEqual(self.r["asesores"]["filas"]["a-01"]["mediana"], 630.0)
        self.assertTrue(self.r["asesores"]["advertencia"])
        self.assertEqual(sum(map(sum, self.r["picos"]["matriz"])), 6)

    def test_conciliacion(self):
        c = {(x["mes"], x["indicador"]): x["explicar"] for x in self.r["conciliacion"]}
        self.assertEqual(c, {("2025-11", "V01"): True, ("2025-12", "V01"): False,
                             ("2026-01", "V04"): True, ("2026-03", "V04"): False})

    def test_tablas_solo_agregados(self):
        esperadas = {"resultados.json", "mensual.csv", "tiempos.csv", "esperas.csv", "canales.csv", "atencion.csv",
                     "picos.csv", "pendientes.csv", "asesores.csv", "conciliacion.csv"}
        self.assertEqual({p.name for p in self.sal.iterdir()}, esperadas)
        for p in self.sal.iterdir():
            texto = p.read_text(encoding="utf-8")
            self.assertNotRegex(texto, r"\bc-\d+", p.name)
            self.assertNotRegex(texto, r"\bv-\d+", p.name)
        with open(self.sal / "mensual.csv", encoding="utf-8") as f:
            filas = list(csv.DictReader(f))
        nov25 = [f for f in filas if f["indicador"] == "V01" and f["mes"] == "2025-11"][0]
        self.assertEqual(nov25["valor"], "")                       # sin dato, no 0


if __name__ == "__main__":
    unittest.main()
