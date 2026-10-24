"""Guardia para SIESA: solo consultas con nombre, parametrizadas y de solo lectura.

No existe ninguna función que acepte SQL arbitrario. La IA elige un `nombre`
de la lista permitida y aporta parámetros tipados; el SQL lo escribe y revisa
una persona en conectores/siesa/consultas-permitidas.json.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

_PROHIBIDAS = re.compile(
    r"(?i)\b(insert|update|delete|merge|drop|alter|create|truncate|exec|execute|grant|revoke|into|xp_\w+|sp_\w+)\b"
)
_TIPOS = {"int": int, "str": str, "fecha": str}
_FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ErrorSiesa(Exception):
    pass


def validar_sql_plantilla(sql: str) -> None:
    s = sql.strip()
    if not re.match(r"(?i)^(select|with)\b", s):
        raise ErrorSiesa("la consulta permitida debe empezar por SELECT o WITH")
    if ";" in s or "--" in s or "/*" in s:
        raise ErrorSiesa("la consulta permitida no puede tener ';' ni comentarios")
    if _PROHIBIDAS.search(s):
        raise ErrorSiesa("la consulta permitida contiene una palabra de escritura o ejecución")


def cargar_permitidas(ruta: Path) -> dict:
    with open(ruta, encoding="utf-8") as f:
        consultas = json.load(f)["consultas"]
    for nombre, c in consultas.items():
        validar_sql_plantilla(c["sql"])
        if c["sql"].count("?") != len(c.get("parametros", {})):
            raise ErrorSiesa(f"'{nombre}': marcadores '?' y parámetros no coinciden")
    return consultas


def preparar(consultas: dict, nombre: str, parametros: dict) -> tuple[str, list]:
    """Devuelve (sql, valores) listos para un driver con parámetros enlazados."""
    if nombre not in consultas:
        raise ErrorSiesa(f"consulta '{nombre}' no está en la lista permitida")
    definicion = consultas[nombre]["parametros"]
    if set(parametros) != set(definicion):
        raise ErrorSiesa(f"parámetros esperados {sorted(definicion)}, recibidos {sorted(parametros)}")
    valores = []
    for clave, tipo in definicion.items():  # orden de la definición = orden de '?'
        valor = parametros[clave]
        if type(valor) is not _TIPOS[tipo]:
            raise ErrorSiesa(f"'{clave}' debe ser {tipo}")
        if tipo == "fecha" and not _FECHA.match(valor):
            raise ErrorSiesa(f"'{clave}' debe tener formato AAAA-MM-DD")
        if tipo == "str" and len(valor) > 64:
            raise ErrorSiesa(f"'{clave}' excede 64 caracteres")
        valores.append(valor)
    return consultas[nombre]["sql"], valores
