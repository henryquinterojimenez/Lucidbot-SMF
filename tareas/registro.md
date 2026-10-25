# Registro de tareas y pendientes

Formato de cada tarea: `docs/contrato-tareas.md`. Plantilla: `tareas/plantilla-tarea.md`.

## Hechas
| id | cliente | tarea | fecha |
|---|---|---|---|
| T-20261023-01 | comun | Estructura base, reglas, Git | 2026-10-23 |
| T-20261023-02 | comun | Investigación pública LucidBot (96 fuentes) y matriz de capacidades | 2026-10-23 |
| T-20261023-03 | comun | Controles en código + 53 pruebas sintéticas | 2026-10-23 |
| T-20261023-04 | comun | 10 subagentes, 10 skills, hook y validador | 2026-10-23 |
| T-20261023-05 | mi-futuro | Perfil, reglas comerciales (propuestas) y política nivel 2 | 2026-10-23 |
| T-20261023-07 | comun | Proveedor de secretos intercambiable (`secretos.py`), `.gitignore`, pruebas (62 OK, 1 omitida hasta crear la plantilla) | 2026-10-23 |
| T-20261023-08 | comun | Diseño de arquitectura en tres entornos y verificación de autenticación/costos de IA (ADR 0010) | 2026-10-23 |
| T-20261023-09 | comun | Traspaso persistente (código, hook, skill, CLI, pruebas: 81 OK, 1 omitida); `redactar()` ya no confunde fechas ni ids de tarea con teléfonos | 2026-10-23 |
| T-20261024-02 | comun | Órdenes en lenguaje natural (E12, ADR 0013): `router.py`, `cli.py router`, director con sección «Enrutar», 13 pedidos sintéticos; P23 hecho con precisión de alcance de cada barrera | 2026-10-24 |
| T-20261024-03 | comun | Política de herramientas externas (E13, ADR 0014): catálogo `conocimiento/herramientas-externas/` con política, estados, plantilla de ficha y `test_catalogo.py`; plan de Watch adaptado (entorno separado y reversión). Watch sigue sin autorización de instalación | 2026-10-24 |
| T-20261024-04…10 | comun | Ronda R-20261024-01 del supervisor (ADR 0015): supervisor, clasificación de la entrevista, inventario de herramientas, playbooks, correcciones del router y del marcador de redacción, documentación. Detalle y evidencias en `tareas/supervisor/estado.json` y `tareas/supervisor/rondas/R-20261024-01.md` | 2026-10-24 |
| T-20261024-11, 12, 13, 15, 16, 17, 18, 19, 21, 22 | comun | Completadas y aprobadas por `evaluador-independiente` (la cola es la fuente: `tareas/supervisor/estado.json`). T-11 y T-12 (ficha de superpowers, tienda) se cerraron en R-20261024-01 y se reevaluaron de forma independiente en R-20261024-02. Ronda 2: supervisor e informe corregidos (T-13), fuentes de la tienda y Swagger (T-15), redacción de nombres de archivo (T-16), fichas de plugins y actualizaciones (T-17), variantes de Swagger (T-18), propuesta y hook de H8 (T-19), endurecimiento (T-21) y modelos por agente por H4 (T-22). No existe T-20261024-14: el número no se usó. T-20 (esta documentación) y T-23 constan en la cola con su estado | 2026-10-24 |
| T-20261024-24…31 | comun | Ronda R-20261024-03 (T-32, documentación, consta en la cola con su estado): Watch instalado y probado (24), entrega con pruebas ligada a la revisión (25), Swagger conservado y `resend` y `cancel` bloqueados (26), redacción de identificadores (27), primer commit local (28, H6), propuesta H5 (29), borrador H9 (30), control de contenido del aviso e instrucciones H8 (31). Estados y evaluaciones en `tareas/supervisor/` | 2026-10-24 |
| T-20261024-33…39 | comun / mi-futuro | Ronda R-20261024-04: huella antes y después de las pruebas (33), corrección de decisiones y nombres MCP en el resumen (34), documentación de Watch (35), curso completado hasta 60:47 (36), síntesis de los 3 videos y aplicación a Mi Futuro (37, `clientes/mi-futuro/propuestas/2026-10-24-aplicacion-videos.md`), guía manual H8 y H5-A (38), CLI con entrada UTF-8 (39). H10 era un artefacto de una prueba y se retiró el 2026-10-24 (ronda 5) con autorización de Henry, conservando su historial. El texto de H9 conserva caracteres dañados: `corregir_decision` solo cambia decisiones pendientes, y H9 ya está respondida. Estados en `tareas/supervisor/` | 2026-10-24 |
| T-20261024-41…45 | mi-futuro / comun | Ronda R-20261024-05: primera auditoría SINTÉTICA de Mi Futuro (41; demostración, no diagnóstico real), prueba del CLI aislada del estado real con incidente H10 trazado (42), referencias de V-01 y V-02 en fuentes.md (43), versión legible de H9 junto al aviso (44), documentación (45). Estados y evaluaciones en `tareas/supervisor/` y `clientes/mi-futuro/evaluaciones/` | 2026-10-24 |
| T-20261024-47…54 | comun / mi-futuro | Ronda R-20261024-06: inventario de n8n en el equipo (47), fichas de n8n-mcp (48) y n8n-skills (49), formato de exportación de conversaciones P6 (50), guía H8/H5-A con verificación solo simulada (51) y su comprobador (52), propuesta de conexión futura a n8n (53), documentación (54). Estados en `tareas/supervisor/` | 2026-10-24 |
| T-20261024-01 | comun | Decisión E11 de almacenamiento de videos (ADR 0012): plantilla de ficha, inventario, `.gitignore` y `pruebas/test_videos.py` (84 OK, 1 omitida). Revisión de Watch en curso | 2026-10-24 |
| T-20261023-06 | comun | Inspección de cobertura de requisitos fase 2 y apertura de entrevista (`tareas/entrevista-fase2.md`) | 2026-10-23 |

## Requisitos fase 2 — cobertura al 2026-10-23
Leyenda: **Falta** · **Parcial** · **Cubierto**. Respuestas de la entrevista: `tareas/entrevista-fase2.md`.

| # | Requisito | Estado | Qué hay / qué falta |
|---|---|---|---|
| R1 | Selección de modelo por dificultad, calidad y consumo | Cubierto en parte | 2026-10-24 (H4): `model` y `effort` por agente según `docs/propuestas/modelos-por-tarea.md`. Pendiente: evaluar haiku para tareas por lotes y confirmar la modalidad de Max (U18) |
| R2 | `.env` local + `.env.example` | Cubierto | 2026-10-24: plantilla creada por la persona; `secretos.py` carga el entorno del proceso y luego `.env`; `settings.json` bloquea `.env`, sus variantes y `privado/` a cualquier profundidad, salvo la plantilla (comprobado con archivos ficticios); `proteger.py` ajustado (P23) |
| R3 | Handoff persistente (agentes, sesiones, computadores) | Cubierto | ADR 0011: `/traspaso`, guardado automático y hooks activos y comprobados (SessionEnd, SessionStart, PostToolUse). La sincronización con GitHub depende de R9 |
| R4 | Orquestador y router de tareas | Cubierto | ADR 0013: `router.py` (tabla tipo → skill/agente/modelo propuesto/control) + `cli.py router` + director actualizado; 13 pedidos sintéticos y reglas probadas. Modelos aún sin aplicar (P9) |
| R5 | Gestión de herramientas, skills y secuencias | Cubierto | Catálogo en `motores/claude/README.md`; secuencias en `docs/playbooks.md` (con prueba); inventario en `conocimiento/herramientas-externas/inventario.md` (2026-10-24) |
| R6 | Especialistas en paralelo sin conflictos | Parcial | Supervisor (ADR 0015): máximo 3 tareas en ejecución y cerrojo de archivos entre ellas, en código. No controla los subagentes que se lancen fuera de la cola |
| R7 | Evaluación independiente y aprobación humana verificable | Parcial | `evaluador-independiente`, `probar-propuesta`, `publicacion.puede_publicar()` exige autorización JSON; **pero nada impide que un agente escriba ese JSON** → la aprobación no es verificable |
| R8 | Conexiones MCP/API (LucidBot, n8n, correo…) | Parcial | Conector LucidBot de solo lectura probado con transporte simulado; n8n solo diseño; correo y MCP sin diseñar. Nada conectado |
| R9 | GitHub privado + instalación en otro computador | Parcial | Primer commit local `e21eefe` (2026-10-24, H6) y commits locales al cerrar cada ronda; sin remoto; `git push`/`git remote add` negados; sin guía de instalación |
| R10 | Catálogo de skills externas revisadas | Cubierto | ADR 0014 (E13): política, catálogo y plantilla de ficha en `conocimiento/herramientas-externas/`; `pruebas/test_catalogo.py`. Ninguna herramienta aprobada todavía |
| R11 | Estudio de fuentes LucidBot (Skool, tienda, herramientas, YouTube, ayuda) | Parcial | `conocimiento/lucidbot/fuentes.md`: Skool solo parte pública; YouTube: 3 videos con análisis de transcripción (Watch, solo subtítulos; sin análisis visual), el resto *Localizada*; ayuda vía Wayback |
| R12 | Watch (`bradautomates/claude-video`) para videos del canal | Cubierto (solo subtítulos) | Almacenamiento decidido (ADR 0012, E11); revisión hecha y plan propuesto (P18, P19). **H3 respondida 2026-10-24**: Henry autoriza la opción A (v0.3.2, carpeta aparte, solo subtítulos de YouTube, sin claves de terceros, prueba con 3 videos). **Instalado el 2026-10-24** (T-20261024-24): carpeta `estudio-videos/`, yt-dlp 2026.10.21 fijado, reversión escrita; 3 videos con ficha (análisis de transcripción). Sin fotogramas ni transcripción propia |
| R13 | `instagram-agent-skill` | Falta | URL exacta pendiente del usuario; no instalar nada por coincidencia de nombre |

## Requiere al usuario o al cliente (bloqueantes)
| # | Qué | Para qué | Tipo |
|---|---|---|---|
| U1 | Token de API de LucidBot de Mi Futuro, **de solo lectura si existe**, cargado como variable `MIFUTURO_LUCIDBOT_TOKEN` (nunca en el chat) | `/inspeccionar-capacidades` | Acceso |
| U2 | Autorización para lecturas GET en la cuenta de Mi Futuro | Pasar capacidades a «comprobadas» | Decisión |
| U3 | Lista de bots, canales y números de Mi Futuro | `/registrar-bot` | Información |
| U4 | Cómo obtener conversaciones: exportación manual del panel, o captura por flujo → n8n | Auditoría y línea base | Decisión |
| U5 | Instancia n8n: **existe, de TICDS, en un VPS, con automatizaciones en producción, sin entorno de pruebas** (E3-E4); falta: proveedor del VPS, URL y versión de n8n | Monitoreo y alertas | Acceso / decisión |
| U6 | SIESA: versión, vistas disponibles, usuario de solo lectura, ruta de red | Compras verificadas | Acceso |
| U7 | CRM: ¿CRM de LucidBot o externo? | Frente 7 | Decisión comercial |
| U8 | Confirmar reglas comerciales (mayorista, recurrente, inactivo) | Segmentación | Decisión comercial |
| U9 | ~~Aprobador(es) de publicaciones de Mi Futuro~~ **Resuelto 2026-10-23**: Henry Jose Quintero Jimenez (ADR 0007) | Nivel 3 futuro | Decisión |
| U10 | Política de contacto y opt-in por canal | Campañas y avisos | Decisión / legal |
| U11 | ¿Avisar a LucidBot de la posible clave expuesta en su guía de Gemini? **H9 2026-10-24**: borrador en `docs/propuestas/aviso-lucidbot-clave.md`; lo revisa y envía Henry | Responsabilidad | Decisión |
| U12 | Conectar la extensión Claude in Chrome (opcional) | Observación del panel | Acceso |
| U13 | URL exacta de `instagram-agent-skill` | Evaluarla (P21) | Información |
| U14 | Iniciar sesión personalmente en Skool cuando se pida (nunca contraseñas en el chat) | P20 | Acceso |
| U15 | Proveedor de correo exacto y si habrá buzón exclusivo de BotOps (uso: solo avisos internos, E3). **Ahora H2** del supervisor (aviso de cada ronda) | Avisos internos (R8) | Información / decisión |
| U16 | ~~Ubicación del repositorio~~ **Resuelto 2026-10-23**: org `TIC-Digital-Services`, repo privado `TICDS-BotOps` (ADR 0008) | R9 | Decisión |
| U18 | Confirmar modalidad Claude Max (5x o 20x) | Límites de consumo (P9) | Información |
| U19 | Cuenta de Consola de Claude para automatizaciones: organización TICDS, presupuesto mensual, créditos de API incluidos en Max | IA del entorno de operación (ADR 0010) | Acceso / decisión |
| U20 | **Mi Futuro**: autorización y política de tratamiento de datos (finalidades, proveedores externos/IA, datos necesarios, conservación, eliminación) — lista en `clientes/mi-futuro/tratamiento-datos-pendiente.md`. Hasta resolverlo: **solo datos sintéticos; nada real a proveedores externos** | Auditorías reales, P8, frente 10, IA en automatizaciones | Legal / cliente |
| U17 | Uso del servidor Windows 24 h de Mi Futuro para BotOps: autorización del cliente y forma de acceso | Ejecución de acciones reales de Mi Futuro | Acceso / decisión |

## Pendientes técnicos (TICDS)
| # | Tarea | Depende de |
|---|---|---|
| P1 | Revalidar artículos de ayuda en vivo cuando `ayuda.lucidbot.co` vuelva (hoy solo Wayback) | Sitio |
| P2 | **Hecho 2026-10-24**: variantes revisadas (`conocimiento/lucidbot/swagger-variantes.md`). Hallazgo: S-02 cambió sin subir de versión (4 operaciones `/broadcasts`, incluidas `resend` y `cancel`). Pendiente: actualizar la copia de S-02 y clasificar `resend` y `cancel` en `politica.py` (nivel 3) | ✅ |
| P3 | Comprobar `GET /agents/{id}` → ¿devuelve el prompt? (crítico para respaldo) | U1, U2 |
| P4 | Instantánea propia de configuración (listados GET + hash) | U1, U2 |
| P5 | Diseñar flujo de captura de eventos (Disparador → Solicitud externa → n8n) con dedupe | U4, U5 |
| P6 | **Hecho 2026-10-24 (T-20261024-50)**: formato `botops-conversaciones-v1` (`docs/formato-conversaciones.md`), validador `herramientas/botops/formato_conversaciones.py` con pruebas y ejemplo sintético. Falta elegir la vía de exportación (U4) y no se reciben conversaciones reales hasta U1-U4 y U20 | U4 |
| P7 | Transcripciones de videos de CRM (si el usuario tiene acceso) | Acceso |
| P8 | Línea base de métricas (frente 12) | U4 |
| P9 | Política de modelos (R1): propuesta en `docs/propuestas/modelos-por-tarea.md` (opus/sonnet/haiku por agente, escalado, evaluación antes de bajar de nivel). **Aplicada 2026-10-24** (H4 respondida por Henry; T-20261024-22): `model` y `effort` en los 10 agentes, `validar_config` válida y `claude -p` carga los agentes. Falta: confirmar Max 5x/20x (U18), comprobar el modelo efectivo en ejecución (`/tasks`) y evaluar haiku para lotes | U18 |
| P10 | **PENDIENTE hasta cambios manuales y pruebas** — hecho en parte (2026-10-23): proveedor de secretos `secretos.py` + `.gitignore` admite `.env.example` + 9 pruebas (ADR 0009). **2026-10-24**: la persona creó `.env.example` y ajustó `permissions.deny` (`Read(.env)`, `Read(.env.*)`, `Read(privado/**)`, `Read(!.env.example)`), con respaldo fuera del proyecto. Comprobado con archivos ficticios: las variantes y `privado/` quedan bloqueadas, también en subcarpetas, y la plantilla se puede leer. Pruebas: 85 OK, 0 omitidas. **Falta**: ajustar el hook (P23) (R2) | Claude (P23) |
| P11 | **Hecho (2026-10-23)**: traspaso persistente — `traspaso.py`, `traspaso_hook.py`, skill `/traspaso`, CLI, 18 pruebas (ADR 0011) (R3) | — |
| P12 | Router de tareas en el director o en una skill (R4, R5): tipos de tarea, secuencias, herramientas. **Router hecho 2026-10-24 (ADR 0013)**; playbooks e inventario hechos en R-20261024-01 | ✅ |
| P13 | Bloqueo de escritura por tarea para trabajo en paralelo (R6). **Hecho en parte 2026-10-24**: cerrojo de archivos del supervisor (ADR 0015); depende de que las tareas se registren en la cola | P11 |
| P14 | Aprobación humana verificable (ADR 0007): desde el celular vía servicio autenticado (evaluar GitHub), ligada a cliente + acción + hash, un solo uso, verificada en `publicacion.py`; hook bloquea `gobierno/`, `aprobadores.json` y registros de aprobación; pruebas de rechazo. Publicaciones y envíos siguen bloqueados hasta comprobarlo (R7) | P16, decidir dónde se ejecutan acciones reales |
| P15 | Diseño de conexiones MCP/API (R8). **n8n, 2026-10-24**: inventario del equipo, fichas de n8n-mcp y n8n-skills, y propuesta en dos etapas (`docs/propuestas/n8n-conexion-futura.md`): primero sin instancia; después solo pruebas, con lanzador integrado a `secretos.py`. Nada instalado ni conectado. Pendiente: LucidBot (U1) y correo (H2) | U1, U5, aprobación ADR 0014 |
| P16 | Guía de instalación en otro computador; **primer commit local hecho 2026-10-24 (`e21eefe`, H6; sin push)**; publicar en `TIC-Digital-Services/TICDS-BotOps` (privado) solo con autorización expresa (R9). Al preparar la conexión: **comprobar rol de owner** de `henryquinterojimenez`, plan de la organización y qué permite (repos privados, Environments con revisores) | Autorización del usuario |
| P17 | **Hecho 2026-10-24 (ADR 0014)**: catálogo en `conocimiento/herramientas-externas/` (no `skills-externas/`, porque abarca plugins y MCP) con política, estados, plantilla de ficha y pruebas (R10) | ✅ |
| P18 | **Hecha la revisión** (2026-10-24, commit `03ceb42f`, MIT): apto con condiciones (`conocimiento/herramientas-externas/claude-video/`). **Instalado 2026-10-24 por H3** (R12; `claude-video/instalacion-2026-10-24.md`). Plan adaptado a ADR 0014 (entorno separado y reversión) | Autorización del usuario |
| P19 | Inventario por lotes del canal `@lucidbotco` con estados Localizado · Procesado parcialmente · Analizado · Comprobado en LucidBot (R11, R12; amplía P7). **2026-10-24**: lote de prueba de 3 videos con fichas y síntesis (`conocimiento/lucidbot/videos/`), solo transcripción; resto del canal pendiente | P18 |
| P20 | Parte pública **hecha 2026-10-24** (`conocimiento/lucidbot/tienda-y-herramientas.md`): el catálogo de la tienda se carga con un POST que no se ejecutó, y `herramientas.lucidbot.co` solo enlaza a 2 GPT. Falta Skool con sesión iniciada por el usuario y el catálogo con observación autorizada (R11) | U12 / sesión del usuario |
| P21 | Evaluar `instagram-agent-skill` (R13) | U13 |
| P23 | Hook demasiado estricto: bloquea comandos que solo *mencionan* el texto de publicación de git o `.env` (p. ej. dentro de un heredoc de documentación, 2026-10-23). Ajustar para analizar el comando ejecutado, no texto citado, sin debilitar el bloqueo real; con pruebas (R2). **Hecho 2026-10-24**: se permite solo la plantilla exacta; siguen bloqueados `.env` y sus variantes, `secretos/` y `privado/` (también con `cd`); el texto citado o en heredocs que escriben a archivo ya no bloquea, salvo con intérprete o sustitución de comandos; 89 pruebas OK y comprobación en vivo. **Alcance**: `.gitignore` evita incorporar archivos por defecto, pero no impide leerlos ni enviarlos; el hook textual es una protección parcial, no una garantía de aislamiento (`docs/propuestas/configuracion-secretos.md`, «Alcance real de cada barrera») | ✅ |
| P24 | Respaldo y recuperación de datos privados de clientes (no GitHub) y acceso/transferencia segura a otro equipo (ADR 0009). **H1 respondida 2026-10-24**: destino Google Drive personal de Henry. Antes del primer respaldo con datos reales hay que diseñar: cifrado antes de subir (Drive es un proveedor externo y una carpeta sincronizada), compatibilidad con la autorización de Mi Futuro (U20) y exclusión del archivo de variables (ADR 0009). La copia no la hace un agente con el conector de Drive (H8). Hoy no hay datos reales | U20 |
| P25 | Ubicación y aislamiento del entorno de operación TICDS (revisar recursos del VPS; opciones en `conectores/n8n/propuesta-entorno-pruebas.md`) (ADR 0010) | U5 (proveedor VPS) |
| P26 | Diseño del conector local de Mi Futuro: saliente, TLS, solo lectura, consultas con nombre (ADR 0010) | U6, U17 |
| P27 | Confirmar en condiciones oficiales de Anthropic el uso de la suscripción fuera de lo interactivo; hasta entonces automatizaciones solo con clave de API (ADR 0010) | — |
| P28 | Aplicar hooks de traspaso en `settings.json` (**persona**, `docs/propuestas/configuracion-secretos.md` §4) y comprobar en sesión nueva que SessionStart muestra el informe y `/exit` actualiza el automático. **2026-10-24**: hooks añadidos por la persona; configuración y comando verificados. **Hecho y comprobado**: `/exit` reescribió el traspaso automático (01:10:09, origen `auto:session_end`), `claude --continue` mostró el informe de inicio y `PostToolUse` guardó al editar el registro | ✅ |
| P22 | Entorno de pruebas aislado de n8n: propuesta en `conectores/n8n/propuesta-entorno-pruebas.md` (recomendado: local ahora, VPS aparte después; no tocar producción). Instalar requiere autorización y ADR | Autorización del usuario |
