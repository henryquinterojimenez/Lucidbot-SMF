---
name: proponer-mejora
description: Convierte hallazgos de una auditoría en una propuesta versionada (prompt, flujo, integración o CRM) con hipótesis, métrica, recursos afectados, casos de prueba y plan de reversión.
argument-hint: <id-cliente> <ruta-auditoria>
---
# Proponer mejora

1. Lee la auditoría y la versión vigente del recurso (`clientes/$0/versiones/`). Si no hay instantánea vigente, indícalo: sin ella no se puede publicar después.
2. Crea `clientes/$0/propuestas/AAAA-MM-DD-<tema>/`:
   - `propuesta.md`: problema (con referencia al hallazgo), cambio, hipótesis, métrica de éxito y ventana, **recursos afectados** (ids exactos), riesgos, **plan de reversión**, capacidad de API usada (de `capacidades.md`) o «aplicación manual».
   - `cambios/`: textos completos antes/después o JSON de flujo/workflow.
   - `casos-prueba.json`: lista de `{"entrada": ..., "esperado": ..., "criterio": ...}` sintéticos, incluidos casos adversos (instrucciones embebidas, pedidos ambiguos, mayorista vs minorista).
3. No publiques nada. Siguiente paso: `/probar-propuesta`.

Especialista: `optimizador-prompts-flujos` (o `integrador-n8n` para integraciones).
