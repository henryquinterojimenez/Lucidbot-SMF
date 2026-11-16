# Inventario de fuentes de LucidBot

Consulta: 2026-10-23; ampliado el 2026-10-24 (tienda, herramientas y variantes de Swagger) y el 2026-10-25 (cobertura del centro de ayuda, prefijo H). Las filas completas (título, URL, tema, fecha, versión, estado) están en la tabla «Inventario» de cada síntesis. Aquí solo van el índice y la cobertura, para no duplicar.

| Prefijo | Archivo | Alcance | Fuentes |
|---|---|---|---|
| R1 | `sintesis-plataforma-api-crm.md` | Sitio, portada de ayuda, API, solicitudes externas, CRM, YouTube, Skool | 27 |
| R2 | `sintesis-flujos-integraciones-ia.md` | Colecciones Flujos, Integraciones, OpenAI, Cursos complementarios | 64 |
| S | `api-swagger.md` + `especificaciones/` + `swagger-variantes.md` | Swagger de plataforma y de herramientas, y variantes de marca blanca (S-06 a S-10) | 10 |
| T | `tienda-y-herramientas.md` | Tienda de plantillas (`panel.lucidbot.co/store`) y `herramientas.lucidbot.co` | 9 |
| V | `videos/` (fichas, inventario y síntesis) | Videos del canal analizados con Watch, solo transcripción: V-01 ss3yKhsmuqM y V-02 82yhOAu6eNQ (el curso PuAodKZy2Vk es R1-08) | 2 |
| H | `cobertura-2026-10-25.md` | 20 índices de colección (H-IDX-01 a H-IDX-20) y 123 artículos del centro de ayuda leídos el 2026-10-25 (el detalle de cada artículo H-<id> está en la sección 2.3 de ese archivo) | 143 |

## Cobertura real

Cifras vigentes tras la auditoría del centro de ayuda en vivo (2026-11-14, `auditoria-centro-ayuda-2026-11-14.md`); antes, tras T-20261027-03 (2026-10-27): Leída 227 · Parcialmente revisada 13 · Localizada 7 · Pendiente de acceso 8. Antes de T-20261027-03 (tras T-30): Leída 192 · Parcialmente revisada 33 · Localizada 22 · Pendiente de acceso 8 · Capacidad comprobada 0 (total 255). Antes de T-30: Leída 172 · Parcialmente revisada 48 · Localizada 27 · Pendiente de acceso 8.

| Estado | R1 | R2 | S | T | V | H | Total |
|---|---|---|---|---|---|---|---|
| Leída | 14 | 62 | 9 | 3 | 0 | 143 | **230** |
| Parcialmente revisada | 7 | 2 | 0 | 2 | 2 | 1 | **14** |
| Localizada | 5 | 0 | 1 | 1 | 0 | 0 | **7** |
| Pendiente de acceso | 1 | 0 | 0 | 3 | 0 | 0 | **4** |
| Capacidad comprobada | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| **Total** | 27 | 64 | 10 | 9 | 2 | 143 | **255** |

Centro de ayuda (195 artículos en vivo el 2026-11-14 + 1 retirado, 10908328 = 196 registrados): Leída 191 · Parcialmente revisada 5 · Localizada 0 · Pendiente de acceso 0 · Capacidad comprobada 0 (el retirado cuenta como Leída, archivo). Detalle en `cobertura-2026-10-27.md` y `auditoria-centro-ayuda-2026-11-14.md`.

T-20261027-03 (2026-10-27, copias archivadas de Wayback; el centro de ayuda en vivo falló otra vez por TLS en 1 intento, `SEC_E_ILLEGAL_MESSAGE`): 35 artículos pasan a Leída (texto completo; capturas sin ver): 20 desde Parcialmente revisada (los 17 H restantes, más R1-14 [8901240], R2-22 [9524969] y R2-34 [9528255]) y 15 desde Localizada (R2-10, 18, 23, 24, 25, 32, 33, 35, 37, 39, 40, 42, 44, 45, 46). Siguen Parcialmente revisada 9882328 (R1-04) y 10571147 (R1-21) por ejemplos en imagen, y 10847173 (R1-05/R2-62) y 11828347 (R2-38) por ser casi todo video. Nada pasa a Capacidad comprobada.

Nota sobre «Capacidad comprobada»: la columna es 0 porque son fuentes de documentación. Según el encargo de la ronda R-20261025-04, lo único comprobado en una cuenta real es `GET /accounts/me` con HTTP 200 en la cuenta de un cliente; esa prueba ya está registrada en `comprobaciones/2026-10-25-identificar-cuenta.md` y en `capacidades.md` (T-20261025-24).

R1: R1-08 (el curso PuAodKZy2Vk) pasa de Localizada a Parcialmente revisada el 2026-10-24, con transcripción hasta 60:47 y sin imagen. La tabla de `sintesis-plataforma-api-crm.md` conserva su estado original de 2026-10-23. V: los dos videos son «Parcialmente revisada» porque falta la imagen; uno tiene la transcripción completa en español y el otro también, tras descartar una pista en árabe.

T-30 (2026-10-25, copias archivadas de Wayback): 17 artículos H pasan de Parcialmente revisada a Leída (texto completo; capturas sin ver) y 5 artículos R2 de la colección Flujos e Integraciones se leyeron: R2-09, R2-36 y R2-56 pasan de Localizada a Leída; R2-22 y R2-34 pasan de Localizada a Parcialmente revisada (casi sin texto). Las tablas de `sintesis-flujos-integraciones-ia.md` conservan su estado original del 2026-10-23; el estado vigente está aquí y en `cobertura-2026-10-25.md` §2.4.

S: S-05 pasa de Localizada a Leída a través de S-06 a S-09; S-10 (documentación de Chatrace citada en S-08) queda Localizada.

## Fuentes nuevas del 2026-10-25 (prefijo H)

Todas son del centro de ayuda y se leyeron en **copias de Wayback Machine** (2026-03-05 a 2026-06-13) porque el dominio en vivo sigue sin responder (WebFetch y curl, 2026-10-25). Detalle de cada artículo (título, colección, fecha del artículo, estado y resumen) en `cobertura-2026-10-25.md` §2.3.

| ID | Fuente | URL | Estado | Fecha consulta |
|---|---|---|---|---|
| H-IDX-01 | Índice de la colección «Cursos - Lucid Bot» | https://ayuda.lucidbot.co/es/collections/11210708-cursos-lucid-bot | Leída (archivo) | 2026-10-25 |
| H-IDX-02 | Índice de la colección «Messenger» | https://ayuda.lucidbot.co/es/collections/8173843-messenger | Leída (archivo) | 2026-10-25 |
| H-IDX-03 | Índice de la colección «Inbox» | https://ayuda.lucidbot.co/es/collections/8174741-inbox | Leída (archivo) | 2026-10-25 |
| H-IDX-04 | Índice de la colección «Escenciales» | https://ayuda.lucidbot.co/es/collections/8174743-escenciales | Leída (archivo) | 2026-10-25 |
| H-IDX-05 | Índice de la colección «Whatsapp» | https://ayuda.lucidbot.co/es/collections/8174808-whatsapp | Leída (archivo) | 2026-10-25 |
| H-IDX-06 | Índice de la colección «Configuraciones» | https://ayuda.lucidbot.co/es/collections/8175455-configuraciones | Leída (archivo) | 2026-10-25 |
| H-IDX-07 | Índice de la colección «Instagram» | https://ayuda.lucidbot.co/es/collections/8175456-instagram | Leída (archivo) | 2026-10-25 |
| H-IDX-08 | Índice de la colección «Automatizaciones» | https://ayuda.lucidbot.co/es/collections/8175457-automatizaciones | Leída (archivo) | 2026-10-25 |
| H-IDX-09 | Índice de la colección «Herramientas» | https://ayuda.lucidbot.co/es/collections/8175459-herramientas | Leída (archivo) | 2026-10-25 |
| H-IDX-10 | Índice de la colección «Tips y trucos» | https://ayuda.lucidbot.co/es/collections/8175460-tips-y-trucos | Leída (archivo) | 2026-10-25 |
| H-IDX-11 | Índice de la colección «Analitica» | https://ayuda.lucidbot.co/es/collections/8175462-analitica | Leída (archivo) | 2026-10-25 |
| H-IDX-12 | Índice de la colección «Facebook» | https://ayuda.lucidbot.co/es/collections/8204409-facebook | Leída (archivo) | 2026-10-25 |
| H-IDX-13 | Índice de la colección «Ayuda y errores» | https://ayuda.lucidbot.co/es/collections/8537262-ayuda-y-errores | Leída (archivo) | 2026-10-25 |
| H-IDX-14 | Índice de la colección «Onboarding/Primeros pasos» | https://ayuda.lucidbot.co/es/collections/9709567-onboarding-primeros-pasos | Leída (archivo) | 2026-10-25 |
| H-IDX-15 | Índice de la colección «Shopify» | https://ayuda.lucidbot.co/es/collections/10135985-shopify | Leída (archivo) | 2026-10-25 |
| H-IDX-16 | Índice de la colección «MasterShop» | https://ayuda.lucidbot.co/es/collections/10330450-mastershop | Leída (archivo) | 2026-10-25 |
| H-IDX-17 | Índice de la colección «Marca Blanca» | https://ayuda.lucidbot.co/es/collections/10464272-marca-blanca | Leída (archivo) | 2026-10-25 |
| H-IDX-18 | Índice de la colección «Dropi» | https://ayuda.lucidbot.co/es/collections/10564382-dropi | Leída (archivo) | 2026-10-25 |
| H-IDX-19 | Índice de la colección «Triidy» | https://ayuda.lucidbot.co/es/collections/10986851-triidy | Leída (archivo) | 2026-10-25 |
| H-IDX-20 | Índice de la colección «ElevenLabs» | https://ayuda.lucidbot.co/es/collections/12159981-elevenlabs | Leída (archivo) | 2026-10-25 |
| H-<id> (123) | Artículos de Inbox, Messenger, Whatsapp, Instagram, Analitica, Facebook, Automatizaciones, Configuraciones, Herramientas, Tips y trucos, Avanzado (7 nuevos), Onboarding, Shopify, MasterShop, Marca Blanca, Dropi, ElevenLabs y Ayuda y errores | `https://ayuda.lucidbot.co/es/articles/<id>` (lista completa en `cobertura-2026-10-25.md`) | Estado vigente tras T-30: 103 Leída (archivo); 17 Parcialmente revisada (solo los primeros 1.500 caracteres); 3 Pendiente de acceso (en T-23: 86 / 34 / 3). Los 17 ampliados en T-30 llevan «T-30» en `cobertura-2026-10-25.md` §2.3 (H-9524001 y H-9922486 con 404 en Wayback; H-9824180 sin cuerpo) | 2026-10-25 |
| H-8909493, H-9508935, H-9816613, H-9000099, H-8895667, H-8893035, H-9509022, H-9524628, H-9834930, H-9524673, H-8902967, H-8903089, H-10908252, H-9811152, H-9811159, H-9814431, H-9834337 | Ampliación T-30: lectura completa del texto (antes solo los primeros 1.500 caracteres); capturas sin ver. Capturas Wayback: H-9834337 y H-9834930 2026-03-05; H-9524673 2026-04-11; H-10908252 y H-9508935 2026-06-13; H-8902967 y H-8903089 captura exacta no registrada (colección 2026-05-13); el resto 2026-05-13 | `https://ayuda.lucidbot.co/es/articles/<id>` | Leída (archivo) | 2026-10-25 |
| R2-09 (8900844), R2-36 (9541465), R2-56 (9736501) | Leídas en T-30 (antes Localizada); R2-22 (9524969) y R2-34 (9528255) pasan a Parcialmente revisada (casi sin texto). Wayback 2026-05-13 | `https://ayuda.lucidbot.co/es/articles/<id>` | Leída (archivo) las tres primeras; Parcialmente revisada (archivo) las dos últimas | 2026-10-25 |
| T-01, T-07, R1-09, S-02, S-04 | Reconfirmadas sin cambio de estado: tienda, `herramientas.lucidbot.co`, parte pública de Skool y huellas de Swagger (S-02 `9874c957…`, S-04 `f48d2fd6…`; sin cambios desde 2026-10-24) | ver filas anteriores | sin cambio | 2026-10-25 |

## Fuentes actualizadas el 2026-10-27 (T-20261027-03)

Todas leídas en copias de Wayback (capturas 2026-01-22 a 2026-06-13, la fecha de cada una está en `cobertura-2026-10-27.md` §2). Estado nuevo: Leída (archivo), salvo las cuatro marcadas.

| ID | URL | Estado anterior → nuevo | Fecha consulta |
|---|---|---|---|
| H-8900454, H-8896331, H-8909546, H-8908292, H-8901140, H-9508851, H-9528981, H-9529015, H-8894986, H-8895660, H-8901156, H-9524745, H-9722085, H-9903906, H-10570706, H-10570871, H-12386452 | `https://ayuda.lucidbot.co/es/articles/<id>` | Parcialmente revisada → Leída (archivo) | 2026-10-27 |
| R1-14 (8901240), R2-22 (9524969), R2-34 (9528255) | `https://ayuda.lucidbot.co/es/articles/<id>` | Parcialmente revisada → Leída (archivo) | 2026-10-27 |
| R2-10 (8900901), R2-18 (9524820), R2-23 (9524993), R2-24 (9525000), R2-25 (9525024), R2-32 (9528238), R2-33 (9528253), R2-35 (9528271), R2-37 (9554734), R2-39 (8907785), R2-40 (8907827), R2-42 (8907869), R2-44 (8908167), R2-45 (8908179), R2-46 (8908241) | `https://ayuda.lucidbot.co/es/articles/<id>` | Localizada → Leída (archivo) | 2026-10-27 |
| R1-04 (9882328), R1-21 (10571147), R1-05/R2-62 (10847173), R2-38 (11828347) | `https://ayuda.lucidbot.co/es/articles/<id>` | Siguen Parcialmente revisada (archivo): texto leído, ejemplos en imagen o contenido en video | 2026-10-27 |

## Fuentes actualizadas el 2026-11-14 (auditoría del centro de ayuda en vivo)

Primera lectura **en vivo** (el dominio volvió a responder; antes todo era Wayback). Inventario por sitemap y por las 24 colecciones; detalle y método en `auditoria-centro-ayuda-2026-11-14.md`. Las capturas e imágenes de los artículos no se pueden leer.

| ID | URL | Estado anterior → nuevo | Fecha consulta |
|---|---|---|---|
| H-9524001 (asignar conversación desde la bandeja) | `https://ayuda.lucidbot.co/es/articles/9524001-como-asignar-una-conversacion-a-un-administrador-desde-la-bandeja-de-entrada` | Pendiente de acceso (404 en Wayback) → Leída (en vivo; 3 pasos, capturas sin ver) | 2026-11-14 |
| H-9922486 (POST ID de anuncios de Facebook) | `https://ayuda.lucidbot.co/es/articles/9922486-que-son-y-como-uso-los-post-id-de-los-anuncios-de-facebook` | Pendiente de acceso (404 en Wayback) → Leída (en vivo; 17 pasos, capturas sin ver) | 2026-11-14 |
| R2-11 (9508954, espera en un flujo, duplicado) | `https://ayuda.lucidbot.co/es/articles/9508954-definir-una-espera-en-un-flujo-para-continuar` | Pendiente de acceso (404 en Wayback) → Leída (en vivo; 7 pasos, capturas sin ver) | 2026-11-14 |
| H-9824180 (mensaje inicial con POST ID) | `https://ayuda.lucidbot.co/es/articles/9824180-como-enviar-un-mensaje-inicial-de-tus-productos-usando-post-id` | Pendiente de acceso (cuerpo vacío) → Parcialmente revisada (en vivo: solo un video de YouTube `Qc5MtiwvpN0` sin transcripción y una línea de descripción) | 2026-11-14 |
| R1-11 (9800935, campos del sistema) | `https://ayuda.lucidbot.co/es/articles/9800935-campos-del-sistema-de-lucid-bot` | Leída (Wayback 2025-06-12) → Leída (en vivo; el artículo cambió el 2026-07-10 y trae campos nuevos; ver auditoría §5) | 2026-11-14 |
| R1-03 (8908026, API) | `https://ayuda.lucidbot.co/es/articles/8908026-documentacion-de-la-api-de-lucid-bot` | Leída (Wayback 2026-03-05) → Leída (en vivo; actualizado el 2026-05-25; contenido actual: dos enlaces a Swagger) | 2026-11-14 |
| H-10908328 (Dropi V2) | `https://ayuda.lucidbot.co/es/articles/10908328` | Leída (archivo) → **ya no existe en el sitio** (404; fuera del sitemap y de la colección Dropi). La lectura archivada se conserva | 2026-11-14 |

## Fuentes nuevas del 2026-10-28 (ecosistema Lucid, R-20261028-10)

El detalle de cada fuente está en las fichas de `ecosistema/` (sección 10). Aquí solo se registra la especificación archivada.

| ID | URL | Estado | Fecha consulta |
|---|---|---|---|
| E-LS-SPEC | `https://panel.lucidsales.co/b/swagger/swagger-ui-init.js` (SHA-256 del .js `014cf93cd72a24b13f686fa96b5ba4af62ce21ffd032492b8236d8ad6ed8ffe5`) → `especificaciones/lucidsales-openapi-2026-10-28.json` (SHA-256 del JSON `4b9906b2eedd0e92b24dbf1eb940246f7232bacedfe912cd3c0146c99c2f813a`; ejemplos de clave redactados) | Leída (especificación «LucidSales Core API» 1.0.0, 16 rutas, sin webhooks; capacidad comprobada: no) | 2026-10-28 |
| E-LC-SPEC | `https://panel.lucidcalls.co/api/swagger/swagger-ui-init.js` → `especificaciones/lucidcalls-openapi-2026-10-28.json` (SHA-256 del JSON `67360241219f18cf78cd549e184696bc943a9aec0f47eb7cdfc0b6407eb1ccf7`) | Leída (especificación; capacidad comprobada: no) | 2026-10-28 |

## Advertencias de calidad
1. **Centro de ayuda caído el 2026-10-23.** `ayuda.lucidbot.co` falla en el saludo TLS (verificado también desde este equipo: `SEC_E_ILLEGAL_MESSAGE`). Todo lo de ayuda se leyó en **copias de Wayback Machine** de 2025-05 a 2026-06. Puede haber cambios posteriores. → Revalidar (`tareas/registro.md`). Reintentado el 2026-10-25 (dos intentos; un tercero en T-30 con curl, mismo error `SEC_E_ILLEGAL_MESSAGE`) y el 2026-10-27 (1 intento, mismo error): sigue caído. **Actualización 2026-11-14: el dominio responde de nuevo (sitemap, portada, colecciones y artículos en vivo); ver `auditoria-centro-ayuda-2026-11-14.md`.** El selector de idioma de la copia de 2026-05-13 solo ofrece español; `/en/` y `/pt-BR/` dan 404 en Wayback.
2. **Videos: solo análisis de transcripción, sin análisis visual.** Desde el 2026-10-24 hay 3 fichas y una síntesis (`videos/sintesis-2026-10-24.md`), hechas con Watch a partir de subtítulos automáticos; nada comprobado en LucidBot. Antes, YouTube no entregaba transcripciones sin sesión. Los demás videos siguen como *Localizada* (solo título y descripción). El CRM y Lucid Voice se explican casi solo en video.
3. **Skool es privado**: solo se revisó la parte pública (reconfirmada el 2026-10-25: 8,9 mil miembros, 10 administradores, seis normas). Propuesta de acceso en `cobertura-2026-10-25.md` §4.3; no ejecutada.
4. **Canal de YouTube indicado** (`@LucidBot-qg3gd`) devuelve 404; el canal vigente es `@lucidbotco` [R1-06, R1-07].
5. **Indicio de marca blanca** (Chatrace/Appcontx) en Swagger y en Zapier («Appcontx») [S-05, R2]. Las variantes declaran los servidores `api.appcontx.com` (S-06, S-07) y `api.chatrace.com` (S-08, S-09), y el código de la tienda usa `whitelabel.id` y el dominio `tapthetable` [T-02, T-04]. No confirmado oficialmente.
6. **Exposición de secreto en la ayuda pública**: la guía de Gemini muestra en texto plano lo que parece una clave API de Google. No se reprodujo aquí. Sugerencia: avisar a LucidBot (decisión del usuario).
7. **La especificación S-02 cambió sin subir de versión** (sigue en 1.1): el 2026-10-24 tiene 4 operaciones nuevas de `/broadcasts`, entre ellas `resend` y `cancel`, que escriben. La copia de `especificaciones/` está desactualizada. Ver `swagger-variantes.md`.

8. **Ventana de 24 h de WhatsApp** (2026-10-25): la síntesis R2 y `capacidades.md` decían que ninguna fuente leída la explicaba. Sí lo hacen H-8903349, H-9509022, H-9518727, H-9592523, H-9524576, H-9834337 y H-9816613. Corregido en `sintesis-flujos-integraciones-ia.md` §3.4 y en `capacidades.md` (T-20261025-24). R1 sí la mencionaba en parte (error 470).

## Estado de las URL iniciales del encargo

| URL | Estado | Ref. |
|---|---|---|
| https://lucidbot.co/ | Leída (en vivo) | R1-01 |
| https://ayuda.lucidbot.co/es/ | Parcialmente revisada (archivo) | R1-02 |
| …/articles/8908026-documentacion-de-la-api-de-lucid-bot | Leída (archivo) | R1-03 |
| https://panel.lucidbot.co/api/swagger/ | Leída + especificación descargada | S-01, S-02 |
| https://panel.lucidbot.co/api/swagger/tools | Leída + especificación descargada | S-03, S-04 |
| …/articles/9882328-como-usar-solicitudes-externas-contenido-dinamico | Parcialmente revisada (ejemplos en imágenes) | R1-04 |
| …/collections/8175461-flujos | Leída (archivo) | R2 |
| …/collections/8175458-integraciones | Leída (archivo) | R2 |
| …/collections/9700311-openai | Leída (archivo) | R2 |
| …/articles/10847173-dominando-el-crm-de-lucidbot-al-100 | Parcialmente revisada (videos sin transcripción) | R1-05 |
| …/collections/11974329-cursos-complentarios | Parcialmente revisada (casi todo video) | R2 |
| https://www.youtube.com/@LucidBot-qg3gd | Pendiente de acceso (404) | R1-06 |
| https://www.youtube.com/watch?v=ss3yKhsmuqM («Cómo configurar Lucid Bot para eCommerce en 2026», publicado 2026-03-30) | Parcialmente revisada: análisis de transcripción completo, sin análisis visual (`videos/fichas/2026-10-24-ss3yKhsmuqM.md`) | V-01 |
| https://www.youtube.com/watch?v=82yhOAu6eNQ («Llegó Lucid Voice renovado», publicado 2026-08-26) | Parcialmente revisada: análisis de transcripción completo con subtítulos en español; la pista árabe se descartó; sin análisis visual (`videos/fichas/2026-10-24-82yhOAu6eNQ.md`) | V-02 |
| https://www.youtube.com/watch?v=PuAodKZy2Vk | Parcialmente revisada: análisis de transcripción completo hasta 60:47 (después no hay subtítulos), sin análisis visual (`videos/fichas/2026-10-24-PuAodKZy2Vk.md`) | R1-08 |
| https://www.skool.com/lucidbot/about | Parcialmente revisada (solo parte pública) | R1-09 |
| https://panel.lucidbot.co/store/ | Parcialmente revisada (el catálogo se carga con un POST que no se ejecutó) | T-01, T-02 |
| https://herramientas.lucidbot.co | Leída (enlaza a 2 GPT de ChatGPT, Pendiente de acceso) | T-07, T-08, T-09 |
