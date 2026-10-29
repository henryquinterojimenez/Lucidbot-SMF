"""Supervisor de ejecución por rondas (ADR 0015).

Cola persistente de tareas, decisiones humanas agrupadas, presupuesto de ronda y
avisos sin duplicados. Estado en tareas/supervisor/estado.json; solo se cambia
con este módulo (el hook impide editarlo con las herramientas de archivos).

Controles que hace cumplir el código:
  - transiciones de estado válidas y criterio de terminación obligatorio;
  - máximo 3 tareas en ejecución y ningún archivo compartido entre ellas;
  - 2 correcciones tras la primera evaluación fallida; el mismo fallo sin
    evidencia nueva bloquea; no se admite una tarea con el objetivo de otra
    no completada (sucesora para reiniciar el contador);
  - evaluador distinto del responsable;
  - ronda: 10 tareas completadas o 60 minutos; no se inicia una tarea cuya
    estimación no cabe; una ronda nueva exige registrar quién la autorizó;
  - decisiones humanas: solo una respuesta registrada desbloquea, y solo las
    tareas ligadas a esa decisión; el silencio no cambia nada;
  - avisos: uno por ronda; como máximo 1 intento inicial + 2 reintentos, y solo
    se reintenta un fallo confirmado y transitorio. Un error que exige corrección
    (credenciales, configuración, política) no se reintenta. Si un envío quedó a
    medias se marca «verificar»: una persona lo concilia con evidencia
    (conciliar_aviso) y solo una decisión explícita (reenviar_aviso) permite otro
    intento. El cuerpo preparado queda con su huella (huella_cuerpo) y solo se
    acepta un transporte con el contrato TransporteAviso, que no entrega un
    contenido construido con otra huella. La recepción se anota con
    confirmar_recepcion, sin cambiar el estado.
  - «quien» en conciliar, reenviar y confirmar rechaza unos pocos nombres de
    agente: es un control de procedimiento, no una verificación de identidad
    (P32). Esos comandos los ejecuta Henry; el hook los bloquea a los agentes.
  - la autorización de una ronda es la referencia, escrita en el registro, a
    la instrucción de la persona; no es prueba independiente de quién la dio.

Lo que depende del comportamiento del agente está en ADR 0015.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path

from .aislamiento import (RAIZ, ErrorAislamiento, carpeta_cliente, es_enlace, recorrer_sin_enlaces,
                          ruta_de_tarea, sin_enlace_duro, sin_enlaces_en_ruta)
from .redaccion import redactar

CARPETA = Path("tareas") / "supervisor"
ESTADOS = ("pendiente", "lista", "en_ejecucion", "en_evaluacion", "completada",
           "bloqueada_humano", "bloqueada_tecnica", "cancelada")
FINALES = {"completada", "cancelada"}
LIMITES = {"especialistas": 3, "correcciones": 2, "tareas_ronda": 10, "minutos_ronda": 60,
           "reintentos_aviso": 2}
RESULTADOS_RONDA = ("finalizacion_completa", "parada_por_limite", "bloqueo_humano", "bloqueo_tecnico")
# «finalizacion_completa» se refiere al lote de tareas de la ronda, nunca al proyecto.
TEXTO_RESULTADO = {
    "finalizacion_completa": "lote de la ronda completado (no significa proyecto terminado)",
    "parada_por_limite": "parada por límite de la ronda",
    "bloqueo_humano": "detenida: lo que queda espera decisiones humanas",
    "bloqueo_tecnico": "detenida: lo que queda está bloqueado técnicamente",
}
EVALUADOR_INDEPENDIENTE = "evaluador independiente"  # _norm("evaluador-independiente")
MAX_ADELANTO_INICIO_MIN = 180
_TAREA = re.compile(r"^T-\d{8}-\d{2}$")
# «H1: x» o «H1 - x» (guion entre espacios: «H1-H2 pendientes» no es una respuesta).
_RESPUESTA = re.compile(r"(?i)\b(H\d+)\s*(?::|\s[-–]\s)\s*([^;\n]+)")
# Se protegen de la redacción solo los ids de ronda y los nombres fechados del repositorio
# (AAAA-MM-DD-tema en minúsculas); todo lo demás pasa por redactar().
_PROTEGIDO = re.compile(r"\bR-\d{8}-\d{2}\b|\b\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\b")
CERROJO_ABANDONADO_S = 600


class ErrorSupervisor(Exception):
    pass


class EnvioNoRealizado(Exception):
    """El transporte la lanza cuando sabe que el mensaje NO salió; se puede reintentar.
    Cualquier otra excepción es ambigua (pudo llegar) y deja el aviso en «verificar»."""


class EnvioRequiereCorreccion(EnvioNoRealizado):
    """El mensaje NO salió, pero reintentar no lo arregla: credenciales, configuración, política o un
    rechazo permanente. avisar() no reintenta: queda «requiere_correccion» hasta que la persona lo
    corrija y autorice otro intento con reenviar_aviso()."""


# Conciliación manual de un aviso en «verificar» (P29): la decide una persona, queda quién, cuándo y con
# qué evidencia, y nunca envía ni reintenta nada por sí misma.
RESULTADOS_CONCILIACION = {"enviado": "envío confirmado", "no_enviado": "no enviado, confirmado",
                           "incierto": "resultado todavía incierto"}
# Filtro de errores evidentes, NO verificación de identidad (P32): cualquier otro nombre pasa. Quién ejecuta
# estos comandos lo controla el procedimiento (los ejecuta Henry; el hook los bloquea a los agentes).
_NO_PERSONAS = {"claude", "sesion principal", "agente", "supervisor", EVALUADOR_INDEPENDIENTE}


def _norm(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto.lower())
    t = re.sub(r"[\s_\-]+", " ", "".join(c for c in t if not unicodedata.combining(c)))
    return t.strip(" .")


def _redactar(texto: str) -> str:
    protegidos = []

    def guardar(m):
        protegidos.append(m.group(0))
        return f"\x00{len(protegidos) - 1}\x00"
    # El NUL se quita de la entrada antes, as\u00ed que los marcadores no pueden venir de ella.
    salida = redactar(_PROTEGIDO.sub(guardar, str(texto).replace("\x00", "")))
    return re.sub("\x00(\\d+)\x00",
                  lambda m: protegidos[int(m.group(1))] if int(m.group(1)) < len(protegidos) else "", salida)


def huella_cuerpo(cuerpo: str) -> str:
    """SHA-256 del cuerpo del aviso (saltos de línea normalizados): integridad entre lo preparado y lo enviado."""
    return hashlib.sha256(cuerpo.replace("\r\n", "\n").strip().encode("utf-8")).hexdigest()


class TransporteAviso:
    """Contrato de todo transporte de avisos, actual o futuro (P32): avisar() solo acepta instancias de
    esta clase. __call__ construye el mensaje, comprueba que el contenido construido tiene la huella del
    cuerpo preparado por avisar() y solo entonces lo entrega. Una subclase implementa construir(),
    contenido() y entregar(), y no puede redefinir __call__ al declararse.

    Límite (P32): es un contrato de estructura, no una garantía. Depende de que la subclase lo cumpla de
    buena fe: contenido() tiene que leer el mensaje construido y entregar() tiene que enviar ese mismo
    mensaje. Asignar __call__ después de crear la clase también lo saltaría. Cada transporte nuevo se
    revisa y se prueba como TransporteSMTP."""

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if "__call__" in cls.__dict__:
            raise TypeError(f"{cls.__name__}: un transporte de avisos no redefine __call__ (contrato de integridad)")

    def __call__(self, asunto: str, cuerpo: str, destinatario: str, huella: str) -> str:
        try:
            mensaje = self.construir(asunto, cuerpo, destinatario)
            coincide = bool(huella) and huella_cuerpo(self.contenido(mensaje)) == huella
        except EnvioNoRealizado:
            raise
        except Exception as e:  # noqa: BLE001 - antes de entregar nada ha salido
            raise EnvioRequiereCorreccion(f"no se pudo construir o leer el mensaje ({type(e).__name__}); no salió") from None
        if not coincide:
            raise EnvioRequiereCorreccion("el contenido construido no coincide con la huella del cuerpo preparado; "
                                          "no salió")
        return self.entregar(mensaje, asunto, cuerpo, destinatario)

    def construir(self, asunto: str, cuerpo: str, destinatario: str):
        raise NotImplementedError

    def contenido(self, mensaje) -> str:
        """El texto que realmente saldría, leído del mensaje construido (no el cuerpo recibido)."""
        raise NotImplementedError

    def entregar(self, mensaje, asunto: str, cuerpo: str, destinatario: str) -> str:
        raise NotImplementedError


def _solapan(a: str, b: str) -> bool:
    # Sin distinguir mayúsculas: en Windows «Docs/x.md» y «docs/x.md» son el mismo archivo.
    a, b = a.strip("/").lower(), b.strip("/").lower()
    return a == b or a.startswith(b + "/") or b.startswith(a + "/")


def _vacio() -> dict:
    return {"version": 1, "tareas": {}, "decisiones": {}, "rondas": [], "avisos": {}}


class Supervisor:
    def __init__(self, raiz: Path = RAIZ, reloj=None):
        self.raiz = Path(raiz)
        self.carpeta = self.raiz / CARPETA
        self.ruta = self.carpeta / "estado.json"
        self.reloj = reloj or (lambda: datetime.now().astimezone())
        self.d = json.loads(self.ruta.read_text(encoding="utf-8")) if self.ruta.is_file() else _vacio()

    # ── persistencia ─────────────────────────────────────────────────────
    @classmethod
    @contextmanager
    def abrir(cls, raiz: Path = RAIZ, reloj=None, espera: float = 10.0):
        """Carga con bloqueo entre procesos y guarda al salir sin error."""
        carpeta = Path(raiz) / CARPETA
        carpeta.mkdir(parents=True, exist_ok=True)
        cerrojo = carpeta / "estado.lock"
        limite = time.monotonic() + espera
        while True:
            try:
                os.close(os.open(cerrojo, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
                break
            except FileExistsError:
                try:
                    abandonado = time.time() - cerrojo.stat().st_mtime > CERROJO_ABANDONADO_S
                except FileNotFoundError:  # el otro proceso lo liberó entre medio
                    continue
                if abandonado:
                    cerrojo.unlink(missing_ok=True)
                elif time.monotonic() > limite:
                    raise ErrorSupervisor("el estado del supervisor está en uso por otro proceso")
                time.sleep(0.1)
        try:
            s = cls(raiz, reloj)
            yield s
            s.guardar()
        finally:
            cerrojo.unlink(missing_ok=True)

    def guardar(self) -> None:
        self.carpeta.mkdir(parents=True, exist_ok=True)
        tmp = self.ruta.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.d, ensure_ascii=False, indent=1), encoding="utf-8")
        for intento in range(5):  # en Windows falla si un lector tiene el archivo abierto
            try:
                os.replace(tmp, self.ruta)
                return
            except PermissionError:
                if intento == 4:
                    raise
                time.sleep(0.2)

    def _ahora(self) -> datetime:
        return self.reloj()

    def _t(self, tid: str) -> dict:
        if tid not in self.d["tareas"]:
            raise ErrorSupervisor(f"tarea inexistente: {tid}")
        return self.d["tareas"][tid]

    def _mover(self, t: dict, a: str, nota: str = "") -> None:
        t["historial"].append({"fecha": self._ahora().isoformat(timespec="seconds"),
                               "de": t["estado"], "a": a, "nota": nota})
        t["estado"] = a

    # ── tareas ───────────────────────────────────────────────────────────
    def crear(self, tid: str, objetivo: str, criterio: str, *, cliente: str = "comun",
              dependencias=(), decisiones=(), alcance: str = "", responsable: str = "sesion-principal",
              archivos=(), estimacion_min: int = 15, siguiente_accion: str = "") -> dict:
        if not _TAREA.match(tid):
            raise ErrorSupervisor(f"id inválido: {tid!r} (formato T-AAAAMMDD-NN)")
        if tid in self.d["tareas"]:
            raise ErrorSupervisor(f"la tarea {tid} ya existe")
        if not criterio.strip():
            raise ErrorSupervisor("toda tarea necesita un criterio verificable de terminación")
        archivos = self._validar_archivos(cliente, archivos)
        for dep in dependencias:
            self._t(dep)
        for h in decisiones:
            if h not in self.d["decisiones"]:
                raise ErrorSupervisor(f"decisión inexistente: {h}")
        for otra in self.d["tareas"].values():
            if otra["estado"] != "completada" and _norm(otra["objetivo"]) == _norm(objetivo):
                raise ErrorSupervisor(f"ya existe {otra['id']} con ese objetivo ({otra['estado']}): "
                                      "no se crean sucesoras para reiniciar intentos")
        t = {"id": tid, "cliente": cliente, "objetivo": objetivo, "criterio": criterio,
             "dependencias": list(dependencias), "decisiones": list(decisiones), "alcance": alcance,
             "responsable": responsable, "archivos": list(archivos), "evidencias": [],
             "estimacion_min": self._minutos(estimacion_min), "estado": "pendiente", "intentos": 0,
             "evaluaciones_fallidas": 0, "fallos": [], "resultado": "", "motivo_bloqueo": "",
             "verificar_efectos": False, "siguiente_accion": siguiente_accion, "historial": []}
        self.d["tareas"][tid] = t
        for h in t["decisiones"]:
            if tid not in self.d["decisiones"][h]["tareas"]:
                self.d["decisiones"][h]["tareas"].append(tid)
        self._refrescar()
        return t

    def _validar_archivos(self, cliente: str, archivos) -> list[str]:
        """Separación entre clientes (docs/aislamiento-clientes.md): el cliente tiene carpeta en clientes/ (o es
        «comun») y cada ruta pasa aislamiento.ruta_de_tarea (carpeta propia o recursos comunes permitidos, sin
        reservados, enlaces, junctions ni enlaces duros). Devuelve las rutas normalizadas."""
        if isinstance(archivos, (str, bytes)):
            raise ErrorSupervisor("archivos debe ser una lista de rutas, no una cadena")
        try:
            if cliente != "comun" and not carpeta_cliente(cliente, self.raiz).is_dir():
                raise ErrorAislamiento(f"el cliente {cliente!r} no tiene carpeta en clientes/")
            return [ruta_de_tarea(cliente, a, self.raiz) for a in archivos]
        except ErrorAislamiento as e:
            raise ErrorSupervisor(f"archivos de la tarea: {e}") from None

    @staticmethod
    def _minutos(valor) -> int:
        try:
            return max(int(valor), 1)
        except (TypeError, ValueError):
            raise ErrorSupervisor(f"estimacion_min debe ser un número de minutos, no {valor!r}") from None

    def _decision_pendiente(self, t: dict) -> bool:
        return any(self.d["decisiones"][h]["estado"] != "respondida" for h in t["decisiones"])

    def _refrescar(self) -> None:
        for t in self.d["tareas"].values():
            if t["estado"] == "bloqueada_humano" and not self._decision_pendiente(t):
                self._mover(t, "pendiente", "decisión humana respondida")
            if t["estado"] == "pendiente":
                canceladas = [x for x in t["dependencias"] if self.d["tareas"][x]["estado"] == "cancelada"]
                if canceladas:
                    t["motivo_bloqueo"] = "dependencia cancelada: " + ", ".join(canceladas)
                    self._mover(t, "bloqueada_tecnica", t["motivo_bloqueo"])
                elif self._decision_pendiente(t):
                    self._mover(t, "bloqueada_humano", "espera decisión " + ", ".join(t["decisiones"]))
                elif all(self.d["tareas"][x]["estado"] == "completada" for x in t["dependencias"]):
                    self._mover(t, "lista", "dependencias completadas")

    def en_ejecucion(self) -> list[dict]:
        return [t for t in self.d["tareas"].values() if t["estado"] == "en_ejecucion"]

    def listas(self) -> list[dict]:
        return [t for t in self.d["tareas"].values() if t["estado"] == "lista"]

    def iniciar(self, tid: str) -> dict:
        t = self._t(tid)
        r = self.ronda_abierta()
        if not r:
            raise ErrorSupervisor("no hay una ronda abierta")
        if t["estado"] != "lista":
            raise ErrorSupervisor(f"{tid} está {t['estado']}, no lista")
        if t["verificar_efectos"]:
            raise ErrorSupervisor(f"{tid} se interrumpió: comprueba sus efectos antes de reintentarla")
        activas = self.en_ejecucion()
        if len(activas) >= LIMITES["especialistas"]:
            raise ErrorSupervisor(f"ya hay {len(activas)} tareas en ejecución (máximo {LIMITES['especialistas']})")
        for otra in activas:
            comunes = [a for a in t["archivos"] for b in otra["archivos"] if _solapan(a, b)]
            if comunes:
                raise ErrorSupervisor(f"conflicto de escritura con {otra['id']}: {', '.join(sorted(set(comunes)))}")
        p = self.presupuesto()
        if p["agotado"]:
            raise ErrorSupervisor("presupuesto de ronda agotado")
        en_curso = [x for x in self.d["tareas"].values() if x["estado"] in ("en_ejecucion", "en_evaluacion")]
        if len(en_curso) >= p["tareas_restantes"]:
            raise ErrorSupervisor(f"la ronda admite {p['tareas_restantes']} completadas más y ya hay "
                                  f"{len(en_curso)} en curso")
        if t["estimacion_min"] > p["minutos_restantes"]:
            raise ErrorSupervisor(f"{tid} estima {t['estimacion_min']} min y quedan {p['minutos_restantes']:.0f}")
        t["intentos"] += 1
        t["ronda"] = r["id"]
        self._mover(t, "en_ejecucion", f"intento {t['intentos']}")
        return t

    CODIGO = ("herramientas", "pruebas", "conectores", ".claude")

    @classmethod
    def _es_codigo(cls, t: dict) -> bool:
        # Sin distinguir mayúsculas ni separador: Windows abre «Herramientas/» igual que «herramientas/» (P51)
        rutas = [a.replace("\\", "/").lower() for a in t["archivos"]]
        return any(a.endswith(".py") or a.strip("/").split("/")[0] in cls.CODIGO for a in rutas)

    def _conjunto_probado(self) -> set:
        """Lo que ejecutan las pruebas: código y datos de herramientas/, pruebas/ y conectores/. No sigue
        enlaces: si una de esas carpetas es o contiene un enlace o junction, falla (no los salta)."""
        rutas = set()
        try:
            for carpeta in ("herramientas", "pruebas", "conectores"):
                base = sin_enlaces_en_ruta(self.raiz, [carpeta])
                if base.is_dir():
                    rutas |= {sin_enlace_duro(x) for x in recorrer_sin_enlaces(base) if x.suffix in (".py", ".json")}
        except ErrorAislamiento as e:
            raise ErrorSupervisor(f"no se calcula la huella: {e}") from None
        return rutas

    def _huella(self, t: dict) -> str:
        """Revisión exacta de lo entregado: archivos declarados por la tarea más, si es de código, todo el
        conjunto que ejecutan las pruebas. Si cambia cualquiera de ellos, la evidencia deja de valer
        (también cuando lo cambia otra tarea en paralelo: entonces hay que volver a entregar).
        Antes de leer se vuelve a validar el ámbito de cada ruta con el cliente de la tarea (pudieron cambiar
        el disco o el estado) y no se sigue ningún enlace: con un enlace, junction o enlace duro, falla."""
        rutas = set()
        try:
            for a in self._validar_archivos(t.get("cliente", "comun"), t["archivos"]):
                p = sin_enlaces_en_ruta(self.raiz, a.strip("/").split("/"))
                if p.is_dir():
                    rutas |= set(recorrer_sin_enlaces(p))
                elif p.is_file():
                    rutas.add(p)
            if self._es_codigo(t):
                rutas |= self._conjunto_probado()
            h = hashlib.sha256()
            for p in sorted(rutas):
                h.update(p.relative_to(self.raiz).as_posix().encode() + b"\0" + self._leer(p) + b"\0")
        except ErrorAislamiento as e:
            raise ErrorSupervisor(f"no se calcula la huella: {e}") from None
        return h.hexdigest()[:16]

    @staticmethod
    def _leer(p: Path) -> bytes:
        """Lee un archivo de la huella sin seguir enlaces y sin enlaces duros. La comprobación se hace justo
        antes de leer; un cambio entre ambas sigue siendo posible (docs/aislamiento-clientes.md)."""
        if es_enlace(p):
            raise ErrorAislamiento(f"{p.name!r} es un enlace")
        sin_enlace_duro(p)
        return p.read_bytes()

    def _git(self, *args: str) -> str | None:
        try:
            r = subprocess.run(["git", "-C", str(self.raiz), *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        except OSError:
            return None
        return r.stdout if r.returncode == 0 else None

    def _no_declarados(self, t: dict) -> list | None:
        """Archivos de código modificados respecto al último commit que no declara ninguna tarea activa
        desde ese commit (con movimiento en su historial posterior). None si Git no está disponible."""
        estado = self._git("status", "--porcelain", "-uall")
        if estado is None:
            return None
        ultimo = (self._git("log", "-1", "--format=%cI") or "").strip()
        desde = datetime.fromisoformat(ultimo) if ultimo else None

        def activa(x: dict) -> bool:
            if x is t:
                return True
            if x["estado"] == "cancelada":
                return False
            return desde is None or any(datetime.fromisoformat(h["fecha"]) >= desde for h in x["historial"])
        declarados = [a for x in self.d["tareas"].values() if activa(x) for a in x["archivos"]]
        cambiados = [l[3:].strip().strip('"') for l in estado.splitlines() if l.strip()]
        return sorted(c for c in cambiados if c.split("/")[0] in self.CODIGO
                      and not any(_solapan(c, a) for a in declarados))

    def _ejecutar_pruebas(self) -> tuple[bool, str]:
        try:
            r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "pruebas"], cwd=self.raiz,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        except subprocess.TimeoutExpired:
            return False, "las pruebas superaron 600 s"
        final = [l for l in r.stderr.strip().splitlines() if l.startswith(("Ran ", "OK", "FAILED"))]
        return r.returncode == 0, " · ".join(final[-2:]) or f"código {r.returncode}"

    def entregar(self, tid: str, evidencias, pruebas=None) -> dict:
        """En tareas de código se ejecutan las pruebas aquí mismo y se rechaza la entrega si fallan;
        el resultado queda ligado a la huella de los archivos (pruebas: función inyectable en pruebas)."""
        t = self._t(tid)
        if t["estado"] != "en_ejecucion":
            raise ErrorSupervisor(f"{tid} no está en ejecución")
        evidencias = [e for e in evidencias if str(e).strip()]
        if not evidencias:
            raise ErrorSupervisor("entregar exige evidencias")
        sobran = self._no_declarados(t)
        if sobran:
            raise ErrorSupervisor("hay cambios de código que no declara ninguna tarea: "
                                  + ", ".join(sobran[:10]))
        if sobran is None:
            evidencias.append("aviso: Git no disponible; no se comprobaron cambios sin dueño")
        entrega = {"fecha": self._ahora().isoformat(timespec="seconds")}
        antes = self._huella(t)  # también en tareas de documentación
        if self._es_codigo(t):
            ok, resumen = (pruebas or self._ejecutar_pruebas)()
            if not ok:
                raise ErrorSupervisor(f"las pruebas fallan; no se entrega: {resumen}")
            if self._huella(t) != antes:
                raise ErrorSupervisor("los archivos cambiaron mientras se ejecutaban las pruebas: "
                                      "esa evidencia no vale; vuelve a entregar")
            entrega["pruebas"] = resumen
            evidencias.append(f"pruebas ejecutadas al entregar: {resumen}")
        entrega["huella"] = antes
        t["entrega"] = entrega
        evidencias.append(f"revisión entregada: huella {entrega['huella']}")
        t["evidencias"] += [e for e in evidencias if e not in t["evidencias"]]
        self._mover(t, "en_evaluacion")
        return t

    def evaluar(self, tid: str, aprobado: bool, evaluador: str, hallazgo: str = "") -> dict:
        t = self._t(tid)
        if t["estado"] != "en_evaluacion":
            raise ErrorSupervisor(f"{tid} no está en evaluación")
        if not _norm(evaluador):
            raise ErrorSupervisor("indica quién evaluó (--evaluador)")
        if _norm(evaluador) == _norm(t["responsable"]):
            raise ErrorSupervisor("el evaluador debe ser distinto del responsable")
        entrega = t.get("entrega")
        if aprobado and entrega and self._huella(t) != entrega["huella"]:
            raise ErrorSupervisor("el código cambió después de la entrega: la evidencia ya no corresponde a lo "
                                  "evaluado; registra el fallo y vuelve a entregar")
        t.setdefault("evaluaciones", []).append({
            "fecha": self._ahora().isoformat(timespec="seconds"), "evaluador": evaluador, "aprobado": aprobado,
            "independiente": _norm(evaluador) == EVALUADOR_INDEPENDIENTE, "hallazgo": hallazgo})
        if aprobado:
            t["resultado"] = hallazgo or "criterio cumplido"
            self._mover(t, "completada", f"aprobada por {evaluador}")
            r = self.ronda_abierta()
            if r and not any(tid in x["completadas"] for x in self.d["rondas"]):
                r["completadas"].append(tid)
            self._refrescar()
            return t
        if not hallazgo.strip():
            raise ErrorSupervisor("una evaluación fallida necesita el hallazgo")
        firma = hashlib.sha256(_norm(hallazgo).encode()).hexdigest()[:12]
        huella = hashlib.sha256(json.dumps(sorted(t["evidencias"])).encode()).hexdigest()[:12]
        repetido = any(f["firma"] == firma and f["evidencias"] == huella for f in t["fallos"])
        t["fallos"].append({"firma": firma, "evidencias": huella, "hallazgo": hallazgo, "evaluador": evaluador})
        t["evaluaciones_fallidas"] += 1
        if t["evaluaciones_fallidas"] > LIMITES["correcciones"]:
            t["motivo_bloqueo"] = "límite de correcciones"
            self._mover(t, "bloqueada_tecnica", t["motivo_bloqueo"])
        elif repetido:
            t["motivo_bloqueo"] = "mismo fallo sin evidencia nueva"
            self._mover(t, "bloqueada_tecnica", t["motivo_bloqueo"])
        else:
            self._mover(t, "lista", f"corrección {t['evaluaciones_fallidas']} de {LIMITES['correcciones']}")
        return t

    def reabrir_evaluacion(self, tid: str, motivo: str) -> dict:
        """Vuelve a evaluar una tarea completada (p. ej. si la revisó quien no era independiente).
        Conserva los contadores; si la nueva evaluación falla, cuenta como cualquier otra."""
        t = self._t(tid)
        if t["estado"] != "completada":
            raise ErrorSupervisor(f"{tid} no está completada")
        if not motivo.strip():
            raise ErrorSupervisor("indica por qué se reabre la evaluación")
        for x in self.d["rondas"]:
            if tid in x["completadas"]:
                x["completadas"].remove(tid)
                x.setdefault("retiradas", []).append({"tarea": tid, "motivo": motivo,
                                                      "fecha": self._ahora().isoformat(timespec="seconds")})
        self._mover(t, "en_evaluacion", "evaluación reabierta: " + motivo)
        return t

    def bloquear_tecnico(self, tid: str, motivo: str) -> dict:
        t = self._t(tid)
        if t["estado"] in FINALES or t["estado"] == "bloqueada_tecnica":
            raise ErrorSupervisor(f"{tid} ya está {t['estado']}")
        t["motivo_bloqueo"] = motivo
        self._mover(t, "bloqueada_tecnica", motivo)
        return t

    def bloquear_humano(self, tid: str, decision: str) -> dict:
        t = self._t(tid)
        if decision not in self.d["decisiones"]:
            raise ErrorSupervisor(f"decisión inexistente: {decision}")
        if t["estado"] in FINALES:
            raise ErrorSupervisor(f"{tid} ya está {t['estado']}")
        if decision not in t["decisiones"]:
            t["decisiones"].append(decision)
        d = self.d["decisiones"][decision]
        if d["estado"] == "respondida":
            raise ErrorSupervisor(f"{decision} ya está respondida: abre una decisión nueva")
        if tid not in d["tareas"]:
            d["tareas"].append(tid)
        self._mover(t, "bloqueada_humano", f"espera {decision}")
        return t

    def desbloquear_tecnico(self, tid: str, evidencia_nueva: str) -> dict:
        t = self._t(tid)
        if t["estado"] != "bloqueada_tecnica":
            raise ErrorSupervisor(f"{tid} no está bloqueada técnicamente")
        if t["evaluaciones_fallidas"] > LIMITES["correcciones"]:
            raise ErrorSupervisor("agotó sus correcciones: hace falta una decisión humana")
        if t["motivo_bloqueo"].startswith("dependencia cancelada"):
            raise ErrorSupervisor("su dependencia está cancelada: cancélala o crea la dependencia que falta")
        if not evidencia_nueva.strip() or evidencia_nueva in t["evidencias"]:
            raise ErrorSupervisor("desbloquear exige evidencia nueva")
        t["evidencias"].append(evidencia_nueva)
        t["motivo_bloqueo"] = ""
        self._mover(t, "lista", "evidencia nueva")  # los contadores se conservan
        return t

    def cancelar(self, tid: str, motivo: str) -> dict:
        t = self._t(tid)
        if t["estado"] in FINALES:
            raise ErrorSupervisor(f"{tid} ya está {t['estado']}")
        self._mover(t, "cancelada", motivo)
        self._refrescar()
        return t

    def verificar_efectos(self, tid: str, nota: str) -> dict:
        t = self._t(tid)
        if not nota.strip():
            raise ErrorSupervisor("indica qué se comprobó")
        t["verificar_efectos"] = False
        t["historial"].append({"fecha": self._ahora().isoformat(timespec="seconds"),
                               "de": t["estado"], "a": t["estado"], "nota": "efectos comprobados: " + nota})
        return t

    def reanudar(self) -> list[str]:
        """Lo que quedó en ejecución no se da por fallido ni por hecho. Se llama a mano
        (cli.py supervisor reanudar) cuando consta que ninguna otra sesión sigue con esas tareas;
        el inicio de sesión solo informa, porque podría haber otra sesión abierta."""
        tocadas = []
        for t in self.en_ejecucion():
            t["verificar_efectos"] = True
            self._mover(t, "lista", "interrumpida: comprobar efectos antes de reintentar")
            tocadas.append(t["id"])
        for a in self.d["avisos"].values():
            if a["estado"] == "enviando":
                self._estado_aviso(a, "verificar", "reanudación: envío interrumpido sin resultado confirmado")
        self._refrescar()
        return tocadas

    # ── rondas ───────────────────────────────────────────────────────────
    def ronda_abierta(self) -> dict | None:
        return next((r for r in self.d["rondas"] if r["estado"] == "abierta"), None)

    def _inicio_valido(self, inicio: str, referencia: datetime) -> datetime:
        try:
            valor = datetime.fromisoformat(inicio)
        except (TypeError, ValueError):
            raise ErrorSupervisor(f"inicio inválido: {inicio!r} (ISO 8601 con zona horaria)") from None
        if valor.tzinfo is None:
            raise ErrorSupervisor("el inicio necesita zona horaria (p. ej. -05:00)")
        if valor > referencia:
            raise ErrorSupervisor("el inicio real no puede ser posterior al registrado: solo se adelanta")
        if referencia - valor > timedelta(minutes=MAX_ADELANTO_INICIO_MIN):
            raise ErrorSupervisor(f"el inicio no puede adelantarse más de {MAX_ADELANTO_INICIO_MIN} min")
        return valor

    def _sin_solape(self, inicio: datetime, excepto: dict | None = None) -> None:
        """Adelantar un inicio solo puede chocar con rondas anteriores a la que se corrige."""
        limite = datetime.fromisoformat(excepto["inicio"]) if excepto else None
        for x in self.d["rondas"]:
            if x is excepto or not x["fin"] or (limite and datetime.fromisoformat(x["inicio"]) >= limite):
                continue
            if datetime.fromisoformat(x["fin"]) > inicio:
                raise ErrorSupervisor(f"el inicio se solaparía con la ronda {x['id']} (terminó {x['fin']})")

    def iniciar_ronda(self, autorizacion: str, inicio: str | None = None) -> dict:
        """inicio: momento real en que empezó el trabajo (planificación incluida), si fue antes de abrir la cola."""
        if self.ronda_abierta():
            raise ErrorSupervisor("ya hay una ronda abierta")
        if not autorizacion.strip():
            raise ErrorSupervisor("una ronda nueva necesita la autorización de la persona (p. ej. «continúa»)")
        ahora = self._ahora()
        comienzo = self._inicio_valido(inicio, ahora) if inicio else ahora
        self._sin_solape(comienzo)
        prefijo = f"R-{ahora.strftime('%Y%m%d')}-"
        n = 1 + sum(r["id"].startswith(prefijo) for r in self.d["rondas"])
        r = {"id": f"{prefijo}{n:02d}", "inicio": comienzo.isoformat(timespec="seconds"), "fin": None,
             "estado": "abierta", "resultado": None, "completadas": [], "autorizacion": autorizacion,
             "limites": {k: LIMITES[k] for k in ("tareas_ronda", "minutos_ronda")}, "exceso_min": 0}
        self.d["rondas"].append(r)
        return r

    def corregir_inicio(self, ronda_id: str, inicio: str, motivo: str) -> dict:
        """Adelanta el inicio al real (solo hacia atrás) y recalcula el exceso; el registro anterior se conserva."""
        r = next((x for x in self.d["rondas"] if x["id"] == ronda_id), None)
        if not r:
            raise ErrorSupervisor(f"ronda inexistente: {ronda_id}")
        if not motivo.strip():
            raise ErrorSupervisor("indica el motivo de la corrección")
        original = (r.get("correcciones") or [{"inicio_anterior": r["inicio"]}])[0]["inicio_anterior"]
        valor = self._inicio_valido(inicio, datetime.fromisoformat(r["inicio"]))
        if datetime.fromisoformat(original) - valor > timedelta(minutes=MAX_ADELANTO_INICIO_MIN):
            raise ErrorSupervisor(f"el inicio no puede quedar más de {MAX_ADELANTO_INICIO_MIN} min antes del registrado")
        self._sin_solape(valor, excepto=r)
        r.setdefault("correcciones", []).append({"fecha": self._ahora().isoformat(timespec="seconds"),
                                                 "inicio_anterior": r["inicio"], "motivo": motivo,
                                                 "exceso_anterior": r.get("exceso_min", 0)})
        r["inicio"] = valor.isoformat(timespec="seconds")
        if r["fin"]:
            usados = (datetime.fromisoformat(r["fin"]) - valor) / timedelta(minutes=1)
            r["minutos_usados"] = round(usados, 1)
            r["exceso_min"] = round(max(usados - r["limites"]["minutos_ronda"], 0), 1)
            r["limite_excedido"] = r["exceso_min"] > 0
        return r

    def presupuesto(self) -> dict:
        r = self.ronda_abierta()
        if not r:
            return {"agotado": True, "minutos_restantes": 0, "tareas_restantes": 0}
        usados = (self._ahora() - datetime.fromisoformat(r["inicio"])) / timedelta(minutes=1)
        minutos = r["limites"]["minutos_ronda"] - usados
        tareas = r["limites"]["tareas_ronda"] - len(r["completadas"])
        return {"agotado": minutos <= 0 or tareas <= 0, "minutos_restantes": max(minutos, 0),
                "tareas_restantes": max(tareas, 0), "minutos_usados": usados}

    def cerrar_ronda(self) -> dict:
        r = self.ronda_abierta()
        if not r:
            raise ErrorSupervisor("no hay una ronda abierta")
        p = self.presupuesto()
        vivas = [t for t in self.d["tareas"].values() if t["estado"] not in FINALES]
        if p["agotado"]:
            resultado = "parada_por_limite"
            r["exceso_min"] = round(max(p["minutos_usados"] - r["limites"]["minutos_ronda"], 0), 1)
            r["limite_excedido"] = r["exceso_min"] > 0
            for t in vivas:  # punto seguro: lo que seguía en ejecución se comprueba antes de reintentar
                if t["estado"] == "en_ejecucion":
                    t["verificar_efectos"] = True
                    self._mover(t, "lista", f"ronda {r['id']} cerrada por límite")
        else:
            en_curso = [t["id"] for t in vivas if t["estado"] in ("en_ejecucion", "en_evaluacion")]
            ejecutables = [t["id"] for t in vivas if t["estado"] == "lista"]
            if en_curso or ejecutables:
                raise ErrorSupervisor("quedan tareas en curso o listas y hay presupuesto: "
                                      + ", ".join(en_curso + ejecutables))
            if not vivas:
                resultado = "finalizacion_completa"
            elif any(t["estado"] == "bloqueada_humano" for t in vivas):
                resultado = "bloqueo_humano"
            else:
                resultado = "bloqueo_tecnico"
        r.update(estado="cerrada", resultado=resultado, fin=self._ahora().isoformat(timespec="seconds"))
        return r

    # ── decisiones humanas ───────────────────────────────────────────────
    def nueva_decision(self, titulo: str, motivo: str, recomendacion: str, alternativas, tareas=()) -> str:
        for h, d in self.d["decisiones"].items():
            if _norm(d["titulo"]) == _norm(titulo):
                for tid in tareas:
                    self.bloquear_humano(tid, h)
                return h
        h = f"H{len(self.d['decisiones']) + 1}"
        self.d["decisiones"][h] = {"id": h, "titulo": titulo, "motivo": motivo, "recomendacion": recomendacion,
                                   "alternativas": list(alternativas), "tareas": [], "estado": "pendiente",
                                   "respuesta": None, "fecha_respuesta": None}
        for tid in tareas:
            self.bloquear_humano(tid, h)
        return h

    def corregir_decision(self, h: str, motivo_cambio: str, **campos) -> dict:
        """Corrige el texto de una decisión aún pendiente (p. ej. caracteres dañados o una recomendación
        superada). No cambia su estado ni sus tareas; el texto anterior queda en su historial."""
        if h not in self.d["decisiones"]:
            raise ErrorSupervisor(f"decisión inexistente: {h}")
        d = self.d["decisiones"][h]
        if d["estado"] == "respondida":
            raise ErrorSupervisor(f"{h} ya está respondida: su texto no se cambia")
        if not motivo_cambio.strip():
            raise ErrorSupervisor("indica por qué se corrige")
        permitidos = {"titulo", "motivo", "recomendacion", "alternativas"}
        if not campos or set(campos) - permitidos:
            raise ErrorSupervisor(f"solo se corrigen: {', '.join(sorted(permitidos))}")
        d.setdefault("historial", []).append({"fecha": self._ahora().isoformat(timespec="seconds"),
                                              "motivo": motivo_cambio, "antes": {k: d[k] for k in campos}})
        d.update({k: (list(v) if k == "alternativas" else str(v)) for k, v in campos.items()})
        return d

    def responder(self, texto: str) -> dict:
        """«H1: opción A; H2: pendiente; H3: este es el dato». Lo no mencionado no cambia."""
        salida = {"registradas": [], "pendientes": [], "desconocidas": [], "desbloqueadas": []}
        antes = {t["id"] for t in self.d["tareas"].values() if t["estado"] == "bloqueada_humano"}
        for h, valor in _RESPUESTA.findall(texto):
            h, valor = h.upper(), valor.strip()
            if h not in self.d["decisiones"]:
                salida["desconocidas"].append(h)
            elif _norm(valor).startswith("pendiente") or not _norm(valor):
                salida["pendientes"].append(h)
            else:
                self.d["decisiones"][h].update(estado="respondida", respuesta=valor,
                                               fecha_respuesta=self._ahora().isoformat(timespec="seconds"))
                salida["registradas"].append(h)
        self._refrescar()
        salida["desbloqueadas"] = sorted(t for t in antes if self.d["tareas"][t]["estado"] != "bloqueada_humano")
        return salida

    # ── resumen y avisos ─────────────────────────────────────────────────
    def resumen(self, ronda_id: str | None = None) -> str:
        r = next((x for x in self.d["rondas"] if x["id"] == ronda_id), None) if ronda_id else \
            (self.d["rondas"][-1] if self.d["rondas"] else None)
        if not r:
            raise ErrorSupervisor("no hay rondas")
        tareas = self.d["tareas"].values()
        hechas = [self.d["tareas"][t] for t in r["completadas"]]
        tecnicos = [t for t in tareas if t["estado"] in ("bloqueada_tecnica", "lista", "pendiente",
                                                          "en_ejecucion", "en_evaluacion")]
        pendientes_h = [d for d in self.d["decisiones"].values() if d["estado"] != "respondida"]
        l = [f"# Resumen de ronda {r['id']}", "",
             f"- **Estado**: {r['estado']}"
             + (f" · **resultado**: {TEXTO_RESULTADO.get(r['resultado'], r['resultado'])}" if r["resultado"] else ""),
             f"- Inicio real {r['inicio']} · fin {r['fin'] or '—'} · completadas {len(r['completadas'])}"
             f"/{r['limites']['tareas_ronda']} · límite {r['limites']['minutos_ronda']} min"
             + (f" · **límite de tiempo excedido en {r['exceso_min']} min**" if r["exceso_min"] else "")]
        if r.get("autorizacion"):
            l.append(f"- Autorización de inicio registrada: «{_redactar(r['autorizacion'])}». Es una referencia escrita "
                     "en el registro a la instrucción de la persona, no una prueba independiente de quién la dio.")
        for x in r.get("retiradas", []):
            l.append(f"- {x['tarea']} retirada del lote el {x['fecha']} para reevaluarla: {_redactar(x['motivo'])}")
        for c in r.get("correcciones", []):
            l.append(f"- Inicio corregido el {c['fecha']} (antes {c['inicio_anterior']}): {_redactar(c['motivo'])}")
        if r["estado"] == "cerrada":
            l.append(f"- **El proyecto no está terminado**: quedan {len(pendientes_h)} decisiones humanas y "
                     f"{len(tecnicos)} tareas técnicas en la cola; el resto de pendientes está en tareas/registro.md.")
        l += ["", "## Trabajo completado (lote de la ronda)"]
        l += [f"- {t['id']} — {_redactar(t['objetivo'])}. Hecha por {t['responsable']} · {self._texto_evaluacion(t)}. "
              "Evidencia: " + "; ".join(_redactar(e) for e in t["evidencias"]) for t in hechas] or ["- —"]
        l += ["", "## Pendientes técnicos"]
        l += [f"- {t['id']} [{t['estado']}] — {_redactar(t['objetivo'])}"
              + (f" · {_redactar(t['motivo_bloqueo'])}" if t["motivo_bloqueo"] else "")
              + (" · comprobar efectos antes de reintentar" if t["verificar_efectos"] else "") for t in tecnicos] or ["- —"]
        l += ["", "## Decisiones humanas"]
        for d in pendientes_h:
            l += [f"### {d['id']} — {_redactar(d['titulo'])}", f"- Motivo: {_redactar(d['motivo'])}",
                  f"- Recomendación (no es una decisión tomada): {_redactar(d['recomendacion'])}",
                  "- Alternativas: " + " · ".join(_redactar(a) for a in d["alternativas"]),
                  f"- Tareas que bloquea: {', '.join(d['tareas']) or 'ninguna ahora'}"]
        if not pendientes_h:
            l.append("- Ninguna pendiente.")
        else:
            ids = [d["id"] for d in pendientes_h]
            l += ["", "Responde en la sesión, por ejemplo: «" + "; ".join(f"{h}: …" for h in ids[:3])
                  + "». «pendiente» deja una decisión abierta; el silencio no aprueba nada."]
        l += ["", "## Siguiente paso",
              "- Responder las decisiones o escribir «continúa» para otra ronda dentro del mismo alcance."
              if r["estado"] == "cerrada" else "- La ronda sigue abierta."]
        # Los textos libres se redactan campo a campo con los ids de ronda y los nombres fechados protegidos.
        return "\n".join(l) + "\n"

    # Aviso por correo (T-20261029-08): solo campos estructurados. Objetivos, motivos, evidencias,
    # recomendaciones y nombres de evaluadores quedan en el resumen local, no en el correo.
    _OMITIDO_AVISO = "(texto omitido en el aviso; ver el resumen local)"

    @classmethod
    def _campo_aviso(cls, valor) -> str:
        """Un campo libre va al correo solo si la redacción no lo cambiaría; si no, se omite entero
        (nunca se envía ni se envía redactado). Mismas comprobaciones que politica._validar_aviso()."""
        from . import politica  # import diferido: politica no depende del supervisor
        texto = " ".join(str(valor).split())
        sin_ids = politica._PROTEGIDO.sub("", texto)
        if (_redactar(texto) != texto or redactar(sin_ids) != sin_ids
                or politica._PEGADO_A_FECHA.search(texto)):
            return cls._OMITIDO_AVISO
        return texto

    @staticmethod
    def _categoria_evaluacion(t: dict) -> str:
        """Vocabulario cerrado, sin el nombre libre del evaluador."""
        e = Supervisor._evaluaciones(t)[-1]
        if not e.get("aprobado", True):
            return "rechazada"
        return "aprobada, evaluación independiente" if e["independiente"] else "aprobada, evaluación NO independiente"

    def resumen_aviso(self, ronda_id: str) -> str:
        r = next((x for x in self.d["rondas"] if x["id"] == ronda_id), None)
        if not r:
            raise ErrorSupervisor(f"ronda inexistente: {ronda_id}")
        c = self._campo_aviso
        tareas = self.d["tareas"].values()
        hechas = [self.d["tareas"][t] for t in r["completadas"]]
        tecnicos = [t for t in tareas if t["estado"] in ("bloqueada_tecnica", "lista", "pendiente",
                                                          "en_ejecucion", "en_evaluacion")]
        pendientes_h = [d for d in self.d["decisiones"].values() if d["estado"] != "respondida"]
        lim = r["limites"]
        l = [f"Aviso de cierre de la ronda {r['id']}", "",
             f"- Estado: {c(r['estado'])}",
             "- Resultado: " + (c(TEXTO_RESULTADO.get(r["resultado"], r["resultado"])) if r["resultado"] else "—"),
             f"- Inicio: {c(r['inicio'])}",
             f"- Fin: {c(r['fin'] or '—')}",
             f"- Completadas: {len(r['completadas'])} de {int(lim['tareas_ronda'])}",
             f"- Límite de tiempo: {int(lim['minutos_ronda'])} min",
             f"- Exceso de tiempo: {int(r['exceso_min'] or 0)} min",
             "", "Tareas completadas:"]
        l += [f"- {c(t['id'])}: {self._categoria_evaluacion(t)}" for t in hechas] or ["- ninguna"]
        l += ["", "Pendientes técnicos:"]
        l += [f"- {c(t['id'])}: {c(t['estado'])}" for t in tecnicos] or ["- ninguno"]
        l += ["", "Decisiones pendientes:"]
        l += [f"- {c(d['id'])}: {c(d['titulo'])}" for d in pendientes_h] or ["- ninguna"]
        ruta = (self.carpeta / "rondas" / f"{r['id']}.md")
        try:
            ruta = ruta.relative_to(self.raiz)
        except ValueError:
            pass
        l += ["", f"Resumen completo (local): {c(ruta.as_posix())}",
              "", "Siguiente paso:",
              "- Responder las decisiones o escribir «continúa» para otra ronda dentro del mismo alcance."
              if r["estado"] == "cerrada" else "- La ronda sigue abierta."]
        return "\n".join(l) + "\n"

    @staticmethod
    def _evaluaciones(t: dict) -> list:
        evaluaciones = t.get("evaluaciones") or []
        if not evaluaciones:  # tareas anteriores al registro de evaluaciones: se deduce del historial
            notas = [h["nota"] for h in t["historial"] if h["a"] == "completada"]
            quien = notas[-1].replace("aprobada por ", "") if notas else "—"
            evaluaciones = [{"evaluador": quien, "independiente": _norm(quien) == EVALUADOR_INDEPENDIENTE}]
        return evaluaciones

    @staticmethod
    def _texto_evaluacion(t: dict) -> str:
        evaluaciones = Supervisor._evaluaciones(t)
        e = evaluaciones[-1]
        tipo = "independiente" if e["independiente"] else "NO independiente"
        veredicto = "aprobada" if e.get("aprobado", True) else "RECHAZADA"
        return f"última evaluación {veredicto} por {e['evaluador']} ({tipo}; {len(evaluaciones)} evaluación(es))"

    def escribir_resumen(self, ronda_id: str | None = None) -> Path:
        texto = self.resumen(ronda_id)
        rid = ronda_id or self.d["rondas"][-1]["id"]
        ruta = self.carpeta / "rondas" / f"{rid}.md"
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(texto, encoding="utf-8")
        return ruta

    def asunto_aviso(self, ronda_id: str) -> str:
        r = next((x for x in self.d["rondas"] if x["id"] == ronda_id), None)
        if not r:
            raise ErrorSupervisor(f"ronda inexistente: {ronda_id}")
        return f"[TICDS BotOps] Ronda {ronda_id}: {r['resultado'] or r['estado']}"

    def avisar(self, ronda_id: str, destinatario: str | None = None, transporte=None,
               max_intentos: int | None = None) -> dict:
        """Un aviso por ronda. transporte: un TransporteAviso; transporte(asunto, cuerpo, destinatario, huella) -> id.
        El destinatario no se guarda en el estado."""
        r = next((x for x in self.d["rondas"] if x["id"] == ronda_id), None)
        if not r:
            raise ErrorSupervisor(f"ronda inexistente: {ronda_id}")
        if r["estado"] != "cerrada":
            raise ErrorSupervisor("el aviso se envía al cerrar la ronda")
        if transporte is not None and destinatario and not isinstance(transporte, TransporteAviso):
            raise ErrorSupervisor("el transporte no cumple el contrato TransporteAviso (huella del contenido); no se envía")
        a = self.d["avisos"].setdefault(ronda_id, {"estado": "pendiente", "intentos": 0, "errores": [],
                                                   "id_mensaje": None})
        if a["estado"] in ("enviado", "fallido", "no_enviado", "requiere_correccion"):
            return a  # otro intento solo con una decisión explícita (reenviar_aviso)
        if a["estado"] in ("enviando", "verificar"):
            if a["estado"] == "enviando":
                self._estado_aviso(a, "verificar", "envío interrumpido sin resultado confirmado")
            return a  # no se reenvía a ciegas: se concilia primero (conciliar_aviso)
        if transporte is None or not destinatario:
            self._estado_aviso(a, "no_configurado", "sin transporte autorizado")
            return a
        asunto = self.asunto_aviso(ronda_id)
        cuerpo = self.resumen_aviso(ronda_id)  # solo campos estructurados; el detalle queda en local
        a["huella_cuerpo"] = huella_cuerpo(cuerpo)  # el transporte solo envía un cuerpo con esta huella
        limite = 1 + LIMITES["reintentos_aviso"]
        if max_intentos is not None:  # p. ej. la prueba única: un solo intento en esta llamada
            limite = min(limite, a["intentos"] + max(int(max_intentos), 1))
        while a["intentos"] < limite:
            a["intentos"] += 1
            self._estado_aviso(a, "enviando")
            self.guardar()  # punto seguro: si se corta aquí, la próxima vez queda «verificar»
            try:
                a["id_mensaje"] = str(transporte(asunto, cuerpo, destinatario, a["huella_cuerpo"]))
                self._estado_aviso(a, "enviado", "aceptado por el servidor (aceptado no es entregado)")
                return a
            except EnvioRequiereCorreccion as e:
                a["errores"].append(type(e).__name__)
                self._estado_aviso(a, "requiere_correccion", f"no salió; requiere corrección: {e}")
                return a
            except EnvioNoRealizado as e:
                a["errores"].append(type(e).__name__)
                self._estado_aviso(a, "pendiente", f"no salió (fallo confirmado): {e}")
            except Exception as e:  # noqa: BLE001 - ambiguo: pudo llegar; no se reenvía a ciegas
                a["errores"].append(type(e).__name__)
                self._estado_aviso(a, "verificar", f"resultado incierto ({type(e).__name__})")
                return a
        if a["intentos"] < 1 + LIMITES["reintentos_aviso"]:
            # Límite de esta llamada, no el de la ronda: no salió y otro intento exige decisión explícita.
            self._estado_aviso(a, "no_enviado", f"no salió en los {max_intentos} intento(s) permitidos en esta llamada")
            return a
        self._estado_aviso(a, "fallido", "agotados 1 intento inicial + 2 reintentos")
        return a

    def _estado_aviso(self, a: dict, nuevo: str, nota: str = "") -> None:
        """Cambia el estado de un aviso y lo anota en su historial, que nunca se borra."""
        a.setdefault("historial", []).append({
            "fecha": self.reloj().isoformat(timespec="seconds"), "de": a.get("estado"), "a": nuevo,
            "intento": a.get("intentos", 0), "nota": _redactar(nota)})
        a["estado"] = nuevo

    def _persona(self, quien: str) -> str:
        quien = (quien or "").strip()
        if not quien or _norm(quien) in _NO_PERSONAS:
            raise ErrorSupervisor("lo decide una persona: indica quién (--quien)")
        return quien

    def conciliar_aviso(self, ronda_id: str, resultado: str, quien: str, evidencia: str) -> dict:
        """Registra lo que una persona comprobó sobre un aviso en «verificar». No envía ni reintenta:
        «enviado» lo cierra, «no_enviado» lo deja parado (otro intento exige reenviar_aviso) e
        «incierto» lo mantiene en «verificar»."""
        a = self.d["avisos"].get(ronda_id)
        if not a or a["estado"] != "verificar":
            raise ErrorSupervisor("ese aviso no está pendiente de verificación")
        if resultado not in RESULTADOS_CONCILIACION:
            raise ErrorSupervisor("resultado inválido; usa: " + ", ".join(RESULTADOS_CONCILIACION))
        quien, evidencia = self._persona(quien), (evidencia or "").strip()
        if len(evidencia) < 10:
            raise ErrorSupervisor("indica la evidencia comprobada (--evidencia): dónde y cómo se buscó el mensaje")
        a.setdefault("conciliaciones", []).append({
            "fecha": self.reloj().isoformat(timespec="seconds"), "quien": _redactar(quien),
            "resultado": resultado, "evidencia": _redactar(evidencia), "intento": a["intentos"]})
        nuevo = {"enviado": "enviado", "no_enviado": "no_enviado", "incierto": "verificar"}[resultado]
        self._estado_aviso(a, nuevo, f"conciliación: {RESULTADOS_CONCILIACION[resultado]}")
        return a

    def reenviar_aviso(self, ronda_id: str, quien: str, motivo: str, acepta_duplicado: bool = False) -> dict:
        """Decisión explícita de una persona para otro intento. Solo deja el aviso en «pendiente»; el
        envío lo hace avisar() con un intento nuevo, dentro de 1 intento inicial + 2 reintentos."""
        a = self.d["avisos"].get(ronda_id)
        admitidos = ("verificar", "no_enviado", "requiere_correccion")
        if not a or a["estado"] not in admitidos:
            raise ErrorSupervisor("solo se autoriza otro intento de un aviso en: " + ", ".join(admitidos))
        quien, motivo = self._persona(quien), (motivo or "").strip()
        if len(motivo) < 10:
            raise ErrorSupervisor("indica el motivo de la decisión (--motivo)")
        if a["estado"] == "verificar" and not acepta_duplicado:
            raise ErrorSupervisor("el resultado es incierto y el aviso pudo llegar: reenviarlo exige aceptar "
                                  "expresamente un posible duplicado (--acepto-duplicado)")
        if a["intentos"] >= 1 + LIMITES["reintentos_aviso"]:
            raise ErrorSupervisor("límite agotado: 1 intento inicial + 2 reintentos")
        a.setdefault("reenvios", []).append({
            "fecha": self.reloj().isoformat(timespec="seconds"), "quien": _redactar(quien),
            "motivo": _redactar(motivo), "desde": a["estado"], "intento": a["intentos"],
            "acepta_duplicado": bool(acepta_duplicado)})
        self._estado_aviso(a, "pendiente", "otro intento autorizado expresamente")
        return a

    def confirmar_recepcion(self, ronda_id: str, quien: str, evidencia: str) -> dict:
        """Una persona confirma que el aviso aceptado llegó. Solo lo anota: no envía ni cambia el estado."""
        a = self.d["avisos"].get(ronda_id)
        if not a or a["estado"] != "enviado":
            raise ErrorSupervisor("solo se confirma la recepción de un aviso aceptado por el servidor («enviado»)")
        if a.get("recepcion"):
            raise ErrorSupervisor("la recepción de ese aviso ya está registrada")
        quien, evidencia = self._persona(quien), (evidencia or "").strip()
        if len(evidencia) < 10:
            raise ErrorSupervisor("indica la evidencia (--evidencia): dónde se vio el mensaje")
        a["recepcion"] = {"fecha": self.reloj().isoformat(timespec="seconds"), "quien": _redactar(quien),
                          "evidencia": _redactar(evidencia)}
        self._estado_aviso(a, "enviado", f"recepción confirmada por {quien}")
        return a

    # ── informes ─────────────────────────────────────────────────────────
    def informe_inicio(self) -> str:
        if not self.d["tareas"] and not self.d["rondas"]:
            return "Supervisor: sin cola."
        cuenta = {}
        for t in self.d["tareas"].values():
            cuenta[t["estado"]] = cuenta.get(t["estado"], 0) + 1
        r = self.ronda_abierta() or (self.d["rondas"][-1] if self.d["rondas"] else None)
        h = [d["id"] for d in self.d["decisiones"].values() if d["estado"] != "respondida"]
        interrumpidas = [t["id"] for t in self.d["tareas"].values() if t["verificar_efectos"]]
        activas = [t["id"] for t in self.en_ejecucion()]
        partes = ["Supervisor: " + ", ".join(f"{k} {v}" for k, v in sorted(cuenta.items()))]
        if r:
            partes.append(f"ronda {r['id']} {r['estado']}" + (f" ({r['resultado']})" if r["resultado"] else ""))
        if h:
            partes.append("decisiones humanas pendientes: " + ", ".join(h))
        if interrumpidas:
            partes.append("comprobar efectos de: " + ", ".join(interrumpidas))
        if activas:
            partes.append("en ejecución según la cola (si ninguna otra sesión las lleva: "
                          "cli.py supervisor reanudar): " + ", ".join(activas))
        listas = [t["id"] for t in self.listas() if not t["verificar_efectos"]]
        partes.append("siguiente: " + (f"ejecutar {listas[0]}" if listas and self.ronda_abierta()
                                       else "presentar el resumen y esperar la respuesta de la persona"))
        return " · ".join(partes)
