"""Motor de cálculo reproducible de indicadores de atención (informe gerencial).

Especificación: metodología del informe gerencial (§2 unidades, §3 esquema minimizado, §4 reglas) y
matriz de indicadores (IDs V01…C01). Código común: no contiene datos de ningún cliente.

Uso:
    python -m herramientas.botops.metricas_atencion --entrada DIR --salida DIR --corte ISO8601
        [--desde 2025-11-01] [--hasta 2026-10-31] [--ventana-sesion-horas 24]

Entrada (DIR): eventos.csv y cobertura.csv (obligatorios); respuestas_humanas.csv, panel_totales.csv y
horario.json (opcionales). Salida: resultados.json y tablas CSV con agregados y seudónimos de asesor.

Seguridad: solo se aceptan las columnas del esquema y seudónimos (c-N, v-N, a-N, e-N). Ante una columna
no prevista o un valor fuera de formato se detiene con un error que nombra fila y columna, nunca el valor.
El módulo no imprime filas ni identificadores de contacto.

Decisiones de implementación (no están en la especificación; se informan en meta.decisiones):
- Un mes cuenta como cubierto solo si la unión de la cobertura de las fuentes de eventos lo cubre entero.
  Un mes cubierto en parte queda sin dato (se lista en meta.meses_cobertura_parcial).
- Si alguna fila trae `conversacion` vacía, todas las filas se agrupan en sesiones (no se mezclan unidades).
- El total de los 12 meses suma solo los meses con dato; `meses_con_dato` dice cuántos son.
- Un indicador de recuento por tipo de evento es «no disponible» si ese tipo no aparece nunca en eventos.csv.
- A09 mide desde el primer evento de la conversación hasta el primer cierre (manual o automático).
- Tiempo hábil no se calcula (solo tiempo calendario), aunque exista horario.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

ZONA = timezone(timedelta(hours=-5))
NOMBRE_ZONA = "America/Bogota"

COLUMNAS_EVENTOS = ("contacto", "conversacion", "canal", "ts", "tipo", "actor", "equipo", "valor", "fuente")
OBLIGATORIAS_EVENTOS = ("contacto", "ts", "tipo", "fuente")
COLUMNAS_COBERTURA = ("fuente", "desde", "hasta")
COLUMNAS_RESPUESTAS = ("actor", "contacto", "contact_message_at", "agent_reply_at", "response_time",
                       "msg_en_horario", "resp_en_horario")
OBLIGATORIAS_RESPUESTAS = ("actor", "contacto", "contact_message_at")
COLUMNAS_PANEL = ("mes", "indicador", "valor")

CANALES = ("whatsapp", "instagram", "messenger", "web", "telegram", "otro")
ENTRANTE = "entrante"
SALIENTES = ("saliente_bot", "saliente_humano", "saliente_sin_clasificar")
MENSAJES = (ENTRANTE,) + SALIENTES
TIPOS = MENSAJES + ("derivacion", "asignacion", "cierre_manual", "cierre_automatico", "archivado",
                    "reapertura", "error", "no_soportado", "cita_solicitada", "cita_confirmada",
                    "cita_reprogramada", "cita_cancelada", "encuesta")
CIERRES = ("cierre_manual", "cierre_automatico")

RE_CONTACTO = re.compile(r"^c-\d+$")
RE_CONVERSACION = re.compile(r"^v-\d+$")
RE_ACTOR = re.compile(r"^a-\d+$")
RE_EQUIPO = re.compile(r"^e-\d+$")
RE_FUENTE = re.compile(r"^[A-Za-z0-9._-]{1,80}$")
RE_MES = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
RE_COLUMNA_MOSTRABLE = re.compile(r"^[A-Za-z0-9_ -]{1,40}$")
RE_NUMERO = re.compile(r"^-?\d+(\.\d+)?$")
RE_HORA = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$|^24:00$")

INTERVALOS = ((0, "<1 min"), (60, "1-5 min"), (300, "5-15 min"), (900, "15-60 min"),
              (3600, "1-4 h"), (14400, "4-24 h"), (86400, ">24 h"))
DIAS = ("lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo")
ADVERTENCIA_ASESORES = ("Tiempos por seudónimo de asesor para dimensionar carga y cobertura; no son una "
                        "evaluación individual: dependen de la carga, el horario y las asignaciones.")
DECISIONES = (
    "Mes cubierto solo si la cobertura de las fuentes de eventos lo cubre entero; en parte = sin dato.",
    "Con alguna conversacion vacía, todo se agrupa en sesiones (no se mezclan unidades).",
    "El total de 12 meses suma solo meses con dato (ver meses_con_dato).",
    "Recuento por tipo de evento = no disponible si ese tipo no aparece nunca en eventos.csv.",
    "A09: del primer evento de la conversación al primer cierre manual o automático.",
    "Solo tiempo calendario; el tiempo hábil no se calcula.",
    "Promedio diario del mes incompleto: días transcurridos con fracción (segundos/86400).",
)


class ErrorEntrada(ValueError):
    """Entrada no válida. El mensaje nunca contiene valores de las filas."""


# ── Lectura y validación ─────────────────────────────────────────────

def _nombre_columna(col: str) -> str:
    return col if RE_COLUMNA_MOSTRABLE.match(col or "") else "(nombre no mostrable)"


def _leer_csv(ruta: Path, permitidas, obligatorias) -> list[dict]:
    try:
        with open(ruta, encoding="utf-8-sig", newline="") as f:
            lector = csv.reader(f)
            try:
                cabecera = [c.strip() for c in next(lector)]
            except StopIteration:
                raise ErrorEntrada(f"{ruta.name}: archivo vacío") from None
            extra = [c for c in cabecera if c not in permitidas]
            if extra:
                raise ErrorEntrada(f"{ruta.name}: columnas no previstas en el esquema minimizado: "
                                   + ", ".join(_nombre_columna(c) for c in extra)
                                   + ". Elimínelas en el adaptador antes del cálculo.")
            if len(set(cabecera)) != len(cabecera):
                raise ErrorEntrada(f"{ruta.name}: columnas repetidas en la cabecera")
            faltan = [c for c in obligatorias if c not in cabecera]
            if faltan:
                raise ErrorEntrada(f"{ruta.name}: faltan columnas obligatorias: " + ", ".join(faltan))
            filas = []
            for n, fila in enumerate(lector, start=2):
                if not any(c.strip() for c in fila):
                    continue
                if len(fila) != len(cabecera):
                    raise ErrorEntrada(f"{ruta.name} fila {n}: número de columnas distinto de la cabecera")
                d = {c: v.strip() for c, v in zip(cabecera, fila)}
                for c in permitidas:
                    d.setdefault(c, "")
                d["_fila"] = n
                filas.append(d)
            return filas
    except UnicodeDecodeError:
        raise ErrorEntrada(f"{ruta.name}: no está en UTF-8") from None


def _fecha_hora(texto: str, donde: str) -> datetime:
    """ISO 8601 con desfase obligatorio → hora de Bogotá."""
    try:
        dt = datetime.fromisoformat(texto)
    except ValueError:
        raise ErrorEntrada(f"{donde}: fecha y hora no válida (se espera ISO 8601 con desfase)") from None
    if dt.tzinfo is None:
        raise ErrorEntrada(f"{donde}: la fecha y hora no declara desfase horario")
    return dt.astimezone(ZONA)


def _limite(texto: str, donde: str, fin: bool) -> datetime:
    """Fecha sola (día completo en Bogotá) o fecha y hora con desfase."""
    if re.match(r"^\d{4}-\d{2}-\d{2}$", texto or ""):
        try:
            d = date.fromisoformat(texto)
        except ValueError:
            raise ErrorEntrada(f"{donde}: fecha no válida") from None
        if fin:
            d += timedelta(days=1)
        return datetime.combine(d, time(0), ZONA)
    return _fecha_hora(texto, donde)


def _validar(valor: str, patron, donde: str, vacio_ok: bool):
    if valor == "" and vacio_ok:
        return
    if not patron.match(valor):
        raise ErrorEntrada(f"{donde}: valor fuera del formato de seudónimo previsto ({patron.pattern})")


@dataclass
class Evento:
    orden: int
    contacto: str
    conversacion: str
    canal: str
    ts: datetime
    tipo: str
    actor: str
    equipo: str
    valor: float | None
    fuente: str


def cargar_eventos(ruta: Path) -> list[Evento]:
    eventos = []
    for i, d in enumerate(_leer_csv(ruta, COLUMNAS_EVENTOS, OBLIGATORIAS_EVENTOS)):
        donde = f"{ruta.name} fila {d['_fila']}"
        _validar(d["contacto"], RE_CONTACTO, f"{donde} columna contacto", False)
        _validar(d["conversacion"], RE_CONVERSACION, f"{donde} columna conversacion", True)
        _validar(d["actor"], RE_ACTOR, f"{donde} columna actor", True)
        _validar(d["equipo"], RE_EQUIPO, f"{donde} columna equipo", True)
        _validar(d["fuente"], RE_FUENTE, f"{donde} columna fuente", False)
        if d["tipo"] not in TIPOS:
            raise ErrorEntrada(f"{donde} columna tipo: tipo de evento no previsto")
        canal = d["canal"] or "otro"
        if canal not in CANALES:
            raise ErrorEntrada(f"{donde} columna canal: canal no previsto")
        valor = None
        if d["tipo"] == "encuesta":
            if not RE_NUMERO.match(d["valor"]):
                raise ErrorEntrada(f"{donde} columna valor: la encuesta necesita una puntuación numérica")
            valor = float(d["valor"])
        elif d["valor"]:
            raise ErrorEntrada(f"{donde} columna valor: solo se admite en eventos de tipo encuesta")
        eventos.append(Evento(i, d["contacto"], d["conversacion"], canal,
                              _fecha_hora(d["ts"], f"{donde} columna ts"), d["tipo"], d["actor"],
                              d["equipo"], valor, d["fuente"]))
    return eventos


def cargar_cobertura(ruta: Path) -> list[tuple[str, datetime, datetime]]:
    filas = []
    for d in _leer_csv(ruta, COLUMNAS_COBERTURA, COLUMNAS_COBERTURA):
        donde = f"{ruta.name} fila {d['_fila']}"
        _validar(d["fuente"], RE_FUENTE, f"{donde} columna fuente", False)
        ini = _limite(d["desde"], f"{donde} columna desde", fin=False)
        fin = _limite(d["hasta"], f"{donde} columna hasta", fin=True)
        if fin <= ini:
            raise ErrorEntrada(f"{donde}: el intervalo de cobertura está vacío o invertido")
        filas.append((d["fuente"], ini, fin))
    return filas


@dataclass
class Respuesta:
    actor: str
    mensaje: datetime
    segundos: float | None


def cargar_respuestas(ruta: Path) -> list[Respuesta]:
    salida = []
    for d in _leer_csv(ruta, COLUMNAS_RESPUESTAS, OBLIGATORIAS_RESPUESTAS):
        donde = f"{ruta.name} fila {d['_fila']}"
        _validar(d["actor"], RE_ACTOR, f"{donde} columna actor", False)
        _validar(d["contacto"], RE_CONTACTO, f"{donde} columna contacto", False)
        for c in ("msg_en_horario", "resp_en_horario"):
            if d[c].lower() not in ("", "true", "false", "1", "0"):
                raise ErrorEntrada(f"{donde} columna {c}: se espera un booleano")
        if d["response_time"] and not RE_NUMERO.match(d["response_time"]):
            raise ErrorEntrada(f"{donde} columna response_time: se espera un número de segundos")
        msg = _fecha_hora(d["contact_message_at"], f"{donde} columna contact_message_at")
        segundos = None
        if d["agent_reply_at"]:
            segundos = (_fecha_hora(d["agent_reply_at"], f"{donde} columna agent_reply_at") - msg).total_seconds()
            if segundos < 0:
                raise ErrorEntrada(f"{donde}: la respuesta es anterior al mensaje")
        elif d["response_time"]:
            segundos = float(d["response_time"])
            if segundos < 0:
                raise ErrorEntrada(f"{donde} columna response_time: no puede ser negativo")
        salida.append(Respuesta(d["actor"], msg, segundos))
    return salida


def cargar_panel(ruta: Path) -> list[tuple[str, str, float]]:
    filas = []
    for d in _leer_csv(ruta, COLUMNAS_PANEL, COLUMNAS_PANEL):
        donde = f"{ruta.name} fila {d['_fila']}"
        if not RE_MES.match(d["mes"]):
            raise ErrorEntrada(f"{donde} columna mes: se espera AAAA-MM")
        if not re.match(r"^[A-Z]\d{2}(_[a-z_]+)?$", d["indicador"]):
            raise ErrorEntrada(f"{donde} columna indicador: identificador no válido")
        if not RE_NUMERO.match(d["valor"]):
            raise ErrorEntrada(f"{donde} columna valor: se espera un número")
        filas.append((d["mes"], d["indicador"], float(d["valor"])))
    return filas


def cargar_horario(ruta: Path) -> dict:
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise ErrorEntrada(f"{ruta.name}: JSON no válido") from None
    if not isinstance(datos, dict) or not isinstance(datos.get("franjas"), dict):
        raise ErrorEntrada(f"{ruta.name}: se espera {{\"confirmado\": bool, \"franjas\": {{dia: [[HH:MM, HH:MM]]}}}}")
    extra = set(datos) - {"confirmado", "zona", "franjas", "festivos", "nota"}
    if extra:
        raise ErrorEntrada(f"{ruta.name}: claves no previstas")
    if datos.get("zona", NOMBRE_ZONA) != NOMBRE_ZONA:
        raise ErrorEntrada(f"{ruta.name}: la zona debe ser {NOMBRE_ZONA}")
    franjas = {}
    for dia, lista in datos["franjas"].items():
        if dia not in DIAS or not isinstance(lista, list):
            raise ErrorEntrada(f"{ruta.name}: día no previsto en franjas (use {', '.join(DIAS)})")
        franjas[dia] = []
        for par in lista:
            if (not isinstance(par, list) or len(par) != 2
                    or not all(isinstance(h, str) and RE_HORA.match(h) for h in par) or par[0] >= par[1]):
                raise ErrorEntrada(f"{ruta.name}: franja no válida (se espera [\"HH:MM\", \"HH:MM\"])")
            franjas[dia].append((par[0], par[1]))
    festivos = set()
    for f in datos.get("festivos", []):
        try:
            festivos.add(date.fromisoformat(f))
        except (TypeError, ValueError):
            raise ErrorEntrada(f"{ruta.name}: festivo no válido (AAAA-MM-DD)") from None
    return {"confirmado": datos.get("confirmado") is True, "franjas": franjas, "festivos": festivos}


def en_horario(ts: datetime, horario: dict) -> bool:
    local = ts.astimezone(ZONA)
    if local.date() in horario["festivos"]:
        return False
    hhmm = local.strftime("%H:%M")
    return any(a <= hhmm < b for a, b in horario["franjas"].get(DIAS[local.weekday()], []))


# ── Estadísticos ─────────────────────────────────────────────────────

def percentil90(valores) -> float | None:
    """Rango más cercano: el valor en la posición ⌈0,9·n⌉ (1-indexada) de la lista ordenada."""
    if not valores:
        return None
    orden = sorted(valores)
    return orden[max(1, math.ceil(0.9 * len(orden))) - 1]


def _r(x, d=2):
    return None if x is None else round(x, d)


def estadisticos(valores) -> dict:
    valores = list(valores)
    if not valores:
        return {"n": 0, "mediana": None, "promedio": None, "p90": None}
    return {"n": len(valores), "mediana": _r(statistics.median(valores)),
            "promedio": _r(statistics.fmean(valores)), "p90": _r(percentil90(valores))}


def intervalo(segundos: float) -> str:
    etiqueta = INTERVALOS[0][1]
    for limite, nombre in INTERVALOS:
        if segundos >= limite:
            etiqueta = nombre
    return etiqueta


def distribucion(valores) -> dict:
    d = {nombre: 0 for _, nombre in INTERVALOS}
    for v in valores:
        d[intervalo(v)] += 1
    return d


# ── Periodo y cobertura ──────────────────────────────────────────────

def mes_de(ts: datetime) -> str:
    return ts.astimezone(ZONA).strftime("%Y-%m")


def _inicio_mes(mes: str) -> datetime:
    a, m = map(int, mes.split("-"))
    return datetime(a, m, 1, tzinfo=ZONA)


def _mes_siguiente(mes: str) -> str:
    a, m = map(int, mes.split("-"))
    return f"{a + (m == 12)}-{1 if m == 12 else m + 1:02d}"


def _fusionar(intervalos):
    fusion = []
    for ini, fin in sorted(intervalos):
        if fusion and ini <= fusion[-1][1]:
            fusion[-1][1] = max(fusion[-1][1], fin)
        else:
            fusion.append([ini, fin])
    return fusion


def _cubre(fusion, a: datetime, b: datetime) -> bool:
    return any(ini <= a and fin >= b for ini, fin in fusion)


def _solapa(fusion, a: datetime, b: datetime) -> bool:
    return any(ini < b and fin > a for ini, fin in fusion)


@dataclass
class Periodo:
    meses: list
    incompleto: str | None
    corte: datetime
    cubiertos: set = field(default_factory=set)   # meses (incluido el incompleto) con dato
    parciales: list = field(default_factory=list)

    def todos(self):
        return self.meses + ([self.incompleto] if self.incompleto else [])

    def dias(self, mes: str) -> float:
        if mes == self.incompleto:
            return (self.corte - _inicio_mes(mes)).total_seconds() / 86400
        return (_inicio_mes(_mes_siguiente(mes)) - _inicio_mes(mes)).days


def construir_periodo(desde: str, hasta: str, corte: datetime) -> Periodo:
    try:
        d0, d1 = date.fromisoformat(desde), date.fromisoformat(hasta)
    except ValueError:
        raise ErrorEntrada("--desde y --hasta deben ser fechas AAAA-MM-DD") from None
    if d0.day != 1 or (d1 + timedelta(days=1)).day != 1 or d1 < d0:
        raise ErrorEntrada("--desde debe ser el primer día de un mes y --hasta el último día de un mes posterior")
    meses, mes = [], d0.strftime("%Y-%m")
    while mes <= d1.strftime("%Y-%m"):
        meses.append(mes)
        mes = _mes_siguiente(mes)
    fin = _inicio_mes(mes)
    if corte < fin:
        raise ErrorEntrada("el corte debe ser posterior al final del periodo principal")
    incompleto = mes if fin < corte < _inicio_mes(_mes_siguiente(mes)) else None
    return Periodo(meses, incompleto, corte)


# ── Conversaciones ───────────────────────────────────────────────────

@dataclass
class Conversacion:
    eventos: list           # ordenados por (ts, orden)
    mes: str = ""
    canal: str = ""
    inicio: datetime | None = None


def agrupar(eventos: list[Evento], ventana_horas: float) -> tuple[dict, str]:
    orden = sorted(eventos, key=lambda e: (e.ts, e.orden))
    grupos: dict[str, list] = defaultdict(list)
    if eventos and all(e.conversacion for e in eventos):
        unidad = "conversacion"
        for e in orden:
            grupos[e.conversacion].append(e)
    else:
        unidad = "sesion"
        ventana = timedelta(hours=ventana_horas)
        por_contacto = defaultdict(list)
        for e in orden:
            por_contacto[e.contacto].append(e)
        n = 0
        for contacto in sorted(por_contacto):
            previo = None
            for e in por_contacto[contacto]:
                if previo is None or e.ts - previo >= ventana:
                    n += 1
                clave = f"s-{n:06d}"
                grupos[clave].append(e)
                previo = e.ts
    convs = {}
    for clave, lista in grupos.items():
        convs[clave] = Conversacion(lista, mes_de(lista[0].ts), lista[0].canal, lista[0].ts)
    return convs, unidad


def _tras(lista, inicio_idx, tipo):
    for e in lista[inicio_idx + 1:]:
        if e.tipo == tipo:
            return e
    return None


def _atencion(c: Conversacion) -> str:
    tipos = {e.tipo for e in c.eventos}
    if "saliente_sin_clasificar" in tipos:
        return "no_clasificable"
    bot, hum = "saliente_bot" in tipos, "saliente_humano" in tipos
    if bot and hum:
        return "mixta"
    if bot:
        return "solo_bot"
    if hum:
        return "solo_humanos"
    return "sin_respuesta"


# ── Cálculo ──────────────────────────────────────────────────────────

def _no_disponible(nombre, unidad, motivo, periodo: Periodo) -> dict:
    return {"nombre": nombre, "unidad": unidad, "estado": "no_disponible", "motivo": motivo,
            "mensual": {m: None for m in periodo.meses}, "incompleto": None, "total": None,
            "meses_con_dato": 0, "variacion_mensual": {m: None for m in periodo.meses},
            "promedio_diario": None}


def _serie(por_mes: dict, periodo: Periodo, excluir=()) -> tuple[dict, object]:
    mensual = {m: (por_mes.get(m, 0) if m in periodo.cubiertos and m not in excluir else None)
               for m in periodo.meses}
    inc = None
    if periodo.incompleto and periodo.incompleto in periodo.cubiertos and periodo.incompleto not in excluir:
        inc = por_mes.get(periodo.incompleto, 0)
    return mensual, inc


def _indicador(nombre, unidad, por_mes, periodo, motivo=None, excluir=(), total=None, aditivo=True) -> dict:
    mensual, inc = _serie(por_mes, periodo, excluir)
    con_dato = [v for v in mensual.values() if v is not None]
    if total is None and aditivo and con_dato:
        total = sum(con_dato)
    ind = {"nombre": nombre, "unidad": unidad, "estado": "calculado", "motivo": motivo,
           "mensual": mensual, "incompleto": inc, "total": total, "meses_con_dato": len(con_dato),
           "variacion_mensual": variacion(mensual, periodo.meses), "promedio_diario": None}
    if aditivo:   # el promedio diario de contactos distintos no tiene sentido
        ind["promedio_diario"] = {
            "mensual": {m: (None if v is None else _r(v / periodo.dias(m), 4)) for m, v in mensual.items()},
            "incompleto": (None if inc is None or periodo.dias(periodo.incompleto) <= 0
                           else _r(inc / periodo.dias(periodo.incompleto), 4)),
        }
    return ind


def variacion(mensual: dict, meses: list) -> dict:
    """(mes − anterior) / anterior; None si falta alguno o el anterior es 0. El primer mes no tiene anterior."""
    salida = {}
    for i, m in enumerate(meses):
        prev = mensual.get(meses[i - 1]) if i else None
        cur = mensual.get(m)
        salida[m] = None if (prev is None or cur is None or prev == 0) else _r((cur - prev) / prev, 4)
    return salida


def calcular(eventos: list[Evento], cobertura: list, corte: datetime, desde="2025-11-01",
             hasta="2026-10-31", ventana_horas=24.0, respuestas=None, panel=None, horario=None,
             fuentes=None) -> dict:
    periodo = construir_periodo(desde, hasta, corte)
    posteriores = sum(1 for e in eventos if e.ts > corte)
    eventos = [e for e in eventos if e.ts <= corte]

    # Cobertura de las fuentes de eventos.
    decl = {f for f, _, _ in cobertura}
    usadas = sorted({e.fuente for e in eventos})
    sin_cob = [f for f in usadas if f not in decl]
    if sin_cob:
        raise ErrorEntrada("cobertura.csv no declara la cobertura de estas fuentes de eventos: " + ", ".join(sin_cob))
    fusion = _fusionar([(i, min(f, corte)) for fu, i, f in cobertura if fu in usadas and i < corte])
    for m in periodo.meses:
        a, b = _inicio_mes(m), _inicio_mes(_mes_siguiente(m))
        if _cubre(fusion, a, b):
            periodo.cubiertos.add(m)
        elif _solapa(fusion, a, b):
            periodo.parciales.append(m)
    if periodo.incompleto:
        a = _inicio_mes(periodo.incompleto)
        if _cubre(fusion, a, corte):
            periodo.cubiertos.add(periodo.incompleto)
        elif _solapa(fusion, a, corte):
            periodo.parciales.append(periodo.incompleto)

    convs, unidad = agrupar(eventos, ventana_horas)
    tipos_presentes = {e.tipo for e in eventos}
    hay_mensajes = bool(tipos_presentes & set(MENSAJES))
    rotulo = "Conversaciones" if unidad == "conversacion" else "Sesiones"
    ind: dict[str, dict] = {}
    cuenta = lambda: defaultdict(int)  # noqa: E731

    # V01 conversaciones iniciadas; R01 tipo de atención; A01 sin respuesta.
    v01, a01 = cuenta(), cuenta()
    atencion = defaultdict(lambda: defaultdict(int))
    for c in convs.values():
        v01[c.mes] += 1
        atencion[c.mes][_atencion(c)] += 1
        idx = next((i for i, e in enumerate(c.eventos) if e.tipo == ENTRANTE), None)
        if idx is not None and not any(e.tipo in SALIENTES for e in c.eventos[idx + 1:]):
            a01[c.mes] += 1
    ind["V01"] = _indicador(f"{rotulo} iniciadas", unidad, v01, periodo)

    # Mensajes y contactos por mes.
    por_mes_tipo = defaultdict(lambda: defaultdict(int))
    contactos_ent = defaultdict(set)
    contactos_mes = defaultdict(set)
    primer_evento = {}
    for e in sorted(eventos, key=lambda e: (e.ts, e.orden)):
        m = mes_de(e.ts)
        por_mes_tipo[e.tipo][m] += 1
        contactos_mes[m].add(e.contacto)
        if e.tipo == ENTRANTE:
            contactos_ent[m].add(e.contacto)
        primer_evento.setdefault(e.contacto, m)

    sin_msj = "eventos.csv no trae mensajes entrantes ni salientes"
    if hay_mensajes:
        distintos = set().union(*(contactos_ent[m] for m in periodo.meses if m in periodo.cubiertos))
        ind["V02"] = _indicador("Contactos únicos atendidos (≥1 entrante)", "contacto",
                                {m: len(s) for m, s in contactos_ent.items()}, periodo,
                                total=len(distintos), aditivo=False)
        ind["V04"] = _indicador("Mensajes entrantes", "mensaje", por_mes_tipo[ENTRANTE], periodo)
    else:
        ind["V02"] = _no_disponible("Contactos únicos atendidos (≥1 entrante)", "contacto", sin_msj, periodo)
        ind["V04"] = _no_disponible("Mensajes entrantes", "mensaje", sin_msj, periodo)

    # V03 nuevos / recurrentes.
    primer_cob = mes_de(fusion[0][0]) if fusion else None
    excluir = (primer_cob,) if primer_cob in periodo.todos() else ()
    motivo_v03 = (f"En el primer mes de cobertura ({primer_cob}) no hay historia previa: no se distingue "
                  "nuevo de recurrente" if excluir else None)
    nuevos, recurrentes, recurr_ids = cuenta(), cuenta(), set()
    for m, cs in contactos_mes.items():
        for c in cs:
            if primer_evento[c] == m:
                nuevos[m] += 1
            else:
                recurrentes[m] += 1
                if m in periodo.meses and m in periodo.cubiertos and m not in excluir:
                    recurr_ids.add(c)
    ind["V03_nuevos"] = _indicador("Contactos nuevos (primer evento en el mes)", "contacto", nuevos, periodo,
                                   motivo=motivo_v03, excluir=excluir)
    ind["V03_recurrentes"] = _indicador("Contactos recurrentes (con eventos anteriores)", "contacto",
                                        recurrentes, periodo, motivo=motivo_v03, excluir=excluir,
                                        total=len(recurr_ids) if any(
                                            m in periodo.cubiertos and m not in excluir for m in periodo.meses)
                                        else None, aditivo=False)

    # V05 salientes por emisor.
    for clave, tipo, nombre in (("V05_bot", "saliente_bot", "Mensajes salientes del bot"),
                                ("V05_humano", "saliente_humano", "Mensajes salientes de asesores"),
                                ("V05_sin_clasificar", "saliente_sin_clasificar",
                                 "Mensajes salientes sin emisor clasificado")):
        if hay_mensajes:
            ind[clave] = _indicador(nombre, "mensaje", por_mes_tipo[tipo], periodo)
        else:
            ind[clave] = _no_disponible(nombre, "mensaje", sin_msj, periodo)

    # V08 dentro / fuera de horario.
    for clave, dentro, nombre in (("V08_dentro", True, "Mensajes entrantes dentro de horario"),
                                  ("V08_fuera", False, "Mensajes entrantes fuera de horario")):
        if horario is None:
            ind[clave] = _no_disponible(nombre, "mensaje", "Sin horario.json confirmado: no se puede "
                                        "clasificar dentro/fuera de horario", periodo)
        elif not horario["confirmado"]:
            ind[clave] = _no_disponible(nombre, "mensaje", "horario.json no está marcado como confirmado",
                                        periodo)
        elif not hay_mensajes:
            ind[clave] = _no_disponible(nombre, "mensaje", sin_msj, periodo)
        else:
            cnt = cuenta()
            for e in eventos:
                if e.tipo == ENTRANTE and en_horario(e.ts, horario) == dentro:
                    cnt[mes_de(e.ts)] += 1
            ind[clave] = _indicador(nombre, "mensaje", cnt, periodo)

    if hay_mensajes:
        ind["A01"] = _indicador(f"{rotulo} con entrante sin ningún saliente posterior", unidad, a01, periodo)
    else:
        ind["A01"] = _no_disponible(f"{rotulo} sin respuesta", unidad, sin_msj, periodo)

    # Recuentos por tipo de evento (solo si la fuente registra ese tipo).
    def por_tipo(clave, tipo, nombre, unidad_="evento"):
        if tipo not in tipos_presentes:
            ind[clave] = _no_disponible(nombre, unidad_, f"eventos.csv no trae eventos «{tipo}»: no se infiere",
                                        periodo)
        else:
            ind[clave] = _indicador(nombre, unidad_, por_mes_tipo[tipo], periodo)

    por_tipo("R02", "derivacion", "Derivaciones a asesores")
    if "reapertura" in tipos_presentes:
        reab = defaultdict(set)
        for clave, c in convs.items():
            for e in c.eventos:
                if e.tipo == "reapertura":
                    reab[mes_de(e.ts)].add(clave)
        ind["R03"] = _indicador(f"{rotulo} reabiertas", unidad, {m: len(s) for m, s in reab.items()}, periodo)
    else:
        ind["R03"] = _no_disponible(f"{rotulo} reabiertas", unidad,
                                    "eventos.csv no trae eventos «reapertura»: no se infiere", periodo)
    por_tipo("R04_manual", "cierre_manual", "Cierres manuales")
    por_tipo("R04_automatico", "cierre_automatico", "Cierres automáticos")
    por_tipo("R04_archivado", "archivado", "Archivados (no equivale a resuelto)")
    ind["R05"] = _no_disponible("Resueltas / no resueltas", unidad,
                                "No hay evidencia explícita de resolución en el esquema; «archivado» y los "
                                "cierres no equivalen a resuelto", periodo)
    por_tipo("R06_solicitada", "cita_solicitada", "Citas solicitadas")
    por_tipo("R06_confirmada", "cita_confirmada", "Citas confirmadas")
    por_tipo("R06_reprogramada", "cita_reprogramada", "Citas reprogramadas")
    por_tipo("R06_cancelada", "cita_cancelada", "Citas canceladas")
    por_tipo("R07_error", "error", "Errores")
    por_tipo("R07_no_soportado", "no_soportado", "Mensajes no soportados")
    por_tipo("R08_respuestas", "encuesta", "Respuestas a encuesta", "respuesta")
    if "encuesta" in tipos_presentes:
        vals = defaultdict(list)
        for e in eventos:
            if e.tipo == "encuesta":
                vals[mes_de(e.ts)].append(e.valor)
        prom = {m: _r(statistics.fmean(v)) for m, v in vals.items()}
        mensual, inc = _serie(prom, periodo)
        mensual = {m: (prom.get(m) if v is not None else None) for m, v in mensual.items()}
        inc = prom.get(periodo.incompleto) if inc is not None else None
        todos = [x for m in periodo.meses if m in periodo.cubiertos for x in vals.get(m, [])]
        ind["R08_promedio"] = {"nombre": "Puntuación media de encuesta", "unidad": "puntuacion",
                               "estado": "calculado",
                               "motivo": "Mes sin respuestas = sin promedio. La tasa de respuesta no se calcula: "
                                         "no hay registro de encuestas enviadas",
                               "mensual": mensual, "incompleto": inc,
                               "total": _r(statistics.fmean(todos)) if todos else None,
                               "meses_con_dato": sum(v is not None for v in mensual.values()),
                               "variacion_mensual": {m: None for m in periodo.meses},
                               "promedio_diario": None}
    else:
        ind["R08_promedio"] = _no_disponible("Puntuación media de encuesta", "puntuacion",
                                             "eventos.csv no trae eventos «encuesta»", periodo)

    resultado = {
        "meta": {
            "corte": corte.isoformat(), "zona": NOMBRE_ZONA, "desde": desde, "hasta": hasta,
            "meses": periodo.meses, "mes_incompleto": periodo.incompleto,
            "fuentes": sorted(set(fuentes or []) | set(usadas)), "unidad_conversacion": unidad,
            "generado_por": "metricas_atencion",
            "meses_sin_cobertura": [m for m in periodo.todos() if m not in periodo.cubiertos],
            "meses_cobertura_parcial": periodo.parciales,
            "eventos_posteriores_al_corte": posteriores,
            "ventana_sesion_horas": ventana_horas if unidad == "sesion" else None,
            "tiempo": "calendario (el tiempo hábil no se calcula)",
            "decisiones": list(DECISIONES),
        },
        "indicadores": ind,
        "tiempos": _tiempos(convs, periodo, tipos_presentes, hay_mensajes),
        "picos": _picos(eventos, periodo, hay_mensajes),
        "canales": _canales(convs, periodo, unidad),
        "atencion": _seccion_atencion(atencion, periodo, hay_mensajes, unidad),
        "pendientes": _pendientes(convs, periodo, fusion, tipos_presentes, hay_mensajes, corte),
        "equipos": _equipos(convs, periodo, unidad),
        "asesores": _asesores(respuestas, periodo),
    }
    resultado["conciliacion"] = conciliar(ind, panel or [], periodo)
    return resultado


def _tiempos(convs, periodo, tipos, hay_mensajes) -> dict:
    muestras = {k: defaultdict(list) for k in ("A02", "A03", "A04", "A05", "A09")}
    sin_resp = defaultdict(int)
    for c in convs.values():
        lista = c.eventos
        idx = next((i for i, e in enumerate(lista) if e.tipo == ENTRANTE), None)
        if idx is not None:
            ent = lista[idx]
            for k, tipo in (("A02", "saliente_bot"), ("A03", "saliente_humano")):
                r = _tras(lista, idx, tipo)
                if r:
                    muestras[k][c.mes].append((r.ts - ent.ts).total_seconds())
                elif c.mes in periodo.meses and c.mes in periodo.cubiertos:
                    sin_resp[k] += 1
        for i, e in enumerate(lista):
            for k, tipo in (("A04", "derivacion"), ("A05", "asignacion")):
                if e.tipo == tipo:
                    m = mes_de(e.ts)
                    r = _tras(lista, i, "saliente_humano")
                    if r:
                        muestras[k][m].append((r.ts - e.ts).total_seconds())
                    elif m in periodo.meses and m in periodo.cubiertos:
                        sin_resp[k] += 1
        cierre = next((e for e in lista if e.tipo in CIERRES), None)
        if cierre:
            muestras["A09"][c.mes].append((cierre.ts - c.inicio).total_seconds())
        elif c.mes in periodo.meses and c.mes in periodo.cubiertos:
            sin_resp["A09"] += 1

    requisitos = {
        "A02": ("saliente_bot", "eventos.csv no trae salientes clasificados como bot"),
        "A03": ("saliente_humano", "eventos.csv no trae salientes clasificados como humanos "
                                   "(saliente_sin_clasificar no cuenta)"),
        "A04": ("derivacion", "eventos.csv no trae eventos «derivacion»: no se infiere"),
        "A05": ("asignacion", "eventos.csv no trae eventos «asignacion»: no se infiere"),
        "A09": (None, "eventos.csv no trae eventos de cierre (manual o automático); «archivado» no cuenta"),
    }
    salida = {}
    for k, (tipo, motivo) in requisitos.items():
        disponible = any(t in tipos for t in CIERRES) if k == "A09" else tipo in tipos
        if not disponible:
            salida[k] = {"estado": "no_disponible", "motivo": motivo, "unidad": "segundos",
                         "mensual": {m: None for m in periodo.meses}, "incompleto": None, "total": None,
                         "intervalos": None, "sin_respuesta": None}
            continue
        mensual = {m: (estadisticos(muestras[k].get(m, [])) if m in periodo.cubiertos else None)
                   for m in periodo.meses}
        todos = [x for m in periodo.meses if m in periodo.cubiertos for x in muestras[k].get(m, [])]
        inc = None
        if periodo.incompleto and periodo.incompleto in periodo.cubiertos:
            inc = estadisticos(muestras[k].get(periodo.incompleto, []))
        salida[k] = {"estado": "calculado", "motivo": None, "unidad": "segundos", "mensual": mensual,
                     "incompleto": inc, "total": estadisticos(todos), "intervalos": distribucion(todos),
                     "sin_respuesta": sin_resp[k]}
    return salida


def _picos(eventos, periodo, hay_mensajes) -> dict:
    if not hay_mensajes or not any(m in periodo.cubiertos for m in periodo.meses):
        return {"estado": "no_disponible", "motivo": "sin mensajes entrantes en meses con cobertura",
                "dias": list(DIAS), "matriz": None}
    matriz = [[0] * 24 for _ in range(7)]
    for e in eventos:
        if e.tipo == ENTRANTE:
            m = mes_de(e.ts)
            if m in periodo.meses and m in periodo.cubiertos:
                local = e.ts.astimezone(ZONA)
                matriz[local.weekday()][local.hour] += 1
    return {"estado": "calculado", "motivo": "solo meses del periodo principal con cobertura completa",
            "dias": list(DIAS), "matriz": matriz}


def _canales(convs, periodo, unidad) -> dict:
    cnt = defaultdict(lambda: defaultdict(int))
    for c in convs.values():
        cnt[c.canal][c.mes] += 1
    mensual = {canal: _serie(cnt[canal], periodo)[0] for canal in CANALES}
    incompleto = {canal: _serie(cnt[canal], periodo)[1] for canal in CANALES}
    return {"estado": "calculado", "unidad": unidad, "motivo": "canal del primer evento de cada unidad",
            "advertencia": "la cobertura es la unión de todas las fuentes de eventos: si una fuente solo cubre "
                           "algunos canales, un 0 en otro canal puede ser falta de fuente, no ausencia de demanda",
            "mensual": mensual, "incompleto": incompleto}


def _seccion_atencion(atencion, periodo, hay_mensajes, unidad) -> dict:
    claves = ("solo_bot", "solo_humanos", "mixta", "sin_respuesta", "no_clasificable")
    if not hay_mensajes:
        return {"estado": "no_disponible", "motivo": "eventos.csv no trae mensajes", "unidad": unidad,
                "mensual": {m: None for m in periodo.meses}, "incompleto": None}

    def fila(m):
        return {k: atencion[m].get(k, 0) for k in claves} if m in periodo.cubiertos else None
    return {"estado": "calculado", "motivo": None, "unidad": unidad,
            "mensual": {m: fila(m) for m in periodo.meses},
            "incompleto": fila(periodo.incompleto) if periodo.incompleto else None}


CIERRES_Y_ARCHIVO = {"cierre_manual", "cierre_automatico", "archivado"}


def _pendientes(convs, periodo, fusion, tipos, hay_mensajes, corte) -> dict:
    vacio = {"total": None, "intervalos": None, "con_derivacion": None, "antiguedad": None}
    if not hay_mensajes:
        return {"estado": "no_disponible", "motivo": "eventos.csv no trae mensajes", **vacio}
    if not fusion or fusion[-1][1] < corte:
        return {"estado": "no_disponible",
                "motivo": "la cobertura de eventos no llega al corte: una respuesta posterior podría faltar",
                **vacio}
    edades, con_der, cerradas = [], 0, 0
    for c in convs.values():
        msgs = [e for e in c.eventos if e.tipo in MENSAJES]
        if msgs and msgs[-1].tipo == ENTRANTE:
            edades.append((corte - msgs[-1].ts).total_seconds())
            if any(e.tipo == "derivacion" for e in c.eventos):
                con_der += 1
            # Cerrada o archivada después del último entrante: sigue sin respuesta, pero se informa aparte.
            if any(e.tipo in CIERRES_Y_ARCHIVO and e.ts >= msgs[-1].ts for e in c.eventos):
                cerradas += 1
    return {"estado": "calculado",
            "motivo": "último mensaje entrante sin saliente posterior; antigüedad = corte − ese mensaje",
            "total": len(edades), "abiertas": len(edades) - cerradas,
            "cerradas_o_archivadas_sin_respuesta": cerradas, "intervalos": distribucion(edades),
            "con_derivacion": con_der if "derivacion" in tipos else None,
            "antiguedad": estadisticos(edades),
            "nota": "las esperas de las conversaciones respondidas no incluyen la espera final de estas pendientes"}


def _equipos(convs, periodo, unidad) -> dict:
    cnt = defaultdict(lambda: defaultdict(int))
    for c in convs.values():
        for eq in sorted({e.equipo for e in c.eventos if e.equipo}):
            cnt[eq][c.mes] += 1
    if not cnt:
        return {"estado": "no_disponible", "motivo": "eventos.csv no trae equipo asignado", "unidad": unidad,
                "mensual": {}}
    return {"estado": "calculado", "motivo": "unidades con algún evento del equipo; una unidad puede contar "
                                             "en varios equipos", "unidad": unidad,
            "mensual": {eq: _serie(cnt[eq], periodo)[0] for eq in sorted(cnt)}}


def _asesores(respuestas, periodo) -> dict:
    if respuestas is None:
        return {"estado": "no_disponible", "motivo": "sin respuestas_humanas.csv",
                "advertencia": ADVERTENCIA_ASESORES, "filas": {}}
    a, b = _inicio_mes(periodo.meses[0]), _inicio_mes(_mes_siguiente(periodo.meses[-1]))
    por_actor = defaultdict(list)
    for r in respuestas:
        if a <= r.mensaje < b and r.segundos is not None:
            por_actor[r.actor].append(r.segundos)
    return {"estado": "calculado", "motivo": "respuestas humanas del periodo principal (tiempo calendario)",
            "advertencia": ADVERTENCIA_ASESORES,
            "filas": {act: estadisticos(v) for act, v in sorted(por_actor.items())}}


def conciliar(ind: dict, panel: list, periodo: Periodo) -> list[dict]:
    filas = []
    for mes, indicador, valor in sorted(panel):
        calc = None
        if indicador in ind and ind[indicador]["estado"] == "calculado":
            calc = (ind[indicador]["incompleto"] if mes == periodo.incompleto
                    else ind[indicador]["mensual"].get(mes))
        dif = None if calc is None else _r(calc - valor, 4)
        pct = None if (dif is None or valor == 0) else _r(dif / valor * 100, 2)
        explicar = calc is None or (pct is None and dif != 0) or (pct is not None and abs(pct) > 2)
        filas.append({"mes": mes, "indicador": indicador, "calculado": calc, "panel": valor, "dif": dif,
                      "dif_pct": pct, "explicar": bool(explicar)})
    return filas


# ── Salida ───────────────────────────────────────────────────────────

def _csv(ruta: Path, cabecera, filas):
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cabecera)
        for fila in filas:
            w.writerow(["" if v is None else v for v in fila])


def escribir_tablas(res: dict, salida: Path) -> None:
    salida.mkdir(parents=True, exist_ok=True)
    (salida / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    meta = res["meta"]
    inc = meta["mes_incompleto"]

    filas = []
    for k, d in res["indicadores"].items():
        for m in meta["meses"]:
            filas.append([k, m, d["mensual"][m], 0, d["estado"]])
        if inc:
            filas.append([k, inc, d["incompleto"], 1, d["estado"]])
        filas.append([k, "total", d["total"], 0, d["estado"]])
    _csv(salida / "mensual.csv", ["indicador", "mes", "valor", "incompleto", "estado"], filas)

    filas, esperas = [], []
    for k, d in res["tiempos"].items():
        periodos = [(m, d["mensual"][m]) for m in meta["meses"]]
        if inc:
            periodos.append((f"{inc} (incompleto)", d["incompleto"]))
        periodos.append(("total", d["total"]))
        for p, s in periodos:
            s = s or {}
            filas.append([k, p, d["estado"], s.get("n"), s.get("mediana"), s.get("promedio"), s.get("p90")])
        for nombre, n in (d["intervalos"] or {}).items():
            esperas.append([k, nombre, n])
    _csv(salida / "tiempos.csv", ["indicador", "periodo", "estado", "n", "mediana", "promedio", "p90"], filas)
    _csv(salida / "esperas.csv", ["indicador", "intervalo", "n"], esperas)

    can = res["canales"]
    _csv(salida / "canales.csv", ["canal", "mes", "valor", "unidad"],
         [[c, m, v, can["unidad"]] for c, serie in can["mensual"].items() for m, v in serie.items()]
         + ([[c, f"{inc} (incompleto)", v, can["unidad"]] for c, v in can["incompleto"].items()] if inc else []))

    at = res["atencion"]
    claves = ["solo_bot", "solo_humanos", "mixta", "sin_respuesta", "no_clasificable"]
    filas = [[m] + [(at["mensual"][m] or {}).get(k) for k in claves] for m in meta["meses"]]
    if inc:
        filas.append([f"{inc} (incompleto)"] + [(at["incompleto"] or {}).get(k) for k in claves])
    _csv(salida / "atencion.csv", ["mes"] + claves, filas)

    pic = res["picos"]
    _csv(salida / "picos.csv", ["dia"] + [f"h{h:02d}" for h in range(24)],
         [[DIAS[i]] + fila for i, fila in enumerate(pic["matriz"])] if pic["matriz"] else [])

    pen = res["pendientes"]
    filas = [[k, v] for k, v in (pen["intervalos"] or {}).items()]
    if pen["estado"] == "calculado":
        filas += [["total", pen["total"]], ["abiertas", pen["abiertas"]],
                  ["cerradas_o_archivadas_sin_respuesta", pen["cerradas_o_archivadas_sin_respuesta"]],
                  ["con_derivacion", pen["con_derivacion"]]]
    _csv(salida / "pendientes.csv", ["intervalo", "n"], filas)

    ase = res["asesores"]
    _csv(salida / "asesores.csv", ["asesor", "n", "mediana", "promedio", "p90"],
         [[a, s["n"], s["mediana"], s["promedio"], s["p90"]] for a, s in ase["filas"].items()])

    _csv(salida / "conciliacion.csv", ["mes", "indicador", "calculado", "panel", "dif", "dif_pct", "explicar"],
         [[c["mes"], c["indicador"], c["calculado"], c["panel"], c["dif"], c["dif_pct"],
           "si" if c["explicar"] else "no"] for c in res["conciliacion"]])


def ejecutar(entrada, salida, corte: str, desde="2025-11-01", hasta="2026-10-31",
             ventana_horas=24.0) -> dict:
    entrada, salida = Path(entrada), Path(salida)
    corte_dt = _fecha_hora(corte, "--corte")
    if ventana_horas <= 0:
        raise ErrorEntrada("--ventana-sesion-horas debe ser positiva")
    for obligatorio in ("eventos.csv", "cobertura.csv"):
        if not (entrada / obligatorio).is_file():
            raise ErrorEntrada(f"falta {obligatorio} en la carpeta de entrada")
    fuentes = ["eventos.csv", "cobertura.csv"]
    eventos = cargar_eventos(entrada / "eventos.csv")
    cobertura = cargar_cobertura(entrada / "cobertura.csv")
    respuestas = panel = horario = None
    if (entrada / "respuestas_humanas.csv").is_file():
        respuestas = cargar_respuestas(entrada / "respuestas_humanas.csv")
        fuentes.append("respuestas_humanas.csv")
    if (entrada / "panel_totales.csv").is_file():
        panel = cargar_panel(entrada / "panel_totales.csv")
        fuentes.append("panel_totales.csv")
    if (entrada / "horario.json").is_file():
        horario = cargar_horario(entrada / "horario.json")
        fuentes.append("horario.json")
    res = calcular(eventos, cobertura, corte_dt, desde, hasta, ventana_horas, respuestas, panel, horario,
                   fuentes)
    escribir_tablas(res, salida)
    return res


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Indicadores de atención reproducibles (solo agregados).")
    p.add_argument("--entrada", required=True)
    p.add_argument("--salida", required=True)
    p.add_argument("--corte", required=True, help="ISO 8601 con desfase, p. ej. 2026-11-10T12:00:00-05:00")
    p.add_argument("--desde", default="2025-11-01")
    p.add_argument("--hasta", default="2026-10-31")
    p.add_argument("--ventana-sesion-horas", type=float, default=24.0)
    a = p.parse_args(argv)
    for flujo in (sys.stdout, sys.stderr):   # consolas cp1252: no fallar por un carácter
        try:
            flujo.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    try:
        res = ejecutar(a.entrada, a.salida, a.corte, a.desde, a.hasta, a.ventana_sesion_horas)
    except ErrorEntrada as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    calc = sum(1 for d in res["indicadores"].values() if d["estado"] == "calculado")
    print(f"resultados escritos en {a.salida}: {calc} indicadores calculados, "
          f"{len(res['indicadores']) - calc} no disponibles; unidad: {res['meta']['unidad_conversacion']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
