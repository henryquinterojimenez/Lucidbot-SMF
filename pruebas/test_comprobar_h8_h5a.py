"""Comprobador simulado de H8 y H5-A: configuración leída y eventos inventados, sin conectores."""
import json
import re
import unittest

from base import RAIZ
import comprobar_h8_h5a as c


def guia_aplicada(settings_texto: str) -> dict:
    """Aplica en memoria los tres bloques de la guía, como lo haría Henry."""
    guia = (RAIZ / "docs" / "propuestas" / "guia-manual-h8-h5a.md").read_text(encoding="utf-8")
    bloques = re.findall(r"```json\n(.*?)```", guia, re.S)
    for busca, reemplaza in zip(bloques[0::2], bloques[1::2]):
        assert settings_texto.count(busca) == 1, busca[:40]
        settings_texto = settings_texto.replace(busca, reemplaza)
    return json.loads(settings_texto)


class Comprobador(unittest.TestCase):
    def setUp(self):
        self.actual = (RAIZ / ".claude" / "settings.json").read_text(encoding="utf-8")

    def test_configuracion_actual(self):
        r = c.comprobar_configuracion(json.loads(self.actual))
        if "enabledPlugins" not in json.loads(self.actual):  # mientras Henry no aplique la guía
            self.assertNotEqual(r["H5-A enabledPlugins"], "completo")
            self.assertNotEqual(r["H8 matcher del hook"], "completo")
        else:  # aplicada (Henry, 2026-10-25): el archivo real tiene que estar completo en las tres partes
            self.assertEqual(r, {"H8 deny": "completo", "H8 matcher del hook": "completo",
                                 "H5-A enabledPlugins": "completo"})
            self.assertIn("mcp__claude_ai_Gmail__send_message", json.loads(self.actual)["permissions"]["deny"])

    def test_guia_aplicada_en_memoria_queda_completa(self):
        """Solo tiene sentido antes de aplicar la guía: la aplica en memoria sobre el settings.json ORIGINAL.
        Aplicada (2026-10-25), sus bloques «buscar» ya no existen en el archivo y se omite. Lo que dejaba de
        comprobarse, que el resultado quede completo, lo comprueba ahora test_configuracion_actual sobre el
        archivo real. Sigue sin comprobarse que Claude Code CARGUE esa configuración: eso solo se ve en una
        sesión nueva (comprobar_h8_h5a.py, parte 3)."""
        if "enabledPlugins" in json.loads(self.actual):
            self.skipTest("la guía ya está aplicada en settings.json; la cubre test_configuracion_actual")
        r = c.comprobar_configuracion(guia_aplicada(self.actual))
        self.assertEqual(r["H8 deny"], "completo")
        # H11 B (R-08): el aviso de ronda ya no sale por Gmail, así que send_message también se niega.
        self.assertIn("mcp__claude_ai_Gmail__send_message", c.DENY_H8)
        self.assertEqual(r["H8 matcher del hook"], "completo")
        self.assertEqual(r["H5-A enabledPlugins"], "completo")

    def test_hook_simulado(self):
        self.assertTrue(all(v == "OK" for v in c.comprobar_hook(str(RAIZ)).values()))


if __name__ == "__main__":
    unittest.main()
