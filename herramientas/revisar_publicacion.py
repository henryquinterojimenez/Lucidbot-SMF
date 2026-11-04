"""Revisión local antes de publicar: blobs nuevos de un rango de commits.

  python herramientas/revisar_publicacion.py --desde <hash-publicado> [--hasta HEAD] [--valores]

1. Siempre: revisión por RUTAS y PATRONES (cabeceras de autenticación, asignaciones de claves, bearer,
   claves privadas, teléfonos, correos, cadenas de alta entropía). Es una revisión por patrones: **no
   garantiza** que no haya secretos.
2. Con --valores: busca en cada blob el valor exacto (y sus formas base64 y URL) de cada variable
   listada en `clientes/*/variables-esperadas.json` que esté definida en el entorno de quien ejecuta.
   Imprime solo el NOMBRE de la variable y las rutas; nunca el valor. Se niega a funcionar dentro de una
   sesión de Claude Code (variable CLAUDECODE): lo ejecuta la persona en su propia terminal.
"""
from __future__ import annotations

import argparse
import base64
import json
import math
import os
import re
import subprocess
import sys
import urllib.parse
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
RUTAS = re.compile(r"(^|/)(\.env(\.|$)|privado/|secretos/|conversaciones/|exportaciones/|respaldos?/"
                   r"|credenciales[^/]*\.json$)|\.(pem|key|p12|pfx)$", re.I)
PATRONES = {
    "cabecera_auth": re.compile(r"(authorization|x-access-token|x-api-key)\s*[:=]\s*['\"]?[A-Za-z0-9._\-]{16,}", re.I),
    "asignacion_clave": re.compile(r"(api[_-]?key|secret|token|password|contrase[ñn]a)\s*[:=]\s*['\"][^'\"\s]{12,}['\"]", re.I),
    "bearer": re.compile(r"bearer\s+[A-Za-z0-9._\-]{20,}", re.I),
    "clave_privada": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "clave_tipo_openai": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    "telefono_co": re.compile(r"(?<!\d)(\+?57)?3\d{9}(?!\d)"),
    "correo": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}


def git(*args, binario=False, raiz=RAIZ):
    r = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=True)
    return r.stdout if binario else r.stdout.decode("utf-8", "replace")


def entropia(s: str) -> float:
    c = Counter(s)
    return -sum(n / len(s) * math.log2(n / len(s)) for n in c.values())


def blobs_nuevos(desde: str, hasta: str, raiz=RAIZ) -> dict[str, str]:
    viejos = {l.split()[2] for l in git("ls-tree", "-r", desde, raiz=raiz).splitlines()}
    nuevos: dict[str, str] = {}
    for c in git("rev-list", f"{desde}..{hasta}", raiz=raiz).split():
        for linea in git("ls-tree", "-r", c, raiz=raiz).splitlines():
            meta, ruta = linea.split("\t", 1)
            _, tipo, sha = meta.split()
            if tipo == "blob" and sha not in viejos:
                nuevos.setdefault(sha, ruta)
    return nuevos


def nombres_de_variables(raiz=RAIZ) -> list[str]:
    nombres = set()
    for f in (raiz / "clientes").glob("*/variables-esperadas.json"):
        try:
            nombres |= set(json.loads(f.read_text(encoding="utf-8")).get("variables", {}))
        except (OSError, ValueError, AttributeError):
            continue
    return sorted(nombres)


def formas(valor: str) -> set[bytes]:
    b = valor.encode("utf-8")
    return {b, base64.b64encode(b), urllib.parse.quote(valor, safe="").encode()} - {b""}


def revisar(desde: str, hasta: str, con_valores: bool, raiz=RAIZ, entorno=os.environ) -> dict:
    nuevos = blobs_nuevos(desde, hasta, raiz)
    salida = {"blobs": len(nuevos), "rutas_sensibles": sorted({r for r in nuevos.values() if RUTAS.search(r)}),
              "patrones": {}, "valores": None}
    contenido = {sha: git("cat-file", "-p", sha, binario=True, raiz=raiz) for sha in nuevos}
    for sha, ruta in nuevos.items():
        texto = contenido[sha].decode("utf-8", "replace")
        conteo = Counter({n: len(rx.findall(texto)) for n, rx in PATRONES.items()})
        conteo["alta_entropia"] = sum(entropia(t) > 4.5 for t in re.findall(r"[A-Za-z0-9+/_\-]{32,}", texto))
        conteo = +conteo
        if conteo:
            salida["patrones"][ruta] = dict(conteo)
    if con_valores:
        salida["valores"] = {}
        for nombre in nombres_de_variables(raiz):
            valor = entorno.get(nombre)
            if not valor or len(valor) < 6:
                salida["valores"][nombre] = "no definida o demasiado corta: no se buscó"
                continue
            rutas = sorted({nuevos[sha] for sha, datos in contenido.items() if any(f in datos for f in formas(valor))})
            salida["valores"][nombre] = rutas or "no encontrada"
    return salida


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Revisión local de publicación (sin imprimir valores)")
    p.add_argument("--desde", required=True)
    p.add_argument("--hasta", default="HEAD")
    p.add_argument("--valores", action="store_true")
    a = p.parse_args(argv)
    if a.valores and os.environ.get("CLAUDECODE"):
        print("revisar_publicacion: --valores no se ejecuta dentro de Claude Code; hazlo en tu propia terminal.",
              file=sys.stderr)
        return 2
    entorno = os.environ
    if a.valores:
        # Mismo origen que el conector: proceso primero y, si BOTOPS_SECRETOS lo permite, el archivo local.
        sys.path.insert(0, str(RAIZ / "herramientas"))
        from botops.secretos import proveedor_por_defecto
        entorno = proveedor_por_defecto(RAIZ)
    r = revisar(a.desde, a.hasta, a.valores, entorno=entorno)
    print(f"Blobs nuevos revisados: {r['blobs']} ({a.desde}..{a.hasta})")
    print("Rutas sensibles:", r["rutas_sensibles"] or "ninguna")
    print("Coincidencias por PATRONES (revisión por patrones: no garantiza ausencia de secretos):")
    for ruta, c in sorted(r["patrones"].items()):
        print(f"  {ruta}: {c}")
    if r["valores"] is not None:
        print("Valores de variables (solo nombres; nunca se imprime un valor):")
        for nombre, res in r["valores"].items():
            print(f"  {nombre}: {res}")
    return 1 if r["rutas_sensibles"] or (r["valores"] and any(isinstance(v, list) for v in r["valores"].values())) else 0


if __name__ == "__main__":
    sys.exit(main())
