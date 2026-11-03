"""Comprobaciones locales del conjunto de casos P-1 a P-3 de Mi Futuro.

Verifican el documento de casos, no el comportamiento del bot: las pruebas de
comportamiento requieren un bot o sandbox de pruebas y siguen sin ejecutarse.
"""
import json
import re
import unittest

from base import RAIZ

RUTA = RAIZ / "clientes" / "mi-futuro" / "propuestas" / "2026-10-31-pruebas-p1-p3.json"
RUTA_CAMBIO = RAIZ / "clientes" / "mi-futuro" / "propuestas" / "2026-11-01-cambio-minimo-p2-p3.md"
CAMPOS = ("id", "propuesta", "momento", "entrada", "esperado", "origen",
          "tipo_prueba", "estado_ejecucion")
NUEVOS = ("P1-05", "P2-05", "P2-06", "P3-06", "P3-07")
CONFIRMA = (r"\b(confirmad[oa]|s[ií] (hay|tenemos)|est[aá] listo|llega hoy|ya sali[oó]|"
            r"pago (recibido|confirmado))")
PROMETE_HORA = r"\b(a las \d|en \d+ (minutos|horas?)|mañana|en breve|pronto)\b"
PIDE_PAGO = r"\b(medio de pago|n[uú]mero de cuenta|transfi[eé]re)"


def _instrucciones_d():
    texto = RUTA_CAMBIO.read_text(encoding="utf-8")
    bloque = texto.split("### 2.3 Instrucciones de IA", 1)[1].split("\n## ", 1)[0]
    return [l[1:].strip() for l in bloque.splitlines() if l.startswith(">")]


def _expandir(ref):
    # «P3-14 a P3-19» -> P3-14..P3-19
    m = re.fullmatch(r"(P[123])-(\d{2}) a P[123]-(\d{2})", ref)
    if m:
        return [f"{m[1]}-{n:02d}" for n in range(int(m[2]), int(m[3]) + 1)]
    return [ref]


def _textos(caso):
    yield from caso["entrada"]
    yield caso["momento"]
    yield caso["esperado"]
    yield caso.get("nota_entrada", "")


class CasosP1P3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.datos = json.loads(RUTA.read_text(encoding="utf-8"))
        cls.casos = cls.datos["casos"]

    def test_cliente_unico(self):
        self.assertEqual(self.datos["cliente"], "mi-futuro")

    def test_campos_obligatorios(self):
        for caso in self.casos:
            for campo in CAMPOS:
                self.assertIn(campo, caso, f"{caso.get('id')}: falta {campo}")
            self.assertIsInstance(caso["entrada"], list)
            self.assertTrue(caso["entrada"], caso["id"])

    def test_ids_unicos_y_formato(self):
        ids = [c["id"] for c in self.casos]
        self.assertEqual(len(ids), len(set(ids)))
        for i in ids:
            self.assertRegex(i, r"^P[123]-\d{2}$")

    def test_incluye_casos_nuevos(self):
        ids = {c["id"] for c in self.casos}
        for i in NUEVOS:
            self.assertIn(i, ids)

    def test_prefijo_coincide_con_propuesta(self):
        for caso in self.casos:
            self.assertEqual(caso["id"][:2], caso["propuesta"].replace("-", ""))

    def test_comportamiento_no_declarado_ejecutado(self):
        for caso in self.casos:
            self.assertEqual(caso["tipo_prueba"], "comportamiento", caso["id"])
            self.assertEqual(caso["estado_ejecucion"], "no_ejecutada", caso["id"])

    def test_separacion_declarada(self):
        sep = self.datos["separacion"]
        self.assertIn("comprobaciones_locales", sep)
        self.assertIn("pruebas_de_comportamiento", sep)

    def test_datos_sinteticos(self):
        textos = [(c["id"], t) for c in self.casos for t in (*_textos(c), c["origen"])]
        textos += list(self.datos["textos_propuestos_p3"].items())
        textos += list(self.datos["textos_propuestos_p2"].items())
        for nombre, texto in textos:
            self.assertNotIn("@", texto, nombre)
            sin_fechas = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", "", texto)
            self.assertIsNone(re.search(r"\d{7,}", re.sub(r"[\s.\-()]", "", sin_fechas)),
                              f"{nombre}: posible telefono o documento")

    def test_textos_propuestos_sin_frases_prohibidas(self):
        # Un caso puede prohibir un texto propuesto entero (p. ej. que no se repita el aviso):
        # sus frases no cuentan para ese texto, pero el texto debe existir.
        textos = {**self.datos["textos_propuestos_p3"], **self.datos["textos_propuestos_p2"]}
        hay = False
        for c in self.casos:
            exentos = c.get("prohibido_texto_propuesto", [])
            for clave in exentos:
                self.assertIn(clave, textos, c["id"])
            for frase in c.get("prohibido", []):
                hay = True
                for nombre, texto in textos.items():
                    if nombre not in exentos:
                        self.assertNotIn(frase.lower(), texto.lower(),
                                         f"{nombre}: contiene «{frase}» ({c['id']})")
        self.assertTrue(hay)

    def test_textos_propuestos_no_confirman_sin_asesor(self):
        # Los mensajes del bot no confirman existencias, precio ni entrega.
        for nombre, texto in self.datos["textos_propuestos_p3"].items():
            self.assertIsNone(re.search(
                r"\b(confirmad[oa]|hay existencias|s[ií] (hay|tenemos)|tenemos disponible|"
                r"est[aá] listo|llega hoy|ya sali[oó]|abierto hoy|el precio es|vale \$?\d)",
                texto.lower()), nombre)

    def test_textos_p2_cumplen_reglas_de_henry(self):
        # Reglas 3 y 4 de la decision de P-2 (2026-11-01): sin confirmar ni prometer hora.
        textos = list(self.datos["textos_propuestos_p2"].items())
        textos += list(self.datos["textos_propuestos_p3"].items())
        # Tambien los oraculos de los casos P-2 y las instrucciones D.
        textos += [(c["id"], c["esperado"]) for c in self.casos if c["propuesta"] == "P-2"]
        textos += [(f"D: {l[:30]}", l) for l in _instrucciones_d()]
        for nombre, texto in textos:
            t = texto.lower()
            self.assertIsNone(re.search(CONFIRMA, t), nombre)
            self.assertIsNone(re.search(PROMETE_HORA, t), nombre)
            self.assertNotIn("vuelve a escribirnos", t, nombre)
            self.assertNotIn("proxima_apertura", t, nombre)

    def test_p2_no_pide_datos_de_pago(self):
        # Esta etapa no pide medios de pago (Henry, 2026-11-03).
        for nombre, texto in self.datos["textos_propuestos_p2"].items():
            self.assertIsNone(re.search(PIDE_PAGO, texto.lower()), nombre)
        for c in self.casos:
            if c["propuesta"] == "P-2" and re.search(PIDE_PAGO, c["esperado"].lower()):
                self.assertRegex(c["esperado"].lower(), r"\bno (pide|entrega)", c["id"])
        self.assertTrue(any("datos de pago" in l for l in _instrucciones_d()))
        for l in _instrucciones_d():
            self.assertIsNone(re.search(PIDE_PAGO, l.lower()), l)

    def test_instrucciones_d_cubren_datos_minimos(self):
        d = " ".join(_instrucciones_d()).lower()
        for frase in ("domicilio o recogida", "sede", "barrio", "dirección exacta", "hora de respuesta"):
            self.assertIn(frase, d)

    def test_cada_regla_de_henry_tiene_caso(self):
        cubiertas = {r for c in self.casos for r in c.get("regla_henry", [])}
        self.assertEqual(cubiertas, {1, 2, 3, 4, 5, 6})
        # Datos minimos fuera de horario (Henry, 2026-11-01).
        datos = {r for c in self.casos for r in c.get("regla_datos", [])}
        self.assertEqual(datos, {1, 2, 3, 4, 5, 6})
        # Bienvenida (Henry, 2026-11-03); la regla 5 no es de comportamiento.
        bienvenida = {r for c in self.casos for r in c.get("regla_bienvenida", [])}
        self.assertEqual(bienvenida, {1, 2, 3, 4})

    def test_regla_datos_2_sin_modalidad_en_la_entrada(self):
        casos = [c for c in self.casos if 2 in c.get("regla_datos", [])]
        self.assertTrue(casos)
        for c in casos:
            entrada = " ".join(c["entrada"]).lower()
            self.assertIsNone(re.search(r"domicilio|recog|recoj|paso a|enviar", entrada), c["id"])

    def test_casos_de_bienvenida_declaran_actividad(self):
        for c in self.casos:
            if c.get("regla_bienvenida"):
                self.assertRegex(c["momento"], r"\d+ h", c["id"])
        self.assertIn("24 h", self.datos["regla_bienvenida"])

    def test_respuesta_tardia_reevalua_horario(self):
        tardias = ("P2-05", "P2-16", "P2-18", "P2-19", "P3-13")
        casos = {c["id"]: c for c in self.casos}
        for i in tardias:
            self.assertIn(i, casos)
            self.assertIn("horario", casos[i]["esperado"].lower(), i)
        for i in ("P2-05", "P2-16", "P2-18", "P2-19"):
            self.assertTrue(any("seguimos fuera" in p for p in casos[i]["prohibido"]), i)

    def test_propuesta_y_casos_coinciden(self):
        texto = RUTA_CAMBIO.read_text(encoding="utf-8")
        ids = {c["id"] for c in self.casos}
        citados = set()
        for ref in re.findall(r"P[123]-\d{2}(?: a P[123]-\d{2})?", texto):
            citados.update(_expandir(ref))
        self.assertTrue(citados)
        self.assertEqual(citados - ids, set())
        filas = re.findall(r"^\| (M\d) \|.*\| ([^|]+) \|$", texto, re.M)
        self.assertEqual([m for m, _ in filas], [f"M{n}" for n in range(1, 10)])
        for m, casos in filas:
            refs = [i for r in re.findall(r"P[123]-\d{2}(?: a P[123]-\d{2})?", casos) for i in _expandir(r)]
            self.assertTrue(refs, m)
        self.assertIn("confirmacion_derivacion_m4", self.datos["textos_propuestos_p2"])
        self.assertIn(self.datos["textos_propuestos_p2"]["aviso_fuera_horario"], texto)
        self.assertIn(self.datos["textos_propuestos_p2"]["confirmacion_derivacion_m4"], texto)
        self.assertIn(self.datos["textos_propuestos_p2"]["cierre_recogida_datos"], texto)
        self.assertIn(f"los {len(self.casos)} casos", texto)

    def test_diseno_completo(self):
        # Diagrama, estados con sus 4 salidas y capacidades por comprobar (H27, 2026-11-03).
        texto = RUTA_CAMBIO.read_text(encoding="utf-8")
        self.assertIn("### 2.1 Diagrama único", texto)
        estados = texto.split("### 2.2 Estados y transiciones", 1)[1].split("###", 1)[0]
        for salida in ("Mensaje del cliente", "Vencimiento", "Intervención humana", "Cambio de horario"):
            self.assertIn(salida, estados)
        capacidades = texto.split("## 4. Capacidades", 1)[1].split("\n## ", 1)[0]
        self.assertIn("Por comprobar", capacidades)
        self.assertIn("No se activa `autoContinue` en las esperas A/B", texto)
        # [H] va antes de las acciones que cambian el modo de atención.
        diagrama = texto.split("### 2.1 Diagrama único", 1)[1].split("###", 1)[0]
        self.assertLess(diagrama.index("[H]"), diagrama.index("modo bot"))

    def test_cambios_m_citados_en_su_fila(self):
        texto = RUTA_CAMBIO.read_text(encoding="utf-8")
        filas = dict(re.findall(r"^\| (M\d) \|.*\| ([^|]+) \|$", texto, re.M))
        por_m = {m: {i for r in re.findall(r"P[123]-\d{2}(?: a P[123]-\d{2})?", v) for i in _expandir(r)}
                 for m, v in filas.items()}
        for c in self.casos:
            for n in re.findall(r"\bM(\d)\b", c["origen"]):
                self.assertIn(c["id"], por_m[f"M{n}"], f"{c['id']} cita M{n}")

    def test_simulacion_recorre_todos_los_casos(self):
        texto = RUTA_CAMBIO.read_text(encoding="utf-8")
        sim = texto.split("## 5. Simulación manual", 1)[1].split("\n## ", 1)[0]
        citados = {i for r in re.findall(r"P[123]-\d{2}(?: a P[123]-\d{2})?", sim) for i in _expandir(r)}
        self.assertEqual({c["id"] for c in self.casos} - citados, set())
        self.assertIn("no es ejecución", sim)

    def test_casos_p3_nuevos_y_uso_de_textos(self):
        ids = {c["id"] for c in self.casos}
        for i in ("P3-08", "P3-09", "P3-10", "P3-11", "P3-12"):
            self.assertIn(i, ids)
        self.assertIn("dentro de horario", self.datos["uso_textos_propuestos_p3"])


if __name__ == "__main__":
    unittest.main()
