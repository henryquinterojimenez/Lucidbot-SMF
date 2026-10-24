"""Proveedor de secretos intercambiable (ADR 0009) y plantilla .env.example."""
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from base import RAIZ, politica
from botops.aislamiento import ErrorAislamiento, credencial
from botops.secretos import leer_archivo_env, proveedor_por_defecto


class ArchivoEnv(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        (self.raiz / ".env").write_text(
            "# comentario\n\nCLIENTEALFA_LUCIDBOT_TOKEN=\"tok-archivo\"\n"
            "export CLIENTEBETA_LUCIDBOT_TOKEN='tok-beta'\nLINEA_SIN_IGUAL\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_lee_claves_y_quita_comillas(self):
        datos = leer_archivo_env(self.raiz / ".env")
        self.assertEqual(datos, {"CLIENTEALFA_LUCIDBOT_TOKEN": "tok-archivo",
                                 "CLIENTEBETA_LUCIDBOT_TOKEN": "tok-beta"})

    def test_archivo_inexistente_no_falla(self):
        self.assertEqual(leer_archivo_env(self.raiz / "no-existe"), {})

    def test_proceso_tiene_prioridad_sobre_archivo(self):
        p = proveedor_por_defecto(self.raiz, {"CLIENTEALFA_LUCIDBOT_TOKEN": "tok-proceso"})
        self.assertEqual(p.get("CLIENTEALFA_LUCIDBOT_TOKEN"), "tok-proceso")

    def test_credencial_desde_archivo_respeta_prefijo(self):
        p = proveedor_por_defecto(self.raiz, {})
        self.assertEqual(credencial(politica("cliente-alfa"), "LUCIDBOT_TOKEN", p), "tok-archivo")
        # Pedir la del otro cliente con su prefijo sigue leyendo la propia (inexistente).
        with self.assertRaises(ErrorAislamiento):
            credencial(politica("cliente-alfa"), "CLIENTEBETA_LUCIDBOT_TOKEN", p)

    def test_origen_entorno_ignora_archivo(self):
        p = proveedor_por_defecto(self.raiz, {"BOTOPS_SECRETOS": "entorno"})
        self.assertIsNone(p.get("CLIENTEALFA_LUCIDBOT_TOKEN"))

    def test_origen_desconocido_falla(self):
        with self.assertRaises(ValueError):
            proveedor_por_defecto(self.raiz, {"BOTOPS_SECRETOS": "magia"})

    def test_error_no_expone_valor(self):
        p = proveedor_por_defecto(self.raiz, {})
        try:
            credencial(politica("cliente-gamma"), "LUCIDBOT_TOKEN", p)
        except ErrorAislamiento as e:
            self.assertNotIn("tok-", str(e))


class Plantilla(unittest.TestCase):
    # La plantilla la crea una persona (P10); settings.json la exceptúa con Read(!.env.example).
    @unittest.skipUnless((RAIZ / ".env.example").is_file(), "plantilla aún no creada (P10)")
    def test_plantilla_solo_valores_ficticios(self):
        texto = (RAIZ / ".env.example").read_text(encoding="utf-8")
        for linea in texto.splitlines():
            m = re.match(r"\s*#?\s*([A-Z0-9_]+)=(.*)$", linea)
            if m and m.group(1).endswith(("TOKEN", "KEY", "CLAVE", "USUARIO")):
                self.assertEqual(m.group(2).strip(), "valor-ficticio-reemplazar", m.group(1))

    def test_gitignore_excluye_env_y_admite_plantilla(self):
        lineas = (RAIZ / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn(".env", lineas)
        self.assertIn("!.env.example", lineas)

    def test_git_ignora_variantes_en_subcarpetas(self):
        # Rutas hipotéticas: git check-ignore --no-index no lee ni requiere los archivos.
        ignoradas = [".env", "a/.env", ".env.backup", "a/b/.env.mifuturo", ".env.local",
                     "clientes/x/privado/datos.json", "conocimiento/x/privado/nota.md", "cache/videos/v.mp4"]
        for ruta in ignoradas:
            r = subprocess.run(["git", "-C", str(RAIZ), "check-ignore", "-q", "--no-index", ruta])
            self.assertEqual(r.returncode, 0, f"{ruta} debería estar ignorado")
        r = subprocess.run(["git", "-C", str(RAIZ), "check-ignore", "-q", "--no-index", ".env.example"])
        self.assertEqual(r.returncode, 1, "la plantilla debe poder versionarse")


if __name__ == "__main__":
    unittest.main()
