"""Autorización continua del aviso de cierre (Henry, 2026-10-25) y recepción confirmada por la persona.

Todo con el servidor SMTP simulado de test_aviso_correo, direcciones .test y una clave ficticia: nunca
se conecta a la red ni se lee la configuración real.
"""
import io
import unittest
from contextlib import redirect_stdout
from unittest import mock

import test_aviso_correo as tc
from test_aviso_correo import DESTINO, ENCENDIDO, APAGADO, ServidorSimulado, fabrica
from botops import aviso_correo as ac
from botops import cli, supervisor
from botops.supervisor import ErrorSupervisor


class AvisoDeCierre(tc.CorreoBase):
    def cerrar(self, fallo=None, interruptor=ENCENDIDO, smtp_ssl=None):
        rid = self.preparar()
        return rid, ac.avisar_cierre(self.s, rid, self.proveedor, smtp_ssl or fabrica(fallo), interruptor)

    def enviados(self):
        return [e for i in ServidorSimulado.instancias for e in i.enviados]

    def test_sale_un_resumen_por_ronda_sin_aprobar_su_huella(self):
        rid, a = self.cerrar()
        self.assertEqual((a["estado"], a["intentos"]), ("enviado", 1))
        (msg, de, para), = self.enviados()
        self.assertEqual((de, para), (tc.REMITENTE, [DESTINO]))
        self.assertEqual(msg.get_content().strip(), self.s.resumen_aviso(rid).strip())
        self.assertEqual(a["huella_cuerpo"], ac.huella_cuerpo(msg.get_content()))
        self.assertIsNone(msg["Cc"])
        self.assertIsNone(msg["Bcc"])
        self.assertFalse(msg.is_multipart())  # sin adjuntos
        ac.avisar_cierre(self.s, rid, self.proveedor, fabrica(), ENCENDIDO)  # repetir no duplica
        self.assertEqual(len(self.enviados()), 1)

    def test_sin_interruptor_queda_local(self):
        _, a = self.cerrar(interruptor=APAGADO)
        self.assertEqual(a["estado"], "no_configurado")
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_configuracion_ilegible_queda_local(self):
        rid = self.preparar()

        class Roto:
            def get(self, _):
                raise OSError("no se pudo leer")
        a = ac.avisar_cierre(self.s, rid, Roto(), fabrica(), ENCENDIDO)
        self.assertEqual(a["estado"], "no_configurado")
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_solo_rondas_cerradas_y_autorizadas(self):
        self.s.iniciar_ronda("pedido")
        rid = self.s.ronda_abierta()["id"]
        with self.assertRaises(ErrorSupervisor):  # abierta
            ac.avisar_cierre(self.s, rid, self.proveedor, fabrica(), ENCENDIDO)
        self.s.cerrar_ronda()
        self.s.d["rondas"][-1]["autorizacion"] = " "  # sin autorización registrada
        with self.assertRaises(ErrorSupervisor):
            ac.avisar_cierre(self.s, rid, self.proveedor, fabrica(), ENCENDIDO)
        with self.assertRaises(ErrorSupervisor):
            ac.avisar_cierre(self.s, "R-20990101-01", self.proveedor, fabrica(), ENCENDIDO)
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_incierto_no_se_reenvia(self):
        rid, a = self.cerrar(fallo="corte")
        self.assertEqual((a["estado"], a["intentos"]), ("verificar", 1))
        ac.avisar_cierre(self.s, rid, self.proveedor, fabrica(), ENCENDIDO)
        self.assertEqual(self.enviados(), [])
        self.assertEqual(self.s.d["avisos"][rid]["intentos"], 1)

    def test_transitorio_dentro_de_1_mas_2(self):
        caida = mock.Mock(side_effect=ConnectionRefusedError())
        _, a = self.cerrar(smtp_ssl=caida)
        self.assertEqual((a["estado"], a["intentos"], caida.call_count), ("fallido", 3, 3))

    def test_credenciales_no_se_reintentan(self):
        _, a = self.cerrar(fallo="auth")
        self.assertEqual((a["estado"], a["intentos"]), ("requiere_correccion", 1))


class Integridad(tc.CorreoBase):
    def test_cuerpo_distinto_del_preparado_no_sale(self):
        rid = self.preparar()
        aviso = self.enviando(rid)
        aviso["huella_cuerpo"] = "0" * 64  # lo preparado no es lo que se intenta enviar
        self.s.d["avisos"][rid] = aviso
        with self.assertRaises(ac.AvisoNoPermitido):
            self.transporte()(self.s.asunto_aviso(rid), self.s.resumen_aviso(rid), DESTINO, ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        self.assertEqual(ServidorSimulado.instancias, [])
        self.assertFalse((self.s.carpeta / "avisos").exists() and any((self.s.carpeta / "avisos").iterdir()))

    def test_sin_huella_preparada_no_sale(self):
        rid = self.preparar()
        aviso = self.enviando(rid)
        del aviso["huella_cuerpo"]
        self.s.d["avisos"][rid] = aviso
        with self.assertRaises(ac.AvisoNoPermitido):
            self.transporte()(self.s.asunto_aviso(rid), self.s.resumen_aviso(rid), DESTINO, ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        self.assertEqual(ServidorSimulado.instancias, [])


class Recepcion(tc.CorreoBase):
    def test_la_persona_confirma_sin_cambiar_el_estado(self):
        rid = self.preparar()
        self.s.avisar(rid, DESTINO, self.transporte())
        a = self.s.confirmar_recepcion(rid, "Henry", "visto en la bandeja de entrada del destinatario")
        self.assertEqual((a["estado"], a["recepcion"]["quien"]), ("enviado", "Henry"))
        self.assertEqual(a["historial"][-1]["a"], "enviado")
        with self.assertRaises(ErrorSupervisor):  # una sola vez
            self.s.confirmar_recepcion(rid, "Henry", "visto en la bandeja de entrada del destinatario")
        self.assertEqual(len(ServidorSimulado.instancias), 1)  # confirmar no envía

    def test_exige_persona_evidencia_y_aviso_enviado(self):
        rid = self.preparar()
        with self.assertRaises(ErrorSupervisor):  # aún no se envió
            self.s.confirmar_recepcion(rid, "Henry", "visto en la bandeja de entrada")
        self.s.avisar(rid, DESTINO, self.transporte())
        for quien, evidencia in (("Claude", "visto en la bandeja de entrada"), ("Henry", "ok")):
            with self.assertRaises(ErrorSupervisor):
                self.s.confirmar_recepcion(rid, quien, evidencia)


class CierrePorLaCli(tc.CorreoBase):
    """ronda-cerrar usa avisar_cierre e informa en la terminal; aquí con configuración simulada."""

    def correr(self, fallo=None):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        self.s.guardar()
        real = ac.avisar_cierre
        simulado = lambda s, rid: real(s, rid, self.proveedor, fabrica(fallo), ENCENDIDO)  # noqa: E731
        orig = supervisor.Supervisor.abrir
        salida = io.StringIO()
        with mock.patch.object(ac, "avisar_cierre", simulado), \
                mock.patch.object(supervisor.Supervisor, "abrir", lambda *a, **k: orig(self.raiz, self.reloj)), \
                redirect_stdout(salida):
            self.assertEqual(cli.main(["supervisor", "ronda-cerrar"]), 0)
        return salida.getvalue()

    def test_enviado(self):
        texto = self.correr()
        self.assertIn("aviso: enviado", texto)
        self.assertIn("aceptado no es entregado", texto)
        self.assertTrue(any((self.raiz / "tareas" / "supervisor" / "rondas").glob("R-*.md")))

    def test_fallo_guarda_el_resumen_local_e_informa(self):
        texto = self.correr(fallo="auth")
        self.assertIn("aviso: requiere_correccion", texto)
        self.assertIn("EL CORREO NO SALIÓ", texto)
        self.assertTrue(any((self.raiz / "tareas" / "supervisor" / "rondas").glob("R-*.md")))

    def test_ronda_sin_autorizacion_queda_cerrada_y_local(self):
        simulado = lambda s, rid: (_ for _ in ()).throw(ErrorSupervisor("la ronda no consta como autorizada"))  # noqa: E731
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        self.s.guardar()
        orig = supervisor.Supervisor.abrir
        salida = io.StringIO()
        with mock.patch.object(ac, "avisar_cierre", simulado), \
                mock.patch.object(supervisor.Supervisor, "abrir", lambda *a, **k: orig(self.raiz, self.reloj)), \
                redirect_stdout(salida):
            self.assertEqual(cli.main(["supervisor", "ronda-cerrar"]), 0)
        self.assertIn("EL CORREO NO SALIÓ", salida.getvalue())
        estado = supervisor.Supervisor(self.raiz, self.reloj)
        self.assertEqual(estado.d["rondas"][-1]["estado"], "cerrada")  # coherente con el resumen escrito
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_incierto_informa_sin_reenviar(self):
        texto = self.correr(fallo="corte")
        self.assertIn("RESULTADO INCIERTO", texto)
        self.assertEqual(sum(len(i.enviados) for i in ServidorSimulado.instancias), 0)


if __name__ == "__main__":
    unittest.main()
