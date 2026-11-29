"""Conector a la API de plataforma de LucidBot con política aplicada en código.

- Solo acepta operaciones presentes en las especificaciones guardadas
  (conocimiento/lucidbot/especificaciones/plataforma-openapi*.json): no se
  inventan endpoints.
- Cada operación se clasifica y pasa por politica.permitir() ANTES de tocar
  la red. Con la etapa actual (nivel ≤ 2) solo las lecturas GET son posibles.
- El token se lee con aislamiento.credencial() (prefijo del cliente) y nunca
  se registra.

Estado: NO probado contra la API real (sin credenciales). Ver
conocimiento/lucidbot/capacidades.md.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

from .aislamiento import RAIZ, credencial
from .politica import Decision, permitir

ESPEC = RAIZ / "conocimiento" / "lucidbot" / "especificaciones" / "plataforma-openapi.json"
# Copia posterior (2026-10-24, S-02 cambió sin subir de versión: +4 operaciones
# /broadcasts). Decisión conservadora: se usa la UNIÓN de ambas copias, así que
# nada de lo ya revisado desaparece y las rutas nuevas quedan reconocidas, pero
# toda operación que no sea GET se clasifica en nivel 3 y se rechaza en la
# etapa actual. Una escritura nueva nunca puede quedar como lectura.
ESPEC_NUEVA = ESPEC.with_name("plataforma-openapi-2026-10-24.json")
ESPECS = (ESPEC, ESPEC_NUEVA)
URL_BASE = "https://panel.lucidbot.co/api"
_METODOS = ("get", "post", "put", "patch", "delete")


class ErrorConector(Exception):
    pass


def clasificar(metodo: str, ruta: str) -> str:
    """Tipo de operación de politica.NIVEL_MINIMO para un endpoint."""
    metodo = metodo.upper()
    if metodo == "GET":
        return "lectura_datos"
    if "/send" in ruta or ruta.endswith("/send_content"):
        return "envio_mensaje"
    if ruta.startswith("/broadcasts") and ruta.endswith("/resend"):
        return "envio_mensaje"  # reenvía una difusión masiva
    # /broadcasts/{id}/cancel y cualquier otra escritura nueva: escritura_externa
    if ruta.startswith("/agents/") or ruta.endswith("/install"):
        return "publicacion"  # cambia el comportamiento del bot
    return "escritura_externa"


def cargar_operaciones(espec: Path | None = None) -> dict[tuple[str, str], str]:
    """Operaciones de `espec`; sin argumento, la unión de ESPECS."""
    operaciones: dict[tuple[str, str], str] = {}
    for archivo in ([espec] if espec is not None else ESPECS):
        with open(archivo, encoding="utf-8") as f:
            rutas = json.load(f)["paths"]
        for ruta, metodos in rutas.items():
            for m in metodos:
                if m in _METODOS:
                    operaciones[(m.upper(), ruta)] = clasificar(m, ruta)
    return operaciones


def _transporte_urllib(metodo, url, cabeceras, cuerpo):  # pragma: no cover - red real
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    req = urllib.request.Request(url, data=datos, headers=cabeceras, method=metodo)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, json.loads(r.read() or b"null")


class ConectorLucidBot:
    def __init__(self, politica: dict, entorno: dict | None = None,
                 transporte=_transporte_urllib, operaciones: dict | None = None):
        self.politica = politica
        self._entorno = entorno
        self._transporte = transporte
        self.operaciones = operaciones if operaciones is not None else cargar_operaciones()

    def autorizar(self, metodo: str, plantilla: str, autorizacion: dict | None = None) -> Decision:
        clave = (metodo.upper(), plantilla)
        if clave not in self.operaciones:
            return Decision(False, f"{metodo} {plantilla} no existe en la especificación")
        # Difusión masiva prohibida en cualquier nivel (ADR 0030): no depende de la etapa global
        # ni de la autorización. Solo se leen las difusiones.
        if clave[0] != "GET" and plantilla.startswith("/broadcasts"):
            return Decision(False, f"{metodo} {plantilla}: difusión masiva prohibida en cualquier nivel")
        return permitir(self.politica, self.operaciones[clave], plantilla, autorizacion)

    def llamar(self, metodo: str, plantilla: str, parametros_ruta: dict | None = None,
               consulta: dict | None = None, cuerpo: dict | None = None,
               autorizacion: dict | None = None):
        decision = self.autorizar(metodo, plantilla, autorizacion)
        if not decision:
            raise ErrorConector(f"bloqueado por política: {decision.motivo}")
        ruta = plantilla
        for k, v in (parametros_ruta or {}).items():
            ruta = ruta.replace("{" + k + "}", urllib.parse.quote(str(v), safe=""))
        if re.search(r"\{\w+\}", ruta):
            raise ErrorConector(f"faltan parámetros de ruta en {ruta}")
        url = URL_BASE + ruta + ("?" + urllib.parse.urlencode(consulta) if consulta else "")
        cabeceras = {
            "X-ACCESS-TOKEN": credencial(self.politica, "LUCIDBOT_TOKEN", self._entorno),
            "Accept": "application/json",
        }
        return self._transporte(metodo.upper(), url, cabeceras, cuerpo)
