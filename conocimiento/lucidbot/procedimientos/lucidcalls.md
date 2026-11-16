# Catálogo de procedimientos de LucidCalls (conocimiento público)

| Campo | Valor |
|---|---|
| Fecha | 2026-11-10 · Tarea T-20261110-23 · Cliente: común |
| Producto | LucidCalls (lucidcalls.co, panel `panel.lucidcalls.co`): agentes de llamadas telefónicas con IA del ecosistema LucidBot (lucidbot.co). «LucidCall» es un alias, no el nombre oficial. No es Lucidchart, Lucidspark ni Lucide.ai. No es LucidVoice (voz sintética; véase `procedimientos/lucidvoice.md`) ni LucidSales (pedidos; véase `procedimientos/lucidsales.md`) |
| Alcance | Procedimientos de cuenta, números, agentes, llamadas y consulta de la API, recopilados **solo de lo ya analizado en este repositorio**. No hubo solicitudes web, ni cuenta, ni llamadas a la API, ni llamadas telefónicas |
| Excluido | Skool, Lucid Academy, Notebook y todo `clientes/`. Los audios remiten a un tutorial de la comunidad: aquí solo se anota que existe; su contenido no se usó |
| Fuentes usadas | `ecosistema/lucidcalls.md`, `ecosistema/matriz-integraciones.md`, `ecosistema/lucidsales.md`, `ecosistema/lucidvoice.md`, `ecosistema/catalogo.md`, `ecosistema/afirmaciones-a-verificar.md`; `especificaciones/lucidcalls-openapi-2026-10-28.json`; fichas de `videos/fichas/` y evaluaciones `videos/evaluacion-fichas-2026-11-10*.json` (hallazgos ya corregidos: se evitan citas no literales, equivalencias sin marcar y cruces desactualizados) |
| Advertencia de vigencia | **La mayoría de los videos no tienen fecha**; solo se conocen las de los cortos promocionales (2026-04 a 2026-06). Los directos de lanzamiento y de preguntas no dicen el año. **Los precios, créditos y países cambian**: el propio presentador dice que los precios no son fijos y podrían pasar a dólares. No existe artículo de ayuda de LucidCalls (`ecosistema/lucidcalls.md:145`) |

## Leyenda de estados

- **Documentado**: lo describe el sitio comercial, la especificación OpenAPI archivada o un artículo de ayuda. Para LucidCalls no hay ayuda; aquí «Documentado» significa **especificación** (`especificaciones/lucidcalls-openapi-2026-10-28.json`: 24 rutas, 30 operaciones, `servers` vacío, sin `webhooks`; archivo estático leído el 2026-10-28, ninguna operación ejecutada). El sitio comercial se cita como [Comercial] y no basta por sí solo para dar pasos.
- **Observado en video (solo audio)**: lo dice un video del canal oficial, con la transcripción automática y sin imágenes. La variante con fotogramas solo se usaría si la ficha registrara una «Revisión visual» en esos instantes: **ninguna ficha usada la registra**, por eso aquí no hay procedimientos con fotogramas.
- **Probado en una cuenta**: solo con evidencia registrada en el repositorio. Para LucidCalls **no existe ninguna**. Estudiar un tutorial o leer una especificación no demuestra que algo funcione.

Un solo estado por procedimiento. Donde un audio corrobora la especificación (o al revés) se anota en «Fuentes» o «Límites» sin cambiar el estado.

## Cómo se citan las fuentes

- `F:<id>` es `videos/fichas/<fecha>-<id>.md` con el tramo tal como lo escribe la ficha, `[mm:ss]` o `[h:mm:ss]`. Las fichas `toTIz8rp-Is`, `Zijw0KKc-AI` y `Kt_qjYcZ8Ss` usan minutos acumulados (por ejemplo `[132:27-133:14]`). Fechas de las fichas:
  - 2026-10-28: `kzbQg2Uf_oM`, `usgqwuH5cFc`
  - 2026-11-10: `DCVDVzsXXec`, `Kt_qjYcZ8Ss`, `X09zm4AF2Qg`, `Zijw0KKc-AI`, `nOaoUeunLTE`, `toTIz8rp-Is`, `wmwdrmZcr1s`, `x-yglYD1wGM`, `RoFpP1FtWBk`
- `S-LC:<línea>` es `especificaciones/lucidcalls-openapi-2026-10-28.json:<línea>`. `E-LC:<línea>` es `ecosistema/lucidcalls.md:<línea>`; `E-MI:<línea>` es `ecosistema/matriz-integraciones.md`.
- Los subtítulos deforman el nombre («Lucit Calls», «Lucit Call», «Lucit Col», «los calls»). Las equivalencias van marcadas como interpretación.
- Cifras de confirmación, recuperación, ventas y ahorro (92 %, 60 %, 55 %, 85 % a 95 %) son declaraciones sin metodología: no usarlas como referencia sin medirlas en el bot del cliente.

## Índice

| Área | Código | Procedimientos |
|---|---|---|
| 1. Cuenta, conexión y números | CUE | LC-01 a LC-04 |
| 2. Agentes e integración con LucidBot | AGE | LC-05 a LC-09 |
| 3. Llamadas, historial y métricas | LLA | LC-10 a LC-12 |
| 4. Créditos, vinculación y soporte | CRE | LC-13 a LC-15 |

Después de los procedimientos: la tabla *Integración con LucidBot: lo especificado frente a lo dicho en audio* y la sección *Contradicciones y dudas abiertas*.

**Aviso de TICDS sobre acciones con efectos** (regla común del repositorio, no afirmación del producto): crear cuenta, conectar la clave de LucidBot de un cliente, iniciar **cualquier** llamada, comprar créditos, crear o cambiar agentes y números, verificar números y asignar un flujo posterior requieren aprobación explícita y la política del cliente (`E-LC:118`). Una llamada de prueba también cuesta y contacta a un tercero.

---

# 1. Cuenta, conexión y números

### LC-01 · Crear la cuenta de LucidCalls con la clave de API de LucidBot
- **Objetivo**: tener una cuenta propia de LucidCalls vinculada a un bot de LucidBot.
- **Requisitos**: correo, contraseña (mínimo 6 caracteres, con mayúscula, minúscula y número), nombre completo, nombre del negocio, país (opcional) y la **clave de API de LucidBot** (obligatoria).
- **Pasos**:
  1. Registrarse desde el navegador en el panel; solo se comprobó que `panel.lucidcalls.co/auth/register` existe (`E-LC:47`).
  2. Rellenar los campos anteriores.
  3. Verificar el correo: se envía un código de 5 dígitos y se confirma con él.
  4. Iniciar sesión: el inicio de sesión devuelve un JWT que usan las demás rutas.
- **Límites**: «En estos momentos solamente Lucit Calls está funcionando para usuarios de Lucit Bot»; quien no tiene LucidBot tendría un servicio independiente «aproximadamente en un mes» (el audio no da fecha). Una clave de LucidBot por cuenta. No hay entorno de pruebas ni saldo de prueba documentados.
- **Errores frecuentes**: 400 datos inválidos; 409 correo ya registrado; 401 credenciales inválidas en el login.
- **Fuentes**: `S-LC:4-62`, `S-LC:134-189`, `S-LC:1222-1262`; `F:toTIz8rp-Is` [18:28-21:32]; `F:kzbQg2Uf_oM` [00:00-00:46]; `E-LC:37`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: pantalla de registro y de conexión (los audios no la describen).

### LC-02 · Consultar o cambiar la clave de LucidBot guardada en LucidCalls
- **Objetivo**: ver el estado de la conexión con LucidBot o sustituir la clave.
- **Requisitos**: sesión con JWT; la nueva clave de LucidBot si se cambia.
- **Pasos**: `GET /api/auth/lucidbot-connection` devuelve el estado; `PATCH /api/auth/lucidbot-connection` con `lucidbotApiKey` actualiza la clave.
- **Límites**: la clave es un secreto de alto alcance (un bot de un cliente en un tercero). No se documenta qué pasa con llamadas en curso ni con campos ya sincronizados al cambiarla (`E-LC:38`). Cambiarla tiene efectos.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `S-LC:86-133`, `S-LC:1283-1295`; `E-LC:38`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### LC-03 · Verificar un número de salida propio
- **Objetivo**: que la persona llamada vea un número conocido en lugar de uno genérico.
- **Requisitos**: el número en formato E.164 y el nombre completo; acceso al canal donde llega el código.
- **Pasos**:
  1. En el panel, «agregar mi número» y escribir el número.
  2. Enviar la verificación: llega un código.
  3. Introducir el código para confirmar que el número pertenece al usuario; desde entonces se muestra el número registrado.
  - En la API: `POST /api/phone-numbers/verify` (`phone`, `fullName`), `POST /api/phone-numbers/verify/confirm` (`phone`) y `GET /api/phone-numbers/verify-status?phone=`.
- **Límites**: la especificación llama a la confirmación «Confirmar codigo de verificacion SMS»; el audio no dice el canal. El presentador lo describe como «enmascarar» el número del bot. Otro directo habla de un número gratuito incluido en el precio de la llamada (`F:DCVDVzsXXec`): la relación con el número propio no se aclara. Cuántos números admite una cuenta: sin evidencia.
- **Errores frecuentes**: 400 datos inválidos o código inválido; un directo menciona como problema reportado que no deja verificar o eliminar un número.
- **Fuentes**: `S-LC:246-341`, `S-LC:1373-1404`; `F:toTIz8rp-Is` [24:33-25:21], [66:32-71:07]; `F:DCVDVzsXXec` [1:22:35-1:27:06]; `E-LC:39`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: formulario «agregar mi número» y la verificación.

### LC-04 · Listar, fijar como predeterminado y eliminar números
- **Objetivo**: administrar los números de la cuenta.
- **Requisitos**: sesión con JWT; el UUID del número.
- **Pasos**: `GET /api/phone-numbers` (`page`, `limit` de 1 a 100, por defecto 10); `GET /api/phone-numbers/{id}`; `PATCH /api/phone-numbers/{id}/default`; `DELETE /api/phone-numbers/{id}`.
- **Límites**: lectura sin gasto, pero devuelve datos del cliente. Borrar o cambiar el predeterminado tiene efectos sobre las llamadas siguientes.
- **Errores frecuentes**: 404 número no encontrado.
- **Fuentes**: `S-LC:342-482`; `E-LC:28`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

---

# 2. Agentes e integración con LucidBot

### LC-05 · Clonar una plantilla de agente como agente propio
- **Objetivo**: crear un agente a partir de una plantilla ya montada, por ejemplo de e-commerce.
- **Requisitos**: sesión con JWT; el UUID de la plantilla; nombre del agente y `voiceId`.
- **Pasos**: `GET /api/agent-templates` (paginado) y `GET /api/agent-templates/{id}` para ver las plantillas; `POST /api/agent-templates/{id}/clone` con `name` y `voiceId`.
- **Límites**: según el audio, los agentes de e-commerce «ya vienen listos y programados» con los datos de LucidBot; para otras industrias hay que construir también el flujo de conversación (tutorial pendiente en ese directo). El sitio lista 8 agentes predefinidos (`E-LC:22`); en la cuenta del presentador se nombran cinco o seis de siete.
- **Errores frecuentes**: 400 si la plantilla está inactiva; 404 si no existe.
- **Fuentes**: `S-LC:678-808`, `S-LC:1536-1554`; `F:toTIz8rp-Is` [25:21-32:13]; `E-LC:22`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: panel de plantillas de agentes.

### LC-06 · Crear o editar un agente
- **Objetivo**: definir voz, modelo, guion y límites de una llamada.
- **Requisitos**: sesión con JWT; `name`, `voiceId` y `promptData` son obligatorios.
- **Pasos**:
  1. Poner el nombre del agente, la voz (`voiceId`) y el modelo de lenguaje (`llmModel`).
  2. Completar el prompt de 8 partes: identidad, objetivos, contexto, instrucciones, reglas y restricciones, estilo de pronunciación, flujo de la conversación y casos especiales.
  3. Fijar los segundos de silencio antes de colgar (10 a 120) y la duración máxima (1 a 60 minutos).
  4. Definir los campos a extraer (LC-07) y el flujo posterior (LC-08).
  5. En el panel, según el audio: en los objetivos van campos entre paréntesis que se rellenan desde LucidBot (pedido, transportadora, ciudad, valor a pagar); se puede activar que el bot hable primero.
  - En la API: `POST /api/agents`, `GET /api/agents`, `GET`, `PATCH` y `DELETE /api/agents/{id}`.
- **Límites**: los audios usan 20 o 30 segundos de silencio y 2 o 3 minutos de duración máxima (menos de minuto y medio en oficina, para controlar el costo); están dentro de los rangos de la especificación. Hoy la voz es de ElevenLabs y la de LucidVoice es «próximamente». El subtítulo dice «Gemini eh 2.0 flash» como modelo (interpretación: Gemini 2.0 Flash); la especificación solo da `gpt-4o` como ejemplo. El cuerpo de actualización (`UpdateAgentDto`) no tiene propiedades documentadas. `agentId` de las llamadas se describe como «ID del agente de Retell» (`S-LC:1561`).
- **Errores frecuentes**: personas que contestan y se quedan en silencio (por eso el bot habla primero); un agente que afirma algo sin base (en una demostración dijo que un tercero podía recoger sin guía): revisar el prompt con casos sintéticos.
- **Fuentes**: `S-LC:483-677`, `S-LC:1405-1535`; `F:toTIz8rp-Is` [25:21-32:13], [41:22-46:01]; `F:DCVDVzsXXec` [1:22:35-1:27:06]; `E-LC:29`, `E-LC:117`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: pantalla de edición del agente (nombre, modelo, voz, objetivos, reglas, flujo, datos, configuración).

### LC-07 · Campos a extraer de la llamada hacia LucidBot
- **Objetivo**: que lo que el cliente dice (por ejemplo una dirección corregida) quede en un campo del contacto de LucidBot.
- **Requisitos**: el campo destino en LucidBot; agente creado (LC-06).
- **Pasos**: en el agente, agregar una entrada de `extractionFields` por dato: `target` (campo destino en LucidBot), `description` (qué extraer) y `type` (numérico, tipo de campo de LucidBot).
- **Límites**: no se documenta cuándo se escribe (al terminar o en tiempo real) ni qué pasa si falla la escritura (`E-MI:55`). Escribir en contactos de un cliente es una acción con efectos. La especificación no da la tabla de tipos; su ejemplo es `1`.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `S-LC:1452-1476`, `S-LC:1513-1519`; `F:toTIz8rp-Is` [25:21-32:13]; `F:DCVDVzsXXec` [1:22:35-1:27:06]; `E-LC:83`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: cómo se elige el campo destino en el panel.

### LC-08 · Ejecutar un flujo de LucidBot al terminar la llamada
- **Objetivo**: que LucidBot continúe la conversación o registre el resultado cuando acaba la llamada.
- **Requisitos**: el identificador del flujo de LucidBot; agente creado (LC-06).
- **Pasos**: en el agente, poner `lucidbotFlowId` («ID del flujo de Lucidbot a ejecutar post-llamada»). En las demostraciones del audio, tras la llamada se envía a WhatsApp un resumen con la modificación y el pedido se confirma y se sube a LucidSales.
- **Límites**: no se documenta si el flujo falla o se ejecuta dos veces. El resumen por WhatsApp es dicho en audio; la especificación solo habla del flujo.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `S-LC:1520-1524`; `F:toTIz8rp-Is` [35:59-40:36], [46:46-52:07]; `E-LC:29`; `E-MI:56`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: cómo se ve la confirmación enviada por WhatsApp y su subida a LucidSales.

### LC-09 · Cuándo salen las llamadas desde las plantillas de e-commerce
- **Objetivo**: entender cuándo se dispara una llamada tras las plantillas de WhatsApp sin respuesta.
- **Requisitos**: plantilla de e-commerce con LucidSales, agentes de LucidCalls ya montados y la cuenta conectada (LC-01).
- **Pasos** (según los audios; no hay especificación de esta parte):
  1. Casos con llamada: recuperación de carritos, carrito abandonado, confirmación de pedido, recogida en oficina y novedad de dirección.
  2. Se envían primero la plantilla 1 y la plantilla 2; si no hay respuesta, sale la llamada.
  3. Si la llamada no se contesta, se programa otra a la hora o a las 2 horas, hasta una tercera.
  4. Todo es programable.
- **Límites**: «ya viene automatizado, no tienes que configurarlo»; la llamada «viene activa» en la instalación. Los tiempos difieren: a los 15 minutos (`Kt_qjYcZ8Ss`), unos 30 minutos entre plantillas (`toTIz8rp-Is`), tras 3 horas (`DCVDVzsXXec`); véase Contradicciones. Principio del presentador: las llamadas son «para última opción» y lo que se pueda hacer gratis por WhatsApp debe hacerse primero. Se cobra por llamada contestada según otro directo.
- **Errores frecuentes**: un usuario reportó que pagó LucidCalls y «no se enlaza» (sin diagnóstico en el audio); el lanzamiento general se retrasó para que quede «con tres clics».
- **Fuentes**: `F:toTIz8rp-Is` [36:45-37:32], [56:42-58:58], [70:22-71:07]; `F:Kt_qjYcZ8Ss` [65:45-67:18]; `F:DCVDVzsXXec` [1:27:06-1:34:00]; `F:Zijw0KKc-AI` [57:27-60:34], [110:29-116:37]; `F:x-yglYD1wGM` [0:08:03-0:09:34], [0:56:16-0:57:48]; `F:X09zm4AF2Qg` [0:26:41-0:30:29].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde se configuran las llamadas en la plantilla; los audios no lo muestran (`E-LC:41`).

---

# 3. Llamadas, historial y métricas

### LC-10 · Iniciar una llamada por API (`POST /api/calls`)
- **Objetivo**: pedir que un agente llame a un número.
- **Requisitos**: encabezado `x-api-key` («API Key del usuario»); `agentId`, `toNumber` y `fromNumber` en formato E.164; saldo de créditos. Opcionales: `userData` (objeto libre) y `lucidbotUserId` (ID del contacto en LucidBot).
- **Pasos**: enviar el cuerpo JSON con los campos anteriores.
- **Límites**: **es gasto real y una comunicación a un tercero**; no hay idempotencia documentada, así que un reintento puede llamar dos veces. La ruta no declara el esquema JWT. El origen de la `x-api-key` no está aclarado. El sitio muestra otra ruta, otra autenticación y otros campos (véase Contradicciones, punto 3). Sin 429 ni entorno de pruebas.
- **Errores frecuentes**: 400 datos inválidos; 401 «API Key inválida»; 402 «Créditos insuficientes».
- **Fuentes**: `S-LC:810-852`, `S-LC:1555-1588`; `E-LC:53`, `:55`, `:66-69`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica; falta comprobar en una cuenta de pruebas autorizada.

### LC-11 · Consultar el historial y el detalle de llamadas
- **Objetivo**: ver estados, motivos de desconexión, transcripciones y créditos consumidos.
- **Requisitos**: sesión con JWT.
- **Pasos**: `GET /api/calls` (lista con `limit`); `GET /api/calls/history` con `page`, `limit` (hasta 100), `callType` (`outbound` o `inbound`), `fromDate`, `toDate`, `search` (transcripción, teléfono y agente), `agentId`, `disconnectionReason` y `durationRange` (`short` hasta 60 s, `medium` 61-180, `long` 181-300, `very_long` más de 300); `GET /api/calls/{id}` para el detalle.
- **Límites**: según los audios, el historial muestra llamada saliente, estado, resumen, transcripción, créditos gastados y se puede oír el audio. Es lectura sin gasto, pero contiene voz y datos de terceros: no copiarlo a conocimiento común. El formato de la respuesta no está tipificado.
- **Errores frecuentes**: 400 filtros inválidos; 404 llamada no encontrada.
- **Fuentes**: `S-LC:853-1048`; `F:DCVDVzsXXec` [1:27:06-1:34:00]; `F:toTIz8rp-Is` [32:13-33:43]; `E-LC:111`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: pantalla del historial y del detalle de llamada.

### LC-12 · Ver el panel resumen, las métricas y el costo real
- **Objetivo**: seguir créditos, agentes, llamadas y rendimiento.
- **Requisitos**: sesión con JWT.
- **Pasos**: `GET /api/dashboard/resume` (`period` de 7d, 30d o 90d; por defecto 30d) consolida créditos, agentes activos, llamadas recientes, estadísticas del periodo y últimas transacciones; `GET /api/metrics/dashboard` acepta `startDate`, `endDate`, `agentId`, `disconnectionReason` y `callType`. En el panel, según el audio, hay métricas por agente más activo, motivo de desconexión y tipo de llamada.
- **Límites**: las estadísticas incluyen `totalCalls`, `completedCalls`, `totalDurationSeconds` y `totalCreditsSpent`. Interpretación de TICDS (no dicha por la fuente): dividir los créditos gastados entre los segundos permite contrastar la tarifa real con la del sitio. En un directo, 516 000 créditos equivalían a 516 minutos (unos 1 000 créditos por minuto, coherente con `E-LC:97`).
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `S-LC:1050-1204`, `S-LC:1757-1778`; `F:toTIz8rp-Is` [21:32-25:21], [32:13-33:43]; `E-LC:97`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: panel inicial con número, agentes, total de llamadas y créditos.

---

# 4. Créditos, vinculación y soporte

### LC-13 · Recargar créditos y configurar la recarga automática
- **Objetivo**: mantener saldo para que las llamadas no fallen con 402.
- **Requisitos**: método de pago (la especificación nombra Stripe).
- **Pasos**: el audio solo dice que hay recargas automáticas con umbral y monto, y que se explican en un tutorial; en la especificación existen esquemas sin ruta publicada: recarga automática (`autoRechargeThreshold` menor que `autoRechargeAmount`, `autoRechargeMonthlyLimit` mínimo 1000, método de pago de Stripe) y compra de créditos (`creditsAmount`). Los pasos concretos no están documentados.
- **Límites**: el sitio da 0,18 USD por 1 000 créditos, cobro por segundo y sin vencimiento (`E-LC:97-98`); un directo da unos 600 pesos por minuto. Que un esquema no tenga ruta no prueba que no exista en el servicio ni que se pueda usar. Comprar créditos o activar la recarga requiere aprobación (`E-LC:118`).
- **Errores frecuentes**: quedarse sin saldo (402 en `POST /api/calls`); no hay créditos de bienvenida garantizados (Contradicciones, punto 1).
- **Fuentes**: `F:toTIz8rp-Is` [32:13-33:43], [132:27-133:14]; `S-LC:1589-1639`; `E-LC:58`, `E-LC:97-101`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de recarga, monto mínimo y moneda.

### LC-14 · Vincular la cuenta de LucidCalls a la tienda de LucidSales
- **Objetivo**: guardar en LucidSales el identificador de la cuenta de LucidCalls.
- **Requisitos**: en LucidSales, clave en `Authorization`, encabezado `x-token` (JWT de usuario) y el identificador entero de la cuenta.
- **Pasos**: `POST /account-connections/connect-lucid-account` con `lucidcalls_acc_id` (y, si se quiere, `lucidvoice_acc_id`); `GET /account-connections/get-connected-lucid-accounts` para leer.
- **Límites**: es una ruta de la API de LucidSales; la especificación de LucidCalls no menciona esta vinculación. No dice qué hace LucidSales con la cuenta vinculada ni cómo se obtiene el identificador; un directo dice que se espera tener la gestión de LucidCalls dentro de LucidSales (futuro). Véase `procedimientos/lucidsales.md`, LS-45.
- **Errores frecuentes**: 400 tienda activa no encontrada; 401 sin `x-token`.
- **Fuentes**: `especificaciones/lucidsales-openapi-2026-10-28.json:30-137`; `F:wmwdrmZcr1s` [30:24-32:44]; `E-MI:68`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### LC-15 · Reportar un error o pedir una mejora desde el panel
- **Objetivo**: avisar al equipo de un fallo o de una necesidad.
- **Requisitos**: acceso al panel.
- **Pasos**: pulsar el botón flotante, que abre un formulario: qué mejorar o reportar un error, descripción y un archivo con imagen o video corto; enviar. Otro directo dice que el botón abre un formulario de Google con correo, contacto, descripción e imagen o video.
- **Límites**: el equipo de desarrollo lee los reportes, según el presentador. Ejemplos reportados: no hay voz para Ecuador, no deja verificar o eliminar un número, pedir un agente de ventas telefónico para leads calientes.
- **Errores frecuentes**: sin evidencia local; no enviar datos personales de clientes en los adjuntos (regla de TICDS).
- **Fuentes**: `F:toTIz8rp-Is` [66:32-71:07]; `F:Zijw0KKc-AI` [40:30-42:47], [54:23-55:08].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: botón flotante y formulario.

---

# Integración con LucidBot: lo especificado frente a lo dicho en audio

Nada de esto está comprobado en una cuenta. *Especificado* es lo que dice la especificación de LucidCalls archivada; *Audio* es lo que dicen los directos (solo transcripción, sin imagen).

| Aspecto | Especificado (`S-LC`) | Dicho en audio |
|---|---|---|
| Clave de LucidBot | Campo obligatorio `lucidbotApiKey` en el registro (`S-LC:1250`, `:1261`) y `PATCH /api/auth/lucidbot-connection` (`S-LC:105-132`) | El registro pide la clave de API de LucidBot y «solamente» funciona para usuarios de LucidBot (`F:toTIz8rp-Is` [18:28-21:32]) |
| Token de llamada | `x-api-key` «API Key del usuario»; no dice si es la clave de LucidBot, una propia o una generada (`S-LC:815-818`; `E-LC:55`) | No se menciona |
| Campos | `extractionFields` con `target` = campo destino en LucidBot, `description` y `type` (`S-LC:1452-1476`) | Datos a recopilar, por ejemplo la dirección corregida, que se enlazan con campos de LucidBot; objetivos con campos entre paréntesis rellenados desde LucidBot (`F:toTIz8rp-Is` [25:21-32:13]; `F:DCVDVzsXXec` [1:22:35-1:27:06]) |
| Contacto | `lucidbotUserId` opcional en la llamada; el teléfono destino lo aporta quien llama (`S-LC:1573-1581`) | No se puede subir una base de datos: solo a través de LucidBot (`F:toTIz8rp-Is` [54:25-55:57]) |
| Flujo posterior | `lucidbotFlowId` (`S-LC:1520-1524`) | Resumen por WhatsApp tras la llamada; el pedido se confirma y se sube a LucidSales (`F:toTIz8rp-Is` [35:59-40:36]) |
| Plantilla | No hay plantilla ni integración nativa especificada (`E-LC:41`) | Agentes ya montados para las plantillas de e-commerce; la llamada viene activa en la instalación (`F:Kt_qjYcZ8Ss` [65:45-67:18]; `F:toTIz8rp-Is` [36:45-37:32]) |
| Cómo se dispara desde LucidBot | No se define; que un flujo la dispare con una solicitud a API externa es inferencia (`E-MI:54`) | Tras dos plantillas sin respuesta (véase LC-09); no se dice cómo se arma el disparo |
| Eventos en tiempo real | Ninguno: no hay `webhooks` (`E-LC:62`) | No se menciona un webhook; el sitio comercial lo promete (`E-LC:70`) |
| Cuenta y créditos | JWT propio (esquema de seguridad `JWT-auth`, `S-LC:1211-1219`) y créditos propios (`UpdateAutoRechargeConfigDto` y `PurchaseCreditsDto`, `S-LC:1589-1639`; `totalCreditsSpent`, `S-LC:1757-1778`; 402 en `S-LC:844`) | «Es independiente, completamente independiente» y a continuación «En estos momentos sí es dependiente de Lucit Bot» (`F:toTIz8rp-Is` [73:24-74:10]) |

---

# Contradicciones y dudas abiertas

1. **Créditos de bienvenida.** El sitio muestra «INICIA HOY Y RECIBE 20,000 CRÉDITOS» (`E-LC:100`, `:155`). Un directo dice «no estamos dando créditos en el momento» y que con los 44 USD de LucidBot se accede a LucidCalls pero con créditos que hay que recargar (`F:toTIz8rp-Is` [132:27-133:14]). La condición real y la fecha de cada fuente son desconocidas. Un aviso similar de 20 000 créditos en `lucidsales.co` no dice de qué producto es (`ecosistema/lucidsales.md:94`).
2. **Precio por minuto.** El sitio: 0,18 USD por 1 000 créditos, aproximadamente 1 minuto, cobro por segundo (`E-LC:97`). Directos: unos 600 a 630 pesos (`F:toTIz8rp-Is` [22:18-24:33]; `F:Zijw0KKc-AI` [74:15-75:45]: «El minuto vale aproximadamente 600 pesos»; `F:X09zm4AF2Qg` [0:26:41-0:30:29]: «630 pesos el minuto»); 550 pesos por minuto y una llamada de 36 segundos por unos 330 (`F:DCVDVzsXXec` [1:27:06-1:34:00]). Sin tipo de cambio ni fecha no se reconcilia. Otro directo dice que «solamente se cobra por llamada contestada»; el sitio no lo dice.
3. **Ruta, autenticación y campos de la llamada.** Especificación: `POST /api/calls`, `x-api-key`, campos `agentId`, `toNumber`, `fromNumber` (`S-LC:810-848`, `:1555-1588`). Sitio: `POST /api/make-call` con `Authorization: Bearer` y cuerpos con `to`, `phone_number`, `variables` o `context` (`E-LC:66-69`, `:151`). Prevalece la especificación para diseñar; ninguna está comprobada.
4. **Webhooks.** El sitio promete eventos de inicio, progreso, fin y transcripción con un `webhook_url` (`E-LC:70`, `:84`); la especificación no define ninguno (`E-LC:152`). No hay formato ni firma públicos.
5. **¿Independiente de LucidBot?** «Es independiente, completamente independiente» frente a «En estos momentos sí es dependiente de Lucit Bot» en el mismo directo (`F:toTIz8rp-Is` [73:24-74:10]); el registro exige la clave de LucidBot (`S-LC:1261`). La versión independiente se anunció para «aproximadamente en un mes», sin fecha.
6. **Disponibilidad.** El sitio la marca «Disponible» con lanzamiento anunciado para el 2026-04-28 (`E-LC:16`; `F:usgqwuH5cFc` [00:49-01:06]). Directos: «pronta a habilitarse para todos» (`F:DCVDVzsXXec` [1:22:35-1:27:06]); «ya está operando con más de 20 usuarios» y el lanzamiento general en la semana siguiente (`F:x-yglYD1wGM` [0:56:16-0:57:48]); «Más de 50 uses lo están utilizando» (`F:nOaoUeunLTE` [1:12:35-1:15:37]); el directo de lanzamiento es `toTIz8rp-Is`. Ningún video trae fecha; el orden entre ellos es desconocido.
7. **Cuándo sale la llamada tras las plantillas.** A los 15 minutos de la segunda plantilla en carritos (`F:Kt_qjYcZ8Ss` [65:45-67:18]); unos 30 minutos entre plantillas en carritos y un día entre plantillas en oficina (`F:toTIz8rp-Is` [36:45-37:32]); si no responde la plantilla de oficina o novedad, pasa a llamada tras 3 horas (`F:DCVDVzsXXec` [1:27:06-1:34:00]). Podrían ser distintas versiones o casos; no se sabe.
8. **Número de salida.** La especificación habla de verificación por SMS (`S-LC:306`; `E-LC:39`); el audio habla de un código sin canal (`F:toTIz8rp-Is` [24:33-25:21]) y de un número gratuito incluido en el precio (`F:DCVDVzsXXec` [1:27:06-1:34:00]).
9. **Países.** El sitio no dice qué países pueden llamar o recibir llamadas (`E-LC:33`, `:161`). Los directos listan países donde operan Dropi y Mastershop y los de la plataforma (`F:toTIz8rp-Is` [65:01-65:46]); «ya está en Guatemala» y «no está solamente para Colombia» (`F:wmwdrmZcr1s` [30:24-32:44]); no activo para Venezuela (`F:RoFpP1FtWBk` [1:15:55-1:17:26]); España como objetivo (`F:x-yglYD1wGM` [0:05:02-0:06:32]). Sin prueba.
10. **Voz y modelo.** La especificación usa un prefijo de ElevenLabs en el ejemplo de voz y `gpt-4o` como modelo (`E-LC:117`); el sitio dice «Todas las voces incluidas» (`E-LC:99`); el directo dice que hoy se usa ElevenLabs, que la voz de LucidVoice es «próximamente» y que el modelo del subtítulo es Gemini 2.0 Flash (`F:toTIz8rp-Is` [25:21-32:13], [46:46-47:32]). Quién procesa voz, texto y grabaciones no está publicado (`E-LC:162`).
11. **Latencia y SDK.** «menor a 500 ms» y «menor a 200 ms» en el mismo sitio; dos listas de SDK distintas y ninguna página de SDK (`E-LC:31`, `:153-154`).
12. **Nombre y dominios.** «LucidCall» frente a «LucidCalls» (`E-LC:13`, `:157`); LucidSales llama «Lucid Voice» a la llamada de confirmación con IA (`ecosistema/lucidsales.md:144`); `calls.lucidbot.co` no resuelve y el correo del sitio apunta a otro dominio (`E-LC:136`, `:156`).
13. **Llamadas por WhatsApp (duda abierta, no contradicción).** Un directo aclara que las llamadas de LucidCalls son telefónicas normales, no por WhatsApp, y que la API de WhatsApp sirve para recibir llamadas pero no para hacerlas (`F:Zijw0KKc-AI` [74:15-75:45]); otro directo dice que con la API de WhatsApp se puede recibir llamadas por WhatsApp (`F:X09zm4AF2Qg` [0:14:33-0:16:05]). Las dos fuentes se corroboran; falta documentación escrita.
14. **Transparencia.** El sitio llama a la IA «100 % humana» y los videos dicen que la mayoría cree hablar con una persona (`E-LC:119`; `F:kzbQg2Uf_oM` [00:00-00:46]): riesgo de transparencia y de consentimiento a revisar en cada cliente (regla de TICDS, no afirmación del producto).
15. **Dudas sin respuesta pública**: qué es exactamente la `x-api-key` y de dónde se obtiene; formato real de la respuesta de llamada y de la transcripción; límites de llamadas simultáneas, horarios y reintentos; términos y privacidad (los enlaces del pie dan 404, `E-LC:135`); entorno de pruebas sin costo (ninguno documentado); si una llamada fallida devuelve créditos.
