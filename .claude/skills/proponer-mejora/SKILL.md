---
name: proponer-mejora
description: Convierte hallazgos de una auditoría en una propuesta versionada (prompt, flujo, integración o CRM) con hipótesis, métrica, recursos afectados, casos de prueba y plan de reversión.
argument-hint: <id-cliente> <ruta-auditoria>
---
# Proponer mejora

Procedimiento: PROC-PROPUESTA-v2

1. Lee la auditoría y la versión vigente del recurso (`clientes/$0/versiones/`). Si no hay instantánea vigente, indícalo: sin ella no se puede publicar después.
2. Crea `clientes/$0/propuestas/AAAA-MM-DD-<tema>/`:
   - `propuesta.md`: problema (con referencia al hallazgo), cambio, hipótesis, métrica de éxito y ventana, **recursos afectados** (ids exactos), riesgos, **plan de reversión**, capacidad de API usada (de `capacidades.md`) o «aplicación manual».
   - `cambios/`: textos completos antes/después o JSON de flujo/workflow.
   - `casos-prueba.json`: lista de `{"entrada": ..., "esperado": ..., "criterio": ...}` sintéticos, incluidos casos adversos (instrucciones embebidas, pedidos ambiguos, mayorista vs minorista).
3. No publiques nada. Siguiente paso: `/probar-propuesta`.

Especialista: `optimizador-prompts-flujos` (o `integrador-n8n` para integraciones).

Si la mejora toca prompt, flujos, paso a humano, horario, plantillas o integraciones, recorre las filas del mapa `.claude/skills/construir-bot/mapa-conocimiento.md` que correspondan y cita en `propuesta.md` el código de procedimiento de cada cambio. Si lo pedido es un bot nuevo o un rediseño completo, la skill es `construir-bot`.

## Ficha
- **Alcance**: convertir hallazgos con evidencia en una propuesta versionada. No toca la plataforma.
- **Entradas**: la auditoría, la versión vigente si existe, las capacidades (skill `consultar-conocimiento`) y las reglas comerciales del cliente.
- **Herramientas**: Read, Grep, Write, Bash (consulta de conocimiento).
- **Entregables**:
  - `propuesta.md` con recursos afectados, reversión y estado de cada capacidad usada (comprobada, documentada o por comprobar);
  - `cambios/`;
  - `casos-prueba.json` con casos adversos: inyección de instrucciones, petición de otro cliente, falta de autorización y evidencia insuficiente.
- **Límites**:
  - cada cambio cita el hallazgo que lo motiva; sin hallazgo no hay cambio;
  - una capacidad sin evidencia se marca por comprobar y lleva su alternativa;
  - no se confirman stock, precio, pago ni entrega en los textos propuestos.
