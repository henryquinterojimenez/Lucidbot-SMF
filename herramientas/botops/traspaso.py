"""Traspaso persistente entre agentes, sesiones y computadores (ADR 0011).

- Manual (`/traspaso`, o al terminar una tarea, registrar una decisión o
  encontrar un bloqueo): tareas/traspasos/<fecha>-<equipo>-<tarea>.md, uno por
  traspaso, nunca se sobrescribe.
- Automático (hooks): tareas/traspasos/auto/<equipo>.md. Solo lo escribe ese
  equipo, así que no pisa el trabajo de otro computador. Hereda el último
  traspaso manual y actualiza el estado de Git.
- Inicio de sesión: informe_inicio() lee el último traspaso y lo contrasta con
  el estado real de los archivos y de Git.

Todo el texto libre pasa por redactar(): sin secretos ni datos personales. Solo dos
campos definidos se conservan sin redactar: `ronda` (R-AAAAMMDD-NN y existente en el registro
del supervisor) y `huellas`. Las huellas NO se aceptan como valores: se indican solo las
etiquetas de HUELLAS_ADMITIDAS y el traspaso las calcula desde su artefacto (P32). Una cadena
con formato SHA-256 no prueba que sea una huella. Al leer, una huella que ya no coincide con su
artefacto no se muestra. Fuera de esos campos, un hexadecimal largo se sigue redactando.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import socket
import subprocess
from datetime import datetime
from pathlib import Path

from .aislamiento import RAIZ
from .redaccion import redactar

CARPETA = Path("tareas") / "traspasos"
OBLIGATORIOS = ("tarea_id", "objetivo", "cliente", "estado", "siguiente_accion")
LISTAS = ("terminado", "propuesto", "pendiente", "decisiones", "evidencias", "pruebas", "bloqueos")
ESTADOS = ("pendiente", "en_curso", "bloqueada", "en_revision", "hecha", "descartada")
_TAREA = re.compile(r"^T-\d{8}-\d{2}$")
_RONDA = re.compile(r"R-\d{8}-\d{2}")  # con fullmatch: sin saltos de línea finales
_SHA256 = re.compile(r"[0-9a-f]{64}")
# Huellas que se calculan desde su artefacto (P32). Lista cerrada: añadir una es un cambio de código revisado.
HUELLAS_ADMITIDAS = {
    "settings": "SHA-256 de .claude/settings.json",
    "cuerpo_aviso": "huella del cuerpo del aviso de la ronda, del registro del supervisor",
}
_ESTADO_SUPERVISOR = Path("tareas") / "supervisor" / "estado.json"
_ID_CLIENTE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
_JSON = re.compile(r"<!-- traspaso-json\n(.*?)\n-->", re.S)
_RUTA = re.compile(r"`([\w.\-/]+\.\w+|[\w.\-]+/[\w.\-/]+)`")


class ErrorTraspaso(Exception):
    pass


def equipo_actual() -> str:
    nombre = os.environ.get("BOTOPS_EQUIPO") or socket.gethostname() or "equipo"
    return re.sub(r"[^a-z0-9-]+", "-", nombre.lower()).strip("-") or "equipo"


def _git(raiz: Path, *args: str) -> str | None:
    r = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.stdout.strip() if r.returncode == 0 else None


def estado_git(raiz: Path = RAIZ) -> dict:
    """Estado local, sin conectarse al remoto (no hace fetch)."""
    porcelana = _git(raiz, "status", "--porcelain", "--untracked-files=all") or ""
    cambios = sorted({linea[3:].strip().strip('"') for linea in porcelana.splitlines() if linea})
    head = _git(raiz, "rev-parse", "--short", "HEAD")
    rama = _git(raiz, "rev-parse", "--abbrev-ref", "HEAD") or _git(raiz, "symbolic-ref", "--short", "HEAD")
    upstream = _git(raiz, "rev-parse", "--abbrev-ref", "@{u}") if head else None
    if not head:
        sinc = "sin commits: nada está en GitHub"
    elif not upstream:
        sinc = "sin remoto configurado: nada está sincronizado con GitHub"
    else:
        cuenta = (_git(raiz, "rev-list", "--left-right", "--count", f"{upstream}...HEAD") or "0 0").split()
        atras, adelante = int(cuenta[0]), int(cuenta[1])
        sinc = f"{adelante} commit(s) sin subir, {atras} sin bajar (según el último fetch)"
    sincronizado = bool(head and upstream and not cambios and "0 commit(s) sin subir, 0" in sinc)
    if cambios:
        sinc += f"; {len(cambios)} archivo(s) con cambios sin commit"
    return {"rama": rama, "head": head, "upstream": upstream, "cambios": cambios,
            "sincronizacion": sinc, "sincronizado": sincronizado}


def _huella(git: dict, base: str) -> str:
    # Los propios traspasos no cuentan: guardar uno no debe provocar otro.
    cambios = [c for c in git["cambios"] if not c.startswith(CARPETA.as_posix() + "/")]
    texto = json.dumps([git["head"], cambios, base], ensure_ascii=False)
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()[:16]


def _limpiar(valor):
    if isinstance(valor, str):
        return redactar(valor)
    if isinstance(valor, list):
        return [_limpiar(v) for v in valor]
    return valor


def _supervisor(raiz: Path) -> dict:
    try:
        return json.loads((Path(raiz) / _ESTADO_SUPERVISOR).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise ErrorTraspaso("no se pudo leer el registro del supervisor") from None


def _ronda_valida(ronda, raiz: Path) -> str:
    if not isinstance(ronda, str) or not _RONDA.fullmatch(ronda):
        raise ErrorTraspaso("ronda inválida (formato R-AAAAMMDD-NN)")
    if not any(r.get("id") == ronda for r in _supervisor(raiz).get("rondas", [])):
        raise ErrorTraspaso(f"la ronda {ronda} no existe en el registro del supervisor")
    return ronda


def _calcular(etiqueta: str, raiz: Path, ronda: str | None) -> str:
    """La huella se lee o se calcula del artefacto; nunca se toma de lo que diga el traspaso."""
    if etiqueta == "settings":
        try:
            return hashlib.sha256((Path(raiz) / ".claude" / "settings.json").read_bytes()).hexdigest()
        except OSError:
            raise ErrorTraspaso("no existe .claude/settings.json para calcular su huella") from None
    if etiqueta == "cuerpo_aviso":
        if not ronda:
            raise ErrorTraspaso("la huella cuerpo_aviso necesita el campo ronda")
        valor = (_supervisor(raiz).get("avisos", {}).get(ronda) or {}).get("huella_cuerpo")
        if not isinstance(valor, str) or not _SHA256.fullmatch(valor):
            raise ErrorTraspaso(f"el supervisor no tiene la huella del cuerpo del aviso de {ronda}")
        return valor
    raise ErrorTraspaso(f"etiqueta de huella no admitida (válidas: {', '.join(HUELLAS_ADMITIDAS)})")


def _definidos(datos: dict, raiz: Path) -> dict:
    """`ronda` (comprobada en el supervisor) y `huellas` (lista de etiquetas, calculadas aquí)."""
    salida = {}
    if datos.get("ronda") not in (None, ""):
        salida["ronda"] = _ronda_valida(datos["ronda"], raiz)
    huellas = datos.get("huellas")
    if huellas not in (None, [], {}):
        if not isinstance(huellas, list) or not all(isinstance(e, str) for e in huellas):
            # El contenido no se repite en el error: podría ser un secreto puesto por equivocación.
            raise ErrorTraspaso("huellas es una lista de etiquetas "
                                f"({', '.join(HUELLAS_ADMITIDAS)}); los valores se calculan desde los artefactos")
        salida["huellas"] = {e: _calcular(e, raiz, salida.get("ronda")) for e in dict.fromkeys(huellas)}
    return salida


def _definidos_actuales(d: dict, raiz: Path) -> dict:
    """Para lo leído de un archivo (pudo editarse a mano): la ronda solo si sigue siendo válida y cada
    huella recalculada desde su artefacto. Lo que no se puede comprobar se descarta, no se muestra."""
    salida, cambiadas = {}, []
    try:
        salida["ronda"] = _ronda_valida(d.get("ronda"), raiz) if d.get("ronda") else None
    except ErrorTraspaso:
        salida["ronda"] = None
    guardadas = d.get("huellas") if isinstance(d.get("huellas"), dict) else {}
    salida["huellas"] = {}
    for etiqueta in guardadas:
        try:
            actual = _calcular(etiqueta, raiz, salida["ronda"])
        except ErrorTraspaso:
            cambiadas.append(etiqueta)
            continue
        (salida["huellas"].__setitem__(etiqueta, actual) if guardadas[etiqueta] == actual else cambiadas.append(etiqueta))
    previas = d.get("huellas_cambiadas") if isinstance(d.get("huellas_cambiadas"), list) else []
    salida["cambiadas"] = list(dict.fromkeys(e for e in cambiadas + previas if e in HUELLAS_ADMITIDAS))
    return salida


def validar(datos: dict, raiz: Path = RAIZ) -> dict:
    faltan = [c for c in OBLIGATORIOS if not str(datos.get(c, "")).strip()]
    if faltan:
        raise ErrorTraspaso(f"faltan campos obligatorios: {', '.join(faltan)}")
    cliente = datos["cliente"]
    if cliente != "comun" and (not _ID_CLIENTE.match(cliente) or not (Path(raiz) / "clientes" / cliente).is_dir()):
        raise ErrorTraspaso(f"cliente inválido o inexistente: {cliente!r} (usa un id de clientes/ o 'comun')")
    if datos["estado"] not in ESTADOS:
        raise ErrorTraspaso(f"estado inválido: {datos['estado']!r} (válidos: {', '.join(ESTADOS)})")
    if not _TAREA.match(str(datos["tarea_id"])):
        raise ErrorTraspaso(f"tarea_id inválido: {datos['tarea_id']!r} (formato T-AAAAMMDD-NN)")
    limpio = {c: _limpiar(str(datos[c])) for c in OBLIGATORIOS if c not in ("tarea_id", "cliente", "estado")}
    limpio.update({c: datos[c] for c in ("tarea_id", "cliente", "estado")})
    for c in LISTAS:
        valor = datos.get(c) or []
        limpio[c] = _limpiar([str(v) for v in (valor if isinstance(valor, list) else [valor])])
    limpio.update(_definidos(datos, raiz))
    return limpio


def _render(d: dict) -> str:
    def lista(c):
        return "\n".join(f"- {v}" for v in d[c]) or "- (ninguno)"
    g = d["git"]
    cambios = ", ".join(f"`{c}`" for c in g["cambios"][:20]) or "ninguno"
    titulo = "Traspaso automático" if d["origen"] != "manual" else "Traspaso"
    cuerpo = [
        f"# {titulo} · {d['tarea_id']} · {d['cliente']}",
        "",
        f"**Fecha**: {d['fecha']} · **Equipo**: {d['equipo']} · **Origen**: {d['origen']} · **Estado**: {d['estado']}",
        "",
        f"**Objetivo**: {d['objetivo']}",
        "",
    ]
    if d.get("ronda"):
        cuerpo += [f"**Ronda**: {d['ronda']}", ""]
    if d.get("huellas"):
        cuerpo += ["## Huellas (integridad y aprobación)"]
        cuerpo += [f"- {k} ({HUELLAS_ADMITIDAS[k]}): `{v}`" for k, v in d["huellas"].items()] + [""]
    if d.get("huellas_cambiadas"):
        cuerpo += ["**Huellas que ya no coinciden con el traspaso manual**: " + ", ".join(d["huellas_cambiadas"]), ""]
    if d["origen"] != "manual":
        cuerpo += ["> Guardado automático: hereda el último traspaso manual"
                   f" ({d.get('heredado_de') or 'ninguno'}) y actualiza el estado de Git.", ""]
    for titulo_seccion, campo in (("Terminado", "terminado"), ("Propuesto", "propuesto"),
                                  ("Pendiente", "pendiente"), ("Decisiones", "decisiones"),
                                  ("Evidencias", "evidencias"), ("Pruebas", "pruebas"),
                                  ("Bloqueos", "bloqueos")):
        cuerpo += [f"## {titulo_seccion}", lista(campo), ""]
    cuerpo += [
        "## Siguiente acción", d["siguiente_accion"], "",
        "## Estado de Git (local)",
        f"- Rama: {g['rama'] or '—'} · HEAD: {g['head'] or '—'}",
        f"- Sincronización: {g['sincronizacion']}",
        f"- Cambios sin commit: {cambios}",
        "- Guardar este archivo **no** significa que esté en GitHub.",
        "",
        "<!-- traspaso-json",
        json.dumps(d, ensure_ascii=False, indent=1),
        "-->",
        "",
    ]
    return "\n".join(cuerpo)


def _componer(limpio: dict, raiz: Path, ahora: datetime, equipo: str, origen: str) -> dict:
    d = dict(limpio)
    d.update({"fecha": ahora.isoformat(timespec="seconds"), "equipo": equipo, "origen": origen,
              "git": estado_git(raiz)})
    return d


def guardar(datos: dict, raiz: Path = RAIZ, ahora: datetime | None = None, equipo: str | None = None) -> Path:
    """Traspaso manual. Crea siempre un archivo nuevo (modo 'x')."""
    ahora = ahora or datetime.now().astimezone()
    equipo = equipo or equipo_actual()
    d = _componer(validar(datos, raiz), raiz, ahora, equipo, "manual")
    carpeta = Path(raiz) / CARPETA
    carpeta.mkdir(parents=True, exist_ok=True)
    base = f"{ahora.strftime('%Y-%m-%dT%H%M%S')}-{equipo}-{re.sub(r'[^A-Za-z0-9-]+', '', d['tarea_id'])}"
    for n in range(1, 1000):
        ruta = carpeta / (base + ("" if n == 1 else f"-{n}") + ".md")
        try:
            with open(ruta, "x", encoding="utf-8") as f:
                f.write(_render(d))
            return ruta
        except FileExistsError:
            continue
    raise ErrorTraspaso("no se encontró un nombre libre para el traspaso")


def leer(ruta: Path) -> dict:
    m = _JSON.search(Path(ruta).read_text(encoding="utf-8"))
    if not m:
        raise ErrorTraspaso(f"{ruta} no contiene datos de traspaso")
    return json.loads(m.group(1))


def _todos(raiz: Path) -> list[tuple[dict, Path]]:
    salida = []
    for ruta in (Path(raiz) / CARPETA).rglob("*.md"):
        try:
            salida.append((leer(ruta), ruta))
        except (ErrorTraspaso, json.JSONDecodeError):
            continue
    return sorted(salida, key=lambda par: par[0].get("fecha", ""))


def ultimo(raiz: Path = RAIZ, solo_manual: bool = False) -> tuple[dict, Path] | None:
    candidatos = [p for p in _todos(raiz) if not solo_manual or p[0].get("origen") == "manual"]
    return candidatos[-1] if candidatos else None


def auto(raiz: Path = RAIZ, ahora: datetime | None = None, equipo: str | None = None,
         motivo: str = "auto") -> Path | None:
    """Guardado automático del equipo; None si nada cambió desde el anterior."""
    ahora = ahora or datetime.now().astimezone()
    equipo = equipo or equipo_actual()
    previo = ultimo(raiz, solo_manual=True)
    if previo:
        # Se vuelve a redactar: el traspaso manual pudo editarse a mano después de guardarse.
        base = {c: (previo[0][c] if c in ("tarea_id", "cliente", "estado") else _limpiar(previo[0][c]))
                for c in OBLIGATORIOS + LISTAS}
        # Ronda y huellas se vuelven a comprobar y calcular ahora, desde sus artefactos.
        previa = previo[0]
        if previa.get("ronda"):
            try:
                base["ronda"] = _ronda_valida(previa["ronda"], raiz)
            except ErrorTraspaso:
                pass
        # Se hereda una huella solo si sigue coincidiendo con su artefacto; si no, se anota que cambió
        # (sin valor), para no ocultar el cambio respecto del traspaso manual.
        guardadas = previa.get("huellas") if isinstance(previa.get("huellas"), dict) else {}
        vigentes, cambiadas = {}, []
        for e in (x for x in guardadas if x in HUELLAS_ADMITIDAS):
            try:
                actual = _calcular(e, raiz, base.get("ronda"))
            except ErrorTraspaso:
                actual = None
            if actual and guardadas[e] == actual:
                vigentes[e] = actual
            else:
                cambiadas.append(e)
        if vigentes:
            base["huellas"] = vigentes
        if cambiadas:
            base["huellas_cambiadas"] = cambiadas
        heredado = previo[1].relative_to(raiz).as_posix()
    else:
        base = {"tarea_id": "T-00000000-00", "objetivo": "(sin traspaso manual previo: usa /traspaso)",
                "cliente": "comun", "estado": "pendiente",
                "siguiente_accion": "Revisar docs/estado.md y tareas/registro.md",
                **{c: [] for c in LISTAS}}
        heredado = None
    d = _componer(base, raiz, ahora, equipo, f"auto:{motivo}")
    d["heredado_de"] = heredado
    d["huella"] = _huella(d["git"], heredado or "")
    ruta = Path(raiz) / CARPETA / "auto" / f"{equipo}.md"
    if ruta.is_file():
        try:
            if leer(ruta).get("huella") == d["huella"]:
                return None
        except (ErrorTraspaso, json.JSONDecodeError):
            pass
    ruta.parent.mkdir(parents=True, exist_ok=True)
    tmp = ruta.with_suffix(".tmp")
    tmp.write_text(_render(d), encoding="utf-8")
    os.replace(tmp, ruta)
    return ruta


def informe_inicio(raiz: Path = RAIZ, equipo: str | None = None) -> str:
    """Resumen del último traspaso contrastado con el estado real."""
    equipo = equipo or equipo_actual()
    git = estado_git(raiz)
    par = ultimo(raiz)
    lineas = ["[TICDS BotOps] Traspaso al iniciar sesión — compruébalo antes de continuar."]
    if not par:
        lineas.append("No hay traspasos guardados. Lee docs/estado.md y tareas/registro.md.")
    else:
        d, ruta = par
        d = {**d, **{c: _limpiar(d.get(c)) for c in ("objetivo", "siguiente_accion", "pendiente", "bloqueos")}}
        lineas += [
            f"Último: {ruta.relative_to(raiz).as_posix()} ({d['fecha']}, equipo {d['equipo']}, {d['origen']})",
            f"Tarea {d['tarea_id']} · cliente {d['cliente']} · estado {d['estado']}",
            f"Objetivo: {d['objetivo']}",
        ]
        definidos = _definidos_actuales(d, raiz)
        if definidos["ronda"]:
            lineas.append(f"Ronda: {definidos['ronda']}")
        for etiqueta, valor in definidos["huellas"].items():
            lineas.append(f"Huella {etiqueta}: {valor} (coincide con su artefacto)")
        for etiqueta in definidos["cambiadas"]:
            lineas.append(f"Huella {etiqueta}: ya no coincide con su artefacto o no se puede comprobar; "
                          "no se muestra el valor guardado")
        lineas += [
            f"Pendiente: {'; '.join(d['pendiente']) or '—'}",
            f"Bloqueos: {'; '.join(d['bloqueos']) or '—'}",
            f"Siguiente acción: {d['siguiente_accion']}",
        ]
        avisos = []
        if d["equipo"] != equipo:
            avisos.append(f"el traspaso viene de otro computador ({d['equipo']}): confirma que tienes su trabajo (git pull) antes de editar")
        if d["git"].get("head") != git["head"]:
            avisos.append(f"HEAD cambió desde el traspaso ({d['git'].get('head') or '—'} → {git['head'] or '—'})")
        faltan = [r for e in d["evidencias"] for r in _RUTA.findall(e) if not (Path(raiz) / r).exists()]
        if faltan:
            avisos.append("evidencias que no existen en este equipo: " + ", ".join(f"{r} (no existe)" for r in faltan))
        if avisos:
            lineas.append("Avisos: " + " | ".join(avisos))
    estado = "sincronizado" if git["sincronizado"] else "pendiente de sincronizar"
    lineas.append(f"Git ahora: rama {git['rama'] or '—'}, HEAD {git['head'] or '—'} · {estado}: {git['sincronizacion']}")
    # Los campos libres ya se redactaron arriba; rutas, fechas y Git no se tocan
    # (la redacción de tokens largos ocultaría los nombres de archivo).
    return "\n".join(lineas)
