"""Volúmenes mensuales a partir de exportaciones agregadas por día del panel de LucidBot.

Auditoría trimestral (docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md, F2).
Entrada: CSV con una columna `date` (AAAA-MM-DD) y una o más columnas numéricas.
No lee datos personales: son recuentos por día. Las cifras del panel son de
contraste, no resultados (§3.4); este módulo solo las suma por mes y declara
desde qué día hay dato, para no presentar como cero un mes sin eventos.

Uso:
    python -m botops.volumenes_panel <carpeta> --desde 2026-08-01 --hasta 2026-10-31
"""
from __future__ import annotations

import argparse
import csv
import json
from datetime import date
from pathlib import Path


def leer_serie(ruta: Path) -> tuple[list[str], list[tuple[date, list[float]]]]:
    """Columnas numéricas y filas (día, valores) de un CSV por día. Vacío = 0."""
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        filas = [r for r in csv.reader(f) if r]
    if not filas or filas[0][0].strip().lower() != "date":
        raise ValueError(f"{ruta.name}: la primera columna no es 'date'")
    columnas = [c.strip() for c in filas[0][1:]]
    serie = []
    for fila in filas[1:]:
        dia = date.fromisoformat(fila[0].strip()[:10])
        valores = [float(v) if v.strip() else 0.0 for v in fila[1:1 + len(columnas)]]
        valores += [0.0] * (len(columnas) - len(valores))
        serie.append((dia, valores))
    return columnas, sorted(serie)


def resumir(columnas: list[str], serie: list[tuple[date, list[float]]], desde: date, hasta: date) -> dict:
    """Suma por mes dentro de [desde, hasta] y cobertura real de cada columna.

    `primer_dia_con_dato` es el primer día de TODA la serie con valor distinto de
    cero: si cae dentro del periodo, los meses anteriores a él no tienen dato
    (no son cero) y el mes en que cae es parcial.
    """
    salida = {"cobertura": {"desde": serie[0][0].isoformat(), "hasta": serie[-1][0].isoformat()} if serie else None,
              "columnas": {}}
    for i, columna in enumerate(columnas):
        con_dato = [d for d, v in serie if v[i] != 0]
        primero = con_dato[0] if con_dato else None
        meses: dict[str, dict] = {}
        for dia, valores in serie:
            if not (desde <= dia <= hasta):
                continue
            mes = meses.setdefault(dia.strftime("%Y-%m"), {"total": 0.0, "dias": 0, "estado": "completo"})
            mes["total"] += valores[i]
            mes["dias"] += 1
        for clave, mes in meses.items():
            if primero is None or clave < primero.strftime("%Y-%m"):
                mes["estado"], mes["total"] = "sin dato", None
            elif clave == primero.strftime("%Y-%m") and primero.day > 1:
                mes["estado"] = f"parcial desde {primero.isoformat()}"
        salida["columnas"][columna] = {
            "primer_dia_con_dato": primero.isoformat() if primero else None,
            "meses": meses,
            "total_periodo": sum(m["total"] for m in meses.values() if m["total"] is not None) if primero else None,
        }
    return salida


def resumir_carpeta(carpeta: Path, desde: date, hasta: date) -> dict:
    """Resume cada CSV por día de la carpeta; los que no tienen columna `date` se omiten y se listan."""
    resultado, omitidos = {}, []
    for ruta in sorted(Path(carpeta).glob("*.csv")):
        try:
            columnas, serie = leer_serie(ruta)
        except ValueError:
            omitidos.append(ruta.name)
            continue
        resultado[ruta.name] = resumir(columnas, serie, desde, hasta)
    return {"periodo": {"desde": desde.isoformat(), "hasta": hasta.isoformat()},
            "archivos": resultado, "sin_serie_diaria": omitidos}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("carpeta")
    p.add_argument("--desde", required=True)
    p.add_argument("--hasta", required=True)
    a = p.parse_args(argv)
    print(json.dumps(resumir_carpeta(Path(a.carpeta), date.fromisoformat(a.desde), date.fromisoformat(a.hasta)),
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
