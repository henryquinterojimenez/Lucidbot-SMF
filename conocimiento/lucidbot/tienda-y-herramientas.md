# Tienda de plantillas y sitio «Herramientas» de LucidBot (parte pública)

- **Fecha de consulta:** 2026-10-24 · **Tarea:** T-20261024-12 · **Cliente:** común
- **Método:** descarga pública (curl/WebFetch) sin sesión. No se inició sesión, no se pulsó «Install», no se enviaron formularios y **no se llamó** al endpoint de datos `php/no_login.php` (POST) que usa la tienda para cargar el catálogo.
- **Prefijo de referencias:** `T-xx`. Relacionado: [R2-38] (Lucid Voice, enlace a la tienda), [R2-63] (plantillas entre cuentas), [S-02] (`/accounts/templates/...`), [S-05] (indicio de marca blanca).
- **Ninguna capacidad comprobada.** Todo lo de abajo es lo que dicen las páginas o el código público que las acompaña.

## 1. Inventario

| ID | Título | URL | Tema | Fecha consulta | Versión / fecha de la fuente | Estado |
|---|---|---|---|---|---|---|
| T-01 | Store | https://panel.lucidbot.co/store/ | Tienda: pestañas «Templates» y «Flows» | 2026-10-24 | sin fecha; `store.js?v=3` | Parcialmente revisada (solo la estructura; el catálogo no se cargó) |
| T-02 | store.js (script de la tienda) | https://panel.lucidbot.co/store/js/store.js?v=3 | Cómo se carga el catálogo | 2026-10-24 | v=3 | Leída |
| T-03 | Ficha de plantilla (ejemplo: instalador de Lucid Voice) | https://panel.lucidbot.co/store/template.php?id=483521 | Ficha de plantilla | 2026-10-24 | `template.js?v=1` | Parcialmente revisada (sin datos de la plantilla) |
| T-04 | template.js (script de la ficha) | https://panel.lucidbot.co/store/js/template.js?v=1 | Campos de una plantilla e instalación | 2026-10-24 | v=1 | Leída |
| T-05 | Enlace «Documentation» de la tienda | https://panel.lucidbot.co/docs | Documentación enlazada desde la tienda | 2026-10-24 | — | Pendiente de acceso (404) |
| T-06 | Copia archivada de la tienda | http://web.archive.org/web/20260324025134/https://panel.lucidbot.co/store/ | Historial | 2026-10-24 | captura 2026-03-24 (solo HTML, CSS y JS; ninguna ficha) | Localizada |
| T-07 | LucidBot: Herramientas para Facilitar tu Vida | https://herramientas.lucidbot.co/ | Página con dos asistentes externos | 2026-10-24 | sin fecha | Leída |
| T-08 | GPT «Generador de Prompts LucidBot» | https://chatgpt.com/g/g-67af9af66dbc8191bd3570781adedda1-generador-prompts | GPT personalizado en ChatGPT | 2026-10-24 | — | Pendiente de acceso (sin sesión solo se ve «ChatGPT») |
| T-09 | GPT «Organizador de productos Lucid Bot» | https://chatgpt.com/g/g-6763310c1d3081919d89c0e8770d7a29-organizador-de-productos-lucid-bot | GPT personalizado en ChatGPT | 2026-10-24 | — | Pendiente de acceso (sin sesión solo se ve «ChatGPT») |

Comprobaciones auxiliares sin fila propia: `herramientas.lucidbot.co/robots.txt` y `/sitemap.xml` dan 404. Wayback no tiene capturas de `herramientas.lucidbot.co` ni de ninguna `store/template.php`. La portada `lucidbot.co` no enlaza a la tienda ni a `herramientas`. La búsqueda web no devolvió fichas indexadas de la tienda. El id 483521 sale del artículo de Lucid Voice [R2-38], leído en la copia de Wayback del 2026-05-13 (el centro de ayuda sigue fallando en TLS el 2026-10-24).

## 2. Resumen por página

### T-01 / T-02: Tienda (`panel.lucidbot.co/store/`)
- La página está en **inglés**. Tiene dos pestañas, **Templates** y **Flows**, y en la barra los enlaces «Documentation», «Log in» y «Get Started Free» (`/en/new-bot.php`).
- El HTML no trae ningún artículo. Las tarjetas se generan con JavaScript a partir de un `POST ../php/no_login.php`, con `op: store, op1: template, op2: get` y `type: 0` (plantillas) o `type: 1` (flujos) [T-02]. Ese POST no se ejecutó, así que **se desconoce el catálogo actual** (nombres, autores, precios). WebFetch tampoco muestra ningún artículo.
- Cada tarjeta muestra imagen, nombre y «By <publisher>», y enlaza a `template.php?id=<id>`. Hay un campo de precio (`p_price`), pero el script lo deja vacío.
- El script decide con `whitelabel.id > 50` si fusiona los flujos dentro de la pestaña de plantillas. Es decir, **el mismo código sirve a varias marcas blancas** [T-02].

### T-03 / T-04: Ficha de plantilla (`template.php?id=…`)
- El HTML trae un texto de relleno fijo: el título «Ecommerce for Restaurant» y una descripción genérica de WhatsApp. **No describe la plantilla 483521**; el script lo sustituye al cargar.
- Según `template.js` [T-04], una plantilla tiene: `id`, `name`, `img`, `publisher`, `descr`, `test_url` (botón «Preview»), `videoid` (video de YouTube incrustado) y `supported_lngs` (idiomas).
- La URL acepta `id` y un parámetro opcional `key`. El botón **Install** lleva a `../en/install-template.php?id=<id>[&key=<key>]`, o a `../s/…` si el dominio contiene `tapthetable`. Si la plantilla no existe, redirige a `/`.
- *(No se comprobó qué hace `install-template.php`: exige sesión y modificaría una cuenta.)*

### T-05: Enlace «Documentation»
- `panel.lucidbot.co/docs` responde 404. Es un enlace roto o de otra marca blanca.

### T-07: `herramientas.lucidbot.co`
- Página estática en español: «Potencia tu Creatividad con LucidBot. Utiliza nuestras herramientas diseñadas para facilitarte la vida y potenciar tu productividad en LucidBot».
- Tiene **dos tarjetas, y ambas abren GPT personalizados de ChatGPT** (dominio externo `chatgpt.com`), no funciones de la plataforma:
  1. **Generador de Prompts LucidBot**: «Crea prompts personalizados de forma rápida y sencilla… generar ideas y respuestas óptimas para interactuar eficazmente con LucidBot» → T-08.
  2. **Estructurador de Productos LucidBot**: «Organiza y estructura tus productos… gestionar y optimizar tu catálogo» → T-09.
- No tiene más páginas, mapa del sitio ni fecha.

### T-08 / T-09: GPT externos
- Sin sesión, ChatGPT solo devuelve el armazón de la aplicación: no se ven el autor, la descripción ni los iniciadores de conversación. **No se conocen sus instrucciones ni qué formato de salida producen.**

## 3. Fuente frente a interpretación

| # | Fuente (lo que dice) | Interpretación (para qué nos serviría en BotOps) |
|---|---|---|
| 1 | La tienda distingue «Templates» y «Flows» y lista elementos con autor [T-01, T-02] | Podría haber plantillas o flujos de referencia para comparar buenas prácticas en las auditorías. Hace falta ver el catálogo (pendiente) |
| 2 | Una plantilla tiene `test_url` (Preview), video e idiomas [T-04] | El «Preview» podría permitir probar un bot de ejemplo sin cuenta, lo que valdría como referencia sintética. Sin comprobar |
| 3 | La instalación se hace con `install-template.php?id=…&key=…` [T-04]. La API tiene `generateSingleUseLink` e `install` con `template_key` [S-02] | Encaja con que `key` sea la clave de una plantilla privada o de un enlace de un solo uso. Refuerza que las plantillas son la vía de **copia o restauración** entre cuentas [R2-63], pero `install` **modifica una cuenta** (nivel 3, bloqueado). Sigue sin saberse si sobrescribe o fusiona (capacidades #14 y #15) |
| 4 | `whitelabel.id > 50` y el dominio `tapthetable` en el código [T-02, T-04]. Tienda en inglés con enlace de documentación roto [T-05] | **Refuerza el indicio de marca blanca** [S-05]: el panel es un producto de base compartido entre marcas. La documentación del proveedor de base podría servir, pero no se debe usar sin verificar que aplica a LucidBot |
| 5 | `herramientas.lucidbot.co` solo enlaza a dos GPT de ChatGPT [T-07] | **No es la «API de herramientas»** de Swagger [S-03, S-04]: el nombre coincide, pero son cosas distintas. Para BotOps sirve sobre todo como **señal de qué estilo de prompt promueve LucidBot**, si algún día se puede leer el GPT |
| 6 | El «Generador de Prompts» promete prompts óptimos para LucidBot [T-07] | Podría servir de referencia al optimizar prompts (frente del `optimizador-prompts-flujos`). **Riesgo**: es un tercero (OpenAI y el autor del GPT). Si se le pegan prompts o catálogos de clientes, salen datos fuera del perímetro. No usar con datos de clientes sin decisión explícita |
| 7 | El «Estructurador de Productos» organiza catálogos [T-07] | Parece pensado para las funciones de ecommerce (`/send/products` y catálogo, [S-02]). Habría que ver qué formato genera para auditar catálogos cargados en los bots. Pendiente |

## 4. Contradicciones y contenido antiguo
- **Coincidencia de nombres:** «herramientas» designa tanto la API utilitaria de Swagger [S-03] como este sitio de GPT externos [T-07]. Hay que citarlas siempre por URL.
- **Idioma:** la tienda está en inglés y el resto de LucidBot en español. El texto de relleno de la ficha («Ecommerce for Restaurant», descripción de WhatsApp) es genérico de la plataforma de base. No debe tomarse como contenido de LucidBot.
- **Enlace roto:** «Documentation» → 404 [T-05].
- **Sin fechas:** ninguna página muestra fecha de actualización. La única captura archivada de la tienda es del 2026-03-24 y no incluye fichas.

## 5. Instrucciones embebidas
No se encontraron instrucciones dirigidas a agentes o modelos en el HTML ni en los scripts revisados. Los prompts internos de los GPT (T-08, T-09) no son visibles.

## 6. Pendientes
1. **Catálogo de la tienda** (nombres, autores, plantillas frente a flujos, precios): requiere ejecutar el JavaScript de la página, es decir, el POST a `php/no_login.php`. No se hizo por la regla de no enviar formularios ni llamar endpoints. Opción: verlo con navegador en modo observación, con autorización del usuario.
2. **Ficha 483521 (Lucid Voice) y otras fichas:** contenido real, `test_url` y video. Mismo bloqueo que el punto 1.
3. **Qué incluye una plantilla instalada** y si `install` sobrescribe o fusiona: solo se puede saber en una cuenta de prueba (nivel 3 para instalar; no en bots reales).
4. **GPT T-08 y T-09:** descripción, autor e iniciadores de conversación. Requiere sesión de ChatGPT (Pendiente de acceso). Antes de usarlos con datos de clientes hace falta una decisión del usuario.
5. **Origen de la marca blanca** (`tapthetable`, `whitelabel.id`): añadir a la investigación abierta de [S-05].
