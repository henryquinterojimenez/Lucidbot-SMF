# 0013 · Órdenes en lenguaje natural y router de tareas

**Fecha**: 2026-10-24 · **Estado**: aceptada e implementada · **Origen**: entrevista E12 · **Cubre**: R4 (router) y parte de R5

## Decisión
- Las órdenes se dan en **lenguaje natural**. Los comandos (`/auditar-conversaciones`…) son atajos opcionales.
- El **director** (agente existente; no se creó otro):
  1. identifica el cliente, el objetivo y el resultado esperado;
  2. elige los especialistas, las skills, las herramientas y el modelo;
  3. muestra un plan breve cuando la tarea es compleja;
  4. **ejecuta sin pedir otra confirmación** si el trabajo ya está autorizado y respeta las restricciones vigentes.
- **La duración o el número de pasos no generan, por sí solos, una solicitud de aprobación.**

## Autonomía y cuándo preguntar
| Se hace de forma autónoma | Se pregunta | Mantiene sus controles (no se ejecuta) |
|---|---|---|
| Investigar, analizar, preparar informes y propuestas, desarrollar y probar en local, siempre con **datos sintéticos** (E9) | Falta información indispensable; hay ambigüedad sobre el cliente o el alcance; se necesitan permisos nuevos; hay un gasto no autorizado. No se repiten preguntas ya resueltas en `docs/decisiones/` ni en la entrevista | Publicaciones, modificaciones en sistemas reales y comunicaciones externas (ADR 0007, `politica.py`). **Preparar un informe no equivale a enviarlo** |

Si un pedido choca con una restricción vigente, como usar datos reales antes de resolver U20, el router devuelve `bloqueado`. No se pregunta para saltarse la restricción.

## Implementación
- `herramientas/botops/router.py`:
  - Tabla `TIPOS` (tipo → claves, skill, agentes, operación de política, cliente obligatorio, modelo propuesto, complejidad).
  - `enrutar(pedido)` devuelve una `Ruta` con `accion` igual a `ejecutar`, `preguntar` o `bloqueado`.
  - Las operaciones externas pasan por `politica.permitir()` y quedan en `requiere_aprobacion`.
- CLI: `python herramientas/botops/cli.py router "<pedido>"`. La sesión principal lo ejecuta y entrega la ruta al director. El director no tiene Bash, y no se le añadieron permisos.
- Director: `.claude/agents/director.md`, sección «Enrutar».
- Pruebas: `pruebas/test_router.py`, con los 13 pedidos sintéticos de `pruebas/datos-sinteticos/pedidos-router.json` y reglas como:
  - la duración no pide aprobación;
  - preparar no es enviar;
  - lo externo se bloquea en la etapa actual;
  - los datos reales se bloquean;
  - los permisos o el gasto se preguntan;
  - la tabla es coherente con los agentes y skills existentes.

## Límites conocidos
- La clasificación es por palabras clave y determinista: predecible y comprobable, pero no entiende todo. El director puede corregir la clasificación. Lo que **no** puede es relajar los controles. Los casos sintéticos sirven también para comparar después una clasificación hecha con un modelo (P9).
- El modelo que devuelve es el **propuesto** (`docs/propuestas/modelos-por-tarea.md`), que aún no se aplica (P9).
- Las secuencias completas (playbooks por tipo) y el inventario de herramientas y MCP (resto de R5) siguen pendientes.
