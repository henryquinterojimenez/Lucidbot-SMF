# Estado del proyecto

**Fecha**: 2026-10-25 (actualizado en la ronda R-20261025-01) · **Etapa**: 1 — Preparar el cerebro · **Nivel máximo vigente**: 2 (sin escrituras externas)

## Qué está operativo (con evidencia)
| Componente | Evidencia |
|---|---|
| Estructura, reglas (AGENTS.md ← CLAUDE.md) y Git local | `git status`; sesión nueva de Claude cargó AGENTS.md |
| 10 subagentes descubiertos | `claude -p` en sesión nueva los lista todos |
| 11 skills propias válidas (`preparar-publicacion` y `revertir` solo por persona) | `python herramientas/validar_config.py` |
| 6 skills de terceros de n8n-skills 1.37.1 (solo este proyecto, sin hooks ni plugin) | Idénticas al commit `e037563e…` (`diff -r`); huellas de los 52 archivos comprobadas por `validar_config` y `pruebas/test_validar_config.py`; descubiertas en la sesión de R-07. Registro: `conocimiento/herramientas-externas/n8n-skills/instalacion-2026-10-24.md` |
| Lanzador de n8n-mcp (`herramientas/botops/lanzar_mcp_n8n.py`) | **Solo con un proceso simulado** (`pruebas/test_lanzar_mcp_n8n.py`): el hijo recibe solo las variables fijas (10, con credenciales y telemetría definidas vacías), PATH y las de sistema presentes, ningún secreto ficticio, y arranca en la carpeta dedicada sin cargar el archivo de variables. No se ha ejecutado con n8n-mcp ni con Node real. No impide que un proceso del mismo usuario lea otros archivos |
| Conector de aviso por correo (H2, `herramientas/botops/aviso_correo.py`) | Servidor SMTP simulado (`pruebas/test_aviso_correo.py`). Proveedor de secretos: remitente y destinatario definidos y autorizados; faltan las variables SMTP y `BOTOPS_MAIL_NOMBRE` que pone Henry; interruptor apagado. **Nada enviado** |
| Política, aislamiento, redacción, guardia SIESA, puertas de publicación | 318 pruebas sintéticas OK en total (ronda R-20261025-01); prueba de mutación: romper la etapa o el aislamiento hace fallar las pruebas |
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
- **n8n en BotOps**: hay 6 skills de consulta instaladas (R-07), pero **ningún MCP ni instancia**: n8n-mcp y el Node portable esperan aprobación. El workflow sintético (T-59) está en `conectores/n8n/workflows/`, revisado estáticamente y **no ejecutado en n8n**. La propuesta de instalación (2.99.0, versión única) espera aprobación. Hay fichas y una propuesta en dos etapas: sin instancia y, más adelante, solo pruebas (`docs/propuestas/n8n-conexion-futura.md`). Requiere aprobación (ADR 0014).
- **Recepción de conversaciones reales**: el formato y el validador existen (`docs/formato-conversaciones.md`), pero no se reciben conversaciones reales hasta U1-U4 y U20.
- **Pendiente de Henry**: aplicar H8 y la parte A de H5 en `settings.json`: contenido completo en `docs/propuestas/settings-h8-h5a-completo.json` (la guía `docs/propuestas/guia-manual-h8-h5a.md` explica los mismos tres cambios y el respaldo); confirmar la parte B de H5 (cambios globales) y enviar el aviso a LucidBot (H9, borrador en `docs/propuestas/aviso-lucidbot-clave.md`).
- **Barrera técnica para Gmail, Drive y Sheets**: preparada y no aplicada (H8). Hoy solo la impide una instrucción.
- **Actualizaciones automáticas** de plugins de usuario (incluidos los desactivados): siguen activas. Los cambios posibles están en `conocimiento/herramientas-externas/actualizaciones.md` y los aplica la persona (H5).
- **Aviso por correo del resumen de ronda**: H2 y H11 (opción B, operación `aviso_cierre_ronda` en `politica.py`) respondidas. Henry confirmó la configuración el 2026-10-25: `mail.ticds.com`, puerto 465, TLS implícito y el nombre visible «TIC Digital Services». El conector usa TLS verificado, admite ese nombre y tiene preparadas la comprobación de conexión y una prueba única. **Nada se ha conectado ni enviado**: faltan las variables que pone Henry y su autorización del asunto y el cuerpo exactos (`docs/propuestas/aviso-correo.md` §3-§4). Los resultados inciertos se concilian a mano con `supervisor conciliar-aviso` (P29).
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
**Ronda R-20261025-01** (resumen en `tareas/supervisor/rondas/`, se escribe al cerrar; las aprobaciones de cada tarea constan en la cola):
- FP-1 resuelto en el hook, con pruebas de regresión y sin excepciones para intérpretes ni scripts (T-01).
- Conciliación manual de avisos (P29; T-02 y T-06).
- El correo no reintenta errores que exigen corrección. El límite es 1 intento inicial + 2 reintentos (T-03).
- Configuración de correo confirmada: TLS verificado, comprobación de conexión y prueba única en `aviso_correo.py` (T-03, revisado en su segunda evaluación) y nombre visible en la política, intento único y historial en el supervisor (T-08). T-07 se canceló y su alcance se repartió entre T-03 y T-08.
- La propuesta de n8n-mcp ya no hace afirmaciones de seguridad absoluta (T-04).
- **Pendiente de Henry**:
  - aplicar `settings.json` con el contenido completo de `docs/propuestas/settings-h8-h5a-completo.json` (H8 y H5-A); después, la comprobación simulada y la de carga en una sesión nueva;
  - añadir las variables de correo y autorizar la comprobación de conexión y el envío del asunto y el cuerpo exactos;
  - valorar la incidencia del cambio a Edit tras un bloqueo y P30, el límite previo de la regla de secretos;
  - H5-B;
  - aprobar n8n-mcp 2.99.0 y el Node portable 24.22.1;
  - enviar H9 a mano.
- **Opcional**: P21-b, conocimiento adaptado de instagram-agent-skill.

**Primera auditoría sintética de Mi Futuro** (R-20261024-05): `clientes/mi-futuro/auditorias/2026-10-24-auditoria-sintetica.md`, sobre 28 conversaciones sintéticas. Es una **demostración**, no un diagnóstico del bot real.

**Hacia la primera auditoría real (Mi Futuro)**: la lista de comprobaciones de solo lectura está en `clientes/mi-futuro/propuestas/2026-10-24-aplicacion-videos.md`. Falta el acceso (U1-U4) y, para usar conversaciones reales, la autorización de tratamiento de datos (U20). Hasta entonces, solo datos sintéticos.
1. El usuario o el cliente entrega **U1-U4** de `tareas/registro.md` (token de solo lectura como variable de entorno, autorización de lectura, lista de bots, vía para obtener conversaciones).
2. Con eso: `/registrar-bot` → `/inspeccionar-capacidades mi-futuro` (solo GET) → resolver P3 (¿se lee el prompt?) → instantánea propia → primera auditoría y línea base.

Al terminar cada ronda, el supervisor presenta las decisiones humanas pendientes en `tareas/supervisor/rondas/`. La ronda siguiente empieza cuando Henry escribe «continúa».
