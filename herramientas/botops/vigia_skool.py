"""Vigía semanal de Skool (cliente `comun`): decide cuándo toca revisar y compara índices.

No abre el navegador ni lee Skool: eso lo hace la skill `revisar-skool` con la sesión
de la persona. Aquí solo vive lo comprobable con pruebas:

- `toca_revisar`: hay un domingo sin revisar entre la última revisión y hoy.
- `comparar`: lecciones nuevas, cambiadas y retiradas entre dos índices.
- estado en `tareas/vigia-skool.json` (fecha de la última revisión y ruta del material).

El índice de lecciones (identificadores de material restringido) vive fuera de Git,
en la carpeta de material que indica el estado.

Uso: python herramientas/botops/vigia_skool.py estado | marcar [AAAA-MM-DD] | comparar <base.json> <actual.json>
"""
from __future__ import annotations

import json
import sys
from datetime import date, timedelta
from pathlib import Path

ESTADO = "tareas/vigia-skool.json"
INDICE = "cola-audiovisual/indice-skool.json"
_DOMINGO = 6  # date.weekday(): lunes = 0


def ultimo_domingo(hoy: date) -> date:
    """El domingo más reciente que no es posterior a `hoy`."""
    return hoy - timedelta(days=(hoy.weekday() - _DOMINGO) % 7)


def toca_revisar(hoy: date, ultima: date | None) -> bool:
    """True si nunca se revisó o si hay un domingo posterior a la última revisión."""
    return ultima is None or ultima < ultimo_domingo(hoy)


def leer_estado(raiz: Path) -> dict:
    ruta = raiz / ESTADO
    if not ruta.is_file():
        return {}
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return datos if isinstance(datos, dict) else {}


def ultima_revision(raiz: Path) -> date | None:
    try:
        return date.fromisoformat(str(leer_estado(raiz).get("ultima_revision", "")))
    except ValueError:
        return None


def marcar(raiz: Path, dia: date, resumen: str = "") -> dict:
    """Registra que la revisión de `dia` se hizo. Conserva el resto del estado."""
    estado = leer_estado(raiz)
    estado["ultima_revision"] = dia.isoformat()
    if resumen:
        estado["ultimo_resumen"] = resumen[:300]
    ruta = raiz / ESTADO
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return estado


def comparar(base: dict, actual: dict) -> dict:
    """Compara dos índices `{curso: {leccion: huella}}`.

    Devuelve listas ordenadas de pares (curso, lección): `nuevas`, `cambiadas`, `retiradas`,
    más `cursos_nuevos` y `cursos_retirados`.
    """
    nuevas, cambiadas, retiradas = [], [], []
    for curso, lecciones in actual.items():
        antes = base.get(curso, {})
        for leccion, huella in lecciones.items():
            if leccion not in antes:
                nuevas.append((curso, leccion))
            elif antes[leccion] != huella:
                cambiadas.append((curso, leccion))
    for curso, lecciones in base.items():
        ahora = actual.get(curso, {})
        retiradas.extend((curso, leccion) for leccion in lecciones if leccion not in ahora)
    return {"nuevas": sorted(nuevas), "cambiadas": sorted(cambiadas), "retiradas": sorted(retiradas),
            "cursos_nuevos": sorted(set(actual) - set(base)),
            "cursos_retirados": sorted(set(base) - set(actual))}


def aviso_inicio(raiz: Path, hoy: date | None = None) -> str:
    """Línea para el informe de inicio de sesión; cadena vacía si no toca o no está configurado."""
    if not (raiz / ESTADO).is_file():
        return ""
    ultima = ultima_revision(raiz)
    if not toca_revisar(hoy or date.today(), ultima):
        return ""
    desde = ultima.isoformat() if ultima else "nunca"
    return (f"Vigia de Skool: toca la revision semanal (ultima: {desde}). "
            "Ejecutar la skill revisar-skool con Chrome abierto y la sesion de Skool iniciada.")


def main(argv: list[str]) -> int:
    raiz = Path(__file__).resolve().parents[2]
    orden = argv[1] if len(argv) > 1 else "estado"
    if orden == "estado":
        ultima = ultima_revision(raiz)
        print(json.dumps({"ultima_revision": ultima.isoformat() if ultima else None,
                          "toca_revisar": toca_revisar(date.today(), ultima),
                          "material": leer_estado(raiz).get("material"), "indice": INDICE},
                         ensure_ascii=False))
        return 0
    if orden == "marcar":
        dia = date.fromisoformat(argv[2]) if len(argv) > 2 else date.today()
        print(json.dumps(marcar(raiz, dia, " ".join(argv[3:])), ensure_ascii=False))
        return 0
    if orden == "comparar" and len(argv) == 4:
        base = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
        actual = json.loads(Path(argv[3]).read_text(encoding="utf-8"))
        print(json.dumps(comparar(base.get("cursos", base), actual.get("cursos", actual)), ensure_ascii=False))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
