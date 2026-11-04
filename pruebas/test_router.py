"""Router de tareas en lenguaje natural (ADR 0013) con pedidos sintéticos."""
import json
import unittest

from base import DATOS, politica, REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL
from botops.router import TIPOS, enrutar

CLIENTES = ["cliente-alfa", "cliente-beta"]
POLITICAS = {c: politica(c) for c in CLIENTES}
CASOS = json.loads((DATOS / "pedidos-router.json").read_text(encoding="utf-8"))["casos"]


def ruta(pedido):
    return enrutar(pedido, clientes=CLIENTES, politicas=POLITICAS)


class CasosSinteticos(unittest.TestCase):
    def test_casos(self):
        for caso in CASOS:
            with self.subTest(pedido=caso["pedido"]):
                r = ruta(caso["pedido"])
                self.assertEqual(r.accion, caso["accion"], r.a_dict())
                if "cliente" in caso:
                    self.assertEqual(r.cliente, caso["cliente"])
                if "tipos" in caso:
                    self.assertEqual(r.tipos, caso["tipos"])
                if "plan" in caso:
                    self.assertEqual(r.mostrar_plan, caso["plan"])
                for s in caso.get("skills", []):
                    self.assertIn(s, r.skills)
                for t in caso.get("aprobacion", []):
                    self.assertTrue(any(x.startswith(t) for x in r.requiere_aprobacion), r.requiere_aprobacion)


class Reglas(unittest.TestCase):
    def test_duracion_o_pasos_no_piden_aprobacion(self):
        r = ruta("Audita durante todo el mes, en muchos pasos y con varias fases, las conversaciones de cliente-alfa")
        self.assertEqual(r.accion, "ejecutar")
        self.assertEqual(r.preguntas, [])
        self.assertEqual(r.requiere_aprobacion, [])

    def test_preparar_informe_no_es_enviarlo(self):
        r = ruta("Prepara el informe de cliente-alfa")
        self.assertEqual((r.accion, r.requiere_aprobacion), ("ejecutar", []))
        r = ruta("Envía el informe a cliente-alfa")
        self.assertTrue(r.requiere_aprobacion)
        self.assertIn("informar", r.skills)  # la parte local (preparar) sí se hace

    def test_externo_nunca_permitido_en_etapa_actual(self):
        for pedido in ("Publica el cambio en el bot de cliente-alfa", "Revierte la versión de cliente-beta",
                       "Envía un mensaje a los clientes de cliente-alfa"):
            r = ruta(pedido)
            self.assertTrue(r.requiere_aprobacion, pedido)
            self.assertIn("requiere nivel 3", " ".join(r.requiere_aprobacion), pedido)

    def test_datos_reales_bloquean_y_no_se_pregunta_para_saltarlo(self):
        r = ruta("Audita las conversaciones reales de cliente-alfa")
        self.assertEqual(r.accion, "bloqueado")
        self.assertTrue(any("sintéticos" in x for x in r.restricciones))

    def test_datos_de_cliente_recuerdan_restriccion(self):
        r = ruta("Audita las conversaciones de cliente-alfa")
        self.assertTrue(any("sintéticos" in x for x in r.restricciones))

    def test_permisos_o_gasto_preguntan(self):
        for pedido in ("Conecta con n8n de producción usando el token", "Contratar un plan mayor para el análisis",
                       "Instala Watch"):
            self.assertIn(ruta(pedido).accion, ("preguntar", "bloqueado"), pedido)

    def test_comprobar_no_se_confunde_con_comprar(self):
        r = ruta("Inspecciona y comprueba en la cuenta de cliente-alfa las capacidades")
        self.assertEqual(r.accion, "ejecutar", r.a_dict())

    def test_alias_de_cliente_sin_tildes_ni_guiones(self):
        for pedido in ("audita los chats de Cliente Alfa", "audita los chats de clientealfa",
                       "audita los chats de CLIENTE-ALFA"):
            self.assertEqual(ruta(pedido).cliente, "cliente-alfa", pedido)

    def test_modelo_mas_alto_de_los_tipos(self):
        self.assertEqual(ruta("Prueba la propuesta de cliente-alfa").modelo_propuesto, "opus")
        self.assertEqual(ruta("Investiga la documentación de LucidBot").modelo_propuesto, "sonnet")

    def test_tabla_coherente_con_agentes_y_skills(self):
        from base import RAIZ
        agentes = {p.stem for p in (RAIZ / ".claude" / "agents").glob("*.md")}
        skills = {p.parent.name for p in (RAIZ / ".claude" / "skills").glob("*/SKILL.md")}
        for nombre, d in TIPOS.items():
            self.assertTrue(set(d["agentes"]) <= agentes, nombre)
            if d["skill"]:
                self.assertIn(d["skill"], skills, nombre)

    @unittest.skipUnless(REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL)
    def test_clientes_reales_del_repositorio(self):
        r = enrutar("Audita los chats de Mi Futuro")
        self.assertEqual(r.cliente, "mi-futuro")
        self.assertEqual(r.accion, "ejecutar")



class CoherenciaPlaybooks(unittest.TestCase):
    """Correcciones detectadas al escribir docs/playbooks.md (T-20261024-09)."""

    def test_segmentacion_trabaja_con_datos_sinteticos(self):
        r = enrutar("Segmenta los contactos de cliente-alfa", ["cliente-alfa"], POLITICAS)
        self.assertTrue(any("sintéticos" in x for x in r.restricciones))

    def test_skills_solo_de_persona(self):
        r = enrutar("Publica la propuesta en el bot de cliente-alfa", ["cliente-alfa"], POLITICAS)
        self.assertTrue(any("preparar-publicacion solo la invoca una persona" in x for x in r.restricciones))

    def test_revertir_tambien_es_de_persona(self):
        r = enrutar("Revierte la version de cliente-alfa", ["cliente-alfa"], POLITICAS)
        self.assertTrue(any("revertir solo la invoca una persona" in x for x in r.restricciones))

    def test_integracion_de_un_cliente_pregunta_cual(self):
        for pedido in ("Crea un webhook de n8n para el bot del cliente",
                       "Crea un conector n8n para el CRM de un cliente"):
            r = enrutar(pedido, ["cliente-alfa", "cliente-beta"], POLITICAS)
            self.assertEqual((r.accion, r.cliente), ("preguntar", None), pedido)
        r = enrutar("Investiga el conector de n8n", ["cliente-alfa"], POLITICAS)
        self.assertEqual(r.accion, "ejecutar")
        r = enrutar("Crea un webhook de n8n para el bot de cliente-alfa", ["cliente-alfa"], POLITICAS)
        self.assertEqual((r.accion, r.cliente), ("ejecutar", "cliente-alfa"))

    def test_enviar_tiene_responsable_del_borrador(self):
        self.assertEqual(TIPOS["enviar"]["agentes"], ["director"])

if __name__ == "__main__":
    unittest.main()
