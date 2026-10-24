import unittest
from datetime import datetime, timedelta

from base import politica
from botops.politica import permitir
from botops.publicacion import puede_publicar


class TestNiveles(unittest.TestCase):
    def test_nivel1_solo_observacion(self):
        p = politica(nivel=1)
        self.assertTrue(permitir(p, "lectura_datos"))
        self.assertFalse(permitir(p, "prueba_sintetica"))
        self.assertFalse(permitir(p, "escritura_externa"))

    def test_nivel2_construye_pero_no_toca_produccion(self):
        p = politica(nivel=2)
        self.assertTrue(permitir(p, "prueba_sintetica"))
        for op in ("escritura_externa", "envio_mensaje", "publicacion", "campana", "monitoreo_programado"):
            self.assertFalse(permitir(p, op), op)

    def test_etapa_global_limita_nivel3(self):
        aut = {"cliente": "cliente-alfa", "aprobador": "aprobador@sintetico",
               "operaciones": ["envio_mensaje"], "recursos": ["bot-1"]}
        d = permitir(politica(nivel=3), "envio_mensaje", "bot-1", aut)
        self.assertFalse(d)
        self.assertIn("etapa 2", d.motivo)

    def test_nivel3_exige_autorizacion_con_alcance(self):
        p = politica(nivel=3)
        aut = {"cliente": "cliente-alfa", "aprobador": "aprobador@sintetico",
               "operaciones": ["publicacion"], "recursos": ["bot-1"]}
        self.assertFalse(permitir(p, "publicacion", "bot-1", None, etapa_maxima=3))
        self.assertTrue(permitir(p, "publicacion", "bot-1", aut, etapa_maxima=3))
        self.assertFalse(permitir(p, "publicacion", "bot-2", aut, etapa_maxima=3))   # fuera de alcance
        self.assertFalse(permitir(p, "envio_mensaje", "bot-1", aut, etapa_maxima=3))  # operación no cubierta

    def test_autorizacion_de_otro_cliente_no_vale(self):
        aut = {"cliente": "cliente-beta", "aprobador": "aprobador@sintetico",
               "operaciones": ["publicacion"], "recursos": ["bot-1"]}
        self.assertFalse(permitir(politica(nivel=3), "publicacion", "bot-1", aut, etapa_maxima=3))

    def test_aprobador_no_registrado(self):
        aut = {"cliente": "cliente-alfa", "aprobador": "intruso",
               "operaciones": ["publicacion"], "recursos": ["bot-1"]}
        self.assertFalse(permitir(politica(nivel=3), "publicacion", "bot-1", aut, etapa_maxima=3))

    def test_siempre_prohibidas(self):
        for op in ("sql_libre", "siesa_escritura", "cruce_clientes", "exponer_secreto", "cambiar_politica"):
            self.assertFalse(permitir(politica(nivel=3), op, etapa_maxima=3), op)

    def test_operacion_desconocida_rechazada(self):
        self.assertFalse(permitir(politica(nivel=3), "hacer_cualquier_cosa", etapa_maxima=3))

    def test_sandbox_solo_recursos_declarados(self):
        p = politica(nivel=2, recursos_sandbox=["bot-pruebas"])
        self.assertTrue(permitir(p, "prueba_sandbox", "bot-pruebas"))
        self.assertFalse(permitir(p, "prueba_sandbox", "bot-produccion"))

    def test_deshabilitada_por_cliente(self):
        p = politica(nivel=2, operaciones_deshabilitadas=["prueba_sintetica"])
        self.assertFalse(permitir(p, "prueba_sintetica"))

    def test_nivel_invalido(self):
        with self.assertRaises(ValueError):
            permitir(politica(nivel=7), "lectura_datos")


class TestPuertasPublicacion(unittest.TestCase):
    def setUp(self):
        self.ahora = datetime(2026, 10, 23, 12, 0)
        self.p = politica(nivel=3)
        self.args = dict(
            politica=self.p,
            cambio={"recursos": ["bot-1"]},
            autorizacion={"cliente": "cliente-alfa", "aprobador": "aprobador@sintetico",
                          "operaciones": ["publicacion"], "recursos": ["bot-1"],
                          "vence": self.ahora + timedelta(days=1)},
            respaldo={"tomado": self.ahora - timedelta(hours=1), "hash": "abc", "recursos": ["bot-1"]},
            hash_vigente="abc",
            evaluacion={"aprobado": True, "recursos": ["bot-1"]},
            reversion={"tipo": "api", "verificada": True},
            ahora=self.ahora,
            etapa_maxima=3,
        )

    def test_todo_en_regla(self):
        self.assertTrue(puede_publicar(**self.args))

    def test_etapa_actual_bloquea(self):
        self.args["etapa_maxima"] = 2
        self.assertFalse(puede_publicar(**self.args))

    def _falla(self, campo, valor, texto):
        self.args[campo] = valor
        d = puede_publicar(**self.args)
        self.assertFalse(d)
        self.assertIn(texto, d.motivo)

    def test_sin_respaldo(self):
        self._falla("respaldo", None, "respaldo")

    def test_respaldo_viejo(self):
        self._falla("respaldo", {"tomado": self.ahora - timedelta(hours=30), "hash": "abc",
                                 "recursos": ["bot-1"]}, "24 h")

    def test_version_cambiada(self):
        self._falla("hash_vigente", "otro", "versión vigente")

    def test_sin_pruebas(self):
        self._falla("evaluacion", {"aprobado": False, "recursos": ["bot-1"]}, "evaluación")

    def test_sin_reversion(self):
        self._falla("reversion", {"tipo": "api", "verificada": False}, "reversión")

    def test_reversion_manual_sin_responsable(self):
        self._falla("reversion", {"tipo": "manual", "verificada": True}, "responsable")

    def test_autorizacion_vencida(self):
        self.args["autorizacion"]["vence"] = self.ahora - timedelta(minutes=1)
        self.assertFalse(puede_publicar(**self.args))

    def test_alcance_mayor_que_autorizado(self):
        self._falla("cambio", {"recursos": ["bot-1", "bot-2"]}, "fuera del alcance")


if __name__ == "__main__":
    unittest.main()
