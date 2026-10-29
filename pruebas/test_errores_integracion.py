"""T-20261029-09: clasificación de errores de integración, reintentos e idempotencia.

PRUEBA LOCAL, NO UNA INTEGRACIÓN REAL: transporte simulado; el único socket es un receptor en 127.0.0.1
de puerto efímero que arranca y se detiene dentro de la prueba.
"""
import http.client
import http.server
import socket
import threading
import unittest
import urllib.error
import urllib.request
import ssl

import base  # noqa: F401 - añade herramientas/ a sys.path
from botops.errores_integracion import (
    Clase, Decision, ErrorIntegracion, Operacion, Politica, RegistroClaves, Resultado, clasificar,
    clave_idempotencia, decidir, ejecutar, interpretar_retry_after, resultado_de_excepcion)

GET = Operacion("GET")
POST = Operacion("POST")


def secuencia(*resultados):
    """Envío simulado: devuelve (o lanza) lo indicado en orden y cuenta las llamadas."""
    cola = list(resultados)
    llamadas = []

    def enviar(op, intento):
        llamadas.append(intento)
        r = cola.pop(0)
        if isinstance(r, BaseException):
            raise r
        return r
    enviar.llamadas = llamadas
    return enviar


class Destino:
    """Destino simulado con deduplicación por clave: cuenta los efectos reales."""

    def __init__(self, acepta_clave=True):
        self.efectos, self.vistas, self.acepta_clave = 0, {}, acepta_clave
        self.fallos = []   # qué hacer ANTES de aplicar; "timeout_tras_aplicar" aplica y luego corta

    def enviar(self, op, intento):
        modo = self.fallos.pop(0) if self.fallos else None
        if self.acepta_clave and op.clave in self.vistas:
            return Resultado(estado=200)
        self.efectos += 1
        if op.clave:
            self.vistas[op.clave] = True
        if modo == "timeout_tras_aplicar":
            raise TimeoutError()
        return Resultado(estado=201)


class Clasificacion(unittest.TestCase):
    def test_tabla(self):
        for e in (408, 425, 429, 500, 502, 503, 504):
            self.assertEqual(clasificar(Resultado(estado=e), GET), Clase.TRANSITORIO, e)
        for e in (400, 401, 403, 404, 405, 409, 410, 413, 415, 422, 418, 451):
            self.assertEqual(clasificar(Resultado(estado=e), GET), Clase.PERMANENTE, e)
        for e in ("conexion_rechazada", "fallo_dns"):
            self.assertEqual(clasificar(Resultado(error=e), POST), Clase.TRANSITORIO)
        for e in ("timeout_tras_enviar", "corte_en_respuesta", "conexion_reiniciada"):
            self.assertEqual(clasificar(Resultado(error=e), GET), Clase.INCIERTO)
        self.assertEqual(clasificar(Resultado(estado=200), POST), Clase.EXITO)
        self.assertEqual(clasificar(Resultado(estado=501), GET), Clase.INCIERTO)

    def test_5xx_en_no_idempotente_es_incierto(self):
        for e in (500, 502, 503, 504):
            self.assertEqual(clasificar(Resultado(estado=e), POST), Clase.INCIERTO)
        con_clave = Operacion("POST", clave="k", destino_acepta_clave=True)
        self.assertEqual(clasificar(Resultado(estado=503), con_clave), Clase.TRANSITORIO)
        # clave que el destino NO acepta: sigue sin ser idempotente
        self.assertEqual(clasificar(Resultado(estado=503), Operacion("POST", clave="k")), Clase.INCIERTO)

    def test_429_en_post_sigue_siendo_transitorio(self):
        self.assertEqual(clasificar(Resultado(estado=429), POST), Clase.TRANSITORIO)


class Decisiones(unittest.TestCase):
    def test_exito(self):
        self.assertEqual(decidir(Resultado(estado=204), 1, POST).accion, "exito")
        inf = ejecutar(secuencia(Resultado(estado=200)), GET)
        self.assertEqual((inf.accion, inf.intentos), ("exito", 1))

    def test_503_dos_veces_y_exito(self):
        envio = secuencia(Resultado(estado=503), Resultado(estado=503), Resultado(estado=200))
        dormidas = []
        inf = ejecutar(envio, GET, dormir=dormidas.append)
        self.assertEqual((inf.accion, inf.intentos), ("exito", 3))
        self.assertEqual(dormidas, [0.5, 1.0])  # espera exponencial

    def test_404_sin_reintentos(self):
        envio = secuencia(Resultado(estado=404))
        inf = ejecutar(envio, GET)
        self.assertEqual((inf.accion, inf.intentos), ("no_reintentar", 1))
        self.assertEqual(envio.llamadas, [1])
        self.assertEqual(inf.esperas_s, [])

    def test_excepcion_documentada(self):
        op = Operacion("PUT", excepciones_reintento={409: "bloqueo optimista: se relee la versión y se reintenta"})
        d = decidir(Resultado(estado=409), 1, op)
        self.assertEqual(d.accion, "reintentar")
        self.assertIn("excepción documentada", d.motivo)
        self.assertEqual(decidir(Resultado(estado=409), 1, GET).accion, "no_reintentar")  # sin declararla
        self.assertEqual(decidir(Resultado(estado=404), 1, op).accion, "no_reintentar")   # otro código
        self.assertEqual(decidir(Resultado(estado=409), 3, op).accion, "no_reintentar")   # con tope
        envio = secuencia(Resultado(estado=409), Resultado(estado=200))
        self.assertEqual(ejecutar(envio, op).accion, "exito")

    def test_excepcion_exige_motivo_y_4xx(self):
        with self.assertRaises(ErrorIntegracion):
            Operacion("PUT", excepciones_reintento={409: ""})
        with self.assertRaises(ErrorIntegracion):
            Operacion("PUT", excepciones_reintento={500: "no es un 4xx permanente, motivo largo"})

    def test_retry_after_respetado_y_acotado(self):
        d = decidir(Resultado(estado=429, retry_after_s=7), 1, GET)
        self.assertEqual((d.accion, d.espera_s), ("reintentar", 7.0))
        enorme = decidir(Resultado(estado=429, retry_after_s=10 ** 9), 1, GET)
        # por encima del tope no se adelanta el reintento: lo decide quien orquesta
        self.assertEqual((enorme.accion, enorme.espera_s), ("no_reintentar", 10.0 ** 9))
        self.assertIn("quien orquesta", enorme.motivo)
        justo = decidir(Resultado(estado=429, retry_after_s=60), 1, GET)
        self.assertEqual((justo.accion, justo.espera_s), ("reintentar", 60.0))
        envio = secuencia(Resultado(estado=429, retry_after_s=10 ** 9))
        inf = ejecutar(envio, GET)
        self.assertEqual((inf.accion, inf.intentos, envio.llamadas), ("no_reintentar", 1, [1]))
        corto = decidir(Resultado(estado=429, retry_after_s=0.01), 2, GET)
        self.assertEqual(corto.espera_s, 1.0)    # no baja de la espera exponencial
        p = Politica(retry_after_tope_s=5)
        d5 = decidir(Resultado(estado=503, retry_after_s=999), 1, GET, p)
        self.assertEqual((d5.accion, d5.espera_s), ("no_reintentar", 999.0))

    def test_espera_exponencial_con_tope(self):
        p = Politica(max_intentos=10, espera_base_s=1, espera_tope_s=4)
        esperas = [decidir(Resultado(estado=503), n, GET, p).espera_s for n in range(1, 6)]
        self.assertEqual(esperas, [1.0, 2.0, 4.0, 4.0, 4.0])

    def test_interpretar_retry_after(self):
        self.assertEqual(interpretar_retry_after("30"), 30.0)
        self.assertEqual(interpretar_retry_after("-5"), 0.0)
        for malo in (None, "", "mañana", "nan", "inf", True):
            self.assertIsNone(interpretar_retry_after(malo))
        from datetime import datetime, timezone
        ahora = datetime(2026, 10, 29, 12, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(interpretar_retry_after("Thu, 29 Oct 2026 12:00:20 GMT", ahora), 20.0)

    def test_timeout_en_post_sin_clave_es_verificar(self):
        envio = secuencia(TimeoutError())
        inf = ejecutar(envio, POST)
        self.assertEqual((inf.accion, inf.intentos), ("verificar", 1))
        self.assertEqual(envio.llamadas, [1])  # no se repitió a ciegas
        self.assertEqual(decidir(Resultado(estado=502), 1, POST).accion, "verificar")
        self.assertEqual(decidir(Resultado(error="corte_en_respuesta"), 1, POST).accion, "verificar")

    def test_timeout_en_get_reintenta(self):
        envio = secuencia(TimeoutError(), Resultado(estado=200))
        inf = ejecutar(envio, GET)
        self.assertEqual((inf.accion, inf.intentos), ("exito", 2))

    def test_conexion_rechazada_y_dns_reintentan_incluso_en_post(self):
        envio = secuencia(ConnectionRefusedError(), socket.gaierror(), Resultado(estado=201))
        inf = ejecutar(envio, POST)
        self.assertEqual((inf.accion, inf.intentos), ("exito", 3))

    def test_reinicio_de_conexion_es_incierto(self):
        envio = secuencia(ConnectionResetError())
        inf = ejecutar(envio, POST)
        self.assertEqual((inf.accion, inf.intentos, envio.llamadas), ("verificar", 1, [1]))
        envio = secuencia(http.client.RemoteDisconnected("sin respuesta"), Resultado(estado=200))
        self.assertEqual(ejecutar(envio, GET).intentos, 2)  # idempotente: sí se reintenta

    def test_limite_de_intentos(self):
        envio = secuencia(*[Resultado(estado=503)] * 5)
        inf = ejecutar(envio, GET)
        self.assertEqual((inf.accion, inf.intentos), ("no_reintentar", 3))
        self.assertEqual(len(envio.llamadas), 3)
        self.assertIn("límite", inf.motivo)
        p = Politica(max_intentos=1)
        self.assertEqual(ejecutar(secuencia(Resultado(estado=503)), GET, politica=p).intentos, 1)

    def test_incierto_idempotente_tambien_tiene_limite(self):
        envio = secuencia(*[TimeoutError()] * 5)
        inf = ejecutar(envio, GET)
        self.assertEqual((inf.accion, inf.intentos), ("no_reintentar", 3))

    def test_traduccion_de_excepciones(self):
        self.assertEqual(resultado_de_excepcion(ConnectionRefusedError()).error, "conexion_rechazada")
        self.assertEqual(resultado_de_excepcion(ConnectionResetError()).error, "conexion_reiniciada")
        self.assertEqual(resultado_de_excepcion(http.client.RemoteDisconnected()).error, "conexion_reiniciada")
        self.assertEqual(resultado_de_excepcion(socket.gaierror()).error, "fallo_dns")
        self.assertEqual(resultado_de_excepcion(TimeoutError()).error, "timeout_tras_enviar")
        self.assertEqual(resultado_de_excepcion(BrokenPipeError()).error, "corte_en_respuesta")
        self.assertEqual(resultado_de_excepcion(RuntimeError("x")).error, "error_desconocido")


class Idempotencia(unittest.TestCase):
    def test_clave_determinista(self):
        a = clave_idempotencia("mi-futuro", "avisar", "ev-1")
        self.assertEqual(a, clave_idempotencia("mi-futuro", "avisar", "ev-1"))
        self.assertNotEqual(a, clave_idempotencia("otro", "avisar", "ev-1"))
        self.assertNotEqual(a, clave_idempotencia("mi-futuro", "avisar", "ev-2"))
        self.assertNotEqual(clave_idempotencia("a", "bc", "d"), clave_idempotencia("ab", "c", "d"))
        self.assertEqual(len(a), 64)
        self.assertNotIn("ev-1", a)

    def test_post_con_clave_repetida_tras_incierto_un_solo_efecto(self):
        destino, registro = Destino(acepta_clave=True), RegistroClaves()
        destino.fallos = ["timeout_tras_aplicar"]
        clave = clave_idempotencia("cliente-alfa", "crear_pedido", "ev-77")
        op = Operacion("POST", clave=clave, destino_acepta_clave=True)
        inf = ejecutar(destino.enviar, op, registro)
        self.assertEqual((inf.accion, inf.intentos), ("exito", 2))  # reintentó con la MISMA clave
        self.assertEqual(destino.efectos, 1)
        self.assertEqual(list(destino.vistas), [clave])
        self.assertTrue(registro.completada(clave))

    def test_duplicado_de_evento_ya_completado_no_se_reenvia(self):
        destino, registro = Destino(), RegistroClaves()
        clave = clave_idempotencia("cliente-alfa", "crear_pedido", "ev-78")
        op = Operacion("POST", clave=clave, destino_acepta_clave=True)
        self.assertEqual(ejecutar(destino.enviar, op, registro).accion, "exito")
        llamadas = []
        inf = ejecutar(lambda o, i: llamadas.append(i), op, registro)
        self.assertTrue(inf.duplicado)
        self.assertEqual((inf.accion, inf.intentos, llamadas), ("exito", 0, []))
        self.assertEqual(destino.efectos, 1)

    def test_clave_que_el_destino_no_acepta_queda_por_verificar(self):
        destino, registro = Destino(acepta_clave=False), RegistroClaves()
        destino.fallos = ["timeout_tras_aplicar"]
        op = Operacion("POST", clave="k-1")  # no declarada como aceptada
        inf = ejecutar(destino.enviar, op, registro)
        self.assertEqual(inf.accion, "verificar")
        self.assertEqual(destino.efectos, 1)
        otra = ejecutar(destino.enviar, op, registro)  # el mismo evento llega de nuevo
        self.assertEqual((otra.accion, otra.intentos), ("verificar", 0))
        self.assertEqual(destino.efectos, 1)
        registro.conciliar("k-1", efecto_ocurrio=True)
        self.assertTrue(ejecutar(destino.enviar, op, registro).duplicado)
        self.assertEqual(destino.efectos, 1)

    def test_conciliar_sin_efecto_libera_la_clave(self):
        registro = RegistroClaves()
        op = Operacion("POST", clave="k-2")
        self.assertEqual(ejecutar(secuencia(TimeoutError()), op, registro).accion, "verificar")
        registro.conciliar("k-2", efecto_ocurrio=False)
        self.assertEqual(ejecutar(secuencia(Resultado(estado=201)), op, registro).accion, "exito")
        with self.assertRaises(ErrorIntegracion):
            registro.conciliar("desconocida", True)


class EntradasInvalidas(unittest.TestCase):
    def test_resultado(self):
        for kw in ({}, {"estado": 200, "error": "conexion_rechazada"}, {"estado": 99}, {"estado": 600},
                   {"estado": "404"}, {"estado": True}, {"error": "otro"},
                   {"estado": 429, "retry_after_s": -1}, {"estado": 429, "retry_after_s": float("nan")},
                   {"estado": 429, "retry_after_s": "5"}):
            with self.assertRaises(ErrorIntegracion, msg=str(kw)):
                Resultado(**kw)

    def test_operacion(self):
        for args, kw in ((("TRACE",), {}), ((5,), {}), (("POST",), {"clave": " "}),
                         (("POST",), {"destino_acepta_clave": True})):
            with self.assertRaises(ErrorIntegracion):
                Operacion(*args, **kw)

    def test_intento_y_politica(self):
        for n in (0, -1, 1.5, "1", True, None):
            with self.assertRaises(ErrorIntegracion):
                decidir(Resultado(estado=503), n, GET)
        for kw in ({"max_intentos": 0}, {"espera_base_s": -1}, {"espera_tope_s": float("inf")},
                   {"retry_after_tope_s": float("nan")}):
            with self.assertRaises(ErrorIntegracion):
                Politica(**kw)
        with self.assertRaises(ErrorIntegracion):
            clasificar("503", GET)

    def test_claves_y_ejecutor(self):
        for args in (("", "a", "b"), ("a", " ", "b"), ("a", "b", None), (1, "b", "c")):
            with self.assertRaises(ErrorIntegracion):
                clave_idempotencia(*args)
        with self.assertRaises(ErrorIntegracion):
            ejecutar(lambda o, i: "200", GET)
        with self.assertRaises(ErrorIntegracion):
            ejecutar(None, GET)

    def test_decision_invalida(self):
        with self.assertRaises(ErrorIntegracion):
            Decision("enviar", 0.0, "x")


class _Receptor(http.server.BaseHTTPRequestHandler):
    llamadas = 0

    def do_GET(self):
        type(self).llamadas += 1
        if type(self).llamadas < 3:
            self.send_response(503)
            self.send_header("Retry-After", "0")
        else:
            self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *a):
        pass


class ReceptorLocal(unittest.TestCase):
    """Una sola prueba con socket real, solo 127.0.0.1 y puerto efímero; se detiene al terminar."""

    def test_503_503_200_contra_receptor_local(self):
        _Receptor.llamadas = 0
        srv = http.server.HTTPServer(("127.0.0.1", 0), _Receptor)
        hilo = threading.Thread(target=srv.serve_forever, daemon=True)
        hilo.start()
        self.addCleanup(lambda: (srv.shutdown(), srv.server_close(), hilo.join(5)))
        puerto = srv.server_address[1]

        def enviar(op, intento):
            c = http.client.HTTPConnection("127.0.0.1", puerto, timeout=5)
            try:
                c.request(op.metodo, "/x")
                r = c.getresponse()
                return Resultado(estado=r.status, retry_after_s=interpretar_retry_after(r.getheader("Retry-After")))
            finally:
                c.close()
        inf = ejecutar(enviar, GET, dormir=lambda s: None)
        self.assertEqual((inf.accion, inf.intentos, _Receptor.llamadas), ("exito", 3, 3))


class _CierraSinResponder(http.server.BaseHTTPRequestHandler):
    """Aplica el efecto y cierra la conexión sin responder (como un servidor que cae tras procesar)."""
    efectos = 0
    claves = set()

    def do_POST(self):
        clave = self.headers.get("Idempotency-Key")
        if clave is None or clave not in type(self).claves:
            type(self).efectos += 1
            if clave:
                type(self).claves.add(clave)
            self.close_connection = True      # sin respuesta: el cliente verá RemoteDisconnected
            return
        self.send_response(200)               # clave ya vista: responde sin repetir el efecto
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *a):
        pass


class CierreSinRespuesta(unittest.TestCase):
    def setUp(self):
        _CierraSinResponder.efectos, _CierraSinResponder.claves = 0, set()
        self.srv = http.server.HTTPServer(("127.0.0.1", 0), _CierraSinResponder)
        self.hilo = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.hilo.start()
        self.addCleanup(lambda: (self.srv.shutdown(), self.srv.server_close(), self.hilo.join(5)))
        self.puerto = self.srv.server_address[1]

    def enviar(self, op, intento):
        c = http.client.HTTPConnection("127.0.0.1", self.puerto, timeout=5)
        try:
            cab = {"Idempotency-Key": op.clave} if op.clave else {}
            c.request(op.metodo, "/x", body=b"", headers=cab)
            return Resultado(estado=c.getresponse().status)
        finally:
            c.close()

    def test_post_sin_clave_efecto_aplicado_y_corte_es_verificar(self):
        inf = ejecutar(self.enviar, POST)
        self.assertEqual((inf.accion, inf.intentos), ("verificar", 1))
        self.assertEqual(_CierraSinResponder.efectos, 1)   # no se repitió: un solo efecto

    def test_post_con_clave_aceptada_reintenta_sin_duplicar(self):
        op = Operacion("POST", clave=clave_idempotencia("cliente-alfa", "x", "ev-1"), destino_acepta_clave=True)
        inf = ejecutar(self.enviar, op)
        self.assertEqual((inf.accion, inf.intentos), ("exito", 2))
        self.assertEqual(_CierraSinResponder.efectos, 1)


class _Respuestas(http.server.BaseHTTPRequestHandler):
    """404 en GET, 400 en POST, 503 con Retry-After en /ra (solo la primera vez) y /ra-enorme."""
    cuentas = {}

    def _responder(self):
        ruta = self.path
        n = type(self).cuentas[ruta] = type(self).cuentas.get(ruta, 0) + 1
        if ruta == "/ra":
            codigo, cab = (503, "7") if n == 1 else (200, None)
        elif ruta == "/ra-enorme":
            codigo, cab = 503, "999999"
        else:
            codigo, cab = (400 if self.command == "POST" else 404), None
        self.send_response(codigo)
        if cab:
            self.send_header("Retry-After", cab)
        self.send_header("Content-Length", "0")
        self.end_headers()

    do_GET = do_POST = _responder

    def log_message(self, *a):
        pass


class ConUrlopen(unittest.TestCase):
    """Cliente estándar urllib contra un receptor en 127.0.0.1 de puerto efímero."""

    def setUp(self):
        _Respuestas.cuentas = {}
        self.srv = http.server.HTTPServer(("127.0.0.1", 0), _Respuestas)
        self.hilo = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.hilo.start()
        self.addCleanup(lambda: (self.srv.shutdown(), self.srv.server_close(), self.hilo.join(5)))
        self.base = f"http://127.0.0.1:{self.srv.server_address[1]}"

    def enviador(self, ruta, url=None):
        llamadas = []

        def enviar(op, intento):
            llamadas.append(intento)
            req = urllib.request.Request(url or self.base + ruta, method=op.metodo,
                                         data=b"" if op.metodo == "POST" else None)
            with urllib.request.urlopen(req, timeout=5) as r:   # HTTPError y URLError salen tal cual
                return Resultado(estado=r.status)
        enviar.llamadas = llamadas
        return enviar

    def test_404_en_get_una_sola_solicitud(self):
        inf = ejecutar(self.enviador("/no-existe"), GET)
        self.assertEqual((inf.accion, inf.intentos), ("no_reintentar", 1))
        self.assertEqual(_Respuestas.cuentas["/no-existe"], 1)
        self.assertEqual(inf.resultado.estado, 404)

    def test_400_en_post_no_es_verificar(self):
        inf = ejecutar(self.enviador("/crear"), POST)
        self.assertEqual((inf.accion, inf.intentos), ("no_reintentar", 1))
        self.assertEqual(_Respuestas.cuentas["/crear"], 1)
        self.assertEqual(inf.resultado.estado, 400)

    def test_503_con_retry_after_en_httperror(self):
        esperas = []
        inf = ejecutar(self.enviador("/ra"), GET, dormir=esperas.append)
        self.assertEqual((inf.accion, inf.intentos, esperas), ("exito", 2, [7.0]))
        self.assertEqual(_Respuestas.cuentas["/ra"], 2)

    def test_503_con_retry_after_enorme_no_se_adelanta(self):
        inf = ejecutar(self.enviador("/ra-enorme"), GET)
        self.assertEqual((inf.accion, inf.intentos), ("no_reintentar", 1))
        self.assertEqual(inf.decisiones[0].espera_s, 999999.0)

    def test_puerto_cerrado_es_transitorio(self):
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        puerto = s.getsockname()[1]
        s.close()
        envio = self.enviador("", url=f"http://127.0.0.1:{puerto}/x")
        inf = ejecutar(envio, POST, politica=Politica(max_intentos=2))
        self.assertEqual(inf.resultado, Resultado(error="conexion_rechazada"))
        self.assertEqual(clasificar(inf.resultado, POST), Clase.TRANSITORIO)
        self.assertEqual(envio.llamadas, [1, 2])  # transitorio seguro: reintenta incluso un POST sin clave

    def test_url_invalida_es_permanente(self):
        for url in ("nada-de-url", "http://127.0.0.1:abc/x", "http://exa mple.com/", "http://"):
            envio = self.enviador("", url=url)
            inf = ejecutar(envio, GET)
            self.assertEqual((inf.accion, envio.llamadas), ("no_reintentar", [1]), url)
            self.assertEqual(clasificar(inf.resultado, GET), Clase.PERMANENTE, url)

    def test_traduccion_de_excepciones_de_urllib(self):
        def tr(e):
            return resultado_de_excepcion(e)
        U = urllib.error.URLError
        self.assertEqual(tr(U(ConnectionRefusedError())).error, "conexion_rechazada")
        self.assertEqual(tr(U(socket.gaierror())).error, "fallo_dns")
        self.assertEqual(tr(U(TimeoutError())).error, "timeout_tras_enviar")
        self.assertEqual(tr(U(ConnectionResetError())).error, "conexion_reiniciada")
        self.assertEqual(tr(U("otra cosa")).error, "error_desconocido")
        self.assertEqual(tr(U(ssl.SSLCertVerificationError())).error, "certificado_invalido")
        self.assertEqual(tr(ssl.SSLCertVerificationError()).error, "certificado_invalido")
        self.assertEqual(tr(ValueError("unknown url type")).error, "solicitud_invalida")
        self.assertEqual(tr(http.client.InvalidURL("x")).error, "solicitud_invalida")
        for r in (tr(ssl.SSLCertVerificationError()), tr(ValueError())):
            self.assertEqual(decidir(r, 1, GET).accion, "no_reintentar")
        e = urllib.error.HTTPError("http://x", 429, "m", {"Retry-After": "3"}, None)
        self.assertEqual(tr(e), Resultado(estado=429, retry_after_s=3.0))


if __name__ == "__main__":
    unittest.main()
