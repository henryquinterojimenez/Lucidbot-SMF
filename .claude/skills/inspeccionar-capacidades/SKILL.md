---
name: inspeccionar-capacidades
description: Comprueba en la cuenta de un cliente, en modo solo lectura, qué capacidades de LucidBot de la matriz funcionan realmente (GET) y registra la evidencia para pasar de «Documentada» a «Capacidad comprobada».
argument-hint: <id-cliente>
---
# Inspeccionar capacidades (solo lectura)

Cliente: `$0`.

1. Requisitos: credencial `<PREFIJO>LUCIDBOT_TOKEN` en el entorno (nunca la pidas en el chat ni la escribas en archivos versionados) y autorización del usuario para lectura.
2. Toma la lista de capacidades «Documentada»/«Ambigua» de `conocimiento/lucidbot/capacidades.md`.
3. Usa **solo** `ConectorLucidBot(...).llamar("GET", ...)` (`herramientas/botops/conector_lucidbot.py`). Cualquier otro método será bloqueado por la política; no lo intentes por otra vía (curl, navegador).
4. Para cada capacidad registra: endpoint, código HTTP, campos presentes (sin valores personales), paginación observada, fecha. Respuestas crudas → `clientes/$0/privado/` (fuera de Git).
5. Escribe `clientes/$0/evaluaciones/AAAA-MM-DD-capacidades.md` y actualiza el estado en `conocimiento/lucidbot/capacidades.md` («Capacidad comprobada (cuenta $0, fecha)»), sin datos del cliente.
6. Lo visible solo en el panel no prueba que exista endpoint: anótalo aparte.
