"""Supervisor de ejecución (ADR 0015) con tareas y relojes sintéticos."""
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "herramientas"))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # también con «unittest pruebas.test_supervisor»

from botops.supervisor import EnvioNoRealizado, ErrorSupervisor, Supervisor, TransporteAviso  # noqa: E402
import base  # noqa: E402,F401  (rutas de importación de los hooks)
import traspaso_hook  # noqa: E402
from proteger import evaluar  # noqa: E402

T0 = datetime(2026, 10, 24, 9, 0, tzinfo=timezone(timedelta(hours=-5)))


class Reloj:
    def __init__(self):
        self.ahora = T0

    def __call__(self):
        return self.ahora

    def avanzar(self, minutos):
        self.ahora += timedelta(minutes=minutos)


class TF(TransporteAviso):
    """Adaptador de prueba: una función simulada con el contrato de transporte (la huella la comprueba la base)."""

    def __init__(self, f):
        self.f = f

    def construir(self, asunto, cuerpo, destinatario):
        return (asunto, cuerpo, destinatario)

    def contenido(self, mensaje):
        return mensaje[1]

    def entregar(self, mensaje, asunto, cuerpo, destinatario):
        return self.f(asunto, cuerpo, destinatario)


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        self.reloj = Reloj()
        self.s = Supervisor(self.raiz, self.reloj)

    def tearDown(self):
        self._tmp.cleanup()

    def tarea(self, n, **kw):
        # Bajo docs/: crear() solo admite recursos comunes permitidos (T-20261027-28).
        kw.setdefault("archivos", [f"docs/salida/{n}.md"])
        return self.s.crear(f"T-20261024-{n:02d}", f"objetivo sintético {n}", "archivo creado y prueba OK", **kw)

    def ciclo_ok(self, tid, evaluador="evaluador-independiente"):
        self.s.iniciar(tid)
        self.s.entregar(tid, [f"salida/{tid}.md"])
        return self.s.evaluar(tid, True, evaluador)


class Terminacion(Base):
    def test_finalizacion_completa(self):
        self.s.iniciar_ronda("pedido inicial")
        self.tarea(1)
        self.tarea(2, dependencias=["T-20261024-01"])
        self.assertEqual(self.s.d["tareas"]["T-20261024-02"]["estado"], "pendiente")
        self.ciclo_ok("T-20261024-01")
        self.assertEqual(self.s.d["tareas"]["T-20261024-02"]["estado"], "lista")
        self.ciclo_ok("T-20261024-02")
        r = self.s.cerrar_ronda()
        self.assertEqual(r["resultado"], "finalizacion_completa")
        self.assertIn("T-20261024-01", self.s.resumen())

    def test_no_cierra_con_tareas_listas(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        with self.assertRaises(ErrorSupervisor):
            self.s.cerrar_ronda()

    def test_criterio_obligatorio_y_evaluador_distinto(self):
        with self.assertRaises(ErrorSupervisor):
            self.s.crear("T-20261024-01", "x", "  ")
        self.s.iniciar_ronda("pedido")
        self.tarea(1, responsable="director")
        self.s.iniciar("T-20261024-01")
        self.s.entregar("T-20261024-01", ["a"])
        with self.assertRaises(ErrorSupervisor):
            self.s.evaluar("T-20261024-01", True, "Director")

    def test_entregar_exige_evidencia(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.s.iniciar("T-20261024-01")
        with self.assertRaises(ErrorSupervisor):
            self.s.entregar("T-20261024-01", [" "])


class BloqueoHumano(Base):
    def test_bloqueo_no_detiene_independientes_y_respuesta_desbloquea_solo_lo_suyo(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.tarea(2)
        self.tarea(3)
        h1 = self.s.nueva_decision("Destino del respaldo", "datos privados", "disco cifrado",
                                   ["disco", "servidor", "nube cifrada"], tareas=["T-20261024-01"])
        h2 = self.s.nueva_decision("Correo de avisos", "falta destinatario", "buzón propio",
                                   ["a", "b"], tareas=["T-20261024-02"])
        self.assertEqual((h1, h2), ("H1", "H2"))
        self.assertEqual(self.s.nueva_decision("destino del respaldo", "", "", []), "H1")  # id estable
        self.ciclo_ok("T-20261024-03")  # la independiente avanza
        self.assertEqual(self.s.cerrar_ronda()["resultado"], "bloqueo_humano")
        texto = self.s.resumen()
        self.assertIn("### H1", texto)
        self.assertIn("no es una decisión tomada", texto)
        # silencio: nada cambia
        self.assertEqual(self.s.responder("gracias")["registradas"], [])
        r = self.s.responder("H1: opción A; H2: pendiente; H9: dato")
        self.assertEqual(r["registradas"], ["H1"])
        self.assertEqual(r["pendientes"], ["H2"])
        self.assertEqual(r["desconocidas"], ["H9"])
        self.assertEqual(r["desbloqueadas"], ["T-20261024-01"])
        self.assertEqual(self.s.d["tareas"]["T-20261024-01"]["estado"], "lista")
        self.assertEqual(self.s.d["tareas"]["T-20261024-02"]["estado"], "bloqueada_humano")

    def test_corregir_texto_de_decision_pendiente(self):
        h = self.s.nueva_decision("Barrera t\ufffdcnica", "m", "r", ["a"])
        d = self.s.corregir_decision(h, "caracteres dañados", titulo="Barrera técnica")
        self.assertEqual((d["titulo"], d["estado"]), ("Barrera técnica", "pendiente"))
        self.assertEqual(d["historial"][0]["antes"]["titulo"], "Barrera t\ufffdcnica")
        with self.assertRaises(ErrorSupervisor):
            self.s.corregir_decision(h, "x", estado="respondida")
        self.s.responder(f"{h}: A")
        with self.assertRaises(ErrorSupervisor):
            self.s.corregir_decision(h, "x", titulo="otro")

    def test_tarea_nueva_ligada_a_decision_pendiente_nace_bloqueada(self):
        self.s.nueva_decision("Aprobar modelos", "m", "r", ["a"])
        self.tarea(1, decisiones=["H1"])
        self.assertEqual(self.s.d["tareas"]["T-20261024-01"]["estado"], "bloqueada_humano")


class Intentos(Base):
    def fallar(self, tid, hallazgo, evidencia):
        self.s.iniciar(tid)
        self.s.entregar(tid, [evidencia])
        return self.s.evaluar(tid, False, "evaluador-independiente", hallazgo)

    def test_dos_correcciones_y_bloqueo(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        tid = "T-20261024-01"
        self.assertEqual(self.fallar(tid, "falla A", "v1")["estado"], "lista")
        self.assertEqual(self.fallar(tid, "falla B", "v2")["estado"], "lista")
        t = self.fallar(tid, "falla C", "v3")
        self.assertEqual(t["estado"], "bloqueada_tecnica")
        self.assertEqual(t["motivo_bloqueo"], "límite de correcciones")
        with self.assertRaises(ErrorSupervisor):
            self.s.desbloquear_tecnico(tid, "v4")

    def test_mismo_fallo_sin_evidencia_nueva_bloquea(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        tid = "T-20261024-01"
        self.fallar(tid, "La prueba X falla.", "v1")
        t = self.fallar(tid, "la prueba x falla", "v1")
        self.assertEqual(t["estado"], "bloqueada_tecnica")
        self.assertEqual(t["motivo_bloqueo"], "mismo fallo sin evidencia nueva")
        with self.assertRaises(ErrorSupervisor):
            self.s.desbloquear_tecnico(tid, "v1")
        t = self.s.desbloquear_tecnico(tid, "registro nuevo")
        self.assertEqual((t["estado"], t["evaluaciones_fallidas"]), ("lista", 2))

    def test_no_sucesoras(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.s.bloquear_tecnico("T-20261024-01", "x")
        with self.assertRaises(ErrorSupervisor):
            self.s.crear("T-20261024-02", "Objetivo sintético 1.", "criterio")

    def test_tres_simultaneas_y_sin_conflicto_de_archivos(self):
        self.s.iniciar_ronda("pedido")
        for n in (1, 2, 3, 4):
            self.tarea(n)
        self.tarea(5, archivos=["docs/salida/1.md"])
        self.s.iniciar("T-20261024-01")
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar("T-20261024-05")  # mismo archivo
        self.s.iniciar("T-20261024-02")
        self.s.iniciar("T-20261024-03")
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar("T-20261024-04")  # cuarto especialista


class Evasiones(Base):
    """Hallazgos del evaluador independiente (T-20261024-04, primera evaluación)."""

    def preparar(self, responsable="sesion-principal"):
        self.s.iniciar_ronda("pedido")
        self.tarea(1, responsable=responsable)
        self.s.iniciar("T-20261024-01")
        self.s.entregar("T-20261024-01", ["a"])

    def test_evaluador_vacio_o_variante_del_responsable(self):
        self.preparar()
        for evaluador in ("", "  ", "sesion principal", "Sesión_Principal"):
            with self.assertRaises(ErrorSupervisor):
                self.s.evaluar("T-20261024-01", True, evaluador)

    def test_bloquear_y_desbloquear_no_reinicia_el_limite(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        tid = "T-20261024-01"
        for n in (1, 2, 3):
            self.s.iniciar(tid)
            self.s.entregar(tid, [f"v{n}"])
            self.s.evaluar(tid, False, "evaluador", f"falla {n}")
        with self.assertRaises(ErrorSupervisor):
            self.s.bloquear_tecnico(tid, "otro motivo")
        with self.assertRaises(ErrorSupervisor):
            self.s.desbloquear_tecnico(tid, "evidencia nueva")

    def test_limite_prevalece_sobre_fallo_repetido(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        tid = "T-20261024-01"
        for n, (h, e) in enumerate([("a", "v1"), ("b", "v2"), ("b", "v2")]):
            self.s.iniciar(tid)
            self.s.entregar(tid, [e])
            self.s.evaluar(tid, False, "evaluador", h)
        self.assertEqual(self.s.d["tareas"][tid]["motivo_bloqueo"], "límite de correcciones")

    def test_pendiente_con_texto_y_minusculas(self):
        self.tarea(1)
        self.s.nueva_decision("Tema", "m", "r", ["a"], tareas=["T-20261024-01"])
        self.assertEqual(self.s.d["decisiones"]["H1"]["tareas"], ["T-20261024-01"])
        r = self.s.responder("h1: pendiente de revisar")
        self.assertEqual((r["registradas"], r["pendientes"]), ([], ["H1"]))
        self.assertEqual(self.s.responder("H1-H2 pendientes")["registradas"], [])
        self.assertEqual(self.s.responder("h1 - sí")["registradas"], ["H1"])

    def test_decision_respondida_no_sirve_para_saltar_el_limite(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        h = self.s.nueva_decision("Vieja", "m", "r", ["a"])
        self.s.responder(f"{h}: sí")
        with self.assertRaises(ErrorSupervisor):
            self.s.bloquear_humano("T-20261024-01", h)

    def test_titulo_repetido_tambien_enlaza_tareas(self):
        self.tarea(1)
        self.s.nueva_decision("Tit", "m", "r", ["a"])
        self.s.nueva_decision("Tit", "m", "r", ["a"], tareas=["T-20261024-01"])
        self.assertEqual(self.s.d["tareas"]["T-20261024-01"]["estado"], "bloqueada_humano")

    def test_no_se_desbloquea_con_dependencia_cancelada(self):
        self.tarea(1)
        self.tarea(2, dependencias=["T-20261024-01"])
        self.s.cancelar("T-20261024-01", "x")
        with self.assertRaises(ErrorSupervisor):
            self.s.desbloquear_tecnico("T-20261024-02", "evidencia")

    def test_crear_con_decision_la_enlaza(self):
        self.s.nueva_decision("Tema", "m", "r", ["a"])
        self.tarea(1, decisiones=["H1"])
        self.assertEqual(self.s.d["decisiones"]["H1"]["tareas"], ["T-20261024-01"])

    def test_dependencia_cancelada_bloquea_con_motivo(self):
        self.tarea(1)
        self.tarea(2, dependencias=["T-20261024-01"])
        self.s.cancelar("T-20261024-01", "ya no hace falta")
        t = self.s.d["tareas"]["T-20261024-02"]
        self.assertEqual((t["estado"], t["motivo_bloqueo"]),
                         ("bloqueada_tecnica", "dependencia cancelada: T-20261024-01"))

    def test_estimacion_invalida(self):
        with self.assertRaises(ErrorSupervisor):
            self.tarea(1, estimacion_min="mucho")


class InformeYTiempo(Base):
    """Correcciones pedidas tras la ronda R-20261024-01 (T-20261024-13)."""

    def test_inicio_real_antes_de_abrir_la_cola(self):
        self.reloj.avanzar(6)
        r = self.s.iniciar_ronda("pedido", inicio=T0.isoformat())
        self.assertEqual(r["inicio"], T0.isoformat(timespec="seconds"))
        self.assertAlmostEqual(self.s.presupuesto()["minutos_usados"], 6)
        for malo in ((T0 + timedelta(minutes=10)).isoformat(), "2026-10-24T09:00:00", "ayer",
                     (T0 - timedelta(hours=4)).isoformat()):
            with self.assertRaises(ErrorSupervisor):
                self.s._inicio_valido(malo, self.reloj())

    def test_corregir_inicio_de_ronda_cerrada_recalcula_y_conserva_el_exceso(self):
        self.reloj.avanzar(6)
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        self.reloj.avanzar(55)
        r = self.s.cerrar_ronda()
        self.assertEqual(r["exceso_min"], 0)
        r = self.s.corregir_inicio(r["id"], T0.isoformat(), "el trabajo empezó al planificar")
        self.assertEqual((r["exceso_min"], r["limite_excedido"]), (1.0, True))
        self.assertEqual(r["correcciones"][0]["inicio_anterior"], (T0 + timedelta(minutes=6)).isoformat())
        texto = self.s.resumen(r["id"])
        self.assertIn("límite de tiempo excedido en 1.0 min", texto)
        self.assertIn("Inicio corregido", texto)

    def test_lote_completado_no_es_proyecto_terminado(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        self.s.nueva_decision("Pendiente de la persona", "m", "r", ["a"])
        self.s.cerrar_ronda()
        texto = self.s.resumen()
        self.assertIn("lote de la ronda completado (no significa proyecto terminado)", texto)
        self.assertIn("El proyecto no está terminado**: quedan 1 decisiones humanas", texto)

    def test_resumen_dice_quien_hizo_y_quien_evaluo(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1, responsable="investigador-lucidbot")
        self.tarea(2, responsable="general-purpose")
        self.ciclo_ok("T-20261024-01", evaluador="sesion-principal")
        self.ciclo_ok("T-20261024-02", evaluador="evaluador-independiente")
        texto = self.s.resumen()
        self.assertIn("Hecha por investigador-lucidbot · última evaluación aprobada por sesion-principal (NO independiente", texto)
        self.assertIn("aprobada por evaluador-independiente (independiente", texto)

    def test_reabrir_evaluacion_no_cuenta_dos_veces(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01", evaluador="sesion-principal-2")
        self.s.cerrar_ronda()
        self.s.iniciar_ronda("continúa")
        self.s.reabrir_evaluacion("T-20261024-01", "la revisión no fue independiente")
        self.s.evaluar("T-20261024-01", True, "evaluador-independiente")
        self.assertEqual(self.s.ronda_abierta()["completadas"], ["T-20261024-01"])  # retirada de R1, cuenta solo en R2
        self.assertEqual(self.s.d["rondas"][0]["completadas"], [])
        self.assertEqual(len(self.s.d["tareas"]["T-20261024-01"]["evaluaciones"]), 2)
        with self.assertRaises(ErrorSupervisor):
            self.s.reabrir_evaluacion("T-20261024-01", "")

    def test_reabrir_y_fallar_retira_la_tarea_del_lote(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01", evaluador="sesion-principal-2")
        r1 = self.s.cerrar_ronda()
        self.s.iniciar_ronda("continúa")
        self.s.reabrir_evaluacion("T-20261024-01", "no fue independiente")
        self.assertEqual(r1["completadas"], [])
        self.s.evaluar("T-20261024-01", False, "evaluador-independiente", "falta evidencia")
        texto = self.s.resumen(r1["id"])
        self.assertNotIn("## Trabajo completado (lote de la ronda)\n- T-20261024-01", texto)
        self.assertIn("retirada del lote", texto)
        self.s.iniciar("T-20261024-01")
        self.s.entregar("T-20261024-01", ["evidencia nueva"])
        self.s.evaluar("T-20261024-01", True, "evaluador-independiente")
        self.assertEqual(self.s.ronda_abierta()["completadas"], ["T-20261024-01"])  # cuenta donde se aprobó
        self.assertIn("última evaluación aprobada por evaluador-independiente", self.s.resumen())

    def test_ninguna_ronda_se_solapa(self):
        self.s.iniciar_ronda("pedido")
        self.reloj.avanzar(10)
        r1 = self.s.cerrar_ronda()
        self.reloj.avanzar(5)
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar_ronda("continúa", inicio=(T0 + timedelta(minutes=1)).isoformat())
        r2 = self.s.iniciar_ronda("continúa", inicio=(T0 + timedelta(minutes=12)).isoformat())
        with self.assertRaises(ErrorSupervisor):
            self.s.corregir_inicio(r2["id"], (T0 + timedelta(minutes=5)).isoformat(), "solape")
        self.assertEqual(r1["id"], "R-20261024-01")

    def test_se_corrige_una_ronda_que_no_es_la_ultima(self):
        self.reloj.avanzar(60)
        r1 = self.s.iniciar_ronda("pedido")           # 10:00
        self.reloj.avanzar(10)
        self.s.cerrar_ronda()                         # 10:10
        self.reloj.avanzar(60)
        r2 = self.s.iniciar_ronda("continúa")         # 11:10
        self.reloj.avanzar(10)
        self.s.cerrar_ronda()                         # 11:20
        self.s.corregir_inicio(r1["id"], (T0 + timedelta(minutes=50)).isoformat(), "planificación previa")
        self.s.corregir_inicio(r2["id"], (T0 + timedelta(minutes=75)).isoformat(), "planificación previa")
        with self.assertRaises(ErrorSupervisor):
            self.s.corregir_inicio(r2["id"], (T0 + timedelta(minutes=5)).isoformat(), "se solaparía con R1")

    def test_correcciones_de_inicio_no_se_acumulan(self):
        self.reloj.avanzar(200)
        r = self.s.iniciar_ronda("pedido")
        self.s.corregir_inicio(r["id"], (T0 + timedelta(minutes=30)).isoformat(), "uno")
        with self.assertRaises(ErrorSupervisor):
            self.s.corregir_inicio(r["id"], (T0 + timedelta(minutes=10)).isoformat(), "dos")


class EntregaConPruebas(Base):
    """T-20261024-25: en tareas de código la entrega ejecuta las pruebas y queda ligada a la revisión."""

    def preparar(self):
        (self.raiz / "herramientas").mkdir()
        (self.raiz / "herramientas" / "x.py").write_text("A = 1\n", encoding="utf-8")
        self.s.iniciar_ronda("pedido")
        self.s.crear("T-20261024-01", "cambio de código", "pruebas en verde", archivos=["herramientas/x.py"])
        self.s.iniciar("T-20261024-01")

    def test_pruebas_que_fallan_impiden_entregar(self):
        self.preparar()
        with self.assertRaises(ErrorSupervisor):
            self.s.entregar("T-20261024-01", ["x"], pruebas=lambda: (False, "FAILED (failures=1)"))
        self.assertEqual(self.s.d["tareas"]["T-20261024-01"]["estado"], "en_ejecucion")

    def test_la_evidencia_queda_ligada_a_la_revision(self):
        self.preparar()
        t = self.s.entregar("T-20261024-01", ["x"], pruebas=lambda: (True, "Ran 3 tests · OK"))
        self.assertTrue(any("Ran 3 tests · OK" in e for e in t["evidencias"]))
        self.assertIn(t["entrega"]["huella"], t["evidencias"][-1])
        (self.raiz / "herramientas" / "x.py").write_text("A = 2\n", encoding="utf-8")
        with self.assertRaises(ErrorSupervisor):
            self.s.evaluar("T-20261024-01", True, "evaluador-independiente")
        (self.raiz / "herramientas" / "x.py").write_text("A = 1\n", encoding="utf-8")
        self.assertEqual(self.s.evaluar("T-20261024-01", True, "evaluador-independiente")["estado"], "completada")

    def test_cambio_en_el_conjunto_probado_invalida_la_entrega(self):
        self.preparar()
        (self.raiz / "pruebas").mkdir()
        (self.raiz / "pruebas" / "test_y.py").write_text("x = 1\n", encoding="utf-8")
        self.s.entregar("T-20261024-01", ["x"], pruebas=lambda: (True, "OK"))
        (self.raiz / "pruebas" / "test_y.py").write_text("x = 2\n", encoding="utf-8")  # dependencia no declarada
        with self.assertRaises(ErrorSupervisor):
            self.s.evaluar("T-20261024-01", True, "evaluador-independiente")

    def test_documentacion_tambien_queda_ligada(self):
        self.s.iniciar_ronda("pedido")
        (self.raiz / "docs").mkdir()
        (self.raiz / "docs" / "x.md").write_text("uno", encoding="utf-8")
        self.tarea(1, archivos=["docs/x.md"])
        self.s.iniciar("T-20261024-01")
        self.s.entregar("T-20261024-01", ["docs/x.md"], pruebas=lambda: (_ for _ in ()).throw(AssertionError()))
        (self.raiz / "docs" / "x.md").write_text("dos", encoding="utf-8")
        with self.assertRaises(ErrorSupervisor):
            self.s.evaluar("T-20261024-01", True, "evaluador-independiente")

    def test_cambio_durante_las_pruebas_invalida_la_evidencia(self):
        self.preparar()

        def pruebas_mientras_otro_edita():
            (self.raiz / "herramientas" / "x.py").write_text("A = 3\n", encoding="utf-8")
            return True, "OK"
        with self.assertRaises(ErrorSupervisor):
            self.s.entregar("T-20261024-01", ["x"], pruebas=pruebas_mientras_otro_edita)
        self.assertEqual(self.s.d["tareas"]["T-20261024-01"]["estado"], "en_ejecucion")

    def test_sin_git_se_avisa(self):
        self.preparar()
        t = self.s.entregar("T-20261024-01", ["x"], pruebas=lambda: (True, "OK"))
        self.assertTrue(any("Git no disponible" in e for e in t["evidencias"]))

    def test_cambios_no_declarados_impiden_entregar(self):
        self.preparar()
        self.s._no_declarados = lambda t: ["herramientas/otro.py"]
        with self.assertRaises(ErrorSupervisor):
            self.s.entregar("T-20261024-01", ["x"], pruebas=lambda: (True, "OK"))

    def test_tareas_sin_codigo_no_ejecutan_pruebas(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1, archivos=["docs/x.md"])
        self.s.iniciar("T-20261024-01")

        def no_debe_llamarse():
            raise AssertionError("no es una tarea de código")
        self.assertEqual(self.s.entregar("T-20261024-01", ["docs/x.md"], pruebas=no_debe_llamarse)["estado"],
                         "en_evaluacion")

    def test_codigo_sin_distinguir_mayusculas_ni_separador(self):
        # P51: declarar «Herramientas/» o «x.PY» no puede evitar las pruebas
        for a in ("Herramientas/", "HERRAMIENTAS/x.py", "Pruebas/t.py", "Conectores/siesa/c.json",
                  ".Claude/agents/a.md", "herramientas\\x.py", "docs/a.PY", "docs/a.Py"):
            self.assertTrue(Supervisor._es_codigo({"archivos": [a]}), a)
        for a in ("docs/x.md", "docs/herramientas.md", "conocimiento/pruebas-de-x.md"):
            self.assertFalse(Supervisor._es_codigo({"archivos": [a]}), a)

    def test_carpeta_de_codigo_en_mayusculas_ejecuta_las_pruebas(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1, archivos=["Herramientas/"])
        self.s.iniciar("T-20261024-01")
        with self.assertRaises(ErrorSupervisor):
            self.s.entregar("T-20261024-01", ["x"], pruebas=lambda: (False, "FALLA"))
        self.assertEqual(self.s.d["tareas"]["T-20261024-01"]["estado"], "en_ejecucion")


class Presupuesto(Base):
    def test_parada_por_tiempo_con_exceso(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1, estimacion_min=50)
        self.tarea(2, estimacion_min=20)
        self.s.iniciar("T-20261024-01")
        self.reloj.avanzar(45)
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar("T-20261024-02")  # no cabe en los 15 min restantes
        self.reloj.avanzar(20)
        r = self.s.cerrar_ronda()
        self.assertEqual(r["resultado"], "parada_por_limite")
        self.assertEqual(r["exceso_min"], 5.0)
        t = self.s.d["tareas"]["T-20261024-01"]  # punto seguro: no queda huérfana en ejecución
        self.assertEqual((t["estado"], t["verificar_efectos"]), ("lista", True))

    def test_en_evaluacion_de_otra_ronda_cuenta_para_el_tope(self):
        self.s.iniciar_ronda("pedido")
        for n in range(1, 12):
            self.tarea(n, estimacion_min=1)
        self.s.iniciar("T-20261024-01")
        self.s.entregar("T-20261024-01", ["x"])
        self.reloj.avanzar(61)
        self.s.cerrar_ronda()
        self.s.iniciar_ronda("continúa")
        for n in range(2, 11):
            self.ciclo_ok(f"T-20261024-{n:02d}")
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar("T-20261024-11")
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar_ronda("")  # no arranca sola

    def test_parada_por_diez_completadas(self):
        self.s.iniciar_ronda("pedido")
        for n in range(1, 12):
            self.tarea(n, estimacion_min=1)
        for n in range(1, 9):
            self.ciclo_ok(f"T-20261024-{n:02d}")
        self.s.iniciar("T-20261024-09")
        self.s.iniciar("T-20261024-10")
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar("T-20261024-11")  # 8 hechas + 2 en curso = tope
        for n in (9, 10):
            self.s.entregar(f"T-20261024-{n:02d}", ["x"])
            self.s.evaluar(f"T-20261024-{n:02d}", True, "evaluador")
        with self.assertRaises(ErrorSupervisor):
            self.s.iniciar("T-20261024-11")
        self.assertEqual(self.s.cerrar_ronda()["resultado"], "parada_por_limite")
        self.assertEqual(self.s.iniciar_ronda("continúa")["id"], "R-20261024-02")


class Reanudacion(Base):
    def test_persistencia_y_tarea_interrumpida(self):
        with Supervisor.abrir(self.raiz, self.reloj) as s:
            s.iniciar_ronda("pedido")
            s.crear("T-20261024-01", "objetivo", "criterio", archivos=["docs/a.md"])
            s.crear("T-20261024-02", "otro", "criterio")
            s.iniciar("T-20261024-01")
            s.iniciar("T-20261024-02")
            s.entregar("T-20261024-02", ["b.md"])
            s.evaluar("T-20261024-02", True, "evaluador")
        with Supervisor.abrir(self.raiz, self.reloj) as s:  # sesión nueva
            self.assertEqual(s.reanudar(), ["T-20261024-01"])
            t = s.d["tareas"]["T-20261024-01"]
            self.assertEqual((t["estado"], t["intentos"]), ("lista", 1))
            self.assertIn("comprobar efectos de: T-20261024-01", s.informe_inicio())
            with self.assertRaises(ErrorSupervisor):
                s.iniciar("T-20261024-01")  # primero comprobar efectos
            s.verificar_efectos("T-20261024-01", "a.md no existe: no hubo efecto")
            s.iniciar("T-20261024-01")
            self.assertEqual(s.d["tareas"]["T-20261024-01"]["intentos"], 2)
            self.assertEqual(s.d["tareas"]["T-20261024-02"]["estado"], "completada")  # no se repite
        self.assertFalse((self.raiz / "tareas" / "supervisor" / "estado.lock").exists())

    def test_cerrojo_entre_procesos(self):
        with Supervisor.abrir(self.raiz, self.reloj):
            with self.assertRaises(ErrorSupervisor):
                with Supervisor.abrir(self.raiz, self.reloj, espera=0.2):
                    pass


class Avisos(Base):
    def preparar(self):
        self.s.iniciar_ronda("pedido")
        self.tarea(1)
        self.ciclo_ok("T-20261024-01")
        return self.s.cerrar_ronda()["id"]

    def test_sin_configurar_queda_local(self):
        rid = self.preparar()
        self.assertEqual(self.s.avisar(rid)["estado"], "no_configurado")
        self.assertTrue(self.s.escribir_resumen(rid).is_file())

    def test_un_solo_envio_por_ronda(self):
        rid = self.preparar()
        enviados = []
        transporte = lambda asunto, cuerpo, dest: enviados.append(asunto) or "m1"  # noqa: E731
        self.assertEqual(self.s.avisar(rid, "persona@ejemplo.test", TF(transporte))["estado"], "enviado")
        self.s.avisar(rid, "persona@ejemplo.test", TF(transporte))
        self.assertEqual(len(enviados), 1)
        self.assertIn(rid, enviados[0])
        self.assertNotIn("persona@ejemplo.test", str(self.s.d))  # el destinatario no se guarda

    def test_reintentos_limitados(self):
        rid = self.preparar()
        llamadas = []

        def falla(*_):
            llamadas.append(1)
            raise EnvioNoRealizado("servidor rechazó la conexión")
        a = self.s.avisar(rid, "persona@ejemplo.test", TF(falla))
        self.assertEqual((a["estado"], len(llamadas)), ("fallido", 3))  # 1 + 2 reintentos
        self.s.avisar(rid, "persona@ejemplo.test", TF(falla))
        self.assertEqual(len(llamadas), 3)
        self.assertTrue(self.s.escribir_resumen(rid).is_file())  # el resumen local se conserva

    def test_error_ambiguo_no_se_reintenta(self):
        rid = self.preparar()
        llamadas = []

        def timeout(*_):
            llamadas.append(1)
            raise TimeoutError()
        self.assertEqual(self.s.avisar(rid, "persona@ejemplo.test", TF(timeout))["estado"], "verificar")
        self.assertEqual(len(llamadas), 1)

    def test_no_se_avisa_con_la_ronda_abierta(self):
        self.s.iniciar_ronda("pedido")
        with self.assertRaises(ErrorSupervisor):
            self.s.avisar(self.s.ronda_abierta()["id"], "persona@ejemplo.test", TF(lambda *_: "m"))

    def test_resumen_conserva_ids_y_rutas(self):
        rid = self.preparar()
        self.s.d["tareas"]["T-20261024-01"]["evidencias"] = [
            "clientes/mi-futuro/evaluaciones/2026-10-24-auditoria-semanal/resultado.json",
            "token sk-abcdefghijklmnopqrstuvwxyz123456"]
        texto = self.s.resumen(rid)
        self.assertIn(f"Resumen de ronda {rid}", texto)
        self.assertIn("2026-10-24-auditoria-semanal/resultado.json", texto)
        self.assertNotIn("abcdefghijklmnopqrstuvwxyz", texto)

    def test_marcadores_en_la_entrada_no_rompen_el_resumen(self):
        rid = self.preparar()
        self.s.d["tareas"]["T-20261024-01"]["evidencias"] = ["ver §7§ y \x009\x00",
                                                             "R-20261024-01 token=abc123"]
        texto = self.s.resumen(rid)
        self.assertIn("R-20261024-01", texto)
        self.assertNotIn("abc123", texto)

    def test_evidencias_con_secretos_y_telefonos(self):
        rid = self.preparar()
        self.s.d["tareas"]["T-20261024-01"]["evidencias"] = [
            "api_key: abcd1234efgh", "Authorization: Bearer abcdef123456",
            "clientes/x/priv/ghp_ABCDEFGHIJKLMNOPQRSTUVWX1234", "notas/3001234567"]
        texto = self.s.resumen(rid)
        for fuga in ("abcd1234efgh", "abcdef123456", "ghp_ABCDEFGHIJKLMNOPQRSTUVWX1234", "3001234567"):
            self.assertNotIn(fuga, texto)

    def test_envio_interrumpido_no_se_reenvia_a_ciegas(self):
        rid = self.preparar()
        self.s.d["avisos"][rid] = {"estado": "enviando", "intentos": 1, "errores": [], "id_mensaje": None}
        self.s.reanudar()
        llamadas = []
        a = self.s.avisar(rid, "persona@ejemplo.test", TF(lambda *_: llamadas.append(1) or "m"))
        self.assertEqual((a["estado"], llamadas), ("verificar", []))
        a = self.s.conciliar_aviso(rid, "enviado", "Henry", "visto en la bandeja de entrada del destinatario")
        self.assertEqual(a["estado"], "enviado")


class Integracion(Base):
    def test_hook_impide_editar_el_estado(self):
        for ruta in ("tareas/supervisor/estado.json", "tareas/supervisor/estado.tmp"):
            ev = {"tool_name": "Write", "tool_input": {"file_path": str(self.raiz / ruta)}}
            self.assertIsNotNone(evaluar(ev, str(self.raiz)))
        ev = {"tool_name": "Write", "tool_input": {"file_path": str(self.raiz / "tareas/supervisor/rondas/R.md")}}
        self.assertIsNone(evaluar(ev, str(self.raiz)))

    def test_inicio_de_sesion_solo_informa(self):
        with Supervisor.abrir(self.raiz, self.reloj) as s:
            s.iniciar_ronda("pedido")
            s.crear("T-20261024-01", "objetivo", "criterio")
            s.iniciar("T-20261024-01")
        texto = traspaso_hook._supervisor_inicio(self.raiz, "startup")
        self.assertIn("en ejecución según la cola", texto)
        self.assertIn("T-20261024-01", texto)
        # otra sesión podría seguir con ella: el inicio no la mueve
        self.assertEqual(Supervisor(self.raiz).d["tareas"]["T-20261024-01"]["estado"], "en_ejecucion")


if __name__ == "__main__":
    unittest.main()
