# Estado del proyecto

**Fecha**: 2026-10-27 (estado maestro conciliado: `docs/estado-maestro.md`) · **Etapa**: 1 — Preparar el cerebro · **Nivel máximo vigente**: 2 (sin escrituras externas)

## Qué está operativo (con evidencia)
| Componente | Evidencia |
|---|---|
| Estructura, reglas (AGENTS.md ← CLAUDE.md) y Git local | `git status`; sesión nueva de Claude cargó AGENTS.md |
| 10 subagentes descubiertos | `claude -p` en sesión nueva los lista todos |
| 11 skills propias válidas (`preparar-publicacion` y `revertir` solo por persona) | `python herramientas/validar_config.py` |
| 6 skills de terceros de n8n-skills 1.37.1 (solo este proyecto, sin hooks ni plugin) | Idénticas al commit `e037563e…` (`diff -r`); huellas de los 52 archivos comprobadas por `validar_config` y `pruebas/test_validar_config.py`; descubiertas en la sesión de R-07. Registro: `conocimiento/herramientas-externas/n8n-skills/instalacion-2026-10-24.md` |
| Lanzador de n8n-mcp (`herramientas/botops/lanzar_mcp_n8n.py`) | **Solo con un proceso simulado** (`pruebas/test_lanzar_mcp_n8n.py`): el hijo recibe solo las variables fijas (10, con credenciales y telemetría definidas vacías), PATH y las de sistema presentes, ningún secreto ficticio, y arranca en la carpeta dedicada sin cargar el archivo de variables. No se ha ejecutado con n8n-mcp ni con Node real. No impide que un proceso del mismo usuario lea otros archivos |
| Conector de aviso por correo (H2, `herramientas/botops/aviso_correo.py`) | Servidor SMTP simulado (`pruebas/test_aviso_correo.py`). 2026-10-25: variables completas, interruptor activo y `probar_conexion()` real con TLS y autenticación correctos, sin enviar. Envío único de prueba hecho el 2026-10-25 con la huella aprobada cotejada (31e5493e…): un intento, **aceptado por el servidor** (estado `enviado`). Henry confirmó la recepción (registrada con `supervisor confirmar-recepcion`). Autorización continua del aviso de cierre (`avisar_cierre`, ver abajo) |
| Política, aislamiento, redacción, guardia SIESA, puertas de publicación | 318 pruebas sintéticas OK en total (ronda R-20261025-01); prueba de mutación: romper la etapa o el aislamiento hace fallar las pruebas |
| Conector LucidBot: solo endpoints de la especificación, escrituras bloqueadas | Pruebas con transporte simulado; CLI contra `clientes/mi-futuro/politica.json` |
| Hook de Claude (escrituras cruzadas, politica.json, settings, publicación con git, secretos, estado del supervisor) | Prueba en vivo: escritura en otro cliente → «BLOQUEADO», archivo no creado. Protección parcial por texto (ver `docs/propuestas/configuracion-secretos.md`) |
| Permisos de secretos y plantilla de variables (ADR 0009) | Comprobado con archivos ficticios el 2026-10-24 |
| Traspaso persistente (ADR 0011) | Hooks SessionStart, SessionEnd, PostToolUse y **PreCompact** observados funcionando (el automático registró `auto:pre_compact` el 2026-10-24); TaskCompleted aún no observado |
| Router en lenguaje natural (ADR 0013) y playbooks por tipo (`docs/playbooks.md`) | Pedidos sintéticos y pruebas de coherencia |
| Supervisor por rondas (ADR 0015) | Pruebas sintéticas en `pruebas/test_supervisor.py`. Ronda 1: el evaluador independiente lo aprobó en la tercera evaluación. Ronda 2: inicio real, «lote completado» frente a «proyecto terminado», autoría y evaluación por tarea. Rondas reales R-20261024-01 y R-20261024-02 |
| Modelos por agente (P9, H4) | `model` y `effort` en los 10 agentes; `validar_config` y `claude -p` en una sesión nueva. No comprobado: el modelo efectivo en ejecución |
| Hook para conectores de claude.ai (H8) | Código y pruebas en `proteger.py`. **Aplicado por Henry el 2026-10-25** (`settings.json` idéntico a `docs/propuestas/settings-h8-h5a-completo.json`). Comprobación simulada OK y, en una sesión nueva, las herramientas negadas no figuran entre las disponibles y superpowers no se cargó. `/permissions` no lo ejecuta el agente |
| Catálogo de herramientas externas (ADR 0014) e inventario | `conocimiento/herramientas-externas/`. Instalada: Watch (H3, solo subtítulos, carpeta aparte). Ninguna figura como «aprobada» en el catálogo: esa marca la pone Henry |

## Qué NO está operativo
- **n8n en BotOps**: hay 6 skills de consulta instaladas (R-07), pero **ningún MCP ni instancia**: n8n-mcp y el Node portable esperan aprobación. El workflow sintético (T-59) está en `conectores/n8n/workflows/`, revisado estáticamente y **no ejecutado en n8n**. La propuesta de instalación (2.99.0, versión única) espera aprobación. Hay fichas y una propuesta en dos etapas: sin instancia y, más adelante, solo pruebas (`docs/propuestas/n8n-conexion-futura.md`). Requiere aprobación (ADR 0014).
- **Recepción de conversaciones reales**: el formato y el validador existen (`docs/formato-conversaciones.md`), pero no se reciben conversaciones reales hasta U1-U4 y U20.
- **Pendiente de Henry**: H13-H14 (MCP de n8n en modo documental, auditoría real de Mi Futuro); H12 publicada el 2026-10-27 (repositorio «Private», confirmado por Henry); H8 y H5-A ya aplicados y comprobados (2026-10-25); confirmar la parte B de H5 (cambios globales) y enviar el aviso a LucidBot (H9, borrador en `docs/propuestas/aviso-lucidbot-clave.md`).
- **Barrera técnica para Gmail, Drive y Sheets**: aplicada el 2026-10-25 (H8, opción A). Respuesta registrada en el supervisor (H8), con las comprobaciones superadas: `validar_config.py`, `comprobar_h8_h5a.py` completo y carga en una sesión nueva.
- **Actualizaciones automáticas** de plugins de usuario (incluidos los desactivados): siguen activas. Los cambios posibles están en `conocimiento/herramientas-externas/actualizaciones.md` y los aplica la persona (H5).
- **Aviso por correo del resumen de ronda**: H2 y H11 (opción B, operación `aviso_cierre_ronda` en `politica.py`) respondidas. Henry confirmó la configuración el 2026-10-25: `mail.ticds.com`, puerto 465, TLS implícito y el nombre visible «TIC Digital Services». El conector usa TLS verificado, admite ese nombre y tiene preparadas la comprobación de conexión y una prueba única. El 2026-10-25 la comprobación de conexión real dio TLS y autenticación correctos sin enviar. Después se cotejó el cuerpo con la huella aprobada por Henry (coincide) y se hizo el único intento de envío autorizado: el servidor lo aceptó y Henry confirmó la recepción. **Autorización continua (Henry, 2026-10-25)**: al cerrar con `supervisor ronda-cerrar` una ronda que Henry autorizó iniciar, sale su aviso de cierre (`avisar_cierre`): un resumen por ronda generado desde el registro, desde el buzón corporativo y solo al destinatario autorizado, sin copias ni adjuntos, por `aviso_cierre_ronda` y con la huella del cuerpo preparado comprobada justo antes de enviar. Ya no se aprueba la huella de cada resumen. Mismos límites de intentos; lo incierto no se reenvía; si falla, el resumen queda en local y se informa en la terminal. No autoriza otros correos ni iniciar rondas (`docs/propuestas/aviso-correo.md` §3-§4). Los resultados inciertos se concilian a mano con `supervisor conciliar-aviso` (P29).
- **Separación entre clientes (P39)**: perfiles mínimos de `tortas-negle` y `medicina-nuclear` creados, sin accesos; su `politica.json` lo crea Henry. T-36 **no está aprobada y queda bloqueada** (límite de correcciones): con H15 (opción A) se hizo una única corrección adicional con lista de permitidos sobre la ruta efectiva, que resistió todas las formas de ruta de Windows probadas, pero la cuarta evaluación encontró una elusión alta: declarar una carpeta que contiene una junction o un enlace duro hacia otro cliente, por la que el supervisor lee esos archivos al calcular la huella. Henry decidió conservar su código como referencia, sin activarlo (stash y respaldo local comprobado). La comprobación del 2026-10-26 mostró que el supervisor **activo** también recorre junctions y enlaces duros al calcular huellas y que acepta declarar la carpeta de otro cliente: hallazgos altos abiertos y regla P44 en `docs/aislamiento-clientes.md`, que describe solo los controles activos. Sin aislamiento absoluto (`docs/aislamiento-clientes.md` §4).
- **Videos de LucidBot** (2026-10-27): 156 de 316 con transcripción completa analizada, 13 parciales, 0 con revisión visual, 1 bloqueado y 146 pendientes; **nuevo 429 a las 11:57 (P49): descargas detenidas**. Descargas de YouTube detenidas: 429 a las 01:03 y en las pruebas únicas de las 09:20 y 09:26 del 2026-10-26, sin Retry-After (P42, P43); la prueba única del 2026-10-27 10:32 también dio 429 (P45). **Ese 429 era propio de Yjm29k_AnUg** (P48): otro video funcionó a las 11:06 y los lotes 23 a 32 se procesaron sin 429; inventario tras R-20261027-04: 156 analizados, 13 parciales, 1 bloqueado, 146 pendientes, 0 con revisión visual; otro 429 a las 11:57 (P49). Plan de revisión visual: `conocimiento/lucidbot/videos/revision-visual-plan.md`. Síntesis y limitaciones en `conocimiento/lucidbot/videos/sintesis-videos-2026-10-26.md`. Descargas detenidas por un 429 de YouTube el 2026-10-26 a las 01:03 (P42); reanudarlas requiere una nueva instrucción de Henry.
- **Nada corre con Claude Code cerrado**: el supervisor solo actúa dentro de una sesión.
- **Sistemas conectados**: solo el correo del aviso de ronda. LucidBot: credenciales configuradas y **una** lectura real autorizada (`GET /accounts/me`, 2026-10-25); permisos del token sin comprobar. n8n, SIESA, CRM y Meta: nada conectado.
- **Monitoreo**: solo diseño (`docs/monitoreo.md`). Nada programado.
- **Capacidades comprobadas en cuenta**: 1, `GET /accounts/me` (`conocimiento/lucidbot/capacidades.md`).
- **Navegador** (Claude in Chrome): sin comprobar su conexión (U12 abierto); sin uso autorizado para YouTube ni para el panel de LucidBot.
- **Centro de ayuda de LucidBot**: caído (TLS, otra vez el 2026-10-27); conocimiento basado en copias de Wayback hasta 2026-06. De 196 artículos: 188 leídos (texto, sin capturas), 4 parciales y 4 sin acceso (P47).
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
  - valorar la incidencia del cambio a Edit tras un bloqueo y P30, el límite previo de la regla de secretos;
  - H5-B;
  - aprobar n8n-mcp 2.99.0 y el Node portable 24.22.1;
  - enviar H9 a mano.
- **Opcional**: P21-b, conocimiento adaptado de instagram-agent-skill.
- **Después de la ronda (2026-10-25, sin ronda nueva)**: H8 y H5-A aplicados por Henry y comprobados; envío único de prueba aceptado y recepción confirmada por Henry; autorización continua del aviso de cierre (`avisar_cierre`); el traspaso conserva `ronda` y `huellas` en campos validados (la redacción de huellas había impedido cotejar la aprobada). Evaluación independiente de estos cambios en `tareas/registro.md`.

**Ronda R-20261025-04** (GitHub, videos y documentación; autorizada por Henry el 2026-10-25):
- **GitHub**: **publicado por Henry el 2026-10-27** en `TIC-Digital-Services/TICDS-BotOps`; `origin/main` = `84a3700`, comprobado con `git ls-remote`. No accesible sin credenciales (404/401); Henry confirmó en la web que es «Private» (2026-10-27). Segundo push de Henry: `origin/main` = `331e622` (2026-10-27). Los commits posteriores siguen solo en local hasta el siguiente push de Henry. Antes del push: preparado, Revisión de 378 blobs sin ningún secreto real; decisiones previas al primer push y pasos humanos en `docs/propuestas/github-publicacion.md`; guía en `docs/guia-otro-equipo.md`.
- **Videos**: inventario completo del canal (316: 221 videos, 63 shorts y 32 directos). 2 con transcripción completa leída, 1 parcial, 1 con transcripción obtenida y sin leer (prueba tras el ajuste del antivirus) y 0 con revisión visual. El lote quedó para otra ronda: YouTube frenó a yt-dlp (429) y el presupuesto no alcanzaba.
- **Documentación**: 196 artículos del centro de ayuda inventariados (133 leídos, 39 parciales, 20 localizados y 4 pendientes de acceso), leídos en Wayback porque la ayuda en vivo falla por TLS. Skool, solo la parte pública; tienda sin catálogo; GPT de herramientas sin acceso. Ventana de 24 h y origen del token: documentados, no comprobados (`conocimiento/lucidbot/cobertura-2026-10-25.md`).

**Ronda R-20261025-02** (P32, autorizada por Henry el 2026-10-25; la autorización registrada es una referencia escrita por el agente, no una prueba independiente):
- `conciliar-aviso`, `reenviar-aviso` y `confirmar-recepcion`: el rechazo de nombres **no verifica identidad**; es un control de procedimiento. El hook bloquea a los agentes, en Bash y PowerShell, cualquier comando que nombre esas acciones (salvo un grep simple), y los comandos para Henry están en `docs/propuestas/aviso-correo.md` §7. Es coincidencia de texto: no ve código escrito antes en un archivo ni nombres armados por partes (en la shell o en un intérprete); la regla es de procedimiento (T-10, corregida tras la evaluación).
- Contrato `TransporteAviso` para todo transporte: `avisar()` solo acepta esa clase, y la base coteja la huella del contenido construido antes de entregar; SMTP lo cumple. Es un contrato de estructura: depende de que cada transporte lo cumpla de buena fe y se revisa con pruebas (T-11, T-17). El resumen de cada ronda cita su autorización y declara que no es prueba independiente (T-11).
- Traspaso: las huellas se **calculan** desde su artefacto (`settings`, `cuerpo_aviso`) y no se aceptan valores; la ronda tiene que existir en el supervisor; al leer, una huella que ya no coincide no se muestra (T-12).
- Prueba omitida: `test_guia_aplicada_en_memoria_queda_completa` aplica la guía H8/H5-A sobre el `settings.json` original y ya no aplica porque la guía está aplicada. Lo que comprobaba lo cubre ahora `test_configuracion_actual` sobre el archivo real. Sigue sin comprobarse por pruebas que Claude Code **cargue** esa configuración: solo se ve en una sesión nueva (T-13).
- **Pendientes registrados como decisiones**: H12, conectar GitHub privado; H13, MCP de n8n en modo documental; H14, auditoría real de Mi Futuro.
- **Credenciales de Mi Futuro** (T-16, T-18): comprobación de presencia y formato sin valores (`cli.py credenciales mi-futuro`), catálogo `clientes/mi-futuro/variables-esperadas.json` y plan de lectura sin conexiones (`clientes/mi-futuro/propuestas/2026-10-25-credenciales-y-plan-lectura.md`). Ver P34.

**Primera auditoría sintética de Mi Futuro** (R-20261024-05): `clientes/mi-futuro/auditorias/2026-10-24-auditoria-sintetica.md`, sobre 28 conversaciones sintéticas. Es una **demostración**, no un diagnóstico del bot real.

**Hacia la primera auditoría real (Mi Futuro)**: la lista de comprobaciones de solo lectura está en `clientes/mi-futuro/propuestas/2026-10-24-aplicacion-videos.md`. Falta el acceso (U1-U4) y, para usar conversaciones reales, la autorización de tratamiento de datos (U20). Hasta entonces, solo datos sintéticos.
1. El usuario o el cliente entrega **U1-U4** de `tareas/registro.md` (token de solo lectura como variable de entorno, autorización de lectura, lista de bots, vía para obtener conversaciones).
2. Con eso: `/registrar-bot` → `/inspeccionar-capacidades mi-futuro` (solo GET) → resolver P3 (¿se lee el prompt?) → instantánea propia → primera auditoría y línea base.

Al terminar cada ronda, el supervisor presenta las decisiones humanas pendientes en `tareas/supervisor/rondas/`. La ronda siguiente empieza cuando Henry escribe «continúa».
