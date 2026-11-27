"""Hook UserPromptSubmit del orquestador de bots (skill construir-bot)."""
import json
import subprocess
import sys
import unittest

from base import RAIZ, politica
from botops.router import enrutar

sys.path.insert(0, str(RAIZ / "herramientas" / "hooks"))
import orquestar_hook  # noqa: E402

CLIENTES = ["cliente-alfa", "cliente-beta"]
POLITICAS = {c: politica(c) for c in CLIENTES}
HOOK = RAIZ / "herramientas" / "hooks" / "orquestar_hook.py"


def enrutar_sintetico(pedido):
    return enrutar(pedido, clientes=CLIENTES, politicas=POLITICAS)


class Contexto(unittest.TestCase):
    def test_construir_un_bot_activa_el_orquestador(self):
        for pedido in ("Diseña el chatbot nuevo de cliente-alfa",
                       "Crea un bot para cliente-beta que tome pedidos",
                       "rediseño del bot de cliente-alfa",
                       "Orquesta el bot de cliente-beta"):
            with self.subTest(pedido=pedido):
                texto = orquestar_hook.contexto(pedido, enrutar_sintetico)
                self.assertIn("construir-bot", texto)
                self.assertIn("arquitecto-bot", texto)
                self.assertIn("no se toca el bot real", texto)

    def test_otros_pedidos_no_añaden_nada(self):
        for pedido in ("Haz una auditoría del bot de cliente-alfa",
                       "Audita las conversaciones de cliente-beta",
                       "Investiga qué permite la API de LucidBot",
                       "", "   "):
            with self.subTest(pedido=pedido):
                self.assertEqual(orquestar_hook.contexto(pedido, enrutar_sintetico), "")

    def test_sin_cliente_pide_preguntarlo(self):
        texto = orquestar_hook.contexto("Arma un bot para atender pedidos", enrutar_sintetico)
        self.assertIn("sin identificar", texto)


class Proceso(unittest.TestCase):
    def ejecutar(self, entrada):
        return subprocess.run([sys.executable, str(HOOK)], input=entrada, capture_output=True,
                              text=True, encoding="utf-8", timeout=60)

    def test_entrada_invalida_no_bloquea(self):
        r = self.ejecutar("esto no es json")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "")

    def test_salida_es_json_de_userpromptsubmit(self):
        r = self.ejecutar(json.dumps({"prompt": "Diseña un chatbot nuevo para atender pedidos"}))
        self.assertEqual(r.returncode, 0)
        datos = json.loads(r.stdout)
        self.assertEqual(datos["hookSpecificOutput"]["hookEventName"], "UserPromptSubmit")
        self.assertIn("construir-bot", datos["hookSpecificOutput"]["additionalContext"])


if __name__ == "__main__":
    unittest.main()
