"""Genera los workflows sintéticos de HTTP con reintentos (T-20261029-02) y su archivo de casos.

Dos variantes del mismo flujo:
- «regular» (botops-http-reintentos-sintetico.json): un evento por pasada y errores por la salida
  normal; es la que reintenta en n8n 2.45.5.
- «salida_error» (botops-http-reintentos-continueerroroutput-sintetico.json): onError =
  continueErrorOutput sobre todos los items en un solo lote; es el diseño inicial. Con un lote de varios items
  el reintento depende de que falle el PRIMER item de la salida 0 (n8n-core), no de cada item.

Uso: python conectores/n8n/workflows/generador/generar_http_reintentos.py conectores/n8n/workflows
Los JSON versionados son su salida; pruebas/test_workflow_http_reintentos.py comprueba que coinciden.
No se conecta con nada ni ejecuta n8n. El único destino es un receptor simulado en 127.0.0.1
(conectores/n8n/workflows/receptor/receptor_simulado.py).
"""
import json
import sys
from pathlib import Path

salida = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
salida.mkdir(parents=True, exist_ok=True)

PUERTO = 18765
BASE = f"http://127.0.0.1:{PUERTO}"
MAX_INTENTOS = 3
ESPERA_MS = 500
TIMEOUT_MS = 2000
DEMORA_LENTO_S = 6
ID_EVENTO = "={{ $('Quitar duplicados').item.json.id_evento }}"


def ev(id_evento, ruta):
    return {"id_evento": id_evento, "ruta": ruta, "sintetico": True}


casos = [
    ("exito", ev("ev-h01", "ok"), {"salida": "exito", "solicitudes_al_receptor": 1}),
    ("fallo temporal recuperado con reintentos", ev("ev-h02", "temporal-ev-h02"),
     {"salida": "exito", "solicitudes_al_receptor": 3}),
    ("fallo permanente (4xx)", ev("ev-h03", "permanente"),
     {"salida": "error",
      "solicitudes_al_receptor": "1 si n8n no reintenta un 4xx; 3 si lo reintenta (la skill dice que reintenta cualquier error; se observa)"}),
    ("tiempo agotado", ev("ev-h04", "lento"), {"salida": "error", "solicitudes_al_receptor": MAX_INTENTOS}),
    ("duplicado descartado antes de la red", ev("ev-h01", "ok"),
     {"salida": "descartado_duplicado", "solicitudes_al_receptor": 0}),
    ("limite de intentos agotado (503 siempre)", ev("ev-h05", "siempre-503"),
     {"salida": "error", "solicitudes_al_receptor": MAX_INTENTOS}),
]


def nodo(nombre, tipo, version, parametros, x, y, **extra):
    n = {"id": "botops-" + nombre.lower().replace(" ", "-").replace(":", "").replace("¿", "").replace("?", ""),
         "name": nombre, "type": tipo, "typeVersion": version, "position": [x, y], "parameters": parametros}
    n.update(extra)
    return n


def asignar(nombre, pares, x, y, notas):
    asign = [{"id": f"{nombre}-{i}", "name": k, "value": v, "type": t} for i, (k, v, t) in enumerate(pares)]
    return nodo(nombre, "n8n-nodes-base.set", 3.4,
                {"mode": "manual", "assignments": {"assignments": asign}, "includeOtherFields": False, "options": {}},
                x, y, notes=notas, notesInFlow=True)


def construir(variante):
    bucle = variante == "regular"
    on_error = "continueRegularOutput" if bucle else "continueErrorOutput"
    if bucle:
        nota_http = ("Destino SIMULADO en 127.0.0.1. Reintentos acotados. Un evento por ejecución del nodo (bucle de 1): "
                     "el motor reintenta toda la ejecución del nodo y solo si el primer item de la salida 0 trae «error».")
    else:
        nota_http = ("Destino SIMULADO en 127.0.0.1. Con continueErrorOutput y un lote de varios items, el motor "
                     "reintenta solo si el PRIMER item de la salida 0 trae error; los fallos de otros items no se reintentan "
                     "(ver docs/n8n-pruebas-local.md, §12).")
    http = nodo("Llamar al receptor simulado", "n8n-nodes-base.httpRequest", 4.5,
                {"method": "GET", "url": f"={BASE}/{{{{ $json.ruta }}}}", "authentication": "none",
                 "sendHeaders": True,
                 "headerParameters": {"parameters": [{"name": "X-Id-Evento", "value": "={{ $json.id_evento }}"}]},
                 "options": {"timeout": TIMEOUT_MS}},
                1100 if bucle else 880, 300, retryOnFail=True, maxTries=MAX_INTENTOS, waitBetweenTries=ESPERA_MS,
                onError=on_error, notes=nota_http, notesInFlow=True)
    ok = asignar("Registro: éxito", [("resultado", "exito", "string"), ("id_evento", ID_EVENTO, "string")],
                 1540 if bucle else 1100, 200, "Respuesta correcta del receptor simulado.")
    err = asignar("Registro: error",
                  [("resultado", "error", "string"), ("id_evento", ID_EVENTO, "string"),
                   ("error_mensaje", "={{ String($json.error?.message ?? $json.error ?? 'sin mensaje') }}", "string")],
                  1540 if bucle else 1100, 420,
                  "Rama de error del nodo HTTP: se registra y no se vuelve a llamar. No hay aviso real.")
    nodos = [
        nodo("Inicio manual", "n8n-nodes-base.manualTrigger", 1, {}, 0, 300),
        nodo("Eventos simulados", "n8n-nodes-base.set", 3.4,
             {"mode": "raw", "jsonOutput": json.dumps({"eventos": [c[1] for c in casos]}, ensure_ascii=False, indent=2),
              "options": {}}, 220, 300,
             notes="Eventos SINTÉTICOS (casos-http-reintentos.json). Sin webhook: no recibe nada de fuera.",
             notesInFlow=True),
        nodo("Un evento por item", "n8n-nodes-base.splitOut", 1.1, {"fieldToSplitOut": "eventos", "options": {}}, 440, 300),
        nodo("Quitar duplicados", "n8n-nodes-base.removeDuplicates", 2,
             {"operation": "removeDuplicateInputItems", "compare": "selectedFields", "fieldsToCompare": "id_evento",
              "options": {}}, 660, 300, notes="Un duplicado no debe llegar al receptor.", notesInFlow=True),
    ]
    c = {"Inicio manual": {"main": [[{"node": "Eventos simulados", "type": "main", "index": 0}]]},
         "Eventos simulados": {"main": [[{"node": "Un evento por item", "type": "main", "index": 0}]]},
         "Un evento por item": {"main": [[{"node": "Quitar duplicados", "type": "main", "index": 0}]]}}
    if bucle:
        nodos += [
            nodo("Bucle por evento", "n8n-nodes-base.splitInBatches", 3, {"batchSize": 1, "options": {}}, 880, 300,
                 notes="Un evento por pasada: así un reintento repite solo ese evento. Salida 2 = pasada; salida 1 = fin.",
                 notesInFlow=True),
            http,
            nodo("¿Falló?", "n8n-nodes-base.if", 2.3,
                 {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "strict", "version": 3},
                                 "conditions": [{"leftValue": "={{ $json.error !== undefined }}", "rightValue": "",
                                                 "operator": {"type": "boolean", "operation": "true", "singleValue": True}}],
                                 "combinator": "and"}, "options": {}}, 1320, 300,
                 notes="Tras agotar los intentos, el error llega por la salida normal con la clave «error».",
                 notesInFlow=True),
            ok, err]
        c["Quitar duplicados"] = {"main": [[{"node": "Bucle por evento", "type": "main", "index": 0}]]}
        c["Bucle por evento"] = {"main": [[], [{"node": "Llamar al receptor simulado", "type": "main", "index": 0}]]}
        c["Llamar al receptor simulado"] = {"main": [[{"node": "¿Falló?", "type": "main", "index": 0}]]}
        c["¿Falló?"] = {"main": [[{"node": "Registro: error", "type": "main", "index": 0}],
                                 [{"node": "Registro: éxito", "type": "main", "index": 0}]]}
        c["Registro: éxito"] = {"main": [[{"node": "Bucle por evento", "type": "main", "index": 0}]]}
        c["Registro: error"] = {"main": [[{"node": "Bucle por evento", "type": "main", "index": 0}]]}
    else:
        nodos += [http, ok, err]
        c["Quitar duplicados"] = {"main": [[{"node": "Llamar al receptor simulado", "type": "main", "index": 0}]]}
        c["Llamar al receptor simulado"] = {"main": [[{"node": "Registro: éxito", "type": "main", "index": 0}],
                                                     [{"node": "Registro: error", "type": "main", "index": 0}]]}
    nombre = ("BotOps sintético — HTTP con reintentos contra receptor simulado local" if bucle else
              "BotOps sintético — HTTP con continueErrorOutput en lote (contraste)")
    return {"name": nombre, "nodes": nodos, "connections": c,
            "settings": {"executionOrder": "v1", "executionTimeout": 120, "saveDataSuccessExecution": "none",
                         "saveManualExecutions": False},
            "pinData": {}, "active": False,
            "meta": {"botops": {"tarea": "T-20261029-02", "variante": variante,
                                "estado": "ejecutado en n8n 2.45.5 local con receptor simulado en 127.0.0.1; "
                                          "no es integración real; resultados en docs/n8n-pruebas-local.md",
                                "datos": "solo sintéticos", "casos": "casos-http-reintentos.json",
                                "receptor": "receptor/receptor_simulado.py"}}}


casos_json = {
    "descripcion": "Casos de los workflows botops-http-reintentos-*.json contra el receptor simulado en 127.0.0.1. "
                   f"Reintentos: maxTries={MAX_INTENTOS}, waitBetweenTries={ESPERA_MS} ms, timeout={TIMEOUT_MS} ms; "
                   f"/lento tarda {DEMORA_LENTO_S} s en responder. «solicitudes_al_receptor» se comprueba en el "
                   "registro JSONL del receptor. Los esperados son los del diseño con reintentos (variante regular).",
    "puerto": PUERTO, "max_intentos": MAX_INTENTOS, "demora_lento_s": DEMORA_LENTO_S,
    "casos": [{"caso": n, "entrada": e, "esperado": s} for n, e, s in casos],
}
for nombre_archivo, variante in (("botops-http-reintentos-sintetico.json", "regular"),
                                 ("botops-http-reintentos-continueerroroutput-sintetico.json", "salida_error")):
    (salida / nombre_archivo).write_text(json.dumps(construir(variante), ensure_ascii=False, indent=2) + "\n",
                                         encoding="utf-8")
(salida / "casos-http-reintentos.json").write_text(json.dumps(casos_json, ensure_ascii=False, indent=2) + "\n",
                                                   encoding="utf-8")
print("ok")
