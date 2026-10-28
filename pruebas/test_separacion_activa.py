"""Separación entre clientes en el código activo (T-20261027-28, hallazgos altos de docs/aislamiento-clientes.md §3).

Cada prueba reproduce un fallo del código anterior y comprueba la corrección. Solo usa clientes y archivos
ficticios en directorios temporales: nunca el estado real ni las carpetas reales de clientes/.

- Junctions: _winapi.CreateJunction (solo Windows; si no existe, la prueba se omite con el motivo).
- Enlaces duros: os.link.
- Enlaces simbólicos: os.symlink puede exigir privilegios; si falla, la prueba se omite con el motivo.
"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

from base import politica
from botops.aislamiento import (RESERVADOS, ErrorAislamiento, carpeta_cliente, ruta_cliente, ruta_de_tarea,
                                validar_id)
from botops.supervisor import ErrorSupervisor, Supervisor

try:
    import _winapi
except ImportError:  # no es Windows
    _winapi = None


def junction(destino: Path, enlace: Path):
    if _winapi is None or not hasattr(_winapi, "CreateJunction"):
        raise unittest.SkipTest("sin _winapi.CreateJunction (no es Windows): no se pueden crear junctions")
    _winapi.CreateJunction(str(destino), str(enlace))


def symlink(destino: Path, enlace: Path, carpeta: bool = False):
    try:
        os.symlink(destino, enlace, target_is_directory=carpeta)
    except (OSError, NotImplementedError) as e:
        raise unittest.SkipTest(f"os.symlink no disponible sin privilegios ({type(e).__name__}): "
                                "no se puede reproducir el caso del enlace simbólico") from None


def enlace_duro(destino: Path, enlace: Path):
    try:
        os.link(destino, enlace)
    except (OSError, NotImplementedError) as e:
        raise unittest.SkipTest(f"os.link no disponible en este sistema de archivos ({type(e).__name__})") from None


class Arbol(unittest.TestCase):
    """Repositorio ficticio con dos clientes (alfa y beta), recursos comunes y el estado vacío."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self._tmp.name)
        for c in ("alfa", "beta"):
            carpeta = self.raiz / "clientes" / c
            (carpeta / "privado").mkdir(parents=True)
            (carpeta / "auditorias").mkdir()
            (carpeta / "politica.json").write_text(json.dumps(politica(c)), encoding="utf-8")
            (carpeta / "privado" / "secreto.txt").write_text(f"secreto ficticio de {c}", encoding="utf-8")
            (carpeta / "auditorias" / "a.md").write_text(f"auditoría ficticia de {c}", encoding="utf-8")
        (self.raiz / "clientes" / "_plantilla").mkdir()
        (self.raiz / "clientes" / "_plantilla" / "perfil.md").write_text("plantilla", encoding="utf-8")
        for carpeta in ("docs", "tareas", "herramientas/botops", "pruebas", "conectores", "conocimiento",
                        ".claude/agents"):
            (self.raiz / carpeta).mkdir(parents=True)
        (self.raiz / "herramientas" / "botops" / "x.py").write_text("X = 1\n", encoding="utf-8")
        (self.raiz / "docs" / "x.md").write_text("doc", encoding="utf-8")
        self.s = Supervisor(self.raiz)

    def tearDown(self):
        self._tmp.cleanup()

    def crear(self, n, cliente, archivos):
        return self.s.crear(f"T-20261027-{n:02d}", f"objetivo ficticio {n}", "criterio ficticio",
                            cliente=cliente, archivos=archivos)

    def secreto_beta(self) -> Path:
        return self.raiz / "clientes" / "beta" / "privado" / "secreto.txt"


# ── Hallazgo 1: crear() aceptaba archivos y carpetas de otro cliente ──────────────────────────────
class CrearNoCruzaClientes(Arbol):
    def test_archivo_de_otro_cliente_rechazado(self):
        # Antes: crear() guardaba la ruta sin validarla.
        for ruta in ("clientes/beta/auditorias/a.md", "clientes/beta/auditorias/", "clientes/beta/",
                     "Clientes/Beta/auditorias/a.md", "clientes\\beta\\auditorias\\a.md"):
            with self.assertRaises(ErrorSupervisor, msg=ruta):
                self.crear(1, "alfa", [ruta])
        self.assertEqual(self.s.d["tareas"], {})

    def test_tarea_comun_no_declara_carpetas_de_cliente(self):
        for ruta in ("clientes/beta/auditorias/a.md", "clientes/alfa/auditorias/", "clientes/"):
            with self.assertRaises(ErrorSupervisor, msg=ruta):
                self.crear(1, "comun", [ruta])

    def test_cliente_invalido_o_inexistente(self):
        for cliente in ("gamma", "alfa\n", "Alfa", "../beta", "_plantilla", "", "comun\n"):
            with self.assertRaises(ErrorSupervisor, msg=repr(cliente)):
                self.crear(1, cliente, ["docs/x.md"])

    def test_archivos_como_cadena_rechazado(self):
        with self.assertRaises(ErrorSupervisor):
            self.crear(1, "alfa", "clientes/beta/auditorias/a.md")

    def test_formas_ambiguas_rechazadas(self):
        # Cierre por defecto: lo que no se puede validar sin ambigüedad no se acepta.
        malas = [
            str(self.secreto_beta()),  # absoluta
            "\\\\?\\" + str(self.secreto_beta()), "\\\\.\\" + str(self.secreto_beta()),  # NT / dispositivo
            "\\??\\C:\\x", "//servidor/recurso/x", "\\\\servidor\\recurso\\x",  # UNC
            "C:x", "C:docs/x.md", "/docs/x.md", "docs/x.md:flujo",  # unidad, raíz, flujo alterno
            "docs/../clientes/beta/auditorias/a.md", "docs/./x.md", "docs//x.md", "..",  # .. y no normalizadas
            "clientes/beta./auditorias/a.md", "clientes/beta /a.md", "docs/x.md.", "docs/x.md ",
            "CLIENT~1/beta/auditorias/a.md",  # nombre corto 8.3
            "docs/CON", "docs/con.txt", "docs/NUL.md", "docs/COM1", "docs/LPT9.x", "docs/CONIN$", "docs/CONOUT$",
            "docs/x.md\n", "docs/x\r.md", "docs/\tx.md", "docs/x\x00.md", "docs/x*.md", "docs/x?.md", "",
        ]
        for ruta in malas:
            with self.assertRaises(ErrorSupervisor, msg=repr(ruta)):
                self.crear(1, "alfa", [ruta])

    def test_fuera_de_los_recursos_permitidos(self):
        for cliente, ruta in (("alfa", ".claude/agents/x.md"), ("alfa", "CLAUDE.md"), ("alfa", "motores/x"),
                              ("comun", ".git/"), ("comun", "salida/x.md"), ("alfa", "clientes/_plantilla/x")):
            with self.assertRaises(ErrorSupervisor, msg=f"{cliente}: {ruta}"):
                self.crear(1, cliente, [ruta])


# ── Archivos reservados: declarar una carpeta no los esquiva ────────────────────────────────────
class Reservados(Arbol):
    def test_lista_unica(self):
        for r in (".claude/settings.json", "clientes/*/politica.json", "clientes/*/privado",
                  "tareas/supervisor/estado.json"):
            self.assertIn(r, RESERVADOS)

    def test_reservado_directo_o_por_carpeta_padre(self):
        casos = [("alfa", "clientes/alfa/politica.json"), ("alfa", "clientes/alfa/"), ("alfa", "clientes/alfa"),
                 ("alfa", "clientes/alfa/privado/secreto.txt"), ("alfa", "clientes/alfa/privado/"),
                 ("alfa", "CLIENTES/ALFA/POLITICA.JSON"), ("comun", ".claude/settings.json"), ("comun", ".claude/"),
                 ("comun", ".claude"), ("comun", ".claude/settings.local.json"), ("comun", "tareas/"),
                 ("comun", "tareas/supervisor/"), ("alfa", "tareas/supervisor/estado.json"),
                 ("comun", "clientes/_plantilla/politica.json"), ("comun", "clientes/_plantilla/")]
        for cliente, ruta in casos:
            with self.assertRaises(ErrorSupervisor, msg=f"{cliente}: {ruta}"):
                self.crear(1, cliente, [ruta])


# ── Operaciones legítimas ───────────────────────────────────────────────────────────────────────
class Legitimas(Arbol):
    def test_cliente_propio_y_comunes(self):
        t = self.crear(1, "alfa", ["clientes/alfa/auditorias/a.md", "clientes/alfa/auditorias/", "docs/x.md",
                                   "tareas/registro.md", "herramientas/botops/x.py", "pruebas/", "conectores/",
                                   "conocimiento/nuevo.md", "clientes/alfa/propuestas/2026-10-27-nueva.md"])
        self.assertEqual(t["cliente"], "alfa")
        self.assertIn("clientes/alfa/auditorias/", t["archivos"])

    def test_tarea_comun(self):
        t = self.crear(1, "comun", [".claude/agents/", "CLAUDE.md", "AGENTS.md", "docs/decisiones/",
                                    "clientes/_plantilla/perfil.md", "motores/claude/README.md"])
        self.assertEqual(t["cliente"], "comun")

    def test_barra_invertida_se_normaliza(self):
        t = self.crear(1, "alfa", ["docs\\x.md"])
        self.assertEqual(t["archivos"], ["docs/x.md"])

    def test_huella_de_tarea_legitima(self):
        t = self.crear(1, "alfa", ["clientes/alfa/auditorias/", "herramientas/botops/x.py"])
        h = self.s._huella(t)
        (self.raiz / "clientes" / "alfa" / "auditorias" / "a.md").write_text("cambio", encoding="utf-8")
        self.assertNotEqual(self.s._huella(t), h)

    def test_ruta_cliente_legitima(self):
        r = ruta_cliente("alfa", "privado/secreto.txt", self.raiz)
        self.assertEqual(r.read_text(encoding="utf-8"), "secreto ficticio de alfa")


# ── Hallazgo 2: huella y conjunto probado seguían enlaces hacia otro cliente ─────────────────────
class HuellaSinEnlaces(Arbol):
    def tarea_alfa(self):
        return self.crear(1, "alfa", ["clientes/alfa/auditorias/"])

    def assert_huella_no_lee(self, t):
        # Antes: la huella cambiaba al modificar el archivo de beta (lo leía a través del enlace).
        with self.assertRaises(ErrorSupervisor):
            self.s._huella(t)

    def test_junction_en_carpeta_declarada_creada_despues(self):
        t = self.tarea_alfa()
        junction(self.raiz / "clientes" / "beta" / "privado", self.raiz / "clientes" / "alfa" / "auditorias" / "j")
        self.assert_huella_no_lee(t)

    def test_enlace_duro_en_carpeta_declarada_creado_despues(self):
        t = self.tarea_alfa()
        enlace_duro(self.secreto_beta(), self.raiz / "clientes" / "alfa" / "auditorias" / "copia.txt")
        self.assert_huella_no_lee(t)

    def test_symlink_en_carpeta_declarada_creado_despues(self):
        t = self.tarea_alfa()
        symlink(self.secreto_beta(), self.raiz / "clientes" / "alfa" / "auditorias" / "s.txt")
        self.assert_huella_no_lee(t)

    def test_carpeta_declarada_convertida_en_junction(self):
        t = self.tarea_alfa()
        auditorias = self.raiz / "clientes" / "alfa" / "auditorias"
        (auditorias / "a.md").unlink()
        auditorias.rmdir()
        junction(self.raiz / "clientes" / "beta" / "privado", auditorias)
        self.assert_huella_no_lee(t)

    def test_crear_rechaza_carpeta_con_enlaces(self):
        # Antes: crear() aceptaba la carpeta y la huella leía los archivos de beta.
        auditorias = self.raiz / "clientes" / "alfa" / "auditorias"
        junction(self.raiz / "clientes" / "beta" / "privado", auditorias / "j")
        with self.assertRaises(ErrorSupervisor):
            self.crear(1, "alfa", ["clientes/alfa/auditorias/"])
        os.rmdir(auditorias / "j")  # quitar una junction no toca su destino
        enlace_duro(self.secreto_beta(), auditorias / "copia.txt")
        with self.assertRaises(ErrorSupervisor):
            self.crear(1, "alfa", ["clientes/alfa/auditorias/"])
        with self.assertRaises(ErrorSupervisor):
            self.crear(1, "alfa", ["clientes/alfa/auditorias/copia.txt"])
        self.assertTrue(self.secreto_beta().is_file())

    def test_ruta_comun_que_es_junction_hacia_cliente(self):
        junction(self.raiz / "clientes" / "beta" / "privado", self.raiz / "docs" / "j")
        with self.assertRaises(ErrorSupervisor):
            self.crear(1, "alfa", ["docs/j/secreto.txt"])
        with self.assertRaises(ErrorSupervisor):
            self.crear(1, "comun", ["docs/"])

    def test_conjunto_probado_no_entra_por_junctions(self):
        # Antes: _conjunto_probado recorría herramientas/ con rglob y entraba por la junction.
        (self.raiz / "clientes" / "beta" / "datos.json").write_text('{"secreto": 1}', encoding="utf-8")
        junction(self.raiz / "clientes" / "beta", self.raiz / "herramientas" / "j")
        with self.assertRaises(ErrorSupervisor):
            self.s._conjunto_probado()
        t = self.crear(1, "comun", ["herramientas/botops/x.py"])
        with self.assertRaises(ErrorSupervisor):
            self.s._huella(t)

    def test_conjunto_probado_con_enlace_duro(self):
        enlace_duro(self.raiz / "clientes" / "beta" / "politica.json", self.raiz / "pruebas" / "p.json")
        with self.assertRaises(ErrorSupervisor):
            self.s._conjunto_probado()

    def test_carpeta_comun_entera_es_junction(self):
        os.rmdir(self.raiz / "conectores")
        junction(self.raiz / "clientes" / "beta", self.raiz / "conectores")
        with self.assertRaises(ErrorSupervisor):
            self.s._conjunto_probado()

    def test_huella_revalida_el_ambito(self):
        # Una tarea guardada antes de la corrección (o editada a mano) con una ruta de otro cliente no
        # se entrega: la huella vuelve a validar el ámbito.
        t = self.crear(1, "alfa", ["docs/x.md"])
        t["archivos"].append("clientes/beta/auditorias/a.md")
        with self.assertRaises(ErrorSupervisor):
            self.s._huella(t)


# ── Hallazgo 3: ruta_cliente aceptaba enlaces duros y una carpeta de cliente que es junction ────
class RutaClienteSinEnlaces(Arbol):
    def test_enlace_duro_hacia_otro_cliente(self):
        enlace_duro(self.secreto_beta(), self.raiz / "clientes" / "alfa" / "privado" / "copia.txt")
        # Antes: devolvía la ruta y se leía el secreto de beta.
        with self.assertRaises(ErrorAislamiento):
            ruta_cliente("alfa", "privado/copia.txt", self.raiz)

    def test_carpeta_de_cliente_que_es_junction(self):
        junction(self.raiz / "clientes" / "beta", self.raiz / "clientes" / "gamma")
        with self.assertRaises(ErrorAislamiento):
            ruta_cliente("gamma", "privado/secreto.txt", self.raiz)
        with self.assertRaises(ErrorAislamiento):
            carpeta_cliente("gamma", self.raiz)

    def test_carpeta_clientes_que_es_junction(self):
        otra = self.raiz / "otra"
        (otra / "alfa" / "privado").mkdir(parents=True)
        (otra / "alfa" / "privado" / "x.txt").write_text("x", encoding="utf-8")
        raiz2 = self.raiz / "raiz2"
        raiz2.mkdir()
        junction(otra, raiz2 / "clientes")
        with self.assertRaises(ErrorAislamiento):
            ruta_cliente("alfa", "privado/x.txt", raiz2)

    def test_symlink_hacia_otro_cliente(self):
        symlink(self.secreto_beta(), self.raiz / "clientes" / "alfa" / "privado" / "s.txt")
        with self.assertRaises(ErrorAislamiento):
            ruta_cliente("alfa", "privado/s.txt", self.raiz)

    def test_junction_interna_hacia_otro_cliente(self):
        junction(self.raiz / "clientes" / "beta" / "privado", self.raiz / "clientes" / "alfa" / "privado" / "j")
        with self.assertRaises(ErrorAislamiento):
            ruta_cliente("alfa", "privado/j/secreto.txt", self.raiz)

    def test_formas_ambiguas(self):
        for ruta in ("", "privado/x\n", "privado/CON", "privado/CONOUT$", "\\\\?\\C:\\x", "C:x", "privado/./x",
                     "privado/../privado/secreto.txt", "privado/x:flujo", "PRIVAD~1/secreto.txt"):
            with self.assertRaises(ErrorAislamiento, msg=repr(ruta)):
                ruta_cliente("alfa", ruta, self.raiz)


class ValidarId(unittest.TestCase):
    def test_salto_de_linea_final(self):
        # Antes: _ID_VALIDO.match con «$» aceptaba «alfa\n».
        for malo in ("alfa\n", "alfa\r\n", "comun", "COMUN", " alfa", "alfa-", "-alfa", "alfa--beta"):
            with self.assertRaises(ErrorAislamiento, msg=repr(malo)):
                validar_id(malo)
        self.assertEqual(validar_id("mi-futuro"), "mi-futuro")

    def test_ruta_de_tarea_cliente_comun_no_es_un_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "clientes" / "comun").mkdir(parents=True)
            # «comun» es el ámbito interno: no se trata como la carpeta de un cliente.
            with self.assertRaises(ErrorAislamiento):
                ruta_de_tarea("comun", "clientes/comun/x.md", tmp)


@unittest.skipUnless(sys.platform == "win32", "comprobación específica de Windows")
class EntornoWindows(unittest.TestCase):
    def test_version_y_api(self):
        # Lo que se usa: lstat con st_reparse_tag (Windows, 3.8+) y, si existe, os.path.isjunction (3.12+).
        self.assertGreaterEqual(sys.version_info[:2], (3, 8))
        self.assertTrue(hasattr(os.lstat(__file__), "st_reparse_tag"))


if __name__ == "__main__":
    unittest.main()
