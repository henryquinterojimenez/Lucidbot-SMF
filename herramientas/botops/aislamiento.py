"""Aislamiento entre clientes: rutas, políticas y credenciales."""
from __future__ import annotations

import json
import os
import re
import stat
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
_ID_VALIDO = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")  # se usa con fullmatch: con match y «$», «alfa\n» pasaba
# «comun» es el ámbito interno del supervisor y de la política, nunca un cliente.
_IDS_RESERVADOS = {"comun"}
# Segmento de ruta admitido: ASCII sin espacios, «~» (nombres cortos 8.3), «:» (unidad o flujo alterno),
# «$», comodines ni controles. Lo que no encaja se rechaza (cierre por defecto).
_SEGMENTO = re.compile(r"[A-Za-z0-9_.-]+")
# Nombres de dispositivo de Windows, con o sin extensión (CONIN$ y CONOUT$ ya caen por el «$»).
_DISPOSITIVO = re.compile(r"(?i)(con|prn|aux|nul|com[0-9]|lpt[0-9]|conin\$|conout\$|clock\$)(\..*)?")
# Etiquetas de reparse «sustituto de nombre» (junction 0xA0000003, symlink 0xA000000C…): bit 0x20000000.
_SUSTITUTO_NOMBRE = 0x20000000

# Rutas que ninguna tarea declara, ni directamente ni con una carpeta que las contenga («*» = un segmento
# cualquiera). Fuente única: la aplica ruta_de_tarea() y, a través de ella, el supervisor.
RESERVADOS = (".claude/settings.json", ".claude/settings.local.json", "tareas/supervisor/estado.json",
              "clientes/*/politica.json", "clientes/*/privado")
# Recursos comunes que puede declarar una tarea, además de la carpeta de su propio cliente.
COMUNES_CLIENTE = ("docs", "tareas", "herramientas", "pruebas", "conectores", "conocimiento")
COMUNES_COMUN = COMUNES_CLIENTE + ("motores", ".claude", "clientes/_plantilla", "AGENTS.md", "CLAUDE.md",
                                   "README.md", ".gitignore", ".gitattributes")


class ErrorAislamiento(Exception):
    pass


def validar_id(cliente: str) -> str:
    if (not isinstance(cliente, str) or not _ID_VALIDO.fullmatch(cliente) or cliente.startswith("_")
            or cliente in _IDS_RESERVADOS):
        raise ErrorAislamiento(f"id de cliente inválido: {cliente!r}")
    return cliente


def segmentos_relativos(ruta) -> list[str]:
    """Segmentos de una ruta relativa sin ambigüedad (separador / o \\; una / final marca una carpeta).
    Rechaza absolutas, UNC, espacio de nombres NT (\\\\?\\, \\\\.\\, \\??\\), relativas a unidad (C:x), flujos
    alternos, «.», «..», segmentos vacíos, nombres que Windows recorta (punto final), nombres cortos 8.3,
    nombres de dispositivo (CON, NUL, CONIN$…), controles y cualquier carácter fuera de [A-Za-z0-9_.-]."""
    if not isinstance(ruta, str) or not ruta:
        raise ErrorAislamiento(f"ruta inválida: {ruta!r}")
    texto = ruta.replace("\\", "/")
    if texto.endswith("/"):
        texto = texto[:-1]
    segmentos = texto.split("/")
    for s in segmentos:
        if not _SEGMENTO.fullmatch(s) or s in (".", "..") or s.endswith(".") or _DISPOSITIVO.fullmatch(s):
            raise ErrorAislamiento(f"ruta no admitida: {ruta!r} (segmento {s!r})")
    return segmentos


def es_enlace(ruta: Path) -> bool:
    """True si `ruta` es un enlace simbólico, una junction u otro punto de reparse que redirige el nombre.
    Una ruta inexistente no es un enlace. Si no se puede comprobar, falla (cierre por defecto)."""
    try:
        st = os.lstat(ruta)
    except (FileNotFoundError, NotADirectoryError):
        return False
    except (OSError, ValueError):
        raise ErrorAislamiento(f"no se pudo comprobar {Path(ruta).name!r}") from None
    if stat.S_ISLNK(st.st_mode) or getattr(st, "st_reparse_tag", 0) & _SUSTITUTO_NOMBRE:
        return True
    isjunction = getattr(os.path, "isjunction", None)  # Python 3.12+; si no existe basta st_reparse_tag
    return bool(isjunction and isjunction(ruta))


def sin_enlace_duro(ruta: Path) -> Path:
    """Falla si `ruta` es un archivo con más de un enlace duro: puede ser a la vez un archivo de otro
    cliente y realpath no lo detecta."""
    try:
        st = os.lstat(ruta)
    except (FileNotFoundError, NotADirectoryError):
        return Path(ruta)
    except (OSError, ValueError):
        raise ErrorAislamiento(f"no se pudo comprobar {Path(ruta).name!r}") from None
    if stat.S_ISREG(st.st_mode) and st.st_nlink > 1:
        raise ErrorAislamiento(f"el archivo {Path(ruta).name!r} tiene varios enlaces duros")
    return Path(ruta)


def sin_enlaces_en_ruta(base: Path, segmentos: list[str]) -> Path:
    """Recorre base/seg1/…/segN y falla si algún tramo existente es un enlace o junction, o si la ruta
    efectiva (realpath) no coincide con la escrita. No comprueba `base` ni lo que hay por encima: es la
    raíz de confianza que da quien llama."""
    actual = Path(base)
    for s in segmentos:
        actual = actual / s
        if es_enlace(actual):
            raise ErrorAislamiento(f"la ruta pasa por un enlace o junction: {'/'.join(segmentos)!r}")
    try:
        efectiva = os.path.relpath(os.path.realpath(actual), os.path.realpath(base))
    except (OSError, ValueError):
        raise ErrorAislamiento(f"ruta no resoluble: {'/'.join(segmentos)!r}") from None
    if efectiva.replace("\\", "/").lower() != "/".join(segmentos).lower():
        raise ErrorAislamiento(f"la ruta efectiva no coincide con la declarada: {'/'.join(segmentos)!r}")
    return actual


def recorrer_sin_enlaces(carpeta: Path, omitir=("__pycache__",)):
    """Archivos regulares bajo `carpeta`, sin seguir enlaces. Si encuentra un enlace simbólico, una junction
    o algo que no es archivo ni carpeta, falla en vez de saltarlo (así una huella no ignora en silencio un
    cambio). Los enlaces duros los comprueba quien lee cada archivo, con sin_enlace_duro()."""
    try:
        entradas = sorted(os.scandir(carpeta), key=lambda e: e.name)
    except OSError:
        raise ErrorAislamiento(f"no se pudo recorrer {Path(carpeta).name!r}") from None
    for e in entradas:
        ruta = Path(e.path)
        if es_enlace(ruta):
            raise ErrorAislamiento(f"hay un enlace o junction en una carpeta recorrida: {e.name!r}")
        if e.is_dir(follow_symlinks=False):
            if e.name not in omitir:
                yield from recorrer_sin_enlaces(ruta, omitir)
        elif e.is_file(follow_symlinks=False):
            yield ruta
        else:
            raise ErrorAislamiento(f"entrada que no es archivo ni carpeta: {e.name!r}")


def _cubre(partes: list[str], patron: str) -> bool:
    """True si la ruta y el patrón se contienen (uno es prefijo del otro), sin distinguir mayúsculas."""
    return all(a == "*" or a == b for a, b in zip(patron.lower().split("/"), partes))


def ruta_de_tarea(cliente: str, ruta, raiz: Path = RAIZ) -> str:
    """Comprueba que una tarea de `cliente` («comun» o un id) puede declarar `ruta` y la devuelve normalizada
    (con /; conserva la / final de una carpeta). Fuera de la carpeta de su cliente solo valen los recursos
    comunes permitidos; nunca un reservado ni una carpeta que lo contenga; ningún tramo puede ser un enlace,
    y una carpeta declarada no puede contener enlaces ni archivos con varios enlaces duros."""
    if cliente != "comun":
        validar_id(cliente)
    segmentos = segmentos_relativos(ruta)
    partes = [s.lower() for s in segmentos]
    for patron in RESERVADOS:
        if _cubre(partes, patron):
            raise ErrorAislamiento(f"{ruta!r} es o contiene un archivo reservado ({patron})")
    if partes[0] == "clientes" and partes[1:2] != ["_plantilla"]:
        if cliente == "comun":
            raise ErrorAislamiento("una tarea «comun» no declara archivos de un cliente: declara su cliente")
        if len(partes) < 3:
            raise ErrorAislamiento("no se declara la carpeta de un cliente entera; declara archivos o subcarpetas")
        if partes[1] != cliente:
            raise ErrorAislamiento(f"una tarea de {cliente!r} no declara archivos de clientes/{partes[1]}")
        carpeta_cliente(cliente, raiz)  # ni clientes/ ni clientes/<id> pueden ser enlaces
    else:
        permitidos = COMUNES_COMUN if cliente == "comun" else COMUNES_CLIENTE
        if not any(len(partes) >= x.count("/") + 1 and _cubre(partes, x) for x in permitidos):
            raise ErrorAislamiento(f"{'/'.join(segmentos)!r} no es un recurso permitido para {cliente!r}")
    destino = sin_enlaces_en_ruta(Path(raiz), segmentos)
    if destino.is_dir():
        for archivo in recorrer_sin_enlaces(destino):
            sin_enlace_duro(archivo)
    else:
        sin_enlace_duro(destino)
    return "/".join(segmentos) + ("/" if ruta.replace("\\", "/").endswith("/") else "")


def carpeta_cliente(cliente: str, raiz: Path = RAIZ) -> Path:
    """Carpeta del cliente. Falla si clientes/ o clientes/<id> es un enlace o junction (por ejemplo hacia
    la carpeta de otro cliente)."""
    sin_enlaces_en_ruta(Path(raiz), ["clientes", validar_id(cliente)])
    return (Path(raiz) / "clientes" / cliente).resolve()


def ruta_cliente(cliente: str, relativa: str, raiz: Path = RAIZ) -> Path:
    """Resuelve `relativa` dentro de la carpeta del cliente; rechaza salidas, formas de ruta ambiguas
    (segmentos_relativos), tramos que son enlaces o junctions y archivos con varios enlaces duros."""
    base = carpeta_cliente(cliente, raiz)
    destino = sin_enlaces_en_ruta(base, segmentos_relativos(relativa)).resolve()
    if destino != base and base not in destino.parents:
        raise ErrorAislamiento(f"la ruta '{relativa}' sale de la carpeta de '{cliente}'")
    sin_enlace_duro(destino)
    return destino


def cargar_politica(cliente: str, raiz: Path = RAIZ) -> dict:
    ruta = carpeta_cliente(cliente, raiz) / "politica.json"
    with open(ruta, encoding="utf-8") as f:
        politica = json.load(f)
    if politica.get("cliente") != cliente:
        raise ErrorAislamiento(
            f"politica.json declara cliente {politica.get('cliente')!r}, se esperaba {cliente!r}"
        )
    return politica


def credencial(politica: dict, nombre: str, entorno: dict | None = None) -> str:
    """Lee una credencial SOLO con el prefijo del cliente (p. ej. MIFUTURO_)."""
    if entorno is None:
        from .secretos import proveedor_por_defecto  # import diferido: secretos importa este módulo
        entorno = proveedor_por_defecto()
    prefijo = politica.get("prefijo_entorno", "")
    if not prefijo or not prefijo.endswith("_"):
        raise ErrorAislamiento("la política no define un prefijo_entorno válido")
    # La clave siempre lleva el prefijo del cliente activo: pedir
    # "OTRO_LUCIDBOT_TOKEN" lee "MIFUTURO_OTRO_LUCIDBOT_TOKEN", nunca la ajena.
    corto = nombre[len(prefijo):] if nombre.startswith(prefijo) else nombre
    clave = prefijo + corto
    valor = entorno.get(clave)
    if not valor:
        raise ErrorAislamiento(f"credencial {clave} no configurada")
    return valor
