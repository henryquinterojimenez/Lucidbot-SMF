"""P29 (T-20261025-02): conciliación manual de avisos en «verificar» y reenvío solo con decisión explícita.

Transportes simulados: nada se conecta ni se envía.
"""
import unittest

from test_supervisor import TF, Base  # primero: añade herramientas/ a sys.path
from botops.supervisor import EnvioNoRealizado, EnvioRequiereCorreccion, ErrorSupervisor

DEST = "persona@ejemplo.test"
EVIDENCIA = "buscado en la bandeja de enviados del servidor por el asunto"


class Conciliacion(Base):
    def setUp(self):
        super().setUp()
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        self.rid = self.s.cerrar_ronda()["id"]
        self.llamadas = []

    def incierto(self, *_):
        self.llamadas.append("incierto")
        raise TimeoutError()

    def ok(self, *_):
        self.llamadas.append("ok")
        return "<id@ejemplo.test>"

    def en_verificar(self):
        self.assertEqual(self.s.avisar(self.rid, DEST, TF(self.incierto))["estado"], "verificar")
        return self.s.d["avisos"][self.rid]

    def test_tres_resultados_distintos(self):
        a = self.en_verificar()
        a = self.s.conciliar_aviso(self.rid, "incierto", "Henry", EVIDENCIA)
        self.assertEqual(a["estado"], "verificar")
        a = self.s.conciliar_aviso(self.rid, "no_enviado", "Henry", EVIDENCIA)
        self.assertEqual(a["estado"], "no_enviado")
        with self.assertRaises(ErrorSupervisor):  # ya no está en «verificar»
            self.s.conciliar_aviso(self.rid, "enviado", "Henry", EVIDENCIA)

    def test_envio_confirmado_cierra_el_aviso(self):
        self.en_verificar()
        a = self.s.conciliar_aviso(self.rid, "enviado", "Henry", EVIDENCIA)
        self.assertEqual(a["estado"], "enviado")
        self.s.avisar(self.rid, DEST, TF(self.ok))
        self.assertEqual(self.llamadas, ["incierto"])

    def test_registra_quien_cuando_y_evidencia_y_conserva_el_historial(self):
        self.en_verificar()
        self.s.conciliar_aviso(self.rid, "incierto", "Henry", EVIDENCIA)
        self.s.conciliar_aviso(self.rid, "enviado", "Henry", "visto en la bandeja de entrada del destinatario")
        a = self.s.d["avisos"][self.rid]
        self.assertEqual([c["resultado"] for c in a["conciliaciones"]], ["incierto", "enviado"])
        c = a["conciliaciones"][0]
        self.assertEqual((c["quien"], c["evidencia"], c["intento"]), ("Henry", EVIDENCIA, 1))
        self.assertTrue(c["fecha"].startswith("20"))
        self.assertEqual([h["a"] for h in a["historial"]], ["enviando", "verificar", "verificar", "enviado"])
        self.assertEqual(a["errores"], ["TimeoutError"])

    def test_la_conciliacion_no_reenvia(self):
        self.en_verificar()
        for resultado in ("incierto", "no_enviado"):
            if self.s.d["avisos"][self.rid]["estado"] == "verificar":
                self.s.conciliar_aviso(self.rid, resultado, "Henry", EVIDENCIA)
            self.s.avisar(self.rid, DEST, TF(self.ok))
        self.assertEqual(self.llamadas, ["incierto"])
        self.assertEqual(self.s.d["avisos"][self.rid]["estado"], "no_enviado")

    def test_exige_persona_y_evidencia(self):
        self.en_verificar()
        for quien, evidencia in (("", EVIDENCIA), ("Claude", EVIDENCIA), ("sesión-principal", EVIDENCIA),
                                 ("evaluador-independiente", EVIDENCIA), ("Henry", ""), ("Henry", "ok")):
            with self.assertRaises(ErrorSupervisor, msg=(quien, evidencia)):
                self.s.conciliar_aviso(self.rid, "enviado", quien, evidencia)
        with self.assertRaises(ErrorSupervisor):
            self.s.conciliar_aviso(self.rid, "llego", "Henry", EVIDENCIA)
        self.assertEqual(self.s.d["avisos"][self.rid]["estado"], "verificar")

    def test_evidencia_redactada(self):
        self.en_verificar()
        self.s.conciliar_aviso(self.rid, "incierto", "Henry", "token=abc123def456 visto en el registro")
        self.assertNotIn("abc123def456", str(self.s.d["avisos"]))

    def test_reanudar_deja_historial(self):
        self.s.d["avisos"][self.rid] = {"estado": "enviando", "intentos": 1, "errores": [], "id_mensaje": None}
        self.s.reanudar()
        a = self.s.d["avisos"][self.rid]
        self.assertEqual((a["estado"], a["historial"][-1]["de"], a["historial"][-1]["a"]),
                         ("verificar", "enviando", "verificar"))

    def test_motivo_del_reenvio_redactado(self):
        self.en_verificar()
        self.s.reenviar_aviso(self.rid, "Henry", "token=abc123def456 no aparece", acepta_duplicado=True)
        self.assertNotIn("abc123def456", str(self.s.d["avisos"]))

    def test_reenviar_un_incierto_exige_aceptar_el_duplicado(self):
        self.en_verificar()
        with self.assertRaises(ErrorSupervisor):
            self.s.reenviar_aviso(self.rid, "Henry", "no aparece en la bandeja tras una hora")
        self.assertEqual(self.s.d["avisos"][self.rid]["estado"], "verificar")
        a = self.s.reenviar_aviso(self.rid, "Henry", "no aparece en la bandeja tras una hora", acepta_duplicado=True)
        self.assertEqual(a["estado"], "pendiente")
        self.assertTrue(a["reenvios"][0]["acepta_duplicado"])
        a = self.s.avisar(self.rid, DEST, TF(self.ok))
        self.assertEqual((a["estado"], a["intentos"], self.llamadas), ("enviado", 2, ["incierto", "ok"]))

    def test_reenviar_un_no_enviado_confirmado(self):
        self.en_verificar()
        self.s.conciliar_aviso(self.rid, "no_enviado", "Henry", EVIDENCIA)
        with self.assertRaises(ErrorSupervisor):
            self.s.reenviar_aviso(self.rid, "Claude", "lo decide el agente")
        self.s.reenviar_aviso(self.rid, "Henry", "confirmado que no salió; reintentar")
        self.assertEqual(self.s.avisar(self.rid, DEST, TF(self.ok))["estado"], "enviado")

    def test_reenvio_dentro_del_limite_de_1_mas_2(self):
        a = self.en_verificar()
        a["intentos"] = 3  # ya se usaron el intento inicial y los dos reintentos
        with self.assertRaises(ErrorSupervisor):
            self.s.reenviar_aviso(self.rid, "Henry", "quiero otro intento", acepta_duplicado=True)

    def test_no_se_reenvia_lo_enviado_ni_lo_fallido(self):
        self.s.avisar(self.rid, DEST, TF(self.ok))
        with self.assertRaises(ErrorSupervisor):
            self.s.reenviar_aviso(self.rid, "Henry", "enviar otra vez", acepta_duplicado=True)


class ErroresQueRequierenCorreccion(Base):
    def setUp(self):
        super().setUp()
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        self.rid = self.s.cerrar_ronda()["id"]

    def test_no_se_reintentan(self):
        llamadas = []

        def credenciales(*_):
            llamadas.append(1)
            raise EnvioRequiereCorreccion("autenticación rechazada")
        a = self.s.avisar(self.rid, DEST, TF(credenciales))
        self.assertEqual((a["estado"], len(llamadas)), ("requiere_correccion", 1))
        self.s.avisar(self.rid, DEST, TF(credenciales))
        self.assertEqual(len(llamadas), 1)
        self.s.reenviar_aviso(self.rid, "Henry", "credenciales corregidas en el archivo local")
        self.assertEqual(self.s.avisar(self.rid, DEST, TF(lambda *_: "m"))["estado"], "enviado")

    def test_transitorio_confirmado_si_se_reintenta_hasta_1_mas_2(self):
        llamadas = []

        def transitorio(*_):
            llamadas.append(1)
            raise EnvioNoRealizado("conexión rechazada")
        a = self.s.avisar(self.rid, DEST, TF(transitorio))
        self.assertEqual((a["estado"], len(llamadas), a["intentos"]), ("fallido", 3, 3))
        with self.assertRaises(ErrorSupervisor):
            self.s.reenviar_aviso(self.rid, "Henry", "otro intento más", acepta_duplicado=True)


if __name__ == "__main__":
    unittest.main()
