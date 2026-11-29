import json
import tempfile
import unittest
from pathlib import Path

from base import RAIZ, politica, REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL
from botops.conector_lucidbot import ESPEC, ConectorLucidBot, ErrorConector, cargar_operaciones
from botops.politica import NIVEL_MINIMO
from botops.siesa_guard import ErrorSiesa, cargar_permitidas, preparar


class TransporteFalso:
    def __init__(self):
        self.llamadas = []

    def __call__(self, metodo, url, cabeceras, cuerpo):
        self.llamadas.append((metodo, url, cabeceras, cuerpo))
        return 200, {"sintetico": True}


class TestConectorLucidBot(unittest.TestCase):
    def setUp(self):
        self.transporte = TransporteFalso()
        self.c = ConectorLucidBot(politica(nivel=2), {"CLIENTEALFA_LUCIDBOT_TOKEN": "tok-sint"},
                                  self.transporte)

    def test_especificacion_cargada(self):
        ops = cargar_operaciones()
        self.assertEqual(len(ops), 69)  # 65 revisadas + 4 de /broadcasts (2026-10-24)
        self.assertEqual(ops[("GET", "/accounts/me")], "lectura_datos")
        self.assertEqual(ops[("POST", "/contacts/{contact_id}/send/text")], "envio_mensaje")
        self.assertEqual(ops[("POST", "/agents/{agent_id}")], "publicacion")
        self.assertEqual(ops[("DELETE", "/accounts/tags/{tag_id}")], "escritura_externa")

    def test_lectura_permitida_y_token_en_cabecera(self):
        estado, _ = self.c.llamar("GET", "/contacts/{contact_id}", {"contact_id": "123"})
        self.assertEqual(estado, 200)
        metodo, url, cab, _ = self.transporte.llamadas[0]
        self.assertEqual(url, "https://panel.lucidbot.co/api/contacts/123")
        self.assertEqual(cab["X-ACCESS-TOKEN"], "tok-sint")

    def test_escrituras_bloqueadas_sin_tocar_red(self):
        for metodo, ruta in (("POST", "/contacts/{contact_id}/send/text"),
                             ("POST", "/agents/{agent_id}"),
                             ("DELETE", "/contacts/{contact_id}/tags/{tag_id}"),
                             ("POST", "/accounts/templates/{template_id}/install")):
            with self.assertRaises(ErrorConector, msg=ruta):
                self.c.llamar(metodo, ruta, {"contact_id": "1", "agent_id": "1", "tag_id": "1",
                                             "template_id": "1"}, cuerpo={"x": 1})
        self.assertEqual(self.transporte.llamadas, [])

    def test_endpoint_inventado_rechazado(self):
        with self.assertRaises(ErrorConector):
            self.c.llamar("GET", "/conversations/history")
        self.assertEqual(self.transporte.llamadas, [])

    def test_nivel1_permite_lectura(self):
        c = ConectorLucidBot(politica(nivel=1), {"CLIENTEALFA_LUCIDBOT_TOKEN": "t"}, self.transporte)
        self.assertTrue(c.autorizar("GET", "/accounts/me"))

    def test_parametro_de_ruta_escapado(self):
        self.c.llamar("GET", "/contacts/{contact_id}", {"contact_id": "../accounts/me"})
        self.assertTrue(self.transporte.llamadas[0][1].endswith("/contacts/..%2Faccounts%2Fme"))


@unittest.skipUnless(REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL)
class TestBroadcasts(unittest.TestCase):
    """Operaciones /broadcasts (S-02 del 2026-10-24). Solo transporte simulado."""

    RESEND = ("POST", "/broadcasts/{broadcast_id}/resend")
    CANCEL = ("POST", "/broadcasts/{broadcast_id}/cancel")
    PARAMS = {"broadcast_id": "1"}

    def setUp(self):
        self.transporte = TransporteFalso()
        mi_futuro = json.loads((RAIZ / "clientes" / "mi-futuro" / "politica.json")
                               .read_text(encoding="utf-8"))
        self.politicas = {"mi-futuro": mi_futuro, "cliente-alfa": politica()}
        self.entorno = {"MIFUTURO_LUCIDBOT_TOKEN": "tok-sint", "CLIENTEALFA_LUCIDBOT_TOKEN": "tok-sint"}

    def conector(self, cliente):
        return ConectorLucidBot(self.politicas[cliente], self.entorno, self.transporte)

    def test_clasificacion(self):
        ops = cargar_operaciones()
        self.assertEqual(ops[("GET", "/broadcasts")], "lectura_datos")
        self.assertEqual(ops[("GET", "/broadcasts/{broadcast_id}")], "lectura_datos")
        self.assertEqual(ops[self.RESEND], "envio_mensaje")
        self.assertEqual(ops[self.CANCEL], "escritura_externa")
        self.assertEqual(NIVEL_MINIMO[ops[self.RESEND]], 3)
        self.assertEqual(NIVEL_MINIMO[ops[self.CANCEL]], 3)

    def test_la_copia_revisada_sigue_intacta(self):
        revisadas = cargar_operaciones(ESPEC)
        self.assertEqual(len(revisadas), 65)
        self.assertNotIn(self.RESEND, revisadas)

    def test_resend_y_cancel_rechazados_sin_tocar_red(self):
        for cliente in self.politicas:
            c = self.conector(cliente)
            for metodo, ruta in (self.RESEND, self.CANCEL):
                with self.subTest(cliente=cliente, ruta=ruta):
                    self.assertFalse(c.autorizar(metodo, ruta))
                    with self.assertRaises(ErrorConector):
                        c.llamar(metodo, ruta, self.PARAMS)
        self.assertEqual(self.transporte.llamadas, [])

    def test_resend_y_cancel_rechazados_aun_con_autorizacion_y_nivel_3(self):
        # Bloqueo fijo del conector (ADR 0030): prevalece sobre la etapa, el nivel y la autorización.
        aut = {"cliente": "cliente-alfa", "aprobador": "aprobador@sintetico",
               "operaciones": ["envio_mensaje", "escritura_externa"],
               "recursos": [self.RESEND[1], self.CANCEL[1]]}
        c = ConectorLucidBot(politica(nivel=3), self.entorno, self.transporte)
        for metodo, ruta in (self.RESEND, self.CANCEL):
            with self.assertRaises(ErrorConector, msg=ruta):
                c.llamar(metodo, ruta, self.PARAMS, autorizacion=aut)
        self.assertEqual(self.transporte.llamadas, [])

    def test_get_broadcasts_solo_lectura(self):
        c = self.conector("mi-futuro")
        self.assertTrue(c.autorizar("GET", "/broadcasts"))
        self.assertTrue(c.autorizar("GET", "/broadcasts/{broadcast_id}"))
        c.llamar("GET", "/broadcasts", consulta={"limit": 5})
        c.llamar("GET", "/broadcasts/{broadcast_id}", self.PARAMS)
        self.assertEqual([m for m, *_ in self.transporte.llamadas], ["GET", "GET"])
        self.assertEqual(self.transporte.llamadas[0][1], "https://panel.lucidbot.co/api/broadcasts?limit=5")
        for metodo in ("PUT", "PATCH", "DELETE"):  # métodos no declarados para esas rutas
            self.assertFalse(c.autorizar(metodo, "/broadcasts"))
            self.assertFalse(c.autorizar(metodo, "/broadcasts/{broadcast_id}"))
        self.assertFalse(c.autorizar("POST", "/broadcasts"))
        self.assertEqual(len(self.transporte.llamadas), 2)

    def test_cualquier_escritura_de_la_especificacion_esta_en_nivel_3(self):
        for (metodo, ruta), tipo in cargar_operaciones().items():
            if metodo != "GET":
                with self.subTest(op=f"{metodo} {ruta}"):
                    self.assertGreaterEqual(NIVEL_MINIMO[tipo], 3)
                    self.assertFalse(self.conector("mi-futuro").autorizar(metodo, ruta))


class TestSiesa(unittest.TestCase):
    def setUp(self):
        self.consultas = cargar_permitidas(RAIZ / "conectores" / "siesa" / "consultas-permitidas.json")

    def test_consulta_permitida(self):
        sql, valores = preparar(self.consultas, "disponibilidad_producto", {"producto_id": "ARZ-5KG"})
        self.assertIn("?", sql)
        self.assertEqual(valores, ["ARZ-5KG"])

    def test_sql_libre_imposible(self):
        with self.assertRaises(ErrorSiesa):
            preparar(self.consultas, "SELECT * FROM clientes", {})

    def test_parametros_tipados(self):
        with self.assertRaises(ErrorSiesa):
            preparar(self.consultas, "compras_cliente_por_documento",
                     {"documento": "1", "desde": "2026-01-01; DROP TABLE x", "hasta": "2026-02-01"})
        with self.assertRaises(ErrorSiesa):
            preparar(self.consultas, "disponibilidad_producto", {"producto_id": 5})
        with self.assertRaises(ErrorSiesa):
            preparar(self.consultas, "disponibilidad_producto", {"producto_id": "x", "extra": "y"})

    def test_lista_con_escritura_rechazada_al_cargar(self):
        for sql in ("UPDATE t SET a = ?", "SELECT a FROM t WHERE b = ?; DELETE FROM t",
                    "SELECT a INTO copia FROM t WHERE b = ?", "SELECT a FROM t -- ?"):
            with tempfile.TemporaryDirectory() as d:
                ruta = Path(d) / "c.json"
                ruta.write_text(json.dumps({"consultas": {"x": {"sql": sql, "parametros": {"b": "str"}}}}),
                                encoding="utf-8")
                with self.assertRaises(ErrorSiesa, msg=sql):
                    cargar_permitidas(ruta)


if __name__ == "__main__":
    unittest.main()
