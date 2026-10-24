"""Traspaso persistente entre sesiones y computadores (ADR 0011)."""
import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path

import base  # noqa: F401  (rutas de importación)
from botops import traspaso as t
import traspaso_hook

AHORA = datetime(2026, 10, 23, 15, 30, 0, tzinfo=timezone.utc)


def datos(**extra):
    d = {
        "tarea_id": "T-20261023-09",
        "objetivo": "Implementar el traspaso",
        "cliente": "comun",
        "estado": "en_curso",
        "terminado": ["Módulo traspaso.py"],
        "propuesto": ["Hooks en settings.json"],
        "pendiente": ["Aplicar hooks (persona)"],
        "decisiones": ["ADR 0011"],
        "evidencias": ["`herramientas/botops/traspaso.py`"],
        "pruebas": ["python -m unittest: OK"],
        "bloqueos": [],
        "siguiente_accion": "Revisar la propuesta de settings",
    }
    d.update(extra)
    return d


def git(raiz, *args):
    subprocess.run(["git", "-C", str(raiz), *args], check=True, capture_output=True)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        git(self.raiz, "init", "-q")
        git(self.raiz, "config", "user.email", "prueba@sintetico")
        git(self.raiz, "config", "user.name", "Prueba")
        (self.raiz / "clientes" / "cliente-alfa").mkdir(parents=True)
        (self.raiz / "herramientas" / "botops").mkdir(parents=True)
        (self.raiz / "herramientas" / "botops" / "traspaso.py").write_text("x", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def commit(self):
        git(self.raiz, "add", "-A")
        git(self.raiz, "commit", "-q", "-m", "c")


class Guardar(Base):
    def test_campos_obligatorios(self):
        d = datos()
        del d["siguiente_accion"]
        with self.assertRaises(t.ErrorTraspaso):
            t.guardar(d, self.raiz, AHORA, "equipo-a")

    def test_cliente_invalido_o_inexistente(self):
        for cliente in ("Otro Cliente", "cliente-beta"):
            with self.assertRaises(t.ErrorTraspaso):
                t.guardar(datos(cliente=cliente), self.raiz, AHORA, "equipo-a")
        t.guardar(datos(cliente="cliente-alfa"), self.raiz, AHORA, "equipo-a")

    def test_contenido_y_secciones(self):
        ruta = t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        texto = ruta.read_text(encoding="utf-8")
        for fragmento in ("T-20261023-09", "2026-10-23", "equipo-a", "## Terminado", "## Propuesto",
                          "## Pendiente", "## Decisiones", "## Evidencias", "## Pruebas", "## Bloqueos",
                          "## Siguiente acción", "## Estado de Git"):
            self.assertIn(fragmento, texto)
        self.assertEqual(t.leer(ruta)["objetivo"], "Implementar el traspaso")

    def test_redacta_secretos_y_datos_personales(self):
        ruta = t.guardar(datos(objetivo="token=abc123 de ana.perez@correo.com tel +57 300 123 4567",
                               terminado=["clave sk-ABCDEFGHIJKLMNOPQRSTUVWXYZ123456"]),
                         self.raiz, AHORA, "equipo-a")
        texto = ruta.read_text(encoding="utf-8")
        for prohibido in ("abc123", "ana.perez", "300 123 4567", "ABCDEFGHIJKLMNOPQRSTUVWXYZ123456"):
            self.assertNotIn(prohibido, texto)

    def test_tarea_id_y_estado_validos(self):
        for malo in (datos(tarea_id="tarea 9"), datos(estado="casi")):
            with self.assertRaises(t.ErrorTraspaso):
                t.guardar(malo, self.raiz, AHORA, "equipo-a")

    def test_secretos_en_archivo_editado_a_mano_no_salen_al_inicio(self):
        ruta = t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        ruta.write_text(ruta.read_text(encoding="utf-8").replace(
            '"objetivo": "Implementar el traspaso"', '"objetivo": "password=hunter2xyz"'), encoding="utf-8")
        self.assertNotIn("hunter2xyz", t.informe_inicio(self.raiz, "equipo-a"))

    def test_nunca_sobrescribe(self):
        a = t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        b = t.guardar(datos(objetivo="otro"), self.raiz, AHORA, "equipo-a")
        self.assertNotEqual(a, b)
        self.assertEqual(t.leer(a)["objetivo"], "Implementar el traspaso")


class EstadoGit(Base):
    def test_sin_commits(self):
        e = t.estado_git(self.raiz)
        self.assertIsNone(e["head"])
        self.assertFalse(e["sincronizado"])
        self.assertIn("sin commits", e["sincronizacion"])

    def test_sin_remoto_y_cambios_locales(self):
        self.commit()
        (self.raiz / "nuevo.md").write_text("x", encoding="utf-8")
        e = t.estado_git(self.raiz)
        self.assertIsNotNone(e["head"])
        self.assertFalse(e["sincronizado"])
        self.assertIn("sin remoto", e["sincronizacion"])
        self.assertIn("nuevo.md", e["cambios"])


class Automatico(Base):
    def test_auto_hereda_y_no_duplica(self):
        t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        r1 = t.auto(self.raiz, AHORA, "equipo-a", "session_end")
        self.assertIsNotNone(r1)
        self.assertEqual(t.leer(r1)["objetivo"], "Implementar el traspaso")
        self.assertIn("automático", r1.read_text(encoding="utf-8"))
        # Mismo estado de Git → no se reescribe.
        self.assertIsNone(t.auto(self.raiz, AHORA, "equipo-a", "pre_compact"))

    def test_auto_no_se_dispara_a_si_mismo_con_archivos_versionados(self):
        t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        self.commit()
        self.assertIsNotNone(t.auto(self.raiz, AHORA, "equipo-a", "registro"))
        self.assertIsNone(t.auto(self.raiz, AHORA, "equipo-a", "registro"))
        (self.raiz / "otro.md").write_text("x", encoding="utf-8")
        self.assertIsNotNone(t.auto(self.raiz, AHORA, "equipo-a", "registro"))

    def test_auto_solo_toca_su_equipo(self):
        t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        ajeno = t.auto(self.raiz, AHORA, "equipo-b", "session_end")
        contenido = ajeno.read_text(encoding="utf-8")
        (self.raiz / "otro.md").write_text("x", encoding="utf-8")
        t.auto(self.raiz, AHORA, "equipo-a", "session_end")
        self.assertEqual(ajeno.read_text(encoding="utf-8"), contenido)

    def test_auto_sin_traspaso_previo(self):
        r = t.auto(self.raiz, AHORA, "equipo-a", "session_end")
        self.assertIn("sin traspaso manual", t.leer(r)["objetivo"])


class Inicio(Base):
    def test_sin_traspasos(self):
        self.assertIn("No hay traspasos", t.informe_inicio(self.raiz, "equipo-a"))

    def test_avisa_discrepancias(self):
        t.guardar(datos(evidencias=["`herramientas/botops/traspaso.py`", "`docs/no-existe.md`"]),
                  self.raiz, AHORA, "equipo-b")
        self.commit()
        (self.raiz / "local.md").write_text("x", encoding="utf-8")
        informe = t.informe_inicio(self.raiz, "equipo-a")
        self.assertIn("T-20261023-09", informe)
        self.assertIn("tareas/traspasos/2026-10-23T153000-equipo-b-T-20261023-09.md", informe)
        self.assertIn("otro computador", informe)
        self.assertIn("docs/no-existe.md", informe)
        self.assertIn("HEAD cambió", informe)
        self.assertIn("pendiente de sincronizar", informe)
        self.assertNotIn("herramientas/botops/traspaso.py (no existe)", informe)


class Hook(Base):
    def correr(self, evento):
        salida = io.StringIO()
        with redirect_stdout(salida):
            codigo = traspaso_hook.procesar(evento, self.raiz, AHORA, "equipo-a")
        return codigo, salida.getvalue()

    def test_session_start_muestra_informe(self):
        t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        codigo, salida = self.correr({"hook_event_name": "SessionStart", "source": "startup"})
        self.assertEqual(codigo, 0)
        self.assertIn("T-20261023-09", json.loads(salida)["hookSpecificOutput"]["additionalContext"])

    def test_post_tool_use_solo_en_archivos_clave(self):
        t.guardar(datos(), self.raiz, AHORA, "equipo-a")
        auto = self.raiz / "tareas" / "traspasos" / "auto" / "equipo-a.md"
        self.correr({"hook_event_name": "PostToolUse", "tool_name": "Write",
                     "tool_input": {"file_path": str(self.raiz / "README.md")}})
        self.assertFalse(auto.exists())
        self.correr({"hook_event_name": "PostToolUse", "tool_name": "Edit",
                     "tool_input": {"file_path": str(self.raiz / "tareas" / "registro.md")}})
        self.assertTrue(auto.exists())

    def test_session_end_guarda_y_nunca_falla(self):
        codigo, _ = self.correr({"hook_event_name": "SessionEnd", "reason": "prompt_input_exit"})
        self.assertEqual(codigo, 0)
        codigo, _ = self.correr({"hook_event_name": "Desconocido"})
        self.assertEqual(codigo, 0)


if __name__ == "__main__":
    unittest.main()
