"""Origen de secretos intercambiable (ADR 0009).

Los conectores piden credenciales solo a través de aislamiento.credencial(),
que consulta un proveedor con interfaz `get(clave, defecto=None)`. Hoy el
proveedor es: variables del proceso y, si faltan, el archivo `.env` local.
Un gestor de secretos futuro se añade como otro proveedor sin tocar agentes,
conectores ni reglas de negocio.

Los valores nunca se registran ni se devuelven en mensajes de error.
"""
from __future__ import annotations

import itertools
import json
import os
import re
import urllib.parse
from pathlib import Path

from .aislamiento import RAIZ

ORIGENES = ("entorno", "env")  # BOTOPS_SECRETOS; un gestor futuro se añade aquí


def leer_archivo_env(ruta: Path) -> dict:
    """Lee CLAVE=valor; ignora vacías y comentarios; quita comillas externas."""
    datos: dict = {}
    if not Path(ruta).is_file():
        return datos
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        if linea.startswith("export "):
            linea = linea[len("export "):]
        clave, valor = linea.split("=", 1)
        clave, valor = clave.strip(), valor.strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "'\"":
            valor = valor[1:-1]
        if clave:
            datos[clave] = valor
    return datos


class ProveedorEncadenado:
    """Devuelve el primer valor no vacío de una lista de fuentes (dicts)."""

    def __init__(self, fuentes: list):
        self._fuentes = fuentes

    def get(self, clave: str, defecto=None):
        for fuente in self._fuentes:
            valor = fuente.get(clave)
            if valor:
                return valor
        return defecto


def proveedor_por_defecto(raiz: Path = RAIZ, entorno: dict | None = None) -> ProveedorEncadenado:
    """Proceso primero; `.env` de la raíz solo si BOTOPS_SECRETOS lo permite."""
    entorno = os.environ if entorno is None else entorno
    origen = entorno.get("BOTOPS_SECRETOS", "env")
    if origen not in ORIGENES:
        raise ValueError(f"BOTOPS_SECRETOS desconocido: {origen!r} (válidos: {', '.join(ORIGENES)})")
    fuentes = [entorno]
    if origen == "env":
        fuentes.append(leer_archivo_env(Path(raiz) / ".env"))
    return ProveedorEncadenado(fuentes)


# ── Presencia y formato de las credenciales de un cliente (T-20261025-16) ──────────────────────────
# Catálogo: clientes/<id>/variables-esperadas.json (solo nombres y formato; un nombre que .gitignore no excluye). El resultado lleva
# nombres, booleanos y motivos; nunca valores ni fragmentos de ellos.
_DE_EJEMPLO = re.compile(r"(?i)ficticio|reemplazar|changeme|example|ejemplo|placeholder|xxx|<|>")


def _problema_token(valor: str) -> str | None:
    if re.search(r"\s", valor):
        return "contiene espacios o saltos de línea"
    if _DE_EJEMPLO.search(valor):
        return "parece un valor de ejemplo"
    if len(valor) < 16:
        return "demasiado corto para una credencial (menos de 16 caracteres)"
    return None


def _problema_url(valor: str, spec: dict, valores: dict) -> str | None:
    try:
        u = urllib.parse.urlsplit(valor)
    except ValueError:
        return "no es una URL válida"
    if u.scheme != "https":
        return "no usa https"
    if u.username or u.password:
        return "lleva credenciales dentro de la URL"
    if spec.get("host") and (u.hostname or "").lower() != spec["host"]:
        return "el host no es el esperado"
    if spec.get("ruta") and u.path.rstrip("/") != spec["ruta"].rstrip("/"):
        return "la ruta no es la esperada"
    consulta = urllib.parse.parse_qs(u.query)
    for parametro, otra in (spec.get("consulta_igual_a") or {}).items():
        if consulta.get(parametro, [None])[0] != valores.get(otra):
            return f"el parámetro {parametro} no coincide con {otra}"
    return None


def estado_credenciales(cliente: str, raiz: Path = RAIZ, proveedor=None) -> dict:
    """Qué variables del catálogo del cliente están presentes y si su formato es válido, leídas con el
    proveedor de secretos existente. Solo admite nombres con el prefijo del cliente (aislamiento): no
    lee las de otros clientes ni las del correo. No conecta con nada."""
    from .aislamiento import cargar_politica, carpeta_cliente
    prefijo = cargar_politica(cliente, raiz).get("prefijo_entorno") or ""
    if not re.fullmatch(r"[A-Z][A-Z0-9]*_", prefijo):  # como aislamiento.credencial: sin prefijo no hay aislamiento
        raise ValueError("la política no define un prefijo_entorno válido")
    catalogo = json.loads((carpeta_cliente(cliente, raiz) / "variables-esperadas.json").read_text(encoding="utf-8"))
    if catalogo.get("cliente") != cliente:
        raise ValueError("el catálogo de credenciales declara otro cliente")
    variables = catalogo["variables"]
    ajenas = [n for n in variables if not n.startswith(prefijo)]
    if ajenas:
        raise ValueError(f"el catálogo nombra variables sin el prefijo {prefijo}: {', '.join(ajenas)}")
    proveedor = proveedor if proveedor is not None else proveedor_por_defecto(raiz)
    valores = {n: proveedor.get(n) for n in variables}
    salida = {}
    for nombre, spec in variables.items():
        valor, problema = valores[nombre], None
        if valor and spec.get("formato") == "token":
            problema = _problema_token(valor)
        elif valor and spec.get("formato") == "url_https":
            problema = _problema_url(valor, spec, valores)
        elif valor and spec.get("formato") == "entero" and not valor.isdigit():
            problema = "no es un número entero"
        salida[nombre] = {"presente": bool(valor), "formato": ("ok" if not problema else problema) if valor else None,
                          "tipo": spec["tipo"], "servicio": spec.get("servicio"),
                          "requerida_por": spec.get("requerida_por", []), "uso": spec.get("uso")}
    # Un mismo secreto en dos variables: se informa por nombre (se compara en memoria, no se muestra).
    sensibles = [n for n, s in variables.items() if s["tipo"] in ("secreto", "desconocida") and valores[n]]
    for a, b in itertools.combinations(sensibles, 2):
        if valores[a] == valores[b]:
            salida[a].setdefault("mismo_valor_que", []).append(b)
            salida[b].setdefault("mismo_valor_que", []).append(a)
    return {"cliente": cliente, "prefijo": prefijo, "variables": salida}

