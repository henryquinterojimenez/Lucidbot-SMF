"""T-20261029-09: clasificación de errores de integración, reintentos e idempotencia.

PRUEBA LOCAL, NO UNA INTEGRACIÓN REAL: transporte simulado; el único socket es un receptor en 127.0.0.1
de puerto efímero que arranca y se detiene dentro de la prueba.
"""
import hashlib
import http.client
import http.server
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import unittest.mock
import urllib.error
import urllib.request
import ssl

import base  # noqa: F401 - añade herramientas/ a sys.path
from botops import errores_integracion as modulo
from botops.errores_integracion import (
    Clase, Decision, ErrorIntegracion, Evento, Evidencia, GarantiaClave, Operacion, Politica, RegistroClaves,
    RegistroClavesDisco, Reserva, Resultado, abandono_recomendado_s, clasificar, clave_idempotencia, decidir,
    ejecutar, interpretar_retry_after, resultado_de_excepcion, validar_solicitud_http)

GET = Operacion("GET")
POST = Operacion("POST")
# Declaración explícita (sintética) de que el receptor aplica la clave; sin ella la clave es solo local.
GARANTIA = GarantiaClave("Idempotency-Key", "documentación sintética del proveedor X, sección 4", 86400)
# Evidencia sintética de una conciliación: dónde se comprobó, quién y cuándo.
EVID = Evidencia("consulta sintética al destino de pruebas", "operador-sintetico", "2026-10-29T12:00:00")


def ev(n):
    """Evento sintético: con registro de claves, toda operación con efecto exige evento."""
    return Evento("cliente-alfa", "accion-x", str(n))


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
        con_clave = Operacion("POST", clave="k", garantia_clave=GARANTIA)
        self.assertEqual(clasificar(Resultado(estado=503), con_clave), Clase.TRANSITORIO)
        # clave que el destino NO acepta: sigue sin ser idempotente
        self.assertEqual(clasificar(Resultado(estado=503), Operacion("POST", clave="k")), Clase.INCIERTO)
        self.assertFalse(Operacion("POST", clave="k").destino_acepta_clave)   # la clave sola no basta

    def test_429_408_425_en_post_sin_garantia_son_inciertos(self):
        for e in (408, 425, 429):
            self.assertEqual(clasificar(Resultado(estado=e), POST), Clase.INCIERTO, e)
            self.assertEqual(clasificar(Resultado(estado=e), GET), Clase.TRANSITORIO, e)
            self.assertEqual(clasificar(Resultado(estado=e), Operacion("POST", clave="k", garantia_clave=GARANTIA)),
                             Clase.TRANSITORIO, e)
            self.assertEqual(clasificar(Resultado(estado=e), Operacion("POST", clave="k")), Clase.INCIERTO, e)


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
        op = Operacion("GET", excepciones_reintento={409: "bloqueo optimista: se relee la versión y se reintenta"})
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
            Operacion("GET", excepciones_reintento={409: ""})
        with self.assertRaises(ErrorIntegracion):
            Operacion("GET", excepciones_reintento={500: "no es un 4xx permanente, motivo largo"})

    def test_excepcion_no_habilita_reintento_en_no_idempotente(self):
        motivo = "bloqueo optimista: se relee la versión y se reintenta"
        for metodo in ("POST", "PUT", "PATCH", "DELETE"):
            with self.assertRaises(ErrorIntegracion, msg=metodo):               # se rechaza al declararla
                Operacion(metodo, excepciones_reintento={409: motivo})
            with self.assertRaises(ErrorIntegracion, msg=metodo):               # ni con clave local sola
                Operacion(metodo, clave="k", excepciones_reintento={409: motivo})
        # defensa en profundidad: si aun así llegara (objeto manipulado), `decidir` la ignora con aviso
        op = Operacion("POST")
        object.__setattr__(op, "excepciones_reintento", {409: motivo})
        d = decidir(Resultado(estado=409), 1, op)
        self.assertEqual(d.accion, "no_reintentar")
        self.assertIn("IGNORADA", d.motivo)
        envio = secuencia(Resultado(estado=409), Resultado(estado=201))
        self.assertEqual((ejecutar(envio, op).accion, envio.llamadas), ("no_reintentar", [1]))
        # con GarantiaClave sí se admite, y queda sujeta a la ventana de retención
        con = Operacion("POST", clave="k-e", garantia_clave=GARANTIA, excepciones_reintento={409: motivo})
        envio = secuencia(Resultado(estado=409), Resultado(estado=201))
        self.assertEqual((ejecutar(envio, con).accion, envio.llamadas), ("exito", [1, 2]))
        corta = GarantiaClave("Idempotency-Key", "documentación sintética: retención de 0,1 s", 0.1)
        corto = Operacion("POST", clave="k-e", garantia_clave=corta, excepciones_reintento={409: motivo})
        envio = secuencia(Resultado(estado=409), Resultado(estado=201))
        self.assertEqual((ejecutar(envio, corto).accion, envio.llamadas), ("verificar", [1]))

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
        # un ValueError durante el envío ya no es «solicitud inválida»: pudo ocurrir tras el efecto
        self.assertEqual(resultado_de_excepcion(ValueError("x")).error, "error_desconocido")
        self.assertEqual(resultado_de_excepcion(http.client.InvalidURL("x")).error, "error_desconocido")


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
        op = Operacion("POST", evento=Evento("cliente-alfa", "crear_pedido", "ev-77"), garantia_clave=GARANTIA)
        clave = op.clave
        inf = ejecutar(destino.enviar, op, registro)
        self.assertEqual((inf.accion, inf.intentos), ("exito", 2))  # reintentó con la MISMA clave
        self.assertEqual(destino.efectos, 1)
        self.assertEqual(list(destino.vistas), [clave])
        self.assertTrue(registro.completada(clave))

    def test_duplicado_de_evento_ya_completado_no_se_reenvia(self):
        destino, registro = Destino(), RegistroClaves()
        op = Operacion("POST", evento=Evento("cliente-alfa", "crear_pedido", "ev-78"), garantia_clave=GARANTIA)
        self.assertEqual(ejecutar(destino.enviar, op, registro).accion, "exito")
        llamadas = []
        inf = ejecutar(lambda o, i: llamadas.append(i), op, registro)
        self.assertTrue(inf.duplicado)
        self.assertEqual((inf.accion, inf.intentos, llamadas), ("exito", 0, []))
        self.assertEqual(destino.efectos, 1)

    def test_clave_que_el_destino_no_acepta_queda_por_verificar(self):
        destino, registro = Destino(acepta_clave=False), RegistroClaves()
        destino.fallos = ["timeout_tras_aplicar"]
        op = Operacion("POST", evento=ev("k1"))  # sin GarantiaClave: la clave es solo local
        k1 = op.clave
        inf = ejecutar(destino.enviar, op, registro)
        self.assertEqual(inf.accion, "verificar")
        self.assertEqual(destino.efectos, 1)
        otra = ejecutar(destino.enviar, op, registro)  # el mismo evento llega de nuevo
        self.assertEqual((otra.accion, otra.intentos), ("verificar", 0))
        self.assertEqual(destino.efectos, 1)
        registro.conciliar(k1, efecto_ocurrio=True, evidencia=EVID)
        self.assertTrue(ejecutar(destino.enviar, op, registro).duplicado)
        self.assertEqual(destino.efectos, 1)

    def test_conciliar_sin_efecto_libera_la_clave(self):
        registro = RegistroClaves()
        op = Operacion("POST", evento=ev("k2"))
        self.assertEqual(ejecutar(secuencia(TimeoutError()), op, registro).accion, "verificar")
        registro.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(ejecutar(secuencia(Resultado(estado=201)), op, registro).accion, "exito")
        with self.assertRaises(ErrorIntegracion):
            registro.conciliar("desconocida", True, EVID)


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
                         (("POST",), {"garantia_clave": GARANTIA}),                 # garantía sin clave
                         (("POST",), {"clave": "k", "garantia_clave": True}),       # la aceptación no es un booleano
                         (("POST",), {"clave": "k", "id_operacion": " "})):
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
        # una respuesta ilegible tras iniciar el envío es INCIERTA, no un error del llamador
        self.assertEqual(ejecutar(lambda o, i: "200", POST).accion, "verificar")
        for cab, fuente, ventana in (("", "fuente larga ok", 10), ("H", "corta", 10), ("H", "fuente larga ok", 0),
                                     ("H", "fuente larga ok", float("inf")), ("H", "fuente larga ok", True)):
            with self.assertRaises(ErrorIntegracion):
                GarantiaClave(cab, fuente, ventana)
        with self.assertRaises(ErrorIntegracion):
            ejecutar(None, GET)

    def test_decision_invalida(self):
        with self.assertRaises(ErrorIntegracion):
            Decision("enviar", 0.0, "x")


class _Reloj:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t

    def dormir(self, s):
        self.t += s


def efecto_y_luego_valueerror(destino):
    """Envío sintético: el destino aplica el efecto (200) y DESPUÉS falla el procesamiento de la respuesta."""
    import json

    def enviar(op, intento):
        destino.efectos += 1
        destino.claves.append((op.clave, op.id_operacion))
        json.loads("<html>no es json</html>")      # ValueError (JSONDecodeError) tras el efecto
        return Resultado(estado=200)
    return enviar


class _Efectos:
    def __init__(self):
        self.efectos, self.claves = 0, []


class ErrorTrasElEfecto(unittest.TestCase):
    """T-20261029-13: un error posterior al efecto conserva la incertidumbre; no se repite lo no idempotente."""

    def test_valueerror_tras_el_efecto_es_incierto_y_no_se_duplica(self):
        d, reg = _Efectos(), RegistroClaves()
        op = Operacion("POST", evento=ev("t1"))
        a = ejecutar(efecto_y_luego_valueerror(d), op, reg)
        self.assertEqual((a.accion, a.intentos, a.fase), ("verificar", 1, "envio"))
        self.assertEqual(a.resultado, Resultado(error="error_desconocido"))
        self.assertTrue(reg.por_verificar(op.clave))
        b = ejecutar(efecto_y_luego_valueerror(d), op, reg)          # al volver a ejecutar: no se reenvía
        self.assertEqual((b.accion, b.intentos, b.fase), ("verificar", 0, "registro"))
        self.assertEqual(d.efectos, 1)                                # antes de la corrección: 2

    def test_cualquier_excepcion_tras_el_efecto_es_incierta(self):
        for exc in (ValueError("x"), http.client.InvalidURL("x"), KeyError("k"), RuntimeError("r"),
                    UnicodeDecodeError("utf-8", b"\xff", 0, 1, "m"), ErrorIntegracion("interno")):
            envio = secuencia(exc)
            inf = ejecutar(envio, POST)
            self.assertEqual((inf.accion, envio.llamadas), ("verificar", [1]), repr(exc))

    def test_sin_registro_tampoco_se_repite_un_post(self):
        d = _Efectos()
        self.assertEqual(ejecutar(efecto_y_luego_valueerror(d), POST).accion, "verificar")
        self.assertEqual(d.efectos, 1)

    def test_valueerror_en_idempotente_se_reintenta_con_tope(self):
        d = _Efectos()
        inf = ejecutar(efecto_y_luego_valueerror(d), GET)
        self.assertEqual((inf.accion, inf.intentos, d.efectos), ("no_reintentar", 3, 3))   # GET: sin daño

    def test_fallo_del_proceso_a_mitad_deja_la_clave_pendiente(self):
        reg = RegistroClaves()
        op = Operacion("POST", evento=ev("m"))

        def dormir_roto(s):
            raise KeyboardInterrupt()
        with self.assertRaises(KeyboardInterrupt):
            ejecutar(secuencia(Resultado(error="conexion_rechazada")), op, reg, dormir=dormir_roto)
        self.assertTrue(reg.por_verificar(op.clave))                     # nunca queda libre por un fallo propio
        self.assertEqual(ejecutar(secuencia(), op, reg).intentos, 0)

    def test_solo_libera_lo_que_demuestra_que_no_hubo_efecto(self):
        reg = RegistroClaves()
        # 400 declarado por la integración como «sin efecto»: libera
        a = Operacion("POST", evento=ev("a"), rechazos_sin_efecto={400})
        self.assertEqual(ejecutar(secuencia(Resultado(estado=400)), a, reg).accion, "no_reintentar")
        self.assertFalse(reg.por_verificar(a.clave))
        # mismo 400 SIN declararlo: queda pendiente y el informe lo dice
        b = Operacion("POST", evento=ev("b"))
        inf = ejecutar(secuencia(Resultado(estado=400)), b, reg)
        self.assertEqual(inf.accion, "verificar")
        self.assertTrue(reg.por_verificar(b.clave))
        # 409, 410, 412, 429 y otros 4xx nunca liberan, aunque se intente declararlos
        for codigo in (409, 410, 412, 429, 418):
            with self.assertRaises(ErrorIntegracion):
                Operacion("POST", rechazos_sin_efecto={codigo})
        for n, codigo in enumerate((409, 410, 412, 429)):
            op = Operacion("POST", evento=ev(f"x{n}"), rechazos_sin_efecto={400, 404})
            ejecutar(secuencia(*[Resultado(estado=codigo)] * 3), op, reg)
            self.assertTrue(reg.por_verificar(op.clave), codigo)
        # conexión rechazada (previa al envío) libera sin declarar nada
        c = Operacion("POST", evento=ev("c"))
        ejecutar(secuencia(*[ConnectionRefusedError()] * 3), c, reg)
        self.assertFalse(reg.por_verificar(c.clave))
        # 5xx agotados con garantía y un incierto previo seguido de 404 declarado: quedan pendientes
        d = Operacion("POST", evento=ev("d"), garantia_clave=GARANTIA)
        ejecutar(secuencia(Resultado(estado=503), Resultado(estado=503), Resultado(estado=503)), d, reg)
        self.assertTrue(reg.por_verificar(d.clave))
        e = Operacion("POST", evento=ev("e"), garantia_clave=GARANTIA, rechazos_sin_efecto={404})
        ejecutar(secuencia(TimeoutError(), Resultado(estado=404)), e, reg)
        self.assertTrue(reg.por_verificar(e.clave))

    def test_409_tras_efecto_no_permite_duplicar_con_reintento_manual(self):
        d = _Efectos()
        reg, op = RegistroClaves(), Operacion("POST", evento=ev("409"))

        def envio(o, i):
            d.efectos += 1
            return Resultado(estado=409)               # el efecto se aplicó y luego responde 409
        self.assertEqual(ejecutar(envio, op, reg).accion, "verificar")
        self.assertEqual(ejecutar(envio, op, reg).intentos, 0)     # reintento manual inmediato: bloqueado
        self.assertEqual(d.efectos, 1)

    def test_con_registro_una_operacion_con_efecto_exige_evento(self):
        reg = RegistroClaves()
        for op in (Operacion("POST"), Operacion("POST", clave="clave-aleatoria")):
            envio = secuencia(Resultado(estado=201))
            with self.assertRaises(ErrorIntegracion):
                ejecutar(envio, op, reg)
            self.assertEqual(envio.llamadas, [])
        # sin registro no se exige (no hay nada que comparar)
        self.assertEqual(ejecutar(secuencia(Resultado(estado=201)), Operacion("POST")).accion, "exito")

    def test_carrera_entre_hilos_un_solo_envio(self):
        reg, op, efectos = RegistroClaves(), Operacion("POST", evento=ev("carrera")), []

        def lento(o, i):
            import time
            time.sleep(0.1)
            efectos.append(1)
            return Resultado(estado=201)
        hilos = [threading.Thread(target=lambda: ejecutar(lento, op, reg)) for _ in range(6)]
        for h in hilos:
            h.start()
        for h in hilos:
            h.join()
        self.assertEqual(len(efectos), 1)

    def test_metodo_seguro_con_clave_no_se_bloquea(self):
        reg = RegistroClaves()
        op = Operacion("GET", clave="k-g")
        ejecutar(secuencia(TimeoutError(), TimeoutError(), TimeoutError()), op, reg)
        self.assertFalse(reg.por_verificar("k-g"))
        self.assertEqual(ejecutar(secuencia(Resultado(estado=200)), op, reg).accion, "exito")


class CriterioUnicoDeReintento(unittest.TestCase):
    """T-20261029-15: 408, 425, 429 y 5xx no demuestran «sin efecto»: sin garantía no se reintentan solos."""

    def test_429_repetido_en_post_sin_garantia_un_solo_envio(self):
        for op in (Operacion("POST"), Operacion("POST", clave="k-429")):
            envio = secuencia(*[Resultado(estado=429, retry_after_s=2)] * 3)
            inf = ejecutar(envio, op)
            self.assertEqual((inf.accion, inf.intentos, envio.llamadas), ("verificar", 1, [1]))
        for e in (408, 425, 500, 502, 503, 504):
            envio = secuencia(*[Resultado(estado=e)] * 3)
            self.assertEqual((ejecutar(envio, POST).accion, envio.llamadas), ("verificar", [1]), e)

    def test_429_con_registro_deja_la_clave_pendiente(self):
        reg, op = RegistroClaves(), Operacion("POST", evento=ev("429"))
        envio = secuencia(Resultado(estado=429), Resultado(estado=201))
        self.assertEqual((ejecutar(envio, op, reg).accion, envio.llamadas), ("verificar", [1]))
        self.assertTrue(reg.por_verificar(op.clave))
        self.assertEqual(ejecutar(envio, op, reg).intentos, 0)

    def test_429_con_garantia_o_en_get_si_se_reintenta(self):
        envio = secuencia(Resultado(estado=429), Resultado(estado=201))
        self.assertEqual(ejecutar(envio, Operacion("POST", clave="k", garantia_clave=GARANTIA)).accion, "exito")
        envio = secuencia(Resultado(estado=429), Resultado(estado=200))
        self.assertEqual(ejecutar(envio, GET).intentos, 2)


class RegistroSinAtajos(unittest.TestCase):
    def test_no_hay_metodos_publicos_para_completar_o_liberar(self):
        for nombre in ("marcar_completada", "marcar_por_verificar", "iniciar", "liberar"):
            self.assertFalse(hasattr(RegistroClaves, nombre), nombre)

    def test_finalizar_exige_clave_en_vuelo(self):
        reg = RegistroClaves()
        with self.assertRaises(ErrorIntegracion):                     # nunca reservada
            reg.finalizar("nunca-vista", exito=True, sin_efecto=False, token="x")
        op = Operacion("POST", evento=ev("fin"))
        r = reg.reservar(op)
        self.assertEqual(r, "reservada")
        for kw in ({"exito": 1, "sin_efecto": False}, {"exito": True, "sin_efecto": True},
                   {"exito": False, "sin_efecto": "si"}):
            with self.assertRaises(ErrorIntegracion):
                reg.finalizar(op.clave, token=r.token, **kw)
        for malo in (None, "", "otro-token"):                         # sin el token exacto, nada
            with self.assertRaises(ErrorIntegracion):
                reg.finalizar(op.clave, exito=False, sin_efecto=True, token=malo)
        with self.assertRaises(TypeError):
            reg.finalizar(op.clave, exito=False, sin_efecto=True)
        reg.finalizar(op.clave, exito=True, sin_efecto=False, token=r.token)
        self.assertTrue(reg.completada(op.clave))
        with self.assertRaises(ErrorIntegracion):                     # ya completada: no se vuelve a cerrar
            reg.finalizar(op.clave, exito=False, sin_efecto=True, token=r.token)
        # en vuelo y SIN efecto demostrado: se libera; ya liberada, no se vuelve a cerrar
        libre = Operacion("POST", evento=ev("fin3"))
        rl = reg.reservar(libre)
        reg.finalizar(libre.clave, exito=False, sin_efecto=True, token=rl.token)
        self.assertFalse(reg.por_verificar(libre.clave))
        with self.assertRaises(ErrorIntegracion):
            reg.finalizar(libre.clave, exito=True, sin_efecto=False, token=rl.token)
        # incierto: queda «verificar» y finalizar YA NO puede liberarla (T-20261029-17); solo conciliar
        otra = Operacion("POST", evento=ev("fin2"))
        ro = reg.reservar(otra)
        reg.finalizar(otra.clave, exito=False, sin_efecto=False, token=ro.token)
        self.assertEqual(reg.estado(otra.clave), "verificar")
        for kw in ({"exito": False, "sin_efecto": True}, {"exito": True, "sin_efecto": False}):
            with self.assertRaises(ErrorIntegracion):
                reg.finalizar(otra.clave, token=ro.token, **kw)
        self.assertTrue(reg.por_verificar(otra.clave))

    def test_conciliar_sigue_siendo_la_via_humana(self):
        reg, op = RegistroClaves(), Operacion("POST", evento=ev("conc"))
        ejecutar(secuencia(TimeoutError()), op, reg)
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertFalse(reg.por_verificar(op.clave))


class ClaveNormalizada(unittest.TestCase):
    def test_accion_y_cliente_se_normalizan(self):
        base = clave_idempotencia("cliente-alfa", "crear", "ev-1")
        for cliente, accion in (("cliente-alfa", "crear "), (" Cliente-Alfa", "CREAR"), ("CLIENTE-ALFA ", "  Crear\t")):
            self.assertEqual(clave_idempotencia(cliente, accion, "ev-1"), base, (cliente, accion))
        self.assertNotEqual(clave_idempotencia("cliente-alfa", "crear", "EV-1"), base)    # el id no se toca
        self.assertNotEqual(clave_idempotencia("cliente-alfa", "crear2", "ev-1"), base)
        self.assertNotEqual(clave_idempotencia("cliente-beta", "crear", "ev-1"), base)

    def test_evento_equivalente_es_el_mismo_evento(self):
        a, b = Evento("Cliente-Alfa", "crear ", "ev-1"), Evento("cliente-alfa", "CREAR", "ev-1")
        self.assertEqual(a, b)
        self.assertEqual(a.clave, b.clave)
        reg = RegistroClaves()
        ejecutar(secuencia(TimeoutError()), Operacion("POST", evento=a), reg)
        envio = secuencia(Resultado(estado=201))
        self.assertEqual((ejecutar(envio, Operacion("POST", evento=b), reg).accion, envio.llamadas), ("verificar", []))


class ClaveLocalNoEsGarantia(unittest.TestCase):
    def test_post_con_clave_sin_garantia_incierto_es_verificar(self):
        d, reg = Destino(acepta_clave=True), RegistroClaves()   # el destino lo haría, pero NO está declarado
        d.fallos = ["timeout_tras_aplicar"]
        op = Operacion("POST", evento=ev("sg"))
        inf = ejecutar(d.enviar, op, reg)
        self.assertEqual((inf.accion, inf.intentos, d.efectos), ("verificar", 1, 1))
        self.assertIn("solo local", inf.motivo)

    def test_garantia_solo_si_se_declara_y_con_ventana(self):
        d, reg = Destino(acepta_clave=True), RegistroClaves()
        d.fallos = ["timeout_tras_aplicar"]
        inf = ejecutar(d.enviar, Operacion("POST", evento=ev("cg"), garantia_clave=GARANTIA), reg)
        self.assertEqual((inf.accion, inf.intentos, d.efectos), ("exito", 2, 1))

    def test_reintento_fuera_de_la_ventana_declarada_es_verificar(self):
        corta = GarantiaClave("Idempotency-Key", "documentación sintética: retención de 10 s", 10)
        reloj = _Reloj()
        p = Politica(espera_base_s=20, espera_tope_s=30)
        op = Operacion("POST", clave="k-v", garantia_clave=corta)
        envio = secuencia(TimeoutError(), Resultado(estado=200))
        inf = ejecutar(envio, op, politica=p, dormir=reloj.dormir, reloj=reloj)
        self.assertEqual((inf.accion, inf.intentos, envio.llamadas), ("verificar", 1, [1]))
        self.assertIn("ventana de retención", inf.motivo)
        # también un 503 con Retry-After fuera de la ventana (transitorio con garantía): no se reenvía
        envio = secuencia(Resultado(estado=503, retry_after_s=30), Resultado(estado=200))
        reloj = _Reloj()
        inf = ejecutar(envio, op, dormir=reloj.dormir, reloj=reloj)
        self.assertEqual((inf.accion, inf.intentos, envio.llamadas, reloj.t), ("verificar", 1, [1], 0.0))
        self.assertIn("ventana de retención", inf.motivo)
        # un rechazo previo al envío (conexión rechazada) no gasta ni consulta la ventana
        envio = secuencia(ConnectionRefusedError(), Resultado(estado=200))
        self.assertEqual(ejecutar(envio, op, politica=p, dormir=reloj.dormir, reloj=reloj).accion, "exito")
        # dentro de la ventana sí se reintenta
        envio = secuencia(TimeoutError(), Resultado(estado=200))
        self.assertEqual(ejecutar(envio, op, politica=Politica(espera_base_s=1), reloj=_Reloj()).accion, "exito")


class ReintentoManual(unittest.TestCase):
    EV = Evento("cliente-alfa", "crear_pedido", "ev-900")

    def test_ciclo_completo_misma_clave_e_id(self):
        d, reg = _Efectos(), RegistroClaves()
        op = Operacion("POST", evento=self.EV)
        clave, ident = op.clave, op.id_operacion
        self.assertEqual(clave, clave_idempotencia("cliente-alfa", "crear_pedido", "ev-900"))
        # 1. efecto y error posterior: verificar
        self.assertEqual(ejecutar(efecto_y_luego_valueerror(d), op, reg).accion, "verificar")
        # 2. no se reenvía hasta conciliar
        bloq = ejecutar(efecto_y_luego_valueerror(d), op, reg)
        self.assertEqual((bloq.accion, bloq.intentos, d.efectos), ("verificar", 0, 1))
        self.assertEqual((bloq.clave, bloq.id_operacion), (clave, ident))
        # 3. conciliar exige decir si el efecto ocurrió
        for malo in (None, "no", 0, 1, "True"):
            with self.assertRaises(ErrorIntegracion):
                reg.conciliar(clave, efecto_ocurrio=malo, evidencia=EVID)
        with self.assertRaises(TypeError):
            reg.conciliar(clave)                                      # sin indicarlo, ni siquiera se admite
        self.assertTrue(reg.por_verificar(clave))
        # 4. «no ocurrido»: el reintento manual usa la MISMA clave e id de operación
        reg.conciliar(clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertFalse(reg.por_verificar(clave))
        self.assertEqual(reg.identidad(clave), (self.EV, ident))
        d2 = _Efectos()
        ok = ejecutar(lambda o, i: (d2.claves.append((o.clave, o.id_operacion)), Resultado(estado=201))[1],
                      Operacion("POST", evento=self.EV), reg)
        self.assertEqual((ok.accion, d2.claves), ("exito", [(clave, ident)]))
        self.assertTrue(reg.completada(clave))
        # 5. ya completado: otra ejecución no duplica
        self.assertTrue(ejecutar(secuencia(), Operacion("POST", evento=self.EV), reg).duplicado)

    def test_conciliar_con_efecto_confirmado_completa_y_no_reenvia(self):
        reg = RegistroClaves()
        op = Operacion("POST", evento=self.EV)
        ejecutar(secuencia(TimeoutError()), op, reg)
        reg.conciliar(op.clave, efecto_ocurrio=True, evidencia=EVID)
        envio = secuencia()
        inf = ejecutar(envio, op, reg)
        self.assertEqual((inf.duplicado, inf.accion, envio.llamadas), (True, "exito", []))
        with self.assertRaises(ErrorIntegracion):
            reg.conciliar(op.clave, efecto_ocurrio=True, evidencia=EVID)             # ya no está pendiente

    def test_mismo_evento_con_otra_clave_se_rechaza(self):
        with self.assertRaises(ErrorIntegracion):
            Operacion("POST", clave="otra-clave", evento=self.EV)     # al construirla
        reg = RegistroClaves()
        ejecutar(secuencia(TimeoutError()), Operacion("POST", evento=self.EV), reg)
        reg.conciliar(Operacion("POST", evento=self.EV).clave, efecto_ocurrio=False, evidencia=EVID)
        envio = secuencia(Resultado(estado=201))
        # una operación con clave arbitraria pero el MISMO evento (un llamador que esquiva la validación)
        intruso = Operacion("POST", clave="clave-ajena")
        object.__setattr__(intruso, "evento", self.EV)
        with self.assertRaises(ErrorIntegracion):
            ejecutar(envio, intruso, reg)
        self.assertEqual(envio.llamadas, [])                          # no salió nada

    def test_misma_clave_con_otro_id_de_operacion_se_rechaza(self):
        reg = RegistroClaves()
        e = ev("id")
        ejecutar(secuencia(TimeoutError()), Operacion("POST", evento=e, id_operacion="op-A"), reg)
        reg.conciliar(e.clave, efecto_ocurrio=False, evidencia=EVID)
        envio = secuencia(Resultado(estado=201))
        with self.assertRaises(ErrorIntegracion):
            ejecutar(envio, Operacion("POST", evento=e, id_operacion="op-B"), reg)
        self.assertEqual(envio.llamadas, [])
        self.assertEqual(ejecutar(envio, Operacion("POST", evento=e, id_operacion="op-A"), reg).accion, "exito")

    def test_cambio_de_clave_exige_confirmacion_explicita(self):
        reg = RegistroClaves()
        op = Operacion("POST", evento=self.EV)
        ejecutar(secuencia(TimeoutError()), op, reg)
        with self.assertRaises(ErrorIntegracion):                     # pendiente: primero conciliar
            reg.autorizar_clave_nueva(self.EV, "clave-nueva", "el proveedor pidió otra clave")
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        for motivo in ("", "corto", None):
            with self.assertRaises(ErrorIntegracion):
                reg.autorizar_clave_nueva(self.EV, "clave-nueva", motivo)
        with self.assertRaises(ErrorIntegracion):
            reg.autorizar_clave_nueva(Evento("x", "y", "z"), "k", "motivo suficiente largo")
        reg.autorizar_clave_nueva(self.EV, "clave-nueva", "el proveedor pidió otra clave")
        # la clave anterior (derivada del evento) ya no es aceptable, ni una operación sin evento
        for rechazada in (Operacion("POST", evento=self.EV), Operacion("POST", clave="clave-nueva")):
            envio = secuencia(Resultado(estado=201))
            with self.assertRaises(ErrorIntegracion):
                ejecutar(envio, rechazada, reg)
            self.assertEqual(envio.llamadas, [])
        with self.assertRaises(ErrorIntegracion):                     # una clave ya usada no sirve de «nueva»
            reg.autorizar_clave_nueva(self.EV, op.clave, "volver a la anterior, motivo largo")
        # la única forma de enviar con la clave autorizada es la operación que construye el registro
        nueva = reg.operacion(self.EV, "POST")
        self.assertEqual(nueva.clave, "clave-nueva")
        self.assertEqual(ejecutar(secuencia(Resultado(estado=201)), nueva, reg).accion, "exito")
        self.assertTrue(reg.completada("clave-nueva"))

    def test_no_se_cambia_la_clave_de_un_evento_completado(self):
        reg = RegistroClaves()
        op = Operacion("POST", evento=self.EV)
        ejecutar(secuencia(Resultado(estado=201)), op, reg)
        with self.assertRaises(ErrorIntegracion):
            reg.autorizar_clave_nueva(self.EV, "otra", "motivo suficiente largo")

    def test_clave_con_garantia_en_verificar_tampoco_se_reenvia(self):
        reg = RegistroClaves()
        op = Operacion("POST", evento=self.EV, garantia_clave=GARANTIA)
        ejecutar(secuencia(*[TimeoutError()] * 3), op, reg)          # agota los intentos
        envio = secuencia(Resultado(estado=201))
        self.assertEqual((ejecutar(envio, op, reg).accion, envio.llamadas), ("verificar", []))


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
        op = Operacion("POST", clave=clave_idempotencia("cliente-alfa", "x", "ev-1"), garantia_clave=GARANTIA)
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

    def test_url_invalida_es_permanente_en_la_validacion_previa(self):
        for url in ("nada-de-url", "http://127.0.0.1:abc/x", "http://exa mple.com/", "http://", "", "ftp://x/y",
                    "http://127.0.0.1:99999/x", "http://x/\x00"):
            for op in (GET, POST):
                envio = self.enviador("", url=url)
                inf = ejecutar(envio, op, validar=lambda o, u=url: validar_solicitud_http(u, o.metodo))
                self.assertEqual((inf.accion, inf.intentos, envio.llamadas, inf.fase),
                                 ("no_reintentar", 0, [], "validacion"), url)       # no se envió nada
                self.assertEqual(clasificar(inf.resultado, op), Clase.PERMANENTE, url)
        validar_solicitud_http("https://ejemplo.invalid:8443/x?y=1", "POST")   # una válida no lanza
        with self.assertRaises(ErrorIntegracion):
            validar_solicitud_http("http://x/", "TRACE")

    def test_validacion_previa_no_toca_el_registro(self):
        reg = RegistroClaves()
        op = Operacion("POST", clave="k-v")
        inf = ejecutar(lambda o, i: Resultado(estado=201), op, reg,
                       validar=lambda o: validar_solicitud_http("nada", o.metodo))
        self.assertEqual((inf.accion, inf.intentos, reg.por_verificar("k-v"), reg.identidad("k-v")),
                         ("no_reintentar", 0, False, None))

    def test_excepcion_de_validacion_no_filtra_su_mensaje(self):
        def validar(op):
            raise RuntimeError("token=SECRETO-123")
        inf = ejecutar(secuencia(), POST, validar=validar)
        self.assertNotIn("SECRETO", inf.motivo)
        self.assertEqual(inf.fase, "validacion")

    def test_valueerror_dentro_del_envio_ya_no_es_solicitud_invalida(self):
        # sin validación previa, un ValueError de urlopen es una excepción de ENVÍO: incierta
        envio = self.enviador("", url="nada-de-url")
        inf = ejecutar(envio, POST)
        self.assertEqual((inf.accion, inf.intentos, envio.llamadas), ("verificar", 1, [1]))
        self.assertEqual(inf.resultado, Resultado(error="error_desconocido"))

    def test_traduccion_de_excepciones_de_urllib(self):
        def tr(e):
            return resultado_de_excepcion(e)
        U = urllib.error.URLError
        self.assertEqual(tr(U(ConnectionRefusedError())).error, "conexion_rechazada")
        self.assertEqual(tr(U(socket.gaierror())).error, "fallo_dns")
        self.assertEqual(tr(U(TimeoutError())).error, "timeout_tras_enviar")
        self.assertEqual(tr(U(ConnectionResetError())).error, "conexion_reiniciada")
        self.assertEqual(tr(U("otra cosa")).error, "error_desconocido")
        self.assertEqual(tr(U("unknown url type: x")).error, "error_desconocido")
        self.assertEqual(tr(U(ssl.SSLCertVerificationError())).error, "certificado_invalido")
        self.assertEqual(tr(ssl.SSLCertVerificationError()).error, "certificado_invalido")
        self.assertEqual(tr(ValueError("unknown url type")).error, "error_desconocido")
        self.assertEqual(tr(http.client.InvalidURL("x")).error, "error_desconocido")
        self.assertEqual(decidir(tr(ssl.SSLCertVerificationError()), 1, GET).accion, "no_reintentar")
        self.assertEqual(decidir(tr(ValueError()), 1, POST).accion, "verificar")
        e = urllib.error.HTTPError("http://x", 429, "m", {"Retry-After": "3"}, None)
        self.assertEqual(tr(e), Resultado(estado=429, retry_after_s=3.0))


def _rehacer_cadena(rec):
    """Prueba: recalcula la cadena de hash de un registro editado (un atacante coherente)."""
    previo = ""
    for e in rec["historial"]:
        e["previo"] = previo
        e["hash"] = hashlib.sha256(json.dumps({k: v for k, v in e.items() if k != "hash"}, ensure_ascii=False,
                                              sort_keys=True).encode("utf-8")).hexdigest()
        previo = e["hash"]


class ContratoRegistro:
    """T-20261029-17: lo que deben cumplir TODAS las variantes del registro (memoria y disco)."""

    def crear(self):
        raise NotImplementedError

    def test_finalizar_no_libera_una_clave_por_verificar(self):
        # reproducción del hallazgo: timeout -> «verificar»; liberarla a mano con finalizar daba 2 envíos
        reg, op, efectos = self.crear(), Operacion("POST", evento=ev("fv")), []

        def envio(o, i):
            efectos.append(i)
            raise TimeoutError()
        self.assertEqual(ejecutar(envio, op, reg).accion, "verificar")
        for kw in ({"exito": False, "sin_efecto": True}, {"exito": True, "sin_efecto": False},
                   {"exito": False, "sin_efecto": False}):
            with self.assertRaises(ErrorIntegracion):
                reg.finalizar(op.clave, token="token-ajeno", **kw)
        self.assertEqual(reg.estado(op.clave), "verificar")
        inf = ejecutar(envio, op, reg)
        self.assertEqual((inf.accion, inf.intentos, len(efectos)), ("verificar", 0, 1))

    def test_conciliar_exige_evidencia_completa(self):
        reg, op = self.crear(), Operacion("POST", evento=ev("ce"))
        ejecutar(secuencia(TimeoutError()), op, reg)
        for mala in (None, "", "lo vi en el panel", 5, {}, {"donde": "panel", "quien": "ana"},
                     {"donde": "panel", "quien": "ana", "cuando": "2026-10-29", "extra": "x"}):
            with self.assertRaises(ErrorIntegracion, msg=repr(mala)):
                reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=mala)
        for kw in ({"donde": "", "quien": "ana", "cuando": "2026-10-29"},
                   {"donde": "panel", "quien": "  ", "cuando": "2026-10-29"},
                   {"donde": "panel", "quien": "ana", "cuando": "ayer"},
                   {"donde": "panel", "quien": "ana", "cuando": ""}, {"donde": 1, "quien": "ana", "cuando": "x"}):
            with self.assertRaises(ErrorIntegracion, msg=str(kw)):
                Evidencia(**kw)
        with self.assertRaises(TypeError):
            reg.conciliar(op.clave, evidencia=EVID)               # sin decir si ocurrió
        self.assertEqual(reg.estado(op.clave), "verificar")       # nada cambió
        self.assertEqual(ejecutar(secuencia(Resultado(estado=201)), op, reg).intentos, 0)
        reg.conciliar(op.clave, ocurrio=False, evidencia={"donde": "panel del destino (sintético)",
                                                          "quien": "ana", "cuando": "2026-10-29T10:30:00"})
        hecho = reg.conciliaciones(op.clave)
        self.assertEqual(len(hecho), 1)
        self.assertEqual((hecho[0]["efecto_ocurrio"], hecho[0]["evidencia"]["quien"], hecho[0]["evidencia"]["cuando"]),
                         (False, "ana", "2026-10-29T10:30:00"))

    def test_conciliar_sin_efecto_permite_un_solo_reintento_con_la_misma_clave(self):
        reg, op = self.crear(), Operacion("POST", evento=ev("un-reintento"))
        ejecutar(secuencia(TimeoutError()), op, reg)
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        envio = secuencia(TimeoutError())
        self.assertEqual(ejecutar(envio, op, reg).accion, "verificar")      # el reintento (misma clave)
        self.assertEqual(envio.llamadas, [1])
        otra = secuencia(Resultado(estado=201))
        self.assertEqual((ejecutar(otra, op, reg).intentos, otra.llamadas), (0, []))   # no hay segundo gratis
        self.assertEqual(reg.identidad(op.clave), (op.evento, op.id_operacion))

    def test_conciliar_con_efecto_completa_y_exige_estar_por_verificar(self):
        reg, op = self.crear(), Operacion("POST", evento=ev("cc"))
        with self.assertRaises(ErrorIntegracion):                           # libre / nunca enviada
            reg.conciliar(op.clave, efecto_ocurrio=True, evidencia=EVID)
        r = reg.reservar(op)
        with self.assertRaises(ErrorIntegracion):                           # en vuelo y sin vencer
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        reg.finalizar(op.clave, exito=False, sin_efecto=False, token=r.token)
        reg.conciliar(op.clave, efecto_ocurrio=True, evidencia=EVID)
        self.assertTrue(reg.completada(op.clave))
        with self.assertRaises(ErrorIntegracion):
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)   # completada: no se reabre

    def test_token_unico_por_intento_otro_hilo_no_cierra_la_reserva(self):
        reg, op, efectos = self.crear(), Operacion("POST", evento=ev("hilos")), []
        dentro, seguir = threading.Event(), threading.Event()

        def lento(o, i):
            efectos.append(1)
            dentro.set()
            seguir.wait(10)
            return Resultado(estado=201)
        informes = []
        dueno = threading.Thread(target=lambda: informes.append(ejecutar(lento, op, reg)))
        dueno.start()
        self.assertTrue(dentro.wait(10))
        # otro hilo, MISMO objeto: no tiene token (pendiente) y no puede liberar la reserva en vuelo
        r2 = reg.reservar(op)
        self.assertEqual((r2, r2.token), ("pendiente", None))
        for token in (None, "", "inventado"):
            with self.assertRaises(ErrorIntegracion):
                reg.finalizar(op.clave, exito=False, sin_efecto=True, token=token)
        self.assertEqual(ejecutar(lento, op, reg).intentos, 0)
        seguir.set()
        dueno.join(10)
        self.assertEqual((informes[0].accion, len(efectos)), ("exito", 1))      # antes: 2 efectos

    def test_cada_reserva_lleva_su_propio_token(self):
        reg, op = self.crear(), Operacion("POST", evento=ev("tokens"))
        r1 = reg.reservar(op)
        self.assertIsInstance(r1, Reserva)
        reg.finalizar(op.clave, exito=False, sin_efecto=True, token=r1.token)    # libre
        r2 = reg.reservar(op)
        self.assertEqual((r2, r1.token == r2.token, len(r2.token)), ("reservada", False, 32))
        with self.assertRaises(ErrorIntegracion):                                # el token viejo ya no sirve
            reg.finalizar(op.clave, exito=True, sin_efecto=False, token=r1.token)
        self.assertEqual(reg.estado(op.clave), "en_vuelo")
        reg.finalizar(op.clave, exito=True, sin_efecto=False, token=r2.token)
        self.assertTrue(reg.completada(op.clave))

    def test_admitir_no_es_una_via_publica(self):
        reg = self.crear()
        self.assertFalse(hasattr(reg, "admitir"))
        # reservar fija la identidad pero no saca nada de «verificar»
        op = Operacion("POST", evento=ev("adm"))
        ejecutar(secuencia(TimeoutError()), op, reg)
        self.assertEqual(reg.reservar(op), "pendiente")
        self.assertEqual(reg.estado(op.clave), "verificar")

    def test_registro_con_las_mismas_garantias_de_identidad(self):
        reg, op = self.crear(), Operacion("POST", evento=ev("id1"))
        ejecutar(secuencia(TimeoutError()), op, reg)
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        with self.assertRaises(ErrorIntegracion):
            ejecutar(secuencia(Resultado(estado=201)), Operacion("POST", evento=op.evento, id_operacion="otro"), reg)
        with self.assertRaises(ErrorIntegracion):                           # evento nunca enviado
            reg.autorizar_clave_nueva(Evento("x", "y", "z"), "k-nueva", "motivo suficientemente largo")
        reg.autorizar_clave_nueva(op.evento, "k-nueva", "el proveedor pidió otra clave")
        self.assertEqual(reg.operacion(op.evento, "POST").clave, "k-nueva")


class ContratoRegistroMemoria(ContratoRegistro, unittest.TestCase):
    def crear(self):
        return RegistroClaves()


def _dir_temporal(caso):
    carpeta = tempfile.mkdtemp(prefix="botops-reg-")
    caso.addCleanup(shutil.rmtree, carpeta, True)
    return carpeta


class ContratoRegistroDisco(ContratoRegistro, unittest.TestCase):
    def crear(self):
        return RegistroClavesDisco(_dir_temporal(self), abandono_s=60)

    def test_finalizar_solo_sobre_la_reserva_de_este_registro(self):
        carpeta = _dir_temporal(self)
        a, b = RegistroClavesDisco(carpeta, abandono_s=60), RegistroClavesDisco(carpeta, abandono_s=60)
        op = Operacion("POST", evento=ev("dos"))
        ra = a.reservar(op)
        self.assertEqual(ra, "reservada")
        rb = b.reservar(op)
        self.assertEqual((rb, rb.token), ("pendiente", None))              # otro registro/proceso: no reenvía
        with self.assertRaises(ErrorIntegracion):                          # y tampoco puede cerrar la reserva ajena
            b.finalizar(op.clave, exito=False, sin_efecto=True, token=rb.token)
        self.assertEqual(b.estado(op.clave), "en_vuelo")
        a.finalizar(op.clave, exito=True, sin_efecto=False, token=ra.token)
        self.assertTrue(b.completada(op.clave))                            # el estado persiste y se comparte

    def test_estado_persiste_entre_instancias(self):
        carpeta = _dir_temporal(self)
        op = Operacion("POST", evento=ev("persiste"))
        ejecutar(secuencia(TimeoutError()), op, RegistroClavesDisco(carpeta, abandono_s=60))
        nuevo = RegistroClavesDisco(carpeta, abandono_s=60)               # «otro proceso»
        self.assertEqual(nuevo.estado(op.clave), "verificar")
        self.assertEqual(nuevo.identidad(op.clave), (op.evento, op.id_operacion))
        envio = secuencia(Resultado(estado=201))
        self.assertEqual((ejecutar(envio, op, nuevo).intentos, envio.llamadas), (0, []))
        nuevo.conciliar(op.clave, efecto_ocurrio=True, evidencia=EVID)
        self.assertTrue(RegistroClavesDisco(carpeta, abandono_s=60).completada(op.clave))
        archivos = os.listdir(carpeta)
        self.assertFalse([a for a in archivos if a.endswith(".tmp")], archivos)   # sin temporales abandonados

    def test_reserva_abandonada_pasa_a_verificar_nunca_a_libre(self):
        carpeta, t = _dir_temporal(self), [1000.0]
        reg = RegistroClavesDisco(carpeta, abandono_s=30, ahora=lambda: t[0], abandono_minimo_s=1)
        op = Operacion("POST", evento=ev("abandono"))
        r = reg.reservar(op)
        self.assertEqual(r, "reservada")
        t[0] += 29
        self.assertEqual(reg.estado(op.clave), "en_vuelo")
        t[0] += 2
        self.assertEqual(reg.estado(op.clave), "verificar")
        self.assertEqual(reg.reservar(op), "pendiente")                    # nunca disponible para reenviar
        t[0] += 10 ** 6
        self.assertEqual(reg.reservar(op), "pendiente")                    # por mucho tiempo que pase
        with self.assertRaises(ErrorIntegracion):                          # el dueño tardío no puede cerrarla
            reg.finalizar(op.clave, exito=True, sin_efecto=False, token=r.token)
        with self.assertRaises(ErrorIntegracion):
            reg.conciliar(op.clave, efecto_ocurrio=False)                  # sin evidencia, ni vencida
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(reg.reservar(op), "reservada")

    def test_ejecutar_con_reserva_vencida_informa_verificar(self):
        carpeta, t = _dir_temporal(self), [0.0]
        reg = RegistroClavesDisco(carpeta, abandono_s=5, ahora=lambda: t[0], abandono_minimo_s=1)
        op = Operacion("POST", evento=ev("tarde"))

        def lento(o, i):
            t[0] += 10                         # el envío tarda más que abandono_s
            return Resultado(estado=201)
        inf = ejecutar(lento, op, reg)
        self.assertEqual(inf.accion, "verificar")
        self.assertIn("venció", inf.motivo)
        self.assertEqual(reg.estado(op.clave), "verificar")

    def test_archivo_ilegible_cuenta_como_verificar(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("roto"))
        r = reg.reservar(op)
        reg.finalizar(op.clave, exito=False, sin_efecto=True, token=r.token)   # libre, con archivo
        ruta = [os.path.join(carpeta, f) for f in os.listdir(carpeta) if f.startswith("c-")][0]
        with open(ruta, "wb") as f:
            f.write(b"{ no es json")
        self.assertEqual(reg.estado(op.clave), "verificar")
        self.assertEqual(reg.reservar(op), "pendiente")                    # no se puede probar nada: no se envía
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(reg.reservar(op), "reservada")

    def test_declara_abandono_y_valida_parametros(self):
        carpeta = _dir_temporal(self)
        for malo in (None, 0, -1, float("nan"), float("inf"), True, "30"):
            with self.assertRaises(ErrorIntegracion, msg=repr(malo)):
                RegistroClavesDisco(carpeta, abandono_s=malo)
        with self.assertRaises(TypeError):
            RegistroClavesDisco(carpeta)

    # -- T-20261029-19 --
    def _ruta_c(self, carpeta, clave):
        return os.path.join(carpeta, "c-" + hashlib.sha256(clave.encode("utf-8")).hexdigest() + ".json")

    def _ruta_a(self, carpeta, clave):
        return os.path.join(carpeta, "a-" + hashlib.sha256(clave.encode("utf-8")).hexdigest() + ".json")

    def _editar(self, carpeta, clave, cambio, rehacer=False):
        ruta = self._ruta_c(carpeta, clave)
        with open(ruta, encoding="utf-8") as f:
            rec = json.load(f)
        cambio(rec)
        if rehacer:
            _rehacer_cadena(rec)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(rec, f)

    def _verificar_y_resolver(self, reg, op, esperado, era_completada=False):
        """Estado «verificar», no se envía, el informe lo explica y solo conciliar con evidencia lo resuelve."""
        self.assertEqual(reg.estado(op.clave), "verificar")
        envio = secuencia(Resultado(estado=201))
        inf = ejecutar(envio, op, reg)
        self.assertEqual((inf.accion, inf.intentos, envio.llamadas, inf.fase), ("verificar", 0, [], "registro"))
        self.assertIn(esperado, inf.motivo)
        with self.assertRaises(ErrorIntegracion):
            reg.conciliar(op.clave, efecto_ocurrio=False)
        if era_completada:                      # T-20261029-21: «no ocurrió» sobre algo completado exige confirmar
            with self.assertRaises(ErrorIntegracion):
                reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID,
                          confirmar_reversion="se comprobó en el panel del destino sintético")
        else:
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(reg.reservar(op), "reservada")

    def test_falta_el_archivo_de_la_clave_pero_queda_el_del_evento(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("inc-c"))
        ejecutar(secuencia(Resultado(estado=201)), op, reg)                     # completada
        for f in os.listdir(carpeta):
            if f.startswith("c-"):
                os.remove(os.path.join(carpeta, f))
        self.assertTrue(any(f.startswith("e-") for f in os.listdir(carpeta)))
        nuevo = RegistroClavesDisco(carpeta, abandono_s=60)
        self.assertEqual(nuevo.reservar(op), "pendiente")                       # antes: reenviaba
        self._verificar_y_resolver(nuevo, op, "incoherencia", era_completada=True)

    def test_falta_el_archivo_del_evento_pero_queda_el_de_la_clave(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("inc-e"))
        ejecutar(secuencia(Resultado(estado=201)), op, reg)                     # completada
        for f in os.listdir(carpeta):
            if f.startswith("e-"):
                os.remove(os.path.join(carpeta, f))
        self.assertEqual(reg.reservar(op), "pendiente")                         # antes: reenviaba
        self.assertEqual(reg.estado(op.clave), "verificar")                     # incluso una completada
        self.assertTrue(any(f.startswith("e-") for f in os.listdir(carpeta)))   # el archivo del evento se rehace
        self._verificar_y_resolver(reg, op, "incoherencia", era_completada=True)

    def test_editar_a_mano_el_estado_a_libre_cuenta_como_verificar(self):
        for nombre, cambio in (("libre", lambda r: r.update(estado="libre")),
                               ("completada", lambda r: r.update(estado="completada")),
                               ("sin historial", lambda r: r.update(historial=[])),
                               ("historial recortado", lambda r: r["historial"].pop()),
                               ("hash cambiado", lambda r: r["historial"][-1].update(hash="0" * 64)),
                               ("identidad", lambda r: r.update(id_operacion="otra")),
                               ("estado inventado", lambda r: r.update(estado="listo"))):
            carpeta = _dir_temporal(self)
            reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("edit-" + nombre))
            ejecutar(secuencia(TimeoutError()), op, reg)                         # verificar
            self._editar(carpeta, op.clave, cambio)
            self.assertEqual(reg.estado(op.clave), "verificar", nombre)
            envio = secuencia(Resultado(estado=201))
            self.assertEqual((ejecutar(envio, op, reg).intentos, envio.llamadas), (0, []), nombre)

    def test_conciliar_reconstruye_un_registro_alterado_y_archiva_el_anterior(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("recons"))
        ejecutar(secuencia(TimeoutError()), op, reg)
        self._editar(carpeta, op.clave, lambda r: r.update(estado="libre"))
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        with open(self._ruta_c(carpeta, op.clave), encoding="utf-8") as f:
            guardado = json.load(f)
        self.assertEqual(len(guardado["historiales_previos"]), 1)
        self.assertNotIn("integridad", guardado)
        self.assertEqual(reg.estado(op.clave), "libre")                          # ahora la cadena es válida
        self.assertEqual(reg.identidad(op.clave), (op.evento, op.id_operacion))
        self.assertEqual(reg.reservar(op), "reservada")

    def test_limite_honesto_reescribir_clave_y_ancla_a_la_vez_no_se_detecta(self):
        # Quien reescribe estado e historial de forma coherente (hash recalculados) Y su ancla NO se detecta: la
        # protección real es el permiso del sistema operativo / registro_servicio (§13.5, §13.7). Solo la
        # clave (sin tocar el ancla) YA se detecta (T-20261029-21).
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("coherente"))
        ejecutar(secuencia(TimeoutError()), op, reg)

        def liberar(r):
            r["estado"] = "libre"
            r["historial"][-1]["estado"] = "libre"
        self._editar(carpeta, op.clave, liberar, rehacer=True)
        self.assertEqual(reg.estado(op.clave), "verificar")                      # solo la clave: se detecta
        with open(self._ruta_c(carpeta, op.clave), encoding="utf-8") as f:
            rec = json.load(f)
        with open(self._ruta_a(carpeta, op.clave), "w", encoding="utf-8") as f:   # y ahora también el ancla
            json.dump(modulo._ancla_de(rec), f)
        self.assertEqual(reg.estado(op.clave), "libre")                          # límite honesto: no se detecta

    def test_fecha_de_reserva_no_valida_es_verificar_nunca_typeerror(self):
        for valor in ("ayer", None, True, [1], float("nan"), float("inf"), -float("inf")):
            carpeta = _dir_temporal(self)
            reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("fecha"))
            self.assertEqual(reg.reservar(op), "reservada")

            def cambiar(r, v=valor):
                r["reservada_en"] = v
                r["historial"][-1]["reservada_en"] = v
            self._editar(carpeta, op.clave, cambiar, rehacer=True)             # cadena coherente: llega a _efectivo
            self.assertEqual(reg.estado(op.clave), "verificar", repr(valor))
            self.assertEqual(reg.reservar(op), "pendiente", repr(valor))
        # sin tocar archivos: el mismo criterio sobre el registro en memoria
        for valor in ("x", None, float("nan"), float("-inf"), True):
            self.assertEqual(RegistroClaves()._efectivo({"estado": "en_vuelo", "reservada_en": valor}), "verificar")

    def test_reserva_con_fecha_futura_mas_alla_de_la_tolerancia_es_verificar(self):
        carpeta, t = _dir_temporal(self), [1000.0]
        reg = RegistroClavesDisco(carpeta, abandono_s=60, ahora=lambda: t[0])
        op = Operacion("POST", evento=ev("futuro"))
        self.assertEqual(reg.reservar(op), "reservada")
        t[0] = 1000.0 - modulo.TOLERANCIA_RELOJ_S + 1                          # dentro de la tolerancia
        self.assertEqual(reg.estado(op.clave), "en_vuelo")
        t[0] = 1000.0 - modulo.TOLERANCIA_RELOJ_S - 1                          # el reloj retrocedió demasiado
        self.assertEqual(reg.estado(op.clave), "verificar")                    # no queda en vuelo para siempre

    # -- T-20261029-21: cierre de las 5 bajas de §13.6 --
    def _bytes(self, ruta):
        with open(ruta, "rb") as f:
            return f.read()

    def _leer_json(self, ruta):
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)

    def test_21_1_historial_recortado_al_primer_eslabon_con_estado_libre_se_detecta(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("recorte"))
        efectos = secuencia(Resultado(estado=201))
        self.assertEqual(ejecutar(efectos, op, reg).accion, "exito")                  # completada

        def recortar(r):                                   # el hallazgo: primer eslabón («creada», libre) + libre
            r["historial"] = r["historial"][:1]
            r["estado"] = "libre"
        self._editar(carpeta, op.clave, recortar)          # no exige ningún hash: el primer eslabón es válido
        self.assertEqual(reg.estado(op.clave), "verificar")
        otro = secuencia(Resultado(estado=201))
        inf = ejecutar(otro, op, reg)
        self.assertEqual((inf.accion, inf.intentos, otro.llamadas), ("verificar", 0, []))   # antes: 2.º efecto
        self.assertIn("ancla", inf.motivo)
        # además de recortar, también se recalcula la cadena: el ancla sigue sin coincidir
        self._editar(carpeta, op.clave, lambda r: None, rehacer=True)
        self.assertEqual(reg.estado(op.clave), "verificar")

    def test_21_1_completada_no_vuelve_a_libre_sin_conciliar_aunque_la_cadena_sea_coherente(self):
        # ni siquiera reescribiendo clave Y ancla: la máquina de estados del historial lo impide
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("maquina"))
        ejecutar(secuencia(Resultado(estado=201)), op, reg)

        def falsa(r):
            r["historial"].append({"accion": "finalizada", "estado": "libre", "en": "2026-10-29T00:00:00+00:00",
                                   "previo": r["historial"][-1]["hash"]})
            r["estado"] = "libre"
        self._editar(carpeta, op.clave, falsa, rehacer=True)
        with open(self._ruta_a(carpeta, op.clave), "w", encoding="utf-8") as f:
            json.dump(modulo._ancla_de(self._leer_json(self._ruta_c(carpeta, op.clave))), f)
        self.assertEqual(reg.estado(op.clave), "verificar")
        self.assertIn("transición inválida", reg._leer(op.clave)["integridad"])
        for malo in ("conciliada", "reservada"):                  # tampoco con otra acción de nombre válido
            self.assertIsNotNone(modulo._motivo_transiciones([
                {"accion": "creada", "estado": "libre"}, {"accion": "finalizada", "estado": "completada"},
                {"accion": malo, "estado": "libre"}]))

    def test_21_1_ancla_borrada_o_clave_borrada_con_ancla_no_libera(self):
        for que in ("ancla", "clave"):
            carpeta = _dir_temporal(self)
            reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("ancla-" + que))
            ejecutar(secuencia(Resultado(estado=201)), op, reg)
            os.remove(self._ruta_a(carpeta, op.clave) if que == "ancla" else self._ruta_c(carpeta, op.clave))
            self.assertEqual(reg.estado(op.clave), "verificar", que)
            otro = secuencia(Resultado(estado=201))
            self.assertEqual((ejecutar(otro, op, reg).intentos, otro.llamadas), (0, []), que)
            with self.assertRaises(ErrorIntegracion):             # estuvo completada: no se reabre sin confirmar
                reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
            reg.conciliar(op.clave, efecto_ocurrio=True, evidencia=EVID)
            self.assertTrue(reg.completada(op.clave), que)
            self.assertTrue(RegistroClavesDisco(carpeta, abandono_s=60).completada(op.clave), que)

    def test_21_2_historiales_previos_se_acumulan_de_solo_anexado(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("acumula"))
        motivos = []
        for vez in range(3):
            ejecutar(secuencia(TimeoutError()), op, reg)                           # verificar (historial propio)
            self._editar(carpeta, op.clave, lambda r: r.update(estado="libre"))    # alteración a mano
            motivos.append(reg._leer(op.clave)["integridad"])
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
            previos = self._leer_json(self._ruta_c(carpeta, op.clave))["historiales_previos"]
            self.assertEqual(len(previos), vez + 1)                                # antes: siempre 1
            self.assertEqual([p["motivo"] for p in previos], motivos)             # en orden, sin perder ninguno
        primero = previos[0]["historial"]
        self.assertTrue(primero and primero[-1]["estado"] == "verificar")
        # quitar uno de los archivados a mano también se detecta (el ancla recuerda cuántos hay)
        self._editar(carpeta, op.clave, lambda r: r["historiales_previos"].pop(0))
        self.assertEqual(reg.estado(op.clave), "verificar")
        self.assertIn("ancla", reg._leer(op.clave)["integridad"])

    def test_21_2_un_archivo_ilegible_archiva_su_huella_y_no_pierde_lo_anterior(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("ilegible-acumula"))
        ejecutar(secuencia(TimeoutError()), op, reg)
        self._editar(carpeta, op.clave, lambda r: r.update(estado="libre"))
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)                # 1.ª reconstrucción
        ruta = self._ruta_c(carpeta, op.clave)
        with open(ruta, "wb") as f:
            f.write(b"{ no es json")
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)                # 2.ª: archivo ilegible
        previos = self._leer_json(ruta)["historiales_previos"]
        self.assertEqual(len(previos), 2)
        self.assertEqual(previos[1]["contenido_ilegible"]["sha256"], hashlib.sha256(b"{ no es json").hexdigest())

    def test_21_3_c_ilegible_no_se_reconstruye_en_reservar(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("ilegible-reservar"))
        r = reg.reservar(op)
        reg.finalizar(op.clave, exito=False, sin_efecto=True, token=r.token)
        ruta = self._ruta_c(carpeta, op.clave)
        with open(ruta, "wb") as f:
            f.write(b"\xff\xfe basura")
        antes = self._bytes(ruta)
        envio = secuencia(Resultado(estado=201))
        for _ in range(3):
            inf = ejecutar(envio, op, reg)
            self.assertEqual((inf.accion, inf.intentos, inf.fase), ("verificar", 0, "registro"))
            self.assertEqual(reg.reservar(op), "pendiente")
        self.assertEqual(envio.llamadas, [])
        self.assertEqual(self._bytes(ruta), antes)           # intacto: reservar no lo reconstruyó (antes sí)
        self.assertEqual(reg.estado(op.clave), "verificar")
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)   # solo conciliar lo reconstruye
        self.assertEqual(self._leer_json(ruta)["historial"][0]["accion"], "reconstruida")
        self.assertEqual(reg.reservar(op), "reservada")

    def test_21_4_conciliar_no_ocurrio_sobre_completada_exige_confirmacion_registrada(self):
        carpeta = _dir_temporal(self)
        reg, op = RegistroClavesDisco(carpeta, abandono_s=60), Operacion("POST", evento=ev("completada-false"))
        ejecutar(secuencia(Resultado(estado=201)), op, reg)
        self._editar(carpeta, op.clave, lambda r: r.update(estado="libre"))       # el historial dice «completada»
        self.assertEqual(reg.estado(op.clave), "verificar")
        with self.assertRaises(ErrorIntegracion) as cm:
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertIn("completada", str(cm.exception))
        for malo in ("", "corto", 5, "   x   "):
            with self.assertRaises(ErrorIntegracion, msg=repr(malo)):
                reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID, confirmar_reversion=malo)
        self.assertEqual(reg.estado(op.clave), "verificar")                       # nada cambió
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID,
                      confirmar_reversion="el destino no tiene el registro; se comprobó en su panel")
        hecho = reg.conciliaciones(op.clave)
        self.assertEqual(len(hecho), 1)
        self.assertIn("se comprobó en su panel", hecho[0]["reversion_confirmada"])
        self.assertEqual(reg.estado(op.clave), "libre")
        # una clave que nunca estuvo completada no necesita confirmación
        otra = Operacion("POST", evento=ev("nunca-completada"))
        ejecutar(secuencia(TimeoutError()), otra, reg)
        reg.conciliar(otra.clave, efecto_ocurrio=False, evidencia=EVID)

    def test_21_5_reloj_retrocedido_no_permite_conciliar_una_reserva_viva(self):
        carpeta, t = _dir_temporal(self), [1000.0]
        reg = RegistroClavesDisco(carpeta, abandono_s=60, ahora=lambda: t[0])
        op = Operacion("POST", evento=ev("reloj"))
        r = reg.reservar(op)
        self.assertEqual(r, "reservada")
        t[0] = 1000.0 - 100                                     # el reloj retrocede más de la tolerancia
        self.assertEqual(reg.estado(op.clave), "verificar")      # antes: ya se podía conciliar «no ocurrió»
        with self.assertRaises(ErrorIntegracion) as cm:
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertIn("futura", str(cm.exception))
        self.assertEqual(reg.reservar(op), "pendiente")
        t[0] = 1000.0 + 59                                       # alcanza al reloj, pero aún no vence abandono_s
        self.assertEqual(reg.estado(op.clave), "en_vuelo")
        with self.assertRaises(ErrorIntegracion):
            reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        t[0] = 1000.0 + 61                                       # vencida de verdad: ahora sí, con evidencia
        reg.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(reg.reservar(op), "reservada")

    def test_carpeta_demasiado_larga_error_claro(self):
        larga = os.path.join(os.path.abspath(os.sep), "a" * (modulo.LIMITE_RUTA - modulo._LARGO_NOMBRE_MAX + 5))
        with self.assertRaises(ErrorIntegracion) as cm:
            RegistroClavesDisco(larga, abandono_s=60)
        self.assertIn("MAX_PATH", str(cm.exception))
        self.assertFalse(os.path.exists(larga))                                # ni se intentó crear

    def test_abandono_minimo_y_recomendado(self):
        carpeta = _dir_temporal(self)
        for corto in (1, 10, 59.9):
            with self.assertRaises(ErrorIntegracion, msg=str(corto)):
                RegistroClavesDisco(carpeta, abandono_s=corto)
        RegistroClavesDisco(carpeta, abandono_s=60)                            # el mínimo se acepta
        RegistroClavesDisco(carpeta, abandono_s=2, abandono_minimo_s=1)        # declarado a propósito (pruebas)
        with self.assertRaises(ErrorIntegracion):
            RegistroClavesDisco(carpeta, abandono_s=60, abandono_minimo_s=0)
        # recomendado: el doble del peor caso de ejecutar, nunca menos del mínimo
        self.assertEqual(abandono_recomendado_s(Politica(max_intentos=1), 5), 60.0)
        self.assertEqual(abandono_recomendado_s(Politica(max_intentos=3), 30), 2 * (2 * 60.0 + 3 * 30))
        self.assertGreater(abandono_recomendado_s(), 60.0)
        for malo in (0, -1, float("inf"), True, None):
            with self.assertRaises(ErrorIntegracion):
                abandono_recomendado_s(Politica(), malo)

    def test_cada_escritura_hace_fsync_del_archivo_y_de_la_carpeta(self):
        carpeta = _dir_temporal(self)
        reg = RegistroClavesDisco(carpeta, abandono_s=60)
        real = os.fsync
        with unittest.mock.patch.object(os, "fsync", side_effect=real) as f, \
                unittest.mock.patch.object(RegistroClavesDisco, "_fsync_carpeta", autospec=True,
                                           side_effect=RegistroClavesDisco._fsync_carpeta) as d:
            ejecutar(secuencia(Resultado(estado=201)), Operacion("POST", evento=ev("fsync")), reg)
        self.assertGreaterEqual(f.call_count, 4)          # clave nueva, evento nuevo, reserva, cierre
        self.assertGreaterEqual(d.call_count, 4)          # tras cada creación o sustitución (en Windows no actúa)

    def test_si_se_borra_la_carpeta_se_pierde_la_memoria(self):
        # límite documentado (§13.5): sin la carpeta el registro vuelve a permitir el reenvío
        carpeta = _dir_temporal(self)
        op = Operacion("POST", evento=ev("borrada"))
        ejecutar(secuencia(TimeoutError()), op, RegistroClavesDisco(carpeta, abandono_s=60))
        shutil.rmtree(carpeta)
        self.assertEqual(RegistroClavesDisco(carpeta, abandono_s=60).reservar(op), "reservada")


_TRABAJADOR = r'''
import json, os, sys, time, http.client
raiz, carpeta, puerto, evento, modo, t0, abandono = sys.argv[1:8]
sys.path.insert(0, raiz)
from botops.errores_integracion import Evento, Operacion, RegistroClavesDisco, Resultado, ejecutar
reg = RegistroClavesDisco(carpeta, abandono_s=float(abandono), abandono_minimo_s=0.1)
op = Operacion("POST", evento=Evento("cliente-alfa", "accion-x", evento))

def post(o, intento):
    c = http.client.HTTPConnection("127.0.0.1", int(puerto), timeout=10)
    try:
        c.request("POST", "/x", body=b"{}", headers={"Idempotency-Key": o.clave})
        return Resultado(estado=c.getresponse().status)
    finally:
        c.close()

while time.time() < float(t0):
    time.sleep(0.001)
if modo == "morir":
    if reg.reservar(op) == "reservada":
        post(op, 1)
        os._exit(7)          # el proceso muere tras enviar y ANTES de cerrar la reserva
    os._exit(8)
inf = ejecutar(post, op, reg)
print(json.dumps({"accion": inf.accion, "intentos": inf.intentos, "fase": inf.fase, "duplicado": inf.duplicado}))
'''


class _Contador(http.server.BaseHTTPRequestHandler):
    """Receptor 127.0.0.1: cuenta los efectos reales (cada POST es un efecto) y recuerda la clave recibida."""
    cerrojo = threading.Lock()
    efectos = []

    def do_POST(self):
        with type(self).cerrojo:
            type(self).efectos.append(self.headers.get("Idempotency-Key"))
        time.sleep(0.25)                       # el efecto tarda: los demás procesos llegan mientras tanto
        self.send_response(201)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *a):
        pass


class CoordinacionEntreProcesos(unittest.TestCase):
    """T-20261029-17: procesos reales (subprocess) contra `RegistroClavesDisco` y un receptor local."""

    ABANDONO = 0.8

    def setUp(self):
        _Contador.efectos = []
        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Contador)
        self.srv.daemon_threads = True
        hilo = threading.Thread(target=self.srv.serve_forever, daemon=True)
        hilo.start()
        self.addCleanup(lambda: (self.srv.shutdown(), self.srv.server_close(), hilo.join(5)))
        self.puerto = self.srv.server_address[1]
        self.carpeta = _dir_temporal(self)

    def lanzar(self, n, evento, modo="enviar", espera_inicio=0.7):
        t0 = time.time() + espera_inicio
        procesos = [subprocess.Popen(
            [sys.executable, "-I", "-c", _TRABAJADOR, str(base.RAIZ / "herramientas"), self.carpeta,
             str(self.puerto), evento, modo, repr(t0), str(self.ABANDONO)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for _ in range(n)]
        salidas = []
        for p in procesos:
            try:
                out, err = p.communicate(timeout=30)
            except subprocess.TimeoutExpired:
                p.kill()
                out, err = p.communicate()
                self.fail("un proceso trabajador no terminó")
            salidas.append((p.returncode, out.strip(), err.strip()))
        return salidas

    def informes(self, salidas):
        for codigo, out, err in salidas:
            self.assertEqual((codigo, err), (0, ""), (codigo, out, err))
        return [json.loads(out) for _, out, _ in salidas]

    def registro(self):
        return RegistroClavesDisco(self.carpeta, abandono_s=self.ABANDONO, abandono_minimo_s=0.1)

    def test_ocho_procesos_el_mismo_evento_un_solo_efecto(self):
        informes = self.informes(self.lanzar(8, "carrera-8"))
        self.assertEqual(len(_Contador.efectos), 1)                       # exactamente 1 efecto
        enviaron = [i for i in informes if i["intentos"] >= 1]
        self.assertEqual((len(enviaron), enviaron[0]["accion"]), (1, "exito"))
        for i in informes:
            if i["intentos"] == 0:                                         # los demás no enviaron nada
                self.assertTrue(i["accion"] == "verificar" or i["duplicado"], i)
        clave = Evento("cliente-alfa", "accion-x", "carrera-8").clave
        self.assertEqual(_Contador.efectos, [clave])
        self.assertTrue(self.registro().completada(clave))

    def test_incoherencia_entre_archivos_con_procesos_no_reenvia(self):
        evento = "incoherente"
        clave = Evento("cliente-alfa", "accion-x", evento).clave
        self.informes(self.lanzar(1, evento, espera_inicio=0.3))
        self.assertEqual(len(_Contador.efectos), 1)
        for f in os.listdir(self.carpeta):                                   # se pierden los archivos de clave
            if f.startswith("c-"):
                os.remove(os.path.join(self.carpeta, f))
        for i in self.informes(self.lanzar(6, evento, espera_inicio=0.4)):
            self.assertEqual((i["accion"], i["intentos"]), ("verificar", 0), i)
        self.assertEqual(len(_Contador.efectos), 1)                          # antes: 2 efectos
        self.registro().conciliar(clave, efecto_ocurrio=True, evidencia=Evidencia(
            "receptor sintético de la prueba", "prueba-automatica", "2026-10-29"))
        for i in self.informes(self.lanzar(3, evento, espera_inicio=0.3)):
            self.assertTrue(i["duplicado"], i)
        self.assertEqual(len(_Contador.efectos), 1)

    def test_edicion_manual_a_libre_con_procesos_no_reenvia(self):
        evento = "editado"
        clave = Evento("cliente-alfa", "accion-x", evento).clave
        self.informes(self.lanzar(1, evento, espera_inicio=0.3))
        ruta = os.path.join(self.carpeta, "c-" + hashlib.sha256(clave.encode("utf-8")).hexdigest() + ".json")
        with open(ruta, encoding="utf-8") as f:
            rec = json.load(f)
        rec["estado"] = "libre"                                              # edición a mano
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(rec, f)
        for i in self.informes(self.lanzar(6, evento, espera_inicio=0.4)):
            self.assertEqual((i["accion"], i["intentos"]), ("verificar", 0), i)
        self.assertEqual(len(_Contador.efectos), 1)                          # antes: 2 efectos

    def test_proceso_que_muere_tras_reservar_no_se_reenvia_y_conciliar_exige_evidencia(self):
        evento = "muere"
        clave = Evento("cliente-alfa", "accion-x", evento).clave
        codigos = [c for c, _, _ in self.lanzar(1, evento, modo="morir", espera_inicio=0.3)]
        self.assertEqual(codigos, [7])                                     # murió tras enviar, sin cerrar
        self.assertEqual(len(_Contador.efectos), 1)
        reg = self.registro()
        self.assertIn(reg.estado(clave), ("en_vuelo", "verificar"))
        # ola A: mientras la reserva está en vuelo (o recién abandonada): ningún proceso reenvía
        for i in self.informes(self.lanzar(4, evento, espera_inicio=0.3)):
            self.assertEqual((i["accion"], i["intentos"]), ("verificar", 0), i)
        # la reserva abandonada pasa a «verificar» por sí sola, nunca a libre
        limite = time.time() + 5
        while reg.estado(clave) != "verificar" and time.time() < limite:
            time.sleep(0.05)
        self.assertEqual(reg.estado(clave), "verificar")
        for i in self.informes(self.lanzar(4, evento, espera_inicio=0.3)):    # ola B: ya vencida
            self.assertEqual((i["accion"], i["intentos"]), ("verificar", 0), i)
        self.assertEqual(len(_Contador.efectos), 1)                        # sigue habiendo un solo efecto
        # conciliar sin evidencia: se rechaza y nada cambia
        for mala in (None, "", "ya lo revisé"):
            with self.assertRaises(ErrorIntegracion):
                reg.conciliar(clave, efecto_ocurrio=False, evidencia=mala)
        self.assertEqual(reg.estado(clave), "verificar")
        # con ocurrio=False y evidencia: UN reintento con la MISMA clave, aunque lo intenten 4 procesos a la vez
        reg.conciliar(clave, ocurrio=False, evidencia=Evidencia("receptor sintético de la prueba",
                                                                "prueba-automatica", "2026-10-29T12:00:00"))
        informes = self.informes(self.lanzar(4, evento, espera_inicio=0.3))
        self.assertEqual(len(_Contador.efectos), 2)                       # el efecto 1 y UN reintento
        self.assertEqual(_Contador.efectos, [clave, clave])               # misma clave
        self.assertEqual(sorted(i["intentos"] for i in informes), [0, 0, 0, 1])
        self.assertTrue(reg.completada(clave))


if __name__ == "__main__":
    unittest.main()
