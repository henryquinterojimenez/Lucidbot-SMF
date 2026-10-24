"""Origen de secretos intercambiable (ADR 0009).

Los conectores piden credenciales solo a través de aislamiento.credencial(),
que consulta un proveedor con interfaz `get(clave, defecto=None)`. Hoy el
proveedor es: variables del proceso y, si faltan, el archivo `.env` local.
Un gestor de secretos futuro se añade como otro proveedor sin tocar agentes,
conectores ni reglas de negocio.

Los valores nunca se registran ni se devuelven en mensajes de error.
"""
from __future__ import annotations

import os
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
