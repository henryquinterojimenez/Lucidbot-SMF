# Motor: Claude Code (activo)

Configuración: `.claude/agents/`, `.claude/skills/`, `.claude/settings.json`, hook en `herramientas/hooks/proteger.py`. Formatos verificados: `conocimiento/claude-code/configuracion.md`. Validación: `python herramientas/validar_config.py`.

## Subagentes — activa solo los necesarios

| Subagente | Activar cuando | Escribe en |
|---|---|---|
| `director` | Tarea con varios pasos o especialistas | `tareas/`, `docs/estado.md` |
| `investigador-lucidbot` | Dudas de capacidades o actualización de conocimiento | `conocimiento/lucidbot/` |
| `vigia-skool` | Domingos, o cuando el informe de inicio avise: novedades del aula de Skool (necesita Chrome con la sesión iniciada) | Material de estudio fuera de Git; `tareas/vigia-skool.json` |
| `auditor-conversacional` | Revisar conversaciones de un bot | `clientes/<id>/auditorias/` |
| `arquitecto-bot` | **Siempre** que se pida crear, diseñar, rediseñar u orquestar el bot de un cliente: aplica el conocimiento de Lucid y coordina a los especialistas | `clientes/<id>/propuestas/AAAA-MM-DD-bot-<nombre>/` |
| `optimizador-prompts-flujos` | Convertir hallazgos en cambios | `clientes/<id>/propuestas/` |
| `integrador-n8n` | Conectores, n8n, webhooks, SIESA | `herramientas/`, `pruebas/`, propuestas |
| `analista-crm-segmentacion` | Segmentos, CRM, recompra | propuestas, `reglas-comerciales.md` |
| `analista-comercial` | Línea base, embudo, campañas, medición | `clientes/<id>/informes/` |
| `analista-sentimiento-calidad` | Sentimiento, calidad, alertas a supervisores | `clientes/<id>/informes/` |
| `evaluador-independiente` | Antes de aprobar cualquier propuesta o conector | `clientes/<id>/evaluaciones/` |
| `gestor-versiones` | Instantáneas, paquetes de publicación, reversión | `clientes/<id>/versiones/` |

## Skills (se invocan con `/nombre`)

Varios agentes las tienen precargadas con el campo `skills:` de su definición: director, investigador, auditor, optimizador y evaluador. La precarga solo se aplica en sesiones iniciadas después del cambio. Distribución para el equipo: `docs/equipo.md`.

| Skill | Paso del ciclo | Solo por persona |
|---|---|---|
| `registrar-cliente` | alta de cliente | |
| `registrar-bot` | registrar bot | |
| `actualizar-conocimiento` | conocimiento | |
| `revisar-skool` | conocimiento | Revisión semanal del aula de Skool; material restringido fuera de Git |
| `inspeccionar-capacidades` | capacidades (solo lectura) | |
| `auditar-conversaciones` | auditar | |
| `construir-bot` | diseñar, construir o rediseñar un bot con el conocimiento de Lucid (se activa sola; ver hook `orquestar_hook.py`) | |
| `proponer-mejora` | proponer | |
| `probar-propuesta` | probar | |
| `preparar-publicacion` | preparar publicación | sí |
| `revertir` | reversión | sí |
| `informar` | informar | |
| `traspaso` | traspaso entre sesiones y computadores (ADR 0011) | |
| `consultar-conocimiento` | consultar el conocimiento local de LucidBot con citas | |
| `construir-en-sandbox` | construir y probar en un recurso de prueba autorizado (`recursos_sandbox`) y con decisión registrada | sí |

**Disciplina de código** (terceros: Superpowers 7.0.2, MIT, copia sin editar; adaptación al proyecto en `conocimiento/herramientas-externas/superpowers/incorporacion-2026-12-01.md`, que prevalece sobre el texto en inglés):

| Skill | Cuándo |
|---|---|
| `systematic-debugging` | ante un fallo, una prueba roja o un comportamiento inesperado, antes de proponer el arreglo |
| `test-driven-development` | al escribir o corregir código en `herramientas/` o en conectores: primero la prueba que falla |
| `verification-before-completion` | antes de afirmar «hecho», «arreglado» o «pasa»: ejecutar la comprobación y mirar la salida |
| `receiving-code-review` | al recibir hallazgos de `evaluador-independiente` o de `/code-review`: comprobar cada uno antes de aplicarlo |

## Ejemplos de uso
- `/registrar-bot mi-futuro "Bot ventas WhatsApp"`
- `/auditar-conversaciones mi-futuro privado/exportaciones/2026-10.json 50`
- «Usa el subagente evaluador-independiente para revisar clientes/mi-futuro/propuestas/…»

Los subagentes y skills **no** son un servicio permanente: solo funcionan con una sesión abierta (`docs/monitoreo.md`).
