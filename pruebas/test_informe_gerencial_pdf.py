"""Pruebas del generador del informe gerencial (sin navegador: solo validaciones y HTML)."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # también con «python -m unittest pruebas.…»
from base import DATOS  # noqa: E402
from botops.metricas_atencion import ejecutar  # noqa: E402
import informe_gerencial_pdf as ig  # noqa: E402

CORTE = "2026-11-10T12:00:00-05:00"


def contenido(**cambios):
    c = {"titulo": "Informe de atención", "cuenta": "Cuenta de prueba",
         "resumen": ["El volumen se concentra en dos meses."],
         "bot": [{"tema": "Canales", "observado": "WhatsApp conectado", "demostrado": "Hay mensajes en WhatsApp"}],
         "hallazgos": [{"hallazgo": "Esperas largas", "evidencia": "A03 p90", "impacto": "Clientes esperan"}],
         "recomendaciones": [{"prioridad": "Alta", "accion": "Revisar turnos", "responsable": "Coordinación",
                              "evidencia": "A03 p90"}],
         "limitaciones": ["Sin horario confirmado."], "metodologia": ["Mediana y p90 por rango más cercano."],
         "fuentes": ["Exportación del panel"]}
    c.update(cambios)
    return c


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="informe-"))
        ent = cls.tmp / "in"
        ent.mkdir()
        for origen, destino in (("metricas-eventos.csv", "eventos.csv"), ("metricas-cobertura.csv", "cobertura.csv"),
                                ("metricas-respuestas.csv", "respuestas_humanas.csv"),
                                ("metricas-panel.csv", "panel_totales.csv"), ("metricas-horario.json", "horario.json")):
            shutil.copy(DATOS / origen, ent / destino)
        cls.r = ejecutar(ent, cls.tmp / "out", CORTE)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, True)


class TestMarcas(Base):
    def test_sin_bandera_lleva_marca_de_borrador(self):
        html = ig.generar(self.r, contenido())
        self.assertIn(ig.MARCA_BORRADOR, html)

    def test_prueba_lleva_marca_de_datos_sinteticos(self):
        self.assertIn(ig.MARCA_PRUEBA, ig.generar(self.r, contenido(), prueba=True))

    def test_final_exige_evaluacion_de_cifras(self):
        with self.assertRaises(ig.ErrorInforme):
            ig.generar(self.r, contenido(), final=True)
        ev = self.tmp / "ev.json"
        for valor in ("no aplica: sin datos reales", None, "", "pendiente", "n/a", "sin validar"):
            ev.write_text(json.dumps({"aprobado": True, "validacion_cifras": valor,
                                      "huella_resultados": ig.huella(self.r)}), encoding="utf-8")
            with self.assertRaises(ig.ErrorInforme):
                ig.generar(self.r, contenido(evaluacion_cifras=str(ev)), final=True)
        ev.write_text(json.dumps({"aprobado": True, "validacion_cifras": "validadas", "huella_resultados": "0" * 64}),
                      encoding="utf-8")
        with self.assertRaises(ig.ErrorInforme) as cm:
            ig.generar(self.r, contenido(evaluacion_cifras=str(ev)), final=True)
        self.assertIn("huella", str(cm.exception))

    def test_final_exige_explicar_conciliacion(self):
        ev = self.tmp / "ev2.json"
        # Solo para probar la barrera: una evaluación real nunca daría «validadas» a datos sintéticos.
        ev.write_text(json.dumps({"aprobado": True, "validacion_cifras": "validadas",
                                  "huella_resultados": ig.huella(self.r)}), encoding="utf-8")
        self.assertTrue(any(x["explicar"] for x in self.r["conciliacion"]))
        with self.assertRaises(ig.ErrorInforme) as cm:
            ig.generar(self.r, contenido(evaluacion_cifras=str(ev)), final=True)
        self.assertIn("conciliación", str(cm.exception))
        explic = {f'{x["mes"]}|{x["indicador"]}': "Retención de la fuente" for x in self.r["conciliacion"]}
        html = ig.generar(self.r, contenido(evaluacion_cifras=str(ev), conciliacion_explicaciones=explic), final=True)
        self.assertNotIn(ig.MARCA_BORRADOR, html)
        self.assertIn("Retención de la fuente", html)


class TestContenido(Base):
    def test_datos_personales_se_rechazan_sin_mostrarlos(self):
        for texto in ("Llamar a 3001234567", "Escribir a paciente@correo.com"):
            with self.assertRaises(ig.ErrorInforme) as cm:
                ig.generar(self.r, contenido(resumen=[texto]))
            self.assertIn("resumen[0]", str(cm.exception))
            self.assertNotIn("3001234567", str(cm.exception))
            self.assertNotIn("paciente@", str(cm.exception))

    def test_numero_con_forma_de_telefono_se_rechaza(self):
        with self.assertRaises(ig.ErrorInforme):
            ig.generar(self.r, contenido(hallazgos=[{"hallazgo": "x", "evidencia": "y", "impacto": 3001234567}]))

    def test_marca_unica_y_fija(self):
        html = ig.generar(self.r, contenido())
        self.assertEqual(html.count(ig.MARCA_BORRADOR), 1)
        self.assertIn("position:fixed", html)

    def test_hallazgo_sin_evidencia_y_recomendacion_sin_responsable(self):
        with self.assertRaises(ig.ErrorInforme):
            ig.generar(self.r, contenido(hallazgos=[{"hallazgo": "x", "evidencia": " "}]))
        with self.assertRaises(ig.ErrorInforme):
            ig.generar(self.r, contenido(recomendaciones=[{"prioridad": "Alta", "accion": "x", "evidencia": "y"}]))

    def test_resumen_de_mas_de_una_pagina(self):
        with self.assertRaises(ig.ErrorInforme):
            ig.generar(self.r, contenido(resumen=["palabra " * (ig.MAX_PALABRAS_RESUMEN + 1)]))


class TestSecciones(Base):
    def test_secciones_y_advertencias(self):
        html = ig.generar(self.r, contenido())
        for texto in ("Resumen ejecutivo", "Qué hace hoy el chatbot", "Tablero de indicadores", "Tabla mensual",
                      "Gráficos", "Principales hallazgos", "Recomendaciones priorizadas", "Limitaciones del análisis",
                      "Anexo: metodología y fuentes", "Reglas de cálculo", "Promedio", "Percentil 90",
                      "no incluyen la espera final de las pendientes", "Pendientes al corte",
                      "Días y horas de mayor demanda", "no son una evaluación individual", "Explicación",
                      "Meses con dato", "Derivación → respuesta humana", "Tiempo hasta cierre"):
            self.assertIn(texto, html, texto)
        self.assertNotIn("12 meses ·", html)

    def test_mes_sin_cobertura_es_sd_no_cero(self):
        self.assertIsNone(self.r["indicadores"]["V01"]["mensual"]["2025-11"])
        html = ig.generar(self.r, contenido())
        fila = html.split("V01 ", 1)[1].split("</tr>", 1)[0]
        self.assertTrue(fila.split("<td>", 2)[1].startswith("s/d"))


if __name__ == "__main__":
    unittest.main()
