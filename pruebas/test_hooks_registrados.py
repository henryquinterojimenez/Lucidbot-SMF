"""Todo script referenciado en .claude/settings.json (hooks) y .mcp.json existe en el repositorio.

Si falta un script de hook, Claude Code bloquea el prompt del usuario. Por eso un script referenciado
nunca se renombra, mueve ni borra sin que una persona actualice antes settings.json (CLAUDE.md).
Ejecutar: python -m unittest discover -s pruebas -p test_hooks_registrados.py
"""
import json
import re
import unittest

from base import RAIZ

SETTINGS = RAIZ / ".claude" / "settings.json"
MCP = RAIZ / ".mcp.json"
# Rutas del repositorio dentro de un comando: con $CLAUDE_PROJECT_DIR/ o relativas a herramientas/.
RUTA = re.compile(r"(?:\$\{?CLAUDE_PROJECT_DIR\}?/)?((?:herramientas|\.claude)/[^\s\"']+\.(?:py|sh|ps1|js))")


def comandos_de_hooks(settings: dict) -> list[str]:
    """Todos los `command` de todos los eventos de hooks."""
    salida = []
    for grupos in settings.get("hooks", {}).values():
        for grupo in grupos:
            for hook in grupo.get("hooks", []):
                if hook.get("type") == "command":
                    salida.append(hook.get("command", ""))
    return salida


def rutas_citadas(texto: str) -> list[str]:
    return RUTA.findall(texto)


class HooksRegistrados(unittest.TestCase):
    def test_settings_es_json_valido(self):
        json.loads(SETTINGS.read_text(encoding="utf-8"))

    def test_cada_hook_apunta_a_un_script_que_existe(self):
        comandos = comandos_de_hooks(json.loads(SETTINGS.read_text(encoding="utf-8")))
        self.assertTrue(comandos, "settings.json no registra ningún hook")
        for comando in comandos:
            rutas = rutas_citadas(comando)
            with self.subTest(comando=comando):
                self.assertTrue(rutas, "el comando no cita ningún script del repositorio")
                for ruta in rutas:
                    self.assertTrue((RAIZ / ruta).is_file(), f"falta el script del hook: {ruta}")

    def test_scripts_de_mcp_existen(self):
        if not MCP.is_file():
            self.skipTest("sin .mcp.json")
        servidores = json.loads(MCP.read_text(encoding="utf-8")).get("mcpServers", {})
        for nombre, conf in servidores.items():
            for ruta in rutas_citadas(" ".join([conf.get("command", "")] + list(conf.get("args", [])))):
                with self.subTest(servidor=nombre):
                    self.assertTrue((RAIZ / ruta).is_file(), f"falta el script del servidor MCP: {ruta}")


class Extraccion(unittest.TestCase):
    def test_extrae_rutas_con_y_sin_variable(self):
        self.assertEqual(rutas_citadas('python "$CLAUDE_PROJECT_DIR/herramientas/hooks/proteger.py"'),
                         ["herramientas/hooks/proteger.py"])
        self.assertEqual(rutas_citadas("herramientas/botops/lanzar_mcp_n8n.py --modo x"),
                         ["herramientas/botops/lanzar_mcp_n8n.py"])
        self.assertEqual(rutas_citadas("echo hola"), [])

    def test_un_script_inexistente_se_detecta(self):
        conf = {"hooks": {"UserPromptSubmit": [{"hooks": [
            {"type": "command", "command": 'python "$CLAUDE_PROJECT_DIR/herramientas/hooks/no_existe_xyz.py"'}]}]}}
        ruta = rutas_citadas(comandos_de_hooks(conf)[0])[0]
        self.assertFalse((RAIZ / ruta).is_file())


if __name__ == "__main__":
    unittest.main()
