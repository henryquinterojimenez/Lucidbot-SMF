# Auditoría del centro de ayuda público (ayuda.lucidbot.co/es), 2026-11-14

- **Cliente:** común (sin datos de clientes). **Plataforma:** LucidBot (lucidbot.co; no Lucidchart, Lucidspark ni Lucide.ai).
- **Encargo:** revisar cada subpágina de `https://ayuda.lucidbot.co/es` y validar si falta algo en la base de conocimiento.
- **Método:** solo lectura de páginas públicas (GET). Sin sesión, sin formularios, sin llamadas a la API. Los HTML se bajaron a una carpeta temporal fuera del repositorio.
- **Novedad frente a lo anterior:** el dominio **responde de nuevo**. Hasta el 2026-10-27 todo se leyó en copias de Wayback (`fuentes.md`, advertencia 1). Esta es la primera comprobación en vivo.
- **Ninguna capacidad comprobada.** Todo sigue siendo «documentado». No se cambió ningún estado a «Capacidad comprobada».

## 1. Total de páginas del sitio

| Concepto | Cifra |
|---|---|
| Artículos publicados (idioma `es`) | **195** |
| Colecciones listadas en la portada | **24** |
| Colección adicional oculta (no sale en portada ni en el sitemap, pero carga): «Cursos - Complementarios» (`11974329`) | 1 (contiene un solo artículo, el 10847173, que ya está en la colección «Cursos - Lucid Bot») |
| Entradas del sitemap | 219 (195 artículos + 24 colecciones) |
| Otros idiomas | `/en/` y `/pt-BR/` responden 200 pero muestran «Centro de ayuda vacío» (sin artículos ni colecciones) |

Ningún artículo está en dos colecciones a la vez dentro de las 24 de la portada (24 colecciones, 195 asignaciones, 195 artículos únicos).

## 2. Cómo se obtuvo el inventario y por qué se cree completo

1. `https://ayuda.lucidbot.co/sitemap.xml` existe (HTTP 200, 36 KB, 219 URL con `lastmod`).
2. Se recorrieron además la portada `/es` y **cada una de las 24 colecciones**, extrayendo los enlaces a artículos. La unión da 195 artículos; coincide exacto con los 195 del sitemap (ningún artículo en colecciones que falte en el sitemap, ni al revés).
3. Se descargó y se leyó el texto de los 195 artículos (HTTP 200 en todos). Los 195 tienen etiqueta `<article>`; 14 tienen menos de 300 caracteres de texto (casi todo es captura o video).
4. La fecha «Actualizado el…» que muestra cada artículo coincide con el `lastmod` del sitemap en los 195 casos; por tanto el `lastmod` es fiable.

**Por qué se cree completo:** dos fuentes independientes (sitemap y colecciones) dan el mismo conjunto. **Qué podría faltar:** (a) colecciones ocultas como `11974329`, que no salen en la portada ni en el sitemap (esa se encontró por el registro anterior; otras con ID desconocido no se pueden descubrir); (b) borradores o artículos de acceso restringido; (c) las colecciones «Rocketfy» y «Cursos plantillas», que solo aparecían en el índice de Wayback: no están en la portada en vivo ni en el sitemap (no se probaron IDs); (d) el contenido en imágenes y videos (1.744 imágenes en 180 artículos; el texto de las capturas no se leyó).

## 3. Cruce con la base de conocimiento

La base tenía **196** artículos registrados (`fuentes.md`, `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md`, síntesis R1/R2). El sitio tiene 195. Diferencia: 1 retirado (10908328).

| Clasificación | Artículos | Detalle |
|---|---|---|
| Ya leído y vigente (mismo título y misma fecha que la copia leída) | **185** | Título (por el slug de la URL) y fecha de actualización iguales a los registrados; en 114 casos la fecha exacta propia coincide con la viva. En los demás, la fecha viva es anterior a las copias de Wayback leídas (2025-05 en adelante). Ojo: «vigente» se verificó por título y fecha, no con una comparación del texto completo contra la copia archivada. |
| Leído pero con parte solo visible en imagen o video (sin cambio) | **4** | 9882328, 10571147, 10847173, 11828347: siguen «Parcialmente revisada». |
| Registrado pero no leído (Pendiente de acceso) | **4** → 0 | 9524001, 9922486 y 9508954 (404 en Wayback) y 9824180 (cuerpo vacío). Hoy: los tres primeros se leyeron enteros (ver §4); el cuarto es solo un video. |
| Leído pero con cambios visibles | **2** | 9800935 «Campos del sistema» (act. 2026-07-10; copia leída 2025-06-12) y 8908026 «Documentación de la API» (act. 2026-05-25; copia leída 2026-03-05). |
| No registrado | **0** | Los 195 estaban registrados. |
| Total | **195** | 185 + 4 + 4 + 2 |
| Registrado y ya no existe | **1** | 10908328 «Integración - Dropi V2» (404; fuera del sitemap y de la colección Dropi). |

Nota de método: las 4 filas «Pendiente» pasan a estas categorías tras el trabajo de hoy: 3 a «Leída (en vivo)» y 1 a «Parcialmente revisada». En la tabla de arriba se cuentan en «registrado pero no leído» porque así llegaron al cruce.

## 4. Añadido hoy (todo en `fuentes.md`, sección «Fuentes actualizadas el 2026-11-14»)

Leídos enteros en vivo (capturas sin ver):

- **9524001** «Cómo asignar una conversación a un administrador desde la bandeja de entrada» (Inbox; 2024-06-25). Tres pasos: ir a `panel.lucidbot.co`, abrir «Inbox», en la conversación elegir «Asignada a» y escoger el nombre del administrador. Es la versión de bandeja de 8897705 y 9528073 (esta última, dentro de un flujo), ya leídos; no aporta una capacidad nueva.
- **9922486** «Qué son y cómo uso los POST ID de los anuncios de Facebook» (Tips y trucos). El POST ID se obtiene en el administrador de anuncios de Meta (Anuncios, Editar, último número largo del enlace). **No aparece en LucidBot hasta que al menos un usuario llega desde el anuncio.** Se usa creando una **condición** con el campo «Enlaces de punto de entrada» + «Es» + el POST ID; junto al ID se ve cuántos usuarios entraron por ese anuncio; se pueden seleccionar varios POST ID de un mismo producto y enviarlos a un mensaje inicial o a un flujo concreto. Es útil para auditar segmentación por anuncio (enlaza con 9824180 y con `last_ad`).
- **9508954** «Definir una espera en un flujo para continuar» (duplicado antiguo del 9524910). Paso «Esperar»: duración (segundos, minutos, horas o días), fecha y hora específica o campo personalizado de fecha, y un **intervalo de tiempo** para continuar solo en horarios definidos. Coincide con 9524910 ya leído.

Parcialmente revisada:

- **9824180** «Cómo enviar un mensaje inicial de tus productos usando POST ID» (act. 2024-09-04): el cuerpo es un único video de YouTube (`Qc5MtiwvpN0`) más la descripción «En esta guía… enviar un mensaje inicial de tu producto usando las aplicaciones de LucidBot». **Sin transcripción: no se afirma nada de lo que dice el video.**

Cambios registrados:

- **9800935** «Campos del sistema»: lectura en vivo y addendum en `sintesis-plataforma-api-crm.md` (campos nuevos; ver §5).
- **8908026** «Documentación de la API»: texto actual = enlace a `panel.lucidbot.co/api/swagger/` y a `/api/swagger/tools`; sin contradicción con R1-03 (la fecha cambió, el contenido de interés no).
- **Revalidación general:** los 195 artículos y las 24 colecciones se registran como «revalidados en vivo el 2026-11-14 por título y fecha». El estado de los 185 «vigentes» no cambia (siguen «Leída (archivo)»).

También se actualizaron las cifras de `fuentes.md` (Leída 227 → 230; Parcialmente revisada 13 → 14; Pendiente de acceso 8 → 4; total 255) y la advertencia 1.

## 5. Hallazgos que contradicen o corrigen lo que ya teníamos

1. **«Centro de ayuda caído».** Ya no: responde por HTTPS (sitemap, portada, colecciones y artículos). Las copias de Wayback fueron fieles en lo revisado.
2. **196 artículos únicos → 195 en vivo.** El retirado es 10908328 «Integración - Dropi V2». `cobertura-2026-10-25.md` decía que la colección Dropi listaba 2 artículos; hoy lista 1 (10136038). La afirmación de que Dropi V2 es «de los más recientes» queda sin respaldo vigente; su lectura archivada se conserva pero no se puede reconfirmar. Las fichas de video y `ecosistema/` que citan «Dropi V2» se refieren a un artículo que hoy no existe.
3. **Artículos «404 en Wayback» que existen en vivo:** 9524001, 9922486 y 9508954. Con esto no queda ningún artículo en «Pendiente de acceso» en el centro de ayuda.
4. **Idiomas.** Se registró que solo existía español y que `/en/` y `/pt-BR/` daban 404. En vivo ambas rutas responden 200 pero **vacías** («Centro de ayuda vacío»). Conclusión práctica: no hay contenido en otros idiomas.
5. **Campos del sistema (9800935), cambios desde la copia leída:** hoy hay campos que la síntesis no tenía, entre ellos `ai.queued.messages`, `last_ctwa`, `locale2`, `timezone_name`, `current_user_time`, `inbox_link`, `fb_chat_link`, `webchat`, `me`, `viber_bot_username`, `booking_calendar`, `total_new_tagged`, `total_tagged`, `order_date_utc`, `product_quantity`. Ya estaban `consecutive_failed_reply`, `user_hash`, `last_call_recorded`, `last_user_note`, `user_external_id`, `last_story_id`. El artículo sigue listando `{{api_key}}` como campo de cuenta (no se reprodujo ningún valor). Corregido en `sintesis-plataforma-api-crm.md`.
6. **Colección «Cursos - Complementarios» (`11974329`):** `cobertura-2026-10-25.md` decía que no era visible en la portada. Se confirma: no está en la portada ni en el sitemap, pero **carga** (HTTP 200) y su único artículo es 10847173, ya registrado.
7. **Secreto en la ayuda pública (advertencia 6 de `fuentes.md`):** sigue presente. El artículo 9534417 «Integrar Google Gemini» aún muestra en texto plano lo que parece una clave de Google (el patrón `AIza…` aparece 1 vez). No se reproduce. Sigue pendiente la decisión de Henry sobre avisar a LucidBot.
8. **Instrucciones dirigidas a agentes:** no se encontró ninguna en los 195 artículos.

## 6. Pendiente, con motivo

| Qué | URL / ID | Motivo |
|---|---|---|
| Ejemplos en imagen de solicitudes externas | 9882328 | Los ejemplos de solicitud y respuesta son capturas |
| Ejemplos de solicitud con la WMAK | 10571147 | Capturas |
| Curso del CRM (3 módulos) | 10847173 (también en `11974329`) | Casi todo es video, sin transcripción |
| Lucid Voice (tutorial) | 11828347 | Casi todo es video, sin transcripción |
| Video del mensaje inicial con POST ID | 9824180 (`youtube.com/watch?v=Qc5MtiwvpN0`) | Video sin transcripción; podría pasarse por el flujo de videos (`videos/`) |
| Contenido de capturas de los 195 artículos | todo el sitio | 1.744 imágenes en 180 artículos; no se pueden leer |
| Comparación de texto completo viva vs. archivada de los 185 «vigentes» | los 185 | No se hizo; se verificó por título y fecha. Los textos vivos quedaron en una carpeta temporal fuera del repositorio |
| Colecciones «Rocketfy» y «Cursos plantillas» | sin ID | Solo en el índice de Wayback; no aparecen en la portada ni en el sitemap |

No se dejó ningún artículo sin leer por exceso de volumen: el cruce encontró 0 artículos no registrados, de modo que no hizo falta priorizar.
