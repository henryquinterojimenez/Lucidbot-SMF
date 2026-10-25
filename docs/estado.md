# Estado del proyecto

**Fecha**: 2026-10-24 (actualizado en la ronda R-20261024-04) · **Etapa**: 1 — Preparar el cerebro · **Nivel máximo vigente**: 2 (sin escrituras externas)

## Qué está operativo (con evidencia)
| Componente | Evidencia |
|---|---|
| Estructura, reglas (AGENTS.md ← CLAUDE.md) y Git local | `git status`; sesión nueva de Claude cargó AGENTS.md |
| 10 subagentes descubiertos | `claude -p` en sesión nueva los lista todos |
| 11 skills válidas (`preparar-publicacion` y `revertir` solo por persona) | `python herramientas/validar_config.py` |
| Política, aislamiento, redacción, guardia SIESA, puertas de publicación | 190 pruebas sintéticas OK en total (ronda R-20261024-04); prueba de mutación: romper la etapa o el aislamiento hace fallar las pruebas |
| Conector LucidBot: solo endpoints de la especificación, escrituras bloqueadas | Pruebas con transporte simulado; CLI contra `clientes/mi-futuro/politica.json` |
| Hook de Claude (escrituras cruzadas, politica.json, settings, publicación con git, secretos, estado del supervisor) | Prueba en vivo: escritura en otro cliente → «BLOQUEADO», archivo no creado. Protección parcial por texto (ver `docs/propuestas/configuracion-secretos.md`) |
| Permisos de secretos y plantilla de variables (ADR 0009) | Comprobado con archivos ficticios el 2026-10-24 |
| Traspaso persistente (ADR 0011) | Hooks SessionStart, SessionEnd, PostToolUse y **PreCompact** observados funcionando (el automático registró `auto:pre_compact` el 2026-10-24); TaskCompleted aún no observado |
| Router en lenguaje natural (ADR 0013) y playbooks por tipo (`docs/playbooks.md`) | Pedidos sintéticos y pruebas de coherencia |
| Supervisor por rondas (ADR 0015) | Pruebas sintéticas en `pruebas/test_supervisor.py`. Ronda 1: el evaluador independiente lo aprobó en la tercera evaluación. Ronda 2: inicio real, «lote completado» frente a «proyecto terminado», autoría y evaluación por tarea. Rondas reales R-20261024-01 y R-20261024-02 |
| Modelos por agente (P9, H4) | `model` y `effort` en los 10 agentes; `validar_config` y `claude -p` en una sesión nueva. No comprobado: el modelo efectivo en ejecución |
| Hook para conectores de claude.ai (H8) | Código y pruebas en `proteger.py`. **Inactivo** hasta que la persona aplique el cambio en `settings.json` con la guía única `docs/propuestas/guia-manual-h8-h5a.md`. La comprobación es simulada (`herramientas/hooks/comprobar_h8_h5a.py`) |
| Catálogo de herramientas externas (ADR 0014) e inventario | `conocimiento/herramientas-externas/`. Instalada: Watch (H3, solo subtítulos, carpeta aparte). Ninguna figura como «aprobada» en el catálogo: esa marca la pone Henry |

## Qué NO está operativo
- **n8n en BotOps**: no hay skills ni MCP de n8n instalados ni conectados en este equipo. Hay fichas y una propuesta en dos etapas: sin instancia y, más adelante, solo pruebas (`docs/propuestas/n8n-conexion-futura.md`). Requiere aprobación (ADR 0014).
- **Recepción de conversaciones reales**: el formato y el validador existen (`docs/formato-conversaciones.md`), pero no se reciben conversaciones reales hasta U1-U4 y U20.
- **Pendiente de Henry**: aplicar H8 y la parte A de H5 en `settings.json` con la guía única `docs/propuestas/guia-manual-h8-h5a.md`; confirmar la parte B de H5 (cambios globales) y enviar el aviso a LucidBot (H9, borrador en `docs/propuestas/aviso-lucidbot-clave.md`).
- **Barrera técnica para Gmail, Drive y Sheets**: preparada y no aplicada (H8). Hoy solo la impide una instrucción.
- **Actualizaciones automáticas** de plugins de usuario (incluidos los desactivados): siguen activas. Los cambios posibles están en `conocimiento/herramientas-externas/actualizaciones.md` y los aplica la persona (H5).
- **Aviso por correo del resumen de ronda**: sin destinatario ni mecanismo autorizado (H2). El resumen queda en local.
- **Nada corre con Claude Code cerrado**: el supervisor solo actúa dentro de una sesión.
- **Ningún sistema conectado**: LucidBot, n8n, SIESA, CRM y Meta sin credenciales ni pruebas reales.
- **Monitoreo**: solo diseño (`docs/monitoreo.md`). Nada programado.
- **Capacidades comprobadas en cuenta**: 0 (`conocimiento/lucidbot/capacidades.md`).
- **Navegador** (Claude in Chrome): extensión no conectada el 2026-10-23.
- **Centro de ayuda de LucidBot**: caído (TLS); conocimiento basado en copias de Wayback hasta 2026-06.
- **Codex**: desactivado por diseño.

## Hallazgos principales de la investigación
1. La API no permite **leer historial de mensajes** ni **recibir webhooks** → la captura de conversaciones requiere exportación o un flujo → n8n.
2. **No está claro** que la API devuelva el **prompt de IA** → no se puede garantizar respaldo antes de modificarlo.
3. Flujos: sin API de edición; el panel tiene **Versiones del Flujo** con restaurar → reversión manual viable.
4. Indicio de marca blanca (Chatrace/Appcontx).

## Fase 2 (abierta 2026-10-23)
Nuevos requisitos R1-R13 con su cobertura en `tareas/registro.md`; entrevista en curso en `tareas/entrevista-fase2.md`. Hallazgos de la inspección del 2026-10-23 (después cambiaron: hay un primer commit local `e21eefe` por H6, sin remoto; la plantilla de variables existe y se carga): el repositorio no tenía commits ni remoto; ningún código carga `.env`; la plantilla `.env.example` quedaría ignorada por Git y bloqueada por el hook; la autorización de publicación es un JSON que hoy un agente podría escribir (no verificable).

**Restricción vigente (E9, 2026-10-23)**: hasta verificar la autorización de tratamiento de datos de Mi Futuro (U20), solo datos sintéticos; ninguna conversación ni dato personal real sale hacia proveedores externos, incluida la IA.

## Herramientas externas (ADR 0014, 2026-10-24)
Política y catálogo en `conocimiento/herramientas-externas/`. Watch: **instalado el 2026-10-24** por H3 en `estudio-videos/`, fuera del repositorio. Usa solo subtítulos, sin claves de terceros, y no está registrado como plugin. Se probó con 3 videos públicos: dos con la transcripción completa y el curso hasta 60:47 de 62:10, porque después no hay subtítulos. Hay síntesis en `conocimiento/lucidbot/videos/sintesis-2026-10-24.md`, con resultado de análisis de transcripción y sin análisis visual (`conocimiento/herramientas-externas/claude-video/instalacion-2026-10-24.md`, `conocimiento/lucidbot/videos/`).

## Siguiente paso
**Primera auditoría sintética de Mi Futuro** (R-20261024-05): `clientes/mi-futuro/auditorias/2026-10-24-auditoria-sintetica.md`, sobre 28 conversaciones sintéticas (`pruebas/datos-sinteticos/supermercado-auditoria.json`). Es una **demostración**, no un diagnóstico del bot real. Incluye la lista de evidencias necesarias del bot real para confirmar o descartar cada hipótesis.

**Hacia la primera auditoría (Mi Futuro)**: la lista de comprobaciones de solo lectura derivada de los videos ya está en `clientes/mi-futuro/propuestas/2026-10-24-aplicacion-videos.md`. Para ejecutarla falta el acceso (U1-U4) y, para usar conversaciones reales, la autorización de tratamiento de datos (U20). Mientras tanto se puede preparar la auditoría con datos sintéticos.

Al terminar cada ronda, el supervisor presenta las decisiones humanas pendientes (siguen abiertas H2, H7 y H8; H10 se retiró el 2026-10-24 con autorización de Henry y conserva su historial; se ven en `tareas/supervisor/rondas/`). Las tareas locales siguientes se planifican en la próxima ronda, que empieza cuando Henry escribe «continúa». Para trabajar con datos reales de Mi Futuro sigue siendo necesario:
1. El usuario o el cliente entrega **U1-U4** de `tareas/registro.md` (token de solo lectura como variable de entorno, autorización de lectura, lista de bots, vía para obtener conversaciones).
2. Con eso: `/registrar-bot` → `/inspeccionar-capacidades mi-futuro` (solo GET) → resolver P3 (¿se lee el prompt?) → instantánea propia → primera auditoría y línea base.
