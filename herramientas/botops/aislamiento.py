"""Aislamiento entre clientes: rutas, políticas y credenciales."""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
_ID_VALIDO = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


class ErrorAislamiento(Exception):
    pass


def validar_id(cliente: str) -> str:
    if not isinstance(cliente, str) or not _ID_VALIDO.match(cliente) or cliente.startswith("_"):
        raise ErrorAislamiento(f"id de cliente inválido: {cliente!r}")
    return cliente


def carpeta_cliente(cliente: str, raiz: Path = RAIZ) -> Path:
    return (Path(raiz) / "clientes" / validar_id(cliente)).resolve()


def ruta_cliente(cliente: str, relativa: str, raiz: Path = RAIZ) -> Path:
    """Resuelve `relativa` dentro de la carpeta del cliente; rechaza salidas."""
    base = carpeta_cliente(cliente, raiz)
    destino = (base / relativa).resolve()
    if destino != base and base not in destino.parents:
        raise ErrorAislamiento(f"la ruta '{relativa}' sale de la carpeta de '{cliente}'")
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
