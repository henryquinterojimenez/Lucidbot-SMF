"""Validación y normalización del formato de exportación de conversaciones (P6).

Formato: docs/formato-conversaciones.md («botops-conversaciones-v1»). Hasta resolver U1-U4 y U20
solo se aceptan exportaciones sintéticas: el límite está aquí, en el código (AGENTS.md §2.4), y no
solo en la documentación. Este módulo no lee ni envía nada fuera del diccionario que recibe.
"""
from __future__ import annotations

import re
from datetime import date, datetime

FORMATO = "botops-conversaciones-v1"
ORIGENES = {"panel-lucidbot", "flujo-n8n", "api", "sintetico", "otro"}
CANALES = {"whatsapp", "instagram", "messenger", "web", "telegram", "otro"}
EMISORES = {"contacto", "bot", "humano", "sistema"}
TIPOS = {"texto", "audio", "imagen", "video", "archivo", "plantilla", "ubicacion", "evento", "otro"}
MEDIOS = {"audio", "imagen", "video", "archivo"}
OPORTUNIDADES = {"interes", "pedido_solicitado", "compra_verificada"}
ORIGEN_RESPUESTA = {"ia", "flujo", "plantilla", "desconocido"}
CAMPOS_ADJUNTO = {"tipo", "referencia", "tamano_bytes"}
_ID_CLIENTE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Seudónimo: prefijo de letras minúsculas, guion y un número de hasta 8 dígitos (c-0001, lb-12345678).
# Un teléfono necesita al menos 10 dígitos y no cabe; un nombre no tiene esta forma.
_SEUDONIMO = re.compile(r"^[a-z]{1,6}-\d{1,8}$")


def _es_seudonimo(valor) -> bool:
    return isinstance(valor, str) and bool(_SEUDONIMO.match(valor))


def _en(valor, conjunto) -> bool:
    """Pertenencia segura: una lista u objeto donde se espera texto no lanza excepción."""
    return isinstance(valor, str) and valor in conjunto
# Referencia verificable en el sistema de ventas: «sistema:campo=valor» (siesa:pedido=123).
_EVIDENCIA = re.compile(r"^[a-z0-9-]+:[a-z_]+=[A-Za-z0-9._/-]+$")


def _fecha(valor) -> datetime | None:
    try:
        d = datetime.fromisoformat(str(valor))
    except ValueError:
        return None
    return d if d.tzinfo else None


def _dia(valor) -> date | None:
    try:
        return date.fromisoformat(str(valor))
    except ValueError:
        return None


def validar(datos, permitir_reales: bool = False) -> tuple[list[str], list[str]]:
    """Devuelve (errores, avisos). Con errores el archivo no se usa para auditar.

    permitir_reales=False (por defecto) rechaza toda exportación que no sea sintética. Solo debe
    pasarse True cuando U1-U4 y U20 estén resueltos y registrados.
    """
    errores: list[str] = []
    avisos: list[str] = []
    if not isinstance(datos, dict) or datos.get("formato") != FORMATO:
        return [f"formato distinto de {FORMATO}"], avisos
    exp = datos.get("exportacion")
    if not isinstance(exp, dict):
        errores.append("falta «exportacion»")
        exp = {}
    for campo in ("cliente", "origen", "generado", "zona_horaria", "periodo", "sintetico", "procedencia"):
        if campo not in exp or exp[campo] in (None, ""):
            errores.append(f"exportacion: falta «{campo}»")
    for campo in ("cliente", "origen", "generado", "zona_horaria", "procedencia"):
        if campo in exp and exp[campo] not in (None, "") and not isinstance(exp[campo], str):
            errores.append(f"exportacion: «{campo}» debe ser texto")
    if "cliente" in exp and not _ID_CLIENTE.match(str(exp["cliente"])):
        errores.append("exportacion: «cliente» no es un id válido")
    if "origen" in exp and not _en(exp["origen"], ORIGENES):
        errores.append(f"exportacion: origen «{exp['origen']}» no válido")
    if "generado" in exp and not _fecha(exp["generado"]):
        errores.append("exportacion: «generado» debe ser ISO 8601 con zona horaria")
    if "sintetico" in exp and not isinstance(exp["sintetico"], bool):
        errores.append("exportacion: «sintetico» debe ser true o false")
    elif exp.get("sintetico") is False and not permitir_reales:
        errores.append("exportacion: datos reales; no se procesan hasta resolver U1-U4 y U20")
    periodo = exp.get("periodo")
    if "periodo" in exp:
        desde = _dia(periodo.get("desde")) if isinstance(periodo, dict) else None
        hasta = _dia(periodo.get("hasta")) if isinstance(periodo, dict) else None
        if not desde or not hasta or desde > hasta:
            errores.append("exportacion: «periodo» debe ser {desde, hasta} en AAAA-MM-DD con desde ≤ hasta")
    if exp.get("origen") == "sintetico" and exp.get("sintetico") is False:
        avisos.append("exportacion: origen «sintetico» con sintetico=false")

    vistos = set()
    conversaciones = datos.get("conversaciones")
    if not isinstance(conversaciones, list) or not conversaciones:
        errores.append("no hay conversaciones")
        conversaciones = []
    for i, c in enumerate(conversaciones):
        if not isinstance(c, dict):
            errores.append(f"conversación {i}: no es un objeto")
            continue
        cid = c.get("id_conversacion")
        donde = f"conversación {cid or i}"
        for campo in ("id_conversacion", "canal", "contacto", "mensajes"):
            if campo not in c:
                errores.append(f"{donde}: falta «{campo}»")
        if "id_conversacion" in c and (not isinstance(cid, str) or not cid.strip()):
            errores.append(f"{donde}: id_conversacion vacío o no es texto")
            cid = None
        if cid is not None and cid in vistos:
            errores.append(f"{donde}: id_conversacion repetido")
        vistos.add(cid)
        if "canal" in c and not _en(c["canal"], CANALES):
            errores.append(f"{donde}: canal «{c['canal']}» no válido")
        if "contacto" in c and not _es_seudonimo(c.get("contacto")):
            errores.append(f"{donde}: el contacto debe ser un seudónimo (p. ej. c-0001), no un nombre, teléfono o correo")
        oportunidad = c.get("oportunidad")
        if oportunidad is not None and not _en(oportunidad, OPORTUNIDADES):
            errores.append(f"{donde}: oportunidad «{oportunidad}» no válida")
        if oportunidad == "compra_verificada" and not _EVIDENCIA.match(str(c.get("evidencia_compra") or "")):
            errores.append(f"{donde}: compra_verificada sin evidencia_compra verificable «sistema:campo=valor» "
                           "(un «compré» en el chat no basta)")
        mensajes = c.get("mensajes")
        if "mensajes" in c and (not isinstance(mensajes, list) or not mensajes):
            errores.append(f"{donde}: «mensajes» debe ser una lista con al menos un mensaje")
            continue
        _validar_mensajes(mensajes or [], donde, errores, avisos)
    return errores, avisos


def _validar_mensajes(mensajes: list, donde: str, errores: list, avisos: list) -> None:
    ids: dict = {}
    fechas = []
    for m in mensajes:
        if not isinstance(m, dict):
            errores.append(f"{donde}: un mensaje no es un objeto")
            continue
        mid = m.get("id_mensaje")
        for campo in ("id_mensaje", "fecha", "emisor"):
            if campo not in m:
                errores.append(f"{donde}: mensaje {mid}: falta «{campo}»")
        if "id_mensaje" in m and (not isinstance(mid, str) or not mid.strip()):
            errores.append(f"{donde}: un id_mensaje está vacío o no es texto")
            continue
        if mid in ids:
            if ids[mid] == m:
                avisos.append(f"{donde}: mensaje {mid} duplicado idéntico; se descarta")
            else:
                errores.append(f"{donde}: id_mensaje {mid} repetido con contenido distinto")
            continue
        ids[mid] = m
        fecha = _fecha(m.get("fecha"))
        if "fecha" in m and not fecha:
            errores.append(f"{donde}: mensaje {mid}: «fecha» debe ser ISO 8601 con zona horaria")
        fechas.append(fecha)
        if "emisor" in m and not _en(m["emisor"], EMISORES):
            errores.append(f"{donde}: mensaje {mid}: emisor «{m['emisor']}» no válido")
        tipo = m.get("tipo", "texto")
        if not _en(tipo, TIPOS):
            errores.append(f"{donde}: mensaje {mid}: tipo «{tipo}» no válido")
        if m.get("texto") is not None and not isinstance(m.get("texto"), str):
            errores.append(f"{donde}: mensaje {mid}: «texto» debe ser texto o null")
        adjunto = m.get("adjunto")
        if adjunto is not None:
            if (not isinstance(adjunto, dict) or set(adjunto) - CAMPOS_ADJUNTO
                    or not isinstance(adjunto.get("referencia"), str) or not adjunto["referencia"].strip()
                    or not isinstance(adjunto.get("tipo", ""), str)):
                errores.append(f"{donde}: mensaje {mid}: «adjunto» solo admite {sorted(CAMPOS_ADJUNTO)} "
                               "con una referencia; nunca el contenido del archivo")
        elif _en(tipo, MEDIOS):
            errores.append(f"{donde}: mensaje {mid}: tipo «{tipo}» sin «adjunto» (referencia)")
        if tipo == "texto" and not str(m.get("texto") or "").strip():
            avisos.append(f"{donde}: mensaje {mid}: texto vacío")
        origen = m.get("origen_respuesta")
        if origen is not None and not _en(origen, ORIGEN_RESPUESTA):
            errores.append(f"{donde}: mensaje {mid}: origen_respuesta «{origen}» no válido")
    if None not in fechas and fechas != sorted(fechas):
        avisos.append(f"{donde}: mensajes desordenados; se ordenan por fecha")
    if mensajes and not any(isinstance(m, dict) and m.get("emisor") == "contacto" for m in mensajes):
        avisos.append(f"{donde}: sin mensajes del contacto")


def _texto(m: dict) -> str | None:
    if isinstance(m.get("texto"), str) and m["texto"].strip():
        return m["texto"]
    tipo = m.get("tipo", "texto")
    if tipo == "texto":
        return m.get("texto")
    referencia = (m.get("adjunto") or {}).get("referencia", "sin referencia")
    return f"[{tipo}: {referencia}]"


def normalizar(datos: dict, permitir_reales: bool = False) -> list[dict]:
    """Forma de los datos sintéticos de la auditoría (id, canal, contacto, mensajes[de, texto, t]) con
    los campos que la auditoría necesita además: cliente, oportunidad, evidencia_compra, etiquetas y,
    por mensaje, id, tipo y origen_respuesta. Exige un archivo sin errores."""
    errores, _ = validar(datos, permitir_reales)
    if errores:
        raise ValueError("el archivo tiene errores; no se normaliza: " + "; ".join(errores[:5]))
    cliente = datos["exportacion"]["cliente"]
    salida = []
    for c in datos["conversaciones"]:
        unicos = {}
        for m in c["mensajes"]:
            unicos.setdefault(m["id_mensaje"], m)
        mensajes = sorted(unicos.values(), key=lambda m: _fecha(m["fecha"]))
        conv = {"id": c["id_conversacion"], "cliente": cliente, "canal": c["canal"], "contacto": c["contacto"],
                "mensajes": [{"de": m["emisor"], "texto": _texto(m), "t": m["fecha"], "id": m["id_mensaje"],
                              "tipo": m.get("tipo", "texto"), "origen_respuesta": m.get("origen_respuesta")}
                             for m in mensajes]}
        for campo in ("oportunidad", "evidencia_compra", "etiquetas"):
            if campo in c:
                conv[campo] = c[campo]
        salida.append(conv)
    return salida
