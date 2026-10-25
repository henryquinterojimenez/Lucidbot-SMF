"""FP-1 (R-20261025-01): regresión del falso positivo del hook y de lo que debe seguir bloqueado.

Los comandos son texto: ninguna prueba ejecuta un comando ni toca un archivo de variables.
"""
import unittest

import base  # noqa: F401 - añade herramientas/hooks a sys.path
from proteger import evaluar

R = "C:/proyecto"
SECRETOS = "los archivos de secretos no se leen ni manipulan desde la shell"


def bash(cmd, herramienta="Bash"):
    return evaluar({"tool_name": herramienta, "tool_input": {"command": cmd}}, R)


class FalsoPositivoCorregido(unittest.TestCase):
    """El caso concreto de R-08: un grep sobre código fuente cuyo patrón nombra el archivo."""

    def test_grep_del_bloqueo_de_r08(self):
        self.assertIsNone(bash('grep -n "\\.env\\|interruptor" herramientas/hooks/proteger.py '
                               'herramientas/botops/aviso_correo.py'))

    def test_variantes_del_mismo_grep(self):
        for cmd in ("grep -n '.env' herramientas/botops/secretos.py",
                    "grep -nE 'privado/|secretos/' docs/arquitectura.md",
                    "grep -c -e '.env.local' -e foo pruebas/test_proteger_fp1.py",
                    "grep -n -A3 '.env' herramientas/botops/secretos.py",
                    "grep -n -C 2 -- '.env' herramientas/botops/secretos.py"):
            self.assertIsNone(bash(cmd), cmd)


class SigueBloqueado(unittest.TestCase):
    def test_leer_el_archivo_de_variables(self):
        for cmd in ("cat .env", "grep CLAVE .env", "grep -n x .env.local",
                    "grep '.env' .env", "grep -e '.env' privado/datos.txt",
                    "grep x herramientas/x.py .env", "grep -- '.env' .env"):
            self.assertEqual(bash(cmd), SECRETOS, cmd)

    def test_lectura_recursiva_o_patrones_desde_archivo(self):
        for cmd in ("grep -rn '.env' .", "grep -R '.env' herramientas", "grep -n '.env' -r herramientas",
                    "grep -d recurse '.env' herramientas", "grep -f .env herramientas/x.py",
                    "grep --include=*.py '.env' herramientas/x.py", "grep -nr '.env' herramientas"):
            self.assertEqual(bash(cmd), SECRETOS, cmd)

    def test_comodines_o_entrada_estandar(self):
        for cmd in ("grep '.env' .*", "grep '.env' herramientas/*", "grep '.env' ~/x", "grep '.env'",
                    "grep '.env' -", "grep '.env' herramientas/[a].py"):
            self.assertEqual(bash(cmd), SECRETOS, cmd)

    def test_expansion_de_la_shell_en_el_patron(self):
        # Sin comillas, bash expande comodines, llaves y ~ en CUALQUIER palabra, también en el patrón:
        # una palabra puede convertirse en varios archivos que grep leería.
        for cmd in ("grep .env* a.py", "grep -e .env* a.py", "grep {'.env',b} a.py", "grep ~/.env a.py",
                    "grep '.env' .e?v", "grep -e '.env' [.]env", "grep \\'.env .e* \\' a.py",
                    "grep \"x\"\\\".env\\\".e* a.py"):
            self.assertEqual(bash(cmd), SECRETOS, cmd)

    def test_comodines_entre_comillas_en_el_patron_no_se_expanden(self):
        for cmd in ("grep -n '.env.*' a.py", "grep -nE \"[.]env|secretos/\" a.py", "grep -n \\.env a.py"):
            self.assertIsNone(bash(cmd), cmd)

    def test_composicion_de_comandos(self):
        for cmd in ("grep '.env' a.py | sh", "grep '.env' a.py; cat .env", "grep '.env' a.py && cat x",
                    "grep '.env' a.py > salida.txt", "grep '.env' a.py < .env", "grep '.env' $(echo a.py)",
                    "grep '.env' `echo a.py`", "grep '.env' $F", "grep '.env' a.py # comentario",
                    "grep '.env' a.py\ncat .env", "grep '.env' a.py &", "grep '.env' 'a.py"):
            self.assertEqual(bash(cmd), SECRETOS, cmd)

    def test_sin_excepcion_para_interpretes_ni_scripts(self):
        for cmd in ("python -c \"print(open('.env').read())\"",
                    "python - <<'EOF'\nopen('.env')\nEOF",
                    "cat > t.py <<'EOF'\nx = '.env'\nEOF",
                    "bash -c \"grep '.env' a.py\"", "xargs grep '.env' a.py", "egrep '.env' a.py",
                    "rg '.env' a.py", "sed -n p .env", "env grep '.env' a.py", "command grep '.env' a.py"):
            self.assertEqual(bash(cmd), SECRETOS, cmd)

    def test_solo_en_bash(self):
        self.assertEqual(bash("grep -n '.env' a.py", herramienta="PowerShell"), SECRETOS)

    def test_plantilla_y_comandos_sin_mencion_sin_cambios(self):
        self.assertIsNone(bash("grep -n x .env.example"))
        self.assertIsNone(bash("grep -rn interruptor herramientas"))


if __name__ == "__main__":
    unittest.main()
