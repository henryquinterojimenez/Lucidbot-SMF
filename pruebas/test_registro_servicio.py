"""Pruebas de registro_servicio (T-20261029-21): el registro de claves detrás de un servicio local.

Todo en 127.0.0.1 y con datos sintéticos. El servicio corre en un PROCESO APARTE (subprocess) y se cierra por su
PID; los clientes son procesos reales. No se prueba la separación de usuarios de Windows (ver docs §13.7).
"""
import hashlib
import http.server
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest

import base  # noqa: F401 - añade herramientas/ a sys.path
from botops import registro_servicio as rs
from botops.errores_integracion import (ErrorIntegracion, Evento, Evidencia, GarantiaClave, Operacion, Resultado,
                                        ejecutar)
from botops.registro_servicio import RegistroClavesRemoto, ServicioRegistro

HERRAMIENTAS = str(base.RAIZ / "herramientas")
EVID = Evidencia("consulta sintética al destino de pruebas", "operador-sintetico", "2026-10-29T12:00:00")
_LANZADOR = ("import sys; sys.path.insert(0, sys.argv[1]); from botops.registro_servicio import main; "
             "sys.exit(main(sys.argv[2:]))")


def ev(n):
    return Evento("cliente-alfa", "accion-x", str(n))


class _Servicio:
    """El servicio en un proceso aparte. `matar()` lo termina por su PID (solo el que lanzó esta prueba)."""

    def __init__(self, carpeta, puerto=0):
        self.carpeta = carpeta
        self.proc = subprocess.Popen(
            [sys.executable, "-I", "-c", _LANZADOR, HERRAMIENTAS, "--carpeta", carpeta, "--abandono-s", "60",
             "--puerto", str(puerto)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        linea = self.proc.stdout.readline()
        if not linea:
            raise RuntimeError("el servicio no arrancó: " + self.proc.stderr.read())
        datos = json.loads(linea)
        self.puerto, self.secreto_agente, self.secreto_operador = (
            datos["puerto"], datos["secreto_agente"], datos["secreto_operador"])

    def agente(self):
        return RegistroClavesRemoto(self.puerto, self.secreto_agente, timeout_s=10)

    def operador(self):
        return RegistroClavesRemoto(self.puerto, self.secreto_operador, timeout_s=10)

    def vivo(self):
        return self.proc.poll() is None

    def matar(self):
        if self.vivo():
            self.proc.kill()
        self.proc.wait(10)
        for f in (self.proc.stdout, self.proc.stderr):
            f.close()


class _Contador(http.server.BaseHTTPRequestHandler):
    """Receptor 127.0.0.1 que cuenta los efectos reales (cada POST es uno)."""
    cerrojo = threading.Lock()
    efectos = []

    def do_POST(self):
        with type(self).cerrojo:
            type(self).efectos.append(self.headers.get("Idempotency-Key"))
        time.sleep(0.25)
        self.send_response(201)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *a):
        pass


_CLIENTE = r'''
import json, sys, time, http.client
raiz, puerto_http, evento, t0 = sys.argv[1:5]
sys.path.insert(0, raiz)
from botops.errores_integracion import Evento, Operacion, Resultado, ejecutar
from botops.registro_servicio import RegistroClavesRemoto
reg = RegistroClavesRemoto.desde_entorno()
op = Operacion("POST", evento=Evento("cliente-alfa", "accion-x", evento))

def post(o, intento):
    c = http.client.HTTPConnection("127.0.0.1", int(puerto_http), timeout=10)
    try:
        c.request("POST", "/x", body=b"{}", headers={"Idempotency-Key": o.clave})
        return Resultado(estado=c.getresponse().status)
    finally:
        c.close()

while time.time() < float(t0):
    time.sleep(0.001)
inf = ejecutar(post, op, reg)
print(json.dumps({"accion": inf.accion, "intentos": inf.intentos, "fase": inf.fase, "duplicado": inf.duplicado}))
'''


class Base(unittest.TestCase):
    def setUp(self):
        _Contador.efectos = []
        self.srv_http = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Contador)
        self.srv_http.daemon_threads = True
        hilo = threading.Thread(target=self.srv_http.serve_forever, daemon=True)
        hilo.start()
        self.addCleanup(lambda: (self.srv_http.shutdown(), self.srv_http.server_close(), hilo.join(5)))
        self.puerto_http = self.srv_http.server_address[1]

    def nuevo_servicio(self, puerto=0, carpeta=None):
        carpeta = carpeta or tempfile.mkdtemp(prefix="botops-svc-")
        if carpeta not in getattr(self, "_carpetas", []):
            self._carpetas = getattr(self, "_carpetas", []) + [carpeta]
            self.addCleanup(shutil.rmtree, carpeta, True)
        s = _Servicio(carpeta, puerto)
        self.addCleanup(s.matar)
        return s


class ServicioEnProcesoAparte(Base):
    def test_16_procesos_cliente_producen_un_solo_efecto(self):
        s = self.nuevo_servicio()
        entorno = dict(os.environ, BOTOPS_REGISTRO_PUERTO=str(s.puerto), BOTOPS_REGISTRO_SECRETO=s.secreto_agente)
        t0 = time.time() + 3.0
        procesos = [subprocess.Popen(
            [sys.executable, "-I", "-c", _CLIENTE, HERRAMIENTAS, str(self.puerto_http), "carrera-16", repr(t0)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=entorno) for _ in range(16)]
        informes = []
        for p in procesos:
            try:
                out, err = p.communicate(timeout=60)
            finally:
                if p.poll() is None:
                    p.kill()
                    p.wait(10)
            self.assertEqual((p.returncode, err), (0, ""), (p.returncode, out, err))
            informes.append(json.loads(out))
        clave = ev("carrera-16").clave
        self.assertEqual(_Contador.efectos, [clave])                    # 1 efecto, no 16
        self.assertEqual(sum(1 for i in informes if i["accion"] == "exito" and not i["duplicado"]), 1)
        self.assertEqual(sum(1 for i in informes if i["accion"] == "verificar" or i["duplicado"]), 15)
        self.assertTrue(s.agente().completada(clave))
        # el agente nunca recibió la ruta de la carpeta: ni en el cliente, ni en sus respuestas
        cliente = s.agente()
        self.assertNotIn(s.carpeta, repr(vars(cliente)) + repr(cliente))
        for texto in (json.dumps(cliente.conciliaciones(clave)), repr(cliente.identidad(clave)), "".join(
                i["fase"] for i in informes)):
            self.assertNotIn(s.carpeta, texto)
        self.assertFalse(hasattr(cliente, "carpeta"))

    def test_los_secretos_son_por_arranque_y_distintos_por_rol(self):
        a, b = self.nuevo_servicio(), self.nuevo_servicio()
        self.assertEqual(len({a.secreto_agente, a.secreto_operador, b.secreto_agente, b.secreto_operador}), 4)
        self.assertTrue(all(len(x) == 64 for x in (a.secreto_agente, a.secreto_operador)))
        # el secreto del servicio A no sirve en el servicio B
        with self.assertRaises(ErrorIntegracion) as cm:
            RegistroClavesRemoto(b.puerto, a.secreto_agente, timeout_s=10).estado("x" * 64)
        self.assertIn("autenticacion", str(cm.exception))

    def test_secreto_incorrecto_se_rechaza_y_no_cambia_nada(self):
        s = self.nuevo_servicio()
        antes = sorted(os.listdir(s.carpeta))
        for malo in ("0" * 64, s.secreto_agente[:-1] + ("0" if s.secreto_agente[-1] != "0" else "1"), "x" * 32):
            c = RegistroClavesRemoto(s.puerto, malo, timeout_s=10)
            for llamada in (lambda: c.reservar(Operacion("POST", evento=ev("secreto"))),
                            lambda: c.estado("a" * 64),
                            lambda: c.conciliar("a" * 64, False, EVID)):
                with self.assertRaises(ErrorIntegracion) as cm:
                    llamada()
                self.assertIn("autenticacion", str(cm.exception))
        self.assertEqual(sorted(os.listdir(s.carpeta)), antes)             # no se escribió nada
        self.assertEqual(s.agente().estado(ev("secreto").clave), "libre")   # y con el correcto, nunca se reservó

    def test_solo_el_operador_concilia(self):
        s = self.nuevo_servicio()
        agente, operador = s.agente(), s.operador()
        op = Operacion("POST", evento=ev("roles"))
        ejecutar(lambda o, i: (_ for _ in ()).throw(TimeoutError()), op, agente)      # incierto -> verificar
        self.assertEqual(agente.estado(op.clave), "verificar")
        with self.assertRaises(ErrorIntegracion) as cm:
            agente.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)           # el agente no se libera solo
        self.assertIn("permiso", str(cm.exception))
        with self.assertRaises(ErrorIntegracion):
            agente.autorizar_clave_nueva(op.evento, "k-nueva", "motivo suficientemente largo")
        self.assertEqual(agente.estado(op.clave), "verificar")
        operador.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(agente.estado(op.clave), "libre")
        # el operador puede lo del agente
        self.assertEqual(operador.reservar(op), "reservada")

    def test_una_operacion_que_salta_la_conciliacion_se_rechaza(self):
        s = self.nuevo_servicio()
        agente, operador = s.agente(), s.operador()
        op = Operacion("POST", evento=ev("salto"))
        r = agente.reservar(op)
        self.assertEqual((r, len(r.token)), ("reservada", 32))
        self.assertEqual(agente.reservar(op), "pendiente")                  # nadie más envía mientras está en vuelo
        with self.assertRaises(ErrorIntegracion):                           # token ajeno o inventado
            agente.finalizar(op.clave, exito=False, sin_efecto=True, token="f" * 32)
        with self.assertRaises(ErrorIntegracion):
            operador.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)   # en vuelo, sin vencer
        agente.finalizar(op.clave, exito=False, sin_efecto=False, token=r.token)  # incierto -> verificar
        self.assertEqual(agente.estado(op.clave), "verificar")
        # desde «verificar» no hay atajos: ni reservar, ni finalizar (con el token que sí fue válido), ni liberar
        self.assertEqual(agente.reservar(op), "pendiente")
        for kw in ({"exito": False, "sin_efecto": True}, {"exito": True, "sin_efecto": False}):
            with self.assertRaises(ErrorIntegracion):
                agente.finalizar(op.clave, token=r.token, **kw)
        self.assertEqual(agente.estado(op.clave), "verificar")
        # conciliar exige el booleano estricto y evidencia completa
        with self.assertRaises(ErrorIntegracion):
            operador.conciliar(op.clave, efecto_ocurrio=False)
        with self.assertRaises(TypeError):
            operador.conciliar(op.clave, evidencia=EVID)
        with self.assertRaises(ErrorIntegracion):
            operador.conciliar(op.clave, efecto_ocurrio="no", evidencia=EVID)
        with self.assertRaises(ErrorIntegracion):                           # una clave nunca enviada no se concilia
            operador.conciliar(ev("jamas").clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(agente.estado(op.clave), "verificar")
        operador.conciliar(op.clave, efecto_ocurrio=True, evidencia=EVID)
        self.assertTrue(agente.completada(op.clave))
        with self.assertRaises(ErrorIntegracion):                           # completada: «no ocurrió» exige confirmar
            operador.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        self.assertEqual(agente.conciliaciones(op.clave)[0]["evidencia"]["quien"], "operador-sintetico")

    def test_la_clave_vigente_del_evento_manda_y_la_identidad_se_conserva(self):
        s = self.nuevo_servicio()
        agente, operador = s.agente(), s.operador()
        op = Operacion("POST", evento=ev("vigente"))
        # una petición con otra clave para el mismo evento, aunque esté bien firmada, se rechaza
        falsa = agente._serializar(op)
        falsa["clave"] = hashlib.sha256(b"otra").hexdigest()
        with self.assertRaises(ErrorIntegracion) as cm:
            agente._llamar({"op": "reservar", "operacion": falsa})
        self.assertIn("vigente", str(cm.exception))
        self.assertEqual(agente.estado(op.clave), "libre")
        ejecutar(lambda o, i: (_ for _ in ()).throw(TimeoutError()), op, agente)
        operador.conciliar(op.clave, efecto_ocurrio=False, evidencia=EVID)
        operador.autorizar_clave_nueva(op.evento, "k-nueva-autorizada", "el proveedor pidió otra clave")
        nueva = agente.operacion(op.evento, "POST")
        self.assertEqual(nueva.clave, "k-nueva-autorizada")
        self.assertEqual(agente.reservar(nueva), "reservada")
        with self.assertRaises(ErrorIntegracion):                           # la anterior ya no vale
            agente.reservar(op)
        self.assertEqual(agente.identidad(nueva.clave), (nueva.evento, nueva.id_operacion))

    def test_garantia_y_metodos_seguros_viajan_intactos(self):
        s = self.nuevo_servicio()
        agente = s.agente()
        g = GarantiaClave("Idempotency-Key", "documentación sintética del proveedor X, sección 4", 86400)
        op = Operacion("POST", evento=ev("garantia"), garantia_clave=g, rechazos_sin_efecto={404, 422})
        self.assertEqual(ejecutar(lambda o, i: Resultado(estado=201), op, agente).accion, "exito")
        self.assertEqual(agente.operacion(op.evento, "POST", g, {404, 422}).clave, op.clave)
        inf = ejecutar(lambda o, i: Resultado(estado=200), Operacion("GET"), agente)   # GET no se rastrea
        self.assertEqual((inf.accion, inf.fase), ("exito", "envio"))


class MensajesInvalidos(Base):
    @classmethod
    def setUpClass(cls):
        cls._carpeta = tempfile.mkdtemp(prefix="botops-svc-")
        cls.s = _Servicio(cls._carpeta)

    @classmethod
    def tearDownClass(cls):
        cls.s.matar()
        shutil.rmtree(cls._carpeta, True)

    def crudo(self, datos: bytes, cerrar_escritura=False):
        """Conversa con el servicio sin usar el cliente: devuelve la respuesta (dict) o None si cerró sin responder."""
        with socket.create_connection(("127.0.0.1", self.s.puerto), timeout=10) as sock:
            sock.settimeout(10)
            saludo = rs._recibir(sock, 4096)
            nonce = saludo["nonce"]
            sock.sendall(datos(nonce) if callable(datos) else datos)
            if cerrar_escritura:
                sock.shutdown(socket.SHUT_WR)
            try:
                return rs._recibir(sock, rs.MAX_RESPUESTA)
            except (rs._Protocolo, OSError):
                return None

    @staticmethod
    def marco(obj) -> bytes:
        cuerpo = json.dumps(obj).encode("utf-8")
        return struct.pack(">I", len(cuerpo)) + cuerpo

    def firmado(self, peticion, secreto=None):
        secreto = secreto or self.s.secreto_agente
        return lambda nonce: self.marco({"mac": rs._firma(secreto, nonce, peticion), "peticion": peticion})

    def assertRechazo(self, resp, *tipos):
        self.assertIsNotNone(resp)
        self.assertFalse(resp["ok"], resp)
        self.assertIn(resp["tipo"], tipos, resp)

    def vivo_y_sin_cambios(self, antes):
        self.assertTrue(self.s.vivo())
        self.assertEqual(sorted(os.listdir(self._carpeta)), antes)
        self.assertEqual(self.s.agente().estado("a" * 64), "libre")      # y sigue sirviendo

    def test_mensajes_malformados_se_rechazan_y_el_servicio_sigue(self):
        antes = sorted(os.listdir(self._carpeta))
        casos = {
            "largo cero": struct.pack(">I", 0),
            "largo gigante sin cuerpo": struct.pack(">I", 0xFFFFFFFF),
            "justo sobre el máximo": struct.pack(">I", rs.MAX_MENSAJE + 1),
        }
        for nombre, cabecera in casos.items():
            self.assertRechazo(self.crudo(cabecera), "protocolo")
        cuerpos = {
            "texto que no es JSON": b"esto no es json",
            "UTF-8 inválido": b"\xff\xfe\xfa",
            "una lista": b"[1, 2, 3]",
            "un número": b"42",
            "NaN": b'{"mac": NaN, "peticion": {}}',
            "claves repetidas": b'{"mac": "a", "mac": "b", "peticion": {}}',
            "anidado absurdo": b"[" * 5000 + b"]" * 5000,
            "sin peticion": b'{"mac": "00"}',
            "clave de más": b'{"mac": "00", "peticion": {}, "extra": 1}',
            "mac no es texto": b'{"mac": 5, "peticion": {}}',
            "peticion no es objeto": b'{"mac": "00", "peticion": []}',
        }
        for nombre, cuerpo in cuerpos.items():
            resp = self.crudo(struct.pack(">I", len(cuerpo)) + cuerpo)
            self.assertRechazo(resp, "protocolo", "autenticacion")
        # cuerpo más corto de lo anunciado y cierre: no se queda esperando
        self.assertRechazo(self.crudo(struct.pack(">I", 200) + b'{"mac"', cerrar_escritura=True), "protocolo")
        # cuerpo enorme de verdad: se rechaza (o se corta la conexión), nunca se procesa
        grande = struct.pack(">I", 200_000) + b"x" * 200_000
        try:
            resp = self.crudo(grande)
        except OSError:
            resp = None
        self.assertTrue(resp is None or (not resp["ok"] and resp["tipo"] == "protocolo"), resp)
        self.vivo_y_sin_cambios(antes)

    def test_peticiones_firmadas_pero_invalidas_se_rechazan(self):
        antes = sorted(os.listdir(self._carpeta))
        clave = "a" * 64
        validas = {"op": "estado", "clave": clave}
        self.assertEqual(self.crudo(self.firmado(validas))["resultado"], "libre")      # control: esta sí pasa
        malas = {
            "operación desconocida": {"op": "borrar", "clave": clave},
            "operación no es texto": {"op": 5, "clave": clave},
            "falta un campo": {"op": "finalizar", "clave": clave, "exito": True, "sin_efecto": False},
            "campo de más": {"op": "estado", "clave": clave, "ruta": "C:/x"},
            "tipo: texto vacío": {"op": "estado", "clave": ""},
            "tipo: clave no es texto": {"op": "estado", "clave": 7},
            "tipo: bool como int": {"op": "finalizar", "clave": clave, "exito": 1, "sin_efecto": 0, "token": "t"},
            "tipo: texto demasiado largo": {"op": "estado", "clave": "a" * (rs.MAX_TEXTO + 1)},
            "operación de reservar sin campos": {"op": "reservar", "operacion": {}},
            "operación con evento nulo": {"op": "reservar", "operacion": {
                "metodo": "POST", "clave": clave, "id_operacion": None, "evento": None, "garantia_clave": None,
                "excepciones_reintento": {}, "rechazos_sin_efecto": []}},
            "método inexistente": {"op": "reservar", "operacion": {
                "metodo": "HACK", "clave": clave, "id_operacion": None, "evento": ["c", "a", "1"],
                "garantia_clave": None, "excepciones_reintento": {}, "rechazos_sin_efecto": []}},
            "rechazo sin efecto no declarable": {"op": "reservar", "operacion": {
                "metodo": "POST", "clave": clave, "id_operacion": None, "evento": ["c", "a", "1"],
                "garantia_clave": None, "excepciones_reintento": {}, "rechazos_sin_efecto": [409]}},
            "evidencia con campos de más": {"op": "conciliar", "clave": clave, "efecto_ocurrio": False,
                                            "evidencia": {"donde": "panel", "quien": "ana", "cuando": "2026-10-29",
                                                          "extra": "x"}, "confirmar_reversion": None},
        }
        for nombre, peticion in malas.items():
            resp = self.crudo(self.firmado(peticion, self.s.secreto_operador))
            self.assertRechazo(resp, "ErrorIntegracion", "protocolo")
            self.assertNotIn(self._carpeta, json.dumps(resp), nombre)                   # sin rutas en los errores
        # la firma liga la petición: cambiar la petición tras firmar invalida el mensaje
        firmada = self.marco({"mac": rs._firma(self.s.secreto_agente, "n" * 32, validas), "peticion": validas})
        self.assertRechazo(self.crudo(firmada), "autenticacion")
        self.vivo_y_sin_cambios(antes)

    def test_un_mensaje_firmado_con_otro_nonce_no_se_repite(self):
        # la firma depende del nonce de la conexión: un mensaje capturado no sirve en otra conexión
        capturado = {}

        def captura(nonce):
            capturado["marco"] = self.firmado({"op": "estado", "clave": "b" * 64})(nonce)
            return capturado["marco"]
        self.assertEqual(self.crudo(captura)["resultado"], "libre")
        self.assertRechazo(self.crudo(capturado["marco"]), "autenticacion")


class ElServicioMuere(Base):
    def test_si_el_servicio_muere_los_clientes_fallan_cerrados_y_no_envian(self):
        s = self.nuevo_servicio()
        agente = s.agente()
        previa = Operacion("POST", evento=ev("antes-de-morir"))
        self.assertEqual(ejecutar(lambda o, i: Resultado(estado=201), previa, agente).accion, "exito")
        s.matar()
        self.assertFalse(s.vivo())
        envios = []

        def envio(o, i):
            envios.append(i)
            return Resultado(estado=201)
        with self.assertRaises(ErrorIntegracion) as cm:                      # ni siquiera reserva: no se envía nada
            ejecutar(envio, Operacion("POST", evento=ev("tras-morir")), agente)
        self.assertIn("no se envía nada", str(cm.exception))
        self.assertEqual(envios, [])
        for llamada in (lambda: agente.estado(previa.clave), lambda: agente.completada(previa.clave),
                        lambda: agente.reservar(previa), lambda: s.operador().conciliar(
                            previa.clave, False, EVID, confirmar_reversion="no debería llegar a ninguna parte")):
            with self.assertRaises(ErrorIntegracion):
                llamada()
        # el cliente no cae a «el registro dice libre»: tampoco con GET (no rastreado) se inventa nada del registro
        self.assertEqual(ejecutar(lambda o, i: Resultado(estado=200), Operacion("GET"), agente).accion, "exito")

    def test_si_muere_a_mitad_la_clave_queda_por_verificar_y_el_nuevo_arranque_no_reenvia(self):
        carpeta = tempfile.mkdtemp(prefix="botops-svc-")
        self.addCleanup(shutil.rmtree, carpeta, True)
        s = self.nuevo_servicio(carpeta=carpeta)
        agente = s.agente()
        op = Operacion("POST", evento=ev("a-mitad"))
        efectos = []

        def envio_y_muerte(o, i):
            efectos.append(i)
            s.matar()                                        # el servicio muere tras reservar y ANTES de finalizar
            return Resultado(estado=201)
        inf = ejecutar(envio_y_muerte, op, agente)
        self.assertEqual((inf.accion, len(efectos)), ("verificar", 1))        # no pudo cerrar: queda por verificar
        # un nuevo arranque sobre la misma carpeta, con secretos nuevos (y en el mismo puerto)
        s2 = self.nuevo_servicio(puerto=s.puerto, carpeta=carpeta)
        self.assertNotEqual((s2.secreto_agente, s2.secreto_operador), (s.secreto_agente, s.secreto_operador))
        with self.assertRaises(ErrorIntegracion) as cm:                       # el secreto del arranque anterior no vale
            agente.estado(op.clave)
        self.assertIn("autenticacion", str(cm.exception))
        nuevo = s2.agente()
        self.assertIn(nuevo.estado(op.clave), ("en_vuelo", "verificar"))      # nunca «libre»
        otro = []
        inf2 = ejecutar(lambda o, i: otro.append(i) or Resultado(estado=201), op, nuevo)
        self.assertEqual((inf2.accion, inf2.intentos, otro), ("verificar", 0, []))
        self.assertEqual(len(efectos), 1)                                     # 1 solo efecto en total


class ClienteYServicioEnProceso(unittest.TestCase):
    """Validaciones del cliente y del servicio que no necesitan un proceso aparte."""

    def test_el_cliente_solo_habla_con_127_0_0_1(self):
        for host in ("0.0.0.0", "localhost", "192.168.1.5", "example.com", ""):
            with self.assertRaises(ErrorIntegracion, msg=host):
                RegistroClavesRemoto(5000, "s" * 64, host=host)
        for puerto in (0, -1, 70000, True, "80", None):
            with self.assertRaises(ErrorIntegracion, msg=repr(puerto)):
                RegistroClavesRemoto(puerto, "s" * 64)
        for secreto in ("", "corto", None, 5):
            with self.assertRaises(ErrorIntegracion, msg=repr(secreto)):
                RegistroClavesRemoto(5000, secreto)
        self.assertNotIn("s" * 64, repr(RegistroClavesRemoto(5000, "s" * 64)))      # el secreto no se imprime

    def test_desde_entorno(self):
        antes = {k: os.environ.pop(k, None) for k in ("BOTOPS_REGISTRO_PUERTO", "BOTOPS_REGISTRO_SECRETO")}
        try:
            with self.assertRaises(ErrorIntegracion):
                RegistroClavesRemoto.desde_entorno()
            os.environ["BOTOPS_REGISTRO_PUERTO"], os.environ["BOTOPS_REGISTRO_SECRETO"] = "5000", "s" * 64
            self.assertIn("5000", repr(RegistroClavesRemoto.desde_entorno()))
            os.environ["BOTOPS_REGISTRO_PUERTO"] = "no-es-un-numero"
            with self.assertRaises(ErrorIntegracion):
                RegistroClavesRemoto.desde_entorno()
        finally:
            for k, v in antes.items():
                os.environ.pop(k, None)
                if v is not None:
                    os.environ[k] = v

    def test_el_servicio_en_hilo_cumple_el_contrato_basico(self):
        carpeta = tempfile.mkdtemp(prefix="botops-svc-")
        self.addCleanup(shutil.rmtree, carpeta, True)
        servicio = ServicioRegistro(carpeta, abandono_s=60).iniciar()
        self.addCleanup(servicio.detener)
        self.assertEqual(servicio.secreto_agente == servicio.secreto_operador, False)
        with self.assertRaises(ErrorIntegracion):
            ServicioRegistro(carpeta, abandono_s=60, secreto_agente="x" * 64, secreto_operador="x" * 64)
        cliente = RegistroClavesRemoto(servicio.puerto, servicio.secreto_agente, timeout_s=10)
        op = Operacion("POST", evento=ev("hilo"))
        self.assertEqual(ejecutar(lambda o, i: Resultado(estado=201), op, cliente).accion, "exito")
        self.assertEqual(ejecutar(lambda o, i: Resultado(estado=201), op, cliente).duplicado, True)
        # el mismo contrato que RegistroClaves: Reserva compara con el texto y lleva token/detalle
        r = cliente.reservar(Operacion("POST", evento=ev("hilo-2")))
        self.assertEqual((r, len(r.token), r.detalle), ("reservada", 32, ""))

    def test_peticion_demasiado_grande_se_rechaza_en_el_cliente(self):
        carpeta = tempfile.mkdtemp(prefix="botops-svc-")
        self.addCleanup(shutil.rmtree, carpeta, True)
        servicio = ServicioRegistro(carpeta, abandono_s=60).iniciar()
        self.addCleanup(servicio.detener)
        cliente = RegistroClavesRemoto(servicio.puerto, servicio.secreto_agente, timeout_s=10)
        with self.assertRaises(ErrorIntegracion):
            cliente._llamar({"op": "estado", "clave": "a" * (rs.MAX_MENSAJE + 10)})


if __name__ == "__main__":
    unittest.main()
