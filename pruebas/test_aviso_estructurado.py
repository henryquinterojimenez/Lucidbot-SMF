"""T-20261029-08: el aviso por correo se genera con campos estructurados (Supervisor.resumen_aviso).

Sin red: transportes y servidor SMTP simulados, directorios temporales y direcciones sintéticas (.test).
redactar() no cambia: los textos libres que no superarían la redacción se omiten del aviso, y la
política sigue aplicando redactar() como segunda capa.
"""
import unittest

from test_aviso_correo import DESTINO, REMITENTE, CorreoBase, ServidorSimulado
from botops import aviso_correo as ac
from botops import politica
from botops.supervisor import Supervisor, _redactar

EVALUADOR_LARGO = "revisor-git-independiente"
OBJETIVO_TECNICO = "actualizar n8n a 2026.10.21 en 127.0.0.1 antes de las 10:15 y validar a las 23:59"
OMITIDO = Supervisor._OMITIDO_AVISO


class Estructurado(CorreoBase):
    def cerrar(self, evaluador=EVALUADOR_LARGO, objetivo=OBJETIVO_TECNICO, titulos=()):
        self.s.iniciar_ronda("pedido sintético")
        self.s.crear("T-20261024-01", objetivo, "criterio sintético", archivos=["docs/salida/1.md"])
        self.ciclo_ok("T-20261024-01", evaluador)
        rid = self.s.cerrar_ronda()["id"]
        # Después del cierre: una tarea técnica pendiente y decisiones abiertas (resumen_aviso lee la cola actual).
        self.s.crear("T-20261024-02", objetivo + " (pendiente)", "criterio", archivos=["docs/salida/2.md"])
        for titulo in titulos:
            self.s.nueva_decision(titulo, "motivo libre 3001234567", "recomendación libre", ["a", "b"])
        return rid

    def politica_sobre(self, rid, cuerpo, intento=1):
        self.s.d["avisos"][rid] = {"estado": "enviando", "intentos": intento}
        return politica.permitir(politica.POLITICA_INTERNA, "aviso_cierre_ronda", mensaje={
            "remitente": REMITENTE, "destinatario": DESTINO, "asunto": self.s.asunto_aviso(rid),
            "cuerpo": cuerpo, "ronda": rid, "intento": intento}, registro=self.s)

    # ── casos permitidos ──────────────────────────────────────────────────
    def test_evaluador_largo_y_objetivos_tecnicos_pasan_sin_texto_libre(self):
        self.assertNotEqual(_redactar(EVALUADOR_LARGO), EVALUADOR_LARGO)  # el caso real de R-20261029-01
        rid = self.cerrar(titulos=["Elegir proveedor de correo"])
        cuerpo = self.s.resumen_aviso(rid)
        for libre in (EVALUADOR_LARGO, "2026.10.21", "127.0.0.1", "10:15", "23:59", "motivo libre",
                      "recomendación libre", "criterio", "salida/", "[SECRETO]", OMITIDO):
            self.assertNotIn(libre, cuerpo, libre)
        self.assertIn("- T-20261024-01: aprobada, evaluación NO independiente", cuerpo)
        self.assertIn("- T-20261024-02: lista", cuerpo)
        self.assertIn("- H1: Elegir proveedor de correo", cuerpo)
        self.assertIn(f"Resumen completo (local): tareas/supervisor/rondas/{rid}.md", cuerpo)
        self.assertIn("Siguiente paso:", cuerpo)
        self.assertTrue(self.politica_sobre(rid, cuerpo))
        # El resumen local completo sigue intacto (con el detalle que no va al correo).
        self.assertIn("10:15", self.s.resumen(rid))
        self.assertIn("10:15", self.s.escribir_resumen(rid).read_text(encoding="utf-8"))

    def test_categorias_de_evaluacion_de_vocabulario_cerrado(self):
        rid = self.cerrar(evaluador="evaluador-independiente")
        self.assertIn("- T-20261024-01: aprobada, evaluación independiente", self.s.resumen_aviso(rid))
        self.s.d["tareas"]["T-20261024-01"]["evaluaciones"][-1]["aprobado"] = False
        self.assertIn("- T-20261024-01: rechazada", self.s.resumen_aviso(rid))

    def test_avisar_envia_el_aviso_estructurado_por_smtp_simulado(self):
        rid = self.cerrar()
        a = self.s.avisar(rid, DESTINO, self.transporte())
        self.assertEqual(a["estado"], "enviado")
        (msg, _, _), = ServidorSimulado.instancias[0].enviados
        self.assertEqual(msg.get_content().strip(), self.s.resumen_aviso(rid).strip())
        self.assertEqual(a["huella_cuerpo"], ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        self.assertNotIn(EVALUADOR_LARGO, msg.get_content())

    def test_vista_previa_usa_el_aviso_estructurado(self):
        rid = self.cerrar()
        v = ac.vista_previa(self.s, rid, REMITENTE, DESTINO)
        self.assertEqual(v["cuerpo"], self.s.resumen_aviso(rid))
        self.assertTrue(v["politica"], v["motivo"])

    # ── protección ────────────────────────────────────────────────────────
    def test_titulo_con_dato_sensible_se_omite(self):
        for valor in ("3001234567", "persona.real@correo.test", "sk_live_ABCDEFGHIJKLMNOP1234567890"):
            with self.subTest(valor=valor):
                self.tearDown()
                self.setUp()
                rid = self.cerrar(titulos=[f"Llamar al cliente {valor}"])
                cuerpo = self.s.resumen_aviso(rid)
                self.assertNotIn(valor, cuerpo)
                self.assertIn(f"- H1: {OMITIDO}", cuerpo)
                self.assertTrue(self.politica_sobre(rid, cuerpo))

    def test_cuerpo_manipulado_con_telefono_lo_rechaza_validar_aviso(self):
        rid = self.cerrar()
        cuerpo = self.s.resumen_aviso(rid) + "Llamar al 3001234567\n"
        m = {"remitente": REMITENTE, "destinatario": DESTINO, "asunto": self.s.asunto_aviso(rid),
             "cuerpo": cuerpo, "ronda": rid, "intento": 1}
        self.assertIn("redacción ocultaría", politica._validar_aviso(m))
        self.assertFalse(self.politica_sobre(rid, cuerpo))

    def test_cuerpo_distinto_de_resumen_aviso_lo_rechaza_el_registro(self):
        # Con evaluador y objetivo que superan la redacción, el resumen local completo pasa _validar_aviso:
        # lo rechaza solo el contraste con el registro (resumen_aviso).
        rid = self.cerrar(evaluador="evaluador-independiente", objetivo="objetivo sintético")
        for cuerpo in (self.s.resumen(rid), self.s.resumen_aviso(rid) + "Línea añadida sin datos\n"):
            self.assertIsNone(politica._validar_aviso({
                "remitente": REMITENTE, "destinatario": DESTINO, "asunto": self.s.asunto_aviso(rid),
                "cuerpo": cuerpo, "ronda": rid, "intento": 1}))
            d = self.politica_sobre(rid, cuerpo)
            self.assertFalse(d)
            self.assertIn("cuerpo no es el resumen generado desde el registro", d.motivo)

    def test_transporte_no_conecta_si_la_politica_rechaza(self):
        rid = self.cerrar()
        self.s.d["avisos"][rid] = self.enviando(rid)
        cuerpo = self.s.resumen_aviso(rid) + "Llamar al 3001234567\n"
        # Aunque la huella coincidiera, la política decide antes de conectar.
        self.s.d["avisos"][rid]["huella_cuerpo"] = ac.huella_cuerpo(cuerpo)
        with self.assertRaises(ac.AvisoNoPermitido):
            self.transporte()(self.s.asunto_aviso(rid), cuerpo, DESTINO, ac.huella_cuerpo(cuerpo))
        self.assertEqual(ServidorSimulado.instancias, [])


if __name__ == "__main__":
    unittest.main()
