"""Consulta local de la base de conocimiento de LucidBot (`conocimiento/lucidbot/`).

Busca términos en los Markdown y devuelve archivo, línea y el texto de la línea, para citar
la fuente en lugar de copiar documentos enteros. Solo lee: sin red, sin cuentas, sin datos de clientes.

  python herramientas/botops/consultar_conocimiento.py "enviar flujo" [--limite 10] [--raiz RUTA]

Primero salen las líneas con todos los términos y después las que tienen al menos la mitad,
marcadas «[parcial]» (sin distinguir mayúsculas, tildes ni plural en -s). Las líneas con marcas de estado ([Documentada], [Comprobada], [Inferido], [Sin confirmar]…) se
muestran primero, porque dicen cuánto vale la fuente.
"""
from __future__ import annotations

import argparse
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
BASE = RAIZ / "conocimiento" / "lucidbot"
# Material restringido de cursos (Skool, Lucid Academy, notebook): nunca se cita, tampoco con --raiz.
RESTRINGIDO = {"skool", "lucid-academy", "notebook-c2"}
VACIAS = {"a", "al", "como", "con", "de", "del", "el", "en", "es", "la", "las", "lo", "los", "o", "para",
          "por", "que", "se", "sin", "su", "un", "una", "y"}
MARCAS = ("[documentada]", "[comprobada]", "capacidad comprobada", "[comercial]", "[inferido]",
          "[sin confirmar]", "[por comprobar]", "leída", "[observado]")


def _normal(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in sin_tildes if not unicodedata.combining(c)).lower()


def buscar(consulta: str, base: Path = BASE, limite: int = 10) -> list[dict]:
    terminos = [t for t in _normal(consulta).split() if t and t not in VACIAS]
    if not terminos:
        raise ValueError("la consulta está vacía")
    if not base.is_dir():
        raise FileNotFoundError(f"no existe la base de conocimiento: {base}")
    # Raíz simple: «flujos» encuentra «flujo» y al revés.
    raices = [t[:-1] if len(t) > 3 and t.endswith("s") else t for t in terminos]
    # Coincidencia parcial: la mitad de los términos como mínimo (una pregunta en lenguaje natural
    # rara vez repite todas sus palabras en la misma línea; la prueba funcional del 2026-11-04 lo mostró).
    minimo = max(1, (len(raices) + 1) // 2)
    hallados = []
    for ruta in sorted(base.rglob("*.md")):
        if RESTRINGIDO & {parte.lower() for parte in ruta.resolve().parts}:
            continue
        try:
            lineas = ruta.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for n, linea in enumerate(lineas, 1):
            normal = _normal(linea)
            aciertos = sum(r in normal for r in raices)
            if aciertos >= minimo:
                marcada = any(m in normal for m in MARCAS)
                hallados.append({"archivo": ruta.relative_to(base.parents[1]).as_posix(), "linea": n,
                                 "texto": linea.strip()[:300], "con_estado": marcada,
                                 "completa": aciertos == len(raices)})
    hallados.sort(key=lambda h: (not h["completa"], not h["con_estado"], h["archivo"], h["linea"]))
    return hallados[:limite]


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Consulta local de conocimiento/lucidbot")
    p.add_argument("consulta")
    p.add_argument("--limite", type=int, default=10)
    p.add_argument("--raiz", type=Path, default=BASE, help="carpeta de conocimiento (por defecto conocimiento/lucidbot)")
    a = p.parse_args(argv)
    try:
        hallados = buscar(a.consulta, a.raiz, a.limite)
    except (ValueError, FileNotFoundError) as e:
        print(f"consultar_conocimiento: {e}", file=sys.stderr)
        return 2
    if not hallados:
        print("Sin resultados: no hay evidencia local. No lo des por inexistente en la plataforma; "
              "márcalo [Por comprobar] o pide investigarlo (skill actualizar-conocimiento).")
        return 1
    for h in hallados:
        parcial = "" if h["completa"] else "[parcial] "
        print(f"{h['archivo']}:{h['linea']}: {parcial}{h['texto']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
