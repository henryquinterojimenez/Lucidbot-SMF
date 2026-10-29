"""Genera el workflow sintético de T-20261024-59 y sus casos, con datos solo sintéticos.

Uso: python conectores/n8n/workflows/generador/generar_eventos_sintetico.py conectores/n8n/workflows
Los dos JSON versionados son su salida; pruebas/test_workflow_n8n.py comprueba que coinciden.
No se conecta con nada ni ejecuta n8n.
"""
import json
import sys
from pathlib import Path

salida = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
salida.mkdir(parents=True, exist_ok=True)


def ev(i, contacto="c-0001", canal="whatsapp", texto="hola", fecha="2026-10-24T10:00:00-05:00", sintetico=True, **extra):
    e = {"id_evento": f"ev-{i:04d}", "tipo": "mensaje_entrante", "canal": canal, "contacto": contacto,
         "texto": texto, "fecha": fecha, "sintetico": sintetico}
    e.update(extra)
    return e


casos = [
    ("interes por precio", ev(1, texto="¿Cuánto cuesta el arroz de 5 kg?"), {"resultado": "procesado", "clase": "interes", "aviso": False}),
    ("pedido concreto", ev(2, contacto="c-0002", texto="Quiero hacer un pedido: 2 bolsas de café para mañana"), {"resultado": "procesado", "clase": "pedido_solicitado", "aviso": True}),
    ("reclamo", ev(3, contacto="c-0003", canal="instagram", texto="Tengo un reclamo, mi pedido no ha llegado"), {"resultado": "procesado", "clase": "reclamo", "aviso": True}),
    ("duplicado del evento 1", ev(1, texto="¿Cuánto cuesta el arroz de 5 kg?"), {"resultado": "descartado_duplicado"}),
    ("dice que compró: no es compra verificada", ev(4, contacto="c-0004", texto="Ya compré ayer, gracias"), {"resultado": "procesado", "clase": "otro", "aviso": False}),
    ("contacto con teléfono en vez de seudónimo", ev(5, contacto="3001234567"), {"resultado": "rechazado_validacion", "motivo": "contacto"}),
    ("datos reales (sintetico=false)", ev(6, contacto="c-0006", sintetico=False), {"resultado": "rechazado_validacion", "motivo": "sintetico"}),
    ("canal no admitido", ev(7, contacto="c-0007", canal="sms"), {"resultado": "rechazado_validacion", "motivo": "canal"}),
    ("fecha sin zona horaria", ev(8, contacto="c-0008", fecha="2026-10-24 10:00"), {"resultado": "rechazado_validacion", "motivo": "fecha"}),
    ("sin id de evento", {k: v for k, v in ev(9, contacto="c-0009").items() if k != "id_evento"}, {"resultado": "rechazado_validacion", "motivo": "id_evento"}),
    ("texto no es texto", ev(10, contacto="c-0010", texto=["lista"]), {"resultado": "rechazado_validacion", "motivo": "texto"}),
    ("saludo sin intención", ev(11, contacto="c-0011", canal="web", texto="Buenas tardes"), {"resultado": "procesado", "clase": "otro", "aviso": False}),
]

CANALES = ["whatsapp", "instagram", "messenger", "web", "telegram"]
RE_CONTACTO = r"^[a-z]{1,6}-\d{1,8}$"
RE_FECHA = r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?(\.\d+)?(Z|[+-]\d{2}:\d{2})$"
CLASES = [  # orden de evaluación del Switch
    ("reclamo", ["reclamo", "queja", "problema", "no ha llegado", "no llegó"]),
    ("pedido_solicitado", ["pedido", "quiero comprar", "ordenar", "encargar"]),
    ("interes", ["precio", "cuánto", "cuanto", "disponible", "catálogo", "catalogo", "tienen"]),
]
REGLAS = [  # (motivo, expresión booleana n8n)
    ("id_evento", "={{ typeof $json.id_evento === 'string' && $json.id_evento.trim().length > 0 }}"),
    ("contacto", "={{ /" + RE_CONTACTO.replace("/", "\\/") + "/.test(typeof $json.contacto === 'string' ? $json.contacto : '') }}"),
    ("canal", "={{ " + json.dumps(CANALES).replace('"', "'") + ".includes($json.canal) }}"),
    ("sintetico", "={{ $json.sintetico === true }}"),
    ("fecha", "={{ typeof $json.fecha === 'string' && /" + RE_FECHA + "/.test($json.fecha) }}"),
    ("texto", "={{ typeof $json.texto === 'string' }}"),
]


def cond(expr):
    return {"leftValue": expr, "rightValue": "", "operator": {"type": "boolean", "operation": "true", "singleValue": True}}


def opciones(sensible=True):
    return {"caseSensitive": sensible, "leftValue": "", "typeValidation": "strict", "version": 3}


def nodo(nombre, tipo, version, parametros, x, y, **extra):
    n = {"id": f"botops-{nombre.lower().replace(' ', '-').replace('¿', '').replace('?', '').replace(':', '')}",
         "name": nombre, "type": tipo, "typeVersion": version, "position": [x, y], "parameters": parametros}
    n.update(extra)
    return n


def asignar(nombre, pares, x, y, notas=None):
    asign = [{"id": f"{nombre}-{i}", "name": k, "value": v, "type": t} for i, (k, v, t) in enumerate(pares)]
    extra = {"notes": notas, "notesInFlow": True} if notas else {}
    return nodo(nombre, "n8n-nodes-base.set", 3.4,
                {"mode": "manual", "assignments": {"assignments": asign}, "includeOtherFields": True, "options": {}},
                x, y, **extra)


motivo = "={{ " + " : ".join(f"!({e[4:-3]}) ? '{m}'" for m, e in REGLAS) + " : 'desconocido' }}"
eventos = [c[1] for c in casos]
nodos = [
    nodo("Inicio manual", "n8n-nodes-base.manualTrigger", 1, {}, 0, 300),
    nodo("Eventos simulados", "n8n-nodes-base.set", 3.4,
         {"mode": "raw", "jsonOutput": json.dumps({"eventos": eventos}, ensure_ascii=False, indent=2), "options": {}},
         220, 300, notes="Eventos SINTÉTICOS (casos-eventos-sinteticos.json). Sustituye a un webhook: no recibe nada de fuera.", notesInFlow=True),
    nodo("Un evento por item", "n8n-nodes-base.splitOut", 1.1, {"fieldToSplitOut": "eventos", "options": {}}, 440, 300),
    nodo("¿Evento válido?", "n8n-nodes-base.if", 2.3,
         {"conditions": {"options": opciones(), "conditions": [cond(e) for _, e in REGLAS], "combinator": "and"}, "options": {}},
         660, 300),
    asignar("Rechazo: validación", [("resultado", "rechazado_validacion", "string"), ("motivo", motivo, "string")], 880, 520,
            "Primer criterio incumplido. Nada continúa hacia el CRM ni el aviso."),
    nodo("Quitar duplicados", "n8n-nodes-base.removeDuplicates", 2,
         {"operation": "removeDuplicateInputItems", "compare": "selectedFields", "fieldsToCompare": "id_evento", "options": {}},
         880, 200, notes="Dentro de la ejecución. En una instancia real: removeItemsSeenInPreviousExecutions sobre id_evento.", notesInFlow=True),
    nodo("Clasificar", "n8n-nodes-base.switch", 3.4, {
        "mode": "rules",
        "rules": {"values": [
            {"conditions": {"options": opciones(False),
                            "conditions": [{"leftValue": "={{ $json.texto }}", "rightValue": p,
                                            "operator": {"type": "string", "operation": "contains"}} for p in palabras],
                            "combinator": "or"},
             "renameOutput": True, "outputKey": clase} for clase, palabras in CLASES]},
        "options": {"fallbackOutput": "extra", "renameFallbackOutput": "otro"}}, 1100, 200,
        notes="Nunca asigna compra_verificada: solo la da un sistema transaccional (docs/modelo-comercial.md).", notesInFlow=True),
]
clases = [c for c, _ in CLASES] + ["otro"]
for i, clase in enumerate(clases):
    nodos.append(asignar(f"Clase: {clase}", [("clase", clase, "string")], 1320, 40 + i * 140))
nodos += [
    asignar("CRM simulado", [("crm_simulado", "={{ { accion: 'registrar_contacto', contacto: $json.contacto, etiqueta: $json.clase, simulado: true } }}", "object"),
                             ("resultado", "procesado", "string")], 1540, 200,
            "SIMULADO: no llama a ningún CRM. En el diseño real iría aquí un nodo del CRM de pruebas con salida de error."),
    nodo("¿Requiere aviso?", "n8n-nodes-base.if", 2.3,
         {"conditions": {"options": opciones(), "conditions": [cond("={{ ['pedido_solicitado', 'reclamo'].includes($json.clase) }}")],
                         "combinator": "and"}, "options": {}}, 1760, 200),
    asignar("Aviso simulado", [("aviso_simulado", "={{ { para: 'equipo-sintetico', texto: 'Nuevo ' + $json.clase + ' de ' + $json.contacto, simulado: true } }}", "object"),
                               ("aviso", True, "boolean")], 1980, 100,
            "SIMULADO: no envía nada. En el diseño real, aviso interno con salida de error."),
    asignar("Sin aviso", [("aviso", False, "boolean")], 1980, 320),
]
conexiones = {
    "Inicio manual": {"main": [[{"node": "Eventos simulados", "type": "main", "index": 0}]]},
    "Eventos simulados": {"main": [[{"node": "Un evento por item", "type": "main", "index": 0}]]},
    "Un evento por item": {"main": [[{"node": "¿Evento válido?", "type": "main", "index": 0}]]},
    "¿Evento válido?": {"main": [[{"node": "Quitar duplicados", "type": "main", "index": 0}],
                                 [{"node": "Rechazo: validación", "type": "main", "index": 0}]]},
    "Quitar duplicados": {"main": [[{"node": "Clasificar", "type": "main", "index": 0}]]},
    "Clasificar": {"main": [[{"node": f"Clase: {c}", "type": "main", "index": 0}] for c in clases]},
    "CRM simulado": {"main": [[{"node": "¿Requiere aviso?", "type": "main", "index": 0}]]},
    "¿Requiere aviso?": {"main": [[{"node": "Aviso simulado", "type": "main", "index": 0}],
                                  [{"node": "Sin aviso", "type": "main", "index": 0}]]},
}
for c in clases:
    conexiones[f"Clase: {c}"] = {"main": [[{"node": "CRM simulado", "type": "main", "index": 0}]]}

workflow = {
    "name": "BotOps sintético — evento, validación, duplicados, clasificación, CRM y aviso simulados",
    "nodes": nodos, "connections": conexiones,
    "settings": {"executionOrder": "v1", "saveDataSuccessExecution": "none", "saveManualExecutions": False},
    "pinData": {}, "active": False,
    "meta": {"botops": {"tarea": "T-20261024-59", "estado": "ejecutado en n8n 2.45.5 local con datos y destinos simulados; no es integración real",
                        "datos": "solo sintéticos", "casos": "casos-eventos-sinteticos.json"}},
}
casos_json = {
    "descripcion": "Casos sintéticos del workflow botops-eventos-sintetico.json: entrada y salida esperada por evento. "
                   "Salidas derivadas del diseño; no observadas en una ejecución de n8n. "
                   "«descartado_duplicado» no es una salida de n8n: Remove Duplicates simplemente no deja "
                   "pasar el item. En n8n se esperarían 11 items: 6 en «Rechazo: validación» y 5 procesados.",
    "reglas": {"canales": CANALES, "contacto": RE_CONTACTO, "fecha": RE_FECHA,
               "clases": [{"clase": c, "palabras": p} for c, p in CLASES] + [{"clase": "otro", "palabras": []}],
               "avisan": ["pedido_solicitado", "reclamo"], "orden_validacion": [m for m, _ in REGLAS]},
    "casos": [{"caso": n, "entrada": e, "esperado": s} for n, e, s in casos],
}
(salida / "botops-eventos-sintetico.json").write_text(json.dumps(workflow, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(salida / "casos-eventos-sinteticos.json").write_text(json.dumps(casos_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ok", len(nodos))
