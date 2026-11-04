"""Coherencia de docs/playbooks.md con la tabla TIPOS del router (ADR 0013, R5)."""
import re
import unittest

from base import RAIZ, REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL
from botops.router import TIPOS

PLAYBOOKS = RAIZ / "docs" / "playbooks.md"
REGISTRO = RAIZ / "tareas" / "registro.md"
SOLO_PREPARA = "solo se prepara"
EXTERNOS = ("publicar", "enviar", "revertir")


def secciones(texto):
    """Devuelve {encabezado: cuerpo} para cada `## encabezado`."""
    partes = re.split(r"^## +(.+?)\s*$", texto, flags=re.M)
    return {partes[i]: partes[i + 1] for i in range(1, len(partes), 2)}


class Playbooks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texto = PLAYBOOKS.read_text(encoding="utf-8")
        cls.secciones = secciones(cls.texto)

    def test_cada_tipo_tiene_seccion(self):
        for tipo in TIPOS:
            with self.subTest(tipo=tipo):
                self.assertIn(tipo, self.secciones)

    def test_no_hay_secciones_de_tipos_inexistentes(self):
        self.assertEqual(sorted(self.secciones), sorted(TIPOS))

    def test_skill_y_agentes_aparecen_en_su_seccion(self):
        for tipo, d in TIPOS.items():
            cuerpo = self.secciones.get(tipo, "")
            nombres = ([d["skill"]] if d["skill"] else []) + list(d["agentes"])
            for nombre in nombres:
                with self.subTest(tipo=tipo, nombre=nombre):
                    self.assertIn(f"`{nombre}`", cuerpo)

    def test_externos_solo_se_preparan(self):
        for tipo in EXTERNOS:
            with self.subTest(tipo=tipo):
                self.assertIn(SOLO_PREPARA, self.secciones.get(tipo, "").lower())

    def test_cada_seccion_tiene_criterio_y_artefacto(self):
        for tipo in TIPOS:
            cuerpo = self.secciones.get(tipo, "")
            with self.subTest(tipo=tipo):
                self.assertIn("**Terminado cuando**", cuerpo)
                self.assertIn("**Artefacto**", cuerpo)
                self.assertIn("**Entrada**", cuerpo)

    @unittest.skipUnless(REPO_PRINCIPAL, MOTIVO_REPO_PRINCIPAL)
    def test_pendientes_citados_existen_en_el_registro(self):
        registro = REGISTRO.read_text(encoding="utf-8")
        existentes = set(re.findall(r"^\| ([UP]\d+) \|", registro, flags=re.M))
        citados = set(re.findall(r"\b([UP]\d+)\b", self.texto))
        self.assertTrue(citados)
        self.assertEqual(citados - existentes, set())


if __name__ == "__main__":
    unittest.main()
