"""Skills de terceros: integridad frente a las huellas registradas (ADR 0014)."""
import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from base import RAIZ
import validar_config as vc


def huella(texto: bytes) -> str:
    return hashlib.sha256(texto).hexdigest()


class HuellasTerceros(unittest.TestCase):
    def setUp(self):
        vc.errores.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.carpeta = Path(self.tmp.name) / "skill-x"
        self.carpeta.mkdir()
        (self.carpeta / "SKILL.md").write_bytes(b"contenido revisado\n")
        self.esperadas = {"SKILL.md": huella(b"contenido revisado\n")}

    def tearDown(self):
        self.tmp.cleanup()
        vc.errores.clear()

    def test_coincide(self):
        vc.comprobar_huellas(self.carpeta, self.esperadas)
        self.assertEqual(vc.errores, [])

    def test_archivo_modificado(self):
        (self.carpeta / "SKILL.md").write_bytes(b"contenido cambiado\n")
        vc.comprobar_huellas(self.carpeta, self.esperadas)
        self.assertTrue(any("no coincide" in e for e in vc.errores))

    def test_archivo_anadido_o_ausente(self):
        (self.carpeta / "hook.sh").write_bytes(b"echo\n")
        vc.comprobar_huellas(self.carpeta, {**self.esperadas, "LICENSE": huella(b"mit")})
        self.assertTrue(any("no registrado hook.sh" in e for e in vc.errores))
        self.assertTrue(any("falta el archivo registrado LICENSE" in e for e in vc.errores))


    def test_archivo_anidado_en_subcarpeta(self):
        (self.carpeta / "scripts").mkdir()
        (self.carpeta / "scripts" / "hook.sh").write_bytes(b"echo\n")
        vc.comprobar_huellas(self.carpeta, self.esperadas)
        self.assertTrue(any("no registrado scripts/hook.sh" in e for e in vc.errores))


class SkillsPropias(unittest.TestCase):
    def test_skill_propia_larga_sigue_siendo_error(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(vc, "RAIZ", Path(tmp)), \
                mock.patch.object(vc, "TERCEROS", Path(tmp) / "no-existe.json"):
            carpeta = Path(tmp) / ".claude" / "skills" / "skill-propia"
            carpeta.mkdir(parents=True)
            cuerpo = "\n".join(f"línea {i}" for i in range(501))
            (carpeta / "SKILL.md").write_text(
                f"---\nname: skill-propia\ndescription: {'d' * 50}\n---\n{cuerpo}\n", encoding="utf-8")
            vc.errores.clear()
            vc.avisos.clear()
            vc.validar_skills()
            self.assertTrue(any("supera 500 líneas" in e for e in vc.errores))
            vc.errores.clear()


class RepositorioReal(unittest.TestCase):
    def test_skills_n8n_registradas_y_sin_cambios(self):
        vc.errores.clear()
        terceros = vc.skills_terceros()
        # Las 15 de n8n-skills 1.37.1: 6 desde 2026-10-24 y 9 desde 2026-11-16 (P112, pedido de Henry).
        n8n = {"n8n-workflow-patterns", "n8n-node-configuration", "n8n-expression-syntax",
               "n8n-error-handling", "n8n-validation-expert", "n8n-code-javascript",
               "using-n8n-mcp-skills", "n8n-mcp-tools-expert", "n8n-multi-instance", "n8n-agents",
               "n8n-subworkflows", "n8n-binary-and-data", "n8n-code-python", "n8n-code-tool",
               "n8n-self-hosting"}
        # 4 de Superpowers 7.0.2 desde 2026-12-01 (pedido de Henry; incorporacion-2026-12-01.md).
        superpowers = {"systematic-debugging", "test-driven-development",
                       "verification-before-completion", "receiving-code-review"}
        self.assertEqual(set(terceros), n8n | superpowers)
        for nombre in n8n | superpowers:
            self.assertIn("LICENSE", terceros[nombre])
            if nombre in n8n:
                self.assertIn("NOTICES", terceros[nombre])
            vc.comprobar_huellas(RAIZ / ".claude" / "skills" / nombre, terceros[nombre])
        self.assertEqual(vc.errores, [])

    def test_sin_hooks_ni_ejecutables(self):
        for archivo in (RAIZ / ".claude" / "skills").glob("*n8n-*/**/*"):
            self.assertNotIn(archivo.suffix, {".sh", ".js", ".py", ".json"}, archivo)


if __name__ == "__main__":
    unittest.main()
