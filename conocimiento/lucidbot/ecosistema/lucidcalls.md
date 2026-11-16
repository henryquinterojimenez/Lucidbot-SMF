# LucidCalls (agentes de llamadas con IA del ecosistema LucidBot)

- **Tarea:** T-20261028-21 (ronda R-20261028-10), cliente: comun. **Fecha de consulta:** 2026-10-28.
- **Alcance:** solo fuentes públicas, sin sesión. **No se llamó a ningún endpoint**, no se registró cuenta, no se pulsó ningún botón ni se envió ningún formulario. La especificación se leyó de los archivos estáticos de la página de documentación. **Nada está comprobado en una cuenta real** (estado: *Leída*, no *Capacidad comprobada*).
- Marcas: **[Comercial]** página de venta · **[Documentada]** ayuda, especificación o video oficial · **[Comprobada]** solo si figura en `comprobaciones/` (aquí: ninguna) · **[Sin confirmar]**.
- Relación con otras fichas: `catalogo.md` (todo el ecosistema), `lucidvoice.md` (producto de voz, distinto), `lucidbot.md` y `lucidsales.md` (fichas de otro agente), `../api-voice-2026-10-27.md`.

## Identificación

| Campo | Valor |
|---|---|
| Nombre oficial | **LucidCalls**. Es la grafía de la página del producto (título, pie de página «© 2026 LucidCalls») [Comercial] y del menú «Nuestras Apps» de `stage.lucidbot.co` [Comercial]. Skool no es una fuente [Documentada] y su inventario de aula (`../skool/inventario-classroom.md`) no lista un curso con este nombre |
| Alias y variantes | «LucidCall» (títulos de dos shorts oficiales, V-LC-2 y V-LC-3 en la sección 10), «Lucid Calls», «Lucid Call» (voz del locutor), «LucidBot Calls API» (`info.title` de la especificación) [Documentada]; «Lucit Col», «Lucit Calls» son errores de los subtítulos automáticos, no nombres. **«LucidCall» es un alias, no el nombre oficial** |
| URL oficial | https://lucidcalls.co (sitio), https://panel.lucidcalls.co (panel y documentación) [Comercial] |
| Tipo | **Producto propio** de la marca LucidBot: sitio, panel, cuentas y facturación aparte. El pie declara «© 2026 LucidCalls» y el correo de soporte comparte el dominio de LucidBot [Comercial] |
| Estado | **Disponible [Comercial]** (el sitio ofrece registro, precio por uso y documentación; el lanzamiento se anunció para el 2026-04-28, ver V-LC-2/3). **Beta/limitaciones por país: [Sin confirmar]** (ver sección 11) |
| Fecha | 2026-10-28 |

## 1. Finalidad y casos de uso

- Agentes de voz con IA que **hacen y reciben llamadas telefónicas** para ventas, cobranza y atención al cliente, 24 h [Comercial].
- Casos que lista la página: confirmación de pedidos, seguimiento de entregas, recuperación de carritos, verificación de fraude, encuestas posventa, soporte, recordatorio de recompra y venta cruzada [Comercial]. Catálogo de **8 agentes predefinidos**: novedades de pedidos, ventas y recuperación de prospectos, confirmación de pedidos, carritos abandonados, encuestas de satisfacción, campañas de salida, venta posterior a la compra y antifraude con códigos por voz [Comercial].
- Los videos promocionales lo orientan a comercio electrónico (confirmar pedidos, recuperar carritos, avisar que el pedido espera en la oficina de la transportadora) y a restaurantes (toma de pedido a domicilio) [Comercial; V-LC-1, V-LC-2, V-LC-3].
- Las cifras de la página y de los videos (92 % de confirmación, 60 % de recuperación, +35 %, -80 % de fraude, 99,2 % de disponibilidad) son afirmaciones de venta sin metodología: **no usarlas como referencia sin medirlas en el bot del cliente** [Comercial].

## 2. Funciones y límites

- **Documentadas en la especificación** [Documentada, S-CALLS: `../especificaciones/lucidcalls-openapi-2026-10-28.json`]: registro e inicio de sesión de usuario; verificación de correo y recuperación de contraseña; conexión con LucidBot mediante una clave de API; agentes (crear, listar, leer, actualizar, borrar); plantillas de agente (listar, leer, **clonar como agente propio**); números de teléfono (verificar un número propio por SMS, listar, fijar el predeterminado, borrar); **iniciar una llamada**; historial de llamadas con filtros (tipo entrante/saliente, fechas, búsqueda en transcripción, agente, motivo de desconexión, rango de duración); detalle de llamada; resumen del panel y métricas.
- **Parámetros de un agente** [Documentada, S-CALLS]: nombre, identificador de voz, modelo de lenguaje, bloque de prompt con 8 partes (identidad, objetivos, contexto, instrucciones, reglas y restricciones, estilo de pronunciación, flujo de la conversación, casos especiales), segundos de silencio antes de colgar (10 a 120), duración máxima (1 a 60 minutos), **campos a extraer** (campo destino en LucidBot, descripción y tipo) e **identificador de un flujo de LucidBot a ejecutar al terminar la llamada**.
- **Parámetros de una llamada** [Documentada, S-CALLS]: identificador del agente, número destino y número origen (formato E.164), datos adicionales del usuario (objeto libre) e identificador del contacto en LucidBot.
- La página añade: voces «ultra naturales» en 20+ idiomas, SSML, proveedores de voz que no se pudieron reverificar en la página del 2026-10-28 [Sin confirmar], generación del agente a partir de una descripción en español, acentos neutro, colombiano, mexicano y argentino, llamadas simultáneas ilimitadas, latencia «menor a 500 ms» y también «menor a 200 ms» [Comercial; ver contradicciones].
- **Límites no documentados:** tope de llamadas simultáneas real, horarios permitidos, cuántos números por cuenta, tamaño máximo del objeto de datos del usuario, limitación de frecuencia (la especificación no define 429), reintentos de llamadas no contestadas [Sin confirmar].
- **Cobertura geográfica:** la página se ubica en «Colombia • Latam» pero **no dice qué países pueden llamar o recibir llamadas** [Comercial]. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.

## 3. Configuración y requisitos

- **Cuenta propia en LucidCalls.** El registro pide correo, contraseña, nombre completo, nombre del negocio, país (opcional) y **la clave de API de LucidBot** (campo obligatorio) [Documentada, S-CALLS]. Es decir, la conexión con LucidBot se declara desde el registro: LucidCalls guarda una credencial del bot.
- **Una clave de LucidBot por cuenta de LucidCalls:** el esquema `UpdateLucidbotKeyDto` y el endpoint `PATCH /api/auth/lucidbot-connection` permiten cambiarla; no se documenta qué pasa con las llamadas en curso ni con los campos ya sincronizados [Documentada, S-CALLS; resto Sin confirmar].
- **Números:** hay verificación de un número propio por SMS (`/api/phone-numbers/verify`) [Documentada, S-CALLS]. Otros aspectos de la configuración de números son **[Sin confirmar]** públicamente. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.
- **Créditos:** hay que tener saldo; sin él la llamada responde 402 «Créditos insuficientes» [Documentada, S-CALLS].
- **Integración en las plantillas de comercio electrónico (V3):** no hay fuente pública que la describa. **[Sin confirmar]**. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.

## 4. Panel, documentación, API y autenticación

| Elemento | Dato | Marca |
|---|---|---|
| Panel | https://panel.lucidcalls.co (registro en `/auth/register`, solo comprobado que la página existe) | [Comercial] |
| Documentación de API | https://panel.lucidcalls.co/api/swagger (Swagger UI; la especificación va dentro de `swagger-ui-init.js`). OpenAPI 3.0.0, `info.title` «LucidBot Calls API», versión 1.0, descripción «API para gestión de llamadas automatizadas con IA» | [Documentada] |
| Tamaño | **24 rutas y 30 operaciones** (7 etiquetas: auth, agents, calls, phone-numbers, agent-templates, dashboard, metrics) | [Documentada] |
| Servidores | `servers` **vacío**: la especificación no declara URL base. La página muestra ejemplos con `https://panel.lucidcalls.co/api/...` | [Documentada] + [Comercial] |
| Huella y copia | Descargada de nuevo el 2026-10-28 solo desde la página pública (archivo estático, sin llamar a ninguna operación). `swagger-ui-init.js`: 55 472 bytes, SHA-256 `0cbe0a202529bdd48b56441d100236da94337affd7d822130592fd496299e66c`. JSON extraído (`swaggerDoc`, reserializado con sangría de 2 espacios): `../especificaciones/lucidcalls-openapi-2026-10-28.json`, 50 509 bytes, SHA-256 `67360241219f18cf78cd549e184696bc943a9aec0f47eb7cdfc0b6407eb1ccf7`. Recuento sobre la copia: 24 rutas, 30 operaciones, `servers` vacío. La huella corta `5ca87b2dcec68318` citada antes correspondía a otra serialización del mismo JSON | [Documentada] |
| Autenticación de usuario | `JWT-auth`: HTTP Bearer con un token JWT que devuelve `POST /api/auth/login` (401 si las credenciales son inválidas). La mayoría de las rutas lo exigen | [Documentada] |
| Autenticación de la llamada | `POST /api/calls` **no declara el esquema JWT**; pide el encabezado **`x-api-key`** («API Key del usuario»). Respuestas: 200, 400, 401 «API Key inválida», 402 «Créditos insuficientes» | [Documentada] |
| Duración del JWT | No consta en la especificación. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. | [Sin confirmar] |
| Origen de la `x-api-key` | **No dice** si es la clave de LucidBot, una clave propia de LucidCalls o un valor generado en el panel (la especificación solo la llama «API Key del usuario»; la página ofrece «Obtener API Key») | [Sin confirmar] |

- **No suponer** que la cuenta, el panel, la clave o los créditos de LucidCalls se comparten con LucidBot, LucidSales o LucidVoice: la especificación solo dice que LucidCalls guarda la clave de API de LucidBot y puede ejecutar un flujo suyo.
- Existen en la especificación **esquemas sin ruta publicada**: compra de créditos (`PurchaseCreditsDto`), recarga automática (`UpdateAutoRechargeConfigDto`, con umbral, monto y tope mensual), planes de pago, créditos promocionales y un token de inicio de sesión único (`SuperSsoTokenDto`). Que no tengan ruta no prueba que no existan en el servicio; tampoco que se puedan usar: **[Sin confirmar]**.

### Contraste entre la especificación archivada y lo publicado (2026-10-28, solo lectura, sin llamadas)

Fuentes: especificación archivada `../especificaciones/lucidcalls-openapi-2026-10-28.json` (releída ese día en `swagger-ui-init.js`: 24 rutas, 30 operaciones, sin clave `webhooks`, `servers` vacío; misma estructura que la copia, sin nueva huella) frente a `https://lucidcalls.co/` (sección de API, relectura del mismo día).

| Aspecto | Especificación archivada [Documentada] | Sitio `lucidcalls.co` [Comercial] | Diferencia |
|---|---|---|---|
| Ruta de iniciar llamada | `POST /api/calls` | `POST https://panel.lucidcalls.co/api/make-call` (el `operationId` de la especificación se llama `CallsController_makeCall`, de ahí posiblemente el nombre) | Rutas distintas |
| Autenticación de esa llamada | Encabezado `x-api-key` («API Key del usuario»); sin bloque `security` | `Authorization: Bearer <API_KEY>` | Esquemas distintos. En la especificación `Bearer` existe solo como JWT de usuario (`POST /api/auth/login`) para las demás rutas |
| Campos del cuerpo | Obligatorios `agentId` (descrito como agente de Retell), `toNumber`, `fromNumber` (E.164); opcionales `userData`, `lucidbotUserId` | Ejemplo 1: `to`, `agent_id`, `variables`. Ejemplo 2: `phone_number`, `agent_id`, `context`, `call_type`, `max_duration`, `voice_profile` | Los tres conjuntos de nombres difieren; los dos ejemplos del sitio tampoco coinciden entre sí |
| Respuesta | Códigos 200, 400, 401, 402; sin cuerpo tipificado | 200 con `call_id`, `status`, `estimated_cost`, `webhook_url` (formatos de `call_id` distintos entre ejemplos) | El sitio muestra campos que la especificación no define |
| Webhooks | Ninguno (ni ruta ni clave `webhooks`) | «Tiempo real»: inicio, progreso, fin, transcripción; `webhook_url` de relleno (`your-app.com`) | Contradicción abierta; formato y firma desconocidos |
| URL base | `servers` vacío | `https://panel.lucidcalls.co/api/...` | La especificación no declara base; el sitio sí |
| Obtención de clave | No dice (solo «API Key del usuario»; hay `PATCH /api/auth/lucidbot-connection` para la clave de LucidBot) | Botones «Obtener API Key» hacia `/auth/register` | Sin descripción del origen de la `x-api-key` |
| Documentación | La propia Swagger | Enlaza a `/api/swagger` y a una lección de la comunidad (restringida; contenido no usado aquí) | Las guías y ejemplos de código están tras acceso restringido |
| SDK | Ninguno mencionado | Dos listas distintas (Python/Node/PHP/REST frente a Python/Node/PHP/Ruby/Go) | Sin página de SDK |
| Latencia | No aplica | «<200 ms» y «<500 ms» | Contradicción interna del sitio |

Conclusión: para diseñar, prevalece la especificación; ni la ruta `make-call`, ni el esquema `Bearer`, ni los webhooks del sitio tienen respaldo en ella. Ninguna de las dos descripciones está [Comprobada]. Si el sitio es más reciente que la especificación (la página no tiene fecha) es [Sin confirmar].

## 5. Entradas, salidas, eventos y webhooks

- **Entradas** de una llamada: ver sección 2 (agente, números en E.164, datos adicionales, contacto de LucidBot) [Documentada, S-CALLS].
- **Salidas**: la especificación documenta solo códigos 200/400/401/402 de `POST /api/calls` sin cuerpo de respuesta definido; el detalle de llamada y el historial devuelven datos que el documento no tipifica en las rutas leídas. La especificación solo menciona filtros del historial por búsqueda en la transcripción, motivo de desconexión y rango de duración, y un campo de costo en créditos; otros datos de la llamada no constan en la especificación ni en `lucidcalls.co` [Sin confirmar]. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. [Documentada, parcial].
- **Datos que vuelven a LucidBot:** los «campos a extraer» se escriben en campos del contacto de LucidBot y se puede lanzar un flujo posterior a la llamada [Documentada, S-CALLS]. Cómo y cuándo se escriben (al terminar, en tiempo real) no se documenta [Sin confirmar].
- **Webhooks:** la **especificación no define ninguno**. La página de venta afirma «webhooks en tiempo real» con eventos de inicio, progreso, fin y transcripción, y su ejemplo de respuesta incluye un `webhook_url` [Comercial]. **Contradicción documentada en la sección 11**: no hay forma pública de saber el formato ni la firma de esos eventos.
- Eventos entrantes (llamada recibida): la página habla de llamadas «salientes y entrantes»; la especificación filtra por `inbound`/`outbound` pero no documenta cómo se asigna un agente a un número entrante [Comercial + Documentada parcial].

## 6. Relación con contactos, pedidos, catálogo y CRM

- **Contactos de LucidBot:** una llamada puede llevar el identificador de un contacto de LucidBot; los campos extraídos se destinan a campos de LucidBot [Documentada, S-CALLS]. El teléfono destino se pasa por la solicitud, no se lee del contacto: lo debe aportar el flujo que llama (inferencia desde el esquema; no se probó).
- **Pedidos y catálogo:** ni la especificación ni la página describen una lectura de pedidos o catálogo de LucidSales. La página de LucidSales dice que las llamadas con IA «son una plataforma aparte» que se puede integrar para confirmar pedidos o recuperar carritos [Comercial, `lucidsales.co`]. Qué datos de un pedido recibe el agente depende de lo que el flujo pase en los «datos adicionales del usuario» [Sin confirmar].
- **CRM:** la página promete «sincronización bidireccional» con CRM y ERP [Comercial]; la especificación solo documenta la ruta hacia LucidBot (campos y flujo). **[Sin confirmar]** cualquier otra sincronización.

## 7. Costos o créditos

| Dato | Valor | Fuente y fecha | Marca |
|---|---|---|---|
| Precio por uso | 0,18 USD por 1 000 créditos, que equivalen aproximadamente a **1 minuto**; cobro **por segundo** (0,003 USD/s) | `lucidcalls.co`, 2026-10-28 | [Comercial] |
| Mensualidad | Ninguna; «sin mínimos ni contratos»; créditos sin vencimiento | `lucidcalls.co`, 2026-10-28 | [Comercial] |
| Voces e integraciones | «Todas las voces incluidas», acceso a API e integraciones sin costo adicional | `lucidcalls.co`, 2026-10-28 | [Comercial] |
| Créditos de bienvenida | El sitio muestra «INICIA HOY Y RECIBE 20,000 CRÉDITOS»; las condiciones reales son [Sin confirmar]. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. | `lucidcalls.co`, 2026-10-28 | [Comercial] / [Sin confirmar] |
| Recarga automática | Esquema con umbral, monto y límite mensual; método de pago **Stripe** nombrado en la especificación | Especificación, 2026-10-28 | [Documentada] (sin ruta) |
| Facturación aparte de LucidBot y LucidSales | LucidSales lo afirma: las llamadas no van en su plan | `lucidsales.co` FAQ, 2026-10-28 | [Comercial] |

- Cada llamada es **gasto real** y una comunicación a un tercero. Una llamada de prueba también cuesta.
- Los 300 minutos por 54 USD de la comparativa y el «ahorro del 55 %» son un cálculo de la página; la «competencia» no se identifica.

## 8. Errores, diagnóstico y recuperación

- Códigos documentados de `POST /api/calls`: 400 datos inválidos, 401 clave inválida, **402 créditos insuficientes** [Documentada, S-CALLS]. Registro: 400 y 409 (correo repetido). Login: 401. Agentes: 400 y 401. La especificación archivada documenta 404 en 9 operaciones (teléfonos, agentes, plantillas y detalle de llamada); no documenta 403, 429 ni 5xx.
- No se documenta un formato común de error, ni si una llamada fallida a mitad de conversación devuelve crédito, ni qué estado queda en el historial (motivos de desconexión como `user_hangup` aparecen solo como ejemplo de filtro).
- **Diagnóstico posible sin gastar** (cuando haya autorización): consultar el historial y las métricas (lecturas) para ver estados, motivos de desconexión y créditos consumidos [Documentada].
- **Recuperación:** una llamada no se puede deshacer. Antes de producción: probar con agentes y números propios de TICDS, flujo posterior a la llamada que registre el resultado en el contacto, y respaldo por texto o WhatsApp si la llamada falla (diseño nuestro, no verificado).

## 9. Permisos, datos tratados y aprobación de TICDS

- **Datos tratados:** número de teléfono del contacto, **voz** de la llamada y su transcripción (la especificación permite buscar en ella y la página habla de transcripciones en vivo), los campos que se extraen y cualquier otro dato de la llamada que pudiera guardarse ([Sin confirmar] en fuente pública); credenciales (correo y contraseña de la cuenta, clave de LucidBot guardada en LucidCalls) [Documentada + Comercial].
- **Proveedores externos visibles en la especificación:** el parámetro de agente se describe como «ID del agente de **Retell**», el ejemplo de voz usa el prefijo `11labs-` (ElevenLabs), el modelo de ejemplo es `gpt-4o` y los pagos se mencionan con Stripe. Es lo que dice el texto de la especificación; **no hay política de privacidad ni términos publicados de LucidCalls** que se hayan podido leer (los enlaces del pie de página `terminos` y `privacidad` no dirigen a una página: `terminos-de-servicio.html` y `politica-de-privacidad.html` en ese dominio devolvieron 404) [Sin confirmar].
- **Acciones que requieren aprobación explícita de TICDS** (nivel 3; nunca por una página o un video): crear cuenta; conectar la clave de LucidBot de un cliente; **iniciar cualquier llamada** (envío a un tercero con costo); comprar créditos o activar recarga automática; crear, modificar o borrar agentes y números; verificar números por SMS; asignar un flujo posterior a la llamada; cualquier consulta con datos reales de clientes (historial, grabaciones, transcripciones).
- **Cumplimiento (por validar con el cliente, no con esta ficha):** consentimiento del contacto, horarios, identificación como IA, conservación de grabaciones. La página llama a la IA «100 % humana» y los videos dicen que la mayoría cree hablar con una persona: es un riesgo de transparencia a revisar en cada cliente.
- **Secretos:** correo y contraseña de LucidCalls, JWT y claves de API se tratan como secretos (AGENTS.md, regla 6). Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.

## 10. Fuentes revisadas

Todas con fecha de consulta 2026-10-28 salvo indicación.

| ID | Fuente | Tipo | Estado | Resultado |
|---|---|---|---|---|
| E-LC-1 | https://lucidcalls.co | Comercial | Leída | Descargada; ficha de producto, precios, 8 agentes, FAQ, pie de página |
| E-LC-2 | https://panel.lucidcalls.co/api/swagger (+ `swagger-ui-init.js`) | Especificación | Leída | OpenAPI 3.0.0 embebida; 24 rutas / 30 operaciones; ver sección 4. **No se ejecutó ninguna operación** |
| E-LC-2b | https://panel.lucidcalls.co/api/swagger/swagger-ui-init.js (relectura) y `/api/swagger.json` | Especificación | Leída | 2026-10-28: el JS contiene `swaggerDoc` con 24 rutas / 30 operaciones, sin `webhooks`, `servers` vacío; `/api/swagger.json` da 404. Sin operaciones ejecutadas |
| E-LC-1b | https://lucidcalls.co/ (relectura de la sección de API) | Comercial | Leída | 2026-10-28: ejemplo `POST /api/make-call`, `Bearer`, webhooks, SDK, enlace a Swagger; base del contraste de la sección 4 |
| E-LC-3 | https://panel.lucidcalls.co/auth/register | Comercial | Localizada | Responde 200; no se rellenó ni se envió |
| E-LC-4 | https://stage.lucidbot.co (menú «Nuestras Apps») | Comercial (sitio de pruebas) | Leída | Lista LucidCalls entre las apps; **no confirma disponibilidad** (ver `catalogo.md`) |
| E-LC-5 | https://lucidsales.co (FAQ y datos estructurados) | Comercial | Leída | Dice que las llamadas con IA son una plataforma aparte con precio propio |
| E-LC-6 | https://lucidcalls.co/terminos-de-servicio.html y `/politica-de-privacidad.html` | Legal | Pendiente de acceso | 404 (rutas supuestas; la página no enlaza a ninguna real) |
| E-LC-7 | https://calls.lucidbot.co (enlace que aparece en `lucidcalls.co` y `lucidsales.co`) | Comercial | Pendiente de acceso | El nombre de dominio **no resuelve** |
| E-LC-8 | Búsqueda web «LucidCalls agentes de llamadas con IA lucidbot» | Búsqueda | Leída | Sin resultados del producto; solo competidores de terceros |
| V-LC-1 | Video `kzbQg2Uf_oM` (2026-06-16, 1:09) | Video comercial | Leída (transcripción) | `../videos/fichas/2026-10-28-kzbQg2Uf_oM.md` |
| V-LC-2 | Video `7clMwdZYLpY` (2026-04-22, 1:04) | Video comercial | Leída (transcripción) | `../videos/fichas/2026-10-28-7clMwdZYLpY.md`; demostración de restaurante |
| V-LC-3 | Video `usgqwuH5cFc` (2026-04-23, 1:06) | Video comercial | Leída (transcripción) | `../videos/fichas/2026-10-28-usgqwuH5cFc.md`; anuncia lanzamiento el 2026-04-28 |
| V-LC-4 | Video `wzw7vl8pnzI` (2026-03-17) | Video comercial | Leída (transcripción) | Menciona «Lucid Call» como otro producto de agentes telefónicos |
| V-LC-5 | Directo `toTIz8rp-Is` «GRAN LANZAMIENTO LucidCalls + landing con IA» | Video | Leída (transcripción, 2026-11-10; sin subtítulo 0:00-5:24 ni en el cierre) | Sin revisión visual. Ficha `videos/fichas/2026-11-10-toTIz8rp-Is.md`: registro con la clave de API de LucidBot, verificación del número de salida, cobro por segundos, sin créditos de regalo en ese momento [2:12:27] (contradice V-LC anteriores) |
| C-LC-1 | Skool: material sobre LucidCalls (no hay un curso con ese nombre en el inventario de aula) | Comunidad y aula (restringida) | Leída fuera de Git | Sin detalle en esta ficha |

- No existe artículo del centro de ayuda sobre LucidCalls en `cobertura-2026-10-25.md` ni `cobertura-2026-10-27.md` (búsqueda por «Calls», «llamada», «call center»).
- Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. Detalle fuera de Git.

## 11. Dudas y contradicciones pendientes

**Contradicciones**
1. **Endpoint y autenticación de la llamada.** La página de venta muestra `POST /api/make-call` con `Authorization: Bearer <clave>` y cuerpos con `to`, `phone_number`, `variables` o `context` (dos ejemplos distintos entre sí); la especificación publicada define `POST /api/calls` con `x-api-key` y los campos `agentId`, `toNumber`, `fromNumber`. No se probó ninguno. **Prevalece la especificación para diseñar; la página es ilustrativa.**
2. **Webhooks.** La página los promete; la especificación no define ninguno.
3. **Latencia.** «Menos de 500 ms» y «menos de 200 ms» en la misma página.
4. **SDK.** «Python, Node, PHP y REST» frente a «Python, Node.js, PHP, Ruby y Go»; no se encontró ninguna página de SDK.
5. **Créditos de bienvenida.** El sitio los anuncia (20 000); su vigencia real es [Sin confirmar]. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.
6. **Dominios.** El sitio enlaza a `calls.lucidbot.co`, que no resuelve; el correo de soporte visible usa el dominio de LucidBot y el enlace de correo del sitio apunta a un dominio distinto (`lucidcalls.com`, no `lucidcalls.co`).
7. **Nombre.** El producto se llama LucidCalls en el sitio y el menú, pero el locutor y los títulos de los shorts dicen «LucidCall». Y **LucidSales** llama «Lucid Voice» a la llamada de confirmación con IA en su propia página (`lucidsales.co`), cuando LucidVoice es el producto de voz sintética. No se debe equiparar LucidCalls con LucidVoice.

**Cinco dudas clave**
1. Qué es exactamente la `x-api-key` de `POST /api/calls` y de dónde se obtiene (¿la de LucidBot?).
2. Países permitidos para origen y destino, y requisitos legales (consentimiento, horario, grabación).
3. Qué proveedores externos procesan voz, texto y grabaciones, y dónde se almacenan (términos y privacidad no localizados).
4. Formato real de webhooks y de la respuesta de llamada, historial y transcripción.
5. Si existe un entorno de pruebas o saldo de prueba sin costo (hoy: ninguno documentado; toda prueba real consume créditos).
