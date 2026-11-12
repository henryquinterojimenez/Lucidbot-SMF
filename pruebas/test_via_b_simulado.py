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
        d = self._correr("prueba_un_contacto.js", ["101"])
        self.assertEqual([s["op"] for s in d["solicitudes"]], ["users", "users", "conversations", "users"])
        self.assertEqual(d["resultado"]["veredicto"], "sin cambios en la fila del contacto")
        self.assertIn("text", d["resultado"]["mensajes"]["campos_y_tipos"])  # solo el nombre del campo
        # El identificador escrito por la persona no aparece ni en el resultado ni en la consola.
        sin_hora = {k: v for k, v in d["resultado"].items() if k != "cuando"}
        self.assertNotIn("101", json.dumps(sin_hora))
        self.assertFalse(any("Contacto" in c for c in d["consola"]))

    def test_prueba_un_contacto_detecta_que_se_marco_como_leido(self):
        d = self._correr("prueba_un_contacto.js", ["101"], SIMULAR_MARCA_LEIDO="1")
        self.assertEqual(d["resultado"]["tras_consulta"]["campos_que_cambiaron"], ["unread"])
        self.assertEqual(d["resultado"]["veredicto"], "CAMBIÓ ALGO: no lanzar el censo")

    def test_prueba_un_contacto_sin_identificador_no_hace_solicitudes(self):
        d = self._correr("prueba_un_contacto.js", [""])
        self.assertEqual(d["solicitudes"], [])

    def test_censo_seudonimiza_filtra_el_periodo_y_lo_lee_el_calculo(self):
        d = self._correr("censo_metadatos.js", [SAL, "0"])
        self.assertEqual([s["op"] for s in d["solicitudes"]], ["users", "conversations", "conversations", "conversations"])
        partes = [x for x in d["descargas"] if x["nombre"].endswith(".jsonl")]
        self.assertEqual(len(partes), 1)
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
        d = self._correr("censo_metadatos.js", ["corta", "0"])
        self.assertEqual(d["solicitudes"], [])

    def test_censo_reanuda_desde_un_indice(self):
        d = self._correr("censo_metadatos.js", [SAL, "2"])
        self.assertEqual([s["op"] for s in d["solicitudes"]], ["users", "conversations"])
        self.assertEqual(d["resultado"]["contactos_procesados"], 1)


if __name__ == "__main__":
    unittest.main()
