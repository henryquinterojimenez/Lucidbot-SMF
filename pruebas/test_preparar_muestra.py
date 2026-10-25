"""T-20261025-19: minimización local de una muestra copiada del panel. Solo datos inventados.

Ninguna prueba lee datos reales ni imprime texto de conversaciones; los archivos van a un directorio temporal.
"""
import json
import tempfile
import unittest
from pathlib import Path

import base  # noqa: F401  (rutas de importación)
from botops import preparar_muestra as pm
from botops.aislamiento import ErrorAislamiento
from botops.formato_conversaciones import validar

PLANTILLA = """### CONVERSACION
canal: whatsapp
etiquetas: minorista
--- 2099-01-10 09:15 | cliente
Hola, me llamo Ana María Pérez, quiero 2 arroces de 5 kg a $12.500
Mi cel 3001234567 y correo ana.perez@correo.test
--- 2099-01-10 09:16 | bot
Con gusto. ¿Confirmas la dirección?
--- 2099-01-10 09:17 | cliente
Calle 45 # 12-30 apto 301, barrio Santa Fe. Cédula 1.020.345.678
--- 2099-01-10 09:20 | asesor
[audio]

### CONVERSACION
canal: instagram
--- 2099-01-11 18:02:30 | cliente
Le escribe Don Jorge, entregar donde Luis Gómez, ver www.ejemplo.test/p?id=9
"""
DATOS_PERSONALES = ("Ana", "Pérez", "3001234567", "ana.perez", "Calle 45", "Santa Fe", "1.020.345.678",
                    "345.678", "www.ejemplo.test")


class Preparar(unittest.TestCase):
    def preparar(self, texto=PLANTILLA):
        return pm.preparar(texto, "cliente-prueba", {"desde": "2099-01-10", "hasta": "2099-01-11"},
                           "copiada a mano por una persona de prueba")

    def test_salida_valida_seudonimizada_y_minimizada(self):
        exp, informe = self.preparar()
        self.assertEqual(validar(exp, permitir_reales=True)[0], [])
        texto = json.dumps(exp, ensure_ascii=False)
        for dato in DATOS_PERSONALES:
            self.assertNotIn(dato, texto, dato)
        self.assertIn("$12.500", texto)  # los precios se conservan para la auditoría
        self.assertEqual([c["contacto"] for c in exp["conversaciones"]], ["c-0001", "c-0002"])
        self.assertFalse(exp["exportacion"]["sintetico"])
        self.assertIn("REVISIÓN HUMANA PENDIENTE", " ".join(exp["exportacion"]["limitaciones"]))
        audio = exp["conversaciones"][0]["mensajes"][3]
        self.assertEqual((audio["tipo"], audio["emisor"], "texto" in audio), ("audio", "humano", False))
        self.assertEqual(exp["conversaciones"][1]["mensajes"][0]["fecha"], "2099-01-11T18:02:30-05:00")

    def test_informe_solo_recuentos_y_restos_para_revisar(self):
        _, informe = self.preparar()
        self.assertEqual((informe["conversaciones"], informe["mensajes"]), (2, 5))
        for tipo in ("nombre", "correo", "direccion", "documento", "url"):
            self.assertGreater(informe["cambios"].get(tipo, 0), 0, tipo)
        # «Don Jorge» se redacta (nombre tras un tratamiento); «Luis Gómez», sin disparador, no se borra solo
        # y queda señalado para la persona que revisa.
        self.assertIn({"conversacion": "conv-0002", "mensaje": "m1", "tipos": ["nombres_propios"]},
                      informe["revisar"])
        exp, _ = self.preparar()
        texto = exp["conversaciones"][1]["mensajes"][0]["texto"]
        self.assertNotIn("Jorge", texto)
        self.assertIn("[NOMBRE]", texto)
        plano = json.dumps(informe, ensure_ascii=False)
        for dato in DATOS_PERSONALES + ("Jorge", "Luis", "arroces"):
            self.assertNotIn(dato, plano)

    def test_errores_sin_contenido(self):
        for malo in ("texto suelto antes", "### CONVERSACION\ncanal: fax\n",
                     "### CONVERSACION\ncanal: web\n--- 2099-01-10 09:15 | vecino\nsecreto-del-cliente"):
            with self.assertRaises(pm.ErrorMuestra) as e:
                self.preparar(malo)
            self.assertNotIn("secreto-del-cliente", str(e.exception))
            self.assertNotIn("texto suelto", str(e.exception))


# Casos de la evaluación de T-19, todos inventados: cada uno debe quedar redactado o señalado para revisión,
# y lo comercial debe conservarse.
DEBEN_DESAPARECER = {
    "hola me llamo ana maria perez quiero arroz": ("ana", "maria", "perez"),
    "MI NOMBRE ES ANA PEREZ": ("ANA", "PEREZ"),
    "entregar a mi esposo Carlos": ("Carlos",),
    "Habla Carlos": ("Carlos",),
    "Me llamo Ana de la Torre": ("Ana", "Torre"),
    "Cll 45 # 12-30 apto 301": ("45", "12-30", "301"),
    "Cr 7 # 45-12": ("45-12",),
    "Ak 68 # 12-30": ("12-30",),
    "Av. Boyaca # 12-30": ("Boyaca",),
    "Carrera 7a Bis # 45 - 12 Sur": ("7a", "45"),
    "placa ABC123 y XYZ 12D": ("ABC123", "XYZ 12D"),
    "barrio 20 de Julio": ("Julio",),
    "cel +57 300 123 4567": ("4567",),
    "Mi cédula es 1.020.345.678": ("345",),
    "mz 3 casa 4": ("casa 4",),
    # Segunda evaluación: un móvil junto a una palabra de precio no se protege como importe.
    "son 300 123 4567": ("4567",),
    "para el pago: 300 123 4567": ("4567",),
    "domicilio: 300 123 4567": ("4567",),
    "300 123 4567 mil gracias": ("4567",),
    "total: 310 987 6543": ("6543",),
    "Dg 45 sur # 12 30": ("30",),
}
DEBEN_SENALARSE = ["Ana Pérez, quiero 2 bultos", "Buenas. Ana Pérez por aquí", "Gracias Carolina",
                   "barrio la esperanza tiene arroz?", "ana.perez(at)gmail.com",
                   "anaperez arroba gmail punto com", "mi insta ana.perez_23", "codigo 7702001234567",
                   "Ana de la Torre", "placa abc123", "mi insta es anaperez23", "ig: ana_perez",
                   "anaperez en gmail punto com", "cll 45 12 30 apto 301", "calle 45 12-30", "valor 1.020.345.678"]
DEBEN_CONSERVARSE = ["quiero el conjunto de ollas Imusa", "el edificio esta cerrado hoy?", "tienen TV 32 pulgadas?",
                     "Manzana 2 lb", "el bulto vale 125.000", "total 1.250.000", "necesito 1 500 000 unidades",
                     "codigo 7702001234567", "de 14 - 18", "el 20-10-2026", "soy Mayorista y compro cada mes",
                     "Soy Cliente Frecuente", "habla con Ventas", "le habla Supermercado",
                     "Quiero 2 arroces Diana de 5 kg a $12.500", "son 3 L de aceite a las 3:30",
                     "quiero aceite # 3", "el kit # 2 trae 3", "avena #1 en ventas", "son 2 kilos no 3", "crema no 2",
                     "cloro número 3", "Crema dental No 1", "kola # 2", "mi esposo compra arroz diana cada semana",
                     "mi mamá quiere arroz diana y aceite", "soy revendedor", "soy encargada de compras",
                     "QUIERO 2 BOLSAS DE SAL 500 GR", "PAN 250 g"]


class CasosColombianos(unittest.TestCase):
    def test_se_redactan(self):
        for texto, fragmentos in DEBEN_DESAPARECER.items():
            limpio, _ = pm.minimizar(texto)
            for f in fragmentos:
                self.assertNotIn(f, limpio, texto)

    def test_se_senalan_para_revision(self):
        for texto in DEBEN_SENALARSE:
            self.assertTrue(pm.restos(pm.minimizar(texto)[0]), texto)

    def test_se_conserva_la_informacion_comercial(self):
        for texto in DEBEN_CONSERVARSE:
            self.assertEqual(pm.minimizar(texto)[0], texto)

    def test_cabecera_con_otro_formato_es_error(self):
        for cabecera in ("--- 20/01/2099 9:16 p. m. | cliente", "--- 2099-01-10 9:16 pm | cliente", "---",
                         "-- 2099-01-10 09:16 | bot", "— 2099-01-10 09:16 | bot", "- - - 2099-01-10 09:16 | bot",
                         "2099-01-10 09:16 | bot", "20/01/2099 9:16 | bot"):
            malo = f"### CONVERSACION\ncanal: web\n--- 2099-01-10 09:15 | cliente\nhola\n{cabecera}\nx\n"
            with self.assertRaises(pm.ErrorMuestra, msg=cabecera):
                pm.leer_plantilla(malo)

    def test_utf8_con_bom(self):
        self.assertEqual(len(pm.leer_plantilla("﻿" + PLANTILLA)), 2)

    def test_coste_lineal_con_muchos_numeros(self):
        import time
        inicio = time.perf_counter()
        pm.minimizar(" ".join(f"item {i} vale {i * 1000}" for i in range(5000)))
        self.assertLess(time.perf_counter() - inicio, 5)

    def test_etiquetas_tambien_se_revisan(self):
        texto = "### CONVERSACION\ncanal: web\netiquetas: Juan Pérez VIP\n--- 2099-01-10 09:15 | cliente\nhola\n"
        _, informe = pm.preparar(texto, "cliente-prueba", {"desde": "2099-01-10", "hasta": "2099-01-10"}, "prueba")
        self.assertIn("etiquetas", [r["mensaje"] for r in informe["revisar"]])
        self.assertNotIn("Juan", json.dumps(informe, ensure_ascii=False))


class Archivos(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        self.privado = self.raiz / "clientes" / "cliente-prueba" / "privado"
        self.privado.mkdir(parents=True)
        (self.privado / "muestra.txt").write_text(PLANTILLA, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_lee_y_escribe_solo_en_privado(self):
        informe = pm.preparar_archivo("cliente-prueba", "privado/muestra.txt", "privado/muestra.json",
                                      {"desde": "2099-01-10", "hasta": "2099-01-11"}, "prueba", self.raiz)
        self.assertEqual(informe["conversaciones"], 2)
        self.assertTrue((self.privado / "muestra.json").is_file())
        for salida in ("muestra.json", "../muestra.json", "auditorias/muestra.json", "privado/muestra.txt"):
            with self.assertRaises((pm.ErrorMuestra, ErrorAislamiento), msg=salida):
                pm.preparar_archivo("cliente-prueba", "privado/muestra.txt", salida,
                                    {"desde": "2099-01-10", "hasta": "2099-01-11"}, "prueba", self.raiz)
        self.assertIn("### CONVERSACION", (self.privado / "muestra.txt").read_text(encoding="utf-8"))

    def test_punto_de_entrada_imprime_solo_recuentos(self):
        import io
        from contextlib import redirect_stdout
        from unittest import mock
        salida = io.StringIO()
        real = pm.preparar_archivo
        with mock.patch.object(pm, "preparar_archivo", lambda *a: real(*a, raiz=self.raiz)), redirect_stdout(salida):
            codigo = pm.main(["cliente-prueba", "privado/muestra.txt", "privado/muestra.json",
                              "2099-01-10", "2099-01-11", "prueba"])
        self.assertEqual(codigo, 0)
        self.assertEqual(json.loads(salida.getvalue())["conversaciones"], 2)
        for dato in DATOS_PERSONALES + ("arroces", "Jorge", "Luis"):
            self.assertNotIn(dato, salida.getvalue())


if __name__ == "__main__":
    unittest.main()
