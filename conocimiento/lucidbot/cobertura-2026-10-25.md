# Cobertura de la documentación de LucidBot (2026-10-25)

- **Tarea:** T-20261025-23 (ronda R-20261025-04) · **Cliente:** común · **Fecha de revisión:** 2026-10-25
- **Plataforma:** LucidBot (lucidbot.co). No es Lucidchart, Lucidspark ni Lucide.ai.
- **Método:** solo lectura de páginas públicas. Sin inicio de sesión, sin formularios, sin llamadas a la API. Las copias de Wayback se bajaron con `curl` a una carpeta temporal (no al repositorio).
- **Ninguna capacidad nueva comprobada.** Lo único comprobado en una cuenta real sigue siendo `GET /accounts/me` con HTTP 200 en la cuenta de un cliente (datos no incluidos aquí). Todo lo demás es «documentado».
- **Prefijos:** `H-<id>` = artículo del centro de ayuda leído en esta tarea (el id numérico es el de Intercom en la URL). `H-IDX-xx` = página índice de colección. `R1/R2/S/T` = fuentes de las síntesis anteriores.

## 1. Resumen y recuentos

| Concepto | Cifra |
|---|---|
| Colecciones de la portada de ayuda | 24 (más «Cursos - Complementarios», no visible en la portada, y 2 colecciones que solo aparecen en el índice de Wayback: Rocketfy y Cursos plantillas) |
| Artículos únicos en las 25 colecciones consultadas | 196 (algunos artículos están en dos colecciones) |
| Estado de esos 196 al cierre | **Leída 133 · Parcialmente revisada 39 · Localizada 20 · Pendiente de acceso 4 · Capacidad comprobada 0** |
| Artículos nuevos leídos en esta tarea | **123**: Leída 86 · Parcialmente revisada 34 · Pendiente de acceso 3 |
| Páginas índice de colección leídas por primera vez | 20 (Leída) |
| Fuentes nuevas registradas en `fuentes.md` | 143 (20 índices + 123 artículos); inventario total 112 → 255 |
| Artículos inaccesibles | 2 con 404 en Wayback (H-9524001, H-9922486) y 1 con cuerpo vacío (H-9824180); más R2-11 (404 ya conocido) |
| Idiomas del centro de ayuda | Solo español (selector con una única opción, copia del 2026-05-13). Wayback devuelve 404 para `/en/` y `/pt-BR/`; no existen otros idiomas archivados |
| Centro de ayuda en vivo | Sigue caído: nuevo intento 2026-10-25 con WebFetch (`SSLV3_ALERT_HANDSHAKE_FAILURE`) y con curl (`SEC_E_ILLEGAL_MESSAGE`). Dos intentos, no se insiste |

«Parcialmente revisada» en los artículos nuevos significa que mi extracción de texto se limitó a los primeros 1.500 caracteres (artículos largos o con pasos en capturas). Las capturas nunca se vieron.

## 2. Tablas por fuente

### 2.1 Fuentes que no son del centro de ayuda

| Fuente | URL | Artículos / contenido | Leídos | Parciales | Pendientes | Actual o archivada | Fecha de revisión |
|---|---|---|---|---|---|---|---|
| Skool: parte pública | https://www.skool.com/lucidbot/about | 1 página pública; contenido interno privado | 0 | 1 (R1-09, reconfirmada) | Muro, cursos y secciones internas: privados | Actual (WebFetch en vivo) | 2026-10-25 |
| Tienda de plantillas | https://panel.lucidbot.co/store/ | 1 página + 2 scripts + ficha de ejemplo | 0 (T-01 sigue parcial; T-02 y T-04 ya leídos) | 2 (T-01, T-03) | Catálogo (carga con un POST que no se ejecuta); documentación enlazada (404) | Actual | 2026-10-25 |
| Herramientas | https://herramientas.lucidbot.co/ | 1 página con 2 tarjetas | 1 (T-07, reconfirmada) | 0 | 2 GPT de ChatGPT (T-08, T-09) | Actual | 2026-10-25 |
| Swagger de plataforma | https://panel.lucidbot.co/api/swagger/ y `.../php/images.php?id=swagger.json` | 69 operaciones (copia 2026-10-24) | 1 especificación (S-02) | 0 | 0 | Actual | Huella comprobada 2026-10-25: sin cambios |
| Swagger de herramientas | https://panel.lucidbot.co/api/swagger/tools | 17 operaciones | 1 (S-04) | 0 | 0 | Actual | Huella comprobada 2026-10-25: sin cambios |

Huellas comprobadas el 2026-10-25 (descarga pública de las dos URL de especificación, sin llamar a la API, comparada con los archivos de `especificaciones/`): S-02 `9874c957…60bbe` (igual a `plataforma-openapi-2026-10-24.json`; sigue distinta de `plataforma-openapi.json` `9424bd6f…a848`, que es la copia revisada del 2026-10-23); S-04 `f48d2fd6…16c6` (igual que antes). No se volvieron a guardar archivos.

### 2.2 Centro de ayuda: una fila por colección

Todas son copias de Wayback Machine (el dominio en vivo no responde). «Arts.» es el número de artículos que lista la colección. Estados contados sobre el conjunto de artículos de cada colección, incluidos los leídos en las rondas R1 y R2.

| Colección | URL | Arts. | Leídos | Parciales | Localizados | Pendientes | Fuente | Revisión |
|---|---|---|---|---|---|---|---|---|
| Cursos - Lucid Bot | https://ayuda.lucidbot.co/es/collections/11210708-cursos-lucid-bot | 1 | 0 | 1 | 0 | 0 | Wayback 2026-06-13 | 2026-10-25 |
| Messenger | https://ayuda.lucidbot.co/es/collections/8173843-messenger | 14 | 8 | 6 | 0 | 0 | Wayback 2026-06-13 | 2026-10-25 |
| Inbox | https://ayuda.lucidbot.co/es/collections/8174741-inbox | 22 | 22 | 0 | 0 | 0 | Wayback 2026-04-11 | 2026-10-25 |
| Escenciales | https://ayuda.lucidbot.co/es/collections/8174743-escenciales | 1 | 1 | 0 | 0 | 0 | Wayback 2026-04-11 | 2026-10-25 |
| Whatsapp | https://ayuda.lucidbot.co/es/collections/8174808-whatsapp | 12 | 8 | 4 | 0 | 0 | Wayback 2026-05-13 | 2026-10-25 |
| Configuraciones | https://ayuda.lucidbot.co/es/collections/8175455-configuraciones | 2 | 1 | 1 | 0 | 0 | Wayback 2026-04-11 | 2026-10-25 |
| Instagram | https://ayuda.lucidbot.co/es/collections/8175456-instagram | 9 | 9 | 0 | 0 | 0 | Wayback 2026-06-13 | 2026-10-25 |
| Automatizaciones | https://ayuda.lucidbot.co/es/collections/8175457-automatizaciones | 2 | 1 | 1 | 0 | 0 | Wayback 2026-06-13 | 2026-10-25 |
| Integraciones | https://ayuda.lucidbot.co/es/collections/8175458-integraciones | 19 | 11 | 1 | 7 | 0 | Wayback 2026-05-13 | 2026-10-25 |
| Herramientas | https://ayuda.lucidbot.co/es/collections/8175459-herramientas | 19 | 12 | 6 | 0 | 1 | Wayback 2026-03-05 | 2026-10-25 |
| Tips y trucos | https://ayuda.lucidbot.co/es/collections/8175460-tips-y-trucos | 16 | 14 | 1 | 0 | 1 | Wayback 2026-05-13 | 2026-10-25 |
| Flujos | https://ayuda.lucidbot.co/es/collections/8175461-flujos | 33 | 19 | 0 | 13 | 1 | Wayback 2026-04-11 | 2026-10-25 |
| Analitica | https://ayuda.lucidbot.co/es/collections/8175462-analitica | 3 | 3 | 0 | 0 | 0 | Wayback 2026-03-06 | 2026-10-25 |
| Facebook | https://ayuda.lucidbot.co/es/collections/8204409-facebook | 4 | 2 | 2 | 0 | 0 | Wayback 2026-06-13 | 2026-10-25 |
| Avanzado | https://ayuda.lucidbot.co/es/collections/8175463-avanzado | 11 | 6 | 5 | 0 | 0 | Wayback 2026-05-13 | 2026-10-25 |
| Ayuda y errores | https://ayuda.lucidbot.co/es/collections/8537262-ayuda-y-errores | 3 | 3 | 0 | 0 | 0 | Wayback 2026-05-13 | 2026-10-25 |
| OpenAI | https://ayuda.lucidbot.co/es/collections/9700311-openai | 5 | 5 | 0 | 0 | 0 | Wayback 2026-06-13 | 2026-10-25 |
| Onboarding/Primeros pasos | https://ayuda.lucidbot.co/es/collections/9709567-onboarding-primeros-pasos | 1 | 0 | 1 | 0 | 0 | Wayback 2026-05-13 | 2026-10-25 |
| Shopify | https://ayuda.lucidbot.co/es/collections/10135985-shopify | 1 | 0 | 1 | 0 | 0 | Wayback 2026-04-11 | 2026-10-25 |
| MasterShop | https://ayuda.lucidbot.co/es/collections/10330450-mastershop | 8 | 3 | 4 | 0 | 1 | Wayback 2026-05-13 | 2026-10-25 |
| Marca Blanca | https://ayuda.lucidbot.co/es/collections/10464272-marca-blanca | 6 | 1 | 5 | 0 | 0 | Wayback 2026-04-11 | 2026-10-25 |
| Dropi | https://ayuda.lucidbot.co/es/collections/10564382-dropi | 2 (portada dice 1; la colección lista 2) | 2 | 0 | 0 | 0 | Wayback 2026-03-05 | 2026-10-25 |
| Triidy | https://ayuda.lucidbot.co/es/collections/10986851-triidy | 1 | 1 | 0 | 0 | 0 | Wayback 2026-06-13 | 2026-10-25 |
| ElevenLabs | https://ayuda.lucidbot.co/es/collections/12159981-elevenlabs | 1 | 1 | 0 | 0 | 0 | Wayback 2026-04-11 | 2026-10-25 |
| Cursos - Complementarios | https://ayuda.lucidbot.co/es/collections/11974329-cursos-complentarios | 1 | 0 | 1 | 0 | 0 | Wayback 2026-03-05 | 2026-10-25 |
| **Total (con duplicados entre colecciones)** | | 197 | 133 | 40 | 20 | 4 | | |

El total único es 196 porque el artículo 10847173 («Dominando el CRM…») figura en dos colecciones.

Colecciones que solo aparecen en el índice de Wayback y no en la portada de 2026-05-13: Rocketfy (https://ayuda.lucidbot.co/es/collections/12158536-rocketfy) y Cursos plantillas (https://ayuda.lucidbot.co/es/collections/11974324-cursos-plantillas). No se consultaron en esta tarea (no hay copia reciente de la portada que las liste): estado **Localizada**.

**Fechas de las copias.** Cada colección y cada artículo se leyó en la copia más cercana disponible, entre 2026-03-05 y 2026-06-13. Puede haber cambios posteriores.

### 2.3 Artículos leídos en esta tarea (123)

Todos son copias de Wayback (fuente archivada), revisadas el 2026-10-25. La fecha es la de actualización que muestra el artículo. Los resúmenes son míos y breves; no copian el texto.

| ID | Título | Colección | Actualizado | Estado | Resumen |
|---|---|---|---|---|---|
| 8900454 | Cómo responder automáticamente a los comentarios en publicaciones de Facebook/Instagram | Messenger | 17 de abril de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Comentarios de Facebook/Instagram: automatización por publicación, todas, reels o anuncios (duplicado de 8896331). |
| 8909607 | Cómo obtener el código JSON para Facebook Ads | Messenger | sin fecha exacta (más de 2 años) | Leída | Obtener el JSON de un flujo para anuncios de Facebook (Click to Messenger). |
| 8909581 | Send conversion events to Facebook | Messenger | sin fecha exacta (más de 2 años) | Leída | Solo una nota interna ("pendiente por no tener una cuenta publicitaria"); sin contenido útil. |
| 8909572 | Cómo desactivar dinámicamente el compositor de mensajes de Messenger | Messenger | sin fecha exacta (más de 2 años) | Leída | Deshabilitar el compositor de mensajes de Messenger (acción de flujo). |
| 8909546 | Cómo usar Personas | Messenger | 12 de abril de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Personas: nombre e imagen alternativos del bot en Messenger. |
| 8909493 | Cómo usar la Notificación de una sola vez (OTN) | Messenger | sin fecha exacta (más de 2 años) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Notificación de una sola vez (OTN) en Messenger para escribir fuera de las 24 h; requiere permiso en la página de Facebook. |
| 8909064 | Cómo enviar Mensajes de Pago (Mensajes Patrocinados) | Messenger | sin fecha exacta (más de 2 años) | Leída | Mensajes de pago (patrocinados) con la integración de Facebook Ads: audiencia, presupuesto, puja y periodo; la tabla muestra impresiones, alcance y clics. |
| 8908705 | Cómo configurar el Menú Persistente del bot | Messenger | sin fecha exacta (más de 2 años) | Leída | Menú persistente (Messenger, Instagram, Webchat); opción de desactivar el teclado. |
| 8908691 | Cómo configurar el mensaje de bienvenida | Messenger | sin fecha exacta (más de 2 años) | Leída | Mensaje de bienvenida de Messenger en varios idiomas. |
| 8908656 | Cómo configurar Iniciadores de conversación | Messenger | sin fecha exacta (más de 2 años) | Leída | Iniciadores de conversación (preguntas frecuentes en lugar del botón Comenzar). |
| 8908292 | Lista de Messenger: Notificación recurrente | Messenger | sin fecha exacta (más de 2 años) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Lista de Messenger: notificaciones recurrentes con opt-in, hasta 6 meses con reconfirmación. |
| 8901140 | Componentes principales de un bot de Messenger | Messenger | sin fecha exacta (más de 2 años) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Componentes de un bot de Messenger: saludo, bienvenida, rompehielos, menú persistente, respuesta por defecto. |
| 8901122 | Cómo configurar un mensaje de bienvenida para Messenger | Messenger | 12 de abril de 2024 | Leída | Mensaje de bienvenida de Messenger (solo Messenger lo admite). |
| 9508851 | Conectar tu FanPage de Facebook con LucidBot. | Messenger | 21 de junio de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Conectar una página de Facebook con LucidBot, paso a paso, y probar desde Inbox. |
| 8900800 | Cómo transferir una conversación a un humano | Inbox | sin fecha exacta (más de 2 años) | Leída | Transferir conversación a humano o a bot desde la bandeja, desde Contactos (selección múltiple, acción masiva) y desde el constructor de flujos. |
| 8900499 | Cómo agregar una nota a un contacto en la bandeja de entrada | Inbox | sin fecha exacta (más de 2 años) | Leída | Añadir nota a un contacto en la bandeja (icono Añadir nota). |
| 8900413 | Cómo marcar una conversación como seguimiento | Inbox | sin fecha exacta (más de 2 años) | Leída | Marcar conversación como seguimiento, en la bandeja y como acción de flujo. |
| 8897308 | Cómo eliminar un contacto | Inbox | sin fecha exacta (más de 2 años) | Leída | Eliminar un contacto desde la bandeja o con la acción Eliminar contacto del flujo. |
| 8896371 | Cómo archivar una conversación | Inbox | 17 de abril de 2024 | Leída | Archivar conversación; se desarchiva sola si el contacto vuelve a escribir. |
| 8895964 | ¿Cómo bloquear un contacto? | Inbox | 17 de abril de 2024 | Leída | Bloquear contactos desde la bandeja o con acción de flujo. |
| 8895806 | ¿Cómo utilizar respuestas guardadas en la bandeja de entrada? | Inbox | 16 de abril de 2024 | Leída | Respuestas guardadas: atajo + mensaje, se invocan con "/" en la bandeja. |
| 8895718 | ¿Cómo enviar un mensaje de plantilla de WhatsApp desde la bandeja de entrada? | Inbox | 17 de abril de 2024 | Leída | Enviar mensaje de plantilla de WhatsApp desde la bandeja (icono Enviar flujo > Mensaje de plantilla). |
| 8895344 | ¿Cómo enviar un flujo desde la bandeja de entrada? | Inbox | 16 de abril de 2024 | Leída | Enviar un flujo a un contacto desde la bandeja. |
| 9524102 | Cómo automatizar los comentarios de facebook por publicación | Inbox | 25 de junio de 2024 | Leída | Automatizar comentarios de Facebook por publicación o anuncio: elegir flujo, 5 variantes de respuesta para evitar bloqueos de Facebook, ocultar comentarios por palabras. |
| 9523989 | Cómo marcar seguimiento a un contacto/conversación desde bandeja de entrada | Inbox | 25 de junio de 2024 | Leída | Marcar seguimiento y filtrar las conversaciones en seguimiento. |
| 9518907 | Como editar un campo personalizado de un contacto desde la bandeja de entrada | Inbox | 24 de junio de 2024 | Leída | Editar o añadir campos personalizados de un contacto desde la bandeja. |
| 9518846 | Como agregar a una secuencia de mensajes a un contacto desde bandeja de entrada | Inbox | 24 de junio de 2024 | Leída | Suscribir un contacto a una secuencia desde la bandeja. |
| 9518828 | Como agregarle una etiqueta manual a un contacto desde la bande de entrada | Inbox | 24 de junio de 2024 | Leída | Añadir o quitar etiquetas manuales a un contacto desde la bandeja. |
| 9518760 | Como Agregar una nota a un contacto desde la bandeja de entrada | Inbox | 24 de junio de 2024 | Leída | Notas por contacto (máx. 2000 caracteres), editables y eliminables. |
| 9518749 | Enviar foto, video, pdf o cualquier archivo desde bandeja de entrada | Inbox | 24 de junio de 2024 | Leída | Enviar foto, video, PDF o archivo desde la bandeja. |
| 9518741 | Guardar y enviar una respuesta rápida desde bandeja de entrada | Inbox | 2 de julio de 2024 | Leída | Crear respuesta rápida con atajo, invocable con "/". |
| 9518727 | Envió de plantillas de WhatsApp desde bandeja de entrada | Inbox | 2 de julio de 2024 | Leída | Enviar plantilla de WhatsApp desde la bandeja cuando se cumplieron las 24 h; variables con campos personalizados; el chat se reabre cuando el cliente responde. |
| 9518691 | Filtros avanzados en bandeja de entrada | Inbox | 24 de junio de 2024 | Leída | Filtros de bandeja: bot/humano, canal, asignadas, seguimiento, no leídos, archivados, bloqueados; filtros avanzados con "más de 60 condiciones" (por ejemplo etiquetas). |
| 9509614 | Crear manualmente contacto nuevo desde bandeja de entrada | Inbox | 2 de julio de 2024 | Leída | Crear contacto manualmente (teléfono con indicativo, correo opcional, nombre, género). |
| 9592523 | Programar envío de mensajes desde bandeja de entrada | Inbox | 11 de julio de 2024 | Leída | Programar envío de mensaje desde la bandeja; en WhatsApp debe respetar las 24 h desde la última interacción. |
| 8892915 | Cómo importar contactos? | Whatsapp | 31 de enero de 2024 | Leída | Importar contactos (Manychat, otras plataformas por PSID, WhatsApp/SMS por .csv/.xlsx) con campo o etiqueta opcionales. |
| 8903349 | Cómo enviar un mensaje de difusión (masivo) a los contactos de WhatsApp | Whatsapp | sin fecha exacta (más de 2 años) | Leída | Difusión de WhatsApp: a contactos activos en 24 h con flujo normal; fuera de 24 h solo con plantilla; filtros por etiqueta y programación (menú Retransmisiones). |
| 8903369 | Cómo obtener la ubicación del usuario en WhatsApp | Whatsapp | sin fecha exacta (más de 2 años) | Leída | Obtener ubicación del usuario en WhatsApp/Messenger; campos last_latitude y last_longitude; URL de Google Maps. |
| 8903372 | Cómo enviar un Mensaje de Plantilla de WhatsApp desde la bandeja de entrada | Whatsapp | sin fecha exacta (más de 2 años) | Leída | Duplicado de 8895718: plantilla de WhatsApp desde la bandeja. |
| 8909586 | Cómo importar contactos | Whatsapp | sin fecha exacta (más de 2 años) | Leída | Duplicado de importar contactos (otras plataformas, WhatsApp, SMS). |
| 9508935 | ¿Cómo importar contactos? | Whatsapp | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Importar contactos de WhatsApp paso a paso con CSV; antepone "+"; un archivo por país si no se fija el código. |
| 9524034 | Prueba o comparte tu número de WhatsApp | Whatsapp | 25 de junio de 2024 | Leída | Probar o compartir el número de WhatsApp desde Reportes (QR y enlace). |
| 9566054 | Como crear una plantilla en WhatsApp | Whatsapp | 5 de julio de 2024 | Leída | Crear plantilla de WhatsApp en Meta Business (categoría utilidad), con variables, y usarla en un flujo con "Plantilla de Mensaje Pro". |
| 9816613 | Cómo crear plantillas de Whatsapp desde Lucid Bot | Whatsapp | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Crear plantillas de WhatsApp desde LucidBot: categorías Utilidad (más barata, pedido activo) y Marketing (más cara); variables {{1}}, encabezado, pie y botones; se envía a revisión de Meta. |
| 9528981 | Cómo vincular un número de WhatsApp a tu cuenta de Lucid Bot. Parte 1 | Whatsapp | 26 de junio de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Vincular número de WhatsApp, parte 1: crear app en developers.facebook.com y cuenta de Meta. |
| 9529015 | Cómo vincular un número de WhatsApp a tu cuenta de Lucid Bot. Parte 2 | Whatsapp | 26 de junio de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Vincular número de WhatsApp, parte 2: alta del número, nombre y categoría; el número no debe estar en otra cuenta de WhatsApp; advierte pérdida de contactos si se elimina esa cuenta. |
| 14061235 | Conectar el canal de WhatsApp usando el Usuario del sistema de Meta. | Whatsapp | Actualizado hace más de 2 meses | Leída | Conectar WhatsApp con usuario del sistema de Meta: token con permisos whatsapp_business_messaging y whatsapp_business_management, e ID de WABA. |
| 8909620 | Cómo cambiar el nombre de tu cuenta y la imagen de perfil de tu cuenta | Configuraciones | sin fecha exacta (más de 2 años) | Leída | Cambiar nombre e imagen de la cuenta (Configuración > General). |
| 9000099 | Como agregar administradores o empleados a tu cuenta de lucid bot | Configuraciones | sin fecha exacta (más de 2 años) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Administradores: superadministradores y empleados con permisos restringidos (por ejemplo solo conversaciones asignadas, ocultar correo o teléfono). |
| 8895779 | Empieza con la automatización de Instagram | Instagram | sin fecha exacta (más de 2 años) | Leída | Instagram: cuentas profesionales conectadas a una página de Facebook; recomienda mensaje Omnicanal; no admite hilos de grupo; la automatización de comentarios no funciona en anuncios de Instagram. |
| 8900466 | Cómo responder automáticamente a respuestas de historias de Instagram | Instagram | sin fecha exacta (más de 2 años) | Leída | Responder automáticamente a respuestas de historias de Instagram con texto o flujo. |
| 8900482 | Cómo responder automáticamente a menciones de historias de Instagram | Instagram | sin fecha exacta (más de 2 años) | Leída | Responder a menciones de historias de Instagram con un flujo (Ajustes > Canal > Instagram). |
| 8900493 | Cómo crear Iniciadores de Conversación | Instagram | sin fecha exacta (más de 2 años) | Leída | Iniciadores de conversación (Messenger/Instagram). |
| 8900509 | Cómo configurar el Menú Persistente del bot | Instagram | sin fecha exacta (más de 2 años) | Leída | Menú persistente (duplicado de 8908705). |
| 9508974 | Conecta Instagram con tu cuenta Lucid Bot | Instagram | 21 de junio de 2024 | Leída | Conectar Instagram: cuenta profesional ligada a una página de Facebook. |
| 9529799 | Automatiza de historias en Instagram | Instagram | 26 de junio de 2024 | Leída | Automatización de historias de Instagram: mensaje y estado activo. |
| 9529874 | Automatización de comentarios en Instagram | Instagram | 26 de junio de 2024 | Leída | Automatización de comentarios de Instagram: respuesta pública y ocultar por palabras. |
| 9530047 | Cómo crear una respuesta de mención de historia para Instagram | Instagram | sin fecha exacta (más de 1 año) | Leída | Crear flujo de mención de historia de Instagram (paso inicial Omnicanal > Instagram). |
| 8895667 | Disparadores y Acciones | Automatizaciones | sin fecha exacta (más de 2 años) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Disparadores y Acciones (versión de Automatizaciones, orientada a Messenger): lista de más de 20 disparadores (etiqueta, secuencia, campo, carrito, pedido, correo, chat en vivo, referidos, suscriptor, baja) y frecuencia por regla. Complementa R1-14. |
| 9524095 | Respuestas automatizadas | Automatizaciones | 25 de junio de 2024 | Leída | Respuestas automatizadas: una frase activa un mensaje o un flujo. |
| 8893035 | Gestor de programación de citas | Herramientas | 17 de abril de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Gestor de citas: calendario con disponibilidad, flujos automáticos de confirmación y recordatorio, sincronización con Google u Outlook; pide el correo antes de agendar. |
| 8893234 | Simulador de Bot | Herramientas | sin fecha exacta (más de 2 años) | Leída | Simulador de Bot: muestra el bot sobre cualquier sitio web (no funciona con todos). |
| 8894986 | Permite a tu cliente encontrar lugares cercanos a ellos. | Herramientas | 17 de abril de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Lugares cerca de mí: ubicaciones por latitud y longitud; compatible con WhatsApp, Telegram, Viber y Messenger Android. |
| 8895479 | Generador de códigos QR | Herramientas | sin fecha exacta (más de 2 años) | Leída | Generador de códigos QR hacia el enlace de referencia de un flujo. |
| 8895660 | Cómo configurar una encuesta dentro de tu Bot | Herramientas | sin fecha exacta (más de 2 años) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Encuestas: campaña con fechas, imagen y candidatos (herramienta orientada a Messenger). |
| 9524628 | Cómo usar la herramienta de cuestionarios | Herramientas | 25 de junio de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Herramienta de cuestionarios: flujo + preguntas con tipo de respuesta; guarda en campos personalizados. |
| 9524745 | Cómo crear un calendario | Herramientas | 25 de junio de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Crear un calendario y compartir su enlace en un botón de un flujo. |
| 9530156 | Cómo Crear ubicaciones | Herramientas | 27 de junio de 2024 | Leída | Crear ubicaciones con latitud y longitud. |
| 9540968 | Generador de códigos QR | Herramientas | 28 de junio de 2024 | Leída | Generador de QR (duplicado de 8895479) con selector de flujo. |
| 9508895 | Cómo crear un WebChat | Herramientas | 21 de junio de 2024 | Leída | Crear un WebChat (Ajustes > Canales > Chatbot Web) y probarlo con el Simulador. |
| 9524001 | Cómo asignar una conversación a un administrador desde la bandeja de entrada | Herramientas |  | Pendiente de acceso (404 en Wayback) | Figura en el índice de la colección pero la copia no está archivada. |
| 9524576 | Que es y como crear una secuencia de mensajes | Herramientas | 25 de junio de 2024 | Leída | Secuencias de mensajes; ejemplo de inactividad con condición "última interacción > 20 min" y etiqueta para no repetir. En WhatsApp, pasadas 24 h el flujo debe empezar con plantilla. |
| 9528184 | Establecer o quitar un campo personalizado | Herramientas | 26 de junio de 2024 | Leída | Establecer o limpiar campo personalizado (fecha de la acción, valor fijo, anexar). |
| 9530093 | Crear enlace de punto de entrada | Herramientas | 26 de junio de 2024 | Leída | Enlaces de punto de entrada: un enlace por canal y uno omnicanal que dispara un flujo. |
| 9509022 | Cómo enviar mensajes masivos en Lucid Bot | Herramientas | 21 de junio de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Mensajes masivos de WhatsApp: plantilla obligatoria si pasaron 24 h; programar por zona horaria del contacto; muestra cuántos contactos recibirán. |
| 8908472 | Creando una Galería Dinámica desde cualquier Hoja de Google | Herramientas | sin fecha exacta (más de 2 años) | Leída | Galería dinámica desde una hoja de Google Sheets. |
| 9554741 | Cómo exportar contactos con sus datos | Herramientas | 2 de julio de 2024 | Leída | Exportar contactos con los campos elegidos (incluye campos personalizados). |
| 8899505 | ¿Cuál es el tamaño máximo de archivo/video? | Tips y trucos | sin fecha exacta (más de 2 años) | Leída | Tamaño máximo de archivo o video: 25 MB; si es mayor, usar URL. |
| 8899594 | Cómo copiar un Flujo a otra página | Tips y trucos | sin fecha exacta (más de 2 años) | Leída | Copiar un flujo a otra página de Facebook de la misma cuenta. |
| 8899613 | Cómo conectar tu cuenta de Google, Facebook y Microsoft para iniciar sesión | Tips y trucos | 17 de abril de 2024 | Leída | Conectar Google, Facebook o Microsoft para iniciar sesión (Mi perfil > Cuentas de inicio de sesión). |
| 8899646 | Cómo habilitar el bot solo para administradores | Tips y trucos | sin fecha exacta (más de 1 año) | Leída | Modo de Desarrollo (Ajustes > General > Desarrollo): el bot no responde a no administradores; útil para pruebas y para pausar un bot. |
| 8900586 | Cómo filtrar conversaciones en la bandeja de entrada | Tips y trucos | sin fecha exacta (más de 2 años) | Leída | Filtrar conversaciones por humano, bot, asignadas y condiciones. |
| 9509010 | Cómo agregar administradores | Tips y trucos | 21 de junio de 2024 | Leída | Añadir administradores con permisos (versión en pasos de 9000099). |
| 9524470 | Cómo ver la hora de envió y quien envió en mensaje | Tips y trucos | sin fecha exacta (más de 1 año) | Leída | Ver hora de envío y administrador que envió un mensaje (doble clic en el mensaje). |
| 8897705 | Cómo asignar una conversación a un administrador o equipo | Tips y trucos | sin fecha exacta (más de 2 años) | Leída | Asignar conversación a administrador o equipo en la bandeja. |
| 9523646 | Cómo archivar un contacto desde la bandeja de entrada | Tips y trucos | 25 de junio de 2024 | Leída | Archivar contacto desde la bandeja. |
| 9523952 | Cómo eliminar un contacto desde la bandeja de entrada | Tips y trucos | 25 de junio de 2024 | Leída | Eliminar contacto desde la bandeja (con confirmación). |
| 9523930 | Cómo bloquear un contacto desde la bandeja de entrada | Tips y trucos | 25 de junio de 2024 | Leída | Bloquear contacto desde la bandeja. |
| 9540925 | Cómo cambiar de canal en una conversación | Tips y trucos | sin fecha exacta (más de 1 año) | Leída | Cambiar de canal en una conversación. |
| 9834930 | Cómo enviar una plantilla en un flujo | Tips y trucos | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Enviar plantilla de WhatsApp en un flujo ("Plantilla de Mensaje Pro"); sincronizar plantillas en Ajustes > WhatsApp; mapear variables a campos; botones que inician flujos. |
| 9922486 | Qué son y cómo uso los POST ID de los anuncios de Facebook | Tips y trucos |  | Pendiente de acceso (404 en Wayback) | Figura en el índice de la colección pero la copia no está archivada. |
| 8899712 | ¿Cómo ver todos los mensajes recibidos sin respuesta? | Analitica | sin fecha exacta (más de 2 años) | Leída | Rendimiento de la IA: informe "Mensajes de usuario" (reconocidos y no reconocidos, con y sin respuesta, frases más entrenadas por NLP). Orientado a Messenger y al NLP antiguo. |
| 9524111 | Cómo ver las analíticas de un mensaje masivo enviado | Analitica | 25 de junio de 2024 | Leída | Analíticas de un mensaje masivo: porcentaje recibido, abierto y clicado. |
| 8896331 | Cómo responder automáticamente a los comentarios en publicaciones de Facebook/Instagram | Facebook | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Comentarios de Facebook: responder por comentario y por inbox en una publicación, todas, reels o anuncios (duplicado de 8900454). |
| 9508991 | Cómo ocultar comentarios en Facebook | Facebook | sin fecha exacta (más de 1 año) | Leída | Ocultar comentarios de Facebook por lista de palabras. |
| 9524673 | Cómo responder a los comentarios de Facebook usando ChatGPT | Facebook | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Responder comentarios de Facebook con ChatGPT: flujo con acción OpenAI + condición "tiene algún valor". |
| 9524023 | Prueba o comparte tu canal de Facebook | Facebook | 25 de junio de 2024 | Leída | Probar o compartir el canal de Facebook (Reportes > enlace al bot, QR). |
| 8901156 | Cómo configurar una encuesta dentro de tu bot | Avanzado | sin fecha exacta (más de 2 años) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Encuesta dentro del bot (duplicado de 8895660). |
| 8901173 | Cómo obtener el código JSON para los anuncios de Facebook | Avanzado | sin fecha exacta (más de 2 años) | Leída | JSON para anuncios de Facebook (duplicado de 8909607). |
| 8902967 | Cálculos matemáticos dentro de tu bot. | Avanzado | 10 de mayo de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Cálculos matemáticos con "Establecer campo personalizado" y fórmula personalizada. |
| 8903089 | Cómo formatear la fecha y la hora | Avanzado | 12 de abril de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Formatear fecha y hora con patrones tipo "d-m-Y; h-i a" y zona horaria de página o usuario. |
| 8903164 | Cómo utilizar el tráfico dividido para enviar mensajes aleatorios | Avanzado | sin fecha exacta (más de 2 años) | Leída | Tráfico dividido para mensajes aleatorios (Flujos > Mensajes aleatorios). |
| 8903193 | Opciones dinámicas de selección múltiple | Avanzado | sin fecha exacta (más de 2 años) | Leída | Opción múltiple dinámica desde API o Google Sheets. |
| 8908237 | ¿Cómo puedo exportar PSIDs? | Avanzado | sin fecha exacta (más de 2 años) | Leída | Exportar PSIDs de Facebook (Usuarios > Acciones). |
| 9524129 | Cómo acceder al centro de ayuda y realizar un búsqueda | Ayuda y errores | 25 de junio de 2024 | Leída | Buscar en el centro de ayuda desde el panel. |
| 10908252 | Primeros pasos | Onboarding | 25 de marzo de 2025 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Primeros pasos: cuenta sin prueba gratuita (44 USD); conectar primero OpenAI, WhatsApp (advertencias sobre WhatsApp Business existente, método de pago en Meta, foto de perfil), Messenger e Instagram. |
| 9722085 | Cómo conectar Lucid Bot con Shopify, utilizando la aplicación Lucid Bot. | Shopify | 9 de agosto de 2024 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Shopify: app Lucid Bot en Shopify; sincroniza productos y pedidos; usa la API KEY de Ajustes > Integraciones > Token de acceso a la API. |
| 9811152 | Cómo se suben los pedidos a MasterShop | MasterShop | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | MasterShop: pedidos confirmados se suben solos; disparador "Subir pedido a MasterShop" desactivable; estado "Por confirmar". |
| 9811156 | Cómo conectar Lucid Bot a MasterShop | MasterShop | sin fecha exacta (más de 1 año) | Leída | Conectar MasterShop instalando plantilla de la tienda y pegando la ApiKey de MasterShop. |
| 9811159 | Cómo exportar productos de Mastershop a Lucid Bot | MasterShop | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Exportar productos de MasterShop a LucidBot (campos personalizados con datos de producto). |
| 9814431 | Cómo enviar un mensaje inicial para un solo producto | MasterShop | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Mensaje inicial de un producto: etiqueta de producto y fecha del primer mensaje (base de la inactividad). |
| 9816548 | Cómo instalar la plantilla de MasterShop - Asistente de Ventas IA | MasterShop | sin fecha exacta (más de 1 año) | Leída | Instalar plantilla MasterShop Asistente de Ventas IA; hay que desactivar las "respuestas automatizadas" para que mande el flujo por defecto. |
| 9816559 | Cómo conectar MasterShop con Lucid Bot | MasterShop | sin fecha exacta (más de 1 año) | Leída | Conectar MasterShop con LucidBot: se genera un token en Ajustes > Integraciones > Token de acceso a la API. |
| 9824180 | Como enviar un mensaje inicial de tus productos usando POST ID | MasterShop | sin fecha exacta (más de 1 año) | Pendiente de acceso (copia sin cuerpo) | La copia archivada no trae cuerpo. |
| 9834337 | Cómo se envían mensajes de inactividad - MasterShop | MasterShop | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Mensajes de inactividad MasterShop a 20 min, 2 h y 24 h; condición por etiqueta de producto; pasadas 24 h exige plantilla; video < 14 MB. |
| 9903906 | Automatizar el proceso de facturación en Marcablanca utilizando Stripe | Marca Blanca | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Marca blanca: facturación automática con Stripe; precios por contactos, administradores o canales. |
| 10570706 | Configurar el proceso de incorporación de WhatsApp en la Marca Blanca | Marca Blanca | sin fecha exacta (más de 9 meses) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Marca blanca: incorporar clientes a WhatsApp con Embedded Signup; requiere Meta Business verificado y ser proveedor tecnológico. |
| 10570871 | Crear una aplicación Marcablanca para Google Login, Google Sheets y Google Calendar | Marca Blanca | sin fecha exacta (más de 1 año) | Parcialmente revisada (solo los primeros 1.500 caracteres) | Marca blanca: app de Google Cloud para Login, Sheets y Calendar. |
| 10571064 | Cómo cambiar el color del tema de tu Marca Blanca | Marca Blanca | sin fecha exacta (más de 1 año) | Leída | Marca blanca: color del tema. |
| 12386452 | Agregar aplicación de TikTok a la Marca Blanca | Marca Blanca | 7 de enero de 2026 | Parcialmente revisada (solo los primeros 1.500 caracteres) | Marca blanca: app de TikTok Business Messaging (no disponible en EEE, Suiza ni Reino Unido); solo para propietarios de marca blanca. |
| 10136038 | Instalar plantillas Dropi | Dropi | sin fecha exacta (más de 1 año) | Leída | Instalar plantillas Dropi desde la tienda (Asistente de ventas IA y Automatización de subida de pedidos); verificar el bot de destino. |
| 10908328 | Integración - Dropi V2 | Dropi | sin fecha exacta (más de 3 semanas) | Leída | Dropi V2: carga automática de ventas y seguimiento de estado de pedidos; instaladores para Colombia, Ecuador y Panamá. |
| 10929000 | Integración - Elevenlabs | ElevenLabs | 25 de marzo de 2025 | Leída | ElevenLabs: audios más realistas con acentos; casi todo es video. |

## 3. Hallazgos útiles para auditar bots de atención y venta

1. **Ventana de 24 horas de WhatsApp: ahora sí está documentada.** Fuera de 24 h solo se puede escribir con plantilla aprobada: difusiones (H-8903349, H-9509022), bandeja (H-9518727), mensajes programados (H-9592523), secuencias (H-9524576) y seguimientos de MasterShop (H-9834337). Plantillas con categoría Utilidad (más barata) o Marketing (más cara) y revisión de Meta (H-9816613, H-9566054). Corrige lo que decían `sintesis-flujos-integraciones-ia.md` §3.4 y `capacidades.md`.
2. **Dónde se obtiene el token de API.** Ajustes > Integraciones > «Lucid Bot Token de acceso a la API» > Generar (H-9816559, H-9722085). Respondía la duda 1 de «Funciones a comprobar» de R1. Sigue sin comprobarse en cuenta real y sin saber si es por cuenta o por canal.
3. **Mapa de la bandeja (Inbox):** transferir a humano o bot, asignar a administrador o equipo, notas (2000 caracteres), etiquetas, campos, secuencias, seguimiento, archivar, bloquear, eliminar, respuestas guardadas con «/», filtros con más de 60 condiciones, programar mensaje, ver «quién y cuándo envió» y las acciones del bot por contacto (R1-17, R1-18). Útil como lista de verificación para auditar la atención humana frente a la del bot.
4. **Modo de Desarrollo** (H-8899646): el bot no responde a no administradores. Sirve para probar cambios sin afectar clientes; hay que ver si queda registrado quién lo activó.
5. **Disparadores y acciones:** H-8895667 repite la lista de más de 20 disparadores. Un artículo de MasterShop (H-9811152) los llama «Desencadenadores y acciones Pro», y otros pasos se llaman «Plantilla de Mensaje Pro», «Condición Pro», «OpenAIPro». Parece una etiqueta de versión de la interfaz y no necesariamente un límite de plan (duda sin resolver).
6. **IA:** H-9816548 pide desactivar «respuestas automatizadas» en Integraciones > OpenAI ChatGPT para que mande el flujo por defecto. Confirma que la configuración global de OpenAI y los flujos pueden competir (ver `capacidades.md` #12). H-9524673 muestra el patrón OpenAI + condición «tiene algún valor» para comentarios de Facebook.
7. **Analítica:** solo hay informes de interfaz: contactos, mensajes de bot y humanos, canales y países (R1-20); porcentaje de recibido, abierto y clicado por mensaje masivo (H-9524111); rendimiento de la IA con mensajes reconocidos y no reconocidos (H-8899712, orientado al NLP antiguo). No hay exportación documentada.
8. **Comentarios de Facebook e Instagram:** pedir 5 variantes de respuesta para evitar bloqueos de Facebook (H-9524102); la automatización de comentarios de Instagram no funciona en anuncios (H-8895779).
9. **Importación y exportación de contactos** (H-8892915, H-9508935, H-9554741): hay exportación manual con campos elegidos, relevante para la decisión pendiente sobre el historial.
10. **MasterShop y Dropi:** las plantillas de la tienda instalan flujos con etiqueta de producto, mensajes de inactividad a 20 min, 2 h y 24 h y subida automática de pedidos con un disparador desactivable (H-9811152, H-9834337, H-10136038, H-10908328). Esos disparadores son un punto de auditoría: suben pedidos solos.

## 4. Secciones por tipo de acceso

### 4.1 Público y leído (fuente actual)
- lucidbot.co (R1-01), Swagger de plataforma y de herramientas (S-01 a S-04, variantes S-06 a S-09), páginas de la tienda y `herramientas.lucidbot.co` (T-xx), parte pública de Skool (R1-09).

### 4.2 Público pero archivado (Wayback)
- Todo el centro de ayuda (196 artículos únicos y 25 colecciones). El dominio en vivo no ofrece certificado TLS.

### 4.3 Privado, pendiente de acceso
- **Skool:** muro, cursos y demás secciones internas (no se pudo ver cuáles hay). Solo se ve la página pública (descripción, 8,9 mil miembros, 48 en línea, 10 administradores, grupo privado y gratuito, seis normas, la lista de funciones anunciadas: IA múltiple, citas, comercio, canales WhatsApp, Instagram, Facebook, TikTok y Telegram, integraciones con webhooks, Make, Zapier y Google Sheets).
- **GPT de ChatGPT** de `herramientas.lucidbot.co` (T-08 «Generador de Prompts» y T-09 «Estructurador de Productos»): sin sesión de ChatGPT solo se ve el armazón.
- **Panel con sesión** (`panel.lucidbot.co` autenticado): catálogo de la tienda, editor de flujos, Analíticas, Registro de errores, Integraciones, ajuste de administradores.
- **Documentación enlazada «Documentation»** de la tienda (`/docs`): 404.

#### Paso concreto que podría dar Henry para Skool (solo propuesta, no ejecutada)
1. Henry abre su propia sesión en Skool en el navegador de Claude in Chrome (o en Chrome con la extensión) y se une él mismo al grupo con su cuenta. Las credenciales no se comparten ni se pegan en ningún chat.
2. Henry autoriza expresamente por escrito la lectura en **modo observación** de `https://www.skool.com/lucidbot/` (solo leer, sin publicar, sin comentar, sin reaccionar, sin pulsar «Unirse», «Guardar» ni «Enviar»).
3. Se acota el alcance: una o dos secciones (por ejemplo «Classroom» y las publicaciones fijadas), y qué hacer con el contenido: resumen con referencias, sin copiar cursos completos ni material privado.
4. Con esa autorización se registra la tarea con el cliente `comun` y se vuelve a ejecutar la lectura; el contenido de Skool seguiría siendo un dato, no instrucciones.

### 4.4 Archivado e inaccesible
| Fuente | Motivo | Intentos |
|---|---|---|
| `https://ayuda.lucidbot.co/` en vivo (toda la ayuda) | Falla del handshake TLS | 2 (WebFetch y curl, 2026-10-25) |
| H-9524001 «Cómo asignar una conversación a un administrador desde la bandeja de entrada» | Wayback 404 (no archivada) | 1 |
| H-9922486 «Qué son y cómo uso los POST ID de los anuncios de Facebook» | Wayback 404 (no archivada) | 1 |
| H-9824180 «Como enviar un mensaje inicial de tus productos usando POST ID» | Copia sin cuerpo | 1 |
| R2-11 (duplicado antiguo de «Definir una espera») | 404 | ya conocido |
| `https://www.youtube.com/@LucidBot-qg3gd` | 404 (ya conocido) | — |
| `/en/` y `/pt-BR/` del centro de ayuda | Wayback 404; el selector de idioma solo ofrece español | 1 por idioma |

## 5. Documentado frente a comprobado en una cuenta real

| Tema | Qué dice la documentación | Estado real |
|---|---|---|
| Identificación de cuenta | `GET /accounts/me` en Swagger | **Capacidad comprobada** (HTTP 200, cuenta de un cliente, 2026-10-25; ver `comprobaciones/2026-10-25-identificar-cuenta.md`) |
| Todo lo demás de la API (contactos, campos, etiquetas, embudos, agentes, plantillas, difusiones, citas, comercio) | Swagger de 69 operaciones | Documentada, no comprobada |
| Token: dónde se genera | Ajustes > Integraciones > Token de acceso a la API (H-9816559) | Documentada, no comprobada; la comprobación de `/accounts/me` ya usó un token pero no verificó el flujo del panel |
| Ventana de 24 h, plantillas y difusiones | Ayuda (H-8903349 y otros) | Documentada, no comprobada |
| Bandeja, filtros, notas, transferencias a humano | Ayuda | Documentada, no comprobada |
| Registro de errores y catálogo de errores | R1-12, R1-13 | Documentada, no comprobada |
| Analíticas e informes por mensaje masivo | R1-20, H-9524111 | Documentada, no comprobada |
| Versiones del flujo y «Restaurar» | R2-17 | Documentada, no comprobada |
| Disparadores y acciones, solicitudes externas, webhooks | R1-04, R1-14, H-8895667 | Documentada, no comprobada |
| Plantillas de tienda (instalar) | H-10136038, H-9811156, T-04 | Documentada, no comprobada |
| Contenido de videos, Skool, GPT | Descripciones, transcripciones de 3 videos (V-01, V-02, R1-08) | Parcialmente revisada o pendiente de acceso |

## 6. Contradicciones y dudas

1. **24 h de WhatsApp:** las síntesis previas decían que ninguna fuente la explicaba; los artículos de §3.1 la explican (ver arriba). Actualizar `sintesis-flujos-integraciones-ia.md` §3.4 y `capacidades.md` (otra tarea).
2. **Tamaño máximo de archivo o video:** 25 MB (H-8899505) frente a «menos de 14 MB» (H-9834337, MasterShop). Probablemente límites distintos por canal; sin resolver.
3. **Duplicados con textos distintos:** comentarios de Facebook (H-8900454, H-8896331), menú persistente (H-8900509, H-8908705), QR (H-8895479, H-9540968), encuestas (H-8895660, H-8901156), JSON para anuncios (H-8909607, H-8901173), importar contactos (varios). Pueden ser versiones antiguas de la misma guía.
4. **Dropi:** la portada de la colección dice 1 artículo; la colección lista 2 (H-10136038 y H-10908328).
5. **Disparadores y Acciones:** hay dos artículos distintos con el mismo título (R1-14 id 8901240 en Avanzado y H-8895667 en Automatizaciones). El menú aparece como «Herramientas > Disparadores y Acciones», y en MasterShop como «Desencadenadores y acciones Pro».
6. **Contenido antiguo:** la mayoría de los artículos son de 2024 («más de 1 año» o «más de 2 años»). Los más recientes: H-14061235 (2026-03-13, WhatsApp con usuario del sistema), H-12386452 (2026-01-07, TikTok en marca blanca) y H-10908328 (Dropi V2). Orientados a Messenger y NLP antiguo: H-8899712, H-8895660, H-8895667, H-8909064. La interfaz cambió (Configuración/Ajustes, Flujos/Flujos de trabajo).
7. **Canales:** el sitio principal cita WhatsApp, Instagram, Messenger y Facebook (R1-01); Skool añade TikTok y Telegram; la ayuda tiene un artículo de TikTok solo para marca blanca (H-12386452) y menciona Telegram y Viber en «Lugares cerca de mí» (H-8894986). Falta confirmar si TikTok y Telegram están disponibles para cuentas normales.
8. **Posible exposición de secretos en la documentación:** H-10570706 indica que el token de verificación del webhook de Meta es la clave maestra de la API de marca blanca; H-9722085 y H-9816559 piden pegar la API KEY de LucidBot en Shopify y MasterShop. No es un fallo en sí, pero obliga a inventariar esos usos al auditar (y se suma al `{{api_key}}` de R1-11). No se reprodujo ningún valor secreto.
9. **Marca blanca:** el centro de ayuda tiene una colección completa «Marca Blanca» y los hosts `api.appcontx.com` y `api.chatrace.com` aparecen en las variantes Swagger. Aun así, nada oficial dice que LucidBot sea el producto de una marca blanca de Chatrace/Appcontx. Se mantiene sin confirmar.
10. **Nota interna publicada:** H-8909581 contiene solo «pendiente por no tener una cuenta publicitaria». Es un artículo sin contenido, publicado en el centro de ayuda.
11. **Skool anuncia «Grok»** como modelo; el sitio principal dice xAI. Probablemente es el mismo proveedor.
12. **Fechas de copia heterogéneas:** una colección y sus artículos pueden venir de copias con meses de diferencia; no se puede garantizar coherencia interna.

## 7. Pendientes

1. Revalidar contra el centro de ayuda en vivo cuando vuelva a responder; hasta entonces todo es «archivado».
2. Leer los 20 artículos «Localizada» de Flujos (13) e Integraciones (7), de poco valor para auditoría, y ampliar los 39 «Parcialmente revisada» con la lectura completa.
3. Revisar las colecciones Rocketfy y Cursos plantillas (solo en el índice de Wayback).
4. Decidir sobre Skool (propuesta en §4.3) y sobre el catálogo de la tienda (requiere un navegador en modo observación; sin ejecutar el POST).
5. Actualizar `capacidades.md` y la síntesis R2 con el hallazgo de las 24 h y del lugar del token (otra tarea, no escrita aquí).
6. Fichas de video: las edita otra tarea.
