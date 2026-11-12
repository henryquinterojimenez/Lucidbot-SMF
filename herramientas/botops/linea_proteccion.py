"""Línea de protección: comprueba que los recursos que no se deben tocar siguen como estaban.

Compara una línea base (identificador y nombre de cada flujo protegido) con la lista de
flujos que devuelve la API oficial (solo GET). La API no entrega el contenido de un flujo:
esta comprobación detecta que un flujo protegido se borró o se renombró, no que se editó
por dentro. Eso último se revisa en el panel («Versiones del Flujo»).

Uso (desde herramientas/):
    python -m botops.linea_proteccion <cliente> <ruta-linea-base.json>
Sale con código 1 si algún flujo protegido falta o cambió de nombre.
"""
import json
import sys
from pathlib import Path


def _lista(datos):
    if isinstance(datos, dict) and isinstance(datos.get("data"), list):
        return datos["data"]
    return datos if isinstance(datos, list) else []


def comparar(linea_base, flujos):
    """Devuelve {"intactos": [...], "faltan": [...], "renombrados": [...]} por identificador."""
    actuales = {str(f.get("id")): f.get("name") for f in _lista(flujos) if isinstance(f, dict)}
    resultado = {"intactos": [], "faltan": [], "renombrados": []}
    for protegido in linea_base["flujos_protegidos"]:
        ident = str(protegido["id"])
        if ident not in actuales:
            resultado["faltan"].append(ident)
        elif actuales[ident] != protegido["nombre"]:
            resultado["renombrados"].append(ident)
        else:
            resultado["intactos"].append(ident)
    resultado["total_flujos_en_la_cuenta"] = len(actuales)
    resultado["ok"] = not resultado["faltan"] and not resultado["renombrados"]
    return resultado


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    cliente, ruta = argv[0], Path(argv[1])
    from botops.aislamiento import cargar_politica
    from botops.conector_lucidbot import ConectorLucidBot

    linea_base = json.loads(ruta.read_text(encoding="utf-8"))
    if linea_base.get("cliente") != cliente:
        print("La línea base no es de este cliente.")
        return 2
    raiz = Path(__file__).resolve().parents[2]
    _, datos = ConectorLucidBot(cargar_politica(cliente, raiz)).llamar("GET", "/accounts/flows")
    resultado = comparar(linea_base, datos)
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    return 0 if resultado["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
