# LucidBot: síntesis de las colecciones Flujos, Integraciones, OpenAI y Cursos complementarios

- **Plataforma:** LucidBot (lucidbot.co, panel en `panel.lucidbot.co`), chatbots para WhatsApp, Instagram, Messenger y otros canales. No se refiere a Lucidchart, Lucidspark ni Lucide.ai.
- **Fecha de consulta:** 2026-10-23.
- **Investigador:** R2 (colecciones del centro de ayuda `ayuda.lucidbot.co`).
- **Alcance:** cuatro colecciones públicas asignadas: Flujos (8175461), Integraciones (8175458), OpenAI (9700311) y Cursos complementarios (11974329). También se leyeron dos artículos de otras colecciones por su relevancia directa para plantillas y asistentes de IA (R2-63 y R2-64). No se cubren la página principal, la API, las solicitudes externas, el CRM en detalle, YouTube/Skool ni Swagger, que tienen otros investigadores asignados.
- **Método y bloqueo de acceso (importante):** el dominio en vivo `ayuda.lucidbot.co` **no fue accesible** el 2026-10-23. La negociación TLS falla en el servidor: Cloudflare devuelve la alerta `handshake_failure` (40) y no presenta certificado para ese SNI. El fallo se repitió con WebFetch, curl (schannel), PowerShell y OpenSSL. Por eso **todo el contenido se leyó en instantáneas públicas de la Wayback Machine (web.archive.org)**, fechadas entre 2026-03-05 y 2026-06-13. Puede haber cambios posteriores a esas fechas que no se reflejan aquí. No se inició sesión ni se enviaron formularios. Los vídeos embebidos (YouTube y guidde) **no se vieron**, y no se afirma nada sobre su contenido.
- **Convención:** las afirmaciones con [R2-xx] provienen de la fuente. Las marcadas *(inferencia propia)* son interpretación del investigador.

---

## 2. Inventario de fuentes

Columna «Versión/fecha»: `act.` es la fecha de última actualización del artículo según el metadato `updatedDate` de Intercom; `snap` es la fecha de la instantánea de Wayback usada. Todas las URL son las originales de `ayuda.lucidbot.co` (leídas vía archivo).

| ID | Título | URL | Tema | Fecha consulta | Versión/fecha de actualización si visible | Estado |
|---|---|---|---|---|---|---|
| R2-01 | Colección «Flujos» (33 artículos) | https://ayuda.lucidbot.co/es/collections/8175461-flujos | Índice | 2026-10-23 | snap 2026-04-11 | Leída |
| R2-02 | Colección «Integraciones» (19 artículos) | https://ayuda.lucidbot.co/es/collections/8175458-integraciones | Índice | 2026-10-23 | snap 2026-05-13 | Leída |
| R2-03 | Colección «OpenAI» (5 artículos) | https://ayuda.lucidbot.co/es/collections/9700311-openai | Índice | 2026-10-23 | snap 2026-06-13 | Leída |
| R2-04 | Colección «Cursos complementarios» (1 artículo) | https://ayuda.lucidbot.co/es/collections/11974329-cursos-complentarios | Índice | 2026-10-23 | snap 2026-03-05 | Leída |
| R2-05 | Cómo hacer seguimiento (follow-up) usando flujos | https://ayuda.lucidbot.co/es/articles/14480151-como-hacer-seguimiento-follow-up-usando-flujos | Follow-up / reenganche | 2026-10-23 | act. 2026-04-08; snap 2026-05-13 | Leída |
| R2-06 | Opciones de múltiple elección dinámicas | https://ayuda.lucidbot.co/es/articles/8899797-opciones-de-multiple-eleccion-dinamicas | Captura de datos / Google Sheets / API | 2026-10-23 | act. 2024-02-02 | Leída |
| R2-07 | Empezar con Lucid Bot | https://ayuda.lucidbot.co/es/articles/8900365-empezar-con-lucid-bot | Constructor de flujos | 2026-10-23 | act. 2024-05-10 | Leída (contenido casi solo en imágenes) |
| R2-08 | Cómo personalizar la conversación con campos personalizados | https://ayuda.lucidbot.co/es/articles/8900447-como-personalizar-la-conversacion-con-campos-personalizados | Variables / campos | 2026-10-23 | act. 2024-02-02 | Leída |
| R2-09 | Cómo obtener la ubicación del usuario en WhatsApp | https://ayuda.lucidbot.co/es/articles/8900844-como-obtener-la-ubicacion-del-usuario-en-whatsapp | Ubicación | 2026-10-23 | act. 2024-02-02 | Localizada |
| R2-10 | Cómo enviar la ubicación de tu negocio a tus clientes | https://ayuda.lucidbot.co/es/articles/8900901-como-enviar-la-ubicacion-de-tu-negocio-a-tus-clientes | Ubicación | 2026-10-23 | act. 2024-02-02 | Localizada |
| R2-11 | Definir una espera en un flujo para continuar (duplicado antiguo) | https://ayuda.lucidbot.co/es/articles/9508954-definir-una-espera-en-un-flujo-para-continuar | Paso Esperar | 2026-10-23 | La instantánea 2026-05-13 devuelve 404 | Pendiente de acceso |
| R2-12 | Cómo crear carpetas para almacenar los flujos | https://ayuda.lucidbot.co/es/articles/9522993-como-crear-carpetas-para-almacenar-los-flujos | Organización | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-13 | Cómo duplicar flujos | https://ayuda.lucidbot.co/es/articles/9523610-como-duplicar-flujos | Clonación | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-14 | Cómo ver analíticas de flujos | https://ayuda.lucidbot.co/es/articles/9524030-como-ver-analiticas-de-flujos | Monitoreo | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-15 | Cómo enviar flujos manualmente desde la bandeja de entrada | https://ayuda.lucidbot.co/es/articles/9524458-como-enviar-flujos-manualmente-desde-la-bandeja-de-entrada | Disparo manual | 2026-10-23 | act. 2024-06-27 | Leída |
| R2-16 | Cómo agregar textos a flujos | https://ayuda.lucidbot.co/es/articles/9524593-como-agregar-textos-a-flujos | Paso Texto / botones | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-17 | Cómo restaurar una versión anterior de un flujo publicado | https://ayuda.lucidbot.co/es/articles/9524805-como-restaurar-una-version-anterior-de-un-flujo-publicado | Versionado / reversión | 2026-10-23 | act. 2025-05-22 | Leída |
| R2-18 | Cómo agregar una imagen a un flujo | https://ayuda.lucidbot.co/es/articles/9524820-como-agregar-una-imagen-a-un-flujo | Medios | 2026-10-23 | act. 2024-06-25 | Localizada |
| R2-19 | Dividir el tráfico en un flujo | https://ayuda.lucidbot.co/es/articles/9524873-dividir-el-trafico-en-un-flujo | Pruebas A/B | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-20 | Definir una espera en un flujo para continuar | https://ayuda.lucidbot.co/es/articles/9524910-definir-una-espera-en-un-flujo-para-continuar | Paso Esperar | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-21 | Crear una condición en un flujo | https://ayuda.lucidbot.co/es/articles/9524945-crear-una-condicion-en-un-flujo | Paso Condición | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-22 | Cómo bloquear un usuario en un flujo | https://ayuda.lucidbot.co/es/articles/9524969-como-bloquear-un-usuario-en-un-flujo | Acción | 2026-10-23 | act. 2024-06-25 | Localizada |
| R2-23 | Cómo archivar o desarchivar una conversación en un flujo | https://ayuda.lucidbot.co/es/articles/9524993-como-archivar-o-desarchivar-una-conversacion-en-un-flujo | Acción | 2026-10-23 | act. 2024-06-26 | Localizada |
| R2-24 | Marcar o quitar seguimiento a una conversación dentro de un flujo | https://ayuda.lucidbot.co/es/articles/9525000-marcar-o-quitar-seguimiento-a-una-conversacion-dentro-de-un-flujo | Acción | 2026-10-23 | act. 2024-06-26 | Localizada |
| R2-25 | Añadir notas a un usuario en un flujo | https://ayuda.lucidbot.co/es/articles/9525024-anadir-notas-a-un-usuario-en-un-flujo | Acción | 2026-10-23 | act. 2024-06-26 | Localizada |
| R2-26 | Asignar conversación a un administrador | https://ayuda.lucidbot.co/es/articles/9528073-asignar-conversacion-a-un-administrador | Asignación humana | 2026-10-23 | act. 2024-06-26 | Leída |
| R2-27 | Cómo transferir la conversación a un humano o un bot en flujo | https://ayuda.lucidbot.co/es/articles/9528098-como-transferir-la-conversacion-a-un-humano-o-un-bot-en-flujo | Traspaso humano/bot | 2026-10-23 | act. 2024-06-26 | Leída |
| R2-28 | Cómo borrar todos los datos de un usuario en flujos | https://ayuda.lucidbot.co/es/articles/9528154-como-borrar-todos-los-datos-de-un-usuario-en-flujos | Acción / datos | 2026-10-23 | act. 2024-06-26 | Leída |
| R2-29 | Cómo suscribir o darse de baja a una secuencia de mensajes desde un flujo | https://ayuda.lucidbot.co/es/articles/9528173-como-suscribir-o-darse-de-baja-a-una-secuencia-de-mensajes-desde-un-flujo | Secuencias | 2026-10-23 | act. 2024-06-26 | Leída |
| R2-30 | Cómo obtener y guardar información del usuario en un flujo | https://ayuda.lucidbot.co/es/articles/9528221-como-obtener-y-guardar-informacion-del-usuario-en-un-flujo | Captura de datos | 2026-10-23 | act. 2024-07-02 | Leída |
| R2-31 | Cómo añadir o quitar etiqueta en un flujo | https://ayuda.lucidbot.co/es/articles/9528228-como-anadir-o-quitar-etiqueta-en-un-flujo | Etiquetas | 2026-10-23 | act. 2024-06-26 | Leída |
| R2-32 | Cómo agregar un video a un flujo | https://ayuda.lucidbot.co/es/articles/9528238-como-agregar-un-video-a-un-flujo | Medios | 2026-10-23 | act. 2024-07-05 | Localizada |
| R2-33 | Agregar pdf o cualquier archivo a un flujo | https://ayuda.lucidbot.co/es/articles/9528253-agregar-pdf-o-cualquier-archivo-un-flujo | Medios | 2026-10-23 | act. 2024-06-26 | Localizada |
| R2-34 | Cómo agregar pausa y simular escritura en un flujo | https://ayuda.lucidbot.co/es/articles/9528255-como-agregar-pausa-y-simular-escritura-en-un-flujo | Pausa / typing | 2026-10-23 | act. 2024-06-26 | Localizada |
| R2-35 | Agregar una nota de voz o audio al flujo | https://ayuda.lucidbot.co/es/articles/9528271-agregar-una-nota-de-voz-o-audio-al-flujo | Medios | 2026-10-23 | act. 2024-06-26 | Localizada |
| R2-36 | Cómo formatear fecha y hora | https://ayuda.lucidbot.co/es/articles/9541465-como-formatear-fecha-y-hora | Formato de variables | 2026-10-23 | act. 2024-06-28 | Localizada |
| R2-37 | Cómo enviar una ubicación desde un flujo | https://ayuda.lucidbot.co/es/articles/9554734-como-enviar-una-ubicacion-desde-una-flujo | Ubicación | 2026-10-23 | act. 2024-07-02 | Localizada |
| R2-38 | Integración - Lucid Voice | https://ayuda.lucidbot.co/es/articles/11828347-integracion-lucid-voice | Voz IA | 2026-10-23 | act. 2025-07-23 | Parcialmente revisada (casi todo son vídeos no vistos) |
| R2-39 | Integración Klaviyo | https://ayuda.lucidbot.co/es/articles/8907785-integracion-klaviyo | Email marketing | 2026-10-23 | act. 2024-02-05 | Localizada |
| R2-40 | Integración Pipedrive | https://ayuda.lucidbot.co/es/articles/8907827-integracion-pipedrive | CRM externo | 2026-10-23 | act. 2024-02-05 | Localizada |
| R2-41 | Integración de Facebook ads | https://ayuda.lucidbot.co/es/articles/8907856-integracion-de-facebook-ads | Anuncios / mensajes pagados | 2026-10-23 | act. 2024-02-05 | Leída |
| R2-42 | Integración GetResponse | https://ayuda.lucidbot.co/es/articles/8907869-integracion-getresponse | Email marketing | 2026-10-23 | act. 2024-02-05 | Localizada |
| R2-43 | Respuesta automática a mensajes de voz utilizando Google Speech to Text | https://ayuda.lucidbot.co/es/articles/8907993-respuesta-automatica-a-mensajes-de-voz-utilizando-google-speech-to-text | Voz a texto | 2026-10-23 | act. 2024-02-05 | Leída |
| R2-44 | Integración Mailchimp | https://ayuda.lucidbot.co/es/articles/8908167-integracion-mailchimp | Email marketing | 2026-10-23 | act. 2024-02-05 | Localizada |
| R2-45 | Integración ActiveCampaign | https://ayuda.lucidbot.co/es/articles/8908179-integracion-activecampaign | Email marketing | 2026-10-23 | act. 2024-02-05 | Localizada |
| R2-46 | Integración Mailerlite | https://ayuda.lucidbot.co/es/articles/8908241-integracion-mailerlite | Email marketing | 2026-10-23 | act. 2024-02-05 | Localizada |
| R2-47 | Integración Zapier | https://ayuda.lucidbot.co/es/articles/8922989-integracion-zapier | iPaaS | 2026-10-23 | act. 2024-02-07 | Leída |
| R2-48 | Integración Make (antiguamente Integromat) | https://ayuda.lucidbot.co/es/articles/8924182-integracion-make-antiguamente-conocido-como-integromat | iPaaS | 2026-10-23 | act. 2024-02-08 | Leída |
| R2-49 | Integración Funnelish / Confirmación de pedidos | https://ayuda.lucidbot.co/es/articles/9098544-integracion-funnelish-confirmacion-de-pedidos | E-commerce vía Zapier | 2026-10-23 | act. 2024-03-22 | Leída |
| R2-50 | Integración con MAKE (guía paso a paso) | https://ayuda.lucidbot.co/es/articles/9509597-integracion-con-make | iPaaS | 2026-10-23 | act. 2024-06-21 | Leída |
| R2-51 | Cómo integrar Zapier (guía paso a paso) | https://ayuda.lucidbot.co/es/articles/9524853-como-integrar-zapier | iPaaS | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-52 | Integrar Google Gemini | https://ayuda.lucidbot.co/es/articles/9534417-integrar-google-gemini | LLM | 2026-10-23 | act. 2024-06-27 | Leída |
| R2-53 | Integración Claude | https://ayuda.lucidbot.co/es/articles/9534479-integracion-claude | LLM | 2026-10-23 | act. 2024-06-27 | Leída |
| R2-54 | Cómo conectar canal de correo electrónico | https://ayuda.lucidbot.co/es/articles/9540866-como-conectar-canal-de-correo-electronico | Canal email | 2026-10-23 | act. 2024-06-28 | Leída |
| R2-55 | Integración de Facebook ADS (guía paso a paso) | https://ayuda.lucidbot.co/es/articles/9554768-integracion-de-facebook-ads | Anuncios | 2026-10-23 | act. 2024-07-02 | Leída |
| R2-56 | Cómo agregar tu web chat a tu página web | https://ayuda.lucidbot.co/es/articles/9736501-como-agregar-tu-web-chat-a-tu-pagina-web | Canal webchat | 2026-10-23 | snap 2026-05-13 | Localizada |
| R2-57 | Mejora el servicio al cliente con OpenAI ChatGPT | https://ayuda.lucidbot.co/es/articles/8899248-mejora-el-servicio-al-cliente-con-openai-chatgpt | Configuración de IA | 2026-10-23 | act. 2024-04-17 | Leída |
| R2-58 | Cómo generar imágenes usando OpenAI | https://ayuda.lucidbot.co/es/articles/8899565-como-generar-imagenes-usando-openai | Acción OpenAI | 2026-10-23 | act. 2024-02-02 | Leída |
| R2-59 | Cómo convertir el habla a texto con OpenAI | https://ayuda.lucidbot.co/es/articles/8899619-como-convertir-el-habla-a-texto-con-openai | Acción OpenAI | 2026-10-23 | act. 2024-02-02 | Leída |
| R2-60 | Cómo analizar imágenes con OpenAI vision | https://ayuda.lucidbot.co/es/articles/9524519-como-analizar-imagenes-con-openai-vision | Acción OpenAI | 2026-10-23 | act. 2024-06-25 | Leída |
| R2-61 | Cómo crear un disparador o triggers que envíe imágenes, PDFs, vídeos con ChatGPT de OpenAI | https://ayuda.lucidbot.co/es/articles/9632335-como-crear-un-disparador-o-triggers-que-envie-imagenes-pdf-s-videos-con-chatgpt-de-open-ia | Disparadores IA / herramientas | 2026-10-23 | act. 2024-07-19 | Leída |
| R2-62 | Dominando el CRM de LucidBot al 100% | https://ayuda.lucidbot.co/es/articles/10847173-dominando-el-crm-de-lucidbot-al-100 | Curso CRM (3 módulos en vídeo) | 2026-10-23 | act. 2025-03-19 | Parcialmente revisada (vídeos no vistos) |
| R2-63 | Copiar flujos a otras cuentas utilizando plantillas *(fuera de las colecciones asignadas)* | https://ayuda.lucidbot.co/es/articles/8901370-copiar-flujos-a-otras-cuentas-utilizando-plantillas | Plantillas / exportación | 2026-10-23 | act. 2024-04-12 | Leída |
| R2-64 | Cómo funciona el flujo del asistente principal *(fuera de las colecciones asignadas)* | https://ayuda.lucidbot.co/es/articles/10258260-como-funciona-el-flujo-del-asistente-principal | Asistente IA en plantilla | 2026-10-23 | act. 2024-12-09 | Leída |

**Conteo:** 64 fuentes. Leída 41, Parcialmente revisada 2, Pendiente de acceso 1, Localizada 20.

Otros artículos relevantes que aparecen en el índice de Wayback **pero no pertenecen a las colecciones asignadas**. No se leyeron y quedan para quien cubra esas áreas:
- 8899594 «Cómo copiar un flujo a otra página»
- 9509579 «Cómo consultar el registro de errores en tu bot»
- 9524009 «acciones ejecutadas por el bot a un contacto»
- 9524576 «Qué es y cómo crear una secuencia de mensajes»
- 9522944 «Etiquetas»
- 9522969 «Campo personalizado»
- 8901240 «Disparadores y acciones»
- 9566054 y 9816613 «Plantillas de WhatsApp»
- 8903349 y 9509022 «Difusión/mensajes masivos»
- 9834930 «Cómo enviar una plantilla en un flujo»
- 9800935 «Campos del sistema»
- 8893234 «Simulador de bot»
- 9722085 «Shopify»

---

## 3. Síntesis por temas

### 3.1 Constructor de flujos y tipos de pasos

- **Estructura y paneles.** Los flujos se gestionan en «Flujos» o «Flujos de trabajo» del panel `panel.lucidbot.co`. Hay un panel de control de flujos y un constructor visual [R2-07][R2-17]. Un flujo nuevo arranca con un «Paso Inicial» [R2-21][R2-60].
- **Contenido dentro de un paso.** Con «Añadir Contenido», cada paso admite:
  - Texto: con emojis, campos personalizados y hasta **3 botones** de interacción [R2-16].
  - Imagen, vídeo, archivo/PDF y audio [R2-18][R2-32][R2-33][R2-35]; solo se localizaron esos artículos, sin leerlos.
  - «Obtener Información de Usuario», que formula una pregunta, valida el tipo de respuesta (por ejemplo texto, email o imagen) y la guarda en un campo personalizado [R2-30][R2-60].
  - «Acciones» [R2-27].
- **Pasos estructurales.** Al hacer doble clic en el mapa del flujo aparecen:
  - **Condición:** más de 50 criterios (por ejemplo el «origen» = ADS), modo «todas» o «cualquiera» de las condiciones, varias ramas con «comprobar nueva condición» y una rama por defecto cuando no se cumple ninguna [R2-21].
  - **Esperar:** por duración (segundos, minutos, horas o días) o por fecha y hora, con una ventana horaria opcional para continuar solo en ciertos horarios [R2-20].
  - **Dividir Tráfico:** variaciones con porcentajes que suman 100 %, 50/50 por defecto, ampliable con «+Nueva Variación» [R2-19].
  - **Follow Up:** ver 3.5 [R2-05].
  - En las capturas, «Esperar» y «Condición» aparecen con la marca «Pro» [R2-20][R2-60]. *(Inferencia: podrían depender del plan; hay que verificarlo.)*
- **Acciones observadas** (menú «Acciones»):
  - Bandeja de entrada: transferir a humano, transferir a bot y asignar a administrador [R2-26][R2-27].
  - Etiquetas: añadir o quitar [R2-31].
  - Secuencias: suscribir o dar de baja [R2-29].
  - Datos del usuario: «Borrar Información del Usuario» [R2-28]; bloquear usuario, archivar conversación, marcar seguimiento y añadir notas (solo localizados) [R2-22..R2-25].
  - OpenAI: generar texto, generar imagen, analizar imagen y habla a texto [R2-57..R2-60].
  - Disparadores hacia Make y Zapier [R2-47][R2-48].
- **Formato de datos.** Existen artículos sobre formato de fecha y hora y sobre ubicación (envío y captura en WhatsApp), localizados sin leer [R2-09][R2-10][R2-36][R2-37].
- **Opciones dinámicas.** «Opción múltiple dinámica» genera las opciones a partir de una API o de **Google Sheets**. Usa «Obtener Datos del Usuario» con respuesta de opción múltiple, y todas las opciones deben estar en un único campo personalizado [R2-06].

### 3.2 Disparadores (triggers)

- **Disparo manual:** un agente puede enviar un flujo a un contacto desde la bandeja de entrada con «Enviar Flujo» [R2-15].
- **Disparo desde la IA:**
  - Si ChatGPT devuelve solo el ID de un flujo o paso, el bot lo activa. Requiere que ChatGPT gestione la «Respuesta predeterminada» [R2-57].
  - Más reciente: los «**Disparadores AI**» se configuran en Ajustes > Integraciones > OpenAI ChatGPT > Gestionar. Cada uno lleva un nombre sin tildes ni signos, una descripción de cuándo activarse (máximo **200 caracteres**) y el flujo que ejecuta. Después se asocian al asistente [R2-61].
- **Disparo externo:** Make y Zapier pueden «enviar flujos a un contacto», añadir etiquetas y fijar campos personalizados [R2-47][R2-48][R2-49].
- **Eventos salientes:** LucidBot emite desencadenantes hacia Make y Zapier, por ejemplo al aplicar una etiqueta, al cambiar un campo personalizado o al pasar la conversación a humano o bot. También existe una acción explícita «Acción de Disparador Make/Zapier» dentro del flujo [R2-47][R2-48].
- **Prioridad de respuesta:** las «Respuestas Automáticas» y Dialogflow tienen **prioridad sobre OpenAI**. Si un mensaje coincide con una respuesta automática, no se consulta a OpenAI [R2-57].
- **Sin cobertura en estas colecciones:** las palabras clave y los «Disparadores y acciones» generales (8901240) están en otras colecciones. Tampoco se encontró documentación de **webhooks entrantes genéricos**: solo Make, Zapier y la API (cubierta por otro investigador).

### 3.3 Variables, campos personalizados y etiquetas

- **Campos personalizados:** se usan con la sintaxis `{{nombre_del_campo}}`. Al escribir `{{` aparece la lista de campos [R2-08].
- **Campos predefinidos:** nombre, apellido, correo, teléfono, imagen de perfil, configuración regional, zona horaria, ID de usuario, nombre de página e ID de página. El artículo dice que se extraen de Facebook, porque está orientado a Messenger [R2-08].
- **Creación y uso de campos:** se crean en Flujos > Campos personalizados > «Agregar nuevo», eligiendo un formato [R2-49]. También pueden crearse en línea («Añadir Nuevo») al configurar una acción OpenAI [R2-60]. Zapier muestra los campos **por ID y no por nombre**, así que hay que buscar el ID en LucidBot [R2-49].
- **Etiquetas:** se añaden o quitan como acción del flujo [R2-31]. Aplicar una etiqueta puede disparar un evento hacia Make o Zapier [R2-47][R2-48].

### 3.4 Secuencias, difusiones, plantillas de WhatsApp y ventana de 24 h

- **Secuencias:** un flujo puede suscribir o dar de baja a un contacto de una secuencia, por ejemplo «Mensajes de presión» [R2-29].
- **Mensajes pagados:** con la integración de Facebook Ads se crean «mensajes patrocinados» en Difusión > Mensajes Pagados [R2-41][R2-55].
- **Plantillas de WhatsApp:**
  - Para confirmar pedidos (caso Funnelish) se necesita una **plantilla de WhatsApp preaprobada**. Sus variables `{{1}}…{{5}}` deben mapearse a campos personalizados, y el artículo insiste en mapear todas para evitar errores en el flujo [R2-49].
  - El artículo sobre cómo enviar una plantilla en un flujo (9834930) existe, pero está fuera de las colecciones asignadas.
- **Ventana de 24 h:** *(corregido el 2026-10-25, T-20261025-24)* **sí está documentada** en artículos que no se habían leído al escribir esta síntesis. Fuera de las 24 h solo se puede escribir con una plantilla aprobada; así lo indican difusiones, bandeja, mensajes programados, secuencias y el seguimiento de MasterShop (H-8903349, H-9509022, H-9518727, H-9592523, H-9524576, H-9834337). Las plantillas tienen categoría Utilidad o Marketing y pasan por revisión de Meta (H-9816613). Fuentes en `fuentes.md` y `cobertura-2026-10-25.md`. **Documentado, no comprobado en una cuenta.**

### 3.5 Follow-up frente a Esperar (reenganche de ventas)

- **Follow-up:** se envía **solo si el usuario no responde** en el tiempo definido y se cancela si responde [R2-05].
- **WAIT:** se ejecuta siempre al cumplirse el tiempo [R2-05].
- **Límites del follow-up** [R2-05]:
  - Máximo **3 follow-ups consecutivos**.
  - No se puede programar más allá de **30 días** desde la última interacción.
  - No debe ir justo después de «Get User Data»; en ese caso se usa el *auto-skip* de ese paso.
- **Casos de uso** [R2-05]: limpiar inactivos (dar de baja o eliminar a los 7 días), pedir feedback y reenganchar («¿Sigues interesado?»).
- **Con agentes de IA:** hay una sección «Uso de follow-ups con un Agente de IA», pero su contenido está solo en imágenes y no se pudo leer [R2-05].
- **Pausa y escritura simulada:** existe un paso aparte para pausa y «simular escritura» (localizado) [R2-34].

### 3.6 Asignación a humanos y agentes

- Desde un flujo se puede: «Transferir conversación a humano», «Transferir conversación a bot» y «Asignar conversación a un administrador» (eligiendo uno concreto) [R2-26][R2-27].
- ChatGPT **detiene la automatización y transfiere a humano** cuando el usuario lo pide, siempre que gestione la «Respuesta predeterminada» [R2-57].
- La transferencia a humano o bot genera eventos para Make y Zapier [R2-47][R2-48].

### 3.7 Integraciones disponibles (según las colecciones)

- **iPaaS:**
  - **Make:** app «Lucid Bot in Make» instalada por invitación (redirige a `us1.make.com`, «Install», «My Organization»). Trigger «Watch new Trigger make event» [R2-48][R2-50].
  - **Zapier:** app de LucidBot por invitación, que en Zapier se llama **«Appcontx»**. Trigger «Activar un Zap». Acciones: crear contacto, «Set custom field» (por `user ID`) y «Enviar flujo al usuario» [R2-47][R2-49][R2-51].
  - La conexión de Zapier usa una **API KEY generada en Ajustes > Integraciones** de LucidBot [R2-49].
- **n8n: no aparece** en estas colecciones. *(Inferencia: con n8n habría que usar la API o solicitudes externas, que cubre otro investigador.)*
- **LLM:**
  - OpenAI: clave API en Configuración > Integraciones > OpenAI [R2-57].
  - Google Gemini: clave de AI Studio [R2-52].
  - Claude/Anthropic: clave de console.anthropic.com [R2-53].
- **Voz:**
  - Google Speech to Text, con clave de GCP. Según la fuente, 60 min/mes gratis y luego 0,006 USD por 15 s; las tarifas pueden haber cambiado [R2-43].
  - OpenAI habla a texto [R2-59].
  - Lucid Voice, un producto aparte de 44 USD con «Instalador» en forma de plantilla de la tienda; solo hay vídeos [R2-38].
- **Marketing y CRM externos:** Klaviyo, Pipedrive, GetResponse, Mailchimp, ActiveCampaign y Mailerlite (solo localizados) [R2-39..R2-46].
- **Anuncios:** Facebook Ads [R2-41][R2-55].
- **Canales:** email vía Gmail con contraseña de aplicación [R2-54] y webchat (localizado) [R2-56].
- **E-commerce:** Funnelish vía Zapier [R2-49]. Shopify, Dropi, Mastershop y Triidy tienen colecciones propias que no están asignadas aquí. **Google Sheets** solo aparece como fuente de opciones dinámicas [R2-06].
- **CRM nativo:** un curso de 3 módulos en vídeo (pipelines y oportunidades, integración con flujos, disparadores para acciones en el CRM). Su contenido no se pudo verificar [R2-62].

### 3.8 Configuración de la IA (OpenAI y asistentes)

- **Dónde vive el prompt** [R2-57][R2-61]: hay dos ubicaciones.
  - **Configuración global:** Ajustes > Integraciones > OpenAI ChatGPT, con la opción «Respuesta predeterminada». Si está activa, el bot consulta OpenAI con **cada mensaje** que no coincida con una respuesta automática.
  - **Dentro de un flujo:** paso con acción «OpenAI > Generar texto», con salidas «Éxito / Fallo / Continuar».
- **Calidad del prompt:** la fuente insiste en que el prompt («información del negocio») es «el cerebro» del bot [R2-57].
- **Herramientas o funciones:** el mecanismo documentado son los «Disparadores AI» (nombre, descripción ≤200 caracteres y flujo destino), asociados a cada asistente [R2-61]. El método anterior consistía en pedir al modelo que devolviera un ID de flujo [R2-57].
- **Capacidades multimodales** [R2-58][R2-59][R2-60][R2-64]:
  - Generar imagen: el resultado se guarda en un campo y se usa como URL de imagen.
  - Habla a texto: el audio se captura en un campo.
  - Analizar imagen: el prompt por defecto en la plantilla es «Describe brevemente qué hay en esta imagen».
  - Texto a voz, con «Voice Type» de OpenAI.
- **Patrón de control de errores** [R2-60]: guardar la salida de OpenAI en un campo y añadir una condición «tiene algún valor». Si el campo está vacío, se envía «Open AI falló».
- **Plantilla de asistente principal** [R2-64]. El flujo «asistente principal» de las plantillas e-commerce encadena varias IA:
  - una IA principal que responde, recoge datos del pedido y dispara la subida del pedido (ejemplo Triidy);
  - una condición por tipo de archivo (audio, imagen);
  - detección de enlaces «http» para no convertirlos a voz;
  - una cadena de dos IA para imágenes (una describe y otra responde con el contexto guardado en «Respuesta 2»).
- **Sin cobertura en estas fuentes:** la selección de modelos (GPT‑x), la temperatura, los límites de tokens, la base de conocimiento o la carga de archivos de un asistente, y los costes. El artículo de plantillas menciona «Frases de entrenamiento y URLs de referencia» como contenido empaquetable [R2-63]. *(Inferencia: podría ser una forma de base de conocimiento; hay que verificarlo.)*

### 3.9 Versionado, duplicación, organización, plantillas y respaldo

- **Versionado:** cada **publicación** de un flujo crea una entrada en «**Versiones del Flujo**», un menú de la parte superior derecha con la fecha y hora de cada modificación. Se puede «Restaurar» una versión y luego volver a «Publicar» [R2-17].
- **Duplicar:** el menú del flujo tiene «Duplicar», que crea una copia con el mismo nombre que conviene renombrar [R2-13].
- **Carpetas:** los flujos se organizan en carpetas, por ejemplo «Flujos de remarketing» [R2-12].
- **Plantillas (exportación o importación entre cuentas):** en la sección de creación de plantillas, «Añadir Plantilla» [R2-63]:
  - **Contenido empaquetable:** flujos, configuraciones, campos, frases de entrenamiento y URLs de referencia, disparadores y acciones, y productos.
  - **Distribución:** por enlace, o publicando en el **mercado de Lucid Bot** (gratis o de pago), con «protección del 100 %».
  - **Registro:** la tabla muestra el número de instalaciones.
  - Las plantillas de tienda se instalan por enlace, por ejemplo `panel.lucidbot.co/store/template.php?id=…` [R2-38].
- **Respaldo:** ninguna fuente describe una **exportación a archivo** (JSON u otro formato) ni copias de seguridad programadas de flujos. *(Inferencia: los respaldos reales serían la historia de versiones (interna, por flujo), los duplicados y las plantillas.)*

### 3.10 Monitoreo y analítica

- «Ver Analíticas» de un flujo muestra **porcentajes por sección o paso** y contadores como «49 Enviado» [R2-14].
- **Registro de errores** del bot (9509579) y «acciones ejecutadas por el bot a un contacto» (9524009) están fuera de las colecciones asignadas; quedan pendientes para otro investigador.

---

## 4. Contradicciones, contenido posiblemente antiguo y dudas

1. **Contenido antiguo:** la mayoría de los artículos se actualizó por última vez en 2024 (febrero a julio). R2-57 aún dice «Lucid Bot © 2023». Solo R2-05 (2026-04), R2-17 (2025-05), R2-38 (2025-07) y R2-62 (2025-03) son recientes. La interfaz pudo cambiar: «Configuración» frente a «Ajustes», «Flujos» frente a «Flujos de trabajo», «Asistente» frente a «Agente de IA».
2. **Terminología de IA en evolución:**
   - R2-57 describe ChatGPT como respondedor global con «Respuesta predeterminada» y activación de flujos devolviendo un ID.
   - R2-61 introduce «Disparadores AI» y asistentes dentro de flujos.
   - R2-05 (2026) habla de «Agente de IA».
   - No está claro si el método «devolver ID de flujo» sigue vigente.
3. **Duplicados y artículos retirados:**
   - Make tiene dos artículos [R2-48][R2-50], Zapier dos [R2-47][R2-51] y Facebook Ads dos [R2-41][R2-55].
   - «Definir una espera» tiene dos ID; el antiguo (R2-11) devuelve 404 en la instantánea de mayo de 2026, lo que sugiere que se retiró.
4. **Campos predefinidos orientados a Messenger:** R2-08 dice que los campos «se extraen de Facebook». Hay que confirmar qué campos del sistema existen para WhatsApp (ver 9800935, fuera de alcance).
5. **Prioridad entre respuestas automáticas, Dialogflow y OpenAI** [R2-57]: falta confirmar si sigue igual y si Dialogflow sigue soportado.
6. **Marca «Pro»** en Esperar y Condición: sin confirmar si depende del plan.
7. **Higiene de seguridad en la documentación:** el paso 10 de R2-52 (Gemini) muestra en texto plano una cadena con formato de clave API de Google. No se reproduce aquí. *(Inferencia: puede ser una clave real filtrada en la guía; conviene avisar a LucidBot.)*
8. **Disponibilidad del centro de ayuda:** el dominio en vivo falló en TLS el 2026-10-23. Puede ser una incidencia temporal o una migración de dominio. Hay que revalidar contra el sitio en vivo cuando vuelva a estar disponible.
9. **Vídeos:** casi todos los artículos tipo guidde incluyen un vídeo de YouTube, y el curso de CRM [R2-62] y Lucid Voice [R2-38] dependen **solo** de vídeos. Su contenido no se ha verificado.

---

## 5. Funciones a comprobar en la cuenta real

1. **Versiones del Flujo:**
   - cuántas versiones se conservan y durante cuánto tiempo;
   - si registran el **usuario** que publicó;
   - si permiten comparar versiones (diff);
   - si restaurar crea una nueva versión o sobrescribe.
2. Si hay **exportación o importación de flujos a archivo** (JSON) o solo plantillas. Si la plantilla incluye el prompt de OpenAI, los Disparadores AI y los campos con sus ID.
3. **Dónde está cada prompt:** inventario de los pasos OpenAI de todos los flujos frente a la configuración global, y si la «Respuesta predeterminada» está activa.
4. **Opciones de la acción OpenAI:** modelo seleccionable, temperatura, memoria o historial de la conversación, límites de tokens y base de conocimiento o archivos.
5. **Disparadores AI:** lista, descripciones (≤200 caracteres), flujos destino y qué asistentes los usan.
6. **Restricciones de WhatsApp:** comportamiento de flujos, follow-ups y secuencias **fuera de la ventana de 24 h**, y si el sistema obliga a usar plantilla.
7. Límites reales del follow-up (3 consecutivos, 30 días) y su interacción con el Agente de IA.
8. **Analíticas por paso:** si se pueden exportar y si hay métricas de éxito o fallo de los pasos OpenAI.
9. **Registro de errores** del bot y «acciones ejecutadas» por contacto, como fuente para auditoría.
10. **Make y Zapier:** lista actual de triggers y acciones de la app («Appcontx»), y si existe un **webhook saliente genérico** utilizable desde n8n.
11. Si la marca «Pro» limita Condición o Esperar en el plan contratado.
12. **Permisos de administradores o empleados:** quién puede publicar o restaurar flujos.

---

## 6. Implicaciones para TICDS BotOps *(inferencia propia)*

- **Auditoría:** la documentación no indica que exista un registro de cambios con autor. «Versiones del Flujo» da fecha y hora y permite restaurar, pero no hay evidencia de comparación ni de exportación. Conviene que BotOps lleve su **propio registro de cambios** (qué flujo, quién, por qué, prompt antes y después) y que haga capturas o copias de los prompts antes de cada publicación.
- **Versionado y reversión:**
  - Usar «Restaurar» como reversión rápida dentro de LucidBot [R2-17].
  - Usar «Duplicar» antes de cambios grandes para tener una rama de prueba [R2-13].
  - Usar **plantillas privadas** como instantánea portable de un bot completo, incluidos flujos, campos y disparadores [R2-63].
  - Guardar los prompts como texto versionado en el repositorio de BotOps, porque nada indica que se puedan exportar.
- **Monitoreo de bots de ventas:**
  - Las analíticas por paso [R2-14] y el patrón «condición tiene valor → rama de fallo» [R2-60] permiten medir caídas de la IA.
  - Se recomienda estandarizar una rama de fallo que etiquete el contacto (por ejemplo `ia_fallo`) para contarlo vía Make o Zapier [R2-31][R2-48].
  - Los follow-ups (máximo 3, menos de 30 días) [R2-05] y la división de tráfico [R2-19] sirven para experimentar con mensajes de reenganche.
- **n8n:** no hay conector nativo documentado. Las vías serían:
  1. la API de LucidBot (otro investigador);
  2. puentear Make o Zapier hacia un webhook de n8n;
  3. disparos internos con solicitudes externas.
  Los eventos aprovechables son etiqueta aplicada, campo cambiado y transferencia a humano o bot [R2-47][R2-48].
- **CRM:** existen un CRM nativo con pipelines y oportunidades ligado a flujos y disparadores [R2-62] y conectores con CRM externos como Pipedrive [R2-40]. Antes de diseñar la sincronización con el CRM de TICDS hay que confirmar en la cuenta qué eventos del CRM nativo se exponen hacia Make, Zapier o la API.
- **Gestión de secretos:** las integraciones de LLM, voz y email usan claves API o contraseñas de aplicación pegadas en LucidBot [R2-52][R2-53][R2-54][R2-57]. BotOps debe inventariarlas, saber quién las creó y rotarlas, y vigilar el consumo, porque con la «Respuesta predeterminada» activa cada mensaje genera una llamada a OpenAI [R2-57].
