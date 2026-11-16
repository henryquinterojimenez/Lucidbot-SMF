# Catálogo de procedimientos de LucidVoice (conocimiento público)

| Campo | Valor |
|---|---|
| Fecha | 2026-11-10 · Tarea T-20261110-23 · Cliente: común |
| Producto | LucidVoice (lucidvoice.co, panel `panel.lucidvoice.co`): texto a voz y clonación de voz con IA del ecosistema LucidBot (lucidbot.co). Variantes: «Lucid Voice», «Voice API». No es Lucidchart, Lucidspark ni Lucide.ai. **No es el producto de llamadas telefónicas**: esas son LucidCalls (`procedimientos/lucidcalls.md`). Para pedidos, `procedimientos/lucidsales.md` |
| Alcance | Procedimientos de cuenta, créditos, clonación, generación de audio, integración con LucidBot y LucidSales y consulta de la API, recopilados **solo de lo ya analizado en este repositorio**. No hubo solicitudes web, ni cuenta, ni llamadas a la API, ni clonación de voces, ni consumo de créditos |
| Excluido | Skool, Lucid Academy, Notebook y todo `clientes/`. Los audios remiten a tutoriales y cursos de la comunidad: aquí solo se anota que existen; su contenido no se usó |
| Fuentes usadas | `ecosistema/lucidvoice.md`, `ecosistema/matriz-integraciones.md`, `ecosistema/lucidsales.md`, `ecosistema/lucidcalls.md`, `ecosistema/catalogo.md`, `ecosistema/afirmaciones-a-verificar.md`; `api-voice-2026-10-27.md`; `especificaciones/voice-openapi-2026-10-27.json`; fichas de `videos/fichas/` y evaluaciones `videos/evaluacion-fichas-2026-11-10*.json` (hallazgos ya corregidos: p. ej. el límite de 20 MB se cuenta «en su totalidad» según `rryUW1rK8FU` [13:59]) |
| Advertencia de vigencia | **La mayoría de los videos no tienen fecha.** Se conocen: la serie numerada de julio de 2025 (`3OKc0acnlkY`, `A04AjMkTUkw`, `Q7XefgFQWIg`, `Jn3mlRbHwQs`, `D6C1d91NX5s`, `dnEGRKfAzCg`), los cortos de 2026-03 y 2026-04 (`wzw7vl8pnzI`, `i6TvI6M40RU`) y la versión renovada del 2026-08-26 (`82yhOAu6eNQ`). El único artículo de ayuda es de 2025-07 y el producto se renovó después (`E-LV:129`, `:91`). **Los precios, créditos, modelos y límites cambian**: tratarlos como datos antiguos hasta verificarlos |

## Leyenda de estados

- **Documentado**: lo describe el sitio comercial, la especificación OpenAPI, las condiciones de servicio o un artículo de ayuda. Aquí «Documentado» significa **especificación** (`especificaciones/voice-openapi-2026-10-27.json`: 8 operaciones, copia del 2026-10-27; el 2026-10-28 se confirmó que dos servidores sirven el mismo archivo, `E-LV:61`; ninguna operación ejecutada) o las condiciones de servicio relatadas en `ecosistema/lucidvoice.md`.
- **Observado en video (solo audio)**: lo dice un video del canal oficial, con la transcripción automática y sin imágenes. La variante con fotogramas solo se usaría si la ficha registrara una «Revisión visual» en esos instantes: **ninguna ficha usada la registra** (`82yhOAu6eNQ` dice expresamente «sin fotogramas»), por eso aquí no hay procedimientos con fotogramas.
- **Probado en una cuenta**: solo con evidencia registrada en el repositorio. Para LucidVoice **no existe ninguna**. Estudiar un tutorial o leer una especificación no demuestra que algo funcione.

Un solo estado por procedimiento. Donde un audio corrobora la especificación (o al revés) se anota en «Fuentes» o «Límites».

## Cómo se citan las fuentes

- `F:<id>` es `videos/fichas/<fecha>-<id>.md` con el tramo tal como lo escribe la ficha, `[mm:ss]` o `[h:mm:ss]` (`rryUW1rK8FU` y `Kt_qjYcZ8Ss` usan minutos acumulados). Fechas de las fichas:
  - 2026-10-24: `82yhOAu6eNQ`
  - 2026-10-27: `3OKc0acnlkY`, `A04AjMkTUkw`, `D6C1d91NX5s`, `Jn3mlRbHwQs`, `Q7XefgFQWIg`, `dnEGRKfAzCg`
  - 2026-10-28: `i6TvI6M40RU`, `wzw7vl8pnzI`
  - 2026-11-08: `NpBQ1ch6RLc`, `WaxTeWlzZbQ`
  - 2026-11-10: `DCVDVzsXXec`, `Kt_qjYcZ8Ss`, `X09zm4AF2Qg`, `Zijw0KKc-AI`, `a4ya3UbN9-A`, `rryUW1rK8FU`, `toTIz8rp-Is`
- `S-LV:<línea>` es `especificaciones/voice-openapi-2026-10-27.json:<línea>`. `A-LV:<sección>` es `api-voice-2026-10-27.md`. `E-LV:<línea>` es `ecosistema/lucidvoice.md`; `E-MI:<línea>`, `ecosistema/matriz-integraciones.md`.
- Los subtítulos deforman el nombre («Lucit Boys», «Lucid Boys», «los boys», «Lucit Voice»). Las equivalencias van marcadas como interpretación. Los modelos salen como «Lucit Flash» y «Lucit Pro».
- Las comparaciones con ElevenLabs («cuatro veces», «cinco veces más económico») y las cifras de ahorro son declaraciones comerciales sin verificar.

## Índice

| Área | Código | Procedimientos |
|---|---|---|
| 1. Cuenta, token y créditos | CUE | LV-01 a LV-04 |
| 2. Voces: clonar, ajustar, importar | VOZ | LV-05 a LV-09 |
| 3. Generar audio | AUD | LV-10 a LV-11 |
| 4. API: saldo, pagos y consumo | API | LV-12 a LV-13 |
| 5. Integración con LucidBot y LucidSales | INT | LV-14 a LV-18 |
| 6. Consentimiento | CON | LV-19 |

Después: *Integración con LucidBot: lo especificado frente a lo dicho en audio* y *Contradicciones y dudas abiertas*.

**Aviso de TICDS sobre acciones con efectos** (regla común del repositorio, no afirmación del producto): crear cuenta, **generar audio** (consume créditos), **clonar una voz** (créditos y datos biométricos, solo con consentimiento escrito de la persona), importar voces públicas, comprar paquetes o activar la recarga automática, conectar el token a un bot del cliente, y consultar `validate`, `pays/list` o `use/list` (saldo, compras y URL de audios del cliente) requieren aprobación explícita y la política del cliente (`E-LV:108`).

---

# 1. Cuenta, token y créditos

### LV-01 · Crear la cuenta de LucidVoice
- **Objetivo**: tener una cuenta propia para generar y clonar voces.
- **Requisitos**: nombre de la empresa, nombre completo de quien registra, celular, correo y contraseña (el audio de `rryUW1rK8FU` no dice si el celular es obligatorio).
- **Pasos**:
  1. Entrar a la página de registro: los audios remiten a la descripción del video o a la pantalla; el sitio es `lucidvoice.co` y el panel `panel.lucidvoice.co` (`E-LV:56`).
  2. Escribir el nombre de la empresa.
  3. Escribir el nombre, el celular, el correo y la contraseña, y pulsar «registrarse».
  4. En el panel aparecen el token (que se ve y se copia) y los accesos a las voces, los pagos y el uso.
- **Límites**: los créditos iniciales se dicen de formas distintas (véase Contradicciones, punto 1). El registro desde un país distinto de Colombia sirve aunque el formulario solo muestre Colombia (`rryUW1rK8FU`). Puede usarse el mismo usuario de LucidBot o uno nuevo, «no afecta nada» (paráfrasis del directo). **Interpretación de TICDS (no es una cita)**: la cuenta de LucidVoice es propia y no se reutiliza la de LucidBot (`E-LV:46`).
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `F:A04AjMkTUkw` [00:04-01:57]; `F:rryUW1rK8FU` [09:19-10:50], [33:58-34:45], [39:21-40:07]; `F:WaxTeWlzZbQ` [00:00-00:47]; `F:82yhOAu6eNQ` [00:43-01:04]; `E-LV:46`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dirección real del registro, campos obligatorios y nombres de las secciones del panel.

### LV-02 · Obtener y guardar el token (clave de API)
- **Objetivo**: conseguir la clave con la que el bot o una integración usa LucidVoice.
- **Requisitos**: cuenta de LucidVoice (LV-01).
- **Pasos**: en el panel, copiar el token (se ve y se copia al hacer clic); el sitio la ubica en la «sección de desarrolladores» (`E-LV:60`). La especificación pide enviarla en el encabezado `Authorization` («Ingrese su apiKey obtenido en el panel de usuario»).
- **Límites**: no se documenta prefijo (`Bearer`), caducidad ni rotación; el sitio muestra la clave en crudo. La clave identifica al negocio. **No suponer** que sea intercambiable con la clave de LucidBot ni con el JWT de LucidCalls (`A-LV` §4 para la clave de LucidBot; `E-LV:65` para el JWT de LucidCalls). Es un secreto: en LucidBot suele quedar en un campo personalizado del bot, que hay que inventariar sin copiar su valor a informes.
- **Errores frecuentes**: el audio no dice de qué pantalla se copia el token para pegarlo en LucidBot (`F:D6C1d91NX5s`).
- **Fuentes**: `S-LV:5-10`; `F:A04AjMkTUkw` [01:10-01:24]; `F:rryUW1rK8FU` [09:19-10:50]; `F:WaxTeWlzZbQ` [04:38-05:20]; `E-LV:59-60`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ubicación exacta del token en el panel.

### LV-03 · Recargar créditos y ver pagos y consumos
- **Objetivo**: mantener saldo y revisar lo gastado en el panel.
- **Requisitos**: cuenta; tarjeta.
- **Pasos**:
  1. Entrar a «recargar créditos» y elegir pesos colombianos o dólares.
  2. Poner los datos de la tarjeta, pagar y pulsar «finalizar» tras el mensaje de pago exitoso.
  3. En «pagos» se ven los créditos aplicados y el valor; en «consumos» se ven los de la plataforma y los de LucidBot (texto convertido a audio y créditos gastados).
- **Límites**: en la serie de 2025 la recarga «actualmente no se encuentra en automático»; el historial de consumos mostraba «las 300 últimas» solicitudes (2025). En la versión de 2026 la sección «uso» guarda los audios y muestra texto, créditos, origen, voz, modelo y fecha. Paquetes del sitio: 100 000 créditos por 8 USD, 500 000 por 40 USD y 1 000 000 por 80 USD, pago único y sin vencimiento (`E-LV:85`); el directo dice que «solamente tenemos paquetes de 8». Los créditos no son reembolsables salvo ley (`E-LV:94`). Cobro con Stripe.
- **Errores frecuentes**: quedarse sin saldo sin notarlo (el bot sigue en texto, véase LV-16).
- **Fuentes**: `F:Q7XefgFQWIg` [00:04-01:46]; `F:rryUW1rK8FU` [10:50-13:07], [32:25-33:58], [35:31-36:16]; `F:82yhOAu6eNQ` [08:12-08:56]; `E-LV:85-94`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde está «recargar créditos» (panel de LucidVoice o de LucidBot), montos disponibles y columnas de pagos y consumos.

### LV-04 · Configurar la recarga automática
- **Objetivo**: evitar quedarse sin saldo.
- **Requisitos**: haber comprado al menos un paquete; método de pago agregado.
- **Pasos**: en la pestaña de recarga automática, elegir un umbral de créditos (el ejemplo es 10.000) y cuánto recargar (el ejemplo es 100.000), con un límite mensual de gasto opcional; guardar. Si no aparece la pestaña, hay que comprar al menos un paquete (dicen «$8»); se agregan métodos de pago.
- **Límites**: es una acción de pago; sin tope mensual puede generar gasto sin control (observación de la ficha). Quien tenga créditos de la versión anterior los conserva. Que el directo de `rryUW1rK8FU` diga que no está en automático es anterior (interpretación de las fichas).
- **Errores frecuentes**: configurarla sin límite mensual.
- **Fuentes**: `F:82yhOAu6eNQ` [10:26-11:57]; `F:rryUW1rK8FU` [32:25-33:58]; `E-LV:90`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla y valores permitidos.

---

# 2. Voces: clonar, ajustar, importar

### LV-05 · Clonar una voz desde el panel
- **Objetivo**: crear una voz propia para audios de anuncios y para el bot.
- **Requisitos**: audio en MP3, M4A o «W» (interpretación: WAV) con un buen micrófono (puede ser el de un celular), sin ruidos externos y sin que la persona lea; las muletillas no son problema. Consentimiento de la persona (LV-19).
- **Pasos**:
  1. Abrir «clonar voz» y subir el audio: hasta 10 archivos cuya suma no pase de 5 minutos, o grabar la voz desde la interfaz.
  2. Poner un nombre (se recomienda indicar acento o ciudad y país), confirmar y pulsar «convertir».
  3. Esperar: unos 20 segundos según los audios de 2025; en otros, de 30 segundos a minuto y medio.
  4. La voz queda en «Mis voces»: se puede escuchar y ajustar (LV-07) y marcarla pública o privada.
- **Límites**: 5 minutos y 20 MB en total (véase Contradicciones, punto 3); «cada cuenta solamente puede clonar una sola voz» según un directo, y clonar otra tiene un costo en créditos que se dice de formas distintas (punto 2). Por ahora una sola voz por bot. Las voces pueden ser de cualquier país, acento o idioma.
- **Errores frecuentes**: pasar de 5 minutos o de 20 MB en total da error; audios con ruido; audio leído.
- **Fuentes**: `F:Jn3mlRbHwQs` [00:04-02:23]; `F:82yhOAu6eNQ` [03:38-04:48]; `F:rryUW1rK8FU` [13:07-16:07], [27:05-28:37], [29:23-30:08]; `F:a4ya3UbN9-A` [0:51:36-0:57:41]; `F:NpBQ1ch6RLc` [00:45-02:25]; `F:i6TvI6M40RU` [00:12-00:42]; `E-LV:32-33`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de clonar voz, lista completa de formatos y mensaje de éxito.

### LV-06 · Clonar una voz por API (`POST /voice/public/clone`)
- **Objetivo**: crear una voz clonada desde un sistema externo.
- **Requisitos**: clave en `Authorization`; archivos de audio (`files`, mp3, m4a o wav) y `apiVoiceTitle` (obligatorios); `country` (ISO 3166-1 alpha-2) y `sexo` (`mujer`, `hombre`, `niña`, `niño`) opcionales.
- **Pasos**: enviar la solicitud `multipart/form-data`; la respuesta trae `isSuccess`, `voiceId` y `previewUrl`.
- **Límites**: duración de 10 segundos a 5 minutos y peso «máximo de 20MB entre todos» (la descripción del parámetro dice «Máximo 20MB cada uno.»). La primera clonación es gratuita solo tras la primera compra de un paquete; las demás cuestan créditos. Procesa el material de voz de una persona (consentimiento y datos personales).
- **Errores frecuentes**: 400 datos inválidos; 401 clave inválida; 402 créditos insuficientes; 500 error interno.
- **Fuentes**: `S-LV:173-274`; `A-LV` §5, §7; `E-LV:105-106`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica; falta comprobar con una cuenta de pruebas autorizada y consentimiento.

### LV-07 · Ajustar la voz: emoción, modelo, velocidad, volumen y visibilidad
- **Objetivo**: afinar cómo suena la voz clonada.
- **Requisitos**: voz creada (LV-05).
- **Pasos**:
  1. Escuchar la voz y elegir la emoción (feliz, triste, enojo, temor, disgusto, sorpresa o neutral).
  2. Elegir la versión: Flash (respuestas rápidas, voz de la plataforma, suena como un audio de celular) o Pro (mayor calidad, guiones y anuncios).
  3. Ajustar velocidad, volumen, tono, frecuencia de muestreo, tasa de bits y canales; marcar la voz como pública o privada; guardar.
- **Límites**: el audio recomienda probar y dejar los valores por defecto; mover velocidad y volumen «un punto» a la vez. Flash gasta 0.6 créditos por carácter y Pro un crédito por carácter según un audio; el sitio los llama LucidFlash 2.8 y LucidPro 2.8 (Contradicciones, punto 6). La API no expone estos ajustes (solo texto, voz e idioma, `E-LV:34`).
- **Errores frecuentes**: no calibrar cada voz (cada una se calibra distinto, según el directo de `DCVDVzsXXec`).
- **Fuentes**: `F:Jn3mlRbHwQs` [01:38-03:55]; `F:WaxTeWlzZbQ` [01:33-03:06]; `F:82yhOAu6eNQ` [08:57-10:03]; `F:rryUW1rK8FU` [15:22-16:07]; `F:DCVDVzsXXec` [0:46:40-0:53:34].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombres exactos de las versiones y valores por defecto.

### LV-08 · Listar e importar voces públicas
- **Objetivo**: buscar voces públicas y agregarlas a las del negocio.
- **Requisitos**: para importar, clave en `Authorization`; el `apiVoiceId` de la voz.
- **Pasos**: `GET /voice/public/list` (la clave es opcional: sin ella solo voces públicas de cualquier negocio; con ella se añaden las privadas propias) con `page`, `limit`, `search`, `country`, `sexo`, `onlyPublic` y `onlyPrivate`; `POST /voice/public/{apiVoiceId}/import` agrega la voz pública al negocio. En el panel, «Mis voces» tiene búsqueda por nombre y por país y permite importar las públicas.
- **Límites**: solo se pueden importar voces públicas (403 si no lo es; 409 si ya se importó). Usar voces públicas de terceros para un cliente de TICDS requiere decisión humana; la retirada posterior de una voz no invalida audios ya generados. `list` sin clave es lectura, pero igual es una llamada externa.
- **Errores frecuentes**: 404 voz no encontrada.
- **Fuentes**: `S-LV:275-479`; `F:82yhOAu6eNQ` [04:48-05:23]; `E-LV:39`, `E-LV:107`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### LV-09 · Completar el acento o la ciudad y país de una voz pública propia
- **Objetivo**: que una voz que se dejó pública sea buscable.
- **Requisitos**: tener voces clonadas marcadas como públicas.
- **Pasos**: en la configuración de la voz, completar acento o ciudad y país y guardar.
- **Límites**: según el audio, las voces sin esa configuración se desactivan para tener una base limpia y buscable (el subtítulo dice lo contrario; la ficha lo corrige por el contexto, interpretación). Se aconseja nombrar las públicas con su acento o ciudad.
- **Errores frecuentes**: dejar voces públicas sin la información pedida.
- **Fuentes**: `F:82yhOAu6eNQ` [05:23-06:24]; `F:rryUW1rK8FU` [36:16-37:03].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de configuración de la voz.

---

# 3. Generar audio

### LV-10 · Crear y descargar un audio en el panel
- **Objetivo**: generar un audio para mensajes iniciales o guiones de anuncios.
- **Requisitos**: una voz en «Mis voces» (propia o importada); saldo de créditos.
- **Pasos**:
  1. Abrir «crear audio» y pegar el texto tal como se quiere oír.
  2. Elegir la voz (aparecen las clonadas o importadas, con buscador) y el idioma.
  3. Pulsar «generar audio», escucharlo y descargarlo en MP3 para subirlo a LucidBot o a un editor de video.
- **Límites**: sin emojis ni signos extraños, solo comas, puntos y puntuación, sin corchetes; si no, salen ruidos o pausas raras. En 2026 el límite era de unos 5 minutos y 5 000 caracteres por audio (a ampliar) y los audios quedan en «uso»; en 2025 el audio se eliminaba al cambiar de pestaña (Contradicciones, punto 9). Flash para WhatsApp y Pro para guiones. Un audio pregrabado no descuenta crédito después de creado.
- **Errores frecuentes**: cambiar de pestaña sin descargar (versión de 2025); texto con corchetes o emojis.
- **Fuentes**: `F:Jn3mlRbHwQs` [03:10-05:40]; `F:rryUW1rK8FU` [16:07-18:23], [34:45-35:31]; `F:82yhOAu6eNQ` [06:31-08:56]; `F:WaxTeWlzZbQ` [03:06-03:53]; `F:a4ya3UbN9-A` [0:54:37-0:58:26].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombres exactos de los botones y del selector de voz e idioma.

### LV-11 · Generar audio por API (`POST /voice/text2speech` y `.../realtime`)
- **Objetivo**: convertir texto en voz desde un flujo o sistema externo.
- **Requisitos**: clave en `Authorization`; `text` y `voiceId` obligatorios; `language` opcional, **en inglés** (Spanish, English, French, German, Italian, Portuguese, Dutch, Russian, Chinese, Japanese, Korean).
- **Pasos**: `text2speech` responde `{isSuccess, url}` con la URL del audio; `text2speech/realtime` responde en streaming NDJSON, una línea por fragmento `{"isSuccess":true,"audio":"<base64>","isFinal":boolean}`.
- **Límites**: **cada llamada consume créditos** y no hay idempotencia documentada: un reintento puede cobrar dos veces. Sin límite de texto, vigencia de la URL ni 429 documentados. Los errores del modo en tiempo real pueden llegar con HTTP 200. Hay tres servidores distintos para la misma API (Contradicciones, punto 4); no se probó cuál sirve.
- **Errores frecuentes**: `text2speech` documenta 400, 401, 403 (sin permiso para la voz) y 500, pero no 402 aunque verifica créditos; `realtime` documenta 402 y 404.
- **Fuentes**: `S-LV:34-172`; `A-LV` §5; `E-MI:41`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

---

# 4. API: saldo, pagos y consumo

### LV-12 · Validar la clave y consultar el saldo (`GET /voice/validate`)
- **Objetivo**: comprobar que la clave sigue siendo válida, cuántos créditos quedan y si una voz es accesible.
- **Requisitos**: clave en `Authorization`; `voiceId` opcional.
- **Pasos**: enviar la solicitud; responde `valid`, `credits` y, si se envió `voiceId`, `voice` con `valid`, `accessible` e `isPublic`.
- **Límites**: es lectura, pero **revela el saldo** del cliente; no copiarlo a conocimiento común. No se ejecutó.
- **Errores frecuentes**: 401 con `{isSuccess:false, valid:false, message:"Invalid API key"}`.
- **Fuentes**: `S-LV:480-575`; `A-LV` §7; `E-LV:99`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### LV-13 · Consultar compras y consumo por API (`GET /voice/pays/list`, `GET /voice/use/list`)
- **Objetivo**: leer el histórico de compras de créditos y de consumo.
- **Requisitos**: clave en `Authorization`; `page` y `limit` opcionales.
- **Pasos**: `pays/list` devuelve compras completadas (importes, créditos, título del plan); `use/list` devuelve consumo (créditos, descripción, origen, modelo, voz y la `url` del audio generado). Ambas responden `{data, meta}`.
- **Límites**: datos financieros y URL de audios de clientes; son del negocio del cliente. Las descripciones mencionan equivalentes `GET /histories/...` que no forman parte de la especificación publicada. Sin valores por defecto ni máximo de `page` y `limit`.
- **Errores frecuentes**: 401 con «Invalid API key».
- **Fuentes**: `S-LV:576-807`; `A-LV` §5, §7.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

---

# 5. Integración con LucidBot y LucidSales

### LV-14 · Instalar la plantilla de LucidVoice en LucidBot (token e ID de voz)
- **Objetivo**: conectar el bot con la voz.
- **Requisitos**: cuenta de LucidVoice con su token y una voz clonada o pública; bot de LucidBot.
- **Pasos**:
  1. En la tienda de plantillas, buscar LucidVoice e instalarla en el bot; se crea una carpeta de flujos y campos personalizados, entre ellos el del token.
  2. Copiar el token del panel de LucidVoice; en LucidBot ir a campos personalizados, parte de «campos del bot», editar el campo del token (en un audio, «lucid voice token»), pegarlo y guardar.
  3. Volver al panel de LucidVoice, abrir «mis voces» (o «voces públicas»), copiar el identificador de la voz y pegarlo en el campo del identificador de voz; guardar.
- **Límites**: solo una voz por bot (directo `rryUW1rK8FU`). La plantilla la describe el artículo 11828347 (de 2025-07, solo encabezados y videos; contenido de la plantilla no leído, `E-LV:49`). Los nombres reales de los campos no se conocen (el subtítulo los deforma). El token queda en un campo del bot: inventariarlo como secreto y comprobar quién tiene acceso a los campos del bot.
- **Errores frecuentes**: el audio no dice ninguno; no copiar el token a informes.
- **Fuentes**: `F:D6C1d91NX5s` [00:04-01:19]; `F:NpBQ1ch6RLc` [00:00-02:25]; `F:rryUW1rK8FU` [18:23-19:54], [30:08-30:53]; `E-LV:47`, `E-LV:49`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombre exacto de la plantilla, contenido de la carpeta, nombres de los campos y desde dónde se copian el token y el identificador.

### LV-15 · Mensaje inicial con voz y el campo «respuesta»
- **Objetivo**: saludar con la voz del bot sin ElevenLabs.
- **Requisitos**: plantilla instalada (LV-14); flujos de la plantilla de e-commerce (en el audio, «versión dos», «mensajes iniciales», «producto uno»).
- **Pasos**:
  1. En el mensaje inicial, quitar el paso de ElevenLabs y el paso de enviar el audio, porque «ya el mismo Lucit Boys envía el audio».
  2. Con la acción «establecer un campo personalizado», poner el saludo (con el nombre del contacto) en el campo «respuesta».
  3. Iniciar el flujo de LucidVoice y conectarlo.
  4. Probar enviando el mensaje inicial desde la bandeja de entrada; el saludo llegó unos 3 segundos después.
- **Límites**: LucidVoice toma el texto del campo «respuesta»: «él toma lo que está en el campo respuesta»; si una automatización guarda el texto en otro campo, no se convierte. La transcripción no permite saber si lo que llegó fue audio o texto.
- **Errores frecuentes**: usar un campo distinto de «respuesta»; un fallo de audio durante un directo (hubo una disculpa del presentador).
- **Fuentes**: `F:dnEGRKfAzCg` [00:04-02:20], [03:57-04:51]; `F:rryUW1rK8FU` [19:54-22:59], [24:29-26:20].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde están «versión dos» y «producto uno» y el nombre exacto del flujo de LucidVoice.

### LV-16 · Respuestas del asistente en audio y respaldo en texto
- **Objetivo**: que el asistente conteste en audio cuando el cliente manda audio.
- **Requisitos**: plantilla instalada; campo «respuesta» (LV-15).
- **Pasos**:
  1. En el asistente de ventas, en la rama «cuando es audio», iniciar el flujo de LucidVoice; repetir en el asistente de posventa si se quiere.
  2. OpenAI genera la respuesta y la guarda en el campo «respuesta»; el flujo de la plantilla crea el audio y lo envía.
- **Límites**: si LucidVoice se queda sin créditos o falla, «el sistema va a responder a la persona en texto» (dicho en tres videos; **no comprobado**, y `E-LV:101` lo trata como diseño propio de TICDS sin verificar). Cuando sale el audio solo se manda el audio. «Los audios no se pueden enviar nativos»: el cliente los ve como reenviados. El tipo de voz del bot puede ser LucidVoice, ElevenLabs, OpenAI o texto (véase `procedimientos/lucidsales.md`, LS-05).
- **Errores frecuentes**: usar un campo distinto de «respuesta».
- **Fuentes**: `F:dnEGRKfAzCg` [02:20-04:51]; `F:rryUW1rK8FU` [22:12-24:29], [27:50-28:37], [30:53-32:25]; `F:3OKc0acnlkY` [01:14-01:38]; `F:a4ya3UbN9-A` [0:28:37-0:29:23].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: la rama «cuando es audio» y la opción de ChatGPT que manda audios a LucidVoice.

### LV-17 · Mensaje de inactividad con voz
- **Objetivo**: que solo los mensajes de inactividad salgan en audio.
- **Requisitos**: plantilla de e-commerce con LucidSales y LucidVoice instalado.
- **Pasos**: dejar apagada la respuesta en voz general; en Flujos > la plantilla B3 > automatizaciones > mensajes de inactividad, mandar el texto y activar la automatización de LucidVoice. Alternativa sin IA: crear la acción «enviar mensaje» con un audio pregrabado y la imagen.
- **Límites**: si el mensaje es personalizado (nombre, contexto) se usa la voz; si no, el audio fijo evita gasto. El presentador remite a soporte para el flujo exacto; la ruta «los Excel B3» del subtítulo se interpreta como Flujos > B3.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `F:Kt_qjYcZ8Ss` [62:40-66:32].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: configuración de mensajes de inactividad con LucidVoice.

### LV-18 · Conectar LucidVoice en LucidSales (token e identificador de voz)
- **Objetivo**: usar la voz clonada en el bot de e-commerce.
- **Requisitos**: cuenta de LucidVoice con su token y la voz elegida; cuenta de LucidSales.
- **Pasos**: en LucidSales, «ajustes, integraciones», LucidVoice; pegar el token (la clave) y el identificador de la voz clonada (según un directo, la primera de la lista) y pulsar «conectar».
- **Límites**: el audio no dice cuántas voces admite. La API de LucidSales guarda `lucidvoice_acc_id` en la tienda (`procedimientos/lucidsales.md`, LS-45), pero la especificación no dice cómo se usa. Los pasos posteriores para usar la voz en LucidSales siguen sin documentar (`E-LV:48`). El tipo de voz y el saludo personalizado se configuran en la configuración general (LS-05, LS-09).
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `F:82yhOAu6eNQ` [02:45-03:22]; `F:WaxTeWlzZbQ` [04:38-05:20]; `F:a4ya3UbN9-A` [1:15:59-1:16:45]; `E-LV:48`; `E-MI:78`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de integración con LucidVoice en LucidSales.

---

# 6. Consentimiento

### LV-19 · Documentar el consentimiento antes de clonar una voz
- **Objetivo**: cumplir las condiciones de uso y no clonar la voz de nadie sin autorización.
- **Requisitos**: la persona titular de la voz.
- **Pasos**: antes de subir una muestra (LV-05 o LV-06), obtener la autorización expresa y por escrito del titular y conservarla; al subir la muestra se declara que la voz es propia o que se cuenta con esa autorización.
- **Límites**: las condiciones de servicio (julio de 2026, según `E-LV:106`) prohíben clonar a terceros, permiten pedir prueba del consentimiento y, si se incumple, llevan a borrar la voz y cerrar la cuenta sin reembolso; prohíben también llamadas automatizadas no deseadas, spam y vishing. El aviso de privacidad trata las muestras de voz como datos biométricos y los datos pueden almacenarse en servidores de otros países (`E-LV:105`). En TICDS: clonar solo con consentimiento escrito (`A-LV` §8, propuesta 5). Las condiciones no se releyeron en esta tarea; se citan a través de la ficha.
- **Errores frecuentes**: usar una voz pública de terceros o la de una persona del cliente sin autorización (hipótesis de auditoría de las fichas).
- **Fuentes**: `E-LV:105-107`; `F:Jn3mlRbHwQs` [03:10-03:55]; `F:82yhOAu6eNQ` [03:38-04:48].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

---

# Integración con LucidBot: lo especificado frente a lo dicho en audio

Nada de esto está comprobado en una cuenta. *Especificado* es lo que dice la especificación de LucidVoice (que no menciona LucidBot salvo en la URL del servidor); *Audio* es lo que dicen los videos (solo transcripción, sin imagen).

| Aspecto | Especificado (`S-LV`) | Dicho en audio |
|---|---|---|
| Token | Clave en `Authorization`, «obtenido en el panel de usuario» (`S-LV:5-10`) | Se ve y se copia en el panel; se pega en un campo personalizado del bot (`F:A04AjMkTUkw` [01:10-01:24]; `F:D6C1d91NX5s` [00:04-00:51]; `F:NpBQ1ch6RLc` [00:45-01:31]) |
| Identificador de voz | `voiceId` en `text2speech` y `apiVoiceId` devuelto por `public/list` (`S-LV:275-437`) | Se copia de «mis voces» o «voces públicas» y se pega en el campo del identificador de voz (`F:D6C1d91NX5s` [00:51-01:19]) |
| Plantilla | No hay plantilla ni integración nativa especificada | Plantilla de la tienda que crea una carpeta de flujos y campos personalizados (`F:D6C1d91NX5s`; `F:rryUW1rK8FU` [18:23-19:54]); artículo 11828347 solo con encabezados (`E-LV:49`) |
| Campo «respuesta» | No existe en la especificación (solo `text`, `voiceId`, `language`) | LucidVoice toma el texto del campo «respuesta» (`F:dnEGRKfAzCg` [03:57-04:51]) |
| Cómo llama el bot | La especificación define `POST /voice/text2speech`; que un flujo lo llame con una solicitud a API externa es el uso típico (`E-LV:73`) | La plantilla lo hace sola; no se dice qué servidor usa (Contradicciones, punto 4) |
| Respaldo sin saldo | `realtime` devuelve 402 «Créditos insuficientes»; `text2speech` no documenta 402 (`A-LV` §5) | El bot responde en texto sin error (`F:dnEGRKfAzCg` [03:05-03:57]; `F:3OKc0acnlkY` [01:14-01:38]); sin prueba |
| Eventos | Ninguno: ni especificación ni sitio documentan webhooks (`E-LV:72`) | No se menciona ninguno |
| Cuenta y créditos | Clave por negocio; créditos del negocio (`A-LV` §4, §5) | Registro propio de LucidVoice (`F:A04AjMkTUkw`); los consumos de LucidBot se ven en «consumos» del panel de LucidVoice (`F:Q7XefgFQWIg` [00:49-01:36]) |
| LucidSales | Una tienda guarda `lucidvoice_acc_id` (`especificaciones/lucidsales-openapi-2026-10-28.json:54-63`) | En LucidSales, «ajustes, integraciones», se pega el token y el identificador de voz (`F:WaxTeWlzZbQ` [04:38-05:20]; `F:a4ya3UbN9-A` [1:15:59-1:16:45]) |

---

# Contradicciones y dudas abiertas

1. **Créditos gratis y prueba.** El sitio rotula «20 000 créditos» de bienvenida y el comparativo los pone «por mes» (`E-LV:88`). Videos: 20.000 créditos, unos 40 minutos, el primer mes de lanzamiento (`F:A04AjMkTUkw` [00:51-01:10]; `F:rryUW1rK8FU` [09:19-10:50]); 20.000 créditos y una clonación gratis (`F:82yhOAu6eNQ` [00:43-01:04]); «40,000 token, que es el equivalente a una hora» (`F:NpBQ1ch6RLc` [00:00-00:45]); «Les damos 40,000 créditos gratis» (`F:DCVDVzsXXec` [0:46:40-0:53:34]); una clonación gratuita y una hora y media de audio (`F:wzw7vl8pnzI` [00:22-00:29]; `F:i6TvI6M40RU` [01:08-01:17]). El artículo de 2025-07 dice sin prueba gratuita y 44 dólares (`E-LV:91`). Sin fecha de los videos no se resuelve.
2. **Precio y cantidad de clonaciones.** El sitio y las condiciones dan 20 000 créditos por clonación (`E-LV:87`); con el paquete de 8 USD por 100 000 créditos serían unos 1,6 USD (cálculo de la ficha de `rryUW1rK8FU`). Ese directo dice «tendría un valor aproximado de $3» (y 3.2) para clonar otra voz, y «cada cuenta solamente puede clonar una sola voz» (`F:rryUW1rK8FU` [13:07-16:07], [32:25-33:58]); otro dice clonar otra cuesta 40.000 créditos y «La primera gratis» (`F:DCVDVzsXXec` [0:46:40-0:53:34]). La especificación: la primera clonación es gratuita solo tras la primera compra de un paquete; las demás cuestan créditos (`S-LV:179`), sin límite de voces documentado (`E-LV:41`).
3. **Límite de 20 MB y duración.** La especificación dice «20MB entre todos» y, en el parámetro, «Máximo 20MB cada uno.» (`S-LV:179`, `S-LV:202`). `F:rryUW1rK8FU` [13:52-13:59] dice «en su totalidad» y `F:a4ya3UbN9-A` [0:53:07-0:54:37] dice que la suma no puede superar 5 minutos ni 20 MB: apoyan «entre todos». `F:NpBQ1ch6RLc` [01:31-02:25] dice que se pueden usar varias notas de voz con el mismo máximo (ambiguo). Duración: 10 segundos a 5 minutos (sitio y especificación) frente a 5 minutos recomendados (`F:82yhOAu6eNQ` [03:38-04:48]).
4. **Tres servidores.** `panel.lucidvoice.co/api` y `voice.lucidbot.co/api` están en `servers` y sirven el mismo archivo; el ejemplo del sitio usa `api.lucidvoice.co`, que no resuelve (`E-LV:61-62`, `:138`; `S-LV:18-27`). Un subtítulo da la dirección de registro como «voice.bot.com», probablemente mal transcrita (`F:WaxTeWlzZbQ`). Ninguna fuente dice cuál es la vigente ni si una clave sirve en más de un servidor.
5. **Idiomas.** 29 según el sitio frente a 11 nombres en inglés en la especificación (`E-LV:36`; `S-LV:40`).
6. **Modelos y consumo.** El sitio: LucidFlash 2.8 con 0,6 créditos por carácter y LucidPro 2.8 con 1 (`E-LV:35`, `:86`). Videos: Flash y Pro con 0.6 y un crédito por carácter, y recomiendan «el 2.5» (`F:WaxTeWlzZbQ` [01:33-03:06]; `F:a4ya3UbN9-A` [0:54:37-0:55:22]); precio por minuto de 4 y 7 centavos de dólar (`F:3OKc0acnlkY` [01:38-02:20]).
7. **Precio por minuto de audio.** 4 centavos (Flash) y 7 centavos (Pro) (`F:3OKc0acnlkY`); «el minuto está a 180 pes» (`F:DCVDVzsXXec`); 150 pesos (`F:X09zm4AF2Qg` [0:26:41-0:30:29]); paquete de 8 USD ≈ 3,5 horas (`E-LV:85`). Sin tipo de cambio ni fecha no se reconcilia.
8. **Recarga automática.** La versión de 2026-08 la describe, y exige comprar un paquete antes (`F:82yhOAu6eNQ` [10:26-11:57]); los videos de 2025 y el directo de lanzamiento dicen que «actualmente no se encuentra en automático» (`F:Q7XefgFQWIg` [00:04-00:49]; `F:rryUW1rK8FU` [32:25-33:58]). Parece una diferencia de fecha.
9. **Conservación de los audios.** 2026-08: los audios ya no se pierden y quedan en «uso» (`F:82yhOAu6eNQ` [08:12-08:56]). 2025: «si ustedes cambian de pestaña, se van a eliminar» (`F:Jn3mlRbHwQs` [04:41-05:40]; `F:rryUW1rK8FU` [16:07-18:23]). Vigencia de la URL del audio de la API: sin documentar.
10. **Cuántas voces públicas hay.** «más de 129» (`F:i6TvI6M40RU` [00:12-00:18]), «200» según una ponencia (`E-LV:31`), «más de 150» (`F:toTIz8rp-Is` [14:39-16:11]) y «Hay 26 en el momento» (`F:DCVDVzsXXec` [0:46:40-0:53:34]). Ninguna fuente escrita lo fija.
11. **Plazo de la clonación.** «aproximadamente unos 20 segundos» (`F:Jn3mlRbHwQs`), «menos de 30 segundos» (`F:3OKc0acnlkY`), 30 o 40 segundos (`F:i6TvI6M40RU`), de 40 segundos a un minuto (`F:a4ya3UbN9-A`), de 30 segundos a minuto y medio (`F:NpBQ1ch6RLc`).
12. **Cuenta propia o la de LucidBot.** El directo de lanzamiento dice que se puede usar el mismo usuario de LucidBot o uno nuevo, «no afecta nada» (`F:rryUW1rK8FU` [39:21-40:07]); la interpretación de TICDS es que no se reutiliza la de LucidBot, sin cita que lo diga (`E-LV:46`); la política de privacidad lista datos de registro propios.
13. **Respaldo en texto.** Tres videos dicen que la plantilla responde en texto si no hay saldo (LV-16); `E-LV:101` lo trata como diseño propio no verificado. Nadie lo ha probado.
14. **Nombres.** LucidSales rotula «Lucid Voice» a una llamada de confirmación con IA (`ecosistema/lucidsales.md:144`; `E-LV:25`); LucidVoice no hace llamadas. ElevenLabs y OpenAI son voces alternativas integradas en LucidBot, no LucidVoice (`E-LV:79`).
15. **Dónde se guarda la clave.** En un campo personalizado del bot de LucidBot (LV-14) o en la integración de LucidSales (LV-18); no se sabe si es la misma clave en ambos usos ni si el bot de LucidBot y el asistente de LucidSales son el mismo.
16. **Dudas sin respuesta pública**: quién es el proveedor del motor de voz y dónde se guardan muestras y audios; vigencia de las URL de audio; cómo se prueba sin gastar créditos (no hay entorno de pruebas); si la oferta gratuita es mensual o única; si el precio de 44 dólares del artículo de 2025 aplica a algo (`E-LV:147-151`).
