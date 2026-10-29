"""Aprobación humana verificable (ADR 0016; completa el ADR 0007, P14).

Una aprobación es un documento canónico firmado por una persona con su clave
privada (`ssh-keygen -Y sign`). La clave privada vive fuera del repositorio y fuera
del alcance del agente; aquí solo hay claves públicas (archivo «allowed_signers»).
El agente puede VERIFICAR firmas pero no PRODUCIRLAS, así que no puede aprobarse solo.

Una aprobación solo vale para: un cliente + una acción + el hash SHA-256 del artefacto
exacto, dentro de su vigencia y UNA sola vez (el nonce se consume de forma atómica).

LÍMITE (ADR 0016): si el verificador (este código, el binario ssh-keygen y los archivos temporales)
corre con el mismo usuario y en el mismo equipo que el agente, el agente puede alterarlo. La garantía
real exige ejecutar la verificación fuera de su alcance (otro usuario, otra máquina o el servidor).

Este módulo NO está integrado en politica.py ni en los conectores todavía (ver ADR 0016,
«Integración propuesta»). Solo biblioteca estándar más el ejecutable `ssh-keygen`
(OpenSSH; viene con Git for Windows), invocado sin shell.

Uso desde la terminal de la persona (no del agente):
  python herramientas/botops/aprobacion.py solicitar --cliente C --accion A --artefacto RUTA \
      --aprobador ID --descripcion "..." --salida solicitud.json
  python herramientas/botops/aprobacion.py mostrar solicitud.json [--artefacto RUTA]
  ssh-keygen -Y sign -f <clave privada> -n botops-aprobacion solicitud.json   (crea solicitud.json.sig)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

NAMESPACE = "botops-aprobacion"  # dominio de la firma: una firma de otro uso (git, etc.) no sirve
VERSION = 1
CAMPOS = ("version", "cliente", "accion", "hash_artefacto", "nonce",
          "emitida_en", "vence_en", "aprobador", "descripcion")
VIGENCIA_MAXIMA = timedelta(hours=24)       # más que esto se rechaza aunque esté firmado
VIGENCIA_PREDETERMINADA = timedelta(hours=1)
TOLERANCIA_RELOJ = timedelta(minutes=2)     # «aún no vigente» con desfase de relojes
MAX_DOCUMENTO = 8_192
MAX_FIRMA = 4_096
MAX_FIRMANTES = 65_536
MAX_ARTEFACTO = 64 * 1024 * 1024
TIEMPO_SSH_KEYGEN_S = 20

_CLIENTE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_ACCION = re.compile(r"^[a-z][a-z0-9_]{0,63}$")
_APROBADOR = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._@-]{0,63}$")
_HASH = re.compile(r"^[0-9a-f]{64}$")
_NONCE = re.compile(r"^[0-9a-f]{32}$")
_SALIDA_BUENA = r'Good "{ns}" signature for {aprobador} with [A-Za-z0-9-]+ key SHA256:[A-Za-z0-9+/=]+'
_BINARIO = ("ssh-keygen", "ssh-keygen.exe")


class ErrorAprobacion(Exception):
    """Fallo de uso o de entorno (no de una aprobación inválida, que se devuelve como Verificacion)."""


@dataclass(frozen=True)
class Verificacion:
    valida: bool
    motivo: str
    documento: dict | None = None

    def __bool__(self) -> bool:
        return self.valida


def _no(motivo: str) -> Verificacion:
    return Verificacion(False, motivo)


# ── hash y documento canónico ────────────────────────────────────────────────
def hash_de_bytes(datos: bytes) -> str:
    return hashlib.sha256(datos).hexdigest()


def hash_de_archivo(ruta: str | Path) -> str:
    """SHA-256 de los bytes exactos del archivo (sin normalizar saltos de línea)."""
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def canonico(documento: dict) -> bytes:
    """Forma única de serializar el documento: claves ordenadas, sin espacios, ASCII."""
    return json.dumps(documento, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def nuevo_nonce() -> str:
    return secrets.token_hex(16)


def _iso(momento: datetime) -> str:
    return momento.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _fecha(texto, campo: str) -> datetime:
    if not isinstance(texto, str):
        raise ValueError(f"{campo} debe ser texto ISO 8601")
    t = texto[:-1] + "+00:00" if texto.endswith("Z") else texto
    momento = datetime.fromisoformat(t)
    if momento.tzinfo is None or momento.utcoffset() is None:
        raise ValueError(f"{campo} debe llevar zona horaria")
    return momento


def crear_solicitud(cliente: str, accion: str, artefacto: bytes, aprobador: str, ahora: datetime,
                    descripcion: str = "", vigencia: timedelta = VIGENCIA_PREDETERMINADA,
                    nonce: str | None = None) -> bytes:
    """Genera los bytes canónicos de la solicitud que la persona firmará. La genera el agente
    (o la persona); lo que da valor es la firma posterior, que el agente no puede producir."""
    if ahora.tzinfo is None:
        raise ErrorAprobacion("ahora debe llevar zona horaria")
    if not isinstance(vigencia, timedelta) or not timedelta(0) < vigencia <= VIGENCIA_MAXIMA:
        raise ErrorAprobacion(f"la vigencia debe ser mayor que 0 y de {int(VIGENCIA_MAXIMA.total_seconds() // 3600)} h como máximo")
    documento = {
        "version": VERSION,
        "cliente": cliente,
        "accion": accion,
        "hash_artefacto": hash_de_bytes(artefacto),
        "nonce": nonce or nuevo_nonce(),
        "emitida_en": _iso(ahora),
        "vence_en": _iso(ahora + vigencia),
        "aprobador": aprobador,
        "descripcion": descripcion,
    }
    error = _validar_forma(documento)
    if error:
        raise ErrorAprobacion(error)
    return canonico(documento) + b"\n"


# ── validación de forma (sin confiar en nada) ────────────────────────────────
def _sin_duplicados(pares):
    claves = [k for k, _ in pares]
    if len(claves) != len(set(claves)):
        raise ValueError("clave duplicada")
    return dict(pares)


def _rechazar_constante(nombre):
    raise ValueError(f"constante no permitida: {nombre}")


def _validar_forma(d) -> str | None:
    if not isinstance(d, dict):
        return "el documento no es un objeto JSON"
    if set(d) != set(CAMPOS):
        faltan, sobran = sorted(set(CAMPOS) - set(d)), sorted(set(d) - set(CAMPOS))
        return "campos incorrectos" + (f"; faltan: {', '.join(faltan)}" if faltan else "") + \
               (f"; sobran: {', '.join(sobran)}" if sobran else "")
    if type(d["version"]) is not int or d["version"] != VERSION:
        return f"versión no soportada: {d['version']!r}"
    for campo, patron in (("cliente", _CLIENTE), ("accion", _ACCION), ("aprobador", _APROBADOR),
                          ("hash_artefacto", _HASH), ("nonce", _NONCE)):
        if not isinstance(d[campo], str) or not patron.fullmatch(d[campo]):
            return f"formato inválido en «{campo}»"
    desc = d["descripcion"]
    # Sin controles (C0/C1), formato/bidireccionales (Cf), separadores de línea y párrafo (Zl/Zp),
    # sustitutos, uso privado ni sin asignar.
    if (not isinstance(desc, str) or len(desc) > 300
            or any(unicodedata.category(c)[0] == "C" or unicodedata.category(c) in ("Zl", "Zp") for c in desc)):
        return "«descripcion» debe ser texto de una línea de hasta 300 caracteres, sin caracteres de control"
    for campo in ("emitida_en", "vence_en"):
        try:
            _fecha(d[campo], campo)
        except ValueError as e:
            return str(e)
    return None


# ── verificación de la firma con ssh-keygen ──────────────────────────────────
def ssh_keygen_disponible() -> bool:
    return shutil.which("ssh-keygen") is not None


def localizar_ssh_keygen() -> str | None:
    """Ayuda para la CONFIGURACIÓN inicial: ruta absoluta del ssh-keygen del PATH actual. El resultado debe
    fijarse (y, mejor, acompañarse de su SHA-256) en la configuración del verificador; la verificación
    nunca busca el binario por PATH, porque un archivo falso antepuesto en el PATH aceptaría cualquier firma."""
    ruta = shutil.which("ssh-keygen")
    return str(Path(ruta).resolve()) if ruta else None


def _validar_binario(ssh_keygen, sha256) -> str | None:
    """None si `ssh_keygen` es una ruta absoluta a un ejecutable llamado ssh-keygen (y, si se da, con ese SHA-256)."""
    try:
        if not isinstance(ssh_keygen, (str, Path)) or not str(ssh_keygen):
            return "falta la ruta absoluta de ssh-keygen (configuración del verificador)"
        ruta = Path(ssh_keygen)
        if not ruta.is_absolute():
            return "la ruta de ssh-keygen debe ser absoluta (no se busca en el PATH)"
        if ruta.name.casefold() not in _BINARIO:
            return "la ruta configurada no es un ejecutable ssh-keygen (se rechazan .bat, .cmd y otros nombres)"
        if not ruta.is_file():
            return "el ssh-keygen configurado no existe"
        if sha256 is not None:
            if not isinstance(sha256, str) or not _HASH.fullmatch(sha256.strip().lower()):
                return "ssh_keygen_sha256 no es un SHA-256 hexadecimal"
            if hash_de_archivo(ruta) != sha256.strip().lower():
                return "el ssh-keygen no coincide con el SHA-256 fijado"
    except (OSError, ValueError):
        return "no se pudo comprobar el ssh-keygen configurado"
    return None


def _verificar_firma(ssh_keygen: str, documento_bytes: bytes, firma: str, firmantes: bytes, aprobador: str) -> str | None:
    """None si la firma es válida para `aprobador` según `firmantes`; si no, el motivo. Nunca lanza.

    Además del código de salida exige la línea exacta que imprime ssh-keygen cuando verifica:
    `Good "botops-aprobacion" signature for <aprobador> with <tipo> key SHA256:<huella>`.
    Tras ejecutar, vuelve a leer la copia temporal de los firmantes y de la firma: si cambiaron durante la
    verificación (otro proceso del mismo usuario), se rechaza. Reduce la ventana, no la elimina (ADR 0016)."""
    tmp = None
    try:
        tmp = tempfile.mkdtemp(prefix="botops-aprob-")
        f_firma, f_firmantes = Path(tmp, "documento.sig"), Path(tmp, "firmantes")
        f_firma.write_bytes(firma.encode("ascii").replace(b"\r\n", b"\n"))
        f_firmantes.write_bytes(firmantes)  # copia: lo verificado es lo que se hasheó/leyó
        hash_firma = hash_de_bytes(f_firma.read_bytes())
        r = subprocess.run(
            [ssh_keygen, "-Y", "verify", "-f", str(f_firmantes), "-I", aprobador, "-n", NAMESPACE, "-s", str(f_firma)],
            input=documento_bytes, capture_output=True, timeout=TIEMPO_SSH_KEYGEN_S, shell=False, check=False)
        if (hash_de_bytes(f_firmantes.read_bytes()) != hash_de_bytes(firmantes)
                or hash_de_bytes(f_firma.read_bytes()) != hash_firma):
            return "los firmantes o la firma cambiaron mientras se verificaba; se rechaza"
        if r.returncode != 0:
            return "firma inválida o de una clave no autorizada para ese aprobador"
        esperado = re.compile(_SALIDA_BUENA.format(ns=re.escape(NAMESPACE), aprobador=re.escape(aprobador)))
        lineas = r.stdout.decode("utf-8", errors="replace").splitlines()
        if not any(esperado.fullmatch(linea) for linea in lineas):
            return "ssh-keygen no confirmó la firma con el dominio y el aprobador esperados"
        return None
    except Exception:  # noqa: BLE001 - cualquier fallo del entorno se traduce en rechazo, nunca en excepción
        return "no se pudo verificar la firma"
    finally:
        if tmp:
            try:
                shutil.rmtree(tmp, ignore_errors=True)
            except Exception:  # noqa: BLE001 - la limpieza nunca cambia el resultado
                pass


# ── verificación completa y consumo ──────────────────────────────────────────
def verificar_y_consumir(
    documento_bytes: bytes,
    firma: str,
    *,
    cliente: str,
    accion: str,
    artefacto: bytes,
    firmantes: str | Path,
    registro: str | Path,
    ahora: datetime,
    aprobadores,
    huella_firmantes: str,
    ssh_keygen: str | Path,
    ssh_keygen_sha256: str | None = None,
    consumir: bool = True,
) -> Verificacion:
    """Decide si hay una aprobación válida para ejecutar `accion` de `cliente` sobre `artefacto`.

    documento_bytes / firma  los dos archivos que produjo la persona (solicitud y .sig).
    cliente, accion          los de la ejecución real (no los del documento).
    artefacto                los bytes exactos que se van a ejecutar/publicar; se hashean aquí.
    firmantes                archivo «allowed_signers» con las claves públicas autorizadas.
    registro                 carpeta de nonces consumidos (un archivo por nonce, creación exclusiva).
    aprobadores              OBLIGATORIO: conjunto no vacío de nombres que la política del cliente admite.
    huella_firmantes         OBLIGATORIO: SHA-256 esperado del archivo de firmantes, fijado por un canal que
                             el agente no controle (p. ej. el entorno del servidor): ver ADR 0016 §Límites.
    ssh_keygen               OBLIGATORIO: ruta ABSOLUTA del ejecutable ssh-keygen fijada por configuración;
                             nunca se busca en el PATH.
    ssh_keygen_sha256        (recomendado) SHA-256 esperado de ese ejecutable.
    consumir=False           solo comprueba (simulación); NO sirve para autorizar una ejecución.

    Sin `aprobadores`, `huella_firmantes` o `ssh_keygen` válidos se rechaza (nunca falla abierto).
    El nonce se consume AQUÍ, como último paso y de forma atómica, antes de ejecutar nada. Si la
    ejecución falla después, hace falta una aprobación nueva (falla hacia el lado seguro).
    """
    if ahora.tzinfo is None:
        raise ErrorAprobacion("ahora debe llevar zona horaria")
    if not isinstance(documento_bytes, (bytes, bytearray)) or not isinstance(firma, str):
        return _no("documento o firma con tipo inválido")
    documento_bytes = bytes(documento_bytes)
    if not documento_bytes or len(documento_bytes) > MAX_DOCUMENTO:
        return _no("documento vacío o demasiado grande")
    if not firma.strip() or len(firma) > MAX_FIRMA:
        return _no("firma ausente o demasiado grande")
    if not firma.isascii():
        return _no("la firma debe ser texto ASCII")
    if not isinstance(artefacto, (bytes, bytearray)) or len(artefacto) > MAX_ARTEFACTO:
        return _no("artefacto con tipo o tamaño inválido")
    if (isinstance(aprobadores, (str, bytes)) or not isinstance(aprobadores, (set, frozenset, list, tuple))
            or not aprobadores or not all(isinstance(x, str) for x in aprobadores)):
        return _no("faltan los aprobadores admitidos por la política del cliente (obligatorios)")
    if not isinstance(huella_firmantes, str) or not _HASH.fullmatch(huella_firmantes.strip().lower()):
        return _no("falta la huella SHA-256 fijada de los firmantes (obligatoria)")
    error = _validar_binario(ssh_keygen, ssh_keygen_sha256)
    if error:
        return _no(error)

    # 1. Forma estricta: JSON sin duplicados, solo los campos esperados, serialización canónica exacta.
    try:
        d = json.loads(documento_bytes.decode("utf-8"), object_pairs_hook=_sin_duplicados,
                       parse_constant=_rechazar_constante)
    except (UnicodeDecodeError, ValueError, RecursionError):
        return _no("documento malformado (no es JSON válido y estricto)")
    error = _validar_forma(d)
    if error:
        return _no(f"documento inválido: {error}")
    if documento_bytes != canonico(d) + b"\n":
        return _no("el documento no está en forma canónica")

    # 2. Firmantes autorizados: deben ser exactamente el archivo cuya huella se fijó.
    try:
        ruta_firmantes = Path(firmantes)
        if not ruta_firmantes.is_file() or ruta_firmantes.stat().st_size > MAX_FIRMANTES:
            return _no("no hay archivo de firmantes autorizados (o es demasiado grande)")
        bytes_firmantes = ruta_firmantes.read_bytes()
    except (OSError, ValueError):
        return _no("no se pudo leer el archivo de firmantes autorizados")
    if hash_de_bytes(bytes_firmantes) != huella_firmantes.strip().lower():
        return _no("el archivo de firmantes no coincide con la huella fijada")

    # 3. Firma: solo se confía en el contenido después de comprobarla.
    if d["aprobador"] not in aprobadores:
        return _no("el aprobador no está admitido por la política del cliente")
    error = _verificar_firma(str(ssh_keygen), documento_bytes, firma, bytes_firmantes, d["aprobador"])
    if error:
        return _no(error)

    # 4. Ligadura a la ejecución real: cliente, acción, artefacto.
    if d["cliente"] != cliente:
        return _no("la aprobación es de otro cliente")
    if d["accion"] != accion:
        return _no("la aprobación es de otra acción")
    if d["hash_artefacto"] != hash_de_bytes(bytes(artefacto)):
        return _no("el artefacto cambió desde que se aprobó (el hash no coincide)")

    # 5. Fechas: coherentes, vigencia acotada, vigente ahora.
    emitida, vence = _fecha(d["emitida_en"], "emitida_en"), _fecha(d["vence_en"], "vence_en")
    if vence <= emitida:
        return _no("fechas incoherentes: vence_en no es posterior a emitida_en")
    if vence - emitida > VIGENCIA_MAXIMA:
        return _no(f"vigencia excesiva: más de {int(VIGENCIA_MAXIMA.total_seconds() // 3600)} h")
    if ahora + TOLERANCIA_RELOJ < emitida:
        return _no("la aprobación aún no está vigente")
    if ahora >= vence:
        return _no("la aprobación está vencida")

    # 6. Uso único: consumir el nonce (atómico) como último paso.
    if consumir:
        error = _consumir(Path(registro), d, ahora)
        if error:
            return _no(error)
    return Verificacion(True, "aprobación válida" + (" y consumida" if consumir else " (sin consumir)"), d)


def _consumir(carpeta: Path, d: dict, ahora: datetime) -> str | None:
    """Crea `<nonce>.json` con creación exclusiva: solo un proceso o hilo puede ganar.
    Solo-anexar: nunca se modifica ni se borra un registro."""
    try:
        carpeta.mkdir(parents=True, exist_ok=True)
        ruta = carpeta / f"{d['nonce']}.json"  # el nonce ya se validó como 32 hex: sin rutas
        try:
            fd = os.open(ruta, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError:
            return "la aprobación ya fue usada (nonce consumido)"
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"nonce": d["nonce"], "cliente": d["cliente"], "accion": d["accion"],
                       "hash_artefacto": d["hash_artefacto"], "aprobador": d["aprobador"],
                       "consumida_en": _iso(ahora)}, f, ensure_ascii=True, sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
    except (OSError, ValueError) as e:
        return f"no se pudo registrar el consumo de la aprobación ({type(e).__name__}); no se ejecuta"
    return None


# ── CLI para la persona ──────────────────────────────────────────────────────
def resumen_para_persona(documento_bytes: bytes, artefacto: bytes | None = None) -> str:
    try:
        d = json.loads(documento_bytes.decode("utf-8"), object_pairs_hook=_sin_duplicados,
                       parse_constant=_rechazar_constante)
    except (UnicodeDecodeError, ValueError):
        raise ErrorAprobacion("la solicitud está malformada") from None
    error = _validar_forma(d)
    if error:
        raise ErrorAprobacion(error)
    lineas = [
        f"Cliente:      {d['cliente']}",
        f"Acción:       {d['accion']}",
        f"Aprobador:    {d['aprobador']}",
        f"Hash SHA-256: {d['hash_artefacto']}",
        f"Emitida:      {d['emitida_en']}",
        f"Vence:        {d['vence_en']}",
        f"Nonce:        {d['nonce']}",
        f"Descripción:  {d['descripcion'] or '(sin descripción; la descripción no es lo que se firma como alcance, lo es el hash)'}",
    ]
    if artefacto is not None:
        coincide = hash_de_bytes(artefacto) == d["hash_artefacto"]
        lineas.append("Artefacto:    " + ("el hash COINCIDE con el archivo indicado" if coincide
                                           else "el hash NO COINCIDE con el archivo indicado: no firmes"))
    return "\n".join(lineas)


def _principal(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Prepara y muestra solicitudes de aprobación (ADR 0016)")
    sub = ap.add_subparsers(dest="orden", required=True)
    s = sub.add_parser("solicitar", help="genera la solicitud canónica que la persona firmará")
    s.add_argument("--cliente", required=True)
    s.add_argument("--accion", required=True)
    s.add_argument("--artefacto", required=True, help="archivo exacto que se aprobará")
    s.add_argument("--aprobador", required=True)
    s.add_argument("--descripcion", default="")
    s.add_argument("--vigencia-min", type=int, default=int(VIGENCIA_PREDETERMINADA.total_seconds() // 60))
    s.add_argument("--salida", required=True)
    m = sub.add_parser("mostrar", help="muestra lo que se va a firmar")
    m.add_argument("solicitud")
    m.add_argument("--artefacto")
    a = ap.parse_args(argv)
    try:
        if a.orden == "solicitar":
            destino = Path(a.salida)
            if destino.exists():
                raise ErrorAprobacion("la salida ya existe; no se sobrescribe")
            datos = crear_solicitud(a.cliente, a.accion, Path(a.artefacto).read_bytes(), a.aprobador,
                                    datetime.now(timezone.utc), a.descripcion, timedelta(minutes=a.vigencia_min))
            destino.write_bytes(datos)
            print(resumen_para_persona(datos, Path(a.artefacto).read_bytes()))
            print(f"\nSolicitud escrita en {destino}. Revísala y fírmala TÚ en tu terminal "
                  f"(ssh-keygen -Y sign -n {NAMESPACE} ...).")
        else:
            print(resumen_para_persona(Path(a.solicitud).read_bytes(),
                                       Path(a.artefacto).read_bytes() if a.artefacto else None))
    except (ErrorAprobacion, OSError, ValueError, OverflowError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(_principal())
