# Cobertura de la documentación de LucidBot (2026-10-27)

- **Tarea:** T-20261027-03 · **Cliente:** común · **Fecha de revisión:** 2026-10-27
- **Plataforma:** LucidBot (lucidbot.co). No es Lucidchart, Lucidspark ni Lucide.ai.
- **Continúa:** `cobertura-2026-10-25.md` (T-23 y T-30). Aquí se tratan los 39 artículos que quedaban: 24 «Parcialmente revisada» y 15 «Localizada». Los 4 «Pendiente de acceso» no se tocaron (privados o sin copia).
- **Método:** solo lectura de páginas públicas. Sin cuentas, formularios, cookies ni proxies. Sin llamadas a la API. **Ninguna petición a YouTube** ni a servicios de videos: los videos incrustados en los artículos se anotan por su identificador y no se abrieron.
- **Ninguna capacidad nueva comprobada.** Todo lo que sigue es «documentado», no «Capacidad comprobada». Lo único comprobado en una cuenta sigue siendo `GET /accounts/me` (ver `cobertura-2026-10-25.md` §5).
- **Qué significa «Leída»:** se leyó el texto completo del artículo. Las capturas de pantalla no se vieron: los pasos que dependen de ellas (botones, pantallas, ejemplos de código en imagen) quedan **pendientes de revisión visual**.

## 1. Acceso y recuentos

**Acceso.** Un único intento en vivo el 2026-10-27, con curl, a `https://ayuda.lucidbot.co/es/articles/9882328-...`: falló con `curl: (35) schannel ... SEC_E_ILLEGAL_MESSAGE` (HTTP 000). No se insistió. Los 39 artículos se leyeron en copias de Wayback Machine (`web.archive.org/web/<fecha>/...`, pedidas con `20260513` y resueltas a la captura más cercana). Cuatro descargas fallaron de forma transitoria (error de red o de DNS de la máquina, no de LucidBot) y se repitieron con éxito; los primeros intentos sin el texto del enlace (slug) dieron 404 de Wayback y no cuentan como artículo inaccesible: Wayback exige la URL completa con el slug. Los slugs se tomaron de los índices de colección archivados (2026-05-13).

| Vía | Artículos |
|---|---|
| En vivo (ayuda.lucidbot.co) | 0 (1 intento, falló) |
| Wayback Machine | 39 de 39 |
| Sin acceso | 0 |

**Recuentos de los 196 artículos únicos del centro de ayuda**

| Estado | Tras T-30 (2026-10-25) | Cambio en T-20261027-03 | Vigente (2026-10-27) |
|---|---|---|---|
| Leída | 153 | +35 (20 parciales y 15 localizadas) | **188** |
| Parcialmente revisada | 24 | −20 | **4** |
| Localizada | 15 | −15 | **0** |
| Pendiente de acceso | 4 | 0 | **4** |
| Capacidad comprobada | 0 | 0 | **0** |
| **Total** | 196 | | **196** |

Siguen «Parcialmente revisada» 4 artículos, por esto: 9882328 (R1-04) y 10571147 (R1-21) porque sus ejemplos de solicitud y respuesta son imágenes; 10847173 (R1-05/R2-62, curso del CRM) y 11828347 (R2-38, Lucid Voice) porque casi todo su contenido es video y no hay transcripción obtenida de los videos incrustados en esos artículos que se pueda citar aquí (no se consultó YouTube). Siguen «Pendiente de acceso»: 9524001, 9922486, 9824180 y R2-11.

Las colecciones Rocketfy y Cursos plantillas (solo en el índice de Wayback, estado «Localizada» como colección) no entran en las cifras de artículos y no se consultaron.

**Inventario total de `fuentes.md` (255 fuentes, no solo ayuda).** Antes: Leída 192 · Parcialmente revisada 33 · Localizada 22 · Pendiente de acceso 8 · Capacidad comprobada 0. Ahora: **Leída 227 · Parcialmente revisada 13 · Localizada 7 · Pendiente de acceso 8 · Capacidad comprobada 0** (suma 255). Las 7 «Localizada» restantes no son del centro de ayuda: 5 en R1 (videos y Swagger citados), 1 en S (S-10) y 1 en T.

## 2. Artículos tratados

Todos son copias de Wayback, revisadas el 2026-10-27. Fecha de captura = la copia que devolvió Wayback. Los resúmenes son míos.

### 2.1 De «Parcialmente revisada» a «Leída» (20)

| ID | Título | Colección | Captura | Cambio |
|---|---|---|---|---|
| 8900454 | Cómo responder automáticamente a los comentarios en publicaciones de Facebook/Instagram | Messenger | 2026-05-13 | Parcial → Leída |
| 8896331 | (mismo título; duplicado) | Facebook | 2026-04-11 | Parcial → Leída |
| 8909546 | Cómo usar Personas | Messenger | 2026-05-13 | Parcial → Leída |
| 8908292 | Lista de Messenger: Notificación recurrente | Messenger | 2026-05-13 | Parcial → Leída |
| 8901140 | Componentes principales de un bot de Messenger | Messenger | 2026-05-13 | Parcial → Leída |
| 9508851 | Conectar tu FanPage de Facebook con LucidBot | Messenger | 2026-05-13 | Parcial → Leída (pasos visuales pendientes) |
| 9528981 | Vincular un número de WhatsApp, Parte 1 | Whatsapp | 2026-05-13 | Parcial → Leída (pasos visuales pendientes) |
| 9529015 | Vincular un número de WhatsApp, Parte 2 | Whatsapp | 2026-05-13 | Parcial → Leída (pasos visuales pendientes) |
| 8894986 | Permite a tu cliente encontrar lugares cercanos a ellos | Herramientas | 2026-05-13 | Parcial → Leída |
| 8895660 | Cómo configurar una encuesta dentro de tu bot | Herramientas | 2026-05-13 | Parcial → Leída |
| 8901156 | (mismo título; duplicado) | Avanzado | 2026-03-05 | Parcial → Leída |
| 9524745 | Cómo crear un calendario | Herramientas | 2026-05-13 | Parcial → Leída (pasos visuales pendientes) |
| 9722085 | Cómo conectar Lucid Bot con Shopify, utilizando la aplicación Lucid Bot | Shopify | 2026-05-13 | Parcial → Leída (pasos visuales pendientes) |
| 9903906 | Automatizar la facturación en Marcablanca con Stripe | Marca Blanca | 2026-03-06 | Parcial → Leída |
| 10570706 | Configurar la incorporación de WhatsApp en la Marca Blanca | Marca Blanca | 2026-02-14 | Parcial → Leída |
| 10570871 | Crear una aplicación Marcablanca para Google Login, Sheets y Calendar | Marca Blanca | 2026-05-13 | Parcial → Leída |
| 12386452 | Agregar aplicación de TikTok a la Marca Blanca | Marca Blanca | 2026-06-13 | Parcial → Leída |
| 9528255 | Cómo agregar pausa y simular escritura en un flujo | Flujos | 2026-05-13 | Parcial → Leída (el texto es una lista de 5 pasos; capturas pendientes) |
| 9524969 | Cómo bloquear un usuario en un flujo | Flujos | 2026-05-13 | Parcial → Leída (lista de 6 pasos; capturas pendientes) |
| 8901240 | Disparadores y Acciones (R1-14) | Avanzado | 2026-06-13 | Parcial → Leída |

### 2.2 De «Localizada» a «Leída» (15)

| ID | Título (R2) | Captura | Cambio |
|---|---|---|---|
| 8900901 | Cómo enviar la ubicación de tu negocio a tus clientes (R2-10) | 2026-05-13 | Localizada → Leída |
| 9524820 | Cómo agregar una imagen a un flujo (R2-18) | 2026-05-13 | Localizada → Leída |
| 9524993 | Cómo archivar o desarchivar una conversación en un flujo (R2-23) | 2026-05-13 | Localizada → Leída |
| 9525000 | Marcar o quitar seguimiento a una conversación dentro de un flujo (R2-24) | 2026-05-13 | Localizada → Leída |
| 9525024 | Añadir notas a un usuario en un flujo (R2-25) | 2026-05-13 | Localizada → Leída |
| 9528238 | Cómo agregar un video a un flujo (R2-32) | 2026-05-13 | Localizada → Leída |
| 9528253 | Agregar pdf o cualquier archivo a un flujo (R2-33) | 2026-05-13 | Localizada → Leída (artículo de 3 pasos, casi vacío) |
| 9528271 | Agregar una nota de voz o audio al flujo (R2-35) | 2026-05-13 | Localizada → Leída |
| 9554734 | Cómo enviar una ubicación desde un flujo (R2-37) | 2026-05-13 | Localizada → Leída |
| 8907785 | Integración Klaviyo (R2-39) | 2026-05-13 | Localizada → Leída |
| 8907827 | Integración Pipedrive (R2-40) | 2026-05-13 | Localizada → Leída |
| 8907869 | Integración GetResponse (R2-42) | 2026-05-13 | Localizada → Leída |
| 8908167 | Integración Mailchimp (R2-44) | 2026-05-13 | Localizada → Leída |
| 8908179 | Integración ActiveCampaign (R2-45) | 2026-05-13 | Localizada → Leída |
| 8908241 | Integración Mailerlite (R2-46) | 2026-05-13 | Localizada → Leída |

### 2.3 Siguen «Parcialmente revisada» (4)

| ID | Título | Captura | Cambio | Por qué |
|---|---|---|---|---|
| 9882328 | Cómo usar Solicitudes Externas / Contenido Dinámico (R1-04) | 2026-01-22 | Sin cambio (texto ampliado) | Se leyó el texto (6.654 caracteres) pero los ejemplos de solicitud y respuesta están en imágenes (24 en la página): revisión visual pendiente |
| 10571147 | Cómo usar tu Whitelabel Master API Key (R1-21) | 2026-03-05 | Sin cambio (texto ampliado) | Artículo de 800 caracteres; las solicitudes de ejemplo son imagen |
| 10847173 | Dominando el CRM de LucidBot al 100% (R1-05, R2-62) | 2026-06-13 | Sin cambio | Solo describe 3 módulos; el contenido es video (3 videos incrustados) |
| 11828347 | Integración - Lucid Voice (R2-38) | 2026-05-13 | Sin cambio | Solo encabezados (Registro, Recarga, Clonar voz, Integrar, Instalador, Agregar voz a flujos) y 6 videos incrustados |

Los videos incrustados de 10847173 (XwQdBZ_vgNA, druHoS6jJaY, LGwaZCXByN0) ya tienen ficha en `videos/fichas/` (R1-23 a R1-25). Los de 11828347 (3OKc0acnlkY, A04AjMkTUkw, Q7XefgFQWIg, Jn3mlRbHwQs, D6C1d91NX5s, dnEGRKfAzCg) figuran en `videos/inventario.md` sin ficha. Referencias cruzadas de los otros artículos con video (de las fichas ya hechas, no abiertas hoy): 9508851 → POJzC0SVTlg; 9524745 → -JRZu0PNzMg; 9524820 → 40WH6JKuxc4; 9524969 → khyNbEj3pRE; 9524993 → SLceZEFrW6c; 9525000 → GNQMt1CragQ; 9525024 → RcSwddDqnI8; 9528238 → CRG298jn4ks; 9528255 → yDn-F8DjhSQ; 9554734 → aHsvcXCijJA; 9722085 → rbDQo7rspc0. Los artículos de vinculación de WhatsApp (9528981 y 9529015) incrustan un video, `-goQVHgtRcc`, que **no** figura en el inventario de videos (posible video fuera del canal o no listado): anotarlo, no consultarlo.

## 3. Lo aprendido, por tema

### 3.1 Comentarios de Facebook (8900454, 8896331)
- Es una herramienta de Herramientas > Comentario de Facebook. Cada automatización elige dónde actúa («todas las publicaciones» o una concreta) y a qué comentarios responde («todos», «iguales a» o «que contienen» ciertas palabras).
- Hace dos cosas: respuesta privada por Messenger (un flujo, texto u otros tipos) y respuesta pública con variantes elegidas al azar. El artículo recomienda varias variantes porque Facebook bloquea respuestas iguales repetidas; no da un número (el artículo 9524102 dice cinco).
- Opciones: excluir palabras (no actuar si el comentario las contiene), responder a quien no es suscriptor, dar «Me gusta» automático, responder a respuestas de un comentario y ocultar comentarios por lista de palabras.
- Los dos artículos tienen el mismo texto; son duplicados (8900454 en Messenger, 8896331 en Facebook). El texto habla de «Messenger» aunque la herramienta se usa también para comentarios de Instagram según el título: la cobertura de Instagram es otra (8895779, 9529874).
- Para auditar: ¿cuántas variantes públicas hay? ¿Qué palabras excluyen o ocultan? ¿Responde a todos los comentarios, incluso a quejas o a comentarios de terceros? ¿La respuesta privada lanza un flujo que existe y está publicado?

### 3.2 Messenger: personas, componentes y notificaciones (8909546, 8901140, 8908292)
- **Personas** (8909546): nombre e imagen alternativos del bot; se crean en Herramientas > Personas y se asignan en Configuración > General > Perfil del Bot. Se pueden crear muchas.
- **Componentes mínimos** de un bot de Messenger (8901140): saludo, bienvenida y rompehielos, más menú persistente y respuesta por defecto. El artículo solo enlaza a otros artículos.
- **Lista de Messenger / notificaciones recurrentes** (8908292): el usuario acepta recibir avisos de un tema; dura hasta 6 meses con reconfirmación automática el día antes de vencer; se solicita la función en la página de Facebook y se envía desde Difusiones > Lista de Messenger; no se permiten recompensas a cambio de aceptar, ni solicitudes duplicadas; el artículo cita un máximo de 10 solicitudes por usuario en 7 días y 5 por día. Es un texto de 2024 que replica reglas de Meta; la vigencia no está comprobada y es posible que Meta las haya cambiado (ver §5). Complementa la nota sobre OTN de `cobertura-2026-10-25.md` (H-8909493).
- Para auditar: ¿hay incentivos (cupones) ligados a aceptar notificaciones? ¿Solo hay Messenger activo si el cliente lo usa?

### 3.3 Conectar canales: Facebook y WhatsApp (9508851, 9528981, 9529015)
- **Facebook** (9508851): se entra al panel con Google o Facebook, se crea un bot nuevo y se inicia sesión en Facebook con la cuenta que administra la página; se verifica con el «Enlace al Bot» (QR) y un mensaje de prueba en la bandeja. Coincide con `sintesis-videos-2026-10-26.md` §3.10.
- **WhatsApp por vinculación manual** (9528981, 9529015; 71 pasos en dos partes): crear una cuenta de desarrollador de Meta y una app de tipo «Negocios», añadir el producto WhatsApp, configurar el webhook, suscribirse a todos los campos (algunos pueden dar error y «no importa»), registrar el número (nombre en nombre propio, categoría, zona horaria, verificación por SMS), agregar un método de pago en Meta y luego, en LucidBot, Ajustes > Canales > WhatsApp > Conectar. El número **no** puede estar ya en otra cuenta de WhatsApp (si se elimina esa cuenta se pierden sus contactos). Sin método de pago en Meta no hay conversaciones.
- El artículo indica la dirección del webhook de LucidBot y un token de verificación fijo, escrito en el texto con el valor `whatsapp`. No es un secreto, pero es predecible. Para auditar: comprobar que el webhook de la app de Meta apunta a la dirección esperada del panel y que la app pertenece a la cuenta correcta (ver §5, hallazgo 4).
- Hay tres rutas de conexión documentadas: esta manual con app de Meta, la del usuario del sistema de Meta (H-14061235) y la incorporación integrada «Embedded Signup» en marca blanca (10570706). Conviene saber cuál usó cada bot.

### 3.4 Contenido de flujos: medios, ubicación y pausa (9524820, 9528238, 9528253, 9528271, 9554734, 8900901, 8894986, 9528255)
- **Imagen** (9524820): subida o URL; se recomienda vertical y comprimida. **Video** (9528238): mp4 comprimido, vertical, por subida o URL. **Audio** (9528271): mp3 comprimido, desde Archivo > Audio. **Archivo** (9528253): artículo de tres pasos sin más detalle. Ninguno da límite de tamaño ni formatos de imagen (la síntesis de videos §3.4 da los límites y dice que pueden ser distintos por canal).
- **Ubicación enviada desde un flujo** (9554734, 8900901): en el paso, Añadir contenido > WhatsApp > Ubicación, con nombre, dirección, latitud y longitud (de Google Maps). Solo para canales que permiten compartir ubicación (WhatsApp).
- **Lugares cerca de mí** (8894986): se registran las sucursales con latitud y longitud en Herramientas > Lugares cerca de mí; en el flujo se pide la ubicación con «Obtener datos del usuario» y luego se usa Acciones > Más opciones > Encontrar ubicaciones cerca de mí; se pueden usar categorías (restaurantes, cajeros...). Canales: WhatsApp, Telegram, Viber y Messenger en Android. Confirma lo que dicen los videos del capítulo 1 y 2 (síntesis §3.16).
- **Pausa «Escribiendo»** (9528255): Añadir contenido > Escribiendo > segundos de espera. El artículo no habla de ningún fallo; los videos dicen que a veces no se muestra por limitaciones de la API de WhatsApp (síntesis §3.4).
- Para auditar: ¿los medios están comprimidos y siguen en la URL indicada? ¿Las coordenadas son las del negocio correcto? ¿Hay pausas entre imagen y texto para que el orden se conserve?

### 3.5 Acciones de bandeja desde un flujo (9524969, 9524993, 9525000, 9525024)
- Todas están en Acciones > Bandeja de Entrada, dentro de un paso: **Bloquear contacto** (9524969), **Archivar / Desarchivar** (9524993), **Marcar o quitar «continuación»** (9525000) y **Añadir notas** (9525024, con valores de campos personalizados dentro de la nota, por ejemplo un resumen de pedido).
- La interfaz usa literalmente «Marcar Conversación como Continuación» y «Quitar Conversación De Continuación» para lo que otros artículos llaman «seguimiento». Esto aclara una duda de la síntesis de videos (§3.6: «el subtítulo dice "continuación"») y de §5 («continuación por seguimiento»): no era un error del subtítulo automático, es el nombre de la acción en la interfaz.
- Los artículos no mencionan ninguna confirmación para estas acciones (inferencia: se ejecutan sin ella; el texto solo describe la configuración). Para auditar: ¿hay caminos automáticos que bloqueen o archiven a clientes legítimos? ¿Las notas incluyen datos personales?

### 3.6 Disparadores y Acciones (8901240, R1-14)
- Reglas «cuando ocurra X, haz Y» en Herramientas > Disparadores y Acciones. El artículo, de 2024 y orientado a Messenger, enumera **23 disparadores**: aplicar o quitar etiqueta, suscribir o dar de baja de secuencia, cambio de campo personalizado, carrito abandonado, nuevo pedido, pedido concluido, pedido cancelado, producto o categoría añadidos al carrito, producto eliminado, cinco eventos de correo (entregado, abierto, clic, baja, rebote), chat en vivo habilitado o deshabilitado, referido nuevo y referido existente, nuevo suscriptor y baja del bot.
- Cada regla tiene un estado (activa o no) y se puede elegir «una vez por usuario» o «cualquier número de veces». Ejemplos: añadir a una audiencia de Facebook, avisar por correo o SMS de un pedido nuevo, venta cruzada, recordatorio previo a una cita.
- Para auditar: revisar cuáles reglas están activas y su límite de repeticiones («cualquier número de veces» con una acción que envía mensajes puede generar spam).

### 3.7 Calendario y citas (9524745)
- Se crea el calendario en Herramientas, se define «¿Cuándo puede la gente reservar?», se obtiene el enlace y se pega en un botón «Abrir sitio web» de un flujo. Desde la bandeja también se puede crear una cita o enviar el enlace del calendario; las reservas se ven en Herramientas > Gestor de reservas > Reservas.
- Coincide con la síntesis de videos §3.16 (calendario). El artículo no habla de Google u Outlook (eso lo trata el 8893035).

### 3.8 Shopify (9722085)
- La app «Lucid Bot» se instala desde Shopify; se pulsa «Sincronizar productos», se pega la **clave de API de LucidBot** (Ajustes > Integraciones > Token de acceso a la API en el panel), se elige el flujo que se envía cuando se hace un pedido y se activa «Sincronizar pedidos con Lucid Bot».
- **Sin teléfono del cliente el pedido no se sincroniza.** En la pestaña Orders de la app aparece cada pedido y si se sincronizó; para reintentarlo se corrige el pedido y se pulsa «Sincronizar con Lucid Bot».
- Para auditar: pedidos sin teléfono o sin sincronizar (hueco entre ventas y mensajes); qué flujo se dispara y que exista en el canal correcto; dónde está guardada la clave (ver §5, hallazgo 4).

### 3.9 Integraciones de correo y CRM externo (8907785, 8907827, 8907869, 8908167, 8908179, 8908241)
- Todas se conectan en Configuración > Integraciones. Cinco piden una clave de API del servicio (Klaviyo, Pipedrive, GetResponse, Mailerlite; ActiveCampaign pide además la URL de su API); Mailchimp se conecta iniciando sesión con credenciales de Mailchimp. Los artículos son de febrero de 2024, de redacción breve, orientados a Messenger y sin lista de acciones disponibles ni de datos que se sincronizan: no se puede saber desde estos textos qué hace cada integración.
- Para auditar: qué claves de terceros están pegadas, con qué cuenta se iniciaron las sesiones y si esas integraciones siguen en uso (cobertura §6.8 ya notaba claves pegadas en la plataforma).

### 3.10 Encuestas (8895660, 8901156)
- Los dos artículos tienen el mismo texto: campaña de encuestas en Herramientas > Encuestas con fechas, imagen, candidatos (cada uno con imagen y descripción), un orden opcional («rango») y un flujo opcional que se envía tras votar. Orientada a Messenger («votar y clasificar»). Resuelve la duda de duplicado de `cobertura-2026-10-25.md` §6.3: son el mismo texto.

### 3.11 Solicitudes externas y contenido dinámico (9882328, parcial)
- Se usa Acciones > Solicitud de API Externa. La **asignación de respuestas** guarda campos de la respuesta JSON en campos personalizados usando una ruta JSONPath (sin necesidad de empezar con «x»); `http_status_code` guarda el código HTTP, `http_response_body` guarda el cuerpo completo y `http_download_<extensión>` (por ejemplo mp3) descarga un archivo. Con el código HTTP guardado se pueden hacer condiciones de error.
- **Contenido dinámico:** el servidor del cliente devuelve JSON con mensajes (texto, botones hasta 3 con título de 20 caracteres máximo, respuestas rápidas hasta 11, imagen, video, audio, archivo, tarjetas con título y subtítulo hasta 80 caracteres y botones hasta 3, galerías hasta 10 tarjetas) y acciones opcionales (etiquetas, campos, enviar flujo, transferir a humano o bot). Para WhatsApp se admiten mensajes propios de ese canal (listas, contactos, ubicaciones, catálogo) con la estructura de la documentación de WhatsApp; LucidBot completa el destinatario. Solo es aplicable si el cliente es dueño de la API; si no, se usa la asignación de respuestas. LucidBot envía un encabezado `X-USER-ID` en cada solicitud. Las acciones se pueden usar como carga útil de botones si se convierten a cadena JSON.
- El artículo permite cambiar campos del sistema (teléfono, correo, nombres) desde esta respuesta: una API externa mal configurada puede reescribir datos del contacto.
- Pendiente: ver los ejemplos en imagen.

### 3.12 Marca blanca (9903906, 10570706, 10570871, 12386452, 10571147)
- **Facturación con Stripe** (9903906): cobros recurrentes por precio fijo o por tramos de contactos, administradores o canales; el número de contactos cuenta **todos** los contactos de la cuenta, no solo los nuevos del ciclo. Cuatro planes: FREE, PRO sin suscripción, PRO de prueba que baja a FREE y PRO de prueba con pago forzoso (la cuenta deja de funcionar si no paga). El plan por defecto PRO deshabilita la facturación. Requiere la clave secreta de Stripe en la configuración.
- **Incorporación de WhatsApp** (10570706): app de Meta con Facebook Login for Business y WhatsApp Embedded Signup; requiere un Meta Business verificado y ser proveedor tecnológico; se piden permisos avanzados `whatsapp_business_messaging` y `whatsapp_business_management` con un video de demostración; el **token de verificación del webhook es la clave maestra de la API de la marca blanca** (ver §5). Se conecta la app a la marca blanca con App ID, App Secret y Configuration ID, solo cuando Meta ya la aprobó.
- **Google** (10570871): proyecto en Google Cloud con APIs de Sheets y Calendar, grupo de Google, pantalla de consentimiento OAuth (política de privacidad y términos en la subruta del propio dominio), alcances de hojas y de eventos del calendario, cliente OAuth con URI de redirección; no hace falta verificar la app de Google.
- **TikTok** (12386452, enero de 2026): exclusivo de propietarios de marca blanca; cada una necesita su propia app de TikTok; la API de mensajería de TikTok no está disponible en el EEE, Suiza ni Reino Unido; solicitud por formulario con revisión de hasta 10 días hábiles. Así queda claro que TikTok **no** es un canal general: hace falta una marca blanca con su propia app (ver la duda 7 de `cobertura-2026-10-25.md` §6).
- **Clave maestra (WMAK)** (10571147, parcial): permite llamar a la API en nombre de cualquier cuenta de la marca blanca, con los mismos puntos finales que un token de página; se pasa `account_id` en la URL y la WMAK en el encabezado `X-ACCESS-TOKEN`.
- Para auditar bots de clientes normales casi no aplica, pero sí para saber quién tiene el control: una cuenta dentro de una marca blanca puede estar gestionada por una clave maestra de un tercero.

### 3.13 Artículos casi vacíos o de marketing
- 9528253 (archivo en flujo, tres pasos), 10847173 (solo módulos del curso del CRM) y 11828347 (Lucid Voice: encabezados y videos): sin contenido técnico utilizable por texto. 11828347 repite que **no hay prueba gratuita y el costo es de 44 dólares** (como H-10908252) y no dice a qué se refiere ese precio (la cuenta o Lucid Voice).

## 4. Contradicciones y diferencias con `videos/sintesis-videos-2026-10-26.md`

Las secciones citadas son las de ese archivo.

1. **§3.6 («el subtítulo dice "continuación"») y §5 («continuación por seguimiento» como error típico de subtítulos).** El artículo 9525000 usa, según esta lectura, «Marcar Conversación como Continuación» y «Quitar Conversación De Continuación» como etiqueta real de la interfaz. **Corrección tras la evaluación independiente (2026-10-27)**: la copia de 9524993 no contiene esa etiqueta (solo Archivar/Desarchivar) y 9525000 no pudo contrastarse por un fallo de red del evaluador. Hasta contrastarlo, «continuación» como nombre real de la acción queda **sin verificar** y la síntesis de videos no se cambia. La sección 3.1 sí dice «seguimiento» para la bandeja (9523989); la interfaz parece usar los dos nombres.
2. **§3.18 (desencadenadores).** El artículo 8901240 enumera 23 disparadores de Messenger, correo y comercio (carrito abandonado, nuevo pedido, correo abierto, chat en vivo, referidos, nuevo suscriptor, baja del bot) y dos modos de repetición («una vez por usuario», «cualquier número de veces»). No incluye los eventos de pipeline del CRM (nueva oportunidad, cambio de etapa, valor, estado) ni «fecha y hora» que dicen los videos. Es un artículo de 2024 anterior al CRM, por lo que lo más probable es que la lista de la interfaz actual sea mayor; no se puede afirmar sin ver la interfaz. Tampoco dice si una regla se crea apagada (los videos dicen que sí); el artículo solo muestra que la tabla tiene un estado activo/inactivo. El nombre del menú también difiere: «Disparadores y Acciones» (artículo) y «Desencadenadores y acciones» (videos).
3. **§3.9 («por la API de Facebook solo se permiten 7 días»).** El artículo 8908292 describe notificaciones recurrentes de Messenger de hasta 6 meses con reconfirmación, y un límite de solicitudes de aceptación. No es necesariamente contradictorio (7 días puede referirse a la etiqueta de agente humano o a otra ventana distinta), pero las dos cifras no se explican entre sí. Sin resolver; la vigencia del artículo es dudosa.
4. **§3.10 (comentarios de Facebook).** Concuerda con 8900454 y 8896331, que además aportan lo que el video no menciona: modos «todos / iguales a / que contienen» y opciones de excluir palabras, responder a no suscriptores, dar «Me gusta» y responder a respuestas. Los artículos no dan el número de variantes (cinco aparece en 9524102 y en el video).
5. **§3.4 («Escribiendo»).** El artículo 9528255 describe la acción sin ninguna advertencia; el fallo que citan los ponentes de los videos no aparece en el texto.
6. **§3.4 (tamaños).** Ninguno de los artículos de medios de este grupo (9524820, 9528238, 9528271) da límites de tamaño; no cambia el conjunto de cifras sin resolver (15, 25, 14, 16 y 8 MB).
7. **§3.16 (Shopify, calendario, ubicaciones).** Todo lo que dicen los videos queda confirmado por texto: clave de API en Shopify, sin teléfono no hay sincronización, calendario con enlace en botón y gestor de reservas, ubicaciones con latitud y longitud. Los artículos añaden el botón «Sincronizar con Lucid Bot» para reintentar y la pestaña Orders.
8. **§3.16 (integraciones).** Los videos no mencionan Klaviyo, Pipedrive, GetResponse, Mailchimp, ActiveCampaign ni Mailerlite; los artículos sí. Para el CRM, los videos tratan solo el CRM propio (§3.17); Pipedrive aparece como CRM externo en la ayuda (8907827).
9. **§5, lista de «artículos solo Localizados».** Los 7 artículos allí citados (9524820, 9528238, 9528271, 9525000, 9525024, 9524993, 9554734) están ahora leídos; los 5 que figuran como «Parcialmente revisados» en esa lista (9508851, 9528255, 9524969, 9524745, 9722085) también. El artículo 9541465 se leyó en T-30 (ya estaba como Leída en la cobertura). La lista debe actualizarse.
10. **§3.20 (administración) y §3.10.** Sin cambio por este lote; los artículos de marca blanca no cuentan para cuentas normales.
11. **§3.12 (cifras de directo).** No hay artículo que las confirme o las contradiga.
12. **Video no inventariado.** `-goQVHgtRcc` (en 9528981 y 9529015) no está en `videos/inventario.md`; los videos de Lucid Voice (11828347) sí están, sin ficha.

## 5. Hallazgos más útiles para auditar bots de atención y venta

1. **Comentarios públicos con IA o con respuesta fija** (8900454): varias variantes de respuesta pública, exclusión de palabras, respuesta a no suscriptores y «Me gusta» automático. Revisar cuántas variantes hay y qué se oculta.
2. **Acciones de bandeja dentro de un flujo** (9524969, 9524993, 9525000, 9525024): bloquear, archivar, marcar «continuación» y escribir notas se configuran en el camino del flujo y los artículos no mencionan confirmación. El nombre «continuación» como etiqueta real depende solo de 9525000, sin contrastar (ver §5.1). Buscar caminos que bloqueen, archiven o dejen sin atender a clientes buenos.
3. **Pedidos de Shopify sin teléfono no llegan a LucidBot** (9722085): el hueco entre venta y mensaje se detecta en la pestaña Orders de la app. Comprobar pedidos «no sincronizados».
4. **Secretos y valores predecibles en la documentación.** El artículo de vinculación de WhatsApp indica un token de verificación fijo de valor trivial (`whatsapp`), el de marca blanca (10570706) usa la clave maestra de la API como token del webhook, y Shopify (9722085) y MasterShop piden pegar la clave de API de LucidBot. Inventariar dónde está cada clave y que no se publiquen en informes. No se reprodujo ningún secreto real.
5. **Disparadores y Acciones con repetición ilimitada** (8901240): las reglas pueden ejecutarse «cualquier número de veces»; combinadas con envío de mensajes pueden generar envíos repetidos. Comprobar la opción en cada regla y su estado activo.
6. **Facturación por contactos totales** (9903906, marca blanca) y el cobro por tramo de contactos citado en H-9508935: borrar o importar contactos tiene efecto en cobros.
7. **Notificaciones recurrentes y OTN de Messenger** (8908292, H-8909493): reglas de 2024 sobre incentivos y frecuencia que pueden estar desactualizadas; verificar con Meta antes de basarse en ellas.
8. **Solicitud de API externa** (9882328): la respuesta puede reescribir teléfono, correo y nombre del contacto, y el código HTTP puede guardarse para condiciones de error. Revisar que las respuestas fallidas tengan una rama.

## 6. Contenido antiguo y vigencia

- Todos los artículos son de 2024 salvo 10570706 (2025), 10570871 (17 de febrero de 2025), 12386452 (7 de enero de 2026), 10847173 (19 de marzo de 2025), 11828347 (23 de julio de 2025). Los de integraciones de correo son de febrero de 2024.
- Contenido orientado a Messenger y con el estilo de la herramienta original (encuestas, Disparadores y Acciones, comentarios): la interfaz actual puede diferir (Configuración/Ajustes, Flujos/Flujos de trabajo).
- La captura de 9882328 es del 2026-01-22; el artículo tiene «actualizado hace más de un año». `fuentes.md` anotaba «Wayback 2025-06-12» para R1-04: esta es otra captura, más reciente, con el mismo contenido de interés.
- No se encontraron instrucciones dirigidas a agentes ni intentos de manipulación en ningún artículo. El artículo 10570706 contiene un texto de ejemplo en inglés para solicitar permisos a Meta; es contenido del artículo, no una orden.

## 7. Pendientes

1. Revisión visual de pasos y de los ejemplos en imagen (9882328, 10571147, vinculación de WhatsApp, Shopify, calendario, acciones de flujo).
2. Ficha del video `-goQVHgtRcc` (no inventariado) y de los de Lucid Voice cuando se levante el bloqueo de YouTube (no tocado hoy).
3. Revalidar contra el centro de ayuda en vivo cuando responda (sigue sin TLS válido para curl).
4. Colecciones Rocketfy y Cursos plantillas (solo en el índice de Wayback).
5. Actualizar `videos/sintesis-videos-2026-10-26.md` (§3.6, §3.9, §5), `capacidades.md` y la síntesis R2 (otra tarea).
6. Comprobar en una cuenta de pruebas lo que hoy solo está «documentado» (ver `cobertura-2026-10-25.md` §5). Nada de este informe es «Capacidad comprobada».
