# Inventario de fuentes de LucidBot

Consulta: 2026-10-23; ampliado el 2026-10-24 (tienda, herramientas y variantes de Swagger). Las filas completas (título, URL, tema, fecha, versión, estado) están en la tabla «Inventario» de cada síntesis. Aquí solo van el índice y la cobertura, para no duplicar.

| Prefijo | Archivo | Alcance | Fuentes |
|---|---|---|---|
| R1 | `sintesis-plataforma-api-crm.md` | Sitio, portada de ayuda, API, solicitudes externas, CRM, YouTube, Skool | 27 |
| R2 | `sintesis-flujos-integraciones-ia.md` | Colecciones Flujos, Integraciones, OpenAI, Cursos complementarios | 64 |
| S | `api-swagger.md` + `especificaciones/` + `swagger-variantes.md` | Swagger de plataforma y de herramientas, y variantes de marca blanca (S-06 a S-10) | 10 |
| T | `tienda-y-herramientas.md` | Tienda de plantillas (`panel.lucidbot.co/store`) y `herramientas.lucidbot.co` | 9 |

## Cobertura real

| Estado | R1 | R2 | S | T | Total |
|---|---|---|---|---|---|
| Leída | 13 | 41 | 9 | 3 | **66** |
| Parcialmente revisada | 7 | 2 | 0 | 2 | **11** |
| Localizada | 6 | 20 | 1 | 1 | **28** |
| Pendiente de acceso | 1 | 1 | 0 | 3 | **5** |
| Capacidad comprobada | 0 | 0 | 0 | 0 | **0** |
| **Total** | 27 | 64 | 10 | 9 | **110** |

S: S-05 pasa de Localizada a Leída a través de S-06 a S-09; S-10 (documentación de Chatrace citada en S-08) queda Localizada.

## Advertencias de calidad
1. **Centro de ayuda caído el 2026-10-23.** `ayuda.lucidbot.co` falla en el saludo TLS (verificado también desde este equipo: `SEC_E_ILLEGAL_MESSAGE`). Todo lo de ayuda se leyó en **copias de Wayback Machine** de 2025-05 a 2026-06. Puede haber cambios posteriores. → Revalidar (`tareas/registro.md`).
2. **Videos: solo análisis de transcripción, sin análisis visual.** Desde el 2026-10-24 hay 3 fichas y una síntesis (`videos/sintesis-2026-10-24.md`), hechas con Watch a partir de subtítulos automáticos; nada comprobado en LucidBot. Antes, YouTube no entregaba transcripciones sin sesión. Los demás videos siguen como *Localizada* (solo título y descripción). El CRM y Lucid Voice se explican casi solo en video.
3. **Skool es privado**: solo se revisó la parte pública.
4. **Canal de YouTube indicado** (`@LucidBot-qg3gd`) devuelve 404; el canal vigente es `@lucidbotco` [R1-06, R1-07].
5. **Indicio de marca blanca** (Chatrace/Appcontx) en Swagger y en Zapier («Appcontx») [S-05, R2]. Las variantes declaran los servidores `api.appcontx.com` (S-06, S-07) y `api.chatrace.com` (S-08, S-09), y el código de la tienda usa `whitelabel.id` y el dominio `tapthetable` [T-02, T-04]. No confirmado oficialmente.
6. **Exposición de secreto en la ayuda pública**: la guía de Gemini muestra en texto plano lo que parece una clave API de Google. No se reprodujo aquí. Sugerencia: avisar a LucidBot (decisión del usuario).
7. **La especificación S-02 cambió sin subir de versión** (sigue en 1.1): el 2026-10-24 tiene 4 operaciones nuevas de `/broadcasts`, entre ellas `resend` y `cancel`, que escriben. La copia de `especificaciones/` está desactualizada. Ver `swagger-variantes.md`.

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
| https://www.youtube.com/watch?v=PuAodKZy2Vk | Parcialmente revisada: análisis de transcripción completo hasta 60:47 (después no hay subtítulos), sin análisis visual (`videos/fichas/2026-10-24-PuAodKZy2Vk.md`) | R1-08 |
| https://www.skool.com/lucidbot/about | Parcialmente revisada (solo parte pública) | R1-09 |
| https://panel.lucidbot.co/store/ | Parcialmente revisada (el catálogo se carga con un POST que no se ejecutó) | T-01, T-02 |
| https://herramientas.lucidbot.co | Leída (enlaza a 2 GPT de ChatGPT, Pendiente de acceso) | T-07, T-08, T-09 |
