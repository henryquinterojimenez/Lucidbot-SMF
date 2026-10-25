"""P32 (R-20261025-02): los agentes no ejecutan las decisiones de la persona sobre avisos.

Eventos simulados de PreToolUse: ninguna prueba ejecuta un comando ni toca el estado real del supervisor.
"""
import unittest

import base  # noqa: F401 - añade herramientas/hooks a sys.path
from proteger import evaluar

R = "C:/proyecto"


def shell(cmd, herramienta="Bash"):
    return evaluar({"tool_name": herramienta, "tool_input": {"command": cmd}}, R)


class DecisionesDeLaPersona(unittest.TestCase):
    def test_comandos_de_la_cli_bloqueados(self):
        for cmd in (
            'python herramientas/botops/cli.py supervisor conciliar-aviso R-20991231-01 enviado --quien "X" --evidencia "y"',
            "python herramientas/botops/cli.py supervisor reenviar-aviso R-20991231-01 --quien X --motivo y",
            "python herramientas/botops/cli.py supervisor confirmar-recepcion R-20991231-01 --quien X --evidencia y",
            "cd repo && python herramientas/botops/cli.py SUPERVISOR Confirmar-Recepcion R-20991231-01",
            'python herramientas/botops/cli.py supervisor "confirmar-recepcion" R-20991231-01',
            # Variantes de la evaluación (A1): opciones antes de la acción, «--», comillas partidas, escapes.
            "python herramientas/botops/cli.py supervisor --quien Henry conciliar-aviso R-1 enviado --evidencia x",
            "python herramientas/botops/cli.py supervisor --acepto-duplicado reenviar-aviso R-1 --quien H --motivo m",
            "python herramientas/botops/cli.py supervisor --evidencia=x confirmar-recepcion R-1 --quien H",
            "python herramientas/botops/cli.py supervisor -- conciliar-aviso R-1 enviado",
            'python herramientas/botops/cli.py supervisor concil"iar"-aviso R-1 enviado',
            "python herramientas/botops/cli.py supervisor conciliar\\-aviso R-1 enviado",
            "python herramientas/botops/cli.py supervisor confirmar-recepci`on R-1",
            "A=conciliar-aviso; python herramientas/botops/cli.py supervisor $A R-1 enviado",
            "python herramientas/botops/cli.py supervisor $(echo conciliar-aviso) R-1 enviado",
            "echo conciliar-aviso | xargs python herramientas/botops/cli.py supervisor",
        ):
            for herramienta in ("Bash", "PowerShell"):
                self.assertIn("lo ejecuta Henry", shell(cmd, herramienta) or "", cmd)

    def test_llamadas_directas_bloqueadas(self):
        for cmd in (
            'python -c "from botops.supervisor import Supervisor; Supervisor().confirmar_recepcion(\'R\', \'H\', \'e\')"',
            "python - <<'EOF'\ns.conciliar_aviso(r, 'enviado', 'H', 'e')\nEOF",
            'python -c "s.reenviar_aviso (r, q, m)"',
            "python -c \"from botops import cli; cli.main(['supervisor', 'confirmar-recepcion', 'R-1'])\"",
            "python -c \"getattr(s, 'confirmar_recepcion')('R', 'H', 'e')\"",
            'python -c "f = S.confirmar_recepcion; f(r, q, e)"',
        ):
            self.assertIn("lo ejecuta Henry", shell(cmd) or "", cmd)

    def test_lectura_y_otras_acciones_permitidas(self):
        for cmd in (
            "python herramientas/botops/cli.py supervisor aviso R-20991231-01",
            "python herramientas/botops/cli.py supervisor estado",
            "grep -n confirmar_recepcion herramientas/botops/supervisor.py",
            "grep -n 'conciliar-aviso' docs/propuestas/aviso-correo.md",
            'grep -n "def confirmar_recepcion(" herramientas/botops/supervisor.py',
            "python -m unittest discover -s pruebas",
        ):
            self.assertIsNone(shell(cmd), cmd)

    def test_limite_declarado_nombres_construidos_por_partes(self):
        # Coincidencia de texto: un nombre armado por partes no se ve (límite documentado, no un control).
        for cmd in ("python -c \"getattr(s, 'confirmar_' + 'recepcion')\"",
                    "v=conciliar; python herramientas/botops/cli.py supervisor ${v}-aviso R-1 enviado",
                    "python herramientas/botops/cli.py supervisor $(printf '%s-aviso' conciliar) R-1 enviado"):
            self.assertIsNone(shell(cmd), cmd)

    def test_grep_con_tuberia_o_lectura_amplia_sigue_bloqueado(self):
        for cmd in ("grep -rn confirmar_recepcion . | head", "sed -n '/def conciliar_aviso(/,+5p' x.py"):
            self.assertIn("lo ejecuta Henry", shell(cmd) or "", cmd)


if __name__ == "__main__":
    unittest.main()
