import json
import tempfile
import unittest
from pathlib import Path

from base import RAIZ, politica
from botops.conector_lucidbot import ConectorLucidBot, ErrorConector, cargar_operaciones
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
        self.assertEqual(len(ops), 65)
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
