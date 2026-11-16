# Criterios de selección de productos del ecosistema LucidBot

- **Tarea:** T-20261028-22 (ronda R-20261028-10). **Cliente:** comun. **Fecha:** 2026-10-28. Diseño autorizado por Henry el 2026-10-28.
- **Qué es:** guía para decidir qué producto usar, cuándo combinarlos y cuándo no hace falta ninguno adicional, y qué especialista existente hace cada cosa. **No propone agentes nuevos.**
- **Base:** `matriz-integraciones.md`, las fichas de producto y `catalogo.md` de esta carpeta; `motores/claude/README.md`; `docs/politica-autonomia.md`. LucidBot es lucidbot.co (no Lucidchart, Lucidspark ni Lucide.ai).
- **Marcas:** [Documentada], [Comercial], [Comprobada], [Sin confirmar] (ver la matriz). Cada criterio indica su base. Un criterio que dependa de algo [Sin confirmar] es una **hipótesis de trabajo**, no una recomendación para un cliente.
- **Etapa actual:** nivel 1-2 para todos los clientes. Estos criterios sirven para **diseñar, auditar y proponer**; no autorizan conectar, llamar, generar audio ni publicar.

## 1. Regla de identificación: cliente y producto

**Toda tarea identifica un cliente y un producto.** No basta con el cliente.

1. **Cliente** (ya exigido por AGENTS.md §2.1): un único `cliente` por tarea.
2. **Producto**: uno de `lucidbot`, `lucidsales`, `lucidcalls`, `lucidvoice`, o un sistema externo (`n8n`, `erp`). Una tarea que toque dos productos del mismo cliente **declara ambos de forma explícita** y se descompone en una subtarea por producto, cada una con su alcance.
3. **Separación por empresa y por producto.** Lo siguiente se guarda por separado para cada par cliente-producto y no se reutiliza entre productos ni entre clientes:
   - **Credenciales:** una variable de entorno por producto con el prefijo del cliente (`prefijo_entorno` de `clientes/<id>/politica.json`). Hoy existe `<PREFIJO>LUCIDBOT_TOKEN` (código en `conector_lucidbot.py`). **Nombres propuestos, no creados:** `<PREFIJO>LUCIDSALES_APIKEY`, `<PREFIJO>LUCIDCALLS_APIKEY` (y, si hace falta, `<PREFIJO>LUCIDCALLS_JWT`), `<PREFIJO>LUCIDVOICE_APIKEY`. Nunca una variable compartida entre productos: las claves no se prueban intercambiables (matriz 9.3 y 9.5) y las de LucidBot, LucidSales, LucidCalls y LucidVoice usan esquemas distintos (`X-ACCESS-TOKEN` en LucidBot; `Authorization` sin `Bearer` en la especificación de LucidSales, que dice aceptar también la clave de LucidBot, frente al `Bearer` de su sitio comercial; `x-api-key` o JWT en LucidCalls; `Authorization` sin prefijo en LucidVoice) [Documentada / Comercial]. Que una misma clave sirva en dos productos no se ha comprobado.
   - **Endpoints:** cada producto con su propio servidor y especificación guardada. No se inventan rutas; solo las de la especificación leída. LucidSales **no tiene especificación leída**: hasta leerla, solo diseño. LucidVoice tiene tres servidores anunciados: hasta resolver cuál es el vigente, el conector probado contra transporte simulado lleva el servidor como parámetro, no fijo.
   - **Autorizaciones:** la autorización (ADR 0007) nombra cliente, **producto**, acción y recurso. Una autorización para LucidBot no cubre LucidCalls aunque la clave de LucidBot esté guardada allí.
   - **Datos y salidas:** informes, auditorías, propuestas y versiones del producto A de un cliente no se mezclan con los del producto B sin pasar por la matriz de integraciones, y nunca con los de otro cliente.
   - **Créditos y gasto:** cada producto tiene su saldo. Ninguna tarea asume que un crédito de un producto se usa en otro [Sin confirmar].
4. **Rechazo por ambigüedad:** si falta cliente o producto, se pregunta (acción `preguntar` del router). No se adivina el producto por el contexto cuando hay gasto, envío o llamada de por medio.
5. **Qué no es una identificación válida:** «el ecosistema», «Lucid» o «las apps» sin nombrar producto; ni suponer que la cuenta de LucidBot cubre los demás productos (afirmación de `stage.lucidbot.co`, [Sin confirmar] y contradicha por la documentación).

## 2. Cuándo usar cada producto

Primero se decide **la necesidad**, después el producto. Todo se evalúa con la información de la ficha de cada uno; ninguna capacidad está comprobada en una cuenta real.

| Necesidad del cliente | Producto | Base | Nota |
|---|---|---|---|
| Atender, vender o dar soporte por mensajería (WhatsApp, Instagram, Messenger) con flujos, IA, etiquetas y CRM | **LucidBot** | [Documentada] `lucidbot.md` §1 y §2 | Núcleo. Si basta con esto, no se agrega nada |
| Gestionar catálogo, pedidos, pagos, guías o landings (comercio electrónico, dropshipping) | **LucidSales** | [Comercial] `lucidsales.md` §1 y §2; ficha de comercio en videos de 2025 [Documentada] | Es el sistema del pedido; LucidBot conversa. Sin especificación leída |
| Responder por voz con la voz de la marca en notas de voz (WhatsApp, Instagram…) o producir locuciones | **LucidVoice** | [Documentada] `lucidvoice.md` §1 y §3 | Es un servicio de audio, no de llamadas |
| Llamar por teléfono o recibir llamadas (confirmar pedidos, cobranza, recuperar carritos, encuestas) | **LucidCalls** | [Comercial] `lucidcalls.md` §1; [Documentada] la especificación | Gasto real y comunicación a un tercero por cada llamada. Alcance por país [Sin confirmar] |
| Mover datos entre sistemas, alertas o monitoreo propio de TICDS | **n8n** (entorno de operación de TICDS) | `docs/arquitectura.md`, `docs/monitoreo.md` | Ningún producto tiene conector nativo de n8n documentado |
| Consultar o cruzar el ERP del cliente | Conector de TICDS (solo lectura, consultas con nombre) | `docs/arquitectura.md`, reglas 3 y 7 | Los productos del ecosistema no hablan con SIESA |
| Revender la plataforma bajo marca propia | LucidBot marca blanca | [Comercial] `catalogo.md` §5 | Programa comercial; fuera del alcance de auditoría de un bot |

### Cuándo combinarlos

| Combinación | Cuándo tiene sentido | Cuándo no | Condiciones previas |
|---|---|---|---|
| LucidBot + LucidSales | El cliente vende productos físicos con catálogo, pedidos y logística, y quiere que el bot confirme el pedido | Un cliente de servicios, citas o soporte sin catálogo; o con tienda ya resuelta en Shopify o Dropi sin necesidad de un panel nuevo | Decidir **sistema dueño del pedido** (LucidSales o la tienda) antes de conectar; probar duplicados y recompra (matriz 1; pruebas A6, A7 y S3) |
| LucidBot + LucidVoice | El cliente quiere voz de marca en las respuestas o la voz del bot es parte del diferencial | Cuando una voz sintética de ElevenLabs u OpenAI **ya integrada en LucidBot** cubre la necesidad y evita una cuenta más (artículo 10929000) [Documentada] | Consentimiento escrito de la persona si se clona; plan de respaldo en texto; control del gasto |
| LucidBot + LucidCalls | La llamada resuelve un caso que el mensaje no resuelve (confirmación con alta tasa de no respuesta, cobranza) | Cuando WhatsApp con plantilla aprobada ya resuelve el caso; cuando no hay base legal ni consentimiento para llamar | Consentimiento, horarios, identificación como IA; cuenta y saldo propios; revisar el alcance por país |
| LucidSales + LucidCalls | Confirmar pedidos o recuperar carritos por llamada | Mientras no se defina **quién dispara** la llamada y quién recibe el resultado: sin fuente de integración directa [Sin confirmar] | Una sola fuente de disparo, para no llamar dos veces |
| LucidSales + LucidVoice | El asistente de LucidSales responde con voz de marca | Si el asistente conversacional ya vive en LucidBot (entonces la integración natural es LucidBot + LucidVoice) | Aclarar si el asistente de LucidSales y el bot son la misma cosa |
| LucidCalls + LucidVoice | **No combinar por defecto.** Ninguna fuente dice que LucidCalls use voces o créditos de LucidVoice | Siempre, hasta tener una fuente o una prueba | — |

### Cuándo **no** hace falta ningún producto adicional

1. El cliente solo necesita **atención y ventas por mensajería**: LucidBot basta (CRM nativo con embudos, calendario y reservas, IA, secuencias) [Documentada].
2. El catálogo es **reducido y estable** y no hay logística propia: el catálogo de LucidBot y sus endpoints de pedido pueden bastar; un panel de comercio sería sobrecosto.
3. La tienda y los proveedores **ya existen** (Shopify, Dropi, Effi) y LucidBot los conecta con su propia integración o con la aplicación de Shopify [Comercial] sin añadir LucidSales.
4. El audio no aporta valor medible: una nota de voz de un proveedor ya integrado, o texto, basta.
5. El caso se cubre con **plantilla de WhatsApp o secuencia** dentro de la ventana de mensajería; no hace falta llamar.
6. La necesidad es de **datos o alertas internas de TICDS** (monitoreo, auditoría): se resuelve con LucidBot (lectura) y n8n del entorno de operación, no con un producto nuevo.
7. El beneficio no está medido: antes de añadir un producto de pago por uso (LucidCalls, LucidVoice), se mide la línea base del cliente con `analista-comercial`. Las cifras de eficacia de las páginas de venta (92 % de confirmación, 60 % de recuperación) son afirmaciones sin metodología [Comercial].

## 3. Criterios de decisión (lista de comprobación)

Antes de recomendar un producto para un cliente, se responde:

1. **¿Cuál es el resultado de negocio y cómo se mide?** Sin métrica, no hay recomendación.
2. **¿Qué sistema es dueño del dato?** (matriz, columna «Dueño del dato»). Un dato con dos dueños es un riesgo de duplicado.
3. **¿Qué acción tiene efecto externo o costo?** Enviar un mensaje, llamar, generar audio, subir un pedido o comprar créditos son nivel 3: requieren política, autorización y aprobación humana (`docs/politica-autonomia.md`).
4. **¿Hay respaldo si falla?** Audio sin URL: texto. Llamada sin contestar: mensaje o reintento controlado. Pedido sin subir: cola de revisión.
5. **¿Qué datos personales o sensibles se tratan?** Voz y transcripción (LucidCalls), muestras de voz como datos biométricos (LucidVoice), datos de comprador y financieros (LucidSales), conversaciones y tiempos de asesores (LucidBot). Si no hay política de privacidad leída (LucidCalls y LucidSales no la tienen), la decisión es humana.
6. **¿Qué está [Documentada] y qué [Sin confirmar]?** Una recomendación que descanse en algo [Sin confirmar] se presenta como hipótesis con su prueba propuesta (`escenarios-y-pruebas.md`).
7. **¿Cuál es el costo previsible?** Planes por contactos o mensuales (LucidBot, LucidSales), créditos por segundo (LucidCalls), créditos por carácter y clonación (LucidVoice), más el saldo del proveedor de IA y los cargos de Meta. Cifras [Comercial] vigentes al 2026-10-28; los precios de `stage.lucidbot.co` no se usan.
8. **¿Hay otra vía que ya esté integrada en LucidBot?** (voz de ElevenLabs u OpenAI, Dropi [su artículo «Dropi V2» se retiró el 2026-11-14; queda «Instalar plantillas Dropi»], aplicación de Shopify, Make, Zapier).
9. **¿Las credenciales y autorizaciones están separadas por producto y por empresa?** (sección 1).
10. **¿Qué se revierte y cómo?** Flujos: versiones de LucidBot; el resto: no hay reversión documentada. Una llamada no se deshace.

## 4. Quién hace qué: especialistas existentes

No se crea ningún agente por producto. El producto es un **dato de la tarea** (sección 1), no un especialista. Según `motores/claude/README.md`:

| Trabajo sobre cualquiera de los productos | Especialista existente | Escribe en |
|---|---|---|
| Actualizar o ampliar el conocimiento de un producto (fichas, especificaciones, videos); resolver dudas de capacidad | `investigador-lucidbot` | `conocimiento/lucidbot/` |
| Inspeccionar capacidades en una cuenta (solo lectura, con autorización y política) | skill `/inspeccionar-capacidades` (con `investigador-lucidbot`) | informe del cliente |
| Revisar conversaciones de un bot y, cuando exista exportación sintética o autorizada, llamadas transcritas o pedidos | `auditor-conversacional` | `clientes/<id>/auditorias/` |
| Convertir hallazgos en cambios: prompt del agente de voz de LucidCalls, flujos de LucidBot, guiones de audio | `optimizador-prompts-flujos` | `clientes/<id>/propuestas/` |
| Conectores y workflows de n8n para cualquier producto; webhooks; transporte simulado; pruebas | `integrador-n8n` | `herramientas/`, `pruebas/`, propuestas |
| Segmentos, etiquetas, recompra, vínculo contacto-pedido | `analista-crm-segmentacion` | propuestas, `reglas-comerciales.md` |
| Línea base, embudo, conversión de pedidos y de llamadas, medición de campañas | `analista-comercial` | `clientes/<id>/informes/` |
| Sentimiento y calidad en conversaciones y en llamadas transcritas; alertas a supervisores | `analista-sentimiento-calidad` | `clientes/<id>/informes/` |
| Evaluar una propuesta o un conector antes de aprobarlo | `evaluador-independiente` | `clientes/<id>/evaluaciones/` |
| Instantáneas, paquetes de publicación y reversión | `gestor-versiones` (y skills `/preparar-publicacion` y `/revertir`, solo por persona) | `clientes/<id>/versiones/` |
| Coordinar una tarea de varios pasos o de varios productos | `director` | `tareas/`, `docs/estado.md` |

Mapa por producto (a título de ejemplo, no exhaustivo):

| Producto | Conocimiento | Conector y pruebas | Auditoría y análisis | Propuestas | Publicación |
|---|---|---|---|---|---|
| LucidBot | `investigador-lucidbot` | `integrador-n8n` (conector existente) | `auditor-conversacional`, `analista-sentimiento-calidad` | `optimizador-prompts-flujos` | `gestor-versiones` + persona |
| LucidSales | `investigador-lucidbot` | `integrador-n8n` (conector nuevo, solo tras leer la especificación) | `analista-comercial`, `analista-crm-segmentacion` | `optimizador-prompts-flujos` | `gestor-versiones` + persona |
| LucidCalls | `investigador-lucidbot` | `integrador-n8n` | `auditor-conversacional` (transcripciones), `analista-sentimiento-calidad` | `optimizador-prompts-flujos` (prompt de 8 bloques) | `gestor-versiones` + persona |
| LucidVoice | `investigador-lucidbot` | `integrador-n8n` | `analista-comercial` (costo por audio) | `optimizador-prompts-flujos` (guion, no la voz) | `gestor-versiones` + persona |

Un conector nuevo (LucidSales, LucidCalls, LucidVoice) lo escribe `integrador-n8n` con las mismas reglas que el de LucidBot: pasa por `politica.permitir()` **antes** de la red, nace sin escrituras, usa una clasificación de operaciones de la lista blanca y trae pruebas en `pruebas/` con transporte simulado. **Hueco a resolver por decisión humana:** `politica.py` no tiene una clase de operación de gasto (llamada o audio generado). Se propone clasificar una llamada como `envio_mensaje` y un audio generado o una clonación como `escritura_externa` (ambas de nivel 3) mientras no exista una clase de gasto propia. Es una propuesta; no se aplicó.

## 5. Propuesta para el router (no aplicada)

> **Estado: propuesta.** No se modificó `herramientas/botops/router.py` ni sus pruebas. Cualquier cambio exige decisión de Henry, una tarea aparte y pruebas en `pruebas/test_router.py`.

### Qué hace hoy el router (lectura del código)

`router.py` normaliza el pedido (minúsculas, sin tildes) y lo clasifica por palabras clave en tipos (`TIPOS`), detecta clientes por alias (`detectar_clientes`) y devuelve una `Ruta` (cliente, tipos, skills, agentes, modelo, acción, preguntas, restricciones y `requiere_aprobacion`). **No tiene noción de producto**, y algunos términos de producto ya caen en tipos que no corresponden: «pedidos» y «ventas» activan `comercial`; «flujo» activa `proponer`; «integraci» activa `integracion`.

### Cómo detectar el producto

1. **Campo nuevo `productos` en `Ruta`** (lista de nombres canónicos: `lucidbot`, `lucidsales`, `lucidcalls`, `lucidvoice`, `n8n`, `erp`), con una tabla `PRODUCTOS` análoga a `TIPOS` y la misma normalización.
2. **Nombres explícitos primero** (alta confianza), con variantes y errores conocidos:
   - `lucid ?bot` y `lucidbot`; excluir la forma «lucid bot» que sea parte de «LucidBot Calls API» o del canal de YouTube por contexto (si aparece «calls», prima `lucidcalls`);
   - `lucid ?sales`; los subtítulos «los sales», «luit sales» no se usan como nombre en un pedido;
   - `lucid ?calls?` (cubre `LucidCall`);
   - `lucid ?voice`; **cuidado:** LucidSales usa «Lucid Voice» para una llamada con IA. Si el pedido dice «Lucid Voice» y además `llamada`, `llamar` o `confirmar pedido por teléfono`, **preguntar** cuál se quiere antes de enrutar;
   - `\bn8n\b`; `siesa|erp|effi` hacia `erp`.
3. **Pistas semánticas** (confianza media; solo sugieren, no deciden cuando hay gasto o envío):

   | Pista en el pedido | Producto sugerido |
   |---|---|
   | `audio`, `nota de voz`, `clonar`, `locuci`, `texto a voz`, `tts` | `lucidvoice` |
   | `llamada`, `llamar`, `telefon`, `call center`, `agente de voz` | `lucidcalls` |
   | `catalogo`, `landing`, `guia de envio`, `transportadora`, `dropi`, `dropshipping`, `bundle` | `lucidsales` |
   | `conversacion`, `flujo`, `etiqueta`, `embudo`, `inbox`, `whatsapp`, `plantilla` | `lucidbot` |
   | `webhook`, `workflow`, `n8n` | `n8n` |

   Una pista cuenta solo si **no** hay un nombre explícito distinto en el pedido.
4. **Reglas de resolución:**
   - un solo producto detectado: se fija en `ruta.productos`;
   - dos o más productos: no es un error; se listan y se marca `mostrar_plan = True`; el director descompone en una subtarea por producto y cliente (sección 1);
   - ninguno detectado en un tipo que lo necesita (`inspeccionar`, `integracion`, `probar`, `proponer` sobre un recurso externo, `publicar`, `enviar`): `accion = "preguntar"` con «¿Con qué producto del ecosistema? (lucidbot, lucidsales, lucidcalls, lucidvoice)». Los tipos de conocimiento general (`investigar`, `informe`, `traspaso`) no lo exigen;
   - **ambigüedad por nombre** (p. ej. «Lucid Voice» junto a «llamada»): `preguntar`.
5. **Productos con gasto**: añadir a `_PERMISOS_O_GASTO` (o a una expresión paralela `_GASTO_DE_PRODUCTO`) los verbos `llama(r|da)` hacia un tercero, `genera(r)? (un )?audio`, `clona(r)`, `comprar creditos`, `recarga`, de modo que el pedido pase a `preguntar` con la pregunta ya existente («implica permisos nuevos, conexiones o gasto: ¿lo autorizas…?»). Hoy `_PERMISOS_O_GASTO` ya captura `token`, `credencial`, `comprar` y `conectar con`, pero **no** «llamar» ni «generar audio».
6. **Mapa de operaciones** (para `requiere_aprobacion`): mientras no exista una clase de gasto, `lucidcalls` + «llamar» → `envio_mensaje`; `lucidvoice` + «generar» o «clonar» → `escritura_externa`; ambos se **preparan** (borrador, guion, caso de prueba) y nunca se ejecutan desde el router, como ya hace con `enviar` y `publicar`.
7. **Agentes por producto:** el router **no** debe añadir agentes nuevos; el producto no cambia el especialista, solo se escribe en `ruta.restricciones` el recordatorio «credenciales, endpoints y autorizaciones de <producto>, separados del resto» y se pasa el producto al contrato de la tarea (`docs/contrato-tareas.md`).
8. **Credenciales:** el router no las lee; solo comprueba, con la política del cliente, que la operación del mapa sea permitida (`permitir(politica, operacion)`), como ya hace.
9. **Estado de la política:** `ETAPA_NIVEL_MAXIMO = 2`, así que todo lo que lleve gasto o envío sale `requiere_aprobacion` y queda preparado, nunca ejecutado.

### Pruebas que acompañarían el cambio (en `pruebas/test_router.py`, cuando se apruebe)

- «Prueba el conector de LucidVoice para cliente-demo» → producto `lucidvoice`, `prueba_sintetica`, sin gasto.
- «Genera un audio con la voz clonada» → `preguntar` por gasto y consentimiento; `requiere_aprobacion`.
- «Llama a los clientes con pedidos pendientes» → no ejecuta; `requiere_aprobacion` y restricción de datos reales.
- «Documenta cómo LucidBot y LucidCalls comparten campos» → dos productos, `mostrar_plan`.
- «Lucid Voice llama para confirmar el pedido» → `preguntar` (ambigüedad de nombre).
- «Audita el catálogo de LucidSales» sin cliente → `preguntar` por cliente.
- Un pedido con dos clientes sigue devolviendo `preguntar` (comportamiento actual sin cambios).
- Ningún cambio de nivel ni de permisos por texto del pedido.

### Riesgos y límites de la propuesta

- La clasificación por palabras clave es determinista pero frágil: «flujo» y «pedido» son ambiguos entre productos. Por eso las pistas **sugieren** y no deciden donde hay gasto.
- Los subtítulos y los nombres con errores (`Lucit Col`, `lucid boys`) vienen de transcripciones de video; no deben usarse como entradas del router.
- Los nombres de variables de entorno de la sección 1 son propuestos; no existen en el código.
- El router no valida que el producto esté contratado por el cliente: eso lo determinaría un campo de producto en el perfil del cliente (por decidir; no existe hoy).
