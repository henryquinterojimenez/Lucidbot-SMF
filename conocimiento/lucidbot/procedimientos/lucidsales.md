# Catálogo de procedimientos de LucidSales (conocimiento público)

| Campo | Valor |
|---|---|
| Fecha | 2026-11-10 · Tarea T-20261110-23 · Cliente: común |
| Producto | LucidSales (lucidsales.co, panel `panel.lucidsales.co`), del ecosistema LucidBot (lucidbot.co). No es Lucidchart, Lucidspark ni Lucide.ai. Para LucidBot véase `procedimientos/lucidbot.md`; para llamadas y voz, `procedimientos/lucidcalls.md` y `procedimientos/lucidvoice.md` |
| Alcance | Procedimientos de configuración, operación, integración y consulta de la API de LucidSales, recopilados **solo de lo ya analizado en este repositorio**. No hubo solicitudes web, ni sesión en ningún panel, ni llamadas a la API |
| Excluido | Skool, Lucid Academy, Notebook y todo `clientes/`. Los audios remiten varias veces a tutoriales de la comunidad: aquí solo se anota que existen; su contenido no se usó. No hay datos ni identificadores de cuentas de clientes |
| Fuentes usadas | `ecosistema/lucidsales.md`, `ecosistema/catalogo.md`, `ecosistema/matriz-integraciones.md`, `ecosistema/afirmaciones-a-verificar.md`, `ecosistema/lucidcalls.md`, `ecosistema/lucidvoice.md`; `especificaciones/lucidsales-openapi-2026-10-28.json`; fichas de `videos/fichas/` (ver la tabla de fechas) y las evaluaciones `videos/evaluacion-fichas-2026-11-10*.json` (hallazgos ya corregidos en las fichas; aquí se evitan los mismos fallos: citas no literales, términos que el audio no dice y equivalencias sin marcar como interpretación) |
| Advertencia de vigencia | **La mayoría de los videos no tienen fecha**: solo se conocen las de mayo de 2025 (`jMzwbzo2lZc`, `N0cxumxNuP4`, `ib1k6wTMk58`, `SiP9tw_9abg`) y la de agosto de 2026 (`82yhOAu6eNQ`). Los demás dicen cosas como «el 25 de agosto» o «hasta el 8 de diciembre» sin año. Los **precios, créditos, planes y países cambian**: todo lo que sigue es dato antiguo hasta verificarlo en la fuente. No existe ayuda oficial de LucidSales (`ecosistema/lucidsales.md:50`, `:102`) |

## Leyenda de estados

- **Documentado**: lo describe el sitio comercial, la especificación OpenAPI archivada o un artículo de ayuda. Para LucidSales no hay artículo de ayuda; aquí «Documentado» significa **especificación** (`especificaciones/lucidsales-openapi-2026-10-28.json`, archivo estático leído el 2026-10-28, ninguna operación ejecutada). El sitio comercial se cita como [Comercial] y no basta por sí solo para dar pasos.
- **Observado en video (solo audio)**: lo dice un video del canal oficial, con la transcripción automática y sin imágenes. La variante con fotogramas solo se usaría si la ficha registrara una «Revisión visual» en esos instantes: **ninguna ficha usada la registra** (todas dicen «Revisión visual: ninguna» o «sin fotogramas»), por eso **no hay procedimientos con fotogramas en este archivo**.
- **Probado en una cuenta**: solo con evidencia registrada en el repositorio. Para LucidSales **no existe ninguna** (`comprobaciones/` solo contiene `GET /accounts/me` de LucidBot). **Estudiar un tutorial o leer una especificación no demuestra que funcione.**

Cada procedimiento lleva un único estado. Si hay un video que corrobora algo documentado, o una especificación que respalda algo dicho en audio, se anota en «Fuentes» o «Límites» sin cambiar el estado.

## Cómo se citan las fuentes

- `F:<id>` es `videos/fichas/<fecha>-<id>.md`, seguido del tramo tal como lo escribe la ficha: `[mm:ss]` o `[h:mm:ss]` (las fichas de `toTIz8rp-Is`, `Zijw0KKc-AI`, `Kt_qjYcZ8Ss`, `rdAIW-WUl5o`, `wmwdrmZcr1s` y `rryUW1rK8FU` usan minutos acumulados, p. ej. `[132:27-133:14]`). Fechas de las fichas:
  - 2026-10-24: `82yhOAu6eNQ`
  - 2026-10-27: `ib1k6wTMk58`, `jMzwbzo2lZc`, `N0cxumxNuP4`, `SiP9tw_9abg`
  - 2026-11-08: `4d84jmpKPtw`, `5tOVSeR2cXw`, `907bYilpmzo`, `9mLfmQGPrk4`, `Crtjn5VL5Is`, `ESN2w1yyCrg`, `I3lhS9rxaYw`, `P1jKAqj5Huc`, `P9zeA4KEXj8`, `QKVqzc-dNu0`, `RQg6osrjBCw`, `RaqoFxpODWQ`, `a1mXRlcLqGo`, `aDDdC2gken8`, `gecNODJJ_Co`, `h0PakXYJM2I`, `l5eFU23c3jw`, `m9QFMis9tFs`, `mNHMQt_Jcos`, `mtSsnTTLJ40`, `v9Xc-y_KdvE`
  - 2026-11-10: `7H6eVHcNO1I`, `7_E1h-vyOD8`, `DCVDVzsXXec`, `I1AEP64L69o`, `Kt_qjYcZ8Ss`, `RoFpP1FtWBk`, `Zijw0KKc-AI`, `a4ya3UbN9-A`, `nOaoUeunLTE`, `qvmm3JVWFbs`, `rdAIW-WUl5o`, `toTIz8rp-Is`, `wmwdrmZcr1s`, `x-yglYD1wGM`
- `S-LS:<línea>` es `especificaciones/lucidsales-openapi-2026-10-28.json:<línea>`. `E-LS:<línea>` es `ecosistema/lucidsales.md:<línea>`; `E-MI:<línea>`, `ecosistema/matriz-integraciones.md`.
- Los nombres de los menús salen del audio, deformados por los subtítulos («Lucit Sales», «los sales», «Lucit 6», «bondol»). Las equivalencias van marcadas como interpretación.
- Las cifras de ventas, ahorros y rendimiento que dicen los presentadores son declaraciones sin verificar y no se usan como referencia.

## Índice

| Área | Código | Procedimientos |
|---|---|---|
| 1. Cuenta, plantilla y conexión | CON | LS-01 a LS-03 |
| 2. Configuración general del bot | CFG | LS-04 a LS-10 |
| 3. Catálogo y productos | PRO | LS-11 a LS-19 |
| 4. Landings y píxel | LAN | LS-20 a LS-24 |
| 5. Pedidos e integraciones | INT | LS-25 a LS-36 |
| 6. CRM, automatizaciones y actualización | CRM | LS-37 a LS-39 |
| 7. API (especificación) | API | LS-40 a LS-45 |

---

# 1. Cuenta, plantilla y conexión

### LS-01 · Crear la cuenta de LucidSales
- **Objetivo**: tener la cuenta donde se configura el bot de la tienda y donde quedan los pedidos y las métricas.
- **Requisitos**: nombre completo, teléfono, país de venta, correo, nombre de la tienda y contraseña (según el audio).
- **Pasos**:
  1. Entrar a la página de registro del panel; el subtítulo deforma la dirección, y el sitio indica `panel.lucidsales.co/register` (`E-LS:46`, [Comercial]).
  2. Completar nombre completo, teléfono, país de venta (el ejemplo es Colombia; si se vende en otro país se elige ese), correo de acceso y nombre de la tienda.
  3. Crear la contraseña y registrarse: se entra a la cuenta, donde se configura el bot y están «todos los pedidos y las métricas de su tienda».
- **Límites**: «Estaremos agregando más países constantemente.» Un directo dice «por cada cuenta es un país». La prueba gratuita de 7 días y el registro con «correo y nombre de tienda» son del sitio (`E-LS:46`); los videos de 2025 decían que era gratis (véase Contradicciones, punto 1).
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `F:aDDdC2gken8` [00:01-01:07]; `F:Kt_qjYcZ8Ss` [55:02-56:33]; `F:N0cxumxNuP4` [00:02-00:50] (2025); `E-LS:46`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dirección real del registro, lista de países y campos obligatorios.

### LS-02 · Instalar la plantilla de e-commerce B3 Pro y convivir con la B2
- **Objetivo**: instalar la plantilla que enlaza LucidSales con LucidBot sin detener un bot que ya funciona con la versión anterior (B2).
- **Requisitos**: cuenta de LucidBot y de LucidSales; saber en qué bot se instala (si hay varios).
- **Pasos**:
  1. En la tienda de plantillas de LucidBot elegir la plantilla de e-commerce B3 Pro de LucidSales, pulsar instalar y elegir el bot.
  2. Comprobar en Flujos que existe la carpeta de la plantilla.
  3. En Ajustes, el flujo de respaldo y el flujo principal quedan en los de LucidSales. Si el bot ya funcionaba con la B2, dejar de momento el flujo principal de la B2 mientras se configura LucidSales y cambiarlo después al de LucidSales.
  4. Dejar apagada la respuesta automática con IA (en el audio, «integraciones, open AI»).
- **Límites**: la B3 es retrocompatible; se puede instalar, poner el flujo de la B2 y seguir. Los países se abren por etapas (Colombia primero según el audio, sin fecha). La frase sobre la primera instalación es confusa en el audio.
- **Errores frecuentes**: tener activos «open AI y respuesta automática con Ia» hace que el agente predeterminado conteste siempre y deje el flujo sin efecto; olvidar poner el país y revisar integraciones.
- **Fuentes**: `F:RaqoFxpODWQ` [00:00-01:27]; `F:a4ya3UbN9-A` [0:18:22-0:21:41], [0:22:27-0:24:46], [0:24:46-0:25:32].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombre exacto de la plantilla en la tienda, selector de bot, nombre del interruptor de respuesta automática con IA (en `F:RaqoFxpODWQ` se interpreta como Integraciones > OpenAI, sin confirmar).

### LS-03 · Conectar LucidSales con LucidBot mediante la clave de API
- **Objetivo**: vincular el bot de LucidBot con la cuenta de LucidSales.
- **Requisitos**: plantilla ya instalada («antes que nada, lo mejor es instalar la plantilla»); cuenta de LucidBot; correo propio de LucidSales para recuperar la contraseña.
- **Pasos**:
  1. En LucidSales, abrir la pestaña de LucidBot (en la parte izquierda, según el audio).
  2. En LucidBot: Ajustes > Integraciones, generar una clave de API y copiarla.
  3. Pegarla en LucidSales y pulsar conectar.
- **Límites**: la clave es un secreto de alto alcance; no copiarla a informes. El audio no dice si generar otra invalida la anterior. La especificación pública de LucidSales declara que acepta «Enviar api key de LucidBot o LucidSales» en `Authorization` (`S-LS:20`): está **sin comprobar** cuál sirve en cada ruta.
- **Errores frecuentes**: instalar la plantilla después de intentar conectar. En 2025 el mismo paso se describía como poner «la API Key y el flow para confirmar los pedidos» en los ajustes de la plantilla.
- **Fuentes**: `F:mtSsnTTLJ40` [00:00-00:47]; `F:a4ya3UbN9-A` [0:21:41-0:22:27], [0:25:32-0:26:17]; `F:jMzwbzo2lZc` [05:26-06:57]; `S-LS:20`; `E-LS:47`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pestaña de LucidSales, pantalla de LucidBot donde se genera la clave y botón conectar.

---

# 2. Configuración general del bot

### LS-04 · Datos de la empresa, país, asistente y flujo de confirmación de pedidos
- **Objetivo**: definir lo que aplica a toda la empresa antes de crear productos.
- **Requisitos**: LS-03 hecho; para las notificaciones, plantillas de WhatsApp de notificación ya creadas (si se tiene la B2 ya existen).
- **Pasos**:
  1. Poner nombre del negocio, correo, teléfono y país; el país importa «para tener la divisa y las automatizaciones e integraciones de ese país».
  2. Poner el logo y el número de WhatsApp con indicativo.
  3. Escribir el mensaje predeterminado en el que se inserta el nombre del producto de la landing, para que el bot sepa qué se vende.
  4. Elegir el «flujo de confirmación de pedido» que se envía cuando llega un pedido de la landing (el de Shopify va aparte).
  5. Poner el nombre del asistente virtual y la descripción de la empresa; guardar.
- **Límites**: el audio de `Crtjn5VL5Is` termina al nombrar la descripción, sin explicar qué poner. Lo general aplica a toda la empresa y lo de cada producto va en el producto.
- **Errores frecuentes**: no poner el país (afecta divisa y automatizaciones).
- **Fuentes**: `F:l5eFU23c3jw` [00:01-00:46]; `F:Crtjn5VL5Is` [00:00-00:42]; `F:a4ya3UbN9-A` [0:26:17-0:28:37].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de configuración, campos exactos, cómo se marca la variable del producto en el mensaje.

### LS-05 · Métodos de pago, tipo de voz y modelo de OpenAI
- **Objetivo**: elegir cómo cobra la tienda, con qué voz responde el bot y qué modelo usa.
- **Requisitos**: LS-04; para la voz de LucidVoice, token e identificador de voz (véase `procedimientos/lucidvoice.md`, LV-18).
- **Pasos**:
  1. Métodos de pago: contraentrega activa por defecto; se pueden añadir transferencias con banco y número de cuenta.
  2. Tipo de voz: LucidVoice, ElevenLabs, OpenAI o texto. Con texto, el bot contesta en texto aunque le manden una nota de voz.
  3. Modelo de OpenAI: «Por default tenemos el 4 mini»; se agregó el 5 mini para productos complejos (variantes con precios distintos, obsequios, reglas extensas).
- **Límites**: el 5 mini cuesta «Aproximadamente el doble o un poco más del doble»; la recomendación del presentador es empezar con el 4 mini, que sirve para unas 20 o 30 referencias a la vez. Sobre OpenAI como voz el audio advierte que es «muy robótica» (paráfrasis de la ficha). Si se acaba el saldo de LucidVoice, el audio dice que el bot responde en texto sin error (sin comprobar).
- **Errores frecuentes**: modelo equivocado para el catálogo (interpretación de la ficha, no dicho).
- **Fuentes**: `F:a4ya3UbN9-A` [0:27:04-0:30:55]; `F:4d84jmpKPtw` [00:00-01:14]; `F:v9Xc-y_KdvE` [00:00-00:49].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde está el selector de modelo y si aplica a todo el bot o por flujo.

### LS-06 · Agrupar mensajes, dividir texto y tiempo de recepción
- **Objetivo**: acumular los mensajes seguidos de un cliente y responder una sola vez, o partir la respuesta en mensajes cortos.
- **Requisitos**: LS-04.
- **Pasos**:
  1. Activar «agrupar texto»: el bot espera los segundos del tiempo de recepción (en un ejemplo, ocho) y contesta todo en una respuesta.
  2. Cambiar el tiempo de recepción si hace falta; el audio cita 6, 5, 15 y 10 segundos como ejemplos.
  3. Activar «dividir texto» si se quiere responder en varios mensajes cortos.
  4. En los campos del bot de la plantilla, desactivar poniendo «falso» donde estaba «verdadero».
- **Límites**: agrupar «ahorra costos en Open AI»; dividir gasta más. El tiempo óptimo según un audio «está entre 10 y 20 segundos». Interpretación de la ficha: un tiempo largo retrasa la primera respuesta.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `F:m9QFMis9tFs` [00:01-00:50]; `F:5tOVSeR2cXw` [03:50-04:35], [05:20-06:10]; `F:a4ya3UbN9-A` [0:30:55-0:34:42].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde está la opción (los audios la sitúan en «campos del bot» o en la configuración general: véase Contradicciones, punto 11), valor por defecto y unidad.

### LS-07 · Políticas, preguntas frecuentes y reglas generales
- **Objetivo**: dar al bot la información y las reglas de toda la empresa.
- **Requisitos**: LS-04.
- **Pasos**:
  1. Escribir las políticas de la empresa.
  2. Cargar preguntas frecuentes de venta y preguntas frecuentes de posventa (estas últimas son para el asistente de posventa).
  3. Añadir reglas adicionales una a una y probar tras cada cambio.
  4. Si una regla no se cumple, repetirla en las reglas del producto (LS-17).
  5. Para redactar una regla, pedir a la IA del proveedor que use el bot una regla corta y concisa.
- **Límites**: una regla que contradiga otra causa interferencias; no se recomienda tocar el prompt del agente porque «puede que ya el pedido no se suba»; reparar un prompt dañado obliga a reinstalar la plantilla y reponer las plantillas de WhatsApp.
- **Errores frecuentes**: la IA responde lo que no debe (abrir el paquete, domingos, mascotas): se arregla agregando la pregunta frecuente; hacer 50 cambios y probar al final.
- **Fuentes**: `F:a4ya3UbN9-A` [0:36:14-0:37:46]; `F:x-yglYD1wGM` [0:46:22-0:49:25]; `F:Zijw0KKc-AI` [14:18-20:24]; `F:nOaoUeunLTE` [0:44:48-0:46:21].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de reglas y preguntas frecuentes generales.

### LS-08 · Notificaciones a administradores
- **Objetivo**: que las personas responsables reciban un aviso cuando el bot ejecuta una acción.
- **Requisitos**: plantillas de WhatsApp de notificación creadas; número con indicativo.
- **Pasos**:
  1. Para cada tipo de evento (confirmación de compra, cancelación, cambio de datos, otra compra, solicitud de asesor, comprobante de pago, garantía, error de OpenAI) poner el número con indicativo y un nombre; se pueden poner varios por evento.
  2. Para que una persona reciba todas, escribir «todas»; un segundo administrador se agrega con «enter» en una línea nueva.
  3. El administrador de errores de OpenAI avisa tras cuatro errores consecutivos.
- **Límites**: el número va sin guiones ni símbolos. Consejo del presentador: separar las de confirmación de compra (100 a 150 al día) de las de garantía y cambio de talla. Los números son datos personales (regla de TICDS, no dicho en el audio).
- **Errores frecuentes**: sin evidencia local; la ficha de `9mLfmQGPrk4` no dice por qué canal llega el aviso.
- **Fuentes**: `F:9mLfmQGPrk4` [00:00-00:49]; `F:5tOVSeR2cXw` [00:00-02:19], [02:19-03:04]; `F:a4ya3UbN9-A` [0:37:46-0:40:50].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: sintaxis exacta del campo de administradores, nombres de los tipos y si cada evento se activa por separado.

### LS-09 · Saludo personalizado con audio
- **Objetivo**: enviar un saludo con el nombre de la persona apenas inicia la conversación.
- **Requisitos**: LucidVoice instalado (véase `procedimientos/lucidvoice.md`).
- **Pasos**: en la configuración, activar «enviar saludo personalizado»; si se elige que no, no se envía.
- **Límites**: «Es diferente a los mensajes iniciales»; solo funciona con LucidVoice. El presentador lo da como «altamente comprobado» para subir la confianza: afirmación sin verificar.
- **Errores frecuentes**: un nombre vacío o raro podría dar un saludo extraño (interpretación de la ficha).
- **Fuentes**: `F:P1jKAqj5Huc` [00:00-00:27]; `F:a4ya3UbN9-A` [0:33:56-0:34:42].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde está la opción, si el audio se genera en cada conversación o es fijo y qué voz usa.

### LS-10 · Guardar los cambios (configuración y productos)
- **Objetivo**: asegurarse de que un cambio quede aplicado.
- **Requisitos**: ninguno.
- **Pasos**:
  1. En la configuración, tras llenar los campos, pulsar el botón guardar de abajo; si aparece una franja negra arriba, también sirve guardar ahí.
  2. Si no guarda, revisar los campos obligatorios; si guarda bien, aparece un mensaje al centro de la pantalla.
  3. En productos y bundles, el audio dice que se guarda al hacer clic afuera o al salir.
- **Límites**: los audios no coinciden: en 2025, «acá no hay botones de guardar, sino cuando ustedes salen se guarda automáticamente todo»; en `RQg6osrjBCw`, botón de guardar y franja negra («Es probable que sea una nueva actualización»). Véase Contradicciones, punto 9. En un bundle con variantes hay que guardar y salir antes de administrar variantes.
- **Errores frecuentes**: dar por aplicado un cambio sin ver el mensaje de guardado (hipótesis de auditoría de la ficha).
- **Fuentes**: `F:RQg6osrjBCw` [00:00-00:31]; `F:907bYilpmzo` [00:46-01:31]; `F:N0cxumxNuP4` [12:23-13:02]; `F:rdAIW-WUl5o` [50:52-52:22].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: los dos botones de guardar y el aviso de campos obligatorios.

---

# 3. Catálogo y productos

### LS-11 · Crear un producto simple
- **Objetivo**: crear el producto que entrena al bot y sirve para la landing.
- **Requisitos**: información del producto (nombre, precio, descripción, modo de uso, características, imágenes).
- **Pasos**:
  1. En el catálogo, crear producto con nombre y valor unitario. Si se confirman pedidos con Shopify, el nombre debe ser igual al de Shopify.
  2. Subir imágenes, testimonios y videos: para crear landing hacen falta «al menos cinco imágenes»; el bot envía las que el cliente pide.
  3. Escribir descripción, modo de uso, características técnicas y contenido del paquete; lo que no aplique puede quedar vacío.
  4. Configurar disponibilidad (landing, LucidBot), campos del formulario (correo, documento) y píxeles (Facebook, TikTok, Google Analytics) según el caso.
  5. Salir y guardar (LS-10).
- **Límites**: según el audio, entre más detallada la información, mejor responde el bot. «No por más productos es que vaya a vender más»: recomiendan pautar 5 a 10 productos (declaración del presentador). Un asistente de ChatGPT del presentador ordena nombre, descripción y mensaje inicial (su contenido no se leyó).
- **Errores frecuentes**: no poner el nombre del producto ni identificadores en la plantilla de arranque: «el bot no va a adivinar».
- **Fuentes**: `F:gecNODJJ_Co` [00:00-01:54]; `F:a4ya3UbN9-A` [0:40:04-0:51:36], [1:24:19-1:25:04]; `F:jMzwbzo2lZc` [00:01-01:32].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombres exactos de los campos del formulario, número de imágenes permitido y campos que el audio deja «para más adelante».

### LS-12 · Bundles (combos y promociones por cantidad)
- **Objetivo**: vender por cantidades con precio de promoción.
- **Requisitos**: producto creado (LS-11).
- **Pasos**:
  1. El primer bundle es el unitario, siempre se crea: «el precio para una unidad de ese producto».
  2. Agregar otro bundle (por ejemplo, dos unidades más baratas o «pague dos y lleve tres»): precio, cantidad, nombre y una imagen para el formulario de la landing.
  3. Guardar con clic afuera o con la barra negra de guardar.
- **Límites**: el nombre del bundle «va a salir en la landing page, no afecta nada en el bot»; los precios de los bundles sí los usa el bot. En un bundle que no es el unitario no se pueden modificar SKU, stock, integraciones ni imágenes, pero sí los precios. Combos de productos distintos: el audio dice que se trabaja en ello; mientras tanto se crea un producto que sea el combo.
- **Errores frecuentes**: confundir el bundle de uno con el de dos al explicar; las cifras del ejemplo de `QKVqzc-dNu0` no se pueden reconciliar solo con el audio.
- **Fuentes**: `F:907bYilpmzo` [00:00-01:39]; `F:a4ya3UbN9-A` [1:05:18-1:11:23]; `F:DCVDVzsXXec` [1:00:27-1:08:00]; `F:toTIz8rp-Is` [133:59-135:30].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde se crean los bundles dentro del producto y la barra negra de guardar.

### LS-13 · Variantes y precio por variante
- **Objetivo**: vender el mismo producto en tallas o colores con su propio precio e imagen.
- **Requisitos**: producto creado; guardarlo antes de administrar variantes.
- **Pasos**:
  1. En editar producto, al final, agregar la variante (por ejemplo talla S, M, L) y otra (color); si se usa Shopify, el nombre de las variantes también debe ser igual al de Shopify.
  2. Guardar y salir («Primero me salgo, lo guardo»).
  3. En «administrar variantes» del bundle de una unidad: precio unitario por variante (si todas cuestan igual, el precio va arriba), imagen por variante y SKU opcional.
  4. Si al administrar variantes de un bundle nuevo ocurre un problema, salir, guardar el bundle y volver a entrar.
- **Límites**: el bot usa la imagen de la variante cuando el cliente la pide; no existe enviar la foto cada vez que se pregunta por un producto (`Kt_qjYcZ8Ss`). Para dos productos parecidos con precios distintos, darles nombres diferentes, porque el bot se orienta por el nombre.
- **Errores frecuentes**: variante sin imagen (el bot podría no enviar la foto correcta, interpretación de la ficha); variable sobrante sin completar (observado en productos importados, LS-33).
- **Fuentes**: `F:QKVqzc-dNu0` [00:00-02:57]; `F:a4ya3UbN9-A` [1:04:33-1:11:23]; `F:Kt_qjYcZ8Ss` [27:19-29:36]; `F:nOaoUeunLTE` [0:50:59-0:52:30], [1:05:44-1:06:29]; `F:N0cxumxNuP4` [08:34-10:51].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: tabla de administrar variantes y qué es exactamente el problema del bundle nuevo.

### LS-14 · Permitir combinación de variantes en el formulario
- **Objetivo**: que el comprador elija una variante distinta por cada unidad de un bundle (por ejemplo una S y una M).
- **Requisitos**: producto con variantes (LS-13).
- **Pasos**: en Catálogo > producto > editar producto, activar la opción de permitir la combinación de variantes en el formulario.
- **Límites**: sin la opción, el bundle de dos manda dos unidades de la misma variante. En 2025 se mencionaba como algo «para más adelante» y luego como función disponible.
- **Errores frecuentes**: con la combinación sin habilitar, el formulario obliga a pedir dos unidades de la misma variante.
- **Fuentes**: `F:N0cxumxNuP4` [10:51-12:23]; `F:jMzwbzo2lZc` [17:41-18:26]; `F:a4ya3UbN9-A` [1:14:28-1:15:14]; `E-LS:35`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: interruptor exacto y su nombre.

### LS-15 · Mensaje inicial por producto
- **Objetivo**: cuando alguien llega desde una campaña, enviar un mensaje inicial del producto en lugar de preguntarle qué le interesa.
- **Requisitos**: producto creado con sus imágenes y videos; audio generado (véase `procedimientos/lucidvoice.md`, LV-09) si se quiere.
- **Pasos**:
  1. En editar producto, bajar y activar «mensaje inicial».
  2. Agregar los bloques: audio, imágenes y videos (elegidos de los cargados arriba), texto y una pregunta final que invite a responder.
  3. Ordenar los bloques (ejemplo del audio: audio, imagen, videos, texto y pregunta); entre cada uno hay esperas de unos segundos.
  4. Salir y guardar.
- **Límites**: imágenes «máximo 5 MB formato JPG o PNG»; videos «máximo 16 MB en formato MP4». Se dispara cuando llega un anuncio con identificador o cuando el cliente escribe el nombre del producto; si ya lo atendió el bot, no vuelve a salir; no usa etiquetas. Recomendación del presentador: la pregunta final debe asesorar, no empujar el cierre.
- **Errores frecuentes**: pregunta difícil de contestar (pedir medidas); no probar con varias personas escribiendo a la vez; si llega primero el texto, poner una espera entre la imagen y el texto; sin el nombre del producto el flujo no sabe qué mensaje enviar.
- **Fuentes**: `F:h0PakXYJM2I` [00:01-01:36]; `F:a4ya3UbN9-A` [0:51:36-1:01:29], [1:25:04-1:28:09]; `F:Kt_qjYcZ8Ss` [77:58-79:28]; `F:Zijw0KKc-AI` [02:01-06:39].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: interruptor, tipos de bloque y cómo se reordenan; el audio no explica cómo el bot sabe de qué producto viene la campaña.

### LS-16 · Hacer que el bot identifique el producto de un anuncio
- **Objetivo**: que quien llega desde un anuncio o con una palabra clave reciba el mensaje inicial del producto correcto.
- **Requisitos**: producto creado; mensaje inicial (LS-15); campañas conectadas (versión con selección de campañas).
- **Pasos** (según el directo `Kt_qjYcZ8Ss`):
  1. En el producto, seleccionar las campañas activas.
  2. Escribir el nombre o la palabra clave del producto, igual que en el texto de la plantilla del anuncio; el sistema decide por campaña o por palabra clave.
  3. Actualizar las campañas cada vez que se creen anuncios o productos nuevos.
- **Pasos** (según `a4ya3UbN9-A`, versión anterior): pegar a mano en «identificador de anuncios» el identificador del administrador de anuncios de Facebook y dejar plantillas de WhatsApp con el nombre del producto como respaldo.
- **Límites**: si el producto no tiene la campaña asociada, el sistema lo marca como venta orgánica y no llegan las métricas al anuncio. A veces Facebook no manda el identificador (unas 10 % de las veces, según el audio). La disponibilidad de la selección de campañas **se contradice entre videos** (Contradicciones, punto 4).
- **Errores frecuentes**: olvidar agregar la campaña (la palabra clave sirve de respaldo); no poner identificadores ni el nombre del producto.
- **Fuentes**: `F:Kt_qjYcZ8Ss` [02:46-05:57], [12:48-14:22]; `F:a4ya3UbN9-A` [0:43:09-0:45:27]; `F:DCVDVzsXXec` [1:00:27-1:08:00]; `F:7_E1h-vyOD8` [05:16-11:20].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde se selecciona la campaña, la palabra clave y el nombre; cómo se ve la lista de campañas.

### LS-17 · Reglas por producto y flujo inicial obligatorio
- **Objetivo**: afinar lo que el bot dice o hace con un producto concreto.
- **Requisitos**: producto creado.
- **Pasos**:
  1. En editar producto > reglas > nueva regla; ejemplos del audio: «se despachan máximo cinco unidades» y ventas al por mayor desde una docena.
  2. Para un obsequio, escribir una regla con el nombre del producto del catálogo que se agrega al resumen del pedido.
  3. Para forzar una secuencia, en la regla número uno escribir «flujo inicial obligatorio del producto», describir la secuencia (por ejemplo, preguntar la talla y luego el color) y repetir al final que siempre la cumpla.
  4. Agregar también las preguntas frecuentes del producto (las generales son de toda la empresa).
- **Límites**: el audio dice que el bot «va a intentar» seguir las reglas «siempre y cuando no se solape con las reglas generales y no cause interferencia». El flujo obligatorio se guarda en cada producto, no en un flujo del bot.
- **Errores frecuentes**: reglas que se solapan con las generales; esperar cumplimiento seguro.
- **Fuentes**: `F:mNHMQt_Jcos` [00:00-01:03]; `F:a4ya3UbN9-A` [1:01:29-1:05:18]; `F:x-yglYD1wGM` [1:29:05-1:30:38]; `F:Kt_qjYcZ8Ss` [71:54-74:55].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: formulario de reglas (texto libre o estructurado) y límite de reglas por producto.

### LS-18 · Apagar un producto y límite de productos
- **Objetivo**: dejar de ofrecer un producto sin borrarlo y evitar que el bot se confunda con un catálogo grande.
- **Requisitos**: producto creado.
- **Pasos**:
  1. En el producto, apagar la opción de disponibilidad para LucidBot; dejar encendidos solo los que se pautan o por los que suelen preguntar.
  2. No intentar eliminar: «no permiten que se eliminen productos»; «archivar» se anunció como próximo.
- **Límites**: borrar un producto dejaría pedidos en error, por la relación entre productos y pedidos (explicación del presentador). No hay límite de subida de productos, pero un modelo maneja una cantidad razonable (uno hasta unos 60, otros 300 o 500, según el audio); con más productos el bot se confunde. Otro directo habla de productos «de manera ilimitada».
- **Errores frecuentes**: dejar encendidos productos que ya no se pautan (más datos, más consumo de IA).
- **Fuentes**: `F:Kt_qjYcZ8Ss` [74:55-77:58]; `F:rdAIW-WUl5o` [40:53-43:10]; `F:a4ya3UbN9-A` [0:45:27-0:47:00], [1:28:54-1:30:25]; `F:wmwdrmZcr1s` [44:23-45:10].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombre exacto del interruptor y qué pasa con pedidos ya creados.

### LS-19 · Upsell después de la primera compra
- **Objetivo**: ofrecer un segundo producto cuando se confirma la primera compra por WhatsApp.
- **Requisitos**: la plantilla actualizada con el agente de upsell (LS-38); el segundo producto ya creado en el catálogo, con su integración, como producto individual (no combo).
- **Pasos**:
  1. En LucidSales: producto > editar producto > apartado del upsell (viene plegado) > activarlo.
  2. Elegir un producto del catálogo, su variante, el descuento (porcentaje o valor, excluyentes) y la cantidad que se lleva el cliente.
  3. Escribir el mensaje de bienvenida del upsell (puede llevar imagen, audio y video).
  4. En LucidBot: Herramientas > secuencia de mensajes > «salir del opsel»: fijar el tiempo de espera (ejemplo, 20 minutos); pasado ese tiempo el bot avisa que se perdió la oferta y sigue la posventa.
- **Límites**: un solo producto como upsell, con varias unidades; se envía cuando se confirma la primera compra; con Dropi debe ser de la misma bodega; si el pedido se sube a mano a la plataforma de envío, el upsell no se activa, y el flujo «subir manual» sí lo activa; apagarlo en el producto lo evita. No se probó con intangibles. La parte visual aún no estaba desplegada.
- **Errores frecuentes**: dejar el descuento en cero sin querer; usar un combo; dejar el agente antiguo de upsell.
- **Fuentes**: `F:wmwdrmZcr1s` [02:04-08:10], [10:27-13:29], [15:51-16:36], [23:31-25:03], [29:38-30:24], [46:42-47:32].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: campos del apartado de upsell, mensaje tal como llega al cliente y unidad del tiempo de espera.

---

# 4. Landings y píxel

### LS-20 · Crear una landing con IA (versión de 2025, beta)
- **Objetivo**: generar una landing con formulario a partir de un producto.
- **Requisitos**: descripciones del producto y «al menos cinco imágenes de producto».
- **Pasos**:
  1. En el producto, agregar la landing con IA.
  2. Escribir una instrucción corta de estilo (ejemplo: oscura, moderna, colores pastel) y elegir cuántos testimonios y de qué género.
  3. Generar; según el audio queda en menos de 10 segundos.
  4. Revisar: la página queda en un subdominio, con información del producto, testimonios y botones con formulario; poner la imagen de cada bundle.
- **Límites**: de 2025 y en beta. Sobre los testimonios generados: «Todo esto siempre es aleatorio». El subdominio era gratis; no hace falta comprar dominio. Con poca información la IA «va a intentar inventar» más.
- **Errores frecuentes**: pocas imágenes (con dos fotos quedó con pocas); testimonios generados que pueden ser publicidad engañosa (hipótesis de auditoría de las fichas).
- **Fuentes**: `F:SiP9tw_9abg` [00:02-00:55]; `F:N0cxumxNuP4` [03:53-05:25], [10:51-12:23]; `F:jMzwbzo2lZc` [03:04-05:26]; `F:I3lhS9rxaYw` [00:01-01:39].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde está la opción, el campo del prompt y el botón de generar.

### LS-21 · Crear una landing con IA (generador por secciones y plantillas)
- **Objetivo**: generar una landing completa, lista para pautar.
- **Requisitos**: producto con foto y precios bien creados; una API de Google AI (modelo de imagen) con saldo propio; según el audio, una suscripción de Gemini Pro no sirve y se necesita una cuenta de API de pago por consumo.
- **Pasos**:
  1. En el producto, «agregar nueva landing» > crear de cero (se abre el editor).
  2. Elegir idioma, secciones (por ejemplo antes y después, beneficios, tabla comparativa, testimonios, modo de uso, preguntas frecuentes) y, si se quiere, el ángulo de venta.
  3. Elegir la imagen del producto, móvil, escritorio o ambos, y una plantilla con vista previa.
  4. Generar la landing completa (alrededor de 1 a 1,5 minutos).
  5. Editar: regenerar imágenes con instrucciones o foto de referencia, ver en móvil, guardar, publicar.
- **Límites**: la landing no se cobra, las imágenes sí, directamente al proveedor: unos 200 a 400 pesos por imagen según el directo (véase Contradicciones, punto 2). Número de plantillas dicho: 5, «más de 100» o más de 150, según el directo. Cada regeneración de imagen cuesta.
- **Errores frecuentes**: si al generar «sale todo en rojo», probablemente no hay saldo o no se validó el token; un error 503 de la API de Google quedó sin respuesta; en el formulario faltan departamentos y municipios de territorios nacionales; una sección que mezcla productos se corrige regenerándola con otra imagen de contexto.
- **Fuentes**: `F:toTIz8rp-Is` [82:31-90:06], [94:40-95:26], [118:18-122:49]; `F:nOaoUeunLTE` [0:12:48-0:21:58], [0:32:41-0:34:14]; `F:x-yglYD1wGM` [0:20:14-0:30:25]; `F:Zijw0KKc-AI` [42:47-52:06]; `F:rdAIW-WUl5o` [31:00-33:17].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de la landing con IA, selección de secciones y plantillas, configuración de Google AI y créditos.

### LS-22 · Dominio de la landing y botón de WhatsApp
- **Objetivo**: publicar la landing con subdominio o dominio propio y enlazarla al bot.
- **Requisitos**: landing generada (LS-20 o LS-21).
- **Pasos**:
  1. Publicar: la landing sale responsive, con formulario, en un subdominio de LucidSales.
  2. Dominio propio: según el directo, se puede usar el mismo dominio que la tienda de Shopify o crear un subdominio con un DNS apuntando a LucidSales; no hay que comprar hosting, solo el dominio.
  3. Activar el botón de WhatsApp en la configuración; el mensaje «me interesa el producto» lleva el nombre del producto y puede disparar el flujo de e-commerce.
- **Límites**: en 2025 el botón «no está funcionando» en la demostración. Si no funciona hoy, las dos causas probables son no activarlo o no poner el número. La disponibilidad del dominio propio se contradice entre directos (Contradicciones, punto 10).
- **Errores frecuentes**: no activar el botón; no poner el número.
- **Fuentes**: `F:toTIz8rp-Is` [94:40-96:12], [100:44-101:29], [121:19]; `F:nOaoUeunLTE` [0:55:38-0:57:57]; `F:Kt_qjYcZ8Ss` [25:48-27:19]; `F:jMzwbzo2lZc` [13:51-14:36]; `F:wmwdrmZcr1s` [30:24-32:44].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: configuración de dominio y del botón.

### LS-23 · Píxel de Meta y eventos de compra
- **Objetivo**: medir la landing y que las ventas hechas por el bot figuren en las campañas.
- **Requisitos**: píxel de Facebook; en el bot, conexión con Facebook Ads.
- **Pasos**:
  1. En cada producto, pestaña de landing: pegar el identificador del píxel; vienen los eventos (formulario, carrito abandonado, compra, vista de página). Se puede verificar con una extensión del navegador.
  2. Para eventos de compra del bot: Ajustes > mi tienda > integraciones > Facebook Ads; luego «WhatsApp Meta Conversation». Otro directo describe la ruta como LucidSales > LucidBot > Ajustes > tienda/integraciones y activar la opción.
- **Límites**: según un directo, «Meta conversation» existe solo en LucidSales (B3). Desde ahí se envían solo eventos de compra.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `F:toTIz8rp-Is` [96:57-98:27]; `F:wmwdrmZcr1s` [47:32-48:19]; `F:x-yglYD1wGM` [1:05:30-1:06:15]; `F:Kt_qjYcZ8Ss` [53:30-55:02]; `F:Zijw0KKc-AI` [86:27-87:13].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pestaña de landing, campo del píxel y menús de Facebook Ads (las rutas difieren entre videos).

### LS-24 · Hacer un pedido de prueba y gestionarlo
- **Objetivo**: comprobar el recorrido formulario > pedido > confirmación sin ensuciar las métricas.
- **Requisitos**: producto y landing; datos de prueba (nunca reales).
- **Pasos**:
  1. Hacer un pedido de prueba por el formulario de la landing (el documento no es obligatorio si no se activa).
  2. Verlo en el gestor de pedidos: agregar productos, cambiar precios, dejar notas, indicar si es con recaudo o sin recaudo, confirmar y «guardar cambios».
  3. Si se cancela un pedido de prueba, usar la razón que corresponda: un pedido falso o de prueba «no cuenta en la métrica de conversión del producto».
  4. Con la validación de direcciones, el botón «verificar» manda al bot a pedir calle, carrera y referencia.
- **Límites**: la métrica muestra visitas, visitas únicas, órdenes y porcentaje. La validación de Google Maps da unas 5.000 solicitudes gratuitas al mes y, pasado ese límite, necesita saldo (dicho en un directo).
- **Errores frecuentes**: pedidos con teléfono incompleto (en 2025 fue una petición de validar el prefijo y los 10 dígitos, no una función).
- **Fuentes**: `F:a4ya3UbN9-A` [1:11:23-1:16:45]; `F:N0cxumxNuP4` [06:16-07:49]; `F:jMzwbzo2lZc` [14:36-15:22]; `F:7_E1h-vyOD8` [55:38-60:12]; `F:nOaoUeunLTE` [0:38:00-0:38:46], [0:50:13-0:50:59].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: gestor de pedidos, razones de cancelación disponibles y pantalla de métricas.

---

# 5. Pedidos e integraciones

### LS-25 · Integrar Dropi y relacionar productos
- **Objetivo**: que los pedidos suban a Dropi y se notifiquen los estados al cliente.
- **Requisitos**: cuenta de Dropi (proveedor o dropshipper); si es dropshipper, dar «me gusta» (favoritos) al producto en Dropi para que aparezca en la lista; plantillas de Meta de estados (módulo anterior del curso).
- **Pasos**:
  1. En Dropi: módulo de integraciones > agregar una integración de tipo bot; en el nombre de la tienda poner el identificador de cuenta de LucidBot (está en Ajustes > Integraciones), pegado sin espacios; copiar el token de Dropi.
  2. En LucidSales: ajustes > integraciones > gestionar Dropi; elegir proveedor o dropshipper, pegar el token y conectar.
  3. En el producto: activar la integración Dropi, elegir el producto de la lista («relacionar tu producto») y, si tiene variantes, «administrar variantes» del bundle de una unidad y vincular cada variante (S con S, M con M).
  4. Para cambiar de cuenta de Dropi: conectar el nuevo token sin eliminar la integración de la cuenta anterior; los pedidos viejos siguen notificando a la anterior.
- **Límites**: solo se puede conectar una cuenta de Dropi (se aconseja la de dropshipping, no la de bodega). El precio unitario del producto relacionado es el que se sube a Dropi. Si el identificador de cuenta no se pone, no llegan los estados al cliente (LS-35). Un directo dice que un producto no admite doble integración y otro (`F:rdAIW-WUl5o` [15:49-18:06]) que sí (Contradicciones, punto 6).
- **Errores frecuentes**: producto sin relacionar (en 2025 «Lo que no está conectado es el producto»); variante sin emparejar.
- **Fuentes**: `F:ib1k6wTMk58` [00:13-01:02], [02:01-03:22]; `F:jMzwbzo2lZc` [05:26-06:57]; `F:a1mXRlcLqGo` [00:00-01:31], [02:16-04:08]; `F:a4ya3UbN9-A` [1:16:45-1:21:17]; `F:Kt_qjYcZ8Ss` [08:12-10:28], [79:28-81:47]; `F:x-yglYD1wGM` [0:57:48-0:58:35]; `F:rdAIW-WUl5o` [15:49-18:06]; `E-MI:26`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: ruta exacta de menús en LucidSales y Dropi, campo del identificador de cuenta, pantalla de administrar variantes.

### LS-26 · Subir un pedido a la plataforma de despacho: manual o automático
- **Objetivo**: enviar el pedido a Dropi (u otra plataforma) revisándolo antes.
- **Requisitos**: integración conectada (LS-25 a LS-30) y producto relacionado.
- **Pasos**:
  1. En el gestor de pedidos, revisar dirección, producto y precio.
  2. Pulsar «subir pedido» a la plataforma elegida: se ve el detalle (estado, valor de flete, transportadora, guía).
  3. Dejar desactivada la subida automática si se quiere que LucidSales sea «el filtro» donde revisar los datos antes de subir.
- **Límites**: el presentador recomienda tener la subida automática desactivada (Dropi, Effi); el directo `Kt_qjYcZ8Ss` dice que, tras integrar, «cada vez que el bot cierre una venta» la manda a Dropi. Un pedido editado en Dropi y vuelto a subir queda como «reemplazada». La acción de rechazar o pedir anticipo a clientes con mala calificación espera una API de Dropi que no había sido entregada.
- **Errores frecuentes**: el bot puede mandar una dirección inexistente o un pedido sin datos; pedidos confirmados que no se suben.
- **Fuentes**: `F:a1mXRlcLqGo` [00:45-02:16]; `F:ib1k6wTMk58` [01:02-01:33]; `F:P9zeA4KEXj8` [04:38-05:07]; `F:a4ya3UbN9-A` [1:19:02-1:21:17]; `F:Kt_qjYcZ8Ss` [08:12-10:28], [43:33-45:03]; `E-MI:26`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombre exacto del interruptor de subida automática y del botón «subir pedido».

### LS-27 · Integrar Effi
- **Objetivo**: crear órdenes de venta en Effi desde los pedidos de LucidSales y sincronizar stock y precio.
- **Requisitos**: cuenta de Effi; artículo de flete creado en Effi; producto ya creado en LucidSales; plantilla B3.
- **Pasos**:
  1. En LucidBot > integraciones > conectar Effi; en Effi, administración > usuarios de sistema > «ver más detalles», copiar la API Key y pegarla en LucidBot.
  2. En Effi, administración > integraciones e-commerce: crear una integración con plataforma LucidBot (nombre libre), orden de venta, correo, artículo de flete y vendedor si hace falta; al final se pega la API Key en LucidSales (ajustes > integraciones).
  3. Vincular un producto: en Effi, en el artículo, vincular con e-commerce, elegir la integración y el producto de LucidSales (se puede filtrar por ID, SKU o nombre); elegir si «Actualizar precio de e-commerce» y la sucursal.
  4. En el pedido, pulsar «subir pedido a FI» (cita parcial de la ficha); aparece en Effi en ventas, órdenes de venta.
  5. Productos con variantes: relacionar cada una por separado; la actualización del precio puede tardar algunos segundos o uno o dos minutos.
- **Límites**: Effi solo se integra con la B3 porque la conexión va «de allá para acá» (`a4ya3UbN9-A`). El audio no deja claro si la API Key que se pega en Effi es la de LucidBot o la de LucidSales.
- **Errores frecuentes**: variante sin vincular podría dejar pedidos sin stock o precio correcto (interpretación de la ficha).
- **Fuentes**: `F:P9zeA4KEXj8` [00:00-05:07]; `F:a4ya3UbN9-A` [1:50:10-1:50:56].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: menús de Effi, formulario de integración, botón de subir pedido, interruptor de subida automática.

### LS-28 · Integrar Aveonline
- **Objetivo**: subir pedidos de WhatsApp a Aveonline y generar la guía.
- **Requisitos**: cuenta de Aveonline (gratis, según su invitado) y sus credenciales.
- **Pasos** (versión del presentador):
  1. Ajustes > Integraciones > Tienda > AveOnline.
  2. Agregar usuario y contraseña de Aveonline y seleccionar el canal de ventas.
  3. Activar o desactivar dos automatizaciones: «subir el pedido automáticamente» y «generar guía de envío».
  4. En Pedidos aparece la opción de subir por Aveonline.
- **Pasos** (versión del invitado): al digitar las credenciales se genera un token que se pega en Aveonline: nombre de la tienda, escoger la opción de LucidBot, pegar el token y guardar.
- **Límites**: el audio mezcla ambas versiones y no aclara si son dos mitades del mismo procedimiento ni si la pantalla es de LucidSales o de LucidBot. Guía automática recomendada en venta anticipada; apagarla en contraentrega para confirmar antes. Las integraciones de Aveonline, Easy y 99 Envíos se hacen desde LucidSales, no desde LucidBot (`a4ya3UbN9-A`).
- **Errores frecuentes**: el audio no dice qué pasa si falla la subida.
- **Fuentes**: `F:qvmm3JVWFbs` [06:05-06:51], [20:31-22:48], [24:23-27:30]; `F:a4ya3UbN9-A` [1:50:56-1:51:41]; `E-LS:30`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantallas de integración y de Aveonline, aclarar dónde se genera el token.

### LS-29 · Integrar Venndelo y trabajar con doble integración
- **Objetivo**: subir pedidos a Venndelo.
- **Requisitos**: cuenta de Venndelo.
- **Pasos**:
  1. Ajustes > integraciones: pegar la API que entrega Venndelo y conectar.
  2. En el producto: editar, activar la automatización de Venndelo, seleccionar el producto de Venndelo y editar variantes (por ejemplo color).
- **Límites**: según este directo, un producto no puede tener doble integración («no está dejando hacer doble integración») y lo están arreglando; solución temporal: dos productos con nombres distintos, uno apagado y otro encendido. Otro directo dice lo contrario (Contradicciones, punto 6). Hay un pedido no validado que no se sube.
- **Errores frecuentes**: pedido que no sube por una integración: se elimina el producto y se agrega el de la otra integración con el mismo precio (solución del presentador).
- **Fuentes**: `F:Kt_qjYcZ8Ss` [67:18-71:09]; `F:rdAIW-WUl5o` [15:49-18:06].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de integraciones y de variantes de Venndelo.

### LS-30 · Despachar por una logística de última milla desde LucidSales
- **Objetivo**: despachar un pedido de una ciudad cercana por una empresa logística aliada.
- **Requisitos**: integración activa y pedido en el panel; cobertura local (el ejemplo es el Valle de Aburrá).
- **Pasos**:
  1. En integraciones, crear la cuenta o inscribir la existente; al integrar queda la billetera con saldo automático.
  2. En la lista de pedidos, elegir despachar por Venndelo, Dropi «por cualquiera de las que yo tenga integradas» o por esta logística.
  3. Pulsar «cotizar flete», revisar la cotización y subir: el pedido queda en la plataforma de la empresa para recolección.
  4. Ver entradas, pedir el dinero y revisar pedidos despachados en la billetera.
- **Límites**: cobertura de 46 ciudades según el audio; la empresa no estaba integrada en Dropi; cifras y condiciones (devoluciones, seguro) son declaraciones de un tercero. El nombre de la empresa no se pudo fijar: el subtítulo dice «Swipe» o «Sway» y la documentación del repositorio, «Swayp» (`E-LS:30`).
- **Errores frecuentes**: el audio no los da.
- **Fuentes**: `F:I1AEP64L69o` [01:45-07:07], [11:41-13:12]; `F:rdAIW-WUl5o` [15:49-18:06].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: lista de pedidos con botón de despachar, cotización y billetera.

### LS-31 · Conectar Tienda Nube con LucidBot (pedidos y carritos hacia LucidSales)
- **Objetivo**: confirmar pedidos y recuperar carritos abandonados de una tienda de Tienda Nube.
- **Requisitos**: tienda en Tienda Nube (cualquier plan); cuenta de LucidBot (interpretación de la ficha).
- **Pasos**: desde Tienda Nube, en la aplicación de LucidBot (sección de marketing de la tienda de aplicaciones), hacer la integración «de tienda nube hacia Lucitbot»; el audio dice que tarda «2 minuticos» y que se piden unos datos que no nombra.
- **Límites**: la integración no se inicia desde LucidBot. El presentador dice que el sistema confirma el pedido por WhatsApp, puede ofrecer un upsell y sube el pedido a LucidSales para despacharlo. Tienda Nube no figura entre las tiendas del sitio (`E-LS:28`). Precios y comisiones de Tienda Nube son de su invitada y cambian.
- **Errores frecuentes**: el audio no los da; por analogía con Shopify, un pedido sin teléfono podría no sincronizarse (hipótesis de la ficha, no dicho).
- **Fuentes**: `F:7H6eVHcNO1I` [01:35-03:06], [22:09-25:11], [40:29-40:55].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde se instala la aplicación, campos de la conexión y el mensaje que recibe el cliente.

### LS-32 · Conectar Dropanas (Venezuela)
- **Objetivo**: subir pedidos a Dropanas, una plataforma de dropshipping de terceros.
- **Requisitos**: usuario en Dropanas, token de Dropanas, cuenta de LucidBot y número de WhatsApp separados para Venezuela.
- **Pasos**: «ajustes, mi tienda, integraciones» > Dropanas > pegar el token > conectar. Los pedidos de LucidBot aparecen en «órdenes por aprobar»; al confirmarlos se genera la orden de reparto.
- **Límites**: el audio no dice en qué panel está la ruta (la ficha interpreta que es el de LucidSales); conseguir un número de Venezuela tiene trabas y Dropanas no presta ese servicio. Cifras de efectividad, tarifas y pagos son declaraciones de los ponentes.
- **Errores frecuentes**: dirección sin numeración; teléfono incorrecto.
- **Fuentes**: `F:RoFpP1FtWBk` [11:57-13:29], [46:11-46:56], [1:07:33-1:10:00].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de integraciones y origen del token en Dropanas.

### LS-33 · Superbodega: publicar, importar y duplicar un producto
- **Objetivo**: compartir un producto con su estrategia (fotos, reglas, mensaje inicial, variables, integración) o importar el de otra persona.
- **Requisitos**: cuenta de LucidSales; para publicar, producto completo con integración de Dropi ya creada.
- **Pasos**:
  1. Publicar: editar producto > «incluir en la superbodega» > elegir público o privado (en privado, escribir los correos de las cuentas de LucidSales a las que se comparte) y, si se quiere, un enlace de creativos.
  2. Importar: abrir la Superbodega, «importar producto» y revisar en el catálogo (estrategia, integración, imágenes, variables); el producto importado es una copia editable.
  3. Duplicar: en el catálogo, botón duplicar; se edita nombre, integración y reglas.
- **Límites**: en el prelanzamiento solo se importa la integración de Dropi; con otra integración «no te va a dejar», «al menos por ahora». No hay botón para eliminar. El importador puede actualizar desde la Superbodega si el dueño cambia algo. Los productos publicados son datos de negocio y estrategia: revisar si son públicos o privados (hipótesis de la ficha).
- **Errores frecuentes**: productos sin descripción ni modo de uso; variables sin completar o una variable sobrante.
- **Fuentes**: `F:rdAIW-WUl5o` [04:23-11:17], [19:37-21:08], [24:11-31:00], [35:35-37:52]; `F:wmwdrmZcr1s` [25:03-26:36]; `E-LS:37`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pantalla de la Superbodega, diálogo «incluir en la superbodega», qué campos se copian y botón de actualizar.

### LS-34 · Cotizar el flete, elegir plataforma de despacho y ver la confiabilidad del destinatario
- **Objetivo**: decidir por dónde despachar cada pedido y evaluar el riesgo del destinatario.
- **Requisitos**: varias integraciones creadas.
- **Pasos**: en el pedido, elegir entre Dropi, Venndelo o Effi, y usar el cotizador («quiero cotizar por esta») para ver los valores de cada una. La confiabilidad del destinatario aparece en el pedido, con la base de una transportadora vía Venndelo; Dropi dijo que también la daría.
- **Límites**: el sitio la lista como función del plan Pro («Evalúa la confiabilidad de tus clientes», `E-LS:38`) sin explicar el criterio; el audio da uno. El filtro de clientes de riesgo con IA es una intención futura, no una función actual.
- **Errores frecuentes**: un problema en pantalla que el presentador no entiende al elegir proveedor (sin diagnóstico).
- **Fuentes**: `F:rdAIW-WUl5o` [15:49-19:37], [21:08-24:11]; `F:Kt_qjYcZ8Ss` [43:33-45:03]; `E-LS:38`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: elección de proveedor, cotizador y columnas de confiabilidad.

### LS-35 · Diagnosticar estados de pedido que no llegan al cliente
- **Objetivo**: saber por qué no salen los mensajes de estado o de seguimiento.
- **Requisitos**: acceso al panel de LucidBot.
- **Pasos**:
  1. Revisar que, al crear la integración de Dropi, se puso el identificador de cuenta; si no, recrear la integración con el identificador de Ajustes de LucidBot.
  2. Abrir Inbox > contacto > registro de errores y ver la plantilla marcada con error.
  3. Interpretar el error: un error de WhatsApp puede indicar campo faltante (plantilla mal creada) o límite diario de envíos; copiar el error y consultarlo a soporte.
  4. Para saber si Meta bloqueó una plantilla: Ajustes > canales > WhatsApp > gestionar; abajo aparecen las plantillas con estado aprobada, rechazada o pendiente.
- **Límites**: las rutas de menú no se vieron; en otras fichas el registro de errores se ubica en Flujos (`procedimientos/lucidbot.md`, REP-04).
- **Errores frecuentes**: dar poco contexto del proveedor (puede ser Dropi, Mastershop o Venndelo).
- **Fuentes**: `F:Kt_qjYcZ8Ss` [18:10-20:29], [47:23-48:58]; `F:nOaoUeunLTE` [0:28:09-0:29:40].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: pasos de menú del registro de errores y de estado de plantillas.

### LS-36 · Que el bot no pierda el contexto de un video o un catálogo enviado
- **Objetivo**: que el bot sepa qué contenido se envió y mande el catálogo como enlace.
- **Requisitos**: producto con video; pregunta frecuente de ventas.
- **Pasos**:
  1. En el catálogo del producto, junto al video, rellenar la pregunta o el mensaje de seguimiento que describe el video.
  2. Para que mande el catálogo en un enlace: crear una pregunta frecuente de ventas sobre si tienen catálogo, con la respuesta y la URL, en cada producto y también en las preguntas frecuentes de ventas del bot.
- **Límites**: cuando un flujo envía algo, el bot «no tiene ni idea de qué se está enviando». Son preguntas de ventas, no de posventa.
- **Errores frecuentes**: dar por hecho que el bot «ve» lo que mandó un flujo.
- **Fuentes**: `F:nOaoUeunLTE` [0:29:40-0:31:56], [0:44:48-0:46:21], [0:48:41-0:49:27].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: campo exacto del video y de la pregunta de seguimiento.

---

# 6. CRM, automatizaciones y actualización

### LS-37 · Pipelines de CRM de la plantilla de LucidSales
- **Objetivo**: seguir los pedidos, calificar leads y mover tarjetas según el estado del pedido.
- **Requisitos**: plantilla instalada; plantillas de WhatsApp de estados de pedido aprobadas.
- **Pasos** (qué trae, según el audio):
  1. Pipeline de pedidos: «pendiente por confirmar» y, tras confirmar, «errores al subir o subidos»; si hay error, entrar a la tarjeta, corregir y volver a subir.
  2. Calificación de leads (frío, tibio, caliente o spam): un flujo con un paso de OpenAI revisa la conversación; un spam apaga el bot y cambia el nombre del contacto. Se dispara desde una secuencia de mensajes de remarketing.
  3. Estados de pedido (guía generada, en reparto, despachado, oficina, entregados, devueltos): flujos en la carpeta de LucidSales > plantillas de WhatsApp > estados de pedido envían la plantilla y mueven la tarjeta; entregado marca ganado y devuelto marca perdido.
  4. Oficina: tres notificaciones y revisión a las 48 horas (día 1, día 3, día 5). Garantía y novedades: etapas parcialmente manuales. Pago anticipado: el comprobante se mueve solo a «recibido»; confirmarlo es manual.
- **Límites**: el audio de `ESN2w1yyCrg` dice que el flujo de calificación «es beta temporalmente»; `a4ya3UbN9-A` dice que no está activa por incompatibilidad con la B2. Quien ya tiene CRM elaborados debe conservarlos. Entregado/devuelto en analítica refleja estados, no ventas verificadas (hipótesis de la ficha).
- **Errores frecuentes**: tarjetas atascadas en etapas manuales; spam marcado por error.
- **Fuentes**: `F:ESN2w1yyCrg` [00:00-10:37]; `F:a4ya3UbN9-A` [1:42:35-1:47:08].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombres exactos de las etapas, tarjetas, prompt de calificación y la vista de ganado y perdido.

### LS-38 · Actualizar la plantilla sin perder personalizaciones
- **Objetivo**: instalar una versión nueva de la plantilla (por ejemplo la del upsell) conservando lo propio.
- **Requisitos**: saber qué flujos y plantillas de WhatsApp se modificaron; acceso a las instrucciones de actualización de la comunidad (su contenido no se usó aquí).
- **Pasos**:
  1. Centro de IA > lista de lo instalado > tres puntos > eliminar los agentes (todos, o solo el agente de upsell si el prompt está muy personalizado).
  2. «Instalar la actualización base» y elegir el bot; luego instalar la del país.
  3. Las plantillas de WhatsApp solo cambian si se instalan las que las traen; si dejan de llegar notificaciones, abrir el flujo > tres puntos > versiones anteriores del flujo > restaurar.
  4. Repetir en cada flujo modificado.
- **Límites**: borrar agentes pierde personalizaciones; la actualización no cambia el prompt base (según el audio). Editar el prompt sin conocimiento puede romper la subida de pedidos. Se anunció una actualización automática de flujos, sin fecha.
- **Errores frecuentes**: dejar el agente antiguo; confundir fechas (en el audio 20 o 25 de agosto, sin año).
- **Fuentes**: `F:wmwdrmZcr1s` [02:04-05:07], [38:19-44:23]; `F:x-yglYD1wGM` [1:24:29-1:27:32]; `F:Zijw0KKc-AI` [54:23-55:53]; `F:Kt_qjYcZ8Ss` [57:18-59:33].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: ubicación del Centro de IA y de la versión instalada.

### LS-39 · Obsequio al entregar el pedido (plantilla «entregado»)
- **Objetivo**: enviar un agradecimiento con un obsequio según el producto tras el estado «entregado».
- **Requisitos**: plantilla de estados de pedido; el obsequio como enlace si es un archivo.
- **Pasos**: Flujos de trabajo > B3 > plantillas de WhatsApp > plantillas de estados de pedido > «entregado»; el flujo ya trae la condición de 24 horas (dentro de 24 horas, mensaje normal; si no, plantilla); añadir otra condición de que los productos ordenados contengan el nombre del producto y, si se cumple, enviar una plantilla propia con el enlace.
- **Límites**: el video de cómo agregar un obsequio estaba «en cola». Una plantilla propia requiere aprobación de Meta.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `F:Kt_qjYcZ8Ss` [36:34-37:22], [40:29-42:46].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: constructor de condiciones de la plantilla.

---

# 7. API de LucidSales (especificación)

Todo lo de esta sección es **Documentado** con la especificación «LucidSales Core API» 1.0.0 (servidor `https://panel.lucidsales.co/b`, 16 rutas, sin webhooks). **Nada se ejecutó**: ninguna operación fue llamada. Las operaciones con efectos exigen autorización de TICDS y la política del cliente (`E-LS:111-119`).

### LS-40 · Autenticar una llamada
- **Objetivo**: enviar la clave en el encabezado correcto.
- **Requisitos**: una clave (de LucidBot o de LucidSales, según la especificación).
- **Pasos**: poner la clave en `Authorization` **sin** el prefijo `Bearer`; las rutas `account-connections` exigen además `x-token` (JWT del usuario autenticado).
- **Límites**: no se sabe cuál clave sirve en cada ruta; `POST /api/v1/orders/cancel` cita un esquema `ApiKeyAuth` que no está definido (solo existe `ApiKey`): la autenticación real de esa ruta es desconocida. Los 401 dicen «Token inválido (Authorization no coincide con apiKey)».
- **Errores frecuentes**: usar `Bearer` (el sitio comercial lo muestra así; véase Contradicciones, punto 8).
- **Fuentes**: `S-LS:14-28`, `S-LS:36-45`, `S-LS:593-597`; `E-LS:59-60`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica (no hay captura que contrastar); falta comprobar con una clave de prueba autorizada.

### LS-41 · Crear y actualizar un pedido (`POST /api/v1/orders/create`, `PUT /api/v1/orders/update`)
- **Objetivo**: registrar o modificar un pedido desde un sistema externo.
- **Requisitos**: `phone` y `products[]` (cada uno con `product_id`, `price`, `quantity`); `update` exige además `id`.
- **Pasos**: enviar el cuerpo JSON; opcionales: nombre, apellido, ciudad, departamento, dirección, código postal, documento, correo, descuentos y valores añadidos globales o por ítem, variaciones, `source` (lucidbot, shopify, whatsapp, manual, Instagram, WebChat, testing, messenger, TikTok, SMS), `ctwa`, `ad`, `notes`, `lucidbot_inbox`.
- **Límites**: respuestas 200, 400, 401, 500; no hay cuerpo de respuesta tipificado. Tiene efectos (crea o cambia un pedido); un origen `testing` existe en la lista, pero la especificación no dice que evite métricas.
- **Errores frecuentes**: datos inválidos o faltantes (400); clave no coincidente (401).
- **Fuentes**: `S-LS:138-353`, `S-LS:355-585`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica; falta comprobar en cuenta de pruebas.

### LS-42 · Cancelar un pedido y agregar un ítem (`POST /api/v1/orders/cancel`, `POST /api/v1/orders/add-item`)
- **Objetivo**: cancelar un pedido (con motivo opcional) o sumarle un producto.
- **Requisitos**: cancelar exige `id` (entero); agregar un ítem exige `id`, `product_id`, `price`, `quantity`.
- **Pasos**: enviar el cuerpo JSON; en los ítems se admiten descuento (valor o porcentaje 0 a 100), valor añadido y variaciones.
- **Límites**: cancelar devuelve 404 si el pedido no existe. En el uso observado en video, la razón de cancelación influye en si el pedido cuenta en la conversión (LS-24); la especificación no lo dice.
- **Errores frecuentes**: 401 por la autenticación no definida en `cancel`.
- **Fuentes**: `S-LS:587-638`, `S-LS:640-750`; `F:N0cxumxNuP4` [07:03-07:49].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### LS-43 · Consultar productos y referencias (lectura)
- **Objetivo**: listar productos o leer uno.
- **Requisitos**: clave.
- **Pasos**: `GET /api/v1/products` con filtros `id`, `name` o `sku`; `GET /api/v1/products/{productId}`; `GET /system_references` (parámetro `domain`) y `GET /system_references/{domain}`.
- **Límites**: sin esquema de respuesta; las rutas de referencias no declaran seguridad propia (heredan la global `ApiKey`). Son lecturas, pero devuelven el catálogo del cliente: no copiarlo a conocimiento común.
- **Errores frecuentes**: 404 si el producto no existe; 400 si falta el dominio.
- **Fuentes**: `S-LS:752-836`, `S-LS:1323-1382`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### LS-44 · Consultar planes y estado de la suscripción (lectura) y cambiar de plan (con efectos)
- **Objetivo**: ver planes, permisos y estado de la suscripción; elegir o cambiar un plan.
- **Requisitos**: clave; para `select`, `idPlan` e `idEmpresa`.
- **Pasos**: lectura: `GET /subscription-plans/list`, `GET /subscription-plans/permissions`, `GET /subscriptions/status`. Con efectos: `POST /subscription-plans/select` (checkout o cambio de plan), `POST /subscription-plans/cancel-pending-downgrade`, `POST /subscriptions/portal` (portal de facturación de Stripe).
- **Límites**: el estado devuelve datos como `status`, `trialDaysLeft`, `hasActiveDiscount`; la especificación contempla tiendas **exceptuadas** de suscripción (por empresa, correo o dominio) y un descuento activo: es una lectura de TICDS (interpretación) que podría explicar por qué algunas cuentas figuran gratis (Contradicciones, punto 1). Cambiar de plan activa un cobro: no se ejecuta sin autorización.
- **Errores frecuentes**: 409 en estados `past_due` o cambio ya en curso.
- **Fuentes**: `S-LS:838-1172`, `S-LS:1174-1320`; `E-LS:89-91`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### LS-45 · Vincular las cuentas de LucidCalls y LucidVoice a la tienda
- **Objetivo**: guardar en la tienda activa los identificadores de cuenta de LucidCalls y LucidVoice.
- **Requisitos**: clave, encabezado `x-token` y los identificadores enteros de cada cuenta.
- **Pasos**: `POST /account-connections/connect-lucid-account` con `lucidcalls_acc_id` y `lucidvoice_acc_id` (ambos opcionales y anulables); leer con `GET /account-connections/get-connected-lucid-accounts`.
- **Límites**: la especificación no dice qué hace LucidSales con las cuentas vinculadas ni cómo se obtienen los identificadores; no hay ruta de pedido con llamada. Un directo dice que se espera tener en LucidSales la gestión de LucidCalls (futuro). Véase también `procedimientos/lucidcalls.md`, LC-14.
- **Errores frecuentes**: 400 si la tienda activa no se encuentra; 401 sin `x-token`.
- **Fuentes**: `S-LS:30-137`; `F:wmwdrmZcr1s` [30:24-32:44]; `E-MI:68`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

---

# Integración con LucidBot: especificado frente a audio

Nada de esto está comprobado en una cuenta. *Especificado* es lo que dice la especificación de LucidSales archivada; *Audio* es lo que dicen los videos (solo transcripción). La tabla reúne lo que ya figura en este archivo; no añade datos nuevos.

| Aspecto | Especificado (`S-LS`) | Dicho en audio |
|---|---|---|
| Clave | `Authorization` acepta «Enviar api key de LucidBot o LucidSales», sin `Bearer`; no se sabe cuál sirve en cada ruta (`S-LS:20`; LS-40) | La clave se genera en LucidBot (Ajustes > Integraciones) y se pega en la pestaña de LucidBot de LucidSales (LS-03; `F:mtSsnTTLJ40` [00:00-00:47]) |
| Eventos salientes | Ninguno: 16 rutas y ningún webhook (sección 7) | El sitio comercial promete webhooks de pedido, pago, guía, entrega y devolución (Contradicciones, punto 8) |
| Vínculo con otras cuentas Lucid | `POST /account-connections/connect-lucid-account` con `lucidcalls_acc_id` y `lucidvoice_acc_id`; no dice qué hace LucidSales con ellas (`S-LS:30-137`; LS-45) | Un directo espera tener en LucidSales la gestión de LucidCalls (LS-45) |
| Cliente de LucidSales y contacto de LucidBot | Sin documentar cómo se vinculan (Contradicciones, punto 18) | Los videos tratan la plantilla B3 como un conjunto (Contradicciones, punto 17) |

---

# Contradicciones y dudas abiertas

1. **Precio y plan: gratis frente a 26 y 53 USD.** El sitio del 2026-10-28 muestra plan Básico de 26 USD y Pro de 53 USD, con 7 días gratis y sin comisión (`E-LS:89-92`). Los videos dicen: tres meses de beta gratis (2025, `F:jMzwbzo2lZc` [15:22-17:41]); «la membresía de Lucit Sales no tiene costo por ahora» (`F:a4ya3UbN9-A` [0:19:08]); «gratis en el momento» (`F:Zijw0KKc-AI` [84:10-85:42]); cobro «el otro mes», 50 % de por vida y entre 20 y 30 USD (`F:rdAIW-WUl5o` [37:52-40:08]); alrededor de 28 USD (`F:nOaoUeunLTE` [0:40:16-0:44:03]); «Lucit Sales no tiene valor» (`F:toTIz8rp-Is` [119:49-121:19]); gratis (`F:DCVDVzsXXec` [1:00:27-1:08:00]). Sin fecha de los videos no se resuelve. La especificación contempla tiendas exceptuadas de suscripción (`S-LS:895`): interpretación, no hecho.
2. **Créditos y quién paga la IA.** El sitio muestra «inicia hoy y recibe 20,000 créditos» sin decir de qué producto (`E-LS:94`) y deja sin confirmar quién paga Google (`E-LS:95`). Los directos dicen que la landing no se cobra y que las imágenes se pagan al proveedor con su clave (`F:toTIz8rp-Is` [118:18-119:03]; `F:nOaoUeunLTE` [0:20:28-0:21:13]); otro habla de un pago único mensual ilimitado y sin créditos, a la vez que cobra por imagen (`F:rdAIW-WUl5o` [40:08-43:10]). Costo por imagen dicho: unos 380 (`toTIz8rp-Is`), 150 a 250 (`nOaoUeunLTE`), 390 (`Zijw0KKc-AI`), 200 (`rdAIW-WUl5o`).
3. **Carrito abandonado.** En 2025 «No lo tenemos todavía» (`F:jMzwbzo2lZc` [14:36-15:22]; `E-LS:39`). La B3 trae confirmación y carritos abandonados (`F:a4ya3UbN9-A` [1:48:38-1:49:23]); otro directo dice que recuperar carritos en la landing llega «próximamente» (`F:toTIz8rp-Is` [133:14-133:59]) y a la vez muestra una llamada de recuperación (`[35:59-40:36]`); `F:DCVDVzsXXec` dice «ya estamos viendo». Parece depender del origen del pedido (Shopify o Tienda Nube frente a landing), pero no está documentado.
4. **Selección de campañas: ¿disponible o futura?** `F:a4ya3UbN9-A` [0:43:09-0:45:27]: pegar identificadores a mano, la selección «todavía no está disponible». `F:DCVDVzsXXec` [1:00:27-1:08:00]: «lo vamos a habilitar muy pronto». `F:Kt_qjYcZ8Ss` [02:46-05:57]: lista de campañas ya en uso y sin identificadores a mano. Probablemente son fechas distintas; ninguna está fechada.
5. **Integraciones: sitio frente a videos.** El sitio lista Shopify, Dropi, Mastershop, Hoko, Venndelo y Effi (`E-LS:28`) y, en logística, Envía, 99 Envíos, Swayp y Aveonline (`E-LS:30`). Los videos: Aveonline con audio ambiguo sobre el producto (`F:qvmm3JVWFbs` [20:31-25:09]); Tienda Nube y Dropanas no figuran en el sitio (`F:7H6eVHcNO1I`, `F:RoFpP1FtWBk`); 99 Envíos terminada por ellos y en espera de la otra parte (`F:nOaoUeunLTE` [0:27:22-0:28:09]) y Envía «a punto de salir» (`F:Zijw0KKc-AI` [14:18-20:24]); Effi solo con la B3 (`F:a4ya3UbN9-A` [1:50:10-1:50:56]); la logística de última milla se llama «Swayp» en la documentación y «Swipe» o «Sway» en el subtítulo (`F:I1AEP64L69o`); `F:DCVDVzsXXec` nombra además «Hoco». Mastershop, Hoko y Venndelo figuran en el sitio, pero solo Venndelo tiene pasos en video.
6. **Doble integración por producto.** `F:Kt_qjYcZ8Ss` [67:18-71:09]: no se puede, lo están arreglando. `F:rdAIW-WUl5o` [15:49-18:06] («Varias integraciones por producto»): se pueden conectar varias y despachar por la que se quiera. Solo esta fuente sostiene la contradicción: el tramo [1:16:45-1:17:32] de `F:a4ya3UbN9-A` dice que pueden conectarse varias integraciones y mandar un producto por una y otro por otra, lo que es compatible con `F:Kt_qjYcZ8Ss`.
7. **Subida a Dropi: automática o manual.** 2025: «E dropy se sube automáticamente» y a la vez una regla al confirmar (`F:jMzwbzo2lZc` [08:27-10:48]; `E-MI:26`). 2026: el presentador recomienda subir a mano y usar LucidSales como filtro (`F:a1mXRlcLqGo` [00:45-01:31]; `F:a4ya3UbN9-A` [1:16:45-1:21:17]); `F:Kt_qjYcZ8Ss` [08:12-10:28] dice que cada venta cerrada por el bot se manda a Dropi.
8. **API: sitio frente a especificación.** El sitio muestra `POST /api/v1/orders` con `Authorization: Bearer` y webhooks de pedido creado, pago, guía, entrega y devolución (`E-LS:65`, `:72`); la especificación define `POST /api/v1/orders/create`, `Authorization` sin Bearer, 16 rutas y ningún webhook (`S-LS:20`, `S-LS:138`). `cancel` cita un esquema no definido (`S-LS:595`; `E-LS:60`). La clave acepta «de LucidBot o LucidSales» (`S-LS:20`) mientras antes se pedía no suponer clave común.
9. **Guardado.** Autoguardado al salir (`F:N0cxumxNuP4` [12:23-13:02]; `F:rdAIW-WUl5o` [50:52-52:22]) frente a botón de guardar y franja negra (`F:RQg6osrjBCw` [00:00-00:31]; `F:907bYilpmzo` [00:46-01:31]).
10. **Plantillas y dominio de la landing.** Solo cinco plantillas y sin dominio propio (`F:x-yglYD1wGM` [0:20:14-0:30:25]); más de 100 y dominio posible (`F:nOaoUeunLTE` [0:12:48-0:21:58]); más de 150 (`F:rdAIW-WUl5o` [11:17-14:19]); el tutorial de dominio «no está publicado» (`F:Kt_qjYcZ8Ss` [25:48-27:19]) frente a «ya en el tutorial» (`F:toTIz8rp-Is` [100:44-101:29]).
11. **Dónde se configuran agrupar texto y la voz.** «Campos del bot» (`F:5tOVSeR2cXw` [03:50-04:35]) frente a la configuración general de LucidSales (`F:a4ya3UbN9-A` [0:30:55-0:34:42]); `procedimientos/lucidbot.md` (IA-10) lo sitúa en los campos del bot de la plantilla. Sin imagen, no se sabe si son la misma pantalla.
12. **Límite de productos y agentes.** «de manera ilimitada» (`F:a4ya3UbN9-A` [1:28:54-1:30:25]) frente a un tope razonable de unos 60, 300 o 500 según el modelo (`F:Kt_qjYcZ8Ss` [75:41-77:58]). Un agente de ventas y uno de posventa para todos los productos (`F:rdAIW-WUl5o` [50:52-52:22]) frente a un agente por producto en 2025 (según la ficha).
13. **Calificación de leads.** «es beta temporalmente» (`F:ESN2w1yyCrg` [00:46-02:18]) frente a «no está activa» por incompatibilidad con la B2 (`F:a4ya3UbN9-A` [1:42:35-1:46:22]).
14. **Efecto de borrar productos** (`ecosistema/afirmaciones-a-verificar.md`, tema 7: sin respaldo público). Un directo lo explica de forma oral: borrar dejaría pedidos en error y por eso no se permite (`F:rdAIW-WUl5o` [40:53-43:10]). Sin prueba en cuenta; sigue sin fuente escrita.
15. **Historial de clientes de Dropi.** `F:Kt_qjYcZ8Ss` [43:33-45:03], `F:x-yglYD1wGM` y `F:Zijw0KKc-AI` [108:12-109:44] dicen que la función está lista y espera una API de Dropi; sin fecha de entrega.
16. **TikTok.** Un directo lo presenta como canal próximo para todos (`F:a4ya3UbN9-A` [1:49:23-1:50:10]); la documentación lo da como exclusivo de marca blanca (`ecosistema/lucidbot.md:30`). No es específico de LucidSales; se anota porque afecta a la B3.
17. **Relación con LucidBot.** El sitio no menciona a LucidBot y el de LucidBot no menciona a LucidSales (`E-LS:147`); los videos tratan la plantilla B3 como un conjunto. El sitio declara a LucidBot como organización matriz (`E-LS:11`, `:150`), sin respaldo. «Lucid Voice» en la página de LucidSales rotula una llamada de confirmación con IA, que es LucidCalls (`E-LS:144`).
18. **Dudas sin respuesta pública**: formato y firma de eventos salientes (ninguno en la especificación); si la misma clave sirve para LucidBot y LucidSales; límites de uso y de frecuencia; qué pasa con una subida a Dropi que falla; cómo se vincula un cliente de LucidSales con un contacto de LucidBot (`E-LS:80`).
