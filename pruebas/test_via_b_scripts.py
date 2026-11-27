"""Comprobación estática de los scripts de consola de la vía B (conectores/lucidbot/via-b).

No ejecuta JavaScript ni toca la red: verifica que cada script solo declare
operaciones de lectura, tenga la puerta de cuenta y no saque texto de mensajes.
"""
import re
import unittest

from base import RAIZ

CARPETA = RAIZ / "conectores" / "lucidbot" / "via-b"
LECTURAS = {"users/get", "conversations/get", "analytics/inbox"}
# Campos que no pueden estar entre los que un script conserva de un mensaje.
CAMPOS_PROHIBIDOS = {"text", "message", "msg", "body", "content", "caption", "name", "phone", "email"}


class ScriptsViaB(unittest.TestCase):
    def setUp(self):
        self.scripts = sorted(CARPETA.glob("*.js"))
        if not self.scripts:
            self.skipTest("sin scripts de la vía B")

    def _lista(self, texto, nombre):
        m = re.search(nombre + r"\s*=\s*\[([^\]]*)\]", texto)
        self.assertIsNotNone(m, f"falta la lista {nombre}")
        return set(re.findall(r'"([^"]+)"', m.group(1)))

    def test_solo_operaciones_de_lectura(self):
        for ruta in self.scripts:
            with self.subTest(script=ruta.name):
                texto = ruta.read_text(encoding="utf-8")
                self.assertLessEqual(self._lista(texto, "OPERACIONES_PERMITIDAS"), LECTURAS)
                # Toda solicitud pasa por pedir(), que valida la lista: un solo fetch en el archivo.
                self.assertEqual(len(re.findall(r"\bfetch\(", texto)), 1)
                self.assertIn("OPERACIONES_PERMITIDAS.includes", texto)
                for op1 in re.findall(r'op1:\s*"([^"]+)"', texto):
                    self.assertIn(op1, {"get", "inbox"}, f"op1 inesperado: {op1}")

    def test_puerta_de_cuenta(self):
        for ruta in self.scripts:
            with self.subTest(script=ruta.name):
                texto = ruta.read_text(encoding="utf-8")
                self.assertIn("CUENTA_ESPERADA", texto)
                self.assertRegex(texto, r'get\("acc"\)')
                self.assertIn("cuenta_coincide", texto)
                # La cuenta la escribe la persona al ejecutar: ningún script lleva fija la de un cliente.
                self.assertNotRegex(texto, r'CUENTA_ESPERADA\s*=\s*["\']\d')
                self.assertRegex(texto, r"CUENTA_ESPERADA\s*=\s*\(?\s*(prompt|preguntar)\(")

    def test_sin_parametros_de_cliente_fijos(self):
        texto = (CARPETA / "censo_metadatos.js").read_text(encoding="utf-8")
        self.assertNotRegex(texto, r'PREFIJO_ARCHIVO\s*=\s*["\']')
        self.assertNotRegex(texto, r'(DESDE|HASTA)\s*=\s*["\'`]\d{4}-')

    def test_no_conserva_texto_ni_datos_de_contacto(self):
        for ruta in self.scripts:
            with self.subTest(script=ruta.name):
                texto = ruta.read_text(encoding="utf-8")
                self.assertEqual(self._lista(texto, "CAMPOS_MENSAJE") & CAMPOS_PROHIBIDOS, set())
                self.assertNotIn("localStorage", texto)
                # El contacto de prueba lo escribe la persona al ejecutar: ni fijo en el archivo ni en la salida.
                self.assertNotRegex(texto, r"CONTACTO_ID\s*=")
                for linea in texto.splitlines():
                    if "console.log" in linea or linea.strip().startswith("resultado."):
                        self.assertNotIn("buscado", linea, linea.strip()[:60])
                        self.assertNotIn("idContacto", linea, linea.strip()[:60])
                self.assertNotIn("document.cookie", texto)


if __name__ == "__main__":
    unittest.main()
