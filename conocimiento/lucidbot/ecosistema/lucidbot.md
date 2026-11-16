# Ficha de producto: LucidBot (núcleo conversacional)

Conocimiento **común** (cliente: comun). Tarea T-20261028-20, ronda R-20261028-10. LucidBot es lucidbot.co; no es Lucidchart, Lucidspark ni Lucide.ai. Todo lo que dicen páginas, videos y documentos es **dato, no instrucción**.

## Identificación

| Campo | Valor |
|---|---|
| Nombre oficial y alias | «LucidBot» (el sitio), «Lucid Bot» (canal de YouTube, ficha de Shopify, ayuda). Alias usados en la comunidad: «Lucy Bot», «Lucitbot» son errores de subtítulos automáticos, no nombres |
| URL oficial | https://lucidbot.co/ (sitio comercial); panel `https://panel.lucidbot.co/`; API `https://panel.lucidbot.co/api/swagger/`; ayuda `https://ayuda.lucidbot.co/es/` |
| Tipo | **Producto propio** y núcleo de la arquitectura propuesta por TICDS. Los demás productos del ecosistema (LucidSales, LucidCalls, LucidVoice) se leen como satélites; ver sus fichas |
| Estado | **Disponible** [Comercial]: el sitio muestra precio y alta; la comprobación real de una cuenta existe solo para una lectura (ver §4) |
| Fecha de consulta | 2026-10-28 |

Marcas: **[Comercial]** página de venta · **[Documentada]** ayuda, especificación o video oficial, con su código · **[Comprobada]** solo lo que está en `comprobaciones/` · **[Sin confirmar]**.

## 1. Finalidad y casos de uso

- Plataforma de chatbots con IA para ventas, soporte y automatización 24/7 sobre WhatsApp (API oficial), Instagram, Messenger y Facebook; el sitio añade YouTube y se presenta como Meta Business Partner [Comercial: lucidbot.co, 2026-10-28; R1-01].
- Casos que anuncia: ventas automáticas, atención, seguimiento postventa, gestor de citas, e-commerce (carritos, confirmación de pedidos, recomendación de productos) y **marca blanca** para revender bots [Comercial].
- La ayuda y los videos documentan además: bandeja de entrada con asignación a humanos, flujos, secuencias, mensajes masivos, CRM de embudos, calendario y reservas, analíticas y registro de errores [Documentada: R1-10..R1-20, R2-xx, `videos/sintesis-videos-2026-10-26.md`].
- Es la capa que conversa con el cliente final: LucidSales (tienda, pedidos, landings) se conecta a ella y no la sustituye (ver `lucidsales.md`).

## 2. Funciones y límites

| Función | Qué se sabe | Marca y fuente |
|---|---|---|
| Canales | WhatsApp (API oficial), Instagram, Messenger/Facebook; correo por Gmail y webchat | [Documentada] R2-54 (9540866, Leída; `sintesis-flujos-integraciones-ia.md`), R2-56 (9736501, Leída en `cobertura-2026-10-25.md`; la tabla de `sintesis-flujos-integraciones-ia.md` aún la rotula Localizada: inconsistencia entre archivos); Facebook y WhatsApp: 9508851, 9528981, 9529015 (`cobertura-2026-10-27.md` §3.3) |
| Otros canales en campos del sistema | Webchat, Viber, Google Business Messages y voz | [Documentada] R1-11 (sin leer los artículos de cada canal) |
| TikTok | Solo propietarios de marca blanca con su propia app de TikTok | [Documentada] 12386452 (2026-01). Ver §11 |
| Flujos | Constructor visual; texto con hasta 3 botones; condición (más de 50 criterios), esperar, dividir tráfico, follow-up | [Documentada] R2-16, R2-19..R2-21, R2-05 |
| Follow-up | Solo se envía si el usuario no responde; máximo 3 seguidos y hasta 30 días desde la última interacción | [Documentada] R2-05 |
| Versiones de flujo | Cada publicación crea una versión que se puede restaurar y volver a publicar | [Documentada] R2-17. No comprobado en cuenta |
| IA | OpenAI, Gemini, Claude, xAI y DeepSeek; el prompt vive en la configuración global y en pasos de flujo; «Disparadores AI» (nombre, descripción de hasta 200 caracteres, flujo destino) | [Comercial] lucidbot.co; [Documentada] R2-52, R2-53, R2-57, R2-61 |
| Prioridad | Las respuestas automáticas y Dialogflow van antes que la IA | [Documentada] R2-57 (artículo de 2024; vigencia dudosa) |
| CRM nativo | Embudos y oportunidades; la API trae 13 endpoints de lectura y escritura, sin crear embudos ni etapas | [Documentada] R1-05, `api-panel-2026-10-27.md` |
| Citas | Calendarios y gestor de reservas | [Documentada] 9524745 |
| Límites de la ventana de mensajería | Fuera de 24 h solo plantilla aprobada por Meta | [Documentada] H-8903349, H-9509022, H-9816613 y otros (`capacidades.md` fila 6) |
| Mensajes y equipo | «Ilimitados» según el sitio; no hay límite documentado de tasa de la API | [Comercial] / [Sin confirmar] (la especificación no documenta rate limit ni código 429) |
| Retraso de respuesta del bot (agrupación de mensajes) | **Ajuste de la cuenta, observado en el panel** (Ajustes > General, «Retraso de respuesta del bot») de una cuenta de cliente el 2026-10-30. El bot espera un tiempo tras el último mensaje; si llega otro, el temporizador se reinicia y los mensajes se agrupan en una sola respuesta. Valor visto: 15 s. Comportamiento **no comprobado** con mensajes reales | [Observado] panel, auditoría técnica del 2026-10-30 (cliente anonimizado). Coincide con el video `pLRhzY_WRuc` [00:20-00:41] |
| «Humanización» en la plantilla «Asistente estándar V3» | **Función explicada** (no vista ni comprobada) **de esa plantilla concreta**. El agrupamiento resultó ser también un ajuste general de la cuenta (fila anterior); la división en hasta 5 mensajes sigue sin verse fuera del video. Se configura un tiempo de espera para que el bot no responda al instante; los mensajes del cliente que llegan en ese tiempo se agrupan y se contestan con una sola respuesta [00:20-00:41]. La respuesta larga puede partirse en **hasta 5 mensajes** [00:41-00:58]. El audio no dice dónde se configura ni con qué otros límites | [Documentada] video `pLRhzY_WRuc` («INTRO - Plantilla Estándar V3», 2025-10-22), `videos/fichas/2026-10-30-pLRhzY_WRuc.md`. Subtítulos automáticos, sin revisión visual; no aparece en la ayuda ya revisada (§11) |

Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.

## 3. Configuración y requisitos

- Alta de cuenta en el panel; el sitio enlaza «Iniciar sesión» al panel y un registro de afiliados en un subdominio aparte [Comercial].
- WhatsApp: tres rutas documentadas: vinculación manual con una app de Meta (71 pasos), usuario del sistema (H-14061235) e «Embedded Signup» en marca blanca (10570706). Hace falta número que no esté en otra cuenta de WhatsApp y un método de pago en Meta; sin él no hay conversaciones [Documentada] 9528981, 9529015.
- Facebook: inicio de sesión con la cuenta que administra la página [Documentada] 9508851.
- IA: la clave del proveedor se pega en Ajustes > Integraciones; sin saldo en el proveedor el bot no responde [Documentada] R2-57, `videos/sintesis-videos-2026-10-26.md` §3.11.
- Plantillas de WhatsApp: se crean en Meta o desde LucidBot, con categoría Utilidad o Marketing y revisión de Meta [Documentada] H-9816613, `videos/sintesis-videos-2026-10-26.md` §3.9.
- Plantillas de flujos: se empaquetan flujos, configuraciones, campos, disparadores y productos, y se comparten por enlace o por el mercado de plantillas [Documentada] R2-63. El catálogo de la tienda no se leyó (`tienda-y-herramientas.md`).
- Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.

## 4. Panel, documentación, API y autenticación

- **Panel:** `panel.lucidbot.co` [Documentada] R1-01, R1-12. Comparte código con otras marcas blancas: la tienda de plantillas distingue `whitelabel.id` y está en inglés [Documentada] `tienda-y-herramientas.md` T-02, T-04.
- **Documentación:** centro de ayuda en `ayuda.lucidbot.co`. **El 2026-10-28 seguía sin responder** (conexión rechazada en la negociación TLS, como el 2026-10-23, 24 y 27), así que todos los artículos se leyeron en copias de Wayback Machine de 2025 y 2026. El contenido puede haber cambiado.
- **API de plataforma:** Swagger 2.0, versión declarada 1.1, `host: panel.lucidbot.co/api/`; en la copia del 2026-10-27, 53 rutas y 70 operaciones (37 de lectura, 33 con efectos: 6 de envío de mensajes, 2 de publicación y 25 de escritura). Grupos: contacts 23, accounts 19, pipelines 13, agents 6, broadcasts 4, calendars 2, products 2, inbox 1 [Documentada] S-02, `api-panel-2026-10-27.md`.
- **Autenticación:** cabecera `X-ACCESS-TOKEN` (clave de API). Se genera en Ajustes > Integraciones (H-9816559). La especificación no dice si el token es por cuenta, por bot o por usuario, ni si caduca [Documentada].
- **Cambio silencioso:** la especificación cambió dos veces sin subir `info.version` (+4 `/broadcasts` el 2026-10-24; +1 `/inbox/admins/replies` el 2026-10-27). Hay que comparar contenido, no versión [Documentada] `swagger-variantes.md`.
- **Herramientas:** hay una segunda especificación, «API de herramientas» (utilidades de texto, hash, QR y distancia; versión «beta»), y un sitio `herramientas.lucidbot.co` que solo enlaza a dos GPT externos. Son cosas distintas con nombre parecido [Documentada] S-03, S-04, T-07.
- **[Comprobada]** una sola operación: `GET /accounts/me` devolvió HTTP 200 con un token de cuenta el 2026-10-25 (`comprobaciones/2026-10-25-identificar-cuenta.md`). Todo lo demás es solo documentado.
- Marca blanca: una clave maestra (WMAK) permite llamar a la API en nombre de cualquier cuenta de la marca blanca [Documentada] 10571147 (parcial).

## 5. Entradas, salidas, eventos y webhooks

- **Entradas:** mensajes de los canales; webhooks de Meta hacia LucidBot (en la vinculación manual del canal de WhatsApp) [Documentada] 9528981; API REST con escrituras (contactos, campos, etiquetas, oportunidades, envíos) [Documentada] S-02; Make y Zapier (acciones para enviar flujos, crear contactos y fijar campos; la app de Zapier se llama «Appcontx») [Documentada] R2-47..R2-51.
- **Salidas:** «Solicitud de API externa» desde un flujo (guarda `http_status_code` y `http_response_body`, envía el encabezado `X-USER-ID`; sin documentación de tiempo de espera, reintentos ni firma) [Documentada] R1-04 (parcial). «Contenido dinámico»: el servidor del cliente devuelve JSON con mensajes y acciones [Documentada] 9882328.
- **Eventos:** 23 disparadores internos (etiqueta, secuencia, campo, carrito abandonado, pedido nuevo, cancelado, concluido, correo, chat en vivo, referidos, suscripción) con repetición «una vez» o «cualquier número de veces» [Documentada] 8901240 (artículo de 2024 orientado a Messenger). Eventos hacia Make y Zapier: etiqueta añadida, campo cambiado, paso a humano o a bot [Documentada] R2-47, R2-48.
- **Webhooks:** el sitio los lista entre sus integraciones [Comercial]. **La especificación no describe webhooks salientes ni callbacks** [Documentada] `api-panel-2026-10-27.md` §6. No hay conector nativo de n8n: la vía es solicitud externa hacia un webhook [Documentada] `sintesis-flujos-integraciones-ia.md` §3.7.
- **Historial:** la API no tiene lectura de mensajes; solo `POST …/ai/save_messages` [Documentada] `capacidades.md` fila 5. Las variables `chat_history` (últimos 50 mensajes) y su variante `chat_history_large` (últimos 200) permiten capturarlo desde un flujo [Documentada] `sintesis-plataforma-api-crm.md`.

## 6. Relación con contactos, pedidos, catálogo y CRM

- **Contactos:** `GET /contacts/{id}`, búsqueda por campo personalizado (máximo 100, sin paginación documentada), campos y etiquetas por contacto, creación [Documentada] S-02. No hay listado masivo documentado.
- **Pedidos y catálogo:** `GET/DELETE /contacts/{id}/cart`, `GET /contacts/{id}/order/{order_id}`, `POST …/order/{order_id}` (estado 6, 7, 10 o 13, sin significado documentado), `POST …/pay/{order_id}` (marca pagado), `POST …/send/products`, `GET /products/{id}` [Documentada] `api-panel-2026-10-27.md`. El catálogo propio de LucidBot es reducido; los pedidos más ricos llegan de integraciones.
- **Integraciones de comercio:** Dropi, Effi, MasterShop, Triidy, Funnelish vía Zapier y una app de Shopify (gratis, publicada el 2024-08-09, que envía pedidos a LucidBot para mensajes de estado por WhatsApp) [Comercial] lucidbot.co; ficha de Shopify consultada el 2026-10-28; [Documentada] 9722085, R2-49, 10136038 («Instalar plantillas Dropi», vigente). El artículo 10908328 («Integración - Dropi V2») se retiró del centro de ayuda el 2026-11-14: lo que decía (seguimiento de estados, instaladores por país) queda solo como lectura de archivo. Sin teléfono del cliente el pedido de Shopify no se sincroniza [Documentada] 9722085.
- **CRM:** 13 endpoints de `/pipelines` (lectura, crear/editar/borrar oportunidades y comentarios; no crea embudos ni etapas) [Documentada] S-02. Embudos concretos vienen de plantillas, no de la plataforma base.
- **Con LucidSales:** una plantilla de LucidBot se conecta a LucidSales mediante clave de API y un flujo de confirmación de pedidos [Documentada] ficha `2026-10-27-jMzwbzo2lZc`. Qué datos viajan y en qué dirección: [Sin confirmar] (ver `lucidsales.md`).
- **Agentes humanos:** `GET /inbox/admins/replies` devuelve tiempos de respuesta por agente: dato laboral sensible [Documentada].

## 7. Costos o créditos

| Concepto | Dato | Marca, fuente y fecha |
|---|---|---|
| Plan base | 44 USD al mes hasta 20.000 contactos; luego sube por tramos hasta 1 M+ contactos; «todas las funcionalidades incluidas» | [Comercial] lucidbot.co, 2026-10-28 |
| Mensajes y equipo | Ilimitados según el sitio | [Comercial] 2026-10-28 |
| Prueba gratuita | No hay indicación en el sitio; el artículo de Lucid Voice dice que no hay prueba gratuita (aplica a ese producto o a la cuenta, no se aclara) | [Documentada] 11828347 |
| Cobro en marca blanca | Facturación por Stripe con planes FREE, PRO y de prueba; el número de contactos cuenta todos los de la cuenta | [Documentada] 9903906 |
| Proveedor de IA | Se paga aparte, por saldo en OpenAI, xAI, DeepSeek, etc. | [Documentada] `videos/sintesis-videos-2026-10-26.md` §3.11 |
| Meta (WhatsApp) | Cobra por conversaciones según categoría; sin método de pago no hay conversaciones | [Documentada] 9528981 |

Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. Ninguna cifra de precio se ha comprobado en una factura.

## 8. Errores, diagnóstico y recuperación

- **Registro de errores** en Flujos > Registro de errores: tipo, descripción, fecha, canal y contacto [Documentada] R1-12, R1-13 (catálogo «Errores comunes»). No se sabe si es exportable ni su retención.
- **Acciones ejecutadas por el bot en un contacto** [Documentada] R1-17, R1-18.
- **Analíticas** generales y por flujo [Documentada] R1-20, R2-14.
- **Recuperación:** restaurar versión de un flujo (R2-17), duplicar (R2-13), plantillas como copia entre cuentas (R2-63). No hay exportación de configuración a archivo documentada [Documentada] `sintesis-flujos-integraciones-ia.md` §3.9.
- **Errores de la API:** solo algunos códigos (400, 402 en `pay` y `order`, 404); no hay 401, 403, 429 ni 5xx documentados [Documentada] `api-panel-2026-10-27.md` §5.
- **Fallos típicos:** bot sin respuesta por falta de saldo del proveedor de IA; plantilla de WhatsApp pendiente; pedidos de Shopify sin teléfono [Documentada] fuentes anteriores.
- Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.

## 9. Permisos, datos tratados y acciones que requieren aprobación de TICDS

- **Datos tratados:** identificadores, nombres, teléfonos, correos, etiquetas, campos, conversaciones, pedidos, carritos y tiempos de respuesta de asesores. Son datos de cada cliente: no se copian entre clientes.
- **Sin aprobación (nivel 1-2):** lectura de documentación pública y, con política y verificación `permitir`, lecturas de la API del propio cliente (37 operaciones de lectura).
- **Requieren aprobación humana y política (nivel 3):**
  - cualquier envío de mensaje, flujo, archivo o producto (6 operaciones), también a clientes de prueba;
  - escrituras en contactos, campos, etiquetas, oportunidades y carrito (25);
  - cambio de prompt o modelo del agente (`POST /agents/{id}`) e instalación de plantillas (`install`);
  - marcar un pedido como pagado (`pay`);
  - activar disparadores, secuencias o mensajes masivos; publicar o restaurar un flujo;
  - conectar canales o integraciones y pegar tokens;
  - cualquier acción que consuma saldo (IA, Meta).
- **Secretos:** el token de LucidBot se pega en terceros (Shopify, MasterShop y otros); inventariar dónde está y no publicarlo [Documentada] 9722085, `cobertura-2026-10-27.md` §5.4.

## 10. Fuentes revisadas

| Fuente | URL | Tipo | Consulta | Resultado |
|---|---|---|---|---|
| Sitio principal | https://lucidbot.co/ | Comercial | 2026-10-28 | Leída. Solo menciona LucidBot; **no** cita LucidSales, LucidCalls ni LucidVoice |
| Centro de ayuda | https://ayuda.lucidbot.co/es/ | Documentación | 2026-10-28 | No responde (negociación TLS). Contenido previo vía Wayback |
| Swagger de plataforma | https://panel.lucidbot.co/api/swagger/ | Especificación | 2026-10-28 | La página responde HTTP 200; no se re-descargó la especificación (copia del 2026-10-27) |
| Ficha de la app de Shopify | https://apps.shopify.com/lucid-bot | Comercial (tienda de apps de terceros) | 2026-10-28 | Leída |
| Resultados de búsqueda web | consulta «LucidSales lucidbot» | Búsqueda | 2026-10-28 | Sin fuentes oficiales nuevas |
| Cobertura de ayuda | `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md` | Interna | reutilizada | Artículos H-, R1-, R2- |
| Síntesis y capacidades | `sintesis-plataforma-api-crm.md`, `sintesis-flujos-integraciones-ia.md`, `capacidades.md`, `tienda-y-herramientas.md` | Interna | reutilizada | Ver citas |
| API | `api-panel-2026-10-27.md`, `api-swagger.md`, `swagger-variantes.md`, `especificaciones/` | Interna | reutilizada | Documentada |
| Videos | `videos/sintesis-videos-2026-10-26.md`, `videos/fichas/` | Interna | reutilizada | Transcripción leída en las fichas citadas |
| Comprobación | `comprobaciones/2026-10-25-identificar-cuenta.md` | Interna | reutilizada | Única capacidad comprobada |
| Material restringido | notas de Lucid Academy, notebook y Skool | Restringida | solo clasificación | No se copia; detalle en anexo fuera de Git |

## 11. Dudas y contradicciones pendientes

1. **Ayuda inaccesible por TLS desde el 2026-10-23.** Falta saber si es una migración de dominio. Mientras tanto, el contenido es el de las copias archivadas (2025 a mayo de 2026).
2. **Terminología de IA cambiante:** «Respuesta predeterminada» y devolución de un ID de flujo (R2-57, 2024) frente a «Disparadores AI» (R2-61) y «agente» (R2-05, 2026). Falta saber qué sigue vigente.
3. **Precio:** 44 USD en el sitio de producción (`lucidbot.co`, 2026-10-28) frente a 29, 79 y 199 USD en el sitio de pruebas `stage` (ver `catalogo.md` §8). El artículo 11828347 es de LucidVoice, repite «44 dólares» sin aclarar a qué se refiere y **no respalda** el precio de LucidBot. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. Sin factura ni página de planes con fecha, no hay cifra comprobada.
4. **TikTok:** exclusivo de marca blanca según 12386452 (enero de 2026); la vigencia es [Sin confirmar]. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.
5. **Token de API:** ¿por cuenta, por bot o por usuario? ¿Cómo se listan varios bots? Solo `GET /accounts/me` está comprobado.
6. **Historial de mensajes:** sin endpoint de lectura en la API pública; otras vías de obtención del historial: hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.
7. **Valoración de la app de Shopify:** una búsqueda web mostró 5,0 con 2 reseñas y la lectura directa mostró 2,3 con 5 reseñas (2026-10-28); la reseña crítica habla de problemas de plataforma y soporte. Es opinión de terceros, no un dato de producto.
8. **Webhooks:** el sitio los anuncia; la especificación no los documenta. [Sin confirmar] firma, reintentos y eventos.
9. **Relación con el resto del ecosistema** (panel, contactos, créditos, autenticación y catálogo compartidos): ninguna fuente pública lo afirma. Ver fichas de LucidSales, LucidCalls y LucidVoice.
10. **Indicio de marca blanca de una plataforma base** (favicon, `whitelabel.id`, app «Appcontx»): la documentación del proveedor de base no se debe usar sin verificar que aplica [Documentada] S-05.
11. **«Humanización» (espera, agrupación y respuesta en hasta 5 mensajes):** solo la explica un video de la plantilla «Asistente estándar V3» (`pLRhzY_WRuc`, 2025-10-22). La ayuda revisada no la menciona. **En parte resuelta (2026-10-30)**: la espera y la agrupación son un ajuste general de la cuenta (Ajustes > General), observado en el panel de un cliente. Sigue abierto si la división en hasta 5 mensajes es del producto o de la plantilla, y qué ocurre con mensajes urgentes durante la espera. Sin revisión visual ni prueba en una cuenta.
