"""Aviso de ronda por correo (H2) con un servidor SMTP simulado: nunca se conecta a la red.

Las direcciones son sintéticas (dominio .test); las autorizadas se sustituyen durante la prueba
por las huellas de esas direcciones. La clave es ficticia.
"""
import os
import smtplib
import unittest
from pathlib import Path
from unittest import mock

import test_supervisor as ts
from botops import aviso_correo as ac
from botops import politica
from botops.supervisor import EnvioNoRealizado, EnvioRequiereCorreccion

REMITENTE, DESTINO = "remitente@empresa.test", "persona@ejemplo.test"
CLAVE = "clave-ficticia-0000"
ENCENDIDO = lambda: True  # noqa: E731
APAGADO = lambda: False  # noqa: E731


class ServidorSimulado:
    """Imita smtplib.SMTP_SSL: guarda lo que recibiría el servidor."""
    instancias = []

    def __init__(self, host, puerto, timeout=None, context=None, fallo=None):
        self.host, self.puerto, self.context, self.fallo = host, puerto, context, fallo
        self.enviados, self.login_con = [], None
        ServidorSimulado.instancias.append(self)

    def login(self, usuario, clave):
        if self.fallo == "auth":
            raise smtplib.SMTPAuthenticationError(535, b"no")
        self.login_con = (usuario, clave)

    def send_message(self, msg, from_addr=None, to_addrs=None):
        self.intentos_envio = getattr(self, "intentos_envio", 0) + 1
        if self.fallo == "corte":
            raise smtplib.SMTPServerDisconnected("corte tras DATA")
        if self.fallo == "tiempo":
            raise TimeoutError("sin respuesta tras DATA")
        if self.fallo == "rechazo_datos":
            raise smtplib.SMTPDataError(554, b"rechazado")
        if self.fallo == "rechazo_temporal":
            raise smtplib.SMTPDataError(451, b"pruebe mas tarde")
        if self.fallo == "destino_temporal":
            raise smtplib.SMTPRecipientsRefused({to_addrs[0]: (450, b"buzon ocupado")})
        self.enviados.append((msg, from_addr, to_addrs))
        return {}

    def quit(self):
        pass


def fabrica(fallo=None):
    return lambda *a, **k: ServidorSimulado(*a, fallo=fallo, **k)


class CorreoBase(ts.Base):
    def preparar(self):
        """Ronda cerrada con una tarea; una sola vez por prueba."""
        if not getattr(self, "_rid", None):
            self.s.iniciar_ronda("pedido")
            self.tarea(1)
            self.ciclo_ok("T-20261024-01")
            self._rid = self.s.cerrar_ronda()["id"]
        return self._rid

    def setUp(self):
        super().setUp()
        ServidorSimulado.instancias = []
        self.parches = [mock.patch.object(politica, "AVISO_DESTINOS", {ac._huella(DESTINO)}),
                        mock.patch.object(politica, "AVISO_REMITENTES", {ac._huella(REMITENTE)})]
        for p in self.parches:
            p.start()
        self.proveedor = {"BOTOPS_MAIL_FROM": REMITENTE, "BOTOPS_MAIL_TO": DESTINO,
                          "BOTOPS_MAIL_SMTP_HOST": "smtp.empresa.test", "BOTOPS_MAIL_SMTP_PUERTO": "465",
                          "BOTOPS_MAIL_USUARIO": REMITENTE, "BOTOPS_MAIL_CLAVE": CLAVE,
                          "BOTOPS_MAIL_ENVIO": "activo"}

    def tearDown(self):
        for p in self.parches:
            p.stop()
        super().tearDown()

    def enviando(self, rid):
        """Aviso como lo deja avisar() justo antes del primer intento, con la huella del cuerpo preparado."""
        return {"estado": "enviando", "intentos": 1, "errores": [], "id_mensaje": None,
                "huella_cuerpo": ac.huella_cuerpo(self.s.resumen_aviso(rid))}

    def transporte(self, fallo=None, **cambios):
        cambios.setdefault("interruptor", ENCENDIDO)
        cambios.setdefault("smtp_ssl", fabrica(fallo))
        return ac.TransporteSMTP(self.s, REMITENTE, DESTINO, "smtp.empresa.test", 465, REMITENTE, CLAVE,
                                 **cambios)


class Correo(CorreoBase):
    # ── integración con Supervisor.avisar ─────────────────────────────────
    def test_envio_simulado_con_resumen_y_asunto_del_supervisor(self):
        rid = self.preparar()
        a = self.s.avisar(rid, DESTINO, self.transporte())
        self.assertEqual(a["estado"], "enviado")
        (msg, de, para), = ServidorSimulado.instancias[0].enviados
        self.assertEqual((de, para), (REMITENTE, [DESTINO]))
        self.assertEqual(msg["Subject"], self.s.asunto_aviso(rid))
        self.assertEqual(msg.get_content().strip(), self.s.resumen_aviso(rid).strip())
        self.assertEqual(msg.get_content_type(), "text/plain")
        self.assertIsNone(msg["Cc"])
        self.assertIsNone(msg["Bcc"])
        self.assertNotIn(CLAVE, msg.as_string())
        self.assertIsNotNone(ServidorSimulado.instancias[0].context)  # TLS verificado

    def test_un_solo_envio_aunque_se_repita(self):
        rid = self.preparar()
        t = self.transporte()
        self.s.avisar(rid, DESTINO, t)
        self.s.avisar(rid, DESTINO, t)
        self.assertEqual(sum(len(i.enviados) for i in ServidorSimulado.instancias), 1)

    def test_marca_compartida_impide_duplicar_en_el_mismo_intento(self):
        rid = self.preparar()
        self.s.d["avisos"][rid] = self.enviando(rid)
        t = self.transporte()
        t(self.s.asunto_aviso(rid), self.s.resumen_aviso(rid), DESTINO, ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        with self.assertRaises(ac.AvisoYaIntentado):
            t(self.s.asunto_aviso(rid), self.s.resumen_aviso(rid), DESTINO, ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        self.assertFalse(issubclass(ac.AvisoYaIntentado, EnvioNoRealizado))

    def test_marca_previa_por_avisar_queda_en_verificar_sin_enviar(self):
        rid = self.preparar()
        # Marca del primer intento ya creada (por el hook, o con el estado restaurado desde Git).
        marca = self.s.carpeta / "avisos" / f"{rid}-intento-1.marca"
        marca.parent.mkdir(parents=True, exist_ok=True)
        marca.touch()
        a = self.s.avisar(rid, DESTINO, self.transporte())
        self.assertEqual(a["estado"], "verificar")
        self.assertEqual(a["intentos"], 1)
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_interruptor_apagado_bloquea_transporte_hecho_a_mano(self):
        rid = self.preparar()
        a = self.s.avisar(rid, DESTINO, self.transporte(interruptor=APAGADO))
        self.assertEqual((a["estado"], a["intentos"]), ("requiere_correccion", 1))  # configuración: sin reintento
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_interruptor_solo_desde_el_archivo_local(self):
        with mock.patch.dict(os.environ, {ac.INTERRUPTOR: "activo"}), \
                mock.patch.object(ac, "leer_archivo_env", return_value={}) as archivo:
            self.assertFalse(ac.interruptor_activo(Path("raiz-sintetica")))
            archivo.return_value = {ac.INTERRUPTOR: "activo"}
            self.assertTrue(ac.interruptor_activo(Path("raiz-sintetica")))
        self.assertTrue(str(archivo.call_args[0][0]).startswith("raiz-sintetica"))

    def test_destino_distinto_del_hook(self):
        distinto = {**self.proveedor, ac.DESTINO_HOOK: "otra@ejemplo.test"}
        self.assertIsNone(ac.transporte_configurado(self.s, distinto, smtp_ssl=fabrica(), interruptor=ENCENDIDO))
        igual = {**self.proveedor, ac.DESTINO_HOOK: DESTINO.upper()}
        self.assertIsNotNone(ac.transporte_configurado(self.s, igual, smtp_ssl=fabrica(), interruptor=ENCENDIDO))

    def test_error_no_smtp_al_autenticar_no_salio(self):
        rid = self.preparar()
        rara = mock.Mock(login=mock.Mock(side_effect=UnicodeEncodeError("ascii", "ñ", 0, 1, "x")))
        a = self.s.avisar(rid, DESTINO, self.transporte(smtp_ssl=lambda *x, **k: rara))
        self.assertEqual((a["estado"], a["intentos"]), ("requiere_correccion", 1))
        rara.close.assert_called()

    def test_conexion_fallida_es_transitoria_y_se_reintenta(self):
        rid = self.preparar()
        caida = mock.Mock(side_effect=ConnectionRefusedError())
        a = self.s.avisar(rid, DESTINO, self.transporte(smtp_ssl=caida))
        self.assertEqual((a["estado"], a["intentos"], caida.call_count), ("fallido", 3, 3))  # 1 inicial + 2

    def test_errores_de_configuracion_al_conectar_no_se_reintentan(self):
        import socket
        import ssl
        for error in (ssl.SSLCertVerificationError("certificado"), socket.gaierror("host"),
                      smtplib.SMTPNotSupportedError("AUTH")):
            with self.subTest(error=type(error).__name__):
                self.tearDown()
                self.setUp()
                self._rid = None
                rid = self.preparar()
                fabrica_rota = mock.Mock(side_effect=error)
                a = self.s.avisar(rid, DESTINO, self.transporte(smtp_ssl=fabrica_rota))
                self.assertEqual((a["estado"], fabrica_rota.call_count), ("requiere_correccion", 1))

    def test_mensaje_imposible_no_gasta_el_intento(self):
        rid = self.preparar()
        self.s.d["avisos"][rid] = self.enviando(rid)
        t = self.transporte()
        with mock.patch.object(ac.TransporteSMTP, "mensaje", side_effect=ValueError("cabecera")):
            with self.assertRaises(EnvioRequiereCorreccion):
                t(self.s.asunto_aviso(rid), self.s.resumen_aviso(rid), DESTINO, ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        self.assertFalse((self.s.carpeta / "avisos" / f"{rid}-intento-1.marca").exists())
        self.assertEqual(ServidorSimulado.instancias, [])

    # ── restricciones (todas antes de conectar) ───────────────────────────
    def _rechazo(self, asunto=None, cuerpo=None, destinatario=DESTINO, transporte=None):
        rid = self.preparar()
        self.s.d["avisos"][rid] = self.enviando(rid)
        t = transporte or self.transporte()
        with self.assertRaises(ac.AvisoNoPermitido) as e:
            c = cuerpo if cuerpo is not None else self.s.resumen_aviso(rid)
            t(asunto or self.s.asunto_aviso(rid), c, destinatario, ac.huella_cuerpo(c))
        self.assertEqual(ServidorSimulado.instancias, [])  # no llegó a conectar
        return str(e.exception)

    def test_destinatario_distinto(self):
        self.assertIn("destinatario", self._rechazo(destinatario="otra@ejemplo.test"))
        self.assertIn("destinatario", self._rechazo(destinatario=f"{DESTINO},otra@ejemplo.test"))

    def test_direcciones_no_autorizadas(self):
        t = ac.TransporteSMTP(self.s, REMITENTE, "otra@ejemplo.test", "h", 465, "u", CLAVE, smtp_ssl=fabrica(), interruptor=ENCENDIDO)
        self.assertIn("autorizado", self._rechazo(destinatario="otra@ejemplo.test", transporte=t))
        t = ac.TransporteSMTP(self.s, "otro@empresa.test", DESTINO, "h", 465, "u", CLAVE, smtp_ssl=fabrica(), interruptor=ENCENDIDO)
        self.assertIn("remitente", self._rechazo(transporte=t))

    def test_cuerpo_o_asunto_distintos(self):
        self.assertIn("cuerpo", self._rechazo(cuerpo="texto inventado"))
        self.assertIn("asunto", self._rechazo(asunto="Hola"))

    def test_cuerpo_con_dato_de_acceso(self):
        rid = self.preparar()
        self.s.d["avisos"][rid] = self.enviando(rid)
        with mock.patch.object(self.s, "resumen_aviso", lambda r=None: f"resumen con {CLAVE}"):
            with self.assertRaises(ac.AvisoNoPermitido) as e:
                self.transporte()(self.s.asunto_aviso(rid), f"resumen con {CLAVE}", DESTINO, ac.huella_cuerpo(f"resumen con {CLAVE}"))
        self.assertIn("dato de acceso", str(e.exception))
        self.assertNotIn(CLAVE, str(e.exception))

    def test_aviso_no_preparado(self):
        rid = self.preparar()
        with self.assertRaises(ac.AvisoNoPermitido):
            self.transporte()(self.s.asunto_aviso(rid), self.s.resumen_aviso(rid), DESTINO, ac.huella_cuerpo(self.s.resumen_aviso(rid)))  # estado «pendiente»

    # ── fallos del servidor ───────────────────────────────────────────────
    def test_autenticacion_fallida_no_salio(self):
        rid = self.preparar()
        a = self.s.avisar(rid, DESTINO, self.transporte(fallo="auth"))
        # Credenciales: confirmado que no salió, pero no se reintenta hasta que la persona lo corrija.
        self.assertEqual((a["estado"], a["intentos"]), ("requiere_correccion", 1))
        self.assertEqual(len(ServidorSimulado.instancias), 1)
        self.assertNotIn(CLAVE, str(a))
        self.s.avisar(rid, DESTINO, self.transporte())
        self.assertEqual(len(ServidorSimulado.instancias), 1)

    def test_corte_tras_enviar_queda_en_verificar(self):
        rid = self.preparar()
        self.assertEqual(self.s.avisar(rid, DESTINO, self.transporte(fallo="corte"))["estado"], "verificar")

    def test_resultado_incierto_no_se_reintenta_y_queda_para_conciliar(self):
        for fallo in ("corte", "tiempo"):
            with self.subTest(fallo=fallo):
                self.tearDown()
                self.setUp()
                self._rid = None
                rid = self.preparar()
                a = self.s.avisar(rid, DESTINO, self.transporte(fallo=fallo))
                self.assertEqual((a["estado"], a["intentos"]), ("verificar", 1))
                self.assertEqual(sum(i.intentos_envio for i in ServidorSimulado.instancias), 1)
                # Una segunda llamada no reenvía a ciegas: sigue en «verificar».
                self.assertEqual(self.s.avisar(rid, DESTINO, self.transporte())["estado"], "verificar")
                self.assertEqual(len(ServidorSimulado.instancias), 1)

    def test_rechazo_permanente_es_fallo_confirmado_sin_reintento(self):
        rid = self.preparar()
        a = self.s.avisar(rid, DESTINO, self.transporte(fallo="rechazo_datos"))
        self.assertEqual((a["estado"], a["intentos"]), ("requiere_correccion", 1))
        self.assertEqual(sum(len(i.enviados) for i in ServidorSimulado.instancias), 0)
        self.assertEqual(a["errores"], ["EnvioRequiereCorreccion"])

    def test_rechazo_temporal_es_fallo_confirmado_y_se_reintenta(self):
        for fallo in ("rechazo_temporal", "destino_temporal"):
            with self.subTest(fallo=fallo):
                self.tearDown()
                self.setUp()
                self._rid = None
                rid = self.preparar()
                a = self.s.avisar(rid, DESTINO, self.transporte(fallo=fallo))
                self.assertEqual((a["estado"], a["intentos"]), ("fallido", 3))  # 1 inicial + 2 reintentos
                self.assertTrue(all(e == "EnvioNoRealizado" for e in a["errores"]))

    def test_la_politica_decide_antes_de_conectar(self):
        rid = self.preparar()
        self.s.d["avisos"][rid] = self.enviando(rid)
        with mock.patch.object(politica, "permitir", return_value=politica.Decision(False, "prueba")) as p:
            with self.assertRaises(ac.AvisoNoPermitido) as e:
                self.transporte()(self.s.asunto_aviso(rid), self.s.resumen_aviso(rid), DESTINO, ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        self.assertIn("política del aviso de ronda", str(e.exception))
        self.assertEqual(p.call_args.args[1], "aviso_cierre_ronda")
        self.assertEqual(set(p.call_args.kwargs["mensaje"]), politica.AVISO_CAMPOS | politica.AVISO_OPCIONALES)
        self.assertEqual(ServidorSimulado.instancias, [])

    # ── configuración desde el proveedor de secretos ──────────────────────
    def test_comprobar_no_muestra_valores(self):
        estado = ac.comprobar({"BOTOPS_MAIL_FROM": REMITENTE, "BOTOPS_MAIL_TO": DESTINO}, interruptor=APAGADO)
        self.assertEqual(estado["faltan"], list(ac.SMTP))
        self.assertTrue(estado["remitente_autorizado"] and estado["destino_autorizado"])
        self.assertFalse(estado["envio_activo"])
        self.assertNotIn(REMITENTE, str(estado))
        self.assertNotIn(DESTINO, str(estado))

    def test_sin_interruptor_no_hay_transporte_y_queda_local(self):
        rid = self.preparar()
        sin = dict(self.proveedor)
        del sin["BOTOPS_MAIL_ENVIO"]
        t = ac.transporte_configurado(self.s, sin, smtp_ssl=fabrica(), interruptor=APAGADO)
        self.assertIsNone(t)
        self.assertEqual(self.s.avisar(rid, DESTINO, t)["estado"], "no_configurado")
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_falta_variable_o_direccion_ajena(self):
        for cambio in ({"BOTOPS_MAIL_CLAVE": ""}, {"BOTOPS_MAIL_TO": "otra@ejemplo.test"},
                       {"BOTOPS_MAIL_SMTP_PUERTO": "no"}):
            self.assertIsNone(ac.transporte_configurado(self.s, {**self.proveedor, **cambio}, smtp_ssl=fabrica(), interruptor=ENCENDIDO))

    def test_configurado_completo(self):
        rid = self.preparar()
        t = ac.transporte_configurado(self.s, self.proveedor, smtp_ssl=fabrica(), interruptor=ENCENDIDO)
        self.assertEqual(self.s.avisar(rid, DESTINO, t)["estado"], "enviado")


class ConfiguracionConfirmada(CorreoBase):
    """R-20261025-01: TLS implícito verificado, nombre visible autorizado y prueba única preparada."""

    def test_tls_implicito_con_certificado_y_nombre_verificados(self):
        rid = self.preparar()
        self.s.avisar(rid, DESTINO, self.transporte())
        srv = ServidorSimulado.instancias[0]
        self.assertEqual((srv.host, srv.puerto), ("smtp.empresa.test", 465))  # el nombre con el que se valida
        self.assertEqual(srv.context.verify_mode, __import__("ssl").CERT_REQUIRED)
        self.assertTrue(srv.context.check_hostname)
        self.assertGreaterEqual(srv.context.minimum_version, __import__("ssl").TLSVersion.TLSv1_2)

    def test_contexto_que_no_verifica_no_conecta(self):
        import ssl
        relajado = ssl.create_default_context()
        relajado.check_hostname = False
        relajado.verify_mode = ssl.CERT_NONE
        with mock.patch.object(ac.ssl, "create_default_context", return_value=relajado):
            rid = self.preparar()
            a = self.s.avisar(rid, DESTINO, self.transporte())
        self.assertEqual((a["estado"], ServidorSimulado.instancias), ("requiere_correccion", []))

    def test_por_defecto_smtp_ssl_no_starttls(self):
        t = ac.TransporteSMTP(self.s, REMITENTE, DESTINO, "h", 465, "u", CLAVE)
        self.assertIs(t.smtp_ssl, smtplib.SMTP_SSL)

    def test_nombre_visible(self):
        rid = self.preparar()
        self.s.avisar(rid, DESTINO, self.transporte(nombre="TIC Digital Services"))
        (msg, de, _), = ServidorSimulado.instancias[0].enviados
        self.assertEqual(msg["From"], f"TIC Digital Services <{REMITENTE}>")
        self.assertEqual(de, REMITENTE)

    def test_nombre_visible_no_autorizado(self):
        rid = self.preparar()
        a = self.s.avisar(rid, DESTINO, self.transporte(nombre="Soporte"))
        self.assertEqual((a["estado"], ServidorSimulado.instancias), ("requiere_correccion", []))
        otro = {**self.proveedor, ac.NOMBRE_VISIBLE: "Soporte"}
        self.assertIsNone(ac.transporte_configurado(self.s, otro, smtp_ssl=fabrica(), interruptor=ENCENDIDO))
        bueno = {**self.proveedor, ac.NOMBRE_VISIBLE: "TIC Digital Services"}
        self.assertEqual(ac.transporte_configurado(self.s, bueno, smtp_ssl=fabrica(), interruptor=ENCENDIDO).nombre,
                         "TIC Digital Services")

    def test_probar_conexion_no_envia_ni_muestra_valores(self):
        r = ac.probar_conexion(self.proveedor, smtp_ssl=fabrica(), interruptor=ENCENDIDO)
        self.assertEqual(r, {"conexion_tls": True, "autenticacion": True, "error": None})
        self.assertEqual(ServidorSimulado.instancias[0].enviados, [])
        r = ac.probar_conexion(self.proveedor, smtp_ssl=fabrica("auth"), interruptor=ENCENDIDO)
        self.assertEqual(r, {"conexion_tls": True, "autenticacion": False, "error": "SMTPAuthenticationError"})
        import ssl
        r = ac.probar_conexion(self.proveedor, smtp_ssl=mock.Mock(side_effect=ssl.SSLCertVerificationError("x")),
                               interruptor=ENCENDIDO)
        self.assertEqual((r["conexion_tls"], r["error"]), (False, "SSLCertVerificationError"))
        for valor in (CLAVE, REMITENTE, DESTINO):
            self.assertNotIn(valor, str(r))
        sin = {k: v for k, v in self.proveedor.items() if k != "BOTOPS_MAIL_CLAVE"}
        self.assertEqual(ac.probar_conexion(sin, smtp_ssl=fabrica(), interruptor=ENCENDIDO)["faltan"], ["BOTOPS_MAIL_CLAVE"])

    def test_probar_conexion_exige_el_interruptor_de_la_persona(self):
        conexion = mock.Mock()
        r = ac.probar_conexion(self.proveedor, smtp_ssl=conexion, interruptor=APAGADO)
        self.assertEqual((r["conexion_tls"], r["autenticacion"]), (False, False))
        conexion.assert_not_called()

    def test_respuestas_permanentes_al_conectar_no_se_reintentan(self):
        for error in (smtplib.SMTPConnectError(554, b"no"), smtplib.SMTPHeloError(501, b"no"),
                      smtplib.SMTPAuthenticationError(535, b"no"),
                      smtplib.SMTPException("No suitable authentication method found.")):
            with self.subTest(error=type(error).__name__):
                self.tearDown()
                self.setUp()
                self._rid = None
                rid = self.preparar()
                fallo = mock.Mock(side_effect=error)
                a = self.s.avisar(rid, DESTINO, self.transporte(smtp_ssl=fallo))
                self.assertEqual((a["estado"], fallo.call_count), ("requiere_correccion", 1))

    def test_respuestas_temporales_al_conectar_si_se_reintentan(self):
        for error in (smtplib.SMTPConnectError(421, b"ocupado"), smtplib.SMTPServerDisconnected("corte")):
            with self.subTest(error=type(error).__name__):
                self.tearDown()
                self.setUp()
                self._rid = None
                rid = self.preparar()
                fallo = mock.Mock(side_effect=error)
                a = self.s.avisar(rid, DESTINO, self.transporte(smtp_ssl=fallo))
                self.assertEqual((a["estado"], fallo.call_count), ("fallido", 3))

    def test_vista_previa_no_cambia_el_estado(self):
        rid = self.preparar()
        antes = repr(self.s.d)
        v = ac.vista_previa(self.s, rid, REMITENTE, DESTINO, "TIC Digital Services")
        self.assertEqual(repr(self.s.d), antes)
        self.assertTrue(v["politica"], v["motivo"])
        self.assertEqual((v["asunto"], v["cuerpo"]), (self.s.asunto_aviso(rid), self.s.resumen_aviso(rid)))
        self.assertEqual(v["huella_cuerpo"], ac.huella_cuerpo(self.s.resumen_aviso(rid)))
        self.assertFalse(ac.vista_previa(self.s, rid, REMITENTE, "otra@ejemplo.test")["politica"])

    def test_prueba_unica(self):
        rid = self.preparar()
        huella = ac.huella_cuerpo(self.s.resumen_aviso(rid))
        with self.assertRaises(ac.ErrorSupervisor):  # cuerpo distinto del aprobado
            ac.enviar_prueba_unica(self.s, rid, "0" * 64, self.proveedor, fabrica(), ENCENDIDO)
        a = ac.enviar_prueba_unica(self.s, rid, huella, self.proveedor, fabrica(), ENCENDIDO)
        self.assertEqual((a["estado"], a["intentos"]), ("enviado", 1))
        self.assertEqual(sum(len(i.enviados) for i in ServidorSimulado.instancias), 1)
        with self.assertRaises(ac.ErrorSupervisor):  # no hay una segunda prueba
            ac.enviar_prueba_unica(self.s, rid, huella, self.proveedor, fabrica(), ENCENDIDO)

    def test_prueba_unica_es_un_solo_intento(self):
        rid = self.preparar()
        caida = mock.Mock(side_effect=ConnectionRefusedError())
        a = ac.enviar_prueba_unica(self.s, rid, ac.huella_cuerpo(self.s.resumen_aviso(rid)), self.proveedor, caida, ENCENDIDO)
        self.assertEqual((a["estado"], a["intentos"], caida.call_count), ("no_enviado", 1, 1))
        self.s.avisar(rid, DESTINO, self.transporte())  # sin decisión explícita no hay otro intento
        self.assertEqual(ServidorSimulado.instancias, [])

    def test_prueba_unica_sin_interruptor_no_envia(self):
        rid = self.preparar()
        with self.assertRaises(ac.ErrorSupervisor):
            ac.enviar_prueba_unica(self.s, rid, ac.huella_cuerpo(self.s.resumen_aviso(rid)), self.proveedor, fabrica(), APAGADO)
        self.assertEqual(ServidorSimulado.instancias, [])


class Autorizados(unittest.TestCase):
    def test_un_destino_y_un_remitente_registrados(self):
        self.assertEqual(len(politica.AVISO_DESTINOS), 1)
        self.assertEqual(len(politica.AVISO_REMITENTES), 1)
        self.assertTrue(issubclass(ac.AvisoNoPermitido, EnvioRequiereCorreccion))
        self.assertTrue(issubclass(EnvioRequiereCorreccion, EnvioNoRealizado))


if __name__ == "__main__":
    unittest.main()
