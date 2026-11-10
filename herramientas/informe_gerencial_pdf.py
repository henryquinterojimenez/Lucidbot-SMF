"""Informe gerencial en PDF a partir de resultados.json (metricas_atencion) y contenido.json (texto revisado).

Genera HTML con gráficos SVG en línea y lo imprime a PDF con Chrome o Edge sin interfaz (sin instalar nada).
Reglas que el código hace cumplir:
- un mes sin dato se muestra «s/d», nunca 0; un indicador no disponible se muestra con su motivo;
- el mes incompleto va aparte y nunca entra en los totales;
- todo hallazgo y recomendación necesita evidencia, y toda recomendación un responsable propuesto;
- el texto libre y los números pasan por redactar(): si cambiaría algo (teléfono, correo, documento…), no se genera.
  redactar() no detecta todos los nombres de persona ni direcciones: la revisión humana del texto sigue siendo necesaria;
- **por defecto cada página lleva la marca de borrador**. Solo --final la quita, y exige una evaluación
  independiente aprobada con validacion_cifras = «validadas» y la huella SHA-256 de este resultados.json, fuentes
  no sintéticas y la explicación de cada diferencia de conciliación marcada;
- con --prueba la marca dice «PRUEBA CON DATOS SINTÉTICOS: NO ES UN INFORME».

Uso: python herramientas/informe_gerencial_pdf.py --resultados R.json --contenido C.json --salida informe.pdf
     [--prueba | --final] [--html]
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from botops.redaccion import redactar  # noqa: E402

NAVEGADORES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "chrome", "msedge", "chromium", "google-chrome",
]
MESES_ES = {"01": "ene", "02": "feb", "03": "mar", "04": "abr", "05": "may", "06": "jun",
            "07": "jul", "08": "ago", "09": "sep", "10": "oct", "11": "nov", "12": "dic"}
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
SERIES = ["#2f6f8f", "#d08c2e", "#5b8c4a", "#9a4f7a", "#7a7a7a", "#3e4fa3"]
TABLA_MENSUAL = ["V01", "V02", "V03_nuevos", "V03_recurrentes", "V04", "V05_bot", "V05_humano", "V08_dentro",
                 "V08_fuera", "A01", "R02", "R03", "R06_solicitada", "R06_confirmada", "R07_error", "R07_no_soportado"]
TIEMPOS = {"A02": "Primera respuesta del bot", "A03": "Primera respuesta humana",
           "A04": "Derivación → respuesta humana", "A05": "Asignación → respuesta humana", "A09": "Tiempo hasta cierre"}
MAX_PALABRAS_RESUMEN = 350
MARCA_BORRADOR = "BORRADOR SIN VALIDACIÓN DE CIFRAS: NO ES UN INFORME"
MARCA_PRUEBA = "PRUEBA CON DATOS SINTÉTICOS: NO ES UN INFORME"


class ErrorInforme(Exception):
    pass


def esc(v) -> str:
    return html.escape("" if v is None else str(v))


def mes_corto(m: str) -> str:
    a, n = m.split("-")
    return f"{MESES_ES[n]} {a[2:]}"


def num(v, dec: int = 0) -> str:
    if v is None:
        return "s/d"
    if isinstance(v, float) and dec == 0 and not v.is_integer():
        dec = 1
    texto = f"{v:,.{dec}f}"
    return texto.replace(",", "\u202f").replace(".", ",")


def duracion(seg) -> str:
    if seg is None:
        return "s/d"
    seg = float(seg)
    if seg < 60:
        return f"{num(round(seg))} s"
    if seg < 3600:
        return f"{num(seg / 60, 1)} min"
    return f"{num(seg / 3600, 1)} h"


def _textos(valor, ruta=""):
    """Recorre el contenido y devuelve (ruta, texto) de cada cadena."""
    if isinstance(valor, (str, int, float)) and not isinstance(valor, bool):
        yield ruta, str(valor)  # un número también puede ser un teléfono o un documento
    elif isinstance(valor, dict):
        for k, v in valor.items():
            yield from _textos(v, f"{ruta}.{k}" if ruta else str(k))
    elif isinstance(valor, list):
        for i, v in enumerate(valor):
            yield from _textos(v, f"{ruta}[{i}]")


def validar_contenido(c: dict) -> None:
    for campo in ("titulo", "cuenta", "resumen", "bot", "hallazgos", "recomendaciones", "limitaciones",
                  "metodologia", "fuentes"):
        if not c.get(campo):
            raise ErrorInforme(f"contenido.json: falta «{campo}»")
    for i, h in enumerate(c["hallazgos"], 1):
        if not str(h.get("evidencia", "")).strip():
            raise ErrorInforme(f"hallazgo {i} sin evidencia: no se genera el informe")
    for i, r in enumerate(c["recomendaciones"], 1):
        if not str(r.get("evidencia", "")).strip() or not str(r.get("responsable", "")).strip():
            raise ErrorInforme(f"recomendación {i} sin evidencia o sin responsable propuesto")
    palabras = sum(len(p.split()) for p in c["resumen"])
    if palabras > MAX_PALABRAS_RESUMEN:
        raise ErrorInforme(f"resumen ejecutivo de {palabras} palabras: máximo {MAX_PALABRAS_RESUMEN} (una página)")
    # Solo se nombran los campos, nunca su contenido.
    sospechosos = [ruta for ruta, texto in _textos({k: v for k, v in c.items() if k != "evaluacion_cifras"})
                   if redactar(texto) != texto]
    if sospechosos:
        raise ErrorInforme("posibles datos personales o secretos en: " + ", ".join(sospechosos[:10]))


def huella(r: dict) -> str:
    """SHA-256 del resultados.json en forma canónica: liga la evaluación a estas cifras exactas."""
    return hashlib.sha256(json.dumps(r, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def verificar_final(r: dict, c: dict) -> None:
    ruta = c.get("evaluacion_cifras")
    if not ruta or not Path(ruta).is_file():
        raise ErrorInforme("--final exige «evaluacion_cifras» con la ruta de una evaluación independiente")
    ev = json.loads(Path(ruta).read_text(encoding="utf-8"))
    if not isinstance(ev, dict):
        raise ErrorInforme("la evaluación de cifras no es un objeto JSON")
    # Lista blanca: solo el valor exacto «validadas»; cualquier otro (vacío, «pendiente», «n/a»…) no vale.
    if ev.get("aprobado") is not True or ev.get("validacion_cifras") != "validadas":
        raise ErrorInforme("--final exige una evaluación aprobada con validacion_cifras = «validadas»")
    if ev.get("huella_resultados") != huella(r):
        raise ErrorInforme("--final: la evaluación no corresponde a este resultados.json (huella distinta)")
    if any("sintet" in str(f).lower() for f in r["meta"].get("fuentes", [])):
        raise ErrorInforme("--final no admite fuentes sintéticas")
    explic = c.get("conciliacion_explicaciones", {})
    faltan = [f'{x["mes"]}|{x["indicador"]}' for x in r.get("conciliacion", [])
              if x.get("explicar") and not str(explic.get(f'{x["mes"]}|{x["indicador"]}', "")).strip()]
    if faltan:
        raise ErrorInforme("--final: faltan explicaciones de conciliación para " + ", ".join(faltan[:10]))


def barras(meses: list[str], series: dict[str, dict], titulo: str, unidad: str, apiladas: bool = False,
           formato=num) -> str:
    """Barras mensuales (agrupadas o apiladas). Un valor None deja el hueco rotulado «s/d»."""
    an, al, iz, ab, ar = 680, 230, 46, 34, 14
    nombres = list(series)
    totales = []
    for m in meses:
        vals = [series[s].get(m) for s in nombres]
        validos = [v for v in vals if v is not None]
        totales.append(sum(validos) if apiladas else max(validos, default=0))
    tope = max(totales, default=0) or 1
    if formato is num:  # recuentos: escala de enteros divisible en 4 tramos
        tope = -(-tope // 4) * 4 if tope >= 4 else tope
    ancho_mes = (an - iz - 10) / max(len(meses), 1)
    partes = [f'<svg viewBox="0 0 {an} {al}" class="graf" role="img" aria-label="{esc(titulo)}">']
    for k in range(5):
        y = ar + (al - ar - ab) * k / 4
        partes.append(f'<line x1="{iz}" x2="{an - 10}" y1="{y:.1f}" y2="{y:.1f}" class="rej"/>'
                      f'<text x="{iz - 6}" y="{y + 4:.1f}" class="eje" text-anchor="end">'
                      f'{esc(formato(tope * (4 - k) / 4))}</text>')
    for i, m in enumerate(meses):
        x0 = iz + i * ancho_mes + 4
        w_total = ancho_mes - 8
        vals = [series[s].get(m) for s in nombres]
        if all(v is None for v in vals):
            partes.append(f'<text x="{x0 + w_total / 2:.1f}" y="{al - ab - 4}" class="sd" text-anchor="middle">s/d</text>')
        elif apiladas:
            base = al - ab
            for j, v in enumerate(vals):
                if not v:
                    continue
                h = (al - ar - ab) * v / tope
                base -= h
                partes.append(f'<rect x="{x0:.1f}" y="{base:.1f}" width="{w_total:.1f}" height="{h:.1f}" fill="{SERIES[j % 6]}"/>')
        else:
            w = w_total / len(nombres)
            for j, v in enumerate(vals):
                if v is None:
                    continue
                h = (al - ar - ab) * v / tope
                partes.append(f'<rect x="{x0 + j * w:.1f}" y="{al - ab - h:.1f}" width="{max(w - 1, 1):.1f}" '
                              f'height="{h:.1f}" fill="{SERIES[j % 6]}"/>')
        partes.append(f'<text x="{x0 + w_total / 2:.1f}" y="{al - ab + 16}" class="eje" text-anchor="middle">{esc(mes_corto(m))}</text>')
    partes.append("</svg>")
    leyenda = "".join(f'<span><i style="background:{SERIES[j % 6]}"></i>{esc(n)}</span>' for j, n in enumerate(nombres))
    return (f'<figure><figcaption>{esc(titulo)} <small>({esc(unidad)})</small></figcaption>{"".join(partes)}'
            f'<div class="leyenda">{leyenda}</div></figure>')


def no_disponible(titulo: str, motivo) -> str:
    return f'<div class="nd"><b>{esc(titulo)}</b>: No disponible. {esc(motivo or "")}</div>'


def tabla_tiempos(r: dict) -> str:
    filas, esperas = [], []
    for clave, nombre in TIEMPOS.items():
        t = r.get("tiempos", {}).get(clave)
        if not t:
            continue
        if t["estado"] != "calculado":
            filas.append(f'<tr><td>{esc(clave)} {esc(nombre)}</td><td colspan="5" class="ndc">No disponible: '
                         f'{esc(t.get("motivo"))}</td></tr>')
            continue
        tot = t.get("total") or {}
        filas.append(f'<tr><td>{esc(clave)} {esc(nombre)}</td><td>{esc(num(tot.get("n")))}</td>'
                     f'<td>{esc(duracion(tot.get("mediana")))}</td><td>{esc(duracion(tot.get("promedio")))}</td>'
                     f'<td>{esc(duracion(tot.get("p90")))}</td><td>{esc(num(t.get("sin_respuesta")))}</td></tr>')
        iv = t.get("intervalos") or {}
        if iv:
            esperas.append((clave, iv))
    html_t = (f'<h3>Tiempos (periodo principal, tiempo calendario)</h3><table class="datos"><tr><th>Tiempo</th><th>n</th>'
              f'<th>Mediana</th><th>Promedio</th><th>Percentil 90</th><th>Sin la respuesta esperada</th></tr>'
              f'{"".join(filas)}</table>')
    if esperas:
        cab = "".join(f"<th>{esc(k)}</th>" for k in esperas[0][1])
        cuerpo = "".join(f"<tr><td>{esc(c)}</td>" + "".join(f"<td>{esc(num(v))}</td>" for v in iv.values()) + "</tr>"
                         for c, iv in esperas)
        html_t += f'<h3>Distribución de esperas</h3><table class="datos mensual"><tr><th>Tiempo</th>{cab}</tr>{cuerpo}</table>'
    html_t += ('<p class="nota">Las esperas se calculan sobre las conversaciones que recibieron la respuesta esperada: '
               '<b>no incluyen la espera final de las pendientes al corte</b>, que se informa en su propia sección.</p>')
    return html_t


def seccion_pendientes(r: dict) -> str:
    p = r.get("pendientes") or {}
    if p.get("estado") != "calculado":
        return no_disponible("Pendientes al corte", p.get("motivo"))
    ant = p.get("antiguedad") or {}
    iv = p.get("intervalos") or {}
    cab = "".join(f"<th>{esc(k)}</th>" for k in iv)
    val = "".join(f"<td>{esc(num(v))}</td>" for v in iv.values())
    return (f'<h3>Pendientes al corte</h3><table class="datos"><tr><th>Total</th><th>Abiertas</th>'
            f'<th>Cerradas o archivadas sin respuesta</th><th>Con derivación</th><th>Antigüedad mediana</th>'
            f'<th>Antigüedad promedio</th><th>Antigüedad p90</th></tr><tr><td>{esc(num(p.get("total")))}</td>'
            f'<td>{esc(num(p.get("abiertas")))}</td><td>{esc(num(p.get("cerradas_o_archivadas_sin_respuesta")))}</td>'
            f'<td>{esc(num(p.get("con_derivacion")))}</td><td>{esc(duracion(ant.get("mediana")))}</td>'
            f'<td>{esc(duracion(ant.get("promedio")))}</td><td>{esc(duracion(ant.get("p90")))}</td></tr></table>'
            + (f'<table class="datos mensual"><tr><th>Antigüedad</th>{cab}</tr><tr><td>n</td>{val}</tr></table>' if iv else "")
            + f'<p class="nota">{esc(p.get("nota") or "")}. Una conversación archivada no se da por resuelta.</p>')


def seccion_picos(r: dict) -> str:
    pk = r.get("picos") or {}
    if pk.get("estado") != "calculado":
        return no_disponible("Días y horas de mayor demanda", pk.get("motivo"))
    matriz = pk["matriz"]
    tope = max((v for fila in matriz for v in fila), default=0) or 1
    cab = "".join(f"<th>{h}</th>" for h in range(24))
    filas = []
    for d, fila in zip(DIAS, matriz):
        celdas = "".join(f'<td style="background:rgba(47,111,143,{0.08 + 0.8 * v / tope:.2f})">{v or ""}</td>' for v in fila)
        filas.append(f"<tr><td>{d}</td>{celdas}</tr>")
    return (f'<h3>Días y horas de mayor demanda (mensajes entrantes, hora de Bogotá)</h3>'
            f'<table class="datos calor"><tr><th></th>{cab}</tr>{"".join(filas)}</table>')


def seccion_asesores(r: dict) -> str:
    a = r.get("asesores") or {}
    if a.get("estado") != "calculado":
        return no_disponible("Atención por asesor", a.get("motivo"))
    filas = "".join(f'<tr><td>{esc(k)}</td><td>{esc(num(v.get("n")))}</td><td>{esc(duracion(v.get("mediana")))}</td>'
                    f'<td>{esc(duracion(v.get("promedio")))}</td><td>{esc(duracion(v.get("p90")))}</td></tr>'
                    for k, v in sorted(a.get("filas", {}).items()))
    return (f'<h3>Atención por asesor (seudónimos)</h3><div class="nd">{esc(a.get("advertencia") or "")}</div>'
            f'<table class="datos"><tr><th>Asesor</th><th>Respuestas</th><th>Mediana</th><th>Promedio</th>'
            f'<th>Percentil 90</th></tr>{filas}</table>')


def construir_html(r: dict, c: dict, marca_texto: str | None) -> str:
    meta, ind = r["meta"], r["indicadores"]
    meses = meta["meses"]
    inc = meta.get("mes_incompleto")
    s = []
    marca = ""  # la marca va una sola vez, fija: Chrome la repite en cada página impresa

    # Portada
    s.append(f'<section class="portada">{marca}<h1>{esc(c["titulo"])}</h1>'
             f'<p class="sub">{esc(c["cuenta"])}</p>'
             f'<table class="ficha"><tr><th>Periodo principal</th><td>{esc(meta["desde"])} a {esc(meta["hasta"])}</td></tr>'
             f'<tr><th>Mes incompleto</th><td>{esc(inc + " (hasta el corte)" if inc else "—")}</td></tr>'
             f'<tr><th>Corte de datos</th><td>{esc(meta["corte"])}</td></tr>'
             f'<tr><th>Zona horaria</th><td>{esc(meta["zona"])}</td></tr>'
             f'<tr><th>Unidad de atención</th><td>{esc(meta.get("unidad_conversacion"))}</td></tr>'
             f'<tr><th>Meses sin cobertura</th><td>{esc(", ".join(meta.get("meses_sin_cobertura") or []) or "ninguno")}</td></tr>'
             f'</table></section>')

    # Resumen ejecutivo (máximo una página: validar_contenido limita las palabras)
    s.append(f'<section>{marca}<h2>Resumen ejecutivo</h2>' + "".join(f"<p>{esc(p)}</p>" for p in c["resumen"]) + "</section>")

    # Qué hace el bot
    filas = "".join(f'<tr><td>{esc(b["tema"])}</td><td>{esc(b.get("observado"))}</td><td>{esc(b.get("demostrado"))}</td></tr>'
                    for b in c["bot"])
    s.append(f'<section>{marca}<h2>Qué hace hoy el chatbot</h2><table class="datos"><tr><th>Tema</th>'
             f'<th>Configuración observada</th><th>Demostrado en registros</th></tr>{filas}</table>'
             f'<p class="nota">Que exista un flujo no demuestra que se use: solo la columna «Demostrado en registros» '
             f'se apoya en datos de actividad.</p></section>')

    # Tablero
    fichas = []
    for clave in ("V01", "V02", "V05_bot", "A01"):
        i = ind.get(clave)
        if i:
            cubiertos = i.get("meses_con_dato")
            fichas.append(f'<div class="kpi"><span>{esc(i["nombre"])}</span><b>'
                          f'{esc(num(i["total"]) if i["estado"] == "calculado" else "No disponible")}</b>'
                          f'<small>{esc(i["unidad"])} · periodo principal, {esc(cubiertos if cubiertos is not None else "s/d")} '
                          f'de {len(meses)} meses con dato</small></div>')
    for clave in ("A02", "A03"):
        t = r.get("tiempos", {}).get(clave)
        if t:
            tot = t.get("total") or {}
            valor = duracion(tot.get("mediana")) if t["estado"] == "calculado" else "No disponible"
            fichas.append(f'<div class="kpi"><span>{esc(TIEMPOS[clave])}: mediana</span><b>{esc(valor)}</b>'
                          f'<small>promedio {esc(duracion(tot.get("promedio")))} · p90 {esc(duracion(tot.get("p90")))} · '
                          f'n={esc(tot.get("n", "s/d"))}</small></div>')
    pend = r.get("pendientes", {})
    if pend:
        fichas.append(f'<div class="kpi"><span>Pendientes al corte</span><b>'
                      f'{esc(num(pend.get("total")) if pend.get("estado") == "calculado" else "No disponible")}</b>'
                      f'<small>sin respuesta posterior al último mensaje</small></div>')
    s.append(f'<section>{marca}<h2>Tablero de indicadores</h2><div class="kpis">{"".join(fichas)}</div>')

    # Tabla mensual
    cab = "".join(f"<th>{esc(mes_corto(m))}</th>" for m in meses)
    cab += "<th>Total periodo</th><th>Meses con dato</th>" + (f"<th>{esc(mes_corto(inc))}*</th>" if inc else "")
    cuerpo = []
    for clave in TABLA_MENSUAL:
        i = ind.get(clave)
        if not i:
            continue
        if i["estado"] != "calculado":
            cuerpo.append(f'<tr><td>{esc(clave)} {esc(i["nombre"])}</td><td colspan="{len(meses) + 2 + bool(inc)}" '
                          f'class="ndc">No disponible: {esc(i.get("motivo"))}</td></tr>')
            continue
        celdas = "".join(f"<td>{esc(num(i['mensual'].get(m)))}</td>" for m in meses)
        celdas += (f"<td><b>{esc(num(i['total']))}</b></td><td>{esc(num(i.get('meses_con_dato')))}</td>"
                   + (f"<td>{esc(num(i.get('incompleto')))}</td>" if inc else ""))
        cuerpo.append(f'<tr><td>{esc(clave)} {esc(i["nombre"])}</td>{celdas}</tr>')
    nota = ("s/d: sin dato (fuera de la cobertura de la fuente; no es cero). El total suma solo los meses con dato; "
            "en contactos cuenta contactos distintos.")
    if inc:
        nota += f" * {inc}: mes incompleto hasta el corte, fuera del total."
    s.append(f'<h3>Tabla mensual</h3><table class="datos mensual"><tr><th>Indicador</th>{cab}</tr>{"".join(cuerpo)}</table>'
             f'<p class="nota">{esc(nota)}</p>{tabla_tiempos(r)}{seccion_pendientes(r)}</section>')

    # Gráficos
    g = []
    v = ind.get("V01") or ind.get("V02")
    if v and v["estado"] == "calculado":
        g.append(barras(meses, {v["nombre"]: v["mensual"]}, f"Volumen mensual: {v['nombre']}", v["unidad"]))
    elif v:
        g.append(no_disponible("Volumen mensual", v.get("motivo")))
    for clave in ("A02", "A03"):
        t = r.get("tiempos", {}).get(clave)
        if not t:
            continue
        if t["estado"] != "calculado":
            g.append(no_disponible(TIEMPOS[clave], t.get("motivo")))
            continue
        med = {m: (x or {}).get("mediana") for m, x in t["mensual"].items()}
        p90 = {m: (x or {}).get("p90") for m, x in t["mensual"].items()}
        g.append(barras(meses, {"Mediana": med, "Percentil 90": p90}, f"{TIEMPOS[clave]} por mes", "tiempo calendario",
                        formato=duracion))
    can = r.get("canales", {})
    if can.get("estado") == "calculado":
        g.append(barras(meses, can["mensual"], "Distribución por canal", can.get("unidad", ""), apiladas=True))
        if can.get("advertencia"):
            g.append(f'<p class="nota">{esc(can["advertencia"])}</p>')
    elif can:
        g.append(no_disponible("Canales", can.get("motivo")))
    at = r.get("atencion", {})
    if at.get("estado") == "calculado":
        tipos = ["solo_bot", "solo_humanos", "mixta", "sin_respuesta", "no_clasificable"]
        serie = {t.replace("_", " "): {m: (at["mensual"].get(m) or {}).get(t) if at["mensual"].get(m) is not None else None
                                       for m in meses} for t in tipos}
        g.append(barras(meses, serie, "Tipo de atención", meta.get("unidad_conversacion", ""), apiladas=True))
        g.append('<p class="nota">«Solo bot» significa que no hubo mensajes de asesores; no equivale a «resuelta por el bot».</p>')
    elif at:
        g.append(no_disponible("Atención humana", at.get("motivo")))
    s.append(f'<section>{marca}<h2>Gráficos</h2>{"".join(g)}{seccion_picos(r)}{seccion_asesores(r)}</section>')

    # Hallazgos y recomendaciones
    hz = "".join(f'<tr><td>{n}</td><td>{esc(h["hallazgo"])}</td><td>{esc(h["evidencia"])}</td><td>{esc(h.get("impacto"))}</td></tr>'
                 for n, h in enumerate(c["hallazgos"], 1))
    rc = "".join(f'<tr><td>{esc(x["prioridad"])}</td><td>{esc(x["accion"])}</td><td>{esc(x["responsable"])}</td><td>{esc(x["evidencia"])}</td></tr>'
                 for x in c["recomendaciones"])
    s.append(f'<section>{marca}<h2>Principales hallazgos</h2><table class="datos"><tr><th>#</th><th>Hallazgo</th>'
             f'<th>Evidencia</th><th>Impacto</th></tr>{hz}</table><h2>Recomendaciones priorizadas</h2>'
             f'<table class="datos"><tr><th>Prioridad</th><th>Acción</th><th>Responsable propuesto</th><th>Evidencia</th></tr>{rc}</table></section>')

    # Limitaciones y anexo
    lim = "".join(f"<li>{esc(x)}</li>" for x in c["limitaciones"])
    met = "".join(f"<li>{esc(x)}</li>" for x in c["metodologia"])
    dec = "".join(f"<li>{esc(x)}</li>" for x in meta.get("decisiones", []))
    defs = "".join(f'<tr><td>{esc(k)}</td><td>{esc(i["nombre"])}</td><td>{esc(i["unidad"])}</td>'
                   f'<td>{esc("Calculado" if i["estado"] == "calculado" else "No disponible")}</td><td>{esc(i.get("motivo") or "")}</td></tr>'
                   for k, i in sorted(ind.items()))
    fu = "".join(f"<li>{esc(x)}</li>" for x in c["fuentes"])
    explic = c.get("conciliacion_explicaciones", {})
    conc = "".join(f'<tr><td>{esc(x["mes"])}</td><td>{esc(x["indicador"])}</td><td>{esc(num(x["calculado"]))}</td>'
                   f'<td>{esc(num(x["panel"]))}</td><td>{esc(num(x.get("dif_pct"), 1))} %</td>'
                   f'<td>{esc(explic.get(x["mes"] + "|" + x["indicador"]) or ("falta explicar" if x.get("explicar") else ""))}</td></tr>'
                   for x in r.get("conciliacion", []))
    s.append(f'<section>{marca}<h2>Limitaciones del análisis</h2><ul>{lim}</ul>'
             f'<h2>Anexo: metodología y fuentes</h2><h3>Reglas de cálculo</h3><ul>{met}</ul>'
             f'<p class="nota">Tiempo: {esc(meta.get("tiempo") or "calendario")}.</p>'
             + (f'<h3>Decisiones del cálculo</h3><ul>{dec}</ul>' if dec else "")
             + f'<h3>Fuentes</h3><ul>{fu}</ul><h3>Indicadores</h3><table class="datos"><tr><th>ID</th>'
             f'<th>Indicador</th><th>Unidad</th><th>Estado</th><th>Definición o motivo</th></tr>{defs}</table>'
             + (f'<h3>Conciliación con el panel</h3><table class="datos"><tr><th>Mes</th><th>Indicador</th><th>Calculado</th>'
                f'<th>Panel</th><th>Diferencia</th><th>Explicación</th></tr>{conc}</table>' if conc else "") + "</section>")
    fija = f'<div class="marca">{esc(marca_texto)}</div>' if marca_texto else ""
    return PLANTILLA.replace("{{TITULO}}", esc(c["titulo"])).replace("{{CUERPO}}", fija + "\n".join(s))


PLANTILLA = """<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{{TITULO}}</title><style>
@page{size:A4;margin:16mm 14mm}
body{font-family:"Segoe UI",Arial,sans-serif;color:#1f2a33;font-size:10.5pt;line-height:1.4}
section{page-break-after:always;position:relative}
h1{font-size:24pt;margin:60mm 0 4mm;color:#1d4e66}h2{font-size:15pt;color:#1d4e66;border-bottom:2px solid #1d4e66;padding-bottom:2px}
h3{font-size:12pt;margin-top:14px}.sub{font-size:13pt;color:#4a5a66}
table{border-collapse:collapse;width:100%}.ficha{width:auto;margin-top:16mm}.ficha th{text-align:left;padding:3px 14px 3px 0;color:#4a5a66}
.datos th,.datos td{border:1px solid #c9d3da;padding:3px 5px;vertical-align:top}.datos th{background:#eaf0f3}
.mensual{font-size:8pt}.mensual td{text-align:right}.mensual td:first-child{text-align:left}
.calor{font-size:6.5pt}.calor td{text-align:center;padding:2px 1px}
.ndc{text-align:left!important;color:#8a5a00}.nota{font-size:8.5pt;color:#4a5a66}
.kpis{display:flex;flex-wrap:wrap;gap:8px}.kpi{border:1px solid #c9d3da;border-radius:6px;padding:8px;width:30%}
.kpi span{display:block;font-size:9pt;color:#4a5a66}.kpi b{font-size:18pt;color:#1d4e66}.kpi small{display:block;color:#6a7a86}
figure{margin:8px 0 14px}figcaption{font-weight:600}.graf{width:100%;height:auto}
.rej{stroke:#e2e8ec}.eje{font-size:9px;fill:#4a5a66}.sd{font-size:9px;fill:#8a5a00}
.leyenda{font-size:8.5pt}.leyenda span{margin-right:10px}.leyenda i{display:inline-block;width:9px;height:9px;margin-right:3px}
.nd{border-left:3px solid #d08c2e;background:#fbf4e8;padding:6px 8px;margin:8px 0}
.marca{position:fixed;top:0;right:0;z-index:9;background:#b00020;color:#fff;font-weight:700;padding:3px 8px;font-size:9pt}
</style></head><body>{{CUERPO}}</body></html>"""


def navegador() -> str:
    for n in NAVEGADORES:
        if Path(n).is_file():
            return n
        if shutil.which(n):
            return shutil.which(n)
    raise ErrorInforme("no se encontró Chrome ni Edge para imprimir el PDF")


def imprimir(html_texto: str, salida: Path) -> None:
    with tempfile.TemporaryDirectory(prefix="informe-") as tmp:
        origen = Path(tmp) / "informe.html"
        origen.write_text(html_texto, encoding="utf-8")
        perfil = Path(tmp) / "perfil"
        r = subprocess.run([navegador(), "--headless=new", "--disable-gpu", "--no-first-run",
                            f"--user-data-dir={perfil}", "--no-pdf-header-footer",
                            f"--print-to-pdf={salida.resolve()}", origen.resolve().as_uri()],
                           capture_output=True, text=True, timeout=120)
        if not salida.is_file() or salida.stat().st_size == 0:
            raise ErrorInforme(f"el navegador no generó el PDF (código {r.returncode})")


def generar(resultados: dict, contenido: dict, prueba: bool = False, final: bool = False) -> str:
    """Valida y devuelve el HTML. Sin --final, siempre con marca de borrador o de prueba."""
    if prueba and final:
        raise ErrorInforme("--prueba y --final son incompatibles")
    validar_contenido(contenido)
    if final:
        verificar_final(resultados, contenido)
    marca = MARCA_PRUEBA if prueba else (None if final else MARCA_BORRADOR)
    return construir_html(resultados, contenido, marca)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--resultados", required=True)
    p.add_argument("--contenido", required=True)
    p.add_argument("--salida", required=True)
    grupo = p.add_mutually_exclusive_group()
    grupo.add_argument("--prueba", action="store_true", help="datos sintéticos: marca cada página como prueba")
    grupo.add_argument("--final", action="store_true", help="sin marca; exige cifras validadas por evaluación independiente")
    p.add_argument("--html", action="store_true", help="guarda también el HTML junto al PDF")
    a = p.parse_args(argv)
    try:
        r = json.loads(Path(a.resultados).read_text(encoding="utf-8"))
        c = json.loads(Path(a.contenido).read_text(encoding="utf-8"))
        texto = generar(r, c, a.prueba, a.final)
        salida = Path(a.salida)
        if a.html:
            salida.with_suffix(".html").write_text(texto, encoding="utf-8")
        imprimir(texto, salida)
    except ErrorInforme as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"PDF generado: {a.salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
