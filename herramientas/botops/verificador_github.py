"""Verificador de la ruta A (aprobación por revisión de PR en GitHub): PROTOTIPO LOCAL.

Diseño: docs/diseno-aprobacion-ruta-a.md (§3 a §6, §9, §11, §14 y §16). Completa ADR 0007 y ADR 0016.

ESTADO (léase antes de usarlo):
- Es un prototipo local. NO está integrado en politica.py, publicacion.py ni en ningún conector, y NO está
  habilitado: con `habilitado: false` en la configuración rechaza todo. No hay servidor contratado.
- No contiene ningún cliente HTTP real ni lee tokens. La API de GitHub se representa con la interfaz
  inyectable `ClienteGitHub`; las pruebas usan `ClienteGitHubSimulado` con datos sintéticos.
- LÍMITE 0 de ADR 0016: mientras este código, su configuración y la carpeta de consumos estén en el mismo
  equipo y con el mismo usuario que el agente, NO hay garantía: el agente puede alterar el código, la
  configuración o borrar consumos. La garantía solo existe con el verificador instalado fuera de su alcance
  (servidor, §6 y §11 del diseño), tras la revisión independiente de la §16.
- P14 sigue ABIERTO (§13.2 del diseño): faltan decisiones de Henry, el servidor, la GitHub App, la integración
  en publicacion.py, la revisión independiente y la prueba de punta a punta.

Qué hace `verificar(pr, cliente, accion, ...)`, en este orden y fallando cerrado (cualquier excepción o dato
inesperado se convierte en rechazo):
  0. Configuración habilitada; reloj coherente con la fecha de GitHub (±2 min); manifiesto SHA-256 de lo
     instalado igual a `sha256_paquete` y archivo COMMIT igual a `commit_aprobado` (§16); acción permitida
     para el cliente por la política.
  1. PR: abierto y sin fusionar; repositorio base y rama `main` configurados; autor = cuenta de máquina;
     en A1, head.repo propiedad de la cuenta de máquina. Anota H = head.sha.
  2. Revisiones (todas las páginas): de las del id numérico del aprobador, la ÚLTIMA debe ser APPROVED con
     commit_id = H. La ventana de `submitted_at` se comprueba en el paso 4, cuando se conoce la solicitud.
  3. Archivos (todas las páginas): exactamente `solicitud.json` y `artefacto`, ambos `added`, en
     clientes/<cliente>/versiones/solicitudes/<nonce>/, con el cliente de la ejecución.
  4. Árbol del commit H: modo 100644 y tipo blob; tamaño máximo; blob descargado por su sha y SHA-1 de Git
     recalculado; artefacto UTF-8 sin NUL; `solicitud.json` con la forma estricta y canónica de aprobacion.py;
     SHA-256 del artefacto calculado aquí; cliente, nonce, acción, aprobador y fechas coherentes.
  5. Comprobación final: vuelve a leer PR y revisiones (nada debe haber cambiado) y consume, con O_EXCL,
     `revision-<id>` y `<nonce>.json` en la carpeta de consumos. Devuelve los bytes leídos en el paso 4:
     se ejecutan esos, nunca bytes que entregue el agente.

Pruebas de mutación: las comprobaciones críticas son funciones del módulo con nombre propio
(`_modo_permitido`, `_blob_integro`, `_es_aprobacion_vigente`, `_manifiesto_coincide`, `_consumir_exclusivo`, …);
las pruebas las sustituyen con `unittest.mock.patch` y exigen que un ataque pase a aceptarse. El código de
producción no tiene ningún parámetro para desactivarlas. La lista completa de mutaciones la repite el
evaluador independiente en la revisión de la §16.
"""
from __future__ import annotations

import base64
import binascii
import copy
import hashlib
import json
import os
import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

from . import aprobacion as ap

MAX_ARTEFACTO = 256 * 1024             # §3 paso 4 / §10.6
MAX_SOLICITUD = ap.MAX_DOCUMENTO        # 8 KB
MAX_CONFIG = 64 * 1024
MAX_PAGINAS = 30                        # más páginas de revisiones o archivos = rechazo
MAX_DESFASE_RELOJ = timedelta(minutes=2)
TOLERANCIA_REVISION = ap.TOLERANCIA_RELOJ  # submitted_at >= emitida_en - 2 min
MODO_ARCHIVO_NORMAL = "100644"
VIGENCIA_MAXIMA_HORAS = int(ap.VIGENCIA_MAXIMA.total_seconds() // 3600)  # 24
ARCHIVO_COMMIT = "COMMIT"

_RUTA = re.compile(r"^clientes/([a-z0-9]+(?:-[a-z0-9]+)*)/versiones/solicitudes/([0-9a-f]{32})/(solicitud\.json|artefacto)$")
_SHA1 = re.compile(r"^[0-9a-f]{40}$")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_CLAVES_CONFIG = {"habilitado", "variante", "repositorio_id", "cuenta_maquina_id", "aprobadores_github",
                  "politica", "rama_base", "vigencia_predeterminada_horas", "vigencia_maxima_horas",
                  "commit_aprobado", "sha256_paquete"}
_CLAVES_CONFIG_OPCIONALES = {"restaurado_en"}


class ErrorConfig(Exception):
    """Configuración inválida: el verificador no se construye con ella."""


class _Rechazo(Exception):
    def __init__(self, paso: str, motivo: str):
        super().__init__(motivo)
        self.paso, self.motivo = paso, motivo


@dataclass(frozen=True)
class Resultado:
    valida: bool
    paso: str
    motivo: str
    artefacto: bytes | None = None
    documento: dict | None = None
    registro: dict | None = None

    def __bool__(self) -> bool:
        return self.valida


# ── API de GitHub inyectable ─────────────────────────────────────────────────
class ClienteGitHub:
    """Interfaz de solo lectura. Un cliente real (no incluido) usaría la GitHub App de la §10.4.

    pull(n)              -> dict de GET /repos/{o}/{r}/pulls/{n}
    reviews(n, pagina)   -> lista de la página `pagina` (desde 1) de /pulls/{n}/reviews; [] al terminar
    files(n, pagina)     -> ídem para /pulls/{n}/files
    tree(sha)            -> dict de GET /git/trees/{sha}?recursive=1 (leído a través del repositorio base)
    blob(sha)            -> dict de GET /git/blobs/{sha} (contenido en base64)
    """

    def pull(self, numero: int) -> dict:
        raise NotImplementedError

    def reviews(self, numero: int, pagina: int) -> list:
        raise NotImplementedError

    def files(self, numero: int, pagina: int) -> list:
        raise NotImplementedError

    def tree(self, sha: str) -> dict:
        raise NotImplementedError

    def blob(self, sha: str) -> dict:
        raise NotImplementedError


class ClienteGitHubSimulado(ClienteGitHub):
    """Sirve respuestas desde diccionarios con datos sintéticos. Sin red.

    datos = {"pulls": {n: dict}, "reviews": {n: [pagina1, pagina2, ...]}, "files": {n: [páginas]},
             "trees": {sha: dict}, "blobs": {sha: dict}}
    `antes_de_leer(metodo, args)` (opcional) se llama antes de cada lectura: las pruebas lo usan para
    simular cambios entre la primera lectura y la comprobación final. Devuelve copias profundas.
    """

    def __init__(self, datos: dict, antes_de_leer=None):
        self.datos = datos
        self.antes_de_leer = antes_de_leer
        self.llamadas: list[tuple] = []

    def _leer(self, metodo, *args):
        self.llamadas.append((metodo, *args))
        if self.antes_de_leer:
            self.antes_de_leer(metodo, args)

    def pull(self, numero):
        self._leer("pull", numero)
        return copy.deepcopy(self.datos["pulls"][numero])

    def _pagina(self, clave, numero, pagina):
        self._leer(clave, numero, pagina)
        paginas = self.datos[clave].get(numero, [])
        return copy.deepcopy(paginas[pagina - 1]) if 1 <= pagina <= len(paginas) else []

    def reviews(self, numero, pagina):
        return self._pagina("reviews", numero, pagina)

    def files(self, numero, pagina):
        return self._pagina("files", numero, pagina)

    def tree(self, sha):
        self._leer("tree", sha)
        return copy.deepcopy(self.datos["trees"][sha])

    def blob(self, sha):
        self._leer("blob", sha)
        return copy.deepcopy(self.datos["blobs"][sha])


# ── configuración ────────────────────────────────────────────────────────────
def _es_id(valor) -> bool:
    return type(valor) is int and valor > 0


@dataclass(frozen=True)
class ConfigVerificador:
    habilitado: bool
    repositorio_id: int
    cuenta_maquina_id: int
    aprobadores_github: dict            # nombre del aprobador -> id numérico de GitHub
    politica: dict                      # cliente -> {"aprobadores": frozenset, "acciones": frozenset}
    commit_aprobado: str
    sha256_paquete: str
    variante: str = "A1"
    rama_base: str = "main"
    vigencia_predeterminada_horas: int = 1
    vigencia_maxima_horas: int = VIGENCIA_MAXIMA_HORAS
    restaurado_en: datetime | None = None

    def __post_init__(self):
        """Valida SIEMPRE, también si se construye directamente (no solo al cargar el JSON)."""
        if type(self.habilitado) is not bool:
            raise ErrorConfig("«habilitado» debe ser booleano")
        if self.variante != "A1":
            raise ErrorConfig("solo se admite la variante A1 (aceptada por Henry; §10.1)")
        for clave in ("repositorio_id", "cuenta_maquina_id"):
            if not _es_id(getattr(self, clave)):
                raise ErrorConfig(f"«{clave}» debe ser un entero positivo")
        aprob = self.aprobadores_github
        if (not isinstance(aprob, dict) or not aprob
                or not all(isinstance(k, str) and ap._APROBADOR.fullmatch(k) and _es_id(v) for k, v in aprob.items())):
            raise ErrorConfig("«aprobadores_github» debe ser {nombre: id numérico}")
        if self.cuenta_maquina_id in aprob.values():
            raise ErrorConfig("la cuenta de máquina no puede ser aprobadora")
        if len(set(aprob.values())) != len(aprob):
            raise ErrorConfig("dos aprobadores con el mismo id")
        if not isinstance(self.politica, dict) or not self.politica:
            raise ErrorConfig("«politica» debe ser {cliente: {aprobadores, acciones}}")
        for cliente, regla in self.politica.items():
            if not isinstance(cliente, str) or not ap._CLIENTE.fullmatch(cliente):
                raise ErrorConfig("cliente con formato inválido en la política")
            if not isinstance(regla, dict) or set(regla) != {"aprobadores", "acciones"}:
                raise ErrorConfig(f"política de {cliente}: se esperan solo «aprobadores» y «acciones»")
            nombres, acciones = regla["aprobadores"], regla["acciones"]
            if (not isinstance(nombres, frozenset) or not nombres
                    or not all(isinstance(n, str) and n in aprob for n in nombres)):
                raise ErrorConfig(f"política de {cliente}: aprobadores desconocidos o vacíos")
            if (not isinstance(acciones, frozenset) or not acciones
                    or not all(isinstance(a, str) and ap._ACCION.fullmatch(a) for a in acciones)):
                raise ErrorConfig(f"política de {cliente}: acciones inválidas o vacías")
        if not isinstance(self.rama_base, str) or not self.rama_base:
            raise ErrorConfig("«rama_base» inválida")
        pred, maxi = self.vigencia_predeterminada_horas, self.vigencia_maxima_horas
        if not (type(maxi) is int and 1 <= maxi <= VIGENCIA_MAXIMA_HORAS):
            raise ErrorConfig(f"«vigencia_maxima_horas» debe estar entre 1 y {VIGENCIA_MAXIMA_HORAS}")
        if not (type(pred) is int and 1 <= pred <= maxi):
            raise ErrorConfig("«vigencia_predeterminada_horas» debe estar entre 1 y la máxima")
        if not isinstance(self.commit_aprobado, str) or not _SHA1.fullmatch(self.commit_aprobado):
            raise ErrorConfig("«commit_aprobado» debe ser un SHA-1 de 40 hexadecimales en minúscula")
        if not isinstance(self.sha256_paquete, str) or not _SHA256.fullmatch(self.sha256_paquete):
            raise ErrorConfig("«sha256_paquete» debe ser un SHA-256 hexadecimal en minúscula")
        if self.restaurado_en is not None and (not isinstance(self.restaurado_en, datetime)
                                               or self.restaurado_en.tzinfo is None):
            raise ErrorConfig("«restaurado_en» debe ser una fecha con zona horaria")

    @property
    def vigencia_maxima(self) -> timedelta:
        """El mínimo entre la configuración y la constante de aprobacion.py (24 h)."""
        return min(timedelta(hours=self.vigencia_maxima_horas), ap.VIGENCIA_MAXIMA)

    @classmethod
    def desde_dict(cls, d) -> "ConfigVerificador":
        if not isinstance(d, dict):
            raise ErrorConfig("la configuración no es un objeto JSON")
        faltan = _CLAVES_CONFIG - set(d)
        sobran = set(d) - _CLAVES_CONFIG - _CLAVES_CONFIG_OPCIONALES
        if faltan or sobran:
            raise ErrorConfig(f"claves incorrectas; faltan: {sorted(faltan)}; sobran: {sorted(sobran)}")
        aprob, pol = d["aprobadores_github"], d["politica"]
        if not isinstance(aprob, dict) or not isinstance(pol, dict):
            raise ErrorConfig("«aprobadores_github» y «politica» deben ser objetos")
        politica = {}
        for cliente, regla in pol.items():
            if not isinstance(regla, dict) or set(regla) != {"aprobadores", "acciones"}:
                raise ErrorConfig(f"política de {cliente}: se esperan solo «aprobadores» y «acciones»")
            if not isinstance(regla["aprobadores"], list) or not isinstance(regla["acciones"], list):
                raise ErrorConfig(f"política de {cliente}: «aprobadores» y «acciones» deben ser listas")
            try:
                politica[cliente] = {"aprobadores": frozenset(regla["aprobadores"]),
                                     "acciones": frozenset(regla["acciones"])}
            except TypeError:
                raise ErrorConfig(f"política de {cliente}: valores no admitidos") from None
        restaurado = None
        if "restaurado_en" in d:
            try:
                restaurado = ap._fecha(d["restaurado_en"], "restaurado_en")
            except ValueError as e:
                raise ErrorConfig(str(e)) from None
        return cls(habilitado=d["habilitado"], repositorio_id=d["repositorio_id"],
                   cuenta_maquina_id=d["cuenta_maquina_id"], aprobadores_github=dict(aprob),
                   politica=politica, commit_aprobado=d["commit_aprobado"], sha256_paquete=d["sha256_paquete"],
                   variante=d["variante"], rama_base=d["rama_base"],
                   vigencia_predeterminada_horas=d["vigencia_predeterminada_horas"],
                   vigencia_maxima_horas=d["vigencia_maxima_horas"], restaurado_en=restaurado)

    @classmethod
    def desde_json(cls, ruta: str | Path) -> "ConfigVerificador":
        try:
            datos = Path(ruta).read_bytes()
        except OSError as e:
            raise ErrorConfig(f"no se pudo leer la configuración ({type(e).__name__})") from None
        if len(datos) > MAX_CONFIG:
            raise ErrorConfig("configuración demasiado grande")
        try:
            d = json.loads(datos.decode("utf-8"), object_pairs_hook=ap._sin_duplicados,
                           parse_constant=ap._rechazar_constante)
        except (UnicodeDecodeError, ValueError, RecursionError):
            raise ErrorConfig("la configuración no es JSON válido y estricto") from None
        return cls.desde_dict(d)


# ── manifiesto de lo instalado (§16) ─────────────────────────────────────────
def manifiesto(raiz: str | Path) -> str:
    """Una línea «<sha256>  <ruta relativa>» por archivo y «-  <ruta>/» por subcarpeta (también las vacías,
    para que dos instalaciones con el mismo manifiesto sean equivalentes), ordenadas. Rechaza enlaces,
    archivos especiales y cualquier error al recorrer (onerror lanza: nunca se omite una carpeta ilegible)."""
    raiz = Path(raiz)
    if raiz.is_symlink() or not raiz.is_dir():
        raise ValueError("la carpeta instalada no existe o es un enlace")
    lineas = []
    def _error(e):
        raise ValueError(f"no se pudo recorrer la carpeta instalada ({type(e).__name__})")

    for actual, dirs, archivos in os.walk(raiz, followlinks=False, onerror=_error):
        for nombre in dirs + archivos:
            ruta = Path(actual, nombre)
            if ruta.is_symlink():
                raise ValueError("enlace simbólico en la carpeta instalada")
        for nombre in dirs:
            relativa = Path(actual, nombre).relative_to(raiz).as_posix()
            if "\n" in relativa:
                raise ValueError("nombre de carpeta inválido")
            lineas.append(f"-  {relativa}/\n")
        for nombre in archivos:
            ruta = Path(actual, nombre)
            if not ruta.is_file():
                raise ValueError("archivo especial en la carpeta instalada")
            relativa = ruta.relative_to(raiz).as_posix()
            if "\n" in relativa:
                raise ValueError("nombre de archivo inválido")
            lineas.append(f"{ap.hash_de_archivo(ruta)}  {relativa}\n")
    return "".join(sorted(lineas))


def sha256_paquete(raiz: str | Path) -> str:
    return ap.hash_de_bytes(manifiesto(raiz).encode("utf-8"))


def _manifiesto_coincide(raiz, esperado: str) -> bool:
    return sha256_paquete(raiz) == esperado


def comprobar_arranque(config: ConfigVerificador, raiz_instalada: str | Path) -> str | None:
    """None si lo instalado corresponde al paquete y al commit aprobados; si no, el motivo."""
    try:
        if not _manifiesto_coincide(raiz_instalada, config.sha256_paquete):
            return "el manifiesto de lo instalado no coincide con sha256_paquete; no se verifica nada"
        commit = Path(raiz_instalada, ARCHIVO_COMMIT).read_text(encoding="ascii").strip()
        if commit != config.commit_aprobado:
            return "lo instalado no corresponde a commit_aprobado"
    except (OSError, ValueError, UnicodeDecodeError):
        return "no se pudo comprobar lo instalado; no se verifica nada"
    return None


# ── comprobaciones con nombre propio (objetivo de las mutaciones) ────────────
def git_sha1_blob(datos: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(datos) + datos).hexdigest()


def _modo_permitido(entrada: dict) -> bool:
    return entrada.get("mode") == MODO_ARCHIVO_NORMAL and entrada.get("type") == "blob"


def _blob_integro(sha: str, datos: bytes) -> bool:
    return git_sha1_blob(datos) == sha


def _texto_permitido(datos: bytes) -> bool:
    if b"\x00" in datos:
        return False
    try:
        datos.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return False
    return True


def _es_aprobacion_vigente(revision: dict, head: str) -> bool:
    return revision.get("state") == "APPROVED" and revision.get("commit_id") == head


def _consumir_exclusivo(ruta: Path, contenido: dict) -> bool:
    """Crea el archivo con O_CREAT|O_EXCL. False si ya existía. Solo anexar: nunca se borra."""
    try:
        fd = os.open(ruta, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(contenido, f, ensure_ascii=True, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())
    return True


# ── pasos ────────────────────────────────────────────────────────────────────
def _leer_paginas(funcion, numero: int, paso: str) -> list:
    todo = []
    for pagina in range(1, MAX_PAGINAS + 2):  # hasta MAX_PAGINAS con datos; la siguiente debe venir vacía
        lote = funcion(numero, pagina)
        if not isinstance(lote, list):
            raise _Rechazo(paso, "respuesta paginada con forma inesperada")
        if not lote:
            return todo
        todo.extend(lote)
    raise _Rechazo(paso, "demasiadas páginas; se rechaza")


def _id_de(objeto, *claves):
    for clave in claves:
        if not isinstance(objeto, dict):
            return None
        objeto = objeto.get(clave)
    return objeto if _es_id(objeto) else None


def _paso_pr(pr: dict, config: ConfigVerificador) -> tuple[str, int]:
    p = "1-pr"
    if not isinstance(pr, dict):
        raise _Rechazo(p, "respuesta del PR con forma inesperada")
    if pr.get("state") != "open" or pr.get("merged") is not False:
        raise _Rechazo(p, "el PR no está abierto (cerrado o fusionado)")
    if _id_de(pr, "base", "repo", "id") != config.repositorio_id:
        raise _Rechazo(p, "el PR no es del repositorio configurado")
    if not isinstance(pr.get("base"), dict) or pr["base"].get("ref") != config.rama_base:
        raise _Rechazo(p, f"la rama base no es {config.rama_base}")
    autor = _id_de(pr, "user", "id")
    if autor != config.cuenta_maquina_id:
        raise _Rechazo(p, "el autor del PR no es la cuenta de máquina")
    if _id_de(pr, "head", "repo", "owner", "id") != config.cuenta_maquina_id:
        raise _Rechazo(p, "en A1 el head.repo debe ser el fork de la cuenta de máquina")
    head = pr["head"].get("sha")
    if not isinstance(head, str) or not _SHA1.fullmatch(head):
        raise _Rechazo(p, "head.sha inválido")
    return head, autor


def _ultima_revision(revisiones: list, aprobador_id: int) -> dict | None:
    """La revisión del aprobador con el id MAYOR (no la última por posición en la respuesta). Si el orden de
    los ids no coincide con el de `submitted_at`, o hay ids repetidos o inválidos, se rechaza."""
    propias = [r for r in revisiones if isinstance(r, dict) and _id_de(r, "user", "id") == aprobador_id]
    if not propias:
        return None
    if not all(_es_id(r.get("id")) for r in propias) or len({r["id"] for r in propias}) != len(propias):
        raise _Rechazo("2-revisiones", "revisiones del aprobador con id inválido o repetido")
    propias.sort(key=lambda r: r["id"])
    fechas = []
    for r in propias:
        try:
            fechas.append(ap._fecha(r.get("submitted_at"), "submitted_at"))
        except (ValueError, TypeError):
            raise _Rechazo("2-revisiones", "revisión del aprobador sin submitted_at válido") from None
    if any(a > b for a, b in zip(fechas, fechas[1:])):
        raise _Rechazo("2-revisiones", "el orden de los ids de revisión no coincide con el de las fechas")
    return propias[-1]


def _paso_revisiones(revisiones: list, ids_aprobadores: dict, autor_id: int, head: str) -> dict:
    p = "2-revisiones"
    if not ids_aprobadores:
        raise _Rechazo(p, "la política del cliente no tiene aprobadores")
    candidatas = {}
    for nombre, aprobador_id in ids_aprobadores.items():
        if aprobador_id == autor_id:
            continue  # el autor nunca cuenta como revisor
        ultima = _ultima_revision(revisiones, aprobador_id)
        if ultima is not None:
            candidatas[nombre] = ultima
    if not candidatas:
        raise _Rechazo(p, "no hay revisión del aprobador autorizado (revisores ajenos no cuentan)")
    validas = {n: r for n, r in candidatas.items() if _es_aprobacion_vigente(r, head)}
    if not validas:
        raise _Rechazo(p, "la última revisión del aprobador no es APPROVED sobre el head actual")
    return validas


def _paso_archivos(archivos: list, cliente: str) -> tuple[str, dict]:
    p = "3-archivos"
    if len(archivos) != 2:
        raise _Rechazo(p, "el PR debe tener exactamente dos archivos")
    rutas, nonces, clientes = {}, set(), set()
    for a in archivos:
        if not isinstance(a, dict) or a.get("status") != "added" or "previous_filename" in a:
            raise _Rechazo(p, "los archivos deben ser nuevos (added), sin renombrados ni modificados")
        m = _RUTA.fullmatch(a.get("filename", "")) if isinstance(a.get("filename"), str) else None
        if not m:
            raise _Rechazo(p, "ruta de archivo no admitida")
        clientes.add(m.group(1))
        nonces.add(m.group(2))
        if m.group(3) in rutas:
            raise _Rechazo(p, "archivo repetido")
        sha = a.get("sha")
        if not isinstance(sha, str) or not _SHA1.fullmatch(sha):
            raise _Rechazo(p, "sha de archivo inválido")
        rutas[m.group(3)] = (a["filename"], sha)
    if set(rutas) != {"solicitud.json", "artefacto"}:
        raise _Rechazo(p, "faltan solicitud.json o artefacto")
    if len(clientes) != 1 or len(nonces) != 1:
        raise _Rechazo(p, "los dos archivos no comparten cliente y nonce")
    if clientes != {cliente}:
        raise _Rechazo(p, "el cliente de la ruta no es el de la ejecución")
    return nonces.pop(), rutas


def _leer_blob(github: ClienteGitHub, entrada: dict, maximo: int) -> bytes:
    p = "4-contenido"
    if not _modo_permitido(entrada):
        raise _Rechazo(p, "modo no admitido (solo 100644; se rechazan symlink 120000 y submódulo 160000)")
    sha, tam = entrada.get("sha"), entrada.get("size")
    if not isinstance(sha, str) or not _SHA1.fullmatch(sha) or type(tam) is not int or tam < 0:
        raise _Rechazo(p, "entrada de árbol con sha o tamaño inválidos")
    if tam > maximo:
        raise _Rechazo(p, "archivo demasiado grande")
    blob = github.blob(sha)
    if not isinstance(blob, dict) or blob.get("encoding") != "base64" or not isinstance(blob.get("content"), str):
        raise _Rechazo(p, "blob con forma inesperada")
    try:
        datos = base64.b64decode(blob["content"].replace("\n", ""), validate=True)
    except (binascii.Error, ValueError):
        raise _Rechazo(p, "blob con base64 inválido") from None
    if len(datos) != tam or len(datos) > maximo:
        raise _Rechazo(p, "el tamaño del blob no coincide con el árbol")
    if not _blob_integro(sha, datos):
        raise _Rechazo(p, "el SHA-1 del blob no coincide con el del árbol")
    if not _texto_permitido(datos):
        raise _Rechazo(p, "el archivo no es texto UTF-8 válido o contiene NUL")
    return datos


def _paso_contenido(github, head, rutas) -> tuple[bytes, bytes]:
    p = "4-contenido"
    arbol = github.tree(head)
    if not isinstance(arbol, dict) or arbol.get("truncated") is not False or not isinstance(arbol.get("tree"), list):
        raise _Rechazo(p, "árbol truncado o con forma inesperada")
    leidos = {}
    for nombre, maximo in (("solicitud.json", MAX_SOLICITUD), ("artefacto", MAX_ARTEFACTO)):
        ruta, sha_archivo = rutas[nombre]
        entradas = [e for e in arbol["tree"] if isinstance(e, dict) and e.get("path") == ruta]
        if len(entradas) != 1:
            raise _Rechazo(p, f"{nombre} no está (o está repetido) en el árbol del head")
        if entradas[0].get("sha") != sha_archivo:
            raise _Rechazo(p, f"{nombre}: el sha del árbol no coincide con el de la lista de archivos")
        leidos[nombre] = _leer_blob(github, entradas[0], maximo)
    return leidos["solicitud.json"], leidos["artefacto"]


def _documento(solicitud: bytes) -> dict:
    p = "4-contenido"
    try:
        d = json.loads(solicitud.decode("utf-8"), object_pairs_hook=ap._sin_duplicados,
                       parse_constant=ap._rechazar_constante)
    except (UnicodeDecodeError, ValueError, RecursionError):
        raise _Rechazo(p, "solicitud.json no es JSON válido y estricto") from None
    error = ap._validar_forma(d)
    if error:
        raise _Rechazo(p, f"solicitud.json inválida: {error}")
    if solicitud != ap.canonico(d) + b"\n":
        raise _Rechazo(p, "solicitud.json no está en forma canónica")
    return d


def _paso_ligadura(d, artefacto, *, cliente, accion, nonce, config, validas, ahora):
    p = "4-contenido"
    if d["cliente"] != cliente:
        raise _Rechazo(p, "el cliente del JSON no es el de la ruta ni el de la ejecución")
    if d["nonce"] != nonce:
        raise _Rechazo(p, "el nonce de la ruta no es el del JSON")
    if d["accion"] != accion:
        raise _Rechazo(p, "la acción del JSON no es la de la ejecución")
    if d["accion"] not in config.politica[cliente]["acciones"]:
        raise _Rechazo(p, "acción no permitida para el cliente")
    if d["aprobador"] not in config.politica[cliente]["aprobadores"] or d["aprobador"] not in validas:
        raise _Rechazo(p, "el aprobador del JSON no es quien aprobó en GitHub o no lo admite la política")
    if d["hash_artefacto"] != ap.hash_de_bytes(artefacto):
        raise _Rechazo(p, "el SHA-256 del artefacto no coincide con hash_artefacto")
    emitida, vence = ap._fecha(d["emitida_en"], "emitida_en"), ap._fecha(d["vence_en"], "vence_en")
    if vence <= emitida or vence - emitida > config.vigencia_maxima:
        raise _Rechazo(p, "vigencia incoherente o mayor que la máxima configurada")
    if config.restaurado_en is not None and emitida < config.restaurado_en:
        raise _Rechazo(p, "solicitud emitida antes de la última restauración del registro")
    if ahora + TOLERANCIA_REVISION < emitida:
        raise _Rechazo(p, "la solicitud aún no está vigente")
    if ahora >= vence:
        raise _Rechazo(p, "la solicitud está vencida")
    revision = validas[d["aprobador"]]
    try:
        enviada = ap._fecha(revision.get("submitted_at"), "submitted_at")
    except (ValueError, TypeError):
        raise _Rechazo(p, "submitted_at inválido") from None
    if not (emitida - TOLERANCIA_REVISION <= enviada <= vence) or enviada > ahora + TOLERANCIA_REVISION:
        raise _Rechazo(p, "la revisión está fuera de la ventana de la solicitud")
    return revision


# ── verificación completa ────────────────────────────────────────────────────
def verificar(pr: int, cliente: str, accion: str, *, config: ConfigVerificador, github: ClienteGitHub,
              consumos: str | Path, raiz_instalada: str | Path, ahora: datetime,
              fecha_github: datetime) -> Resultado:
    """Decide si el PR `pr` contiene una aprobación válida de `accion` para `cliente`. Nunca lanza.

    `fecha_github` es la cabecera Date de la respuesta de GitHub (control de reloj, §8).
    Si es válida, ya consumió nonce y revisión; ejecútese inmediatamente `Resultado.artefacto`.
    """
    try:
        return _verificar(pr, cliente, accion, config, github, Path(consumos), raiz_instalada, ahora, fecha_github)
    except _Rechazo as r:
        return Resultado(False, r.paso, r.motivo)
    except Exception as e:  # noqa: BLE001 - falla cerrado
        return Resultado(False, "excepcion", f"fallo inesperado ({type(e).__name__}); se rechaza")


def _verificar(pr, cliente, accion, config, github, consumos, raiz, ahora, fecha_github) -> Resultado:
    p = "0-arranque"
    if not isinstance(config, ConfigVerificador):
        raise _Rechazo(p, "configuración ausente o inválida")
    if config.habilitado is not True:
        raise _Rechazo(p, "verificador deshabilitado (habilitado: false); se rechaza todo")
    if (not isinstance(ahora, datetime) or ahora.tzinfo is None or not isinstance(fecha_github, datetime)
            or fecha_github.tzinfo is None):
        raise _Rechazo(p, "fechas sin zona horaria")
    if abs(ahora - fecha_github) > MAX_DESFASE_RELOJ:
        raise _Rechazo(p, "reloj desincronizado respecto a GitHub (más de 2 min)")
    error = comprobar_arranque(config, raiz)
    if error:
        raise _Rechazo(p, error)
    if not _es_id(pr):
        raise _Rechazo(p, "número de PR inválido")
    if not isinstance(cliente, str) or cliente not in config.politica:
        raise _Rechazo(p, "cliente sin política en el verificador")
    if not isinstance(accion, str) or accion not in config.politica[cliente]["acciones"]:
        raise _Rechazo(p, "acción no permitida para el cliente")
    ids = {n: config.aprobadores_github[n] for n in config.politica[cliente]["aprobadores"]}

    # 1-4
    head, autor = _paso_pr(github.pull(pr), config)
    validas = _paso_revisiones(_leer_paginas(github.reviews, pr, "2-revisiones"), ids, autor, head)
    nonce, rutas = _paso_archivos(_leer_paginas(github.files, pr, "3-archivos"), cliente)
    solicitud, artefacto = _paso_contenido(github, head, rutas)
    d = _documento(solicitud)
    revision = _paso_ligadura(d, artefacto, cliente=cliente, accion=accion, nonce=nonce, config=config,
                              validas=validas, ahora=ahora)
    rev_id = revision.get("id")
    if not _es_id(rev_id):
        raise _Rechazo("2-revisiones", "id de revisión inválido")

    # 5. Comprobación final: nada cambió desde la primera lectura.
    p = "5-final"
    try:
        # _paso_pr exige otra vez autor = cuenta de máquina; basta comparar el head.
        head2, _ = _paso_pr(github.pull(pr), config)
        validas2 = _paso_revisiones(_leer_paginas(github.reviews, pr, p), ids, autor, head)
    except _Rechazo as r:
        raise _Rechazo(p, f"en la comprobación final: {r.motivo}") from None
    if head2 != head:
        raise _Rechazo(p, "el PR cambió durante la verificación")
    r2 = validas2.get(d["aprobador"])
    if r2 is None or r2.get("id") != rev_id:
        raise _Rechazo(p, "la revisión decisiva cambió durante la verificación")

    registro = {"pr": pr, "revision_id": rev_id, "commit_id": head, "hash_artefacto": d["hash_artefacto"],
                "cliente": cliente, "accion": accion, "nonce": d["nonce"], "aprobador": d["aprobador"],
                "consumida_en": ap._iso(ahora)}
    try:
        consumos.mkdir(parents=True, exist_ok=True)
        f_rev, f_nonce = consumos / f"revision-{rev_id}", consumos / f"{d['nonce']}.json"
        # Comprobación previa del nonce: evita quemar una revisión nueva con un nonce ya usado. La de la
        # revisión no hace falta: su O_EXCL va primero y falla antes de tocar el nonce.
        if f_nonce.exists():
            raise _Rechazo(p, "nonce ya consumido")
        # Si el segundo falla tras crear el primero, el primero queda consumido: falla hacia el lado seguro.
        if not _consumir_exclusivo(f_rev, registro):
            raise _Rechazo(p, "revisión ya consumida")
        if not _consumir_exclusivo(f_nonce, registro):
            raise _Rechazo(p, "nonce ya consumido")
    except OSError as e:
        raise _Rechazo(p, f"no se pudo registrar el consumo ({type(e).__name__}); no se ejecuta") from None
    return Resultado(True, p, "aprobación válida y consumida", artefacto, d, registro)
