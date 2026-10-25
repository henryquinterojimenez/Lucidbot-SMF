# LucidBot: API pública según Swagger (plataforma y herramientas)

- **Fecha de consulta:** 2026-10-23 (cabecera `date` del servidor: Fri, 23 Oct 2026 17:19:20 GMT)
- **Alcance:** solo documentación pública. **No se llamó a ningún endpoint de la API** (ni siquiera GET sin token). No se ha probado nada con una cuenta real.
- **Producto:** LucidBot (lucidbot.co), plataforma de chatbots. No tiene relación con Lucidchart, Lucidspark ni Lucide.ai.

## 1. Encabezado: localización de las especificaciones

| API | Página Swagger UI | Cómo se localizó la especificación | URL resuelta de la especificación | Formato | Versión declarada | Archivo guardado | SHA-256 |
|---|---|---|---|---|---|---|---|
| Plataforma | https://panel.lucidbot.co/api/swagger/ | En el `<script>` en línea del HTML, dentro de `window.onload`: `else if(location.href.includes('/api/swagger')) url = '../../php/images.php?id=swagger.json';` y después `SwaggerUIBundle({ url: url, ... })`. La ruta relativa se resolvió contra `/api/swagger/` | https://panel.lucidbot.co/php/images.php?id=swagger.json | JSON, `"swagger": "2.0"` (servido con `content-type: text/html`) | `info.version` = **1.1**, `info.title` = "API Docs" | `especificaciones/plataforma-openapi.json` (98 037 bytes) | `9424bd6fa547b0e944a711d64a122e45deec437cf01ab6aab843031e03c6a848` |
| Herramientas | https://panel.lucidbot.co/api/swagger/tools | Mismo patrón: `else if(location.href.includes('/api/swagger')) url = '../../php/images.php?id=swagger-tools.json';`. La página no tiene barra final, así que la base relativa es `/api/swagger/` | https://panel.lucidbot.co/php/images.php?id=swagger-tools.json | JSON, `"swagger": "1.0"` (valor no estándar; la estructura es Swagger 2.0) | `info.version` = **beta**, `info.title` = "API Documentation" | `especificaciones/herramientas-openapi.json` (19 229 bytes) | `f48d2fd6cf5dd1ac19b2685c5b1a5bc4a687dd1ccee4eebf6320905bdd0616c6` |

Actualización 2026-10-24 (tarea T-20261024-26): S-02 cambió sin subir `info.version` (sigue en 1.1). La copia revisada **no se sobrescribió**; la nueva se guardó aparte, descargada por GET público de la URL de la especificación (S-02, no de la API) y verificada contra el hash detectado en `swagger-variantes.md`.

| Copia | Archivo | Fecha | Bytes | Operaciones | SHA-256 |
|---|---|---|---|---|---|
| Revisada (original) | `especificaciones/plataforma-openapi.json` | 2026-10-23 | 98 037 | 65 | `9424bd6fa547b0e944a711d64a122e45deec437cf01ab6aab843031e03c6a848` |
| Actual | `especificaciones/plataforma-openapi-2026-10-24.json` | 2026-10-24 | 101 438 | 69 (+4 `/broadcasts`, ninguna quitada ni modificada) | `9874c95704c3ab94376207ebcac5fd62cc39fadee4719f225ad70b1402a60bbe` |

El conector (`herramientas/botops/conector_lucidbot.py`) usa la unión de ambas copias y bloquea toda escritura en nivel ≤ 2.

Notas de localización:
- **No se adivinó ninguna ruta.** Las dos URL salen del código de las páginas. No se probaron `/swagger.json` ni otras rutas.
- Las páginas tienen otras ramas que no aplican a este dominio: si el host empieza por `https://api.chatrace` (o `https://api.chat` en la de herramientas), cargan `swagger.json?v=21` / `swagger-tools.json?v=2`. En otro caso cargan `swagger-wt.json?v=22` / `swagger-tools-wt.json?v=2`. El favicon apunta a `appcontx.com`. **Indicio (no confirmado):** LucidBot parece una marca blanca de la plataforma Chatrace/Appcontx. Esas variantes no se descargaron.
- Ambas páginas usan Swagger UI 3.16.0 desde cdnjs. SHA-256 del HTML: plataforma `5e61de86…8c36`, herramientas `de0cee0c…7137`.
- Los archivos se guardaron byte a byte, tal como se descargaron.

## 2. Inventario de fuentes

| ID | Título | URL | Tema | Fecha consulta | Versión | Estado |
|---|---|---|---|---|---|---|
| S-01 | API Docs (Swagger UI plataforma) | https://panel.lucidbot.co/api/swagger/ | Página que carga la especificación de plataforma | 2026-10-23 | Swagger UI 3.16.0 | Leída |
| S-02 | API Docs (especificación plataforma) | https://panel.lucidbot.co/php/images.php?id=swagger.json | Cuentas, contactos, embudos, agentes IA, plantillas, citas, ecommerce | 2026-10-23 | 1.1 | Leída |
| S-03 | API Docs (Swagger UI herramientas) | https://panel.lucidbot.co/api/swagger/tools | Página que carga la especificación de herramientas | 2026-10-23 | Swagger UI 3.16.0 | Leída |
| S-04 | API Documentation (especificación herramientas) | https://panel.lucidbot.co/php/images.php?id=swagger-tools.json | Utilidades de texto, URL, hash, QR y distancia | 2026-10-23 | beta | Leída |
| S-05 | Variantes `swagger-wt.json` / `swagger-tools-wt.json` / `api.chatrace…` | Referenciadas en S-01 y S-03 (rutas relativas, no aplican a este dominio) | Posibles versiones de marca blanca | 2026-10-24 | — | Leída (vía S-06 a S-09, `swagger-variantes.md`) |

## 3. Autenticación, URL base, paginación, límites y errores

| Aspecto | Plataforma (S-02) | Herramientas (S-04) |
|---|---|---|
| Autenticación | `securityDefinitions.APIKeyHeader`: `type: apiKey`, `in: header`, `name: X-ACCESS-TOKEN`. Se aplica de forma global (`security: [{APIKeyHeader: []}]`) | Idéntica: `X-ACCESS-TOKEN` en cabecera, aplicada de forma global |
| Obtención y alcance del token | Sin evidencia en la especificación (no dice cómo se genera, si es por bot o por usuario, ni si caduca) | Sin evidencia en la especificación |
| URL base | `schemes: [https]`, `host: panel.lucidbot.co/api`, `basePath: /`, lo que da **https://panel.lucidbot.co/api/** | Igual: **https://panel.lucidbot.co/api/** (rutas `/tools/...`) |
| Formato | `produces: application/json`. Las entradas usan JSON (`application/json`) o formulario (`application/x-www-form-urlencoded`) según el endpoint | Casi todo `application/x-www-form-urlencoded`. `/tools/echo` usa JSON |
| Paginación | `offset` (por defecto 0) + `limit` (por defecto 100), ambos en query, **solo** en `GET /pipelines`, `GET /pipelines/{id}/opportunities` y `GET /pipelines/{id}/opportunities/{id}/comments`. `GET /contacts/find_by_custom_field` devuelve **como máximo 100** contactos, ordenados por la última actualización del campo, sin paginación. `GET /agents/` y `GET /calendars` declaran `"maximum": "100"` en el arreglo de respuesta. No hay page/cursor | No aplica |
| Límites de tasa | Sin evidencia en la especificación (no hay 429 ni cabeceras de rate limit) | Sin evidencia en la especificación |
| Errores | No hay un esquema de error común. Solo hay códigos sueltos: `GET /contacts/{id}` → 400 "Invalid username supplied", 404 "User not found". `find_by_custom_field`, `/agents/` y `/calendars` → 400 "Invalid parameters". `POST /agents/{id}` → 400 (sin descripción). `POST /contacts/{id}/pay/{order}` → 400/402/404. `POST /contacts/{id}/order/{order}` → 400/402/404. Varias escrituras devuelven `{"success": true}`. Otras solo declaran `default` | Solo 200 "successful operation". Sin evidencia de errores |

## 4. Catálogo completo de endpoints

### 4.1 API de plataforma: 65 operaciones revisadas el 2026-10-23 (54 rutas según el conteo original) + 4 de `/broadcasts` detectadas el 2026-10-24 (69 en total)

Etiquetas usadas en las operaciones: Accounts, Contacts, Pipelines, AI Agents, Templates, Appointment Management, Ecommerce, Broadcasts (nueva el 2026-10-24). Solo Accounts y Contacts aparecen en el bloque `tags` raíz.

#### Accounts (18)
| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| GET | /accounts/me | Detalles de la cuenta de negocio (getAccountInformation) | Devuelve page_id, name, active, created, total_users |
| GET | /accounts/admins | Admins de la cuenta (getAccountAdmins) | Esquema Admin (email, nombre, available) |
| GET | /accounts/teams | Equipos (getAccountTeams) | Arreglo de Team |
| GET | /accounts/tags | Todas las etiquetas (getAccountTags) | |
| POST | /accounts/tags | Crear etiqueta (createTag) | form `name`. Escritura |
| GET | /accounts/tags/{tag_id} | Etiqueta por id (getTagById) | |
| DELETE | /accounts/tags/{tag_id} | Borrar etiqueta (deleteTag) | **Destructivo** |
| GET | /accounts/tags/name/{tag_name} | Etiqueta por nombre (getTagByName) | |
| GET | /accounts/flows | Todos los flujos (getAccountFlows) | Solo devuelve `id` y `name`, no el contenido del flujo |
| GET | /accounts/custom_fields | Campos personalizados (getAccountCustomFields) | |
| POST | /accounts/custom_fields | Crear campo personalizado (createCustomField) | JSON: name, type 0-4, isBotField, value, description. Escritura |
| GET | /accounts/custom_fields/{custom_field_id} | Campo por id (getCustomFieldById) | |
| GET | /accounts/custom_fields/name/{custom_field_name} | Campo por nombre (getCustomFieldByName) | |
| GET | /accounts/bot_fields/{bot_field_id} | Valor de campo de bot (getBFieldValue) | |
| POST | /accounts/bot_fields/{bot_field_id} | Asignar valor de campo de bot (setBField) | form `value`. Escritura |
| DELETE | /accounts/bot_fields/{bot_field_id} | Vaciar campo de bot (removeBField) | **Destructivo** |
| GET | /accounts/integrations | Integraciones y su estado (getAccountIntegrations) | openai, gemini, claude, xai, deepseek, google_sheets, email → `active` |
| POST | /accounts/templates/{template_id}/generateSingleUseLink | Generar enlace de plantilla de un solo uso (generateTemplateLink) | Devuelve `link`. Posible vía de exportación (ver §5) |

#### Contacts (15)
| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| GET | /contacts/{contact_id} | Contacto por id (getUserByName, nombre engañoso) | Esquema Contact con tags, custom_fields, canal, last_* |
| GET | /contacts/find_by_custom_field | Buscar contactos por valor de campo (findByCustomField) | query `field_id` (admite `phone`/`email`) y `value`. Máximo 100. **No hay endpoint para listar todos los contactos** |
| GET | /contacts/{contact_id}/tags | Etiquetas del contacto (getUserTags) | |
| POST | /contacts/{contact_id}/tags/{tag_id} | Añadir etiqueta (addTagToUser) | Escritura. Puede activar automatizaciones (sin evidencia) |
| DELETE | /contacts/{contact_id}/tags/{tag_id} | Quitar etiqueta (removeTagFromUser) | **Destructivo** |
| POST | /contacts | Crear contacto (createNewContact) | JSON: phone (obligatorio), email, nombres, gender y `actions` (add_tag, set_field_value, **send_flow**) |
| GET | /contacts/{contact_id}/custom_fields | Campos del contacto (getUserFields) | |
| GET | /contacts/{contact_id}/custom_fields/{custom_field_id} | Valor de un campo (getFieldValue) | |
| POST | /contacts/{contact_id}/custom_fields/{custom_field_id} | Asignar campo (addFieldToUser) | form `value`. Escritura |
| DELETE | /contacts/{contact_id}/custom_fields/{custom_field_id} | Quitar campo (removeFieldFromUser) | **Destructivo** |
| POST | /contacts/{contact_id}/send/{flow_id} | Enviar flujo al contacto (sendFlowToUser) | **Envío** |
| POST | /contacts/{contact_id}/send/text | Enviar texto (sendTextMessage) | JSON: text, channel (messenger, whatsapp, sms, webchat, telegram, instagram, viber, omnichannel). **Envío** |
| POST | /contacts/{contact_id}/send/file | Enviar archivo (sendFile) | JSON: url, type (file/image/audio/video), channel. **Envío** |
| POST | /contacts/{contact_id}/send_content | Varios mensajes y acciones (sendContent) | JSON: messages[], actions[], channel (incluye googleBM y rcs). **Envío** |
| POST | /contacts/{contact_id}/ai/save_messages | Guardar mensajes en el historial IA del contacto (aiSaveMessages) | JSON: messages[] {text, type, role: assistant/user/developer}. Escribe en el historial; **no lo lee** |

#### Pipelines: CRM (13)
| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| GET | /pipelines | Lista de embudos (getPipelines) | offset/limit |
| GET | /pipelines/{pipeline_id} | Embudo (getPipeline) | La descripción dice "Get list of pipelines" (error de documentación) |
| GET | /pipelines/{pipeline_id}/stages | Etapas (getPipelineStages) | |
| GET | /pipelines/{pipeline_id}/custom_fields | Campos del embudo (getPipelineCustomFields) | No declara el parámetro `pipeline_id`, aunque está en la ruta |
| GET | /pipelines/{pipeline_id}/opportunities | Oportunidades/tickets (pipelinesGetCards) | Filtro `contact_id`, offset/limit |
| POST | /pipelines/{pipeline_id}/opportunities | Crear oportunidad (pipelinesAddCard) | contact_id, title, stage_id, value, status open/won/lost, priority, assigned_admins, custom_fields |
| GET | /pipelines/{pipeline_id}/opportunities/{opportunity_id} | Oportunidad (pipelinesGetCard) | |
| POST | /pipelines/{pipeline_id}/opportunities/{opportunity_id} | Actualizar oportunidad (pipelinesUpdateCard) | title obligatorio |
| DELETE | /pipelines/{pipeline_id}/opportunities/{opportunity_id} | Borrar oportunidad (pipelinesDeleteCard) | **Destructivo** |
| POST | …/{opportunity_id}/transfer-to-pipeline | Transferir a otro embudo (pipelinesTransferCard) | target_pipeline_id, target_stage_id |
| GET | …/{opportunity_id}/comments | Comentarios (pipelinesGetComments) | offset/limit |
| POST | …/{opportunity_id}/comments | Crear comentario (pipelinesAddComment) | `content` |
| DELETE | …/{opportunity_id}/comments/{comment_id} | Borrar comentario (pipelinesDeleteComment) | **Destructivo** |

#### AI Agents (6)
| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| GET | /agents/ | Lista de agentes IA (getAIAgents) | Esquema Agent: id, name, created_by, created_at. **Sin campo prompt** |
| GET | /agents/{agent_id} | Agente por id (getAIById) | Mismo esquema Agent, sin prompt documentado |
| POST | /agents/{agent_id} | Actualizar agente (updateAIById) | JSON: `prompt`, `max_output_tokens`, `model` {openAI, gemini, claude, xAI, deepseek}. **Sobrescribe instrucciones de IA** |
| GET | /agents/functions | Funciones IA (getAIFunctions) | id, name, created_* |
| GET | /agents/mcp | MCP de IA (getAIMCPs) | id, name, created_* |
| GET | /agents/files | Archivos IA (getAIFiles) | id, name, size, url |

#### Templates (1)
| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| POST | /accounts/templates/{template_id}/install | Instalar plantilla en la cuenta (installTemplate) | JSON `template_key`. **Modifica la configuración del bot**; podría usarse para restaurar (ver §5) |

#### Appointment Management (2)
| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| GET | /calendars | Calendarios (getCalendars) | |
| GET | /calendars/{calendar_id} | Calendario por id (operationId duplicado `getProductById`; la descripción dice "Get product by id") | Error de documentación. El esquema Appointment existe, pero no hay endpoint de citas |

#### Ecommerce (10)
| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| POST | /contacts/{contact_id}/send/products | Enviar mensaje de producto (sendProduct) | **Envío** |
| GET | /contacts/{contact_id}/cart | Carrito del contacto (getUserCart) | Importes en centavos |
| DELETE | /contacts/{contact_id}/cart | Vaciar carrito (clearUserCart) | **Destructivo** |
| POST | /contacts/{contact_id}/pay/{order_id} | Marcar pedido como pagado (payOrder) | form `amount_received` (centavos). **Efecto financiero** |
| GET | /contacts/{contact_id}/order/{order_id} | Pedido (getUserOrder) | |
| POST | /contacts/{contact_id}/order/{order_id} | Cambiar estado/envío del pedido (changeOrder) | status 6/7/10/13 (13 = cancelado) |
| POST | /contacts/{contact_id}/cart/{product_id} | Añadir producto al carrito (addProductCart) | form `quantity` |
| DELETE | /contacts/{contact_id}/cart/{product_id} | Quitar producto del carrito (removeProductCart) | **Destructivo** |
| GET | /products/{product_id} | Producto (getProductById) | |
| POST | /products/{product_id} | Actualizar producto (updateProduct) | price, active, stock. **Afecta al catálogo** |

#### Broadcasts (4, nuevas el 2026-10-24; solo en `plataforma-openapi-2026-10-24.json`)
| Método | Ruta | Resumen | Notas |
|---|---|---|---|
| GET | /broadcasts | Lista de difusiones | Arreglo `data` con `"maximum": "100"`, sin paginación; 400 "Invalid parameters". Lectura (nivel 1) |
| GET | /broadcasts/{broadcast_id} | Difusión por id | 404 "Broadcast not found". Lectura (nivel 1) |
| POST | /broadcasts/{broadcast_id}/cancel | Cancelar una difusión | Sin cuerpo; devuelve `{"success": true}`. **Escritura de nivel 3** (`escritura_externa`): altera campañas en curso. Bloqueada en la etapa actual |
| POST | /broadcasts/{broadcast_id}/resend | Reenviar una difusión | Sin cuerpo; devuelve `{"success": true}`. **Envío masivo, escritura de nivel 3** (`envio_mensaje`). Bloqueada en la etapa actual |

El esquema `Broadcast` se referencia pero **no está definido** en `definitions` (`$ref` colgante); la variante Chatrace S-08 sí lo define (id, name, status, sent_at…), sin valor como referencia de LucidBot. La fila correspondiente de §5 ya está actualizada: ahora hay `resend`, pero no hay endpoint documentado para crear o programar difusiones.

Esquemas en `definitions`: Cart, Order, ProductCart, Custom_field (tipos 0-7), Admin, Team, Tag, Pipeline, PipelineStage, OpportunityComment, Opportunity, Product, Calendar, Agent, Appointment, Contact, Account.

### 4.2 API de herramientas: 17 operaciones, todas `POST`, etiqueta "Tools"

| Método | Ruta | Resumen (operationId) | Notas |
|---|---|---|---|
| POST | /tools/format_number | Formatear número | number, decimals, decimal_separator, thousands_separator |
| POST | /tools/split | Partir texto por separador | text, delimiter |
| POST | /tools/urlencode | URL-encode (query) | text |
| POST | /tools/urldecode | URL-decode ('+' → espacio) | text |
| POST | /tools/rawurlencode | URL-encode RFC 3986 | text |
| POST | /tools/rawurldecode | Decodificar %XX | text |
| POST | /tools/qrcode | Generar código QR | text |
| POST | /tools/text_to_lower | Pasar a minúsculas | text |
| POST | /tools/text_to_upper | Pasar a mayúsculas | text |
| POST | /tools/text_length | Longitud de texto | text |
| POST | /tools/substring | Subcadena | text, offset, length |
| POST | /tools/text_replace | Reemplazar texto | text, search, replace |
| POST | /tools/text_replaces | Reemplazos múltiples | search[] y replace[] |
| POST | /tools/get_url_parameters | Extraer parámetros de URL | url |
| POST | /tools/echo | Devolver el JSON enviado | Cuerpo JSON libre. Sirve para mensajes dinámicos |
| POST | /tools/hash | Hash de un dato | data, algo (por defecto sha256) |
| POST | /tools/location_distance | Distancia entre coordenadas | 4 coordenadas + `googleMapsApiKey` opcional (**dato sensible** si se envía) |

## 5. Matriz de capacidades

Ninguna capacidad figura como "comprobada": no se ha probado con cuenta real. La API de herramientas no toca datos del bot, así que su columna es "—" en todas las filas.

| Capacidad | API plataforma (endpoints) | API herramientas (endpoints) | Lectura/Escritura | Evidencia | Estado |
|---|---|---|---|---|---|
| Identificar cuentas y bots | GET /accounts/me, /accounts/admins, /accounts/teams, /accounts/integrations | — | L | S-02: getAccountInformation devuelve page_id, name, total_users. No hay endpoint para listar varios bots; el token parece ligado a una cuenta (inferencia) | Documentada en especificación |
| Consultar contactos | GET /contacts/{id}, GET /contacts/find_by_custom_field. POST /contacts (crear) | — | L/E | S-02. Solo hay búsqueda por campo, phone o email (máx. 100). **No hay listado ni paginación de todos los contactos** | Documentada en especificación (parcial: sin listado masivo) |
| Campos personalizados | GET/POST /accounts/custom_fields, GET …/{id}, GET …/name/{name}. GET/POST/DELETE /contacts/{id}/custom_fields/{cf}. GET/POST/DELETE /accounts/bot_fields/{id}. GET /pipelines/{id}/custom_fields | — | L/E | S-02 | Documentada en especificación (sin editar ni borrar la definición del campo) |
| Etiquetas | GET/POST /accounts/tags, GET/DELETE /accounts/tags/{id}, GET /accounts/tags/name/{n}. GET /contacts/{id}/tags, POST/DELETE /contacts/{id}/tags/{tag} | — | L/E | S-02 | Documentada en especificación |
| Obtener mensajes e historial de conversación | Ninguno de lectura. Solo hay `POST /contacts/{id}/ai/save_messages` (escritura) y marcas de tiempo `last_sent`, `last_seen` y `last_interaction` en Contact | — | — | S-02: no existe GET de mensajes ni de conversaciones | No encontrada en especificación |
| Enviar mensajes / flujos | POST /contacts/{id}/send/{flow_id}, /send/text, /send/file, /send_content, /send/products. POST /contacts (`actions.send_flow`) | /tools/echo ayuda a construir contenido dinámico, pero no envía | E | S-02 | Documentada en especificación (por contacto individual). **Difusión masiva**: desde el 2026-10-24 la especificación tiene `POST /broadcasts/{broadcast_id}/resend` (reenvío de una difusión, nivel 3, bloqueado; ver §4.1) |
| Gestionar flujos | GET /accounts/flows (solo id y name) | — | L | S-02. No hay crear, editar, borrar ni leer el contenido del flujo | Ambigua (solo listado; no se gestionan) |
| Disparadores | Ninguno | — | — | S-02. Solo hay efectos indirectos: etiquetas, campos y `actions` podrían activar automatizaciones (sin evidencia) | No encontrada en especificación |
| CRM (embudos/negocios) | 13 endpoints /pipelines/… (embudos, etapas, oportunidades CRUD, transferencia, comentarios) | — | L/E | S-02 | Documentada en especificación (no se crean embudos ni etapas) |
| Recibir eventos o webhooks salientes | Ninguno | — | — | S-02/S-04: no hay `webhooks`, callbacks ni suscripciones | No encontrada en especificación |
| Leer instrucciones de IA | GET /agents/, GET /agents/{id}. GET /agents/functions, /mcp, /files | — | L | S-02: el esquema `Agent` solo declara id, name, created_by y created_at. **El campo `prompt` no figura en la respuesta** | Ambigua |
| Modificar instrucciones de IA | POST /agents/{agent_id} (prompt, max_output_tokens, model) | — | E | S-02: updateAIById | Documentada en especificación |
| Exportar/respaldar configuración | POST /accounts/templates/{id}/generateSingleUseLink | — | L (genera enlace) | S-02. No dice si incluye flujos, IA o campos, ni cómo se crea una plantilla a partir del bot. Como alternativa se pueden leer los listados (tags, custom_fields, flows id/name, agents, pipelines) | Ambigua |
| Restaurar configuración | POST /accounts/templates/{id}/install (template_key) | — | E | S-02. Instala una plantilla; no se sabe si sobrescribe o fusiona | Ambigua |

## 6. Diferencias entre la API de plataforma y la de herramientas

| Aspecto | Plataforma | Herramientas |
|---|---|---|
| Propósito aparente | Operar los datos de un bot: cuenta, contactos, etiquetas, campos, mensajería, CRM, agentes IA, plantillas, ecommerce | Funciones utilitarias sin estado (texto, URL, hash, QR, distancia), pensadas para llamarlas desde flujos (bloques "API request") |
| Versión | 1.1 (`swagger: 2.0`) | beta (`swagger: 1.0`, valor no estándar) |
| Autenticación | `X-ACCESS-TOKEN` en cabecera | La misma cabecera `X-ACCESS-TOKEN`. No dice si es el mismo token |
| Host | https://panel.lucidbot.co/api/ | El mismo |
| Alcance de datos | Lee y escribe datos de clientes finales (PII: teléfono, email) y configuración | No toca datos del bot. Solo procesa lo que recibe |
| Riesgo | Alto (envíos, borrados, prompts, pagos) | Bajo. Ojo con `location_distance` (puede recibir una API key de Google) y con enviar PII a `echo` o `hash` |
| Utilidad para el conector | Núcleo | Prescindible. El conector puede hacer estas operaciones localmente |

## 7. Riesgos: operaciones que el conector debe bloquear por defecto

Recomendación: solo lectura por defecto. Cada operación de escritura debe habilitarse de forma explícita, con confirmación y registro.

**Envíos a contactos (pueden generar costos por mensaje y riesgos de cumplimiento o spam si se usan en bucle masivo):**
1. POST /contacts/{contact_id}/send/{flow_id}
2. POST /contacts/{contact_id}/send/text
3. POST /contacts/{contact_id}/send/file
4. POST /contacts/{contact_id}/send_content
5. POST /contacts/{contact_id}/send/products
6. POST /contacts con `actions` que incluyan `send_flow` (o cualquier `actions`)

**Borrados o pérdida de datos:**
7. DELETE /accounts/tags/{tag_id}
8. DELETE /accounts/bot_fields/{bot_field_id}
9. DELETE /contacts/{contact_id}/tags/{tag_id}
10. DELETE /contacts/{contact_id}/custom_fields/{custom_field_id}
11. DELETE /pipelines/{pipeline_id}/opportunities/{opportunity_id}
12. DELETE /pipelines/{pipeline_id}/opportunities/{opportunity_id}/comments/{comment_id}
13. DELETE /contacts/{contact_id}/cart y DELETE /contacts/{contact_id}/cart/{product_id}

**Cambios de configuración o comportamiento del bot:**
14. POST /agents/{agent_id}: sobrescribe el prompt o el modelo de IA. Exige un respaldo previo, pero la lectura del prompt no está documentada.
15. POST /accounts/templates/{template_id}/install: puede alterar flujos y configuración.
16. POST /accounts/bot_fields/{id}, POST /accounts/custom_fields, POST /accounts/tags.
17. POST /contacts/{id}/ai/save_messages: inyecta mensajes, incluido el rol `developer`, en el historial IA, lo que puede alterar el comportamiento del agente.

**Efectos financieros o comerciales:**
18. POST /contacts/{contact_id}/pay/{order_id} (marca un pedido como pagado)
19. POST /contacts/{contact_id}/order/{order_id} (estado 13 = cancelado)
20. POST /products/{product_id} (precio, stock, active)

**Difusiones (nuevas el 2026-10-24):**
21. POST /broadcasts/{broadcast_id}/resend: reenvío masivo de una difusión (nivel 3, `envio_mensaje`).
22. POST /broadcasts/{broadcast_id}/cancel: cancela una difusión en curso (nivel 3, `escritura_externa`).
Cualquier escritura que aparezca en una especificación futura queda bloqueada por defecto en el conector (toda operación que no sea GET exige nivel 3).

**Otros de escritura (riesgo medio):** POST /contacts/{id}/tags/{tag} y POST /contacts/{id}/custom_fields/{cf}, que pueden activar automatizaciones. Las escrituras de CRM (crear, actualizar o transferir oportunidades y comentarios). POST /contacts/{id}/cart/{product}. POST …/generateSingleUseLink (genera un enlace compartible de la configuración).

## 8. Dudas y pruebas pendientes con cuenta real

1. **Token:** ¿dónde se genera `X-ACCESS-TOKEN` en el panel? ¿Es por bot o por cuenta de usuario? ¿Caduca? ¿Tiene permisos de solo lectura? ¿Sirve el mismo token para la API de herramientas?
2. **Límites de tasa:** no están documentados. Hay que comprobar si se recibe 429 y si hay cabeceras de límite.
3. **Prompt de IA:** ¿`GET /agents/{id}` devuelve el `prompt` aunque el esquema no lo declare? Es imprescindible para respaldar antes de un `POST /agents/{id}`.
4. **Historial de mensajes:** confirmar que no hay endpoint de lectura. Las variantes S-05 se revisaron el 2026-10-24 y ninguna lo tiene (`swagger-variantes.md`).
5. **Listado de contactos:** no hay endpoint de listado. Confirmar si existe alguno no documentado o si la única vía es `find_by_custom_field` (máx. 100).
6. **Plantillas:** ¿qué incluye una plantilla (flujos, campos, etiquetas, agentes IA)? ¿`install` sobrescribe o fusiona? ¿Cómo se crea una plantilla a partir de un bot y se obtiene su `template_key`? ¿Caduca el enlace de un solo uso?
7. **Webhooks:** no hay en la especificación. Revisar si el panel ofrece webhooks salientes configurables desde la interfaz (fuera de la API).
8. **Formato de error real** (cuerpo JSON de 4xx y 5xx) y comportamiento ante IDs inexistentes.
9. **Inconsistencias de la especificación que hay que verificar:** el operationId `getProductById` duplicado (calendarios y productos), `getUserByName` para obtener un contacto por id, `GET /pipelines/{pipeline_id}/custom_fields` sin parámetro declarado, `swagger: "1.0"` en herramientas y etiquetas no declaradas en `tags`.
10. **Respuesta de `send_*`:** ¿respeta la ventana de 24 h de WhatsApp o Messenger? ¿Qué devuelve si el contacto está fuera de la ventana o desuscrito?
11. **Variantes S-05:** **revisadas el 2026-10-24** (S-06 a S-09, `swagger-variantes.md`). Derivado resuelto el 2026-10-24 (T-20261024-26): S-02 cambió sin subir de versión (4 operaciones `/broadcasts`); la nueva copia está en `especificaciones/plataforma-openapi-2026-10-24.json` (hashes en §1), el catálogo §4.1 las incluye y el conector las reconoce con `resend`/`cancel` bloqueadas. Sigue pendiente validar con cuenta real el significado de `status` y qué devuelve `GET /broadcasts`.
