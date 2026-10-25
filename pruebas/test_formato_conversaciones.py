"""Formato de exportación de conversaciones (P6) con datos sintéticos."""
import copy
import json
import unittest

from base import DATOS
from botops.formato_conversaciones import normalizar, validar


def ejemplo():
    with open(DATOS / "exportacion-ejemplo.json", encoding="utf-8") as f:
        return json.load(f)


class Formato(unittest.TestCase):
    def test_ejemplo_valido_y_normalizado(self):
        errores, avisos = validar(ejemplo())
        self.assertEqual(errores, [])
        conv = normalizar(ejemplo())
        self.assertEqual([c["id"] for c in conv], ["conv-0001", "conv-0002", "conv-0003"])
        self.assertEqual(conv[1]["mensajes"][0]["texto"], "[audio: adj-0002-1]")  # adjunto por referencia

    def test_fecha_sin_zona_y_campos_obligatorios(self):
        d = ejemplo()
        d["conversaciones"][0]["mensajes"][0]["fecha"] = "2026-10-20T09:00:05"
        del d["conversaciones"][1]["canal"]
        errores, _ = validar(d)
        self.assertTrue(any("zona horaria" in e for e in errores))
        self.assertTrue(any("falta «canal»" in e for e in errores))
        with self.assertRaises(ValueError):
            normalizar(d)

    def test_compra_verificada_exige_evidencia(self):
        d = ejemplo()
        del d["conversaciones"][2]["evidencia_compra"]
        self.assertTrue(any("compra_verificada" in e for e in validar(d)[0]))

    def test_contacto_no_puede_ser_dato_personal(self):
        for contacto in ("+57 300 123 4567", "ana@correo.test", "3001234567", "Ana Perez Gomez", None, "",
                         "wa-573001234567", "c-3001234567", "tel-3001234567", "ana-gomez", "Ana-Perez", ["c-0001"],
                         "c-300-123-4567", "c-57-300-123-45-67", "ana-gomez1", "c-20261024-0001"):
            d = ejemplo()
            d["conversaciones"][0]["contacto"] = contacto
            self.assertTrue(any("seudónimo" in e for e in validar(d)[0]), contacto)
        for contacto in ("c-0001", "lb-12345678"):
            d = ejemplo()
            d["conversaciones"][0]["contacto"] = contacto
            self.assertEqual(validar(d)[0], [], contacto)

    def test_duplicados_y_orden(self):
        d = ejemplo()
        msgs = d["conversaciones"][0]["mensajes"]
        msgs.append(copy.deepcopy(msgs[0]))           # duplicado idéntico: aviso
        msgs[1], msgs[2] = msgs[2], msgs[1]           # desorden: aviso
        errores, avisos = validar(d)
        self.assertEqual(errores, [])
        self.assertTrue(any("duplicado idéntico" in a for a in avisos))
        self.assertTrue(any("desordenados" in a for a in avisos))
        conv = normalizar(d)[0]
        self.assertEqual(len(conv["mensajes"]), 4)
        self.assertEqual([m["t"] for m in conv["mensajes"]], sorted(m["t"] for m in conv["mensajes"]))
        d["conversaciones"][0]["mensajes"].append(dict(msgs[0], texto="otro texto"))
        self.assertTrue(any("contenido distinto" in e for e in validar(d)[0]))
        d2 = ejemplo()
        d2["conversaciones"][1]["id_conversacion"] = "conv-0001"
        self.assertTrue(any("id_conversacion repetido" in e for e in validar(d2)[0]))

    def test_medios_sin_referencia_y_valores_fuera_de_lista(self):
        d = ejemplo()
        del d["conversaciones"][1]["mensajes"][0]["adjunto"]
        d["conversaciones"][0]["mensajes"][1]["origen_respuesta"] = "magia"
        d["conversaciones"][0]["oportunidad"] = "comprado"
        errores, _ = validar(d)
        self.assertTrue(any("sin «adjunto»" in e for e in errores))
        self.assertTrue(any("origen_respuesta" in e for e in errores))
        self.assertTrue(any("oportunidad" in e for e in errores))

    def test_datos_reales_bloqueados_en_codigo(self):
        d = ejemplo()
        d["exportacion"].update(sintetico=False, origen="panel-lucidbot")
        self.assertTrue(any("U1-U4 y U20" in e for e in validar(d)[0]))
        with self.assertRaises(ValueError):
            normalizar(d)
        self.assertEqual(validar(d, permitir_reales=True)[0], [])  # solo cuando se resuelvan U1-U4 y U20

    def test_entradas_mal_formadas_dan_error_y_no_excepcion(self):
        casos = []
        for cambio in (lambda d: d["conversaciones"].append("texto"),
                       lambda d: d["conversaciones"][0].update(mensajes=[]),
                       lambda d: d["conversaciones"][0].update(mensajes=None),
                       lambda d: d["conversaciones"][0].update(mensajes="hola"),
                       lambda d: d["conversaciones"][0]["mensajes"].append("hola"),
                       lambda d: d["conversaciones"][1]["mensajes"][0].update(adjunto={}),
                       lambda d: d["conversaciones"][1]["mensajes"][0].update(adjunto={"referencia": "a", "datos": "QUJD"}),
                       lambda d: d["exportacion"].update(periodo={"desde": "2026-10-23", "hasta": "2026-10-20"}),
                       lambda d: d["exportacion"].update(sintetico="si"),
                       lambda d: d["conversaciones"][2].update(evidencia_compra="si"),
                       lambda d: d["conversaciones"][0].update(id_conversacion=None)):
            d = ejemplo()
            cambio(d)
            casos.append(validar(d)[0])
        self.assertTrue(all(casos), casos)

    def test_normalizar_conserva_lo_que_usa_la_auditoria(self):
        d = ejemplo()
        d["conversaciones"][0]["mensajes"][1].update(tipo="plantilla")
        conv = normalizar(d)
        self.assertEqual(conv[0]["cliente"], "mi-futuro")
        self.assertEqual(conv[2]["oportunidad"], "compra_verificada")
        self.assertEqual(conv[0]["mensajes"][1]["origen_respuesta"], "flujo")
        self.assertIn("dirección de entrega", conv[0]["mensajes"][1]["texto"])  # la plantilla conserva su texto
        self.assertEqual(conv[1]["mensajes"][2]["de"], "contacto")
        d2 = ejemplo()
        d2["conversaciones"][0]["mensajes"][0]["tipo"] = "otro"  # p. ej. sticker o respuesta de botón
        self.assertEqual(validar(d2)[0], [])

    def test_listas_u_objetos_en_campos_de_texto_dan_error(self):
        rutas = [("conversaciones", 0, "id_conversacion"), ("conversaciones", 0, "canal"),
                 ("conversaciones", 0, "oportunidad"), ("exportacion", "origen")]
        for ruta in rutas:
            for valor in (["x"], {"a": 1}):
                d = ejemplo()
                destino = d
                for paso in ruta[:-1]:
                    destino = destino[paso]
                destino[ruta[-1]] = valor
                self.assertTrue(validar(d)[0], (ruta, valor))
        for campo, valor in (("zona_horaria", ["x"]), ("procedencia", {"a": 1})):
            d = ejemplo()
            d["exportacion"][campo] = valor
            self.assertTrue(validar(d)[0], campo)
        for adjunto in ({"tipo": "a", "referencia": ["r"]}, {"tipo": {"x": 1}, "referencia": "r"}):
            d = ejemplo()
            d["conversaciones"][1]["mensajes"][0]["adjunto"] = adjunto
            self.assertTrue(validar(d)[0], adjunto)
        for campo in ("id_mensaje", "emisor", "tipo", "origen_respuesta"):
            d = ejemplo()
            d["conversaciones"][0]["mensajes"][1][campo] = ["x"]
            self.assertTrue(validar(d)[0], campo)

    def test_formato_desconocido(self):
        self.assertEqual(validar({"formato": "otro"})[0], ["formato distinto de botops-conversaciones-v1"])


if __name__ == "__main__":
    unittest.main()
