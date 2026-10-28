# Catálogo del ecosistema LucidBot (productos, funciones y herramientas)

- **Tarea:** T-20261028-21 (ronda R-20261028-10), cliente: comun. **Fecha de consulta:** 2026-10-28.
- **Alcance:** fuentes públicas, sin sesión; ninguna llamada a API, ningún registro, ningún formulario. Se reutiliza lo ya leído en el repositorio (cobertura de ayuda, síntesis, API, tienda, videos, Skool) y se añade una consulta de los sitios del ecosistema. **Nada está comprobado en una cuenta real** salvo lo ya registrado en `../comprobaciones/` (una lectura de identificación de cuenta de LucidBot; no cubre ningún otro producto).
- **LucidBot es lucidbot.co.** No es Lucidchart, Lucidspark ni Lucide.ai.
- Marcas: **[Comercial]** página de venta · **[Documentada]** ayuda, especificación, condiciones o video oficial (con su código) · **[Comprobada]** solo si figura en `../comprobaciones/` · **[Sin confirmar]**.
- Vocabulario de **tipo**: *producto propio* (sitio, cuenta o facturación propios) · *función interna* (dentro del panel de LucidBot) · *herramienta auxiliar* (recurso de apoyo, sin cuenta propia) · *integración de terceros* (producto ajeno al que se conecta).
- **Regla de lectura:** pertenecer a la misma marca o aparecer en el mismo menú **no prueba** que los productos compartan panel, contactos, catálogo, créditos o autenticación. Lo que dice cada fuente sobre eso se anota en la sección 3.

## 1. Productos del ecosistema (los cinco «Nuestras Apps» y LucidBot)

El menú «Nuestras Apps» de `stage.lucidbot.co` (copia con «© 2026») enumera cinco aplicaciones además de LucidBot: LucidVoice, LucidCalls, LucidSales, LucidLunch y Lucid Academy [Comercial, sitio de pruebas: **no confirma disponibilidad**]. El sitio de producción `lucidbot.co` (copia con «© 2025») **no tiene ese menú ni enlaza a esos sitios** [Comercial].

| # | Nombre oficial | URL | Función (según la fuente) | Tipo | Estado | Relación y ficha |
|---|---|---|---|---|---|---|
| 1 | **LucidBot** | https://lucidbot.co · panel https://panel.lucidbot.co | Plataforma de chatbots con IA para ventas, soporte y marketing en WhatsApp, Instagram, Messenger, Facebook y otros [Comercial; Documentada en ayuda] | Producto propio (plataforma central) | **Disponible** [Comercial + Documentada]; una cuenta real se comprobó una vez (`../comprobaciones/2026-10-25-identificar-cuenta.md`) [Comprobada, solo identificar la cuenta] | Es el núcleo: LucidSales, LucidCalls y LucidVoice se **conectan** a un bot de LucidBot por clave o token. Ficha: `lucidbot.md` (otro agente) |
| 2 | **LucidSales** | https://lucidsales.co · panel https://panel.lucidsales.co · API `/b/swagger` (especificación archivada) | Ecommerce y dropshipping: catálogo, pedidos, pasarelas, transportadoras, landings y anuncios con IA, integración con proveedores [Comercial]. El sitio declara a LucidBot como «organización matriz» en sus datos estructurados, lo que **contradice** `lucidsales.md` §1 y §11 (propiedad común sin confirmar): ver sección 8, punto 8 | Producto propio (cuenta y planes propios) | **Disponible** [Comercial]; planes desde 26 USD/mes con 7 días de prueba (consulta 2026-10-28) | Se enlaza con LucidBot pegando el token de acceso de la API del bot (videos oficiales; no hay artículo de ayuda de LucidSales); es la capa de catálogo y pedidos de la plantilla V3. Ficha: `lucidsales.md` (otro agente) |
| 3 | **LucidCalls** | https://lucidcalls.co · panel https://panel.lucidcalls.co | Agentes de voz con IA que hacen y reciben llamadas (confirmar pedidos, recuperar carritos, cobranza) [Comercial; Documentada en su especificación] | Producto propio (cuenta, créditos y API propios) | **Disponible** [Comercial] (lanzamiento anunciado para 2026-04-28 en videos oficiales); alcance por país **[Sin confirmar]** | Su registro pide la clave de API de LucidBot; puede ejecutar un flujo de LucidBot al terminar. Ficha: `lucidcalls.md` |
| 4 | **LucidVoice** | https://lucidvoice.co · panel https://panel.lucidvoice.co | Texto a voz y clonación de voz con IA para audios y para las notas de voz de los bots [Comercial; Documentada en video, términos y especificación] | Producto propio (cuenta, créditos y API propios) | **Disponible** [Comercial]; versión renovada anunciada el 2026-08-26 [Documentada, `82yhOAu6eNQ`] | Se conecta a LucidBot (plantilla instaladora, campos del bot) y a LucidSales (ajustes de integración) mediante token. Ficha: `lucidvoice.md` |
| 5 | **LucidLunch** | https://lucidlunch.co | «Pedidos y reservas para restaurantes» (única descripción, del menú de `stage.lucidbot.co`) [Comercial, sitio de pruebas] | Producto propio **anunciado** | **Sin confirmar** (ver sección 2) | Sin fuente que describa su relación con LucidBot, LucidSales o LucidCalls. No hay ficha propia: no hay contenido que fichar |
| 6 | **Lucid Academy** | https://lucidacademy.co | «Fórmate y certifícate con nosotros» (menú) y descripción del sitio «aprende de una forma distinta» [Comercial] | Producto propio (formación) | **Sitio responde (HTTP 200)**, contenido renderizado por JavaScript **no leído**; oferta y certificación **[Sin confirmar]** públicamente | Independiente de las cuentas de LucidBot según lo observado. Hay un curso con sesiones (cohorte «C2»), cuyo material es restringido: ver `../lucid-academy/README.md` y `../lucid-academy/inventario-c2.md` (solo recuentos) |

## 2. Estado de LucidLunch

Lo comprobado el 2026-10-28, en lectura pública y sin sesión:

1. `stage.lucidbot.co` enlaza a `https://lucidlunch.co` desde el menú «Nuestras Apps» y desde el pie de página, con la descripción «Pedidos y reservas para restaurantes» y una imagen de marca propia [Comercial, sitio de pruebas].
2. **`https://lucidlunch.co` redirige a una página `/lander` cuyos recursos son los de una página de aparcamiento de dominio** (`parking-lander` de un proveedor de dominios): no muestra producto, precios, registro ni documentación. No hay panel ni documentación localizados. Conclusión: **el dominio está registrado, pero no se ve ningún producto publicado** [observación propia de HTML y recursos; no se interpretó nada más].
3. El sitio de producción `lucidbot.co` **no menciona** LucidLunch. Los sitios de LucidVoice, LucidCalls y LucidSales tampoco lo nombran.
4. La búsqueda web de «LucidLunch lucidbot» no devolvió ninguna página del producto (solo resultados sobre otras empresas llamadas «Lucid»).
5. **No hay video, artículo de ayuda ni lección de Skool con LucidLunch en el material público del repositorio** (búsqueda en `../cobertura-*.md`, `../sintesis-*.md`, `../videos/` y `../skool/`). Tampoco se pudo corroborar la mención de LucidLunch que el encargo daba por existente en una fuente restringida (sin detalle). Puede no existir o ser posterior al inventario.
6. Las plantillas de LucidBot para restauración existen (el video `7clMwdZYLpY` muestra a LucidCalls atendiendo pedidos de restaurante; el curso de plantillas habla de «restaurantes» como alternativa a e-commerce): son **plantillas de LucidBot**, no el producto LucidLunch.

**Estado asignado: «Sin confirmar» (anunciado, no verificado).** Una página de pruebas o «stage» **no** confirma disponibilidad comercial. Reabrir si aparecen: sitio con producto en `lucidlunch.co`, una mención en el sitio de producción, o un artículo, video o curso.

## 3. Lo que las fuentes dicen sobre qué comparten los productos

| Afirmación | Dónde aparece | Marca | Contraste |
|---|---|---|---|
| «Cada app resuelve un canal distinto y **todas comparten los mismos contactos, el mismo catálogo y el mismo panel**» | `stage.lucidbot.co/precios/` | [Comercial, sitio de pruebas] | **No es consistente** con la documentación de LucidCalls y LucidVoice: cuentas, paneles, claves y créditos separados; LucidCalls solo guarda la clave de LucidBot y puede ejecutar un flujo suyo (`lucidcalls.md`, `lucidvoice.md`). **Tratar como [Sin confirmar]** |
| Cada producto tiene su propio sitio, panel de ingreso y precio | Sitios de LucidSales, LucidCalls y LucidVoice | [Comercial] | Coincide con las fichas |
| LucidCalls «no va dentro» del plan de LucidSales; se puede integrar | `lucidsales.co` (preguntas frecuentes) | [Comercial] | Coincide |
| LucidSales y LucidBot comparten el token de acceso a la API del bot | Videos oficiales de la plantilla V3 (`../videos/`); no existe artículo de ayuda de LucidSales | [Documentada] (video) | Es una conexión por clave, no un panel único |
| La clave de LucidVoice y la de LucidBot **no** se prueban intercambiables | `../api-voice-2026-10-27.md` | [Documentada] | Otra especificación, otro esquema y otro host |

## 4. Funciones internas de LucidBot (no son productos aparte)

No se repiten aquí: el detalle y las marcas están en `../capacidades.md`, `../sintesis-plataforma-api-crm.md` y `../sintesis-flujos-integraciones-ia.md`. Lista para orientarse:

| Elemento | Tipo | Estado y fuente | Ficha |
|---|---|---|---|
| Constructor de flujos, disparadores, secuencias, difusiones | Función interna | Disponible [Documentada, cobertura 2026-10-25 y 2026-10-27] | `../capacidades.md` |
| Inbox, chat en vivo, etiquetas, campos personalizados, CRM | Función interna | Disponible [Documentada] | `../sintesis-plataforma-api-crm.md` |
| Centro de IA (agentes con prompt, herramientas, disparadores) y respuesta automática con IA | Función interna | Disponible [Documentada]; hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. | `../sintesis-flujos-integraciones-ia.md` |
| Tienda de plantillas y flujos (`panel.lucidbot.co/store`) | Función interna | Localizada: estructura leída; **catálogo no cargado** [Documentada] | `../tienda-y-herramientas.md` |
| Solicitud a API externa, desencadenadores, bloques de integración | Función interna | Disponible [Documentada, parcial] | `../sintesis-plataforma-api-crm.md` |
| API pública de plataforma y de herramientas (Swagger de `panel.lucidbot.co`) | Documentación / especificación | Leída (2026-10-23 y 2026-10-24; cambió sin subir versión) | `../api-swagger.md`, `../swagger-variantes.md` |
| «Funciones y servidores MCP» (Planes de `stage.lucidbot.co`; la maqueta de panel lista nombres como `mcp_shopify` y `mcp_lucidsales`) | Función interna anunciada | **[Sin confirmar]**: texto de venta y maqueta con datos de ejemplo en un sitio de pruebas. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. | — |

## 5. Programas, canales y herramientas auxiliares

| Nombre | URL | Función | Tipo | Estado | Fuente y marca |
|---|---|---|---|---|---|
| **Marca blanca** | https://lucidbot.co/marca-blanca | Programa para revender la plataforma bajo marca, dominio y diseño propios: setup de 599 USD (o 1 999 USD con capacitación), membresía de 599 USD al mes hasta 50 cuentas, 15 USD por cuenta adicional, 100 000 contactos incluidos (consulta 2026-10-28) | Producto propio (programa comercial) sobre la misma plataforma | Disponible [Comercial]; ayuda de la colección «Marca Blanca» (6 artículos) [Documentada] | `../cobertura-2026-10-25.md`; clave maestra WMAK (artículo 10571147, parcialmente revisado) |
| **Programa de afiliados** | https://afiliados.lucidbot.co | Panel de afiliados; el registro de LucidBot de la portada pasa por este dominio | Herramienta auxiliar / producto propio | Localizada: responde HTTP 200, título «Affiliates»; condiciones **no leídas** | [Comercial] |
| **Centro de ayuda** | https://ayuda.lucidbot.co | 196 artículos únicos en colecciones temáticas | Documentación | Leída (Wayback, TLS en vivo fallaba el 2026-10-25/27) | `../cobertura-2026-10-25.md`, `../cobertura-2026-10-27.md` [Documentada] |
| **Comunidad y aula de Skool «Lucid Bot»** | https://www.skool.com/lucidbot | Comunidad (680 publicaciones inventariadas) y 12 cursos (recuento en `../skool/inventario-classroom.md`; entre ellos plantilla de e-commerce, LucidVoice y hotelería) | Herramienta auxiliar (formación y soporte) | Leída con una cuenta autorizada; **contenido restringido** (en Git solo títulos e inventario) | `../skool/` (solo títulos e inventario) |
| **Canal de YouTube** @lucidbotco | https://www.youtube.com/@lucidbotco | Tutoriales, lanzamientos y directos de todos los productos | Herramienta auxiliar | Leída en parte (transcripciones; ver `../videos/inventario.md`) | [Documentada] |
| **herramientas.lucidbot.co** | https://herramientas.lucidbot.co | Dos GPT externos («Generador de prompts» y «Organizador de productos») | Herramienta auxiliar (basada en ChatGPT, de terceros) | Leída; los GPT no se abrieron | `../tienda-y-herramientas.md` (T-07) |
| **Socio de mensajería de Meta** | Directorio de socios de Meta (enlace de la portada) | Reconocimiento como proveedor de mensajería | Reconocimiento externo | Localizada, no abierta | [Comercial] |
| **Aplicación «Lucid Bot» en Shopify** | https://apps.shopify.com/lucid-bot | Envía pedidos de Shopify a LucidBot y activa un flujo; gratuita; publicada el 2024-08-09; 5 reseñas con 2,3 de promedio (consulta 2026-10-28) | Integración (app de un tercero que conecta con LucidBot) | Disponible en la tienda de Shopify [Comercial] | Los permisos que pide **no constan** en la ficha |

## 6. Integraciones de terceros nombradas por las fuentes (no son del ecosistema)

Se conectan a LucidBot o LucidSales; cada una tiene su propio proveedor, cuenta, costos y condiciones. Detalle en las síntesis y la cobertura.

| Grupo | Nombres | Fuente |
|---|---|---|
| Modelos de IA | OpenAI, xAI (Grok), DeepSeek, Claude, Gemini (portada); ElevenLabs y OpenAI como voz | `lucidbot.co`; ayuda 10929000 (ElevenLabs) |
| Tiendas, proveedores y logística | Shopify, Dropi, Effi, MasterShop, Hoko, Venndelo, Aveonline, 99 envíos, Envia.com, Swayp, Tienda Nube | `lucidsales.co`; ayuda; videos y Skool |
| Pagos | Bold, ePayco, ConfiaPago, pago contra entrega, Stripe (en LucidVoice y LucidCalls) | `lucidsales.co`; política de LucidVoice; especificación de LucidCalls |
| Automatización y datos | Make, Zapier, Pabbly, n8n, webhooks, SMTP, Google Sheets, Google Calendar | `lucidbot.co`; síntesis |
| Canales | WhatsApp (API oficial de Meta), Instagram, Messenger, Facebook, Telegram, TikTok, SMS | portada; ayuda (TikTok solo para marca blanca según H-12386452) |
| Sistemas de gestión | LobbyPMS (hoteles), Effi (ERP) | Skool (títulos); `lucidsales.co` |
| Proveedores citados en la especificación de LucidCalls | Retell (agentes), ElevenLabs (voces, prefijo `11labs-`), Stripe | `lucidcalls.md` [Documentada] |

## 7. Fuentes nuevas consultadas el 2026-10-28

| Fuente | Tipo | Resultado |
|---|---|---|
| https://lucidbot.co (portada) | Comercial | Leída; sin menú de apps ni enlaces a otros sitios; «© 2025»; plan base 44 USD/mes hasta 20 000 contactos |
| https://stage.lucidbot.co y `/precios/` | Comercial, sitio de pruebas | Leída; menú «Nuestras Apps» con 5 aplicaciones; «© 2026»; planes provisionales de 29, 79 y 199 USD con prueba de 15 días; afirma contactos, catálogo y panel compartidos |
| https://lucidbot.co/marca-blanca | Comercial | Leída; tarifas de marca blanca |
| https://lucidcalls.co | Comercial | Leída (ver `lucidcalls.md`) |
| https://panel.lucidcalls.co/api/swagger | Especificación | Leída; 24 rutas y 30 operaciones; no se ejecutó ninguna |
| https://lucidvoice.co, `/terminos-de-servicio.html`, `/politica-de-privacidad.html` | Comercial y legal | Leídas (ver `lucidvoice.md`) |
| https://lucidsales.co | Comercial | Leída; planes 26 y 53 USD; llamadas con IA no incluidas |
| https://lucidlunch.co (y `/lander`) | Comercial | Redirige a una página de aparcamiento de dominio: sin producto |
| https://lucidacademy.co | Comercial | Responde 200; aplicación de una sola página sin contenido en el HTML estático; **contenido no leído** |
| https://afiliados.lucidbot.co | Comercial | Responde 200; título «Affiliates»; no se leyó más |
| https://apps.shopify.com/lucid-bot | Comercial (tienda de terceros) | Leída |
| https://lucidbot.co/integraciones/, `/api/`, `/precios/` | Comercial | **404** en producción las tres rutas (`/precios/` también por `curl`); en `stage.lucidbot.co`, `/precios/` sí responde. Las rutas existen en el menú de `stage`, no en producción |
| https://calls.lucidbot.co (enlace de `lucidcalls.co` y `lucidsales.co`) | — | El nombre **no resuelve** |
| https://lucidcalls.co/terminos-de-servicio.html y `/politica-de-privacidad.html` | Legal | **404** (rutas supuestas) |
| Búsquedas web «LucidCalls agentes de llamadas con IA lucidbot» y «LucidLunch lucidbot» | Búsqueda | Sin páginas del producto; solo terceros |

## 8. Contradicciones y dudas del ecosistema

1. **Dos versiones del sitio y de los precios.** Producción: 44 USD/mes hasta 20 000 contactos («© 2025»). `stage`: 29, 79 y 199 USD provisionales con conversaciones por mes («© 2026»). Distinto modelo de cobro (contactos frente a conversaciones). No se sabe si `stage` es un rediseño próximo; **no usar los precios de `stage`**.
2. **Qué comparten los productos** (sección 3): el sitio de pruebas dice que todo es compartido; la documentación de LucidCalls y LucidVoice indica cuentas y claves separadas.
3. **LucidLunch** figura en el menú pero su dominio está aparcado.
4. **Nombres.** «LucidCall» frente a «LucidCalls»; «Lucid Voice» usado por LucidSales para una llamada con IA; los subtítulos deforman todos los nombres («Lucit», «Boys»).
5. **Dominios.** LucidCalls y LucidSales enlazan a `calls.lucidbot.co` (sin resolver) y la API de LucidVoice se anuncia en tres hosts distintos.
6. **Fechas de documentación.** El único artículo de ayuda de Lucid Voice (R2-38) es de 2025-07 y el producto se renovó en 2026-08; no existe artículo de ayuda de LucidCalls, LucidSales (como producto) ni LucidLunch.
7. **Lucid Academy:** no se pudo leer; se desconoce qué es público y qué es de pago.
8. **Propiedad de LucidSales:** los datos estructurados de `lucidsales.co` dicen que LucidBot es la «organización matriz»; `lucidsales.md` §1 y §11 dejan la propiedad corporativa común como [Sin confirmar] (el sitio no trae términos ni razón social y no menciona a LucidBot salvo un enlace de YouTube). Contradicción abierta; no usar la declaración como hecho.
