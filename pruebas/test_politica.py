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
        # ADR 0030: la etapa global pasó a 3; el mecanismo de tope se sigue probando con etapa 2.
        aut = {"cliente": "cliente-alfa", "aprobador": "aprobador@sintetico",
               "operaciones": ["envio_mensaje"], "recursos": ["bot-1"]}
        d = permitir(politica(nivel=3), "envio_mensaje", "bot-1", aut, etapa_maxima=2)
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


class AvisoCierreRonda(unittest.TestCase):
    """H11 B: operación propia del aviso de ronda. Direcciones sintéticas sustituyen a las autorizadas."""
    REMITENTE, DESTINO = "remitente@empresa.test", "persona@ejemplo.test"

    def setUp(self):
        from unittest import mock
        import botops.politica as pol
        self.pol = pol
        self.parches = [mock.patch.object(pol, "AVISO_REMITENTES", {pol._huella(self.REMITENTE)}),
                        mock.patch.object(pol, "AVISO_DESTINOS", {pol._huella(self.DESTINO)})]
        for p in self.parches:
            p.start()

    def tearDown(self):
        for p in self.parches:
            p.stop()

    def mensaje(self, **cambios):
        m = {"remitente": self.REMITENTE, "destinatario": self.DESTINO,
             "asunto": "[TICDS BotOps] Ronda R-20261024-08: finalizacion_completa",
             "cuerpo": "# Resumen de ronda R-20261024-08\n- T-20261024-59 completada; ver 2026-10-24-auditoria-sintetica.md",
             "ronda": "R-20261024-08", "intento": 1}
        m.update(cambios)
        return m

    class Registro:
        """Supervisor sintético: lo que guarda su estado persistente para la ronda."""
        def __init__(self, prueba, estado="enviando", intentos=1):
            base = prueba.mensaje()
            self.d = {"avisos": {base["ronda"]: {"estado": estado, "intentos": intentos}}}
            self._asunto, self._cuerpo = base["asunto"], base["cuerpo"]

        def asunto_aviso(self, ronda):
            return self._asunto

        def resumen_aviso(self, ronda):
            return self._cuerpo

    def permitir(self, m, politica=None, registro="por_defecto"):
        if registro == "por_defecto":
            registro = self.Registro(self, intentos=m.get("intento") if isinstance(m, dict) else 1)
        return permitir(politica or self.pol.POLITICA_INTERNA, "aviso_cierre_ronda", mensaje=m,
                        registro=registro)

    def test_nombre_visible_solo_el_autorizado(self):
        self.assertTrue(self.permitir(self.mensaje(nombre_remitente="TIC Digital Services")))
        self.assertTrue(self.permitir(self.mensaje(nombre_remitente="")))
        for nombre in ("Soporte TICDS", "TIC Digital Services\nBcc: otra@ejemplo.test", "tic digital services", 7):
            d = self.permitir(self.mensaje(nombre_remitente=nombre))
            self.assertFalse(d, nombre)
        self.assertIn("nombre_remitente", self.pol.AVISO_OPCIONALES)
        self.assertEqual(self.pol.AVISO_NOMBRES_VISIBLES, {"TIC Digital Services"})

    def test_tiene_que_coincidir_con_el_registro_persistente(self):
        m = self.mensaje()
        self.assertFalse(self.permitir(m, registro=None))
        self.assertFalse(self.permitir(m, registro=self.Registro(self, estado="enviado")))
        self.assertFalse(self.permitir(m, registro=self.Registro(self, estado="verificar")))
        self.assertFalse(self.permitir(m, registro=self.Registro(self, intentos=2)))
        libre = self.mensaje(cuerpo="Texto libre sin datos sensibles")
        d = self.permitir(libre, registro=self.Registro(self))
        self.assertFalse(d)
        self.assertIn("resumen generado desde el registro", d.motivo)
        self.assertTrue(self.permitir(m, registro=self.Registro(self)))

    def test_datos_pegados_a_un_nombre_fechado(self):
        for cuerpo in ("ver 2026-10-24-3001234567", "2026-10-24-juan@gmail.com"):
            self.assertFalse(self.permitir(self.mensaje(cuerpo=cuerpo), registro=None), cuerpo)
            from botops.politica import _validar_aviso
            self.assertIsNotNone(_validar_aviso(self.mensaje(cuerpo=cuerpo)), cuerpo)
        from botops.politica import _validar_aviso
        self.assertIsNone(_validar_aviso(self.mensaje(cuerpo="ver 2026-10-24-auditoria-sintetica.md")))

    def test_aviso_valido(self):
        d = self.permitir(self.mensaje())
        self.assertTrue(d, d.motivo)

    def test_solo_en_el_ambito_interno(self):
        self.assertFalse(self.permitir(self.mensaje(), politica(cliente="cliente-alfa", nivel=2)))
        self.assertFalse(self.permitir(self.mensaje(), dict(self.pol.POLITICA_INTERNA, nivel=1)))

    def test_direcciones(self):
        for cambios in ({"remitente": "otro@empresa.test"}, {"destinatario": "otra@ejemplo.test"},
                        {"destinatario": f"{self.DESTINO},otra@ejemplo.test"}, {"destinatario": [self.DESTINO]},
                        {"remitente": None}, {"destinatario": f"Persona <{self.DESTINO}>"}):
            self.assertFalse(self.permitir(self.mensaje(**cambios)), cambios)

    def test_sin_copias_adjuntos_ni_campos_extra(self):
        for extra in ({"cc": ["x@ejemplo.test"]}, {"bcc": "x@ejemplo.test"}, {"adjuntos": [b"x"]},
                      {"html": "<b>x</b>"}, {"responder_a": "x@ejemplo.test"}):
            d = self.permitir(self.mensaje(**extra))
            self.assertFalse(d, extra)
            self.assertIn("solo admite", d.motivo)
        m = self.mensaje()
        del m["intento"]
        self.assertFalse(self.permitir(m))
        self.assertFalse(self.permitir(None))

    def test_asunto_y_ronda(self):
        for cambios in ({"asunto": "Hola"}, {"asunto": "[TICDS BotOps] Ronda R-20261024-09: x"},
                        {"asunto": "[TICDS BotOps] Ronda R-20261024-08: x\nBcc: y@ejemplo.test"}, {"ronda": "R-1"}):
            self.assertFalse(self.permitir(self.mensaje(**cambios)), cambios)

    def test_sin_secretos_ni_datos_personales(self):
        for cuerpo in ("Resumen con token=sk_live_ABCDEFGHIJKLMNOP1234", "Contacto 3001234567 pidió precio",
                       "Escribir a cliente@ejemplo.test", "clave: " + "A" * 30, "", " "):
            d = self.permitir(self.mensaje(cuerpo=cuerpo))
            self.assertFalse(d, cuerpo)
        self.assertFalse(self.permitir(self.mensaje(asunto="[TICDS BotOps] Ronda R-20261024-08: llamar 3001234567")))

    def test_intento_persistente(self):
        for intento in (0, 4, "1", True, None):
            self.assertFalse(self.permitir(self.mensaje(intento=intento)), intento)
        self.assertTrue(self.permitir(self.mensaje(intento=3)))

    def test_direcciones_reales_registradas(self):
        self.parches[0].stop()
        self.parches[1].stop()
        try:
            self.assertEqual(len(self.pol.AVISO_REMITENTES), 1)
            self.assertEqual(len(self.pol.AVISO_DESTINOS), 1)
            self.assertFalse(self.permitir(self.mensaje()))  # las sintéticas ya no valen
        finally:
            self.parches[0].start()
            self.parches[1].start()


if __name__ == "__main__":
    unittest.main()
