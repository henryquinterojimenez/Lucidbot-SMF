import json
import os
import subprocess
import sys
import unittest
from datetime import date

from base import RAIZ
from botops.segmentacion import estado_oportunidad, relacion, tipo_comercial
from proteger import evaluar

R = "C:/proyecto"


def ev(herramienta, **entrada):
    return {"tool_name": herramienta, "tool_input": entrada}


class TestConectores(unittest.TestCase):
    """Propuesta H8: el hook bloquea lo que envía o modifica en Gmail, Drive y Sheets."""

    def setUp(self):
        import tempfile
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = self._tmp.name
        carpeta = os.path.join(self.raiz, "tareas", "supervisor")
        os.makedirs(carpeta)
        self.estado = os.path.join(carpeta, "estado.json")
        self.poner_aviso("enviando")
        self._antes = os.environ.get("BOTOPS_AVISO_DESTINO")
        os.environ["BOTOPS_AVISO_DESTINO"] = "persona@ejemplo.test"

    def tearDown(self):
        if self._antes is None:
            os.environ.pop("BOTOPS_AVISO_DESTINO", None)
        else:
            os.environ["BOTOPS_AVISO_DESTINO"] = self._antes
        self._tmp.cleanup()

    def poner_aviso(self, estado, intentos=1):
        ronda = {"id": "R-20261024-02", "inicio": "2026-10-24T09:00:00-05:00", "fin": "2026-10-24T09:30:00-05:00",
                 "estado": "cerrada", "resultado": "finalizacion_completa", "completadas": [],
                 "autorizacion": "pedido", "limites": {"tareas_ronda": 10, "minutos_ronda": 60}, "exceso_min": 0}
        with open(self.estado, "w", encoding="utf-8") as f:
            json.dump({"version": 1, "tareas": {}, "decisiones": {}, "rondas": [ronda],
                       "avisos": {"R-20261024-02": {"estado": estado, "intentos": intentos}}}, f)
        sys.path.insert(0, os.path.join(str(RAIZ), "herramientas"))
        from botops.supervisor import Supervisor
        self.resumen = Supervisor(self.raiz).resumen("R-20261024-02")

    def aviso(self, **cambios):
        entrada = {"to": ["persona@ejemplo.test"], "subject": "[TICDS BotOps] Ronda R-20261024-02: finalizacion_completa",
                   "body": self.resumen}
        entrada.update(cambios)
        return evaluar(ev("mcp__claude_ai_Gmail__send_message", **entrada), self.raiz)

    def test_aviso_completo_por_gmail_lo_rechaza_la_politica(self):
        # H11 B: aunque cumpla todo lo demás, Gmail no declara el remitente corporativo.
        motivo = self.aviso()
        self.assertIsNotNone(motivo)
        self.assertIn("política del aviso de ronda", motivo)
        self.assertIn("remitente no autorizado", motivo)
        marcas = os.path.join(self.raiz, "tareas", "supervisor", "avisos")
        self.assertFalse(os.path.isdir(marcas) and os.listdir(marcas))  # no consume la marca del intento

    def test_asunto_con_contenido_libre_se_bloquea(self):
        for asunto in ("[TICDS BotOps] Ronda R-20261024-02: token=sk_live_ABCDEFGHIJKLMNOP1234 Juan 3001234567",
                       "[TICDS BotOps] Ronda R-20261024-02: lote completado", 123):
            self.assertIsNotNone(self.aviso(subject=asunto), asunto)

    def test_entradas_raras_bloquean(self):
        for cambios in (dict(body=123), dict(body=None), dict(to="persona@ejemplo.test"), dict(subject=None)):
            self.assertIsNotNone(self.aviso(**cambios), cambios)

    def test_contenido_distinto_del_resumen_se_bloquea(self):
        for cuerpo in ("Hola", self.resumen + "\nDato extra", self.resumen.replace("R-20261024-02", "R-20261024-03"),
                       "token=abc123 secreto"):
            self.assertIsNotNone(self.aviso(body=cuerpo), cuerpo[:30])

    def test_aviso_fuera_de_condiciones(self):
        casos = [dict(to=["otra@ejemplo.test"]), dict(to=["persona@ejemplo.test", "otra@ejemplo.test"]),
                 dict(cc=["otra@ejemplo.test"]), dict(bcc=["x@ejemplo.test"]), dict(draftId="d1"),
                 dict(attachments=[{"content": "eA=="}]), dict(replyThreadId="t1"), dict(subject="Hola"),
                 dict(subject="[TICDS BotOps] Ronda R-20261024-09: x"),
                 {"from": "otro@ejemplo.test"}, dict(replyTo="x@ejemplo.test"), dict(inReplyTo="<id>"),
                 dict(htmlBody='<img src="https://ejemplo.test/p.gif?d=dato">'), dict(includeSignature=True)]
        for cambios in casos:
            self.assertIsNotNone(self.aviso(**cambios), cambios)
        self.poner_aviso("enviado")
        self.assertIsNotNone(self.aviso())  # no se duplica
        os.environ.pop("BOTOPS_AVISO_DESTINO")
        self.poner_aviso("enviando")
        self.assertIsNotNone(self.aviso())  # sin destinatario configurado

    def test_resto_de_escrituras_bloqueadas(self):
        for nombre in ("mcp__claude_ai_Gmail__forward", "mcp__claude_ai_Gmail__trash_thread",
                       "mcp__claude_ai_Google_Drive__share_file", "mcp__claude_ai_Google_Drive__create_file",
                       "mcp__claude_ai_Google_Sheets__update_values"):
            self.assertIsNotNone(evaluar(ev(nombre), self.raiz), nombre)
        self.assertIsNone(evaluar(ev("mcp__claude_ai_Gmail__list_labels"), self.raiz))
        # lista blanca: una herramienta nueva o desconocida del conector también se bloquea
        for nombre in ("mcp__claude_ai_Gmail__schedule_send", "mcp__claude_ai_Google_Sheets__insert_dimension",
                       "mcp__claude_ai_Google_Drive__move_file"):
            self.assertIsNotNone(evaluar(ev(nombre), self.raiz), nombre)


class TestHook(unittest.TestCase):
    def setUp(self):
        os.environ.pop("BOTOPS_CLIENTE", None)

    def test_politica_y_settings_protegidos(self):
        self.assertIsNotNone(evaluar(ev("Edit", file_path="C:\\proyecto\\clientes\\mi-futuro\\politica.json"), R))
        self.assertIsNotNone(evaluar(ev("Write", file_path="/c/proyecto/.claude/settings.json"), R))
        self.assertIsNone(evaluar(ev("Write", file_path=R + "/clientes/_plantilla/politica.json"), R))

    def test_escritura_cruzada_con_cliente_activo(self):
        os.environ["BOTOPS_CLIENTE"] = "cliente-alfa"
        try:
            self.assertIsNone(evaluar(ev("Write", file_path=R + "/clientes/cliente-alfa/auditorias/a.md"), R))
            self.assertIsNotNone(evaluar(ev("Write", file_path=R + "/clientes/cliente-beta/auditorias/a.md"), R))
        finally:
            del os.environ["BOTOPS_CLIENTE"]

    def test_comandos_bloqueados(self):
        for cmd in ("git push origin main",
                    "curl -X POST https://panel.lucidbot.co/api/contacts/1/send/text",
                    "Invoke-RestMethod -Method DELETE -Uri https://panel.lucidbot.co/api/accounts/tags/1",
                    "cat .env", "type clientes\\mi-futuro\\privado\\secretos\\x"):
            self.assertIsNotNone(evaluar(ev("Bash", command=cmd), R), cmd)

    def test_comandos_normales(self):
        for cmd in ("git status", "python -m unittest discover -s pruebas",
                    "curl -s https://panel.lucidbot.co/api/swagger/"):
            self.assertIsNone(evaluar(ev("Bash", command=cmd), R), cmd)

    # P23: sin bloquear de más, sin debilitar.
    def test_secretos_siguen_bloqueados(self):
        for cmd in ("cat .env", "type .env.local", "cat config/.env.backup", "head a/b/.env.mifuturo",
                    "cp .env.example .env", "cat .env.example.bak", "Get-Content '.ENV'",
                    "cat clientes/mi-futuro/privado/datos.json", "dir conocimiento\\x\\privado\\",
                    "python -c \"open('.env').read()\"", "cd clientes/mi-futuro/privado && cat a.json",
                    "Set-Location secretos; Get-Content x", "echo x > .env"):
            self.assertIsNotNone(evaluar(ev("Bash", command=cmd), R), cmd)

    def test_plantilla_permitida(self):
        for cmd in ("cat .env.example", "git diff -- .env.example", "Get-Content .\\.env.example",
                    "git add .env.example"):
            self.assertIsNone(evaluar(ev("PowerShell" if "Get-" in cmd else "Bash", command=cmd), R), cmd)

    def test_git_push_ejecutado_sigue_bloqueado(self):
        for cmd in ("git push", "cd x && git push origin main", "git -C repo status; git push",
                    "bash -c \"git push\"", "sh -c 'git push origin main'", "eval \"git push\"",
                    "powershell -Command \"git push\"", "pwsh -c 'git push'", "Invoke-Expression 'git push'",
                    "python -c \"import os; os.system('git push')\"",
                    "bash <<'EOF'\ngit push\nEOF", "git commit -m \"x\" && git push",
                    "git commit -m \"$(git push)\"", "echo \"`git push`\"",
                    "cat > f.md <<EOF\n$(git push)\nEOF", "cat <<'EOF' | bash\ngit push\nEOF",
                    "git -C repo push", "git -c user.name=x push origin", "git --no-pager push"):
            self.assertIsNotNone(evaluar(ev("Bash", command=cmd), R), cmd)

    def test_git_push_como_texto_permitido(self):
        for cmd in ("git commit -m \"Documentar que git push está bloqueado\"",
                    "echo 'no usar git push'",
                    "grep -rn \"git push\" docs/",
                    "cat > docs/nota.md <<'EOF'\nEl paso git push requiere autorización.\nEOF",
                    "cat <<EOF > docs/nota.md\nnunca git push\nEOF"):
            self.assertIsNone(evaluar(ev("Bash", command=cmd), R), cmd)

    def test_proceso_real_exit_code(self):
        script = RAIZ / "herramientas" / "hooks" / "proteger.py"
        evento = json.dumps(ev("Bash", command="git push"))
        r = subprocess.run([sys.executable, str(script)], input=evento, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn("BLOQUEADO", r.stderr)
        r = subprocess.run([sys.executable, str(script)], input=json.dumps(ev("Bash", command="ls")),
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)


class TestSegmentacion(unittest.TestCase):
    REGLAS = {"recurrente_compras": 2, "ventana_recurrencia_dias": 90, "inactivo_dias": 60}
    HOY = date(2026, 10, 23)

    def test_bot_no_verifica_compras(self):
        eventos = [{"tipo": "compra", "fuente": "bot", "fecha": date(2026, 10, 1)},
                   {"tipo": "pedido", "fuente": "bot", "fecha": date(2026, 10, 1)}]
        self.assertEqual(estado_oportunidad(eventos), "pedido_solicitado")
        self.assertEqual(relacion(eventos, self.HOY, self.REGLAS), "nuevo")

    def test_embudo(self):
        self.assertEqual(estado_oportunidad([{"tipo": "interes"}]), "interes")
        self.assertEqual(estado_oportunidad([{"tipo": "compra", "fuente": "siesa",
                                              "fecha": self.HOY}]), "compra_verificada")

    def test_relacion(self):
        c = lambda d: {"tipo": "compra", "fuente": "siesa", "fecha": d}
        self.assertEqual(relacion([c(date(2026, 9, 1)), c(date(2026, 10, 10))], self.HOY, self.REGLAS),
                         "recurrente")
        self.assertEqual(relacion([c(date(2026, 6, 1))], self.HOY, self.REGLAS), "inactivo")

    def test_tipo_y_relacion_independientes(self):
        self.assertEqual(tipo_comercial({"tipo_comercial_erp": "mayorista"}), "mayorista")
        self.assertEqual(tipo_comercial({"dice_en_chat": "soy mayorista"}), "sin_clasificar")


if __name__ == "__main__":
    unittest.main()
