# LucidBot: plataforma, API, solicitudes externas y CRM (síntesis de fuentes públicas)

- **Fecha de consulta:** 2026-10-23
- **Plataforma:** LucidBot (lucidbot.co), automatización conversacional para WhatsApp, Instagram y Messenger. No es Lucidchart, Lucidspark ni Lucide.
- **Alcance:** sitio principal, centro de ayuda (portada, colección *Avanzado*, artículos de API, solicitudes externas y CRM, y artículos de apoyo sobre modelo de datos, errores y monitoreo), canal de YouTube, un video del curso básico y la comunidad de Skool.
- **Fuera de alcance:** las colecciones *Flujos*, *Integraciones*, *OpenAI* y *Cursos complementarios* las cubre otro investigador. Swagger lo cubre otro investigador (ver `api-swagger.md`). De esas fuentes aquí solo se anotan las URL.
- **Método:** solo lectura de páginas públicas. No se inició sesión, no se enviaron formularios y no se ejecutó nada en una cuenta.

> **Bloqueo importante: el centro de ayuda no estaba disponible en vivo.** El 2026-10-23, `https://ayuda.lucidbot.co/` falló desde dos clientes distintos. Por HTTPS hubo un error de *handshake* TLS. Por HTTP, Cloudflare respondió `error code: 1001`, que es un error de resolución DNS o de configuración del dominio personalizado. Por eso todos los artículos del centro de ayuda se leyeron desde **copias archivadas de Internet Archive (Wayback Machine)**. En la tabla consta la fecha de cada copia. Hay que confirmar que el contenido siga vigente cuando el centro de ayuda vuelva a estar en línea.

---

## 1. Inventario de fuentes

En la columna "Versión/fecha publicación", "Wayback AAAA-MM-DD" es la fecha de la copia archivada que se leyó. La fecha relativa ("Actualizado hace más de…") es la que muestra el artículo, contada desde la fecha de esa copia.

| ID | Título | URL | Tema | Fecha consulta | Versión/fecha publicación si visible | Estado |
|---|---|---|---|---|---|---|
| R1-01 | LucidBot (sitio principal) | https://lucidbot.co/ | Producto, canales, integraciones, precios | 2026-10-23 | No visible (leído en vivo) | Leída |
| R1-02 | Centro de ayuda: portada (colecciones) | https://ayuda.lucidbot.co/es/ | Índice de colecciones | 2026-10-23 | Wayback 2026-05-13. En vivo: inaccesible | Parcialmente revisada |
| R1-03 | Documentación de la API de Lucid Bot | https://ayuda.lucidbot.co/es/articles/8908026-documentacion-de-la-api-de-lucid-bot | API (enlaces a Swagger) | 2026-10-23 | Wayback 2026-03-05; "Actualizado hace más de un año" | Leída |
| R1-04 | ¿Cómo usar Solicitudes Externas / Contenido Dinámico? | https://ayuda.lucidbot.co/es/articles/9882328-como-usar-solicitudes-externas-contenido-dinamico | Solicitud de API externa, mapeo de respuesta, contenido dinámico | 2026-10-23 | Wayback 2025-06-12; "Actualizado hace más de 9 meses" | Parcialmente revisada (los ejemplos JSON son imágenes y no se leyeron) |
| R1-05 | Dominando el CRM de LucidBot al 100% | https://ayuda.lucidbot.co/es/articles/10847173-dominando-el-crm-de-lucidbot-al-100 | CRM (curso de 3 módulos en video) | 2026-10-23 | Wayback 2026-03-06; "Actualizado hace más de 12 meses" | Parcialmente revisada (texto leído; videos sin transcripción) |
| R1-06 | Canal de YouTube @LucidBot-qg3gd | https://www.youtube.com/@LucidBot-qg3gd | Videos oficiales | 2026-10-23 | Responde HTTP 404 | Pendiente de acceso (el identificador ya no existe; ver R1-07) |
| R1-07 | Canal de YouTube "Lucid Bot" (@lucidbotco) | https://www.youtube.com/@lucidbotco | Videos oficiales (descripción y feed RSS) | 2026-10-23 | Último video del feed: 2026-10-14 | Parcialmente revisada (solo descripción y títulos) |
| R1-08 | "Curso Básico de LucidBot con Luis Molina, Capítulo 1" | https://www.youtube.com/watch?v=PuAodKZy2Vk | Introducción a la plataforma (en vivo, unos 62 min) | 2026-10-23 | Publicado 2025-10-28 | Localizada (descripción leída; transcripción automática no accesible) |
| R1-09 | Comunidad LucidBot en Skool | https://www.skool.com/lucidbot/about | Comunidad, cursos y novedades | 2026-10-23 | No visible | Parcialmente revisada (solo la parte pública; muro y cursos: Pendiente de acceso) |
| R1-10 | Colección "Avanzado" | https://ayuda.lucidbot.co/es/collections/8175463-avanzado | Índice de 11 artículos | 2026-10-23 | Wayback 2025-05-21 | Leída |
| R1-11 | Campos del sistema de Lucid Bot | https://ayuda.lucidbot.co/es/articles/9800935-campos-del-sistema-de-lucid-bot | Modelo de datos (variables del sistema) | 2026-10-23 | Wayback 2025-06-12; "Actualizado hace más de 9 meses" | Leída |
| R1-12 | Cómo consultar el registro de errores en tu Bot | https://ayuda.lucidbot.co/es/articles/9509579-como-consultar-el-registro-de-errores-en-tu-bot | Monitoreo y errores | 2026-10-23 | Wayback 2025-06-12; "Actualizado hace más de 12 meses" | Leída (video incrustado no visto) |
| R1-13 | Errores comunes | https://ayuda.lucidbot.co/es/articles/9000632-errores-comunes | Catálogo de errores y su solución | 2026-10-23 | Wayback 2025-06-12; "Actualizado hace más de 9 meses" | Leída (capturas no vistas) |
| R1-14 | Disparadores y Acciones | https://ayuda.lucidbot.co/es/articles/8901240-disparadores-y-acciones | Reglas por evento | 2026-10-23 | Wayback 2026-03-06; "Actualizado hace más de 2 años" | Parcialmente revisada (capturas no vistas; texto orientado a Messenger) |
| R1-15 | Qué es y cómo crear un campo personalizado | https://ayuda.lucidbot.co/es/articles/9522969-que-es-y-como-crear-un-campo-personalizado | Campos personalizados | 2026-10-23 | Wayback 2026-05-13; fecha del artículo: 25-jun-2024 | Leída |
| R1-16 | Qué es y cómo crear etiqueta | https://ayuda.lucidbot.co/es/articles/9522944-que-es-y-como-crear-etiqueta | Etiquetas | 2026-10-23 | Wayback 2026-05-13; fecha del artículo: 25-jun-2024 | Leída |
| R1-17 | Cómo ver las acciones realizadas en la bandeja de entrada | https://ayuda.lucidbot.co/es/articles/8900467-como-ver-las-acciones-realizadas-en-la-bandeja-de-entrada | Trazabilidad por contacto | 2026-10-23 | Wayback 2026-05-13; fecha del artículo: 2-feb-2024 | Leída |
| R1-18 | Cómo ver las acciones ejecutadas por el Bot a un contacto | https://ayuda.lucidbot.co/es/articles/9524009-como-ver-las-acciones-ejecutadas-por-el-bot-a-un-contacto | Trazabilidad por contacto | 2026-10-23 | Wayback 2026-03-06; "Actualizado hace más de un año" | Leída |
| R1-19 | Cómo activar o desactivar el BOT | https://ayuda.lucidbot.co/es/articles/9524503-como-activar-o-desactivar-el-bot | Pausar el bot por conversación | 2026-10-23 | Wayback 2026-03-05; "Actualizado hace más de un año" | Leída |
| R1-20 | Consultar Analíticas de LucidBot | https://ayuda.lucidbot.co/es/articles/9509626-consultar-analiticas-de-lucidbot | Métricas | 2026-10-23 | Wayback 2025-06-12; "Actualizado hace más de 12 meses" | Leída |
| R1-21 | Cómo usar tu Whitelabel Master API Key | https://ayuda.lucidbot.co/es/articles/10571147-como-usar-tu-whitelabel-master-api-key | Autenticación de la API (marca blanca) | 2026-10-23 | Wayback 2025-06-12; "Actualizado hace más de 4 meses" | Parcialmente revisada (ejemplos de solicitud en imagen o sin texto) |
| R1-22 | Colección "Cursos - Complementarios" | https://ayuda.lucidbot.co/es/collections/11974329-cursos-complentarios | Índice (1 artículo: R1-05) | 2026-10-23 | Wayback 2026-03-05 | Leída |
| R1-23 | Video "1. Introducción al CRM de Lucid Bot" | https://www.youtube.com/watch?v=XwQdBZ_vgNA | CRM: pipelines y oportunidades | 2026-10-23 | Publicado 2025-03-07 (unos 23 min) | Localizada (descripción leída; sin transcripción) |
| R1-24 | Video "2. Funcionalidades del CRM en flujos de trabajo" | https://www.youtube.com/watch?v=druHoS6jJaY | CRM con flujos | 2026-10-23 | Publicado 2025-03-04 (unos 17 min) | Localizada (descripción leída; sin transcripción) |
| R1-25 | Video "3. Utilizas disparadores y acciones en el CRM" | https://www.youtube.com/watch?v=LGwaZCXByN0 | CRM con disparadores | 2026-10-23 | Publicado 2025-03-04 (unos 9 min) | Localizada (descripción leída; sin transcripción) |
| R1-26 | Swagger de la API ("API Docs") | https://panel.lucidbot.co/api/swagger/ | Referencia de la API | 2026-10-23 | No visible | Localizada (lo cubre otro investigador) |
| R1-27 | Swagger de la API de Herramientas | https://panel.lucidbot.co/api/swagger/tools | API auxiliar (formateo de textos y números) | 2026-10-23 | No visible | Localizada (lo cubre otro investigador) |

**Colecciones del centro de ayuda** (según R1-02, copia del 2026-05-13, con el número de artículos que muestra; las URL salen del índice de Wayback):

| Colección | Artículos | URL |
|---|---|---|
| Cursos - Lucid Bot | 1 | https://ayuda.lucidbot.co/es/collections/11210708-cursos-lucid-bot |
| Messenger | 14 | https://ayuda.lucidbot.co/es/collections/8173843-messenger |
| Inbox | 22 | https://ayuda.lucidbot.co/es/collections/8174741-inbox |
| Escenciales | 1 | https://ayuda.lucidbot.co/es/collections/8174743-escenciales |
| Whatsapp | 12 | https://ayuda.lucidbot.co/es/collections/8174808-whatsapp |
| Configuraciones | 2 | https://ayuda.lucidbot.co/es/collections/8175455-configuraciones |
| Instagram | 9 | https://ayuda.lucidbot.co/es/collections/8175456-instagram |
| Automatizaciones | 2 | https://ayuda.lucidbot.co/es/collections/8175457-automatizaciones |
| Integraciones *(otro investigador)* | 19 | https://ayuda.lucidbot.co/es/collections/8175458-integraciones |
| Herramientas | 19 | https://ayuda.lucidbot.co/es/collections/8175459-herramientas |
| Tips y trucos | 16 | https://ayuda.lucidbot.co/es/collections/8175460-tips-y-trucos |
| Flujos *(otro investigador)* | 33 | https://ayuda.lucidbot.co/es/collections/8175461-flujos |
| Analitica | 3 | https://ayuda.lucidbot.co/es/collections/8175462-analitica |
| Facebook | 4 | https://ayuda.lucidbot.co/es/collections/8204409-facebook |
| Avanzado | 11 | https://ayuda.lucidbot.co/es/collections/8175463-avanzado |
| Ayuda y errores | 3 | https://ayuda.lucidbot.co/es/collections/8537262-ayuda-y-errores |
| OpenAI *(otro investigador)* | 5 | https://ayuda.lucidbot.co/es/collections/9700311-openai |
| Onboarding/Primeros pasos | 1 | https://ayuda.lucidbot.co/es/collections/9709567-onboarding-primeros-pasos |
| Shopify | 1 | https://ayuda.lucidbot.co/es/collections/10135985-shopify |
| MasterShop | 8 | https://ayuda.lucidbot.co/es/collections/10330450-mastershop |
| Marca Blanca | 6 | https://ayuda.lucidbot.co/es/collections/10464272-marca-blanca |
| Dropi | 1 | https://ayuda.lucidbot.co/es/collections/10564382-dropi |
| Triidy | 1 | https://ayuda.lucidbot.co/es/collections/10986851-triidy |
| ElevenLabs | 1 | https://ayuda.lucidbot.co/es/collections/12159981-elevenlabs |
| Cursos - Complementarios *(otro investigador; contiene R1-05)* | 1 | https://ayuda.lucidbot.co/es/collections/11974329-cursos-complentarios |
| Rocketfy *(no aparece en la portada de 2026-05-13)* | ? | https://ayuda.lucidbot.co/es/collections/12158536-rocketfy |
| Cursos plantillas *(no aparece en la portada de 2026-05-13)* | ? | https://ayuda.lucidbot.co/es/collections/11974324-cursos-plantillas |

---

## 2. Síntesis por temas

### 2.1 Qué es LucidBot y qué canales cubre

- Se presenta como una plataforma de chatbots con IA para ventas, soporte y automatización 24/7. Cubre WhatsApp mediante la API oficial, Instagram, Messenger y Facebook, y dice ser Meta Business Partner [R1-01].
- **Casos de uso que anuncia:** ventas automáticas, atención al cliente, seguimiento postventa (envíos y pedidos), citas y recordatorios, y comercio electrónico (carritos abandonados, confirmación de pedidos, recomendación de productos). También ofrece marca blanca [R1-01].
- **Integraciones que cita:** Dropi, Effi, Mastershop, una app para Shopify, Google Sheets y Calendar, SMTP, Webhooks, Make, Zapier y Pabbly. Como modelos de IA nombra OpenAI, Claude, Gemini, xAI y DeepSeek [R1-01].
- **Precio:** desde 44 USD al mes con hasta 20.000 contactos, escalando por número de contactos. Según el sitio, todas las funciones están incluidas y los mensajes y miembros de equipo no tienen límite [R1-01].
- El panel de la aplicación está en `panel.lucidbot.co` [R1-01][R1-12].
- Los campos del sistema mencionan además Webchat, Viber, Google Business Messages y voz (llamadas grabadas) [R1-11]. El centro de ayuda tiene artículos sobre webchat y "Lucid Voice", según el índice de Wayback. Esos artículos no se leyeron.
- **Comunidad:** el grupo oficial de Skool es gratuito y privado, con unos 8,9 mil miembros y 10 administradores. Se describe como "cursos, actualizaciones y ayuda". El contenido interno exige unirse [R1-09].
- **Canal de YouTube:** sirve para tutoriales, casos de éxito y lanzamientos [R1-07]. Los títulos recientes (2026) mencionan productos o marcas relacionadas: "LucidSales", "Lucid Voice Renovado", "SúperBodega" e integraciones con Aveonline y Tienda Nube [R1-07]. Solo se leyeron los títulos, no el contenido.

### 2.2 Modelo de datos

**Contactos y campos del sistema**

LucidBot guarda automáticamente muchos datos del contacto y del bot como "campos del sistema" en formato `{{campo}}`. No todos aparecen en el constructor, pero funcionan igual si se escriben [R1-11]. Por grupos:

- **Identidad:** `first_name`, `last_name`, `full_name`, `email`, `phone`, `gender`, `locale`, `timezone`, `profile_pic`.
- **Ubicación:** `user_country`, `user_state`, `user_city`.
- **Identificadores:**
  - `user_id`: ID del usuario en LucidBot.
  - `user_code`, `user_hash`.
  - `user_external_id`: Viber o Google Business Messages.
  - `user_channel`: canal principal.
  - `user_source`: fuente de adquisición.
- **Actividad:** `subscribed_date`, `last_interaction`, `last_seen`, `last_input`, `last_input_type`, `last_btt_title`, `last_ref`, `last_ad`.
- **Equipo:**
  - `assigned_admin_name` y `assigned_admin_id`.
  - `admin_name`: quién envía el mensaje desde la bandeja de entrada.
  - `user_notes` y `last_user_note`.
- **Etiquetas del contacto:** `user_tags`.
- **Instagram:** `ig_user_name`, `ig_followers`, `ig_verified` y campos de seguimiento mutuo.

**Cuenta**

Los campos de cuenta son `account_id`, `account_name`, `account_image` y **`api_key`**, que es la clave API de la cuenta y queda disponible como variable [R1-11].

**Historial de conversación como variable**

- `chat_history`: últimos 50 mensajes.
- `chat_history_large`: últimos 200 mensajes.
- Las variantes `_details` añaden quién envió cada mensaje (bot o usuario).

El artículo las sugiere expresamente para auditoría o análisis de rendimiento del bot [R1-11].

**Estado del flujo y calidad**

- `last_step`: ID del último paso ejecutado.
- `current_step`: paso activo.
- `consecutive_failed_reply`: número de respuestas fallidas consecutivas del bot. Se propone para escalar a un humano [R1-11].

**Otros grupos de campos** [R1-11]

- Comentarios de Facebook e Instagram: `last_fb_comment`, `last_post_id`, `last_comment_id`, etc.
- Historias: `last_story_id`.
- Ubicación: `last_latitude` y `last_longitude`.
- Reservas: `booking_*`.
- Comercio electrónico: `cart_*`, `order_*`, `product_*`.
- Cuestionarios: `last_points`.
- Voz: `last_call_recorded`.

**Campos añadidos al artículo (lectura en vivo 2026-11-14; el artículo se actualizó el 2026-07-10, después de la copia archivada de 2025-06-12 que se había leído)** [R1-11]:

- Ubicación e idioma: `locale2` (idioma corto), `timezone_name` (zona, p. ej. America/New_York) y `current_user_time` (hora actual del usuario), además de `last_latitude` y `last_longitude`.
- Historial y actividad: `ai.queued.messages` (mensajes en cola de la IA), `last_ctwa` (último anuncio Click-to-WhatsApp), `last_order`, `last_ref`, `last_ad`.
- Sistema y canal: `inbox_link`, `fb_chat_link`, `webchat`, `me` (enlace para ver o eliminar los datos del usuario, GDPR) y `viber_bot_username`.
- Comentarios automáticos: `total_new_tagged`, `total_tagged`, `last_fb_comment`, `last_post_id`, `last_comment_id`.
- Reservas: `booking_date`, `booking_link`, `booking_id`, `booking_calendar`.
- Comercio: `cart_*` (11 campos, p. ej. `cart_checkout_link`, `cart_total`, `cart_products`), `order_*` (incluye `order_status`, `order_payment_method`, `order_coupon_*`, `order_date_utc`) y `order_shipping_*` (dirección, ciudad, estado, código postal, país), y `product_name`, `product_quantity`, `product_id`.
- Cuestionarios: `last_points`. Otros: `admin_name`.
- Sin cambio: `api_key` sigue listado como campo de cuenta. No se reproduce ningún valor. Las columnas «¿Cuándo te sirve?» del artículo son sugerencias de uso, no comportamiento comprobado.

Si un campo del sistema no aparece en una integración como Google Sheets, se puede copiar a un campo personalizado con la acción "Establecer campo personalizado" [R1-11].

**Campos personalizados**

Se crean en *Flujos > Campos Personalizados* y admiten los tipos Texto, Número, Fecha, Fecha y Hora, y Verdadero/Falso. Llevan una descripción opcional y se pueden agrupar en carpetas [R1-15].

**Etiquetas**

Se crean en *Flujos > Etiquetas* y también se pueden organizar en carpetas [R1-16].

**Conversaciones y bandeja de entrada**

- En la bandeja de entrada (*Inbox*) se puede pausar o reactivar el bot por conversación con el indicador "El bot está activo" [R1-19].
- También se pueden revisar las acciones que el bot ejecutó sobre un contacto [R1-17][R1-18].

**Cuentas y marca blanca**

- Cada cuenta de negocio tiene un ID de cuenta y un token de acceso propio [R1-21].
- Un revendedor de marca blanca puede operar sobre cualquier cuenta de negocio suya con una clave maestra (ver 2.3) [R1-21].
- Las fuentes leídas no explican la relación entre "bot", "página" y "cuenta". R1-21 usa "page token" como sinónimo aparente de token de cuenta.

### 2.3 API

- El artículo oficial de API no describe la API. Solo enlaza a dos Swagger [R1-03]:
  - La API de la plataforma: `https://panel.lucidbot.co/api/swagger/`.
  - Una "API de Herramientas" independiente de la plataforma, para tareas como formatear números o cambiar mayúsculas y minúsculas: `https://panel.lucidbot.co/api/swagger/tools`.
- **Autenticación:** según R1-21, las solicitudes llevan el token en la cabecera **`X-ACCESS-TOKEN`**.
  - Con un token de cuenta, se envía ese token.
  - Con la *Whitelabel Master API Key* (WMAK), se pone la WMAK en `X-ACCESS-TOKEN` y se añade el parámetro `account_id` a la URL. Según el artículo, la WMAK puede acceder a todos los endpoints a los que accede un "page token" [R1-21].
- **Dónde se obtiene el token:** *(actualizado el 2026-10-25)* según la ayuda, en *Ajustes > Integraciones > «Lucid Bot Token de acceso a la API» > Generar* (H-9816559, H-9722085; `cobertura-2026-10-25.md`). Documentado, no comprobado. Además, la clave API de la cuenta existe como campo del sistema `{{api_key}}` [R1-11].
- **URL base, límites de tasa, paginación y versionado:** no aparecen en las fuentes leídas. Corresponde verificarlo en Swagger, que cubre otro investigador.

### 2.4 Solicitudes externas y contenido dinámico

**Configuración**

En el constructor de flujos se usa *Acciones > Solicitud de API Externa*. Permite integrar el bot con cualquier sistema que tenga API [R1-04]. El artículo no detalla el formulario (métodos HTTP, cabeceras, cuerpo) en texto; podría estar en las capturas, que no se leyeron. El catálogo de errores sí indica que, si la solicitud falla, hay que revisar su *header* y su *body* [R1-13].

**Mapeo de la respuesta (Response Mapping)**

- Si la API devuelve JSON, cada valor se guarda en un campo personalizado mediante una ruta JSONPath, por ejemplo `rates.USD`, sin el prefijo `x` [R1-04].
- Hay claves especiales [R1-04]:
  - `http_status_code`: código HTTP.
  - `http_response_body`: cuerpo completo.
  - `http_download_EXTENSION` (por ejemplo `http_download_mp3`): para descargar archivos.
- Guardar el código de estado permite ramificar el flujo con condiciones [R1-04].

**Contenido dinámico**

- El servidor propio devuelve mensajes listos para mostrar en un formato único. LucidBot los convierte en tiempo real para cualquier canal [R1-04].
- Solo se puede usar si el usuario es dueño de la API. Si no lo es, hay que usar el mapeo de respuesta [R1-04].
- **Mensajes:**
  - El formato base es el de los bots de Messenger: texto, varios mensajes, botones, respuestas rápidas, medios por `media_type` + URL, tarjetas y galerías.
  - Para mensajes exclusivos de WhatsApp (listas, contactos, ubicaciones, catálogo) se usa la estructura de la documentación de WhatsApp, y LucidBot completa el campo `To` [R1-04].
- **Límites documentados** [R1-04]:
  - Hasta 3 botones por texto o tarjeta.
  - Título de botón de hasta 20 caracteres.
  - Hasta 11 respuestas rápidas.
  - Título y subtítulo de tarjeta de hasta 80 caracteres.
  - Hasta 10 tarjetas por galería.
- **Acciones opcionales en la respuesta** [R1-04]:
  - Agregar o quitar etiquetas.
  - Establecer o borrar campos personalizados. "Establecer" también cambia campos del sistema como teléfono, correo y nombres.
  - Enviar un flujo por su ID numérico, que se obtiene en *Obtener enlace*.
  - Transferir la conversación a un humano o al bot.
  - Las acciones se pueden combinar sin límite. También sirven como *payload* de botones o respuestas rápidas si se serializan como cadena JSON.
- **Cabecera:** LucidBot envía `X-USER-ID` en cada solicitud [R1-04]. El artículo no dice qué valor lleva, aunque presumiblemente es el ID del contacto. Tampoco menciona firma ni secreto para validar el origen.
- **Tiempo de espera, reintentos y tamaño máximo de respuesta:** no se documentan en R1-04.

### 2.5 CRM

- El curso del CRM tiene tres módulos en video [R1-05]:
  1. Recorrido inicial y creación de *pipelines* y oportunidades.
  2. Integración del CRM con los flujos.
  3. Uso de disparadores para automatizar acciones en el CRM.
- **Descripciones de los videos:** el CRM permite automatizar el movimiento de contactos y el seguimiento de oportunidades [R1-24]. Entre los eventos que activan automatizaciones del CRM, la descripción del módulo 3 cita la creación de un contacto, el cambio de etapa en un pipeline y la apertura de un correo [R1-25].
- **Lo que no se pudo leer:** el detalle de etapas, campos de oportunidad, permisos y reportes está solo en los videos, cuyo contenido no se obtuvo. Los términos "embudo" y "negocio" no aparecen en el texto; se usan "pipeline" y "oportunidad".
- El sitio principal no menciona el CRM [R1-01].

### 2.6 Disparadores y acciones (reglas por evento)

- Se configuran en *Menú > Herramientas > Disparadores y Acciones > Agregar regla*. Cada regla tiene disparadores y acciones, un estado (activa o inactiva) y una frecuencia: "Una vez por usuario" o "Cualquier número de veces" [R1-14].
- **Disparadores listados ("más de 20")** [R1-14]:
  - Etiquetas: aplicada o eliminada.
  - Secuencias: suscripción y baja.
  - Cambio de valor de un campo personalizado.
  - Comercio electrónico: carrito abandonado, pedido nuevo, concluido o cancelado, producto o categoría añadido al carrito, producto eliminado.
  - Correo: entregado, abierto, con clic, baja, rebote.
  - Chat en vivo habilitado o deshabilitado.
  - Referidos.
  - Nuevo suscriptor.
  - Baja del bot.
- El artículo no lista las acciones disponibles [R1-14].

### 2.7 Webhooks y eventos salientes

- El sitio principal lista "Webhooks" y "llamadas a API externas" entre las integraciones [R1-01].
- **No se halló descripción de webhooks salientes** en las fuentes leídas: ni catálogo de eventos, ni formato de carga, ni firma, ni reintentos.
- Lo más parecido es combinar *Disparadores y Acciones* [R1-14] con *Solicitud de API Externa* [R1-04]. Esto es una inferencia y hay que comprobarla.
- Los artículos de Make, Zapier e Integraciones pertenecen a la colección del otro investigador.

### 2.8 Monitoreo, errores y analítica (lo más útil para BotOps)

**Registro de errores**

- Está en *Flujos > Registro de errores*. Muestra el tipo, la descripción y la fecha de cada error [R1-12].
- Según R1-13, también muestra el canal y el contacto afectado.

**Catálogo de errores** [R1-13], con causa y solución:

- **WhatsApp:**
  - Destinatario que no puede recibir mensajes.
  - Token de sesión expirado: se resuelve con *Ajustes > Canales > WhatsApp > Reconectar*.
  - Botón de más de 20 caracteres (#131009).
  - Parámetro de plantilla faltante (#131008, 1008).
  - Problema con el método de pago en Meta.
  - Mensaje fuera de la ventana de 24 h (470).
  - Formato de cabecera de plantilla (2012).
  - Medio no descargable (131053).
  - Catálogo inválido.
- **Messenger e Instagram:**
  - Token no autorizado.
  - Mensaje vacío (#100).
  - Fuera de la ventana (#10).
  - Usuario no disponible (#551).
  - Permisos (#200).
  - Falta permiso OTN.
- **OpenAI:** cuota agotada o límite de tasa.
- **Solicitud externa:** "External Request - Fail to execute the request".
- **SMTP y SendGrid:** autenticación y destinatario sin correo.
- **Google Sheets:** `invalid_grant`, que se resuelve reconectando la integración.

**Trazabilidad por contacto**

En la bandeja de entrada se pueden ver las acciones que el bot ejecutó sobre cada contacto, con su detalle [R1-17][R1-18].

**Analítica**

- Permite rangos de fecha personalizados [R1-20].
- Métricas visibles: cantidad de contactos, contactos nuevos frente al periodo anterior, mensajes enviados por el bot y por humanos, contactos por canal y por país [R1-20].

**Variables útiles para alertas**

`consecutive_failed_reply`, `last_step` y `current_step`, y `chat_history_details(_large)` [R1-11].

### 2.9 IA y asistentes

- El sitio cita modelos de OpenAI, Claude, Gemini, xAI y DeepSeek [R1-01].
- El catálogo de errores indica que la integración con OpenAI usa **la cuenta y el saldo de OpenAI del propio cliente**: los errores de cuota y de límite de tasa se resuelven recargando créditos en OpenAI [R1-13].
- La comunidad de Skool menciona "IA múltiple" [R1-09].
- El detalle está en la colección OpenAI, que cubre otro investigador.

---

## 3. Contradicciones, contenido posiblemente desactualizado y dudas

1. **Centro de ayuda caído.** El 2026-10-23 `ayuda.lucidbot.co` respondía con error TLS y Cloudflare 1001. Todo lo citado del centro de ayuda viene de copias de Wayback fechadas entre 2025-05 y 2026-05. Puede haber cambios posteriores.
2. **Enlace de YouTube roto.** El sitio principal enlaza a `@LucidBot-qg3gd`, que da 404. Los videos que incrusta la ayuda pertenecen al canal `@lucidbotco` (ID `UCIe0ofoZwsTYFSmCFQeWFdw`) [R1-01][R1-06][R1-07]. Probablemente el identificador del canal cambió.
3. **Artículo de API sin contenido propio.** Solo remite a Swagger, sin explicar autenticación, URL base ni límites [R1-03]. La cabecera `X-ACCESS-TOKEN` solo se documenta en el artículo de marca blanca [R1-21].
4. **"Page token" frente a "token de cuenta".** Hay ambigüedad terminológica [R1-21]: no queda claro si existe un token por canal o página o uno por cuenta.
5. **`{{api_key}}` como variable de flujo** [R1-11]. La clave de la API puede insertarse en mensajes o en solicitudes externas. Si se usa mal, existe riesgo de exposición; hay que auditar los flujos.
6. **`X-USER-ID` sin mecanismo de autenticidad.** No se documenta firma ni secreto en las solicitudes externas [R1-04]. Un servidor receptor no tendría, según la documentación, forma de verificar que la llamada viene de LucidBot.
7. **Sin tiempos de espera ni reintentos documentados** para las solicitudes externas [R1-04][R1-13].
8. **Contenido dinámico basado en el formato de Messenger.** Se dice compatible con todos los canales [R1-04], pero también que la URL en botones no se admite en flujos regulares de WhatsApp, salvo en plantillas [R1-13]. Hay que verificar qué elementos se degradan en WhatsApp.
9. **Ubicación de menús inconsistente.** "Disparadores y Acciones" aparece bajo *Herramientas* en un artículo de hace más de 2 años, orientado a Messenger [R1-14]. Etiquetas, campos y registro de errores aparecen bajo *Flujos* [R1-12][R1-15][R1-16]. La interfaz pudo cambiar.
10. **Referencias de OpenAI antiguas.** El catálogo de errores cita `gpt-3.5-turbo-1106` y los "Tier 0/1" de OpenAI [R1-13]; está desactualizado frente a la oferta multimodelo actual [R1-01].
11. **CRM ausente del sitio principal** [R1-01], pese a tener un curso en la ayuda [R1-05]. Su detalle solo existe en video. El curso es de marzo de 2025 [R1-23..25].
12. **Discrepancia en las colecciones.** Rocketfy y "Cursos plantillas" aparecen en el índice de Wayback pero no en la portada archivada de 2026-05-13. Pueden haberse retirado o fusionado.
13. **"Mensajes sin límites"** [R1-01] convive con las restricciones de Meta, como la ventana de 24 h y la calidad del número [R1-13]. No hay contradicción formal, pero el límite real lo pone Meta.
14. **Webhooks anunciados pero no documentados** en las fuentes leídas [R1-01].
15. **Videos y comunidad sin contenido real.** No se obtuvo la transcripción de ningún video: YouTube devolvió 404 en `timedtext` sin token de sesión. El contenido de Skool exige unirse.

---

## 4. Funciones a comprobar en la cuenta real

1. **Token de API:** dónde se genera o consulta en el panel, si hay uno por cuenta o por canal, si se puede rotar o revocar, y qué alcance tiene.
2. **Llamada mínima de solo lectura** a la API con la cabecera `X-ACCESS-TOKEN`. Confirmar la URL base, el formato de error, los límites de tasa (cabeceras de respuesta) y la paginación, cruzando con Swagger.
3. **Endpoints útiles para monitoreo:** si la API expone el registro de errores, la analítica, el historial de conversaciones o las acciones del bot por contacto. La ayuda solo documenta estas vistas en la interfaz.
4. **Exportación del registro de errores** (*Flujos > Registro de errores*): si se puede exportar o filtrar y cuánto tiempo se conserva.
5. **Solicitud de API externa:**
   - Métodos admitidos, cabeceras personalizadas y tiempo de espera real.
   - Comportamiento ante 4xx, 5xx y *timeout*: si queda en el registro de errores y si se reintenta.
   - Valor exacto de `X-USER-ID`.
   - Si se puede añadir un secreto compartido en la cabecera.
6. **Contenido dinámico en WhatsApp:** qué elementos se renderizan (botones, galerías, listas) y cuáles fallan.
7. **Webhooks salientes:** si existen como función nativa, qué eventos cubren, si llevan firma y si se reintentan. Si no existen, validar el patrón *Disparador > Solicitud externa*.
8. **Disparadores y Acciones:** la lista actual de disparadores y acciones, incluidos los del CRM (contacto creado, cambio de etapa). Verificar también la ubicación del menú.
9. **CRM:** estructura de pipelines, etapas y oportunidades; campos de oportunidad; si hay API para el CRM; permisos por rol; reportes.
10. **Variables para alertas:** probar `{{consecutive_failed_reply}}`, `{{last_step}}`, `{{current_step}}` y `{{chat_history_details}}` en un flujo de prueba de escalado o alerta.
11. **Analítica:** métricas disponibles, granularidad, exportación y si hay métricas por flujo. La ayuda tiene un artículo sobre analíticas de flujos que no se leyó.
12. **Pausa del bot por conversación** ("El bot está activo"): si queda en el historial de acciones y quién la ejecutó.
13. **Auditoría de seguridad:** buscar en los flujos los usos de `{{api_key}}` y de solicitudes externas que envíen datos personales a terceros.
14. **Integración de IA:** si usa la clave del cliente o una clave de la plataforma, qué modelos están disponibles y dónde se registran sus errores.
15. **Estado del centro de ayuda:** reintentar `ayuda.lucidbot.co` y contrastar los artículos con las copias de Wayback.
