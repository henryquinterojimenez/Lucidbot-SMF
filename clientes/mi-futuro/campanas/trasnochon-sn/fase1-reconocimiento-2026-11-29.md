# Trasnochón Sierra Nevada · Fase 1: reconocimiento (solo lectura)

Fecha: 2026-11-29, 01:12-01:40 (hora de Bogotá, Get-Date). Tarea: campaña WhatsApp del `PROMPT_CAMPANA_TRASNOCHON.md`.
Política: `cli.py permitir mi-futuro lectura_datos` → PERMITIDO (nivel 2). `campana` y `envio_mensaje` → BLOQUEADO (nivel 3).
Qué se tocó: solo lecturas GET (API de LucidBot y API REST de n8n), `tools/list` del MCP de n8n y lectura del panel. En el panel se abrió el formulario de difusión y se canceló sin guardar (siguen siendo 18 difusiones, comprobado por API). No se cambió nada.

## 1. Variables de `.env` (solo nombres)

| Servicio | Variables | Nota |
|---|---|---|
| Graph API de Meta (WhatsApp Cloud) | **ninguna** | No hay token, WABA ID, phone_number_id ni app ID |
| LucidBot | `MIFUTURO_LUCIDBOT_TOKEN`, `_ACCOUNT_ID`, `_USER_ID`, `_KEY`, `_PANEL_URL` | El conector usa solo el TOKEN y solo GET. La `KEY` es la de Ajustes > General: no se usa (regla de secretos) |
| n8n | `MIFUTURO_N8N_API_URL`, `_API_KEY`, `_MCP_SERVER_URL`, `_MCP_ACCESS_TOKEN`, `MIFUTURO_MCP_MODE`, `MIFUTURO_LOG_LEVELF`, `MIFUTURO_DISABLE_CONSOLE_OUTPUT` | |
| Correo | `BOTOPS_MAIL_NOMBRE`, `_ENVIO`, `_FROM`, `_TO`, `_SMTP_HOST`, `_SMTP_PUERTO`, `_USUARIO`, `_CLAVE` | SMTP de BotOps. No hay variables con los correos de Mayra ni de Jaime |
| Otro cliente | `NEUMOCESAR_*` | No se usa (aislamiento) |

Panel (Ajustes > Canales > WhatsApp): número +57 312 466 0101, WABA ID 496265906899791, Phone ID 487141444482128.

## 2. Capacidades

| Capacidad | ¿Se puede? | Vía | Estado |
|---|---|---|---|
| Calidad del número (`quality_rating`), límite de mensajería, apps suscritas a la WABA | **No verificado** | Graph API: sin credencial. El panel de LucidBot no lo muestra | Pendiente de acceso |
| Listar los 6.827 contactos | **No por API**: no hay endpoint de lista (solo por id o por campo personalizado) | Export del panel o filtros de la difusión | Comprobada (especificación + `GET /accounts/me` → `total_users` 6827) |
| Fecha de última interacción, suscrito, bloqueado, archivado | Sí, por contacto | `GET /contacts/{id}` → `last_interaction` (epoch ms), `subscribed`, `blocked`, `archived` | Comprobada con el contacto de prueba |
| Poner etiquetas | Existe `POST /contacts/{id}/tags/{tag_id}` | API | **Nivel 3** (`escritura_externa`): bloqueado |
| Enviar una plantilla a un contacto | No hay endpoint de plantilla suelta. `POST /contacts/{id}/send/{flow_id}` envía un flujo (que puede llevar la plantilla) | API | **Nivel 3** (`envio_mensaje`): bloqueado |
| Difusión nativa con filtros | Sí. «Mensajes masivos» → WhatsApp → «Plantilla de Mensaje» → mensaje = un flujo; envío ahora o programado; contador de receptores antes de enviar | Panel | Comprobada (formulario abierto y cancelado) |
| Filtros de la difusión | Última interacción (fechas, intervalo), Etiquetas, Suscrito al bot, Blocked, Archivado, Interactuado en 24 h, «Retransmisiones enviada/entregada/falló», «Error en el último mensaje enviado», campos personalizados | Panel | Comprobada. Sin filtros marca **6.185 receptores** (de 6.827) |
| Métricas de una difusión | Enviado, entregado, visto, clic, fallo | Panel (lista de difusiones). La API solo da id, nombre, estado y fechas | Comprobada |
| «Solicitud de API Externa» en un flujo | Existe en el editor | Panel | Documentada en `evaluaciones/2026-11-24-avisos-equipo-whatsapp/sondas-2026-11-24.md` |
| MM Lite (API de mensajes de marketing de Meta) | Existe el ajuste, **desactivado** | Panel > WhatsApp > Ajustes | Observada. Activarlo = `APROBAR AJUSTE` |
| n8n: workflows | 15 (6 activos) en `smfautomatic.com` | API REST (GET) | Comprobada |
| n8n: MCP | 3 herramientas: `search_workflows`, `get_workflow_details`, `execute_workflow`. No crea ni edita workflows | MCP | Comprobada |
| n8n: credenciales | Por los nodos: Gmail (2), LucidBot Tempo (header), Anthropic, SMF Reportes, Postgres, SMTP Roundcube, IMAP (2), Telegram. **Ninguna de WhatsApp ni Graph**. `GET /credentials` → 405; Data Tables → 404 | API REST | Comprobada |
| n8n: workflows que ya envían WhatsApp | «Tempo – aviso WhatsApp» (activo), por la API de LucidBot | API REST | Observada (proyecto Tempo, no de la campaña) |
| Agente IA del bot | Producción usa acciones de OpenAI dentro de «Inicial» (clasifica y deriva). Los 8 agentes del Centro de IA son de una plantilla y ningún flujo los usa. `GET /agents/` → 404 | Lectura del 2026-11-20 (`auditorias/2026-11-20-lectura-mi-futuro-v3.md`) | Observada |
| Opt-in / baja | Etiquetas `PoliticasAceptadas`, `Aceptadas`, `Marketing0`, `Marketing0001`, `Marketing1`, `Marketing2`, `Marketing3`; campos `Aceptacion politicas`, `Promociones`, `Suscrito`, `Fecha_Suscripcion`. **No existe** `no_promociones` | API | Nombres comprobados; **significado por confirmar** con Henry |

## 3. Riesgos

1. **Último masivo: 56,9 % de fallos.** «Encuesta_Universitaria» (15/05/2026): 4.819 de audiencia, 42,4 % entregado, 29,1 % visto, 0 % clic. Sin la Graph API no se sabe por qué (números inválidos, 131049 o calidad). Repetirlo con 6.800 contactos pone en riesgo el número (regla de oro).
2. **Calidad y límite del número sin verificar.** Hace falta leerlos en el WhatsApp Manager o con un token de solo lectura antes de fijar el tamaño de las oleadas.
3. **Consentimiento.** No hay una etiqueta clara de opt-in a promociones. Sin ella, S0 queda vacío y todo depende de la recencia (S1-S3).
4. **Tiempo.** La primera ventana de envío es hoy, domingo 29, de 10:00 a 18:00. La plantilla aún no existe y Meta puede tardar en aprobarla.
5. **Nivel de autonomía.** Lo que piden las fases 4 a 6 es nivel 3 en esta etapa (detalle en la §5).
6. **n8n compartido.** La instancia también tiene workflows de otros negocios (Zuneki, ingesta bancaria SMF) y su credencial de Postgres la usan esos procesos. Guardar ahí teléfonos de clientes de Mi Futuro mezcla datos.
7. **Sede «Sierra Nevada».** El bot ya tiene una sede «NEVADA» (todos los días, 8:00-20:00, con dirección en el prompt del asistente de información). Hay que confirmar si es la misma. Si lo es, el bot dará ese horario a quien pregunte durante la campaña.
8. **Archivos con otro nombre.** El prompt cita `propuesta.pdf` y `flyer.jpg`. En la carpeta están `Propuesta_Trasnchon_MiFuturo Sierra Nevada.pdf` y `trasnochon.jpeg` (900×1600, 354 KB: sirve como encabezado).

## 4. Ruta recomendada: C (difusión nativa de LucidBot)

| Ruta | A favor | En contra |
|---|---|---|
| A: n8n → API de LucidBot | Lotes y disyuntor automáticos | La API no envía plantillas sueltas: habría que enviar un flujo por contacto (≈6.800 llamadas de nivel 3). Hay que crear workflows en el n8n de producción (prohibido en nivel 2) |
| B: n8n → Graph API | Control total y códigos de error de Meta | No hay credencial de Graph. Las métricas de entrega llegan a LucidBot, no a n8n. Es el mismo bloqueo de nivel 3 |
| **C: difusión nativa** | Ya funciona y está a la vista. Usted la lanza. Muestra entregados, vistos, clics y fallos por oleada. **Las oleadas se arman con los filtros nativos sin escribir etiquetas** (Última interacción por intervalo, excluir «Retransmisiones falló» y «Blocked», excluir quien ya recibió la difusión del Trasnochón) | La pausa es manual. No hay disyuntor automático: se lee la difusión 2 h después de cada oleada antes de liberar la siguiente |

Así la ruta C no necesita escribir etiquetas de oleada en 6.800 contactos (nivel 3).

## 5. Choques con la política del repositorio (gana la política)

| Paso del prompt | Clasificación | Qué queda |
|---|---|---|
| Lanzar difusiones, enviar la plantilla a Meta | `campana`, `envio_mensaje` (nivel 3) | Henry, como ya dice el prompt |
| Fase 4: flujos A/B/C en producción, etiquetas y campos nuevos, «Solicitud de API Externa» | `escritura_externa` / `publicacion` (nivel 3) | Construirlos en la carpeta de pruebas (`PRUEBAS-BVA-2026-11`, recurso sandbox) sí está permitido. Para que los botones de la plantilla los usen con clientes reales hace falta subir el nivel o que Henry los ate en producción |
| Fase 5: bloque en el agente | `publicacion` | `APROBAR AGENTE` no basta mientras el nivel sea 2 |
| Fase 6: workflows en el n8n de producción | Prohibido en nivel 2 (AGENTS.md §2.3) | Diseño en JSON en el repositorio; los importa Henry |
| WF-04/WF-05: monitoreo e informes cada 6 h | `monitoreo_programado` (nivel 3) | Igual |
| Fase 2: 6.827 contactos reales | Datos reales: solo con autorización y campos mínimos | El CSV va en `data/` (fuera de Git); se procesa en local |

Subir el nivel es una decisión de Henry: se edita `clientes/mi-futuro/politica.json` y se registra en `docs/decisiones/`.

## 6. Lo que falta de Henry para seguir

1. Calidad del número y límite de mensajería (WhatsApp Manager), o un token de Graph **de solo lectura** en `.env`.
2. Significado de `PoliticasAceptadas`, `Aceptadas`, `Marketing0..3` y `Promociones`: ¿alguna es opt-in a promociones?
3. Si «Sierra Nevada» es la sede «NEVADA» del bot, y su dirección.
4. El PDF corregido (5:00 p. m.), los números de la oleada 0 y los correos de Mayra y Jaime.
5. Si sube el nivel para esta campaña o se queda en: flujos en la carpeta de pruebas + difusión que lanza usted.
