"""P32 (R-20261025-02): contrato TransporteAviso para cualquier transporte y autorización de ronda declarada.

Transportes simulados y directorios temporales: nada se conecta ni se envía, y no se lee configuración real.
"""
import unittest
from unittest import mock

import test_aviso_correo as tc
from test_aviso_correo import DESTINO, ServidorSimulado
from test_supervisor import TF, Base
from botops import aviso_correo as ac
from botops.supervisor import ErrorSupervisor, TransporteAviso


class Cerrada(Base):
    def setUp(self):
        super().setUp()
        self.s.iniciar_ronda("Henry 2099-12-31: referencia ficticia a la instrucción")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        self.rid = self.s.cerrar_ronda()["id"]


class Contrato(Cerrada):
    def test_una_funcion_sin_contrato_no_se_acepta(self):
        llamadas = []
        with self.assertRaises(ErrorSupervisor):
            self.s.avisar(self.rid, DESTINO, lambda *a: llamadas.append(a) or "m")
        self.assertEqual(llamadas, [])

    def test_no_se_puede_redefinir_la_llamada(self):
        with self.assertRaises(TypeError):
            class SinComprobar(TransporteAviso):  # noqa: F841
                def __call__(self, asunto, cuerpo, destinatario, huella):
                    return "m"

    def test_contenido_construido_distinto_no_se_entrega(self):
        entregas = []

        class Altera(TF):
            def construir(self, asunto, cuerpo, destinatario):
                return (asunto, cuerpo + "\nlínea añadida por el transporte", destinatario)

        a = self.s.avisar(self.rid, DESTINO, Altera(lambda *x: entregas.append(x) or "m"))
        self.assertEqual((a["estado"], a["intentos"], entregas), ("requiere_correccion", 1, []))

    def test_error_al_construir_o_leer_no_queda_incierto(self):
        class Rompe(TF):
            def contenido(self, mensaje):
                raise KeyError("campo")

        a = self.s.avisar(self.rid, DESTINO, Rompe(lambda *_: "m"))
        self.assertEqual((a["estado"], a["intentos"]), ("requiere_correccion", 1))

    def test_contenido_que_no_es_texto_no_queda_incierto(self):
        for malo in (b"bytes", None):
            class NoTexto(TF):
                def contenido(self, mensaje, _m=malo):
                    return _m

            s_rid = self.rid
            self.s.d["avisos"].pop(s_rid, None)
            a = self.s.avisar(s_rid, DESTINO, NoTexto(lambda *_: "m"))
            self.assertEqual(a["estado"], "requiere_correccion", malo)

    def test_sin_contrato_no_deja_registro_del_aviso(self):
        with self.assertRaises(ErrorSupervisor):
            self.s.avisar(self.rid, DESTINO, lambda *_: "m")
        self.assertNotIn(self.rid, self.s.d["avisos"])

    def test_transporte_conforme_entrega_y_guarda_la_huella(self):
        a = self.s.avisar(self.rid, DESTINO, TF(lambda *_: "m"))
        self.assertEqual(a["estado"], "enviado")
        self.assertEqual(a["huella_cuerpo"], ac.huella_cuerpo(self.s.resumen_aviso(self.rid)))


class AutorizacionDeclarada(Cerrada):
    def test_el_resumen_cita_la_referencia_y_su_limite(self):
        texto = self.s.resumen(self.rid)
        self.assertIn("referencia ficticia a la instrucción", texto)
        self.assertIn("no una prueba independiente de quién la dio", texto)


class SMTPConElContrato(tc.CorreoBase):
    def test_smtp_cumple_el_contrato(self):
        self.assertTrue(issubclass(ac.TransporteSMTP, TransporteAviso))
        self.assertNotIn("__call__", ac.TransporteSMTP.__dict__)

    def test_mensaje_smtp_alterado_no_sale_ni_deja_marca(self):
        rid = self.preparar()
        t = self.transporte()
        original = t.mensaje

        def alterado(asunto, cuerpo):
            return original(asunto, cuerpo + "\ntexto que no estaba en el resumen")
        with mock.patch.object(t, "mensaje", alterado):
            a = self.s.avisar(rid, DESTINO, t)
        self.assertEqual((a["estado"], a["intentos"]), ("requiere_correccion", 1))
        self.assertEqual(ServidorSimulado.instancias, [])
        self.assertFalse((self.s.carpeta / "avisos" / f"{rid}-intento-1.marca").exists())


if __name__ == "__main__":
    unittest.main()
