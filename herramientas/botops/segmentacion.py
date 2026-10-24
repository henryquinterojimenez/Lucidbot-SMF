"""Segmentación según docs/modelo-comercial.md (tres ejes independientes)."""
from __future__ import annotations

from datetime import date

FUENTES_TRANSACCIONALES = {"siesa", "pago_confirmado"}


def compras_verificadas(eventos: list[dict]) -> list[dict]:
    """Solo cuentan compras con fuente transaccional; nunca las del bot."""
    return [
        e for e in eventos
        if e.get("tipo") == "compra" and e.get("fuente") in FUENTES_TRANSACCIONALES
    ]


def relacion(eventos: list[dict], hoy: date, reglas: dict) -> str:
    compras = sorted(compras_verificadas(eventos), key=lambda e: e["fecha"])
    if not compras:
        return "nuevo"
    if (hoy - compras[-1]["fecha"]).days > reglas["inactivo_dias"]:
        return "inactivo"
    recientes = [c for c in compras if (hoy - c["fecha"]).days <= reglas["ventana_recurrencia_dias"]]
    return "recurrente" if len(recientes) >= reglas["recurrente_compras"] else "nuevo"


def estado_oportunidad(eventos: list[dict]) -> str:
    if compras_verificadas(eventos):
        return "compra_verificada"
    tipos = {e.get("tipo") for e in eventos}
    if "pedido" in tipos:
        return "pedido_solicitado"
    if "interes" in tipos:
        return "interes"
    return "sin_actividad"


def tipo_comercial(contacto: dict) -> str:
    """Solo con evidencia explícita; si no, sin_clasificar."""
    valor = contacto.get("tipo_comercial_erp")
    return valor if valor in ("minorista", "mayorista") else "sin_clasificar"
