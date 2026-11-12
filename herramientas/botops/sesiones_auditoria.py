"""Indicadores por sesión de la auditoría trimestral de LucidBot, a partir de metadatos de mensajes.

Definiciones: docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md §6 (no se varían).
- Sesión: mensajes de un mismo contacto sin pausas mayores a 24 h.
- Mensaje humano: saliente cuyo emisor no es el bot.
- Espera (W): t(1.ª respuesta humana) − t(último mensaje del bot previo); si no hubo bot,
  − t(1.er mensaje entrante de la sesión).
- Sesión solo bot: sin ningún mensaje humano. Sesión sin respuesta: su último mensaje es entrante.
Añadido por encargo: quién inicia la sesión (bot, paciente o asesor) y el tramo respecto a
una fecha de corte, para no mezclar el antes y el después de un cambio.

Entrada: archivos JSONL del censo seudonimizado, un mensaje por línea:
    {"c": "<seudónimo de contacto>", "d": 1|0, "s": "0"|"<seudónimo de asesor>", "t": <época en s o ms>}
`d` = 1 entrante, 0 saliente; `s` = "0" si lo envió el bot. Sin texto ni datos personales.
Las líneas sin `t` (por ejemplo, la ficha del contacto) se ignoran.

Limitación que siempre se declara: por la regla de 24 h, una espera mayor a un día queda como
«sin respuesta» y la cola larga se subestima.

Uso:
    python -m botops.sesiones_auditoria <archivo-o-carpeta> --desde 2026-07-01 --hasta 2026-10-31 --corte 2026-10-06
"""
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ZONA = timezone(timedelta(hours=-5))  # America/Bogota, sin horario de verano
VENTANA_SESION = 24 * 3600
BOT = "0"


@dataclass(frozen=True)
class Mensaje:
    t: float          # época en segundos
    entrante: bool
    emisor: str       # BOT o seudónimo de asesor; vacío en entrantes

    @property
    def humano(self) -> bool:
        return not self.entrante and self.emisor != BOT

    @property
    def bot(self) -> bool:
        return not self.entrante and self.emisor == BOT


def _segundos(t) -> float:
    t = float(t)
    return t / 1000 if t > 1e11 else t  # milisegundos si el número es demasiado grande para segundos


def leer(ruta: Path) -> dict[str, list[Mensaje]]:
    """Mensajes por contacto, ordenados por tiempo. Acepta un archivo .jsonl o una carpeta con varios.
    Un mensaje repetido (mismo contacto, tiempo, dirección y emisor) se cuenta una sola vez."""
    ruta = Path(ruta)
    archivos = sorted(ruta.glob("*.jsonl")) if ruta.is_dir() else [ruta]
    vistos: dict[str, set] = defaultdict(set)
    for archivo in archivos:
        with open(archivo, encoding="utf-8") as f:
            for n, linea in enumerate(f, 1):
                linea = linea.strip()
                if not linea:
                    continue
                reg = json.loads(linea)
                if "t" not in reg or "d" not in reg:
                    continue
                if "c" not in reg:
                    raise ValueError(f"{archivo.name}:{n}: mensaje sin contacto")
                entrante = int(reg["d"]) == 1
                vistos[str(reg["c"])].add((_segundos(reg["t"]), entrante, "" if entrante else str(reg.get("s", ""))))
    return {c: [Mensaje(*m) for m in sorted(ms)] for c, ms in vistos.items()}


def partir_sesiones(mensajes: list[Mensaje], ventana: int = VENTANA_SESION) -> list[list[Mensaje]]:
    sesiones: list[list[Mensaje]] = []
    for m in mensajes:
        if sesiones and m.t - sesiones[-1][-1].t <= ventana:
            sesiones[-1].append(m)
        else:
            sesiones.append([m])
    return sesiones


def describir(sesion: list[Mensaje]) -> dict:
    """Clasificación de una sesión según §6, más quién la inicia."""
    primero = sesion[0]
    inicia = "paciente" if primero.entrante else ("bot" if primero.bot else "asesor")
    indice_humano = next((i for i, m in enumerate(sesion) if m.humano), None)
    espera = None
    if indice_humano is not None:
        previos = sesion[:indice_humano]
        bots = [m for m in previos if m.bot]
        entrantes = [m for m in previos if m.entrante]
        if bots:
            espera = sesion[indice_humano].t - bots[-1].t
        elif entrantes:
            espera = sesion[indice_humano].t - entrantes[0].t
    return {
        "inicio": primero.t,
        "inicia": inicia,
        "solo_bot": indice_humano is None,
        "sin_respuesta": sesion[-1].entrante,
        "con_entrante": any(m.entrante for m in sesion),
        "espera": espera,
        "mensajes_bot": sum(1 for m in sesion if m.bot),
        "mensajes_humano": sum(1 for m in sesion if m.humano),
        "mensajes_entrantes": sum(1 for m in sesion if m.entrante),
    }


def percentil(valores: list[float], p: float) -> float | None:
    """Rango más cercano: el valor en la posición ⌈p·n⌉ de la lista ordenada."""
    if not valores:
        return None
    orden = sorted(valores)
    return orden[max(0, math.ceil(p * len(orden)) - 1)]


def mediana(valores: list[float]) -> float | None:
    if not valores:
        return None
    orden = sorted(valores)
    mitad = len(orden) // 2
    return orden[mitad] if len(orden) % 2 else (orden[mitad - 1] + orden[mitad]) / 2


def _minutos(segundos: float | None) -> float | None:
    return None if segundos is None else round(segundos / 60, 1)


def _pct(parte: int, total: int) -> float | None:
    return round(100 * parte / total, 1) if total else None


def _indicadores(filas: list[dict]) -> dict:
    n = len(filas)
    esperas = [f["espera"] for f in filas if f["espera"] is not None]
    solo_bot = sum(1 for f in filas if f["solo_bot"])
    sin_respuesta = sum(1 for f in filas if f["sin_respuesta"])
    resueltas_bot = sum(1 for f in filas if f["solo_bot"] and not f["sin_respuesta"])
    return {
        "sesiones": n,
        "solo_bot": solo_bot, "solo_bot_pct": _pct(solo_bot, n),
        "sin_respuesta": sin_respuesta, "sin_respuesta_pct": _pct(sin_respuesta, n),
        "solo_bot_con_respuesta": resueltas_bot, "solo_bot_con_respuesta_pct": _pct(resueltas_bot, n),
        "con_humano": n - solo_bot, "con_humano_pct": _pct(n - solo_bot, n),
        "mensajes_bot": sum(f["mensajes_bot"] for f in filas),
        "mensajes_humano": sum(f["mensajes_humano"] for f in filas),
        "mensajes_entrantes": sum(f["mensajes_entrantes"] for f in filas),
        "esperas": len(esperas),
        "espera_mediana_min": _minutos(mediana(esperas)),
        "espera_p90_min": _minutos(percentil(esperas, 0.9)),
        "esperas_hasta_15_min_pct": _pct(sum(1 for e in esperas if e <= 900), len(esperas)),
        "esperas_hasta_60_min_pct": _pct(sum(1 for e in esperas if e <= 3600), len(esperas)),
        "esperas_mas_de_4_h_pct": _pct(sum(1 for e in esperas if e > 4 * 3600), len(esperas)),
    }


def resumir(por_contacto: dict[str, list[Mensaje]], desde: date, hasta: date, corte: date | None = None) -> dict:
    """Indicadores por tramo, mes y quién inicia. Una sesión pertenece al mes y al tramo de su
    primer mensaje (hora de Bogotá). El tramo A es anterior a `corte`; el B, desde `corte`."""
    filas = []
    for mensajes in por_contacto.values():
        for sesion in partir_sesiones(mensajes):
            d = describir(sesion)
            dia = datetime.fromtimestamp(d["inicio"], ZONA).date()
            if not (desde <= dia <= hasta):
                continue
            d["mes"] = dia.strftime("%Y-%m")
            d["dia"] = dia
            d["tramo"] = "unico" if corte is None else ("A" if dia < corte else "B")
            filas.append(d)

    def tabla(clave):
        grupos: dict = defaultdict(list)
        for f in filas:
            grupos[clave(f)].append(f)
        return {" | ".join(k) if isinstance(k, tuple) else k: _indicadores(v) for k, v in sorted(grupos.items())}

    ultimo_bot_a_paciente = max((f["dia"] for f in filas if f["inicia"] == "paciente" and f["mensajes_bot"]), default=None)
    return {
        "periodo": {"desde": desde.isoformat(), "hasta": hasta.isoformat(), "corte": corte.isoformat() if corte else None},
        "contactos_con_sesion": len({c for c, ms in por_contacto.items()
                                     if any(desde <= datetime.fromtimestamp(m.t, ZONA).date() <= hasta for m in ms)}),
        "total": _indicadores(filas),
        "por_tramo": tabla(lambda f: f["tramo"]),
        "por_tramo_e_inicia": tabla(lambda f: (f["tramo"], f["inicia"])),
        "por_mes": tabla(lambda f: f["mes"]),
        "por_mes_e_inicia": tabla(lambda f: (f["mes"], f["inicia"])),
        "ultimo_dia_con_bot_en_sesion_de_paciente": ultimo_bot_a_paciente.isoformat() if ultimo_bot_a_paciente else None,
        "limitacion": "Las esperas mayores a 24 h quedan como sesiones sin respuesta; la cola larga se subestima.",
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("ruta")
    p.add_argument("--desde", required=True)
    p.add_argument("--hasta", required=True)
    p.add_argument("--corte", help="primer día del tramo B (AAAA-MM-DD)")
    a = p.parse_args(argv)
    r = resumir(leer(Path(a.ruta)), date.fromisoformat(a.desde), date.fromisoformat(a.hasta),
                date.fromisoformat(a.corte) if a.corte else None)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
