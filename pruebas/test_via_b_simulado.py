"""Ejecuta los scripts de la vía B con node contra un panel simulado (datos ficticios, sin red).

Comprueba lo que la revisión estática no puede: que de la ejecución no salga texto de
mensajes, nombres, teléfonos ni identificadores reales; que los seudónimos sean el HMAC
esperado; que el censo solo haga lecturas y que su salida la lea sesiones_auditoria.
Se omite si node no está instalado.
"""
import hashlib
import hmac
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from datetime import date
from pathlib import Path

from base import DATOS, RAIZ
from botops import sesiones_auditoria as sa

VIA_B = RAIZ / "conectores" / "lucidbot" / "via-b"
SIMULADOR = DATOS / "via_b_simulador.js"
SAL = "sal-sintetica-de-prueba-0123456789"
CUENTA = "1000001"  # cuenta sintética del simulador (location.search)
OTRA = "1000002"
CENSO = [CUENTA, "cliente-x", "2026-07-01", ""]  # cuenta, cliente, desde, hasta
PROHIBIDO = ("TEXTO-SECRETO", "NOMBRE-SECRETO", "57300123456")


def _seudonimo(prefijo, valor, largo):
    return prefijo + hmac.new(SAL.encode(), str(valor).encode(), hashlib.sha256).hexdigest()[:largo]


@unittest.skipUnless(shutil.which("node"), "node no está instalado")
class ViaBSimulada(unittest.TestCase):
    def _correr(self, script, respuestas, **entorno):
        r = subprocess.run(["node", str(SIMULADOR), str(VIA_B / script), json.dumps(respuestas)],
                           capture_output=True, timeout=60, env={**os.environ, **entorno})
        self.assertEqual(r.returncode, 0, r.stderr.decode("utf-8", "replace")[:300])
        salida = r.stdout.decode("utf-8")
        for secreto in PROHIBIDO + (SAL,):
            self.assertNotIn(secreto, salida.replace(json.dumps(respuestas), ""), f"salió {secreto[:8]}…")
        datos = json.loads(salida)
        self.assertIsNone(datos.get("error"))
        self.assertTrue(all(s["metodo"] == "POST" and s["ruta"] == "/php/user.php" and s["op1"] == "get"
                            for s in datos["solicitudes"]))
        return datos

    def test_prueba_un_contacto_sin_cambios(self):
        d = self._correr("prueba_un_contacto.js", [CUENTA, "101"])
        self.assertEqual([s["op"] for s in d["solicitudes"]], ["users", "users", "conversations", "users"])
        self.assertEqual(d["resultado"]["veredicto"], "sin cambios en la fila del contacto")
        self.assertIn("text", d["resultado"]["mensajes"]["campos_y_tipos"])  # solo el nombre del campo
        # El identificador escrito por la persona no aparece ni en el resultado ni en la consola.
        sin_hora = {k: v for k, v in d["resultado"].items() if k != "cuando"}
        self.assertNotIn("101", json.dumps(sin_hora))
        self.assertFalse(any("Contacto" in c for c in d["consola"]))

    def test_prueba_un_contacto_detecta_que_se_marco_como_leido(self):
        d = self._correr("prueba_un_contacto.js", [CUENTA, "101"], SIMULAR_MARCA_LEIDO="1")
        self.assertEqual(d["resultado"]["tras_consulta"]["campos_que_cambiaron"], ["unread"])
        self.assertEqual(d["resultado"]["veredicto"], "CAMBIÓ ALGO: no lanzar el censo")

    def test_prueba_un_contacto_sin_identificador_no_hace_solicitudes(self):
        d = self._correr("prueba_un_contacto.js", [CUENTA, ""])
        self.assertEqual(d["solicitudes"], [])

    def test_prueba_un_contacto_en_otra_cuenta_no_hace_solicitudes(self):
        d = self._correr("prueba_un_contacto.js", [OTRA, "101"])
        self.assertEqual(d["solicitudes"], [])
        self.assertFalse(d["resultado"]["cuenta_coincide"])

    def test_prueba_un_contacto_sin_cuenta_valida_no_hace_solicitudes(self):
        for cuenta in ("", "acc=1000001", "10000x1"):
            with self.subTest(cuenta=cuenta):
                self.assertEqual(self._correr("prueba_un_contacto.js", [cuenta, "101"])["solicitudes"], [])

    def test_censo_seudonimiza_filtra_el_periodo_y_lo_lee_el_calculo(self):
        d = self._correr("censo_metadatos.js", CENSO + [SAL, "0"])
        self.assertEqual([s["op"] for s in d["solicitudes"]], ["users", "conversations", "conversations", "conversations"])
        partes = [x for x in d["descargas"] if x["nombre"].endswith(".jsonl")]
        self.assertEqual(len(partes), 1)
        self.assertTrue(partes[0]["nombre"].startswith("cliente-x-censo-"))
        registros = [json.loads(l) for l in partes[0]["texto"].splitlines() if l]
        mensajes = [r for r in registros if "t" in r]
        self.assertEqual(len(mensajes), 4)  # el mensaje de hace 400 días queda fuera del periodo
        self.assertEqual({r["c"] for r in registros},
                         {_seudonimo("c-", i, 16) for i in (101, 102, 103)})
        self.assertIn(_seudonimo("a-", 55, 12), {r.get("s") for r in mensajes})
        self.assertTrue(all(set(r) <= {"c", "ch", "d", "s", "t"} for r in mensajes))
        self.assertTrue(d["resultado"]["completo"])
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / partes[0]["nombre"]).write_text(partes[0]["texto"], encoding="utf-8")
            r = sa.resumir(sa.leer(Path(tmp)), date(2026, 7, 1), date(2026, 10, 31), corte=date(2026, 10, 6))
        self.assertEqual(r["por_tramo_e_inicia"]["A | paciente"]["espera_mediana_min"], 20.0)
        self.assertEqual(r["por_tramo_e_inicia"]["B | bot"]["sesiones"], 1)

    def test_censo_sin_sal_no_hace_solicitudes(self):
        d = self._correr("censo_metadatos.js", CENSO + ["corta", "0"])
        self.assertEqual(d["solicitudes"], [])

    def test_censo_reanuda_desde_un_indice(self):
        d = self._correr("censo_metadatos.js", CENSO + [SAL, "2"])
        self.assertEqual([s["op"] for s in d["solicitudes"]], ["users", "conversations"])
        self.assertEqual(d["resultado"]["contactos_procesados"], 1)

    def test_censo_con_parametros_no_validos_no_hace_solicitudes(self):
        casos = {
            "otra cuenta": [OTRA, "cliente-x", "2026-07-01", "", SAL, "0"],
            "fecha imposible": [CUENTA, "cliente-x", "2026-02-30", "", SAL, "0"],
            "fin imposible": [CUENTA, "cliente-x", "2026-07-01", "2026-02-31", SAL, "0"],
            "inicio anterior a 2015": [CUENTA, "cliente-x", "0001-01-01", "", SAL, "0"],
            "inicio futuro": [CUENTA, "cliente-x", "2999-01-01", "", SAL, "0"],
            "fin fuera de rango": [CUENTA, "cliente-x", "2026-07-01", "9999-12-31", SAL, "0"],
            "cuenta vacía": ["", "cliente-x", "2026-07-01", "", SAL, "0"],
            "cliente no válido": [CUENTA, "Cliente X/..", "2026-07-01", "", SAL, "0"],
            "inicio no válido": [CUENTA, "cliente-x", "01/07/2026", "", SAL, "0"],
            "fin no válido": [CUENTA, "cliente-x", "2026-07-01", "2026-13-40", SAL, "0"],
            "fin antes del inicio": [CUENTA, "cliente-x", "2026-07-01", "2026-06-30", SAL, "0"],
        }
        for nombre, respuestas in casos.items():
            with self.subTest(caso=nombre):
                d = self._correr("censo_metadatos.js", respuestas)
                self.assertEqual(d["solicitudes"], [])
                self.assertIn(d["resultado"]["detenido"], {"cuenta", "cliente", "fechas"})

    def test_censo_otra_cuenta_se_detiene_antes_de_pedir_la_sal(self):
        d = self._correr("censo_metadatos.js", [OTRA, "cliente-x", "2026-07-01", "", SAL, "0"])
        self.assertEqual(d["prompts"], 1)
        self.assertEqual(d["resultado"]["detenido"], "cuenta")

    def test_censo_inicio_y_fin_el_mismo_dia_es_valido(self):
        d = self._correr("censo_metadatos.js", [CUENTA, "cliente-x", "2026-07-01", "2026-07-01", SAL, "0"])
        self.assertTrue(d["resultado"]["completo"])
        self.assertEqual(d["resultado"]["hasta_exclusivo"], "2026-07-02T00:00:00-05:00")

    def test_censo_respeta_la_fecha_de_fin(self):
        # Con un fin en el pasado lejano no queda ningún mensaje dentro del periodo.
        d = self._correr("censo_metadatos.js", [CUENTA, "cliente-x", "2020-01-01", "2020-01-31", SAL, "0"])
        self.assertEqual(d["resultado"]["mensajes_en_periodo"], 0)
        self.assertEqual(d["resultado"]["hasta_exclusivo"], "2020-02-01T00:00:00-05:00")


if __name__ == "__main__":
    unittest.main()
