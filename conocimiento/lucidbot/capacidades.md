# Matriz de capacidades de LucidBot

Actualizada: 2026-10-25. **Una sola operación comprobada en una cuenta real**: `GET /accounts/me` (ver `comprobaciones/2026-10-25-identificar-cuenta.md`). El resto sigue «Documentada» o «Ambigua». Cobertura de fuentes: `cobertura-2026-10-25.md`.
Detalle y evidencia: API → `api-swagger.md` [S-xx]; centro de ayuda y sitio → `sintesis-plataforma-api-crm.md` [R1-xx], `sintesis-flujos-integraciones-ia.md` [R2-xx]. Inventario: `fuentes.md`.

**Reglas de lectura**
- *API de plataforma* (`https://panel.lucidbot.co/api/`, v1.1, cabecera `X-ACCESS-TOKEN`) ≠ *API de herramientas* (v «beta», utilidades de texto/hash/QR/distancia, sin datos del bot).
- Lo visible en el panel **no** prueba que exista endpoint público. Columna «Panel» = documentado en la ayuda para la interfaz.
- Estados: *Documentada* (en especificación) · *Ambigua* · *No encontrada* · *Solo panel* · *Capacidad comprobada* (requiere prueba registrada).

| # | Capacidad | API plataforma | Panel (ayuda) | Estado API | Uso en BotOps | Comprobar en cuenta |
|---|---|---|---|---|---|---|
| 1 | Identificar cuenta/bot | `GET /accounts/me`, `/admins`, `/teams`, `/integrations` | — | **`GET /accounts/me`: Capacidad comprobada (2026-10-25)**; el resto, Documentada. El token se genera en Ajustes > Integraciones (H-9816559, documentado) | Registro de bots | ¿Token por cuenta o por bot? ¿cómo se listan varios bots? |
| 2 | Contactos | `GET /contacts/{id}`, `GET /contacts/find_by_custom_field` (máx. 100, sin paginación) | Sí | Documentada (sin listado masivo) | Auditoría puntual | ¿Existe listado completo? |
| 3 | Campos personalizados | `GET/POST /accounts/custom_fields…`, campos por contacto, `bot_fields` | Sí | Documentada | Inventario, segmentación | — |
| 4 | Etiquetas | `GET/POST/DELETE /accounts/tags…`, etiquetas por contacto | Sí | Documentada | Segmentación | ¿Poner etiqueta dispara automatizaciones? |
| 5 | Mensajes e historial | **Ninguno de lectura**; solo `POST …/ai/save_messages` (escritura) | Historial en la bandeja; variable `chat_history_details` (hasta 200 mensajes) en flujos [R1] | **No encontrada** | Captura vía flujo → solicitud externa → n8n (diseño) | Confirmar ausencia; probar variable en flujo de prueba |
| 6 | Enviar mensajes/flujos | `POST /contacts/{id}/send/{flow_id}`, `/send/text`, `/send/file`, `/send_content`, `/send/products` | Sí | Documentada | **Bloqueado** (nivel 3) | Ventana 24 h / plantillas: **documentada** (fuera de 24 h solo plantilla aprobada por Meta; H-8903349, H-9509022, H-9518727, H-9592523, H-9524576, H-9834337, H-9816613; ver `cobertura-2026-10-25.md`), no comprobada |
| 7 | Gestionar flujos | `GET /accounts/flows` (solo id y nombre) | Editor; «Duplicar»; carpetas; **«Versiones del Flujo»**: cada publicación crea versión con fecha y se puede «Restaurar» (sin autor, comparación ni exportación) [R2-17] | Ambigua (solo listado) | Inventario; cambios y **reversión de flujos manuales** desde el panel | ¿Restaurar crea versión nueva? ¿quién puede publicar/restaurar? |
| 8 | Disparadores | Ninguno | «Disparadores y acciones» (> 20 eventos) [R1] | No encontrada / Solo panel | Diseño de captura por eventos | Lista vigente de disparadores |
| 9 | CRM (embudos/oportunidades) | 13 endpoints `/pipelines/…` (no crea embudos ni etapas) | Sí (detalle solo en videos) | Documentada | CRM (frente 7) | Estructura, campos, permisos |
| 10 | Webhooks/eventos salientes | Ninguno | Se anuncian en el sitio sin documentación [R1]. Make y Zapier (app «Appcontx») emiten eventos: etiqueta añadida, campo cambiado, paso a humano/bot; y pueden enviar flujos [R2]. **No hay n8n nativo** | No encontrada | Monitoreo vía n8n: *Disparador → Solicitud externa*, o patrón Make/Zapier | ¿Existe webhook nativo? ¿firma, reintentos? |
| 11 | Solicitudes externas (desde flujos) | n/a (función del panel) | Guarda `http_status_code` y `http_response_body`, ramifica; envía `X-USER-ID`; sin documentación de timeout/reintentos/firma [R1] | Solo panel | Integración con n8n y SIESA (vía n8n) | Timeout, reintentos, cabeceras secretas |
| 12 | Leer instrucciones de IA | `GET /agents/`, `GET /agents/{id}` — el esquema **no** incluye `prompt` | El prompt vive en **dos sitios**: configuración global (con «Respuesta predeterminada», cada mensaje va a la IA) y **pasos OpenAI dentro de flujos**. Respuestas automáticas y Dialogflow tienen prioridad. Herramientas de IA = «Disparadores AI» (nombre, descripción ≤ 200 car., flujo destino). Soporta también Gemini y Claude [R2] | Ambigua | Respaldo antes de cambios; la auditoría debe revisar **ambos** sitios | ¿`GET /agents/{id}` devuelve el prompt? ¿Los pasos OpenAI de flujos son legibles? **Crítico** |
| 13 | Modificar instrucciones de IA | `POST /agents/{agent_id}` (prompt, modelo, max tokens) | Sí | Documentada | **Bloqueado** (publicación, nivel 3) | Solo tras resolver #12 |
| 14 | Exportar/respaldar configuración | `POST /accounts/templates/{id}/generateSingleUseLink` (contenido incierto) | Plantillas | Ambigua | Respaldo propio: instantánea de listados (#1, #3, #4, #7, #9, #12) | ¿Qué incluye una plantilla? |
| 15 | Restaurar configuración | `POST /accounts/templates/{id}/install` (¿sobrescribe o fusiona?) | Plantillas | Ambigua | **Bloqueado**; reversión prevista manual | Comportamiento de `install` |
| 16 | Registro de errores | Ninguno | *Flujos → Registro de errores* (tipo, fecha, canal, contacto) + catálogo de errores [R1] | Solo panel | Auditoría técnica (observación vía panel) | ¿Exportable? ¿retención? |
| 17 | Límites de tasa / errores | Sin evidencia; sin esquema de error común | — | No encontrada | Backoff conservador en conector | Medir con lecturas |

## Implicaciones para la arquitectura
1. **No hay lectura de historial por API** → la auditoría conversacional necesita (a) exportación manual desde el panel, (b) captura propia mediante flujo + solicitud externa → n8n, o (c) evidencia de un endpoint no documentado. Decisión pendiente (`tareas/registro.md`).
2. **El respaldo del prompt de IA no está garantizado** → no se habilitará `POST /agents/{id}` sin probar que la lectura devuelve el prompt completo.
3. **Flujos sin API de edición** → las mejoras de flujos se publican manualmente con checklist y capturas. La reversión manual es viable con «Versiones del Flujo» → Restaurar → Publicar [R2-17], pendiente de comprobar en la cuenta.
6. **Secuencias de seguimiento**: el *follow-up* solo se envía si el usuario no responde, máximo 3 seguidos y hasta 30 días [R2]. Relevante para recompra (frente 9). No se encontró documentación sobre la ventana de 24 h de WhatsApp.
4. **Indicio de marca blanca** (Chatrace/Appcontx) [S-05]: podría haber documentación del proveedor de base con más detalle. No usar sin verificar que aplica a LucidBot.
5. **Riesgo de secretos en flujos**: la variable `{{api_key}}` puede exponer la clave si se usa en solicitudes externas [R1]; incluir en auditoría de seguridad.
