# Ejercicio practico para crear vendedores uni-producto 2025 03 13

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=enudtAyao6I |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-19 · 2:17:59 |
| Tarea | T-20261027-11 (ronda R-20261027-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 6867 segmentos del subtítulo crudo, fusionados en 180 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Clase en vivo con preguntas del público. El texto empieza a mitad de una explicación ya en curso («para traer datos de un Google sheets», cita parcial, en 00:00) y termina en 137:49 con la despedida; los primeros minutos de la clase no están en la grabación. Subtítulos automáticos con muchos errores: la plataforma sale como «lucit», «lubot», «lucid Bot», «luit» o «Lucy Bot»; «prom» = prompt; «lit», «lad», «elit» = lead; «peline», «pilan», «pine» = pipeline; «dropy»/«dropi» = Dropi. El título dice 2025-03-13 y la publicación es del 2025-03-19. Las marcas de tiempo son las de los bloques fusionados (cada ~45 s), por lo que son **aproximadas**. Se oyen nombres de pila de asistentes y del presentador, un nombre de cliente de ejemplo y unos dígitos de teléfono dictados en vivo (108:00): no se reproducen. Casi todo es demostración en pantalla («aquí», «acá», «esto»). Contenido de marzo de 2025 |

## Qué explica (según el audio)

Resumen del hilo: una clase en vivo larga con tres ejercicios principales (lógica del flujo principal, convertir el asistente multiproducto en vendedores de un solo producto y un sistema de calificación de leads con el CRM), entre bloques de preguntas del público.

### Final de un ejercicio anterior (la grabación empieza aquí)
- **[00:00-03:50] Datos de pedido desde Google Sheets.** Para quien no usa Dropi ni plataformas similares: una acción de Google Sheets «obtener fila» de la hoja de pedidos, filtrando por el ID del pedido que genera la plantilla e-commerce versión 2 (el audio aclara que se usa «ID pedido» y no el ID de pedido de Dropi), y guardar en campos la transportadora y el número de guía (paráfrasis).
- **[03:50-06:06] Espera y condición.** Disparar el proceso al poner la etiqueta de orden realizada, esperar 24 horas para que alguien llene la hoja y, con una condición, seguir solo si el campo de transportadora «contiene algún valor» (cita parcial).
- **[06:06-08:30] Plantilla de WhatsApp.** En lugar del flujo de estados de pedido, enviar una plantilla de WhatsApp de «guía generada» con variables (asesor, tienda, productos ordenados, transportadora, número de guía). Dice que los casos muy particulares se dejan para las horas de implementación.

### Preguntas del público (primer bloque)
- **[09:17-12:25] Agente inmobiliario.** Describe un montaje anterior con agentes de ventas, arrendamientos y remodelaciones que leían un Excel actualizado una vez al día, hacían preguntas (zona, presupuesto, habitaciones) y ofrecían agendar con un asesor (menciona Calendly). Afirma que con mucho texto en el prompt (habla de 50-60 páginas) el bot «tiende a a divagar» (cita parcial) y que por eso usaron unas 200 propiedades por bot, un bot por ciudad.
- **[12:25-15:29] APIs de entrada y salida.** Dice que se puede integrar con cualquier sistema que tenga API, que hay «Api de entrada» (cita parcial) y de salida, y que en vez de cargar todo el inventario se puede consultar un servicio web con unos pocos datos y guardar la respuesta en un campo que se inserta en el prompt. Reconoce que ese caso concreto «nunca se ha hecho» (cita parcial).
- **[15:29-17:47] Llamadas.** La plataforma no hace llamadas; propone enviar por solicitud de API externa un resumen de la conversación a otra plataforma que sí llame. Lo considera muy costoso (interpretación: menciona «el laps», probablemente ElevenLabs).
- **[17:47-23:12] Asistente de postventa copiado que no se activa.** Un asistente copió solo la condición y el flujo de postventa a su flujo propio. Respuesta: revisar que la etiqueta de compra realizada sea la misma; mezclar partes de plantillas distintas suele fallar porque cada una tiene su propia estructura (paráfrasis).
- **[23:12-24:43] GIF.** Dice que «WhatsApp appi no permite enviar gif» (cita parcial, precedida de «ni siquiera creo que») y menciona como alternativa subirlo a un servidor de imágenes que no nombra con claridad.
- **[24:43-29:16] Envíos masivos.** Las condiciones de bloqueo son iguales en cualquier plataforma. Sin bloqueos «siempre y cuando le estés enviando a personas que conoces» (cita parcial); recomienda un botón para suscribirse o darse de baja. Afirma que un bot de respuestas con la plantilla e-commerce versión 2 se monta «en cuestión de dos horas» (cita parcial).
- **[29:16-33:50] Renombrar los productos de la plantilla («producto 01», cita parcial).** Cambiar el nombre de los productos de los campos de la plantilla «sí te afecta» (cita parcial) si no se cambia en todas las partes (por ejemplo, el texto de los disparadores); remite al video de crear un producto nuevo. Ante 38 productos con un disparador por producto y por foto, aconseja no meter tantos disparadores, aunque cree que 38 aguanta.
- **[33:50-36:08] Otros.** No habla de la tecnología interna de la plataforma. Las horas de implementación se hacen en vivo. Las clases se suben a una lista de reproducción después de editarlas para quitar teléfonos y nombres.

### Lógica de los flujos
- **[36:54-39:55] Flujo por defecto.** En Ajustes hay un flujo por defecto por el que entran todos los contactos, de cualquier canal; dice que entender esto equivale a entender «un 30% de la herramienta» (cita parcial). Las «respuestas automatizadas» con un prompt deben quedar apagadas: «importante dejar esto apagado porque si no no está entrando nadie a los flujos».
- **[39:55-43:44] Flujo principal de e-commerce versión 2.** Condiciones en orden: etiqueta de compra realizada (en un momento dice que va al «asistente de ventas» y en otros, al de postventa); último mensaje que contiene «me gustaría confirmar mi pedido» (en pruebas, para pedidos que no se cerraron); etiqueta de mensaje inicial enviado (o iniciado desde Shopify), que va al asistente de ventas; y, si nada se cumple, el camino de contacto nuevo. Regla central: «siempre que termine un flujo vuelve al inicio el flujo principal es el que domina y maneja la estructura».
- **[43:44-46:00] Enrutamiento por etiquetas.** Ejemplo inmobiliario: un asistente pregunta qué servicio necesita y un disparador pone la etiqueta (por ejemplo, arrendamientos) y traslada; desde ahí la condición del flujo principal lo deja con ese asistente. Un flujo «otra compra» quita la etiqueta de compra realizada y devuelve al asesor de ventas.

### Ejemplo avanzado: muchos asistentes por marca
- **[46:00-51:22] Reparación de celulares.** Para miles de referencias, un asistente por marca: un disparador en un flujo de «traslados» quita las etiquetas de otras marcas, pone la nueva y activa ese asistente. Un campo del bot con el prompt común de vendedores y otro con políticas y preguntas frecuentes permiten cambiar todos a la vez. Un flujo activado con una palabra clave actualiza el inventario desde hojas de Excel a campos del bot por marca. Dice que el bot recuerda lo ofrecido al cambiar de asistente porque «el Bot tiene memoria» (cita parcial). Al cargar todas las referencias en un solo bot, este daba referencias y precios que no existían.
- **[51:22-55:55] Reservas y PMS.** Con mucha disponibilidad y precios variables, en lugar de cargarlo todo en el bot hay que preguntar fechas y personas, consultar un PMS por API y dar al bot solo la respuesta resumida. Menciona entre 8 y 12 segundos como tiempo de respuesta disponible.
- **[55:55-59:00] Solicitud de API externa.** Describe la acción (URL, cabecera, cuerpo JSON y «mapeo de la respuestas» (cita parcial)) y la opción de pasar el JSON de respuesta a OpenAI o guardarlo en campos personalizados o del bot. Muestra el campo del bot de una marca con su lista de precios.
- **[59:00-60:31] Recomendación.** Pide ver completo el curso de flujos (etiquetas, campos del bot y del usuario, condiciones).

### Ejercicio: vendedor de un solo producto
- **[60:31-62:03] Duplicar y renombrar.** Duplicar el asistente de ventas de e-commerce versión 2 y renombrarlo («asistente de ventas de producto uno»).
- **[61:17-64:19] Cuándo conviene.** Para quien quiere un prompt con reglas de venta, trato y objeciones propias de un producto. Límite: «el problema de tener vendedores unproducto es que no pueden vender dos cosas al mismo tiempo». Se pueden agrupar productos parecidos en un asistente (ropa en uno, tecnología en otro).
- **[64:19-71:56] Qué cambiar.** Borrar en el asistente duplicado las opciones, la información y los disparadores de los demás productos; poner el producto en el prompt o en un campo personalizado; ajustar preguntas frecuentes, flujo conversacional (su ejemplo de jeans: primero talla, luego color) y objeciones. Insiste en no modificar los bots si el producto no lo necesita.
- **[71:56-77:13] Etiqueta y condición.** En el mensaje inicial de cada producto, añadir una etiqueta (ejemplo: relojes). En el flujo principal, después de la condición de compra realizada (postventa), una condición por etiqueta con «iniciar otro flujo» hacia el asistente correspondiente. Advierte que con un asistente de postventa común hay que devolver la recompra al vendedor del producto anterior. El asistente duplicado conserva sus funciones (cerrar la venta, subir a Dropi). Admite que no lo hizo «al 100%» (cita parcial) para no dañar sus flujos. Resumen: «simplemente es duplicar vendedores eh poner etiquetas a la hora de mandar los mensajes iniciales» (cita parcial).
- **[77:13-78:45] Horas de implementación.** Se pueden contratar por horas para flujos; «los temas de Api no están incluidos en ese valor» (cita parcial). El precio dicho sale deformado en el subtítulo.

### CRM de pedidos en oficina (repaso de una clase anterior)
- **[78:45-83:20]** Muestra un pipeline del CRM al que entran solos los pedidos con más de 48 horas en la oficina de la transportadora, con etapas para gestión humana por llamada (no contestó, no contestó 2, pasar a recoger, ya reclamó, cancelado o devolución). Dice que la clase anterior se subiría y se podría replicar.

### Ejercicio: calificación de leads con IA y pipeline
- **[83:20-87:17] Pipeline.** En la cuenta de una empresa (no se reproduce el nombre), crea un pipeline de calificación de leads («calificación de elits», cita parcial) con etapas como tibio, caliente, no contestó, aplazado, compró y perdido; descarta los fríos.
- **[87:17-93:30] Flujo y prompt.** Flujo de calificación de leads: condición «no tiene la etiqueta compra realizada», luego acción de OpenAI con el modelo «cuatro mini» por ser el más económico (paráfrasis). Reglas del prompt: frío (sin datos de compra), tibio (preguntas sobre el producto sin datos de envío), caliente (envió algún dato de envío), vendido (todos los datos), más las objeciones dichas. Reconoce que el prompt «hay que mejorarle mucho» (cita parcial).
- **[93:30-95:45] Historial como entrada.** En lugar del último mensaje, usa como entrada el campo «chat history details» (toda la conversación) y remite al centro de ayuda, sección de campos del sistema. Guarda la respuesta en un campo personalizado nuevo («información del lit», cita parcial; es decir, información del lead).
- **[95:45-98:47] Condiciones.** Si el campo contiene «tibio», «caliente» o «vendido», ramas distintas (frío: nada). Con «vendido» envía el flujo de confirmación de pedido de e-commerce versión 2, para recuperar ventas que el bot no cerró porque el cliente respondió con un emoticono o «gracias».
- **[98:47-103:27] Agregar al pipeline.** Acción de añadir el contacto al pipeline: nombre del ticket = nombre del usuario, descripción = el campo de información del lead, un administrador asignado (sugiere un usuario vendedor con permiso solo al pipeline), prioridad media, estado abierto. Se equivoca de pipeline y lo corrige.
- **[104:58-109:32] Prueba unitaria antes de masiva.** «siempre que hagan algo no ejecuten masivamente las cosas» (cita parcial): prueba con un contacto que no se había cerrado; se marcó y apareció en la etapa «compró».
- **[109:32-113:26] Ejecución masiva.** Con un mensaje masivo envía el flujo a contactos creados hace menos de 1.500 minutos y sin la etiqueta de compra realizada (494 contactos). Resultado leído en vivo: 104 tibios, 2 calientes y 3 vendidos, «aunque habría que revisar» (cita parcial).
- **[113:26-115:03] Revisión de un caso.** Una conversación calificada como caliente tenía una respuesta ambigua del cliente; sirve para que un vendedor llame a quien casi compró.
- **[120:21-121:06] Disparador por tiempo.** En Herramientas crea un desencadenador basado en fecha y hora: 12 horas después de la fecha del mensaje inicial se activa el flujo de calificación, como los mensajes de inactividad (paráfrasis).
- **[121:51-122:37] Fallo detectado.** «la persona me está calificando todos como tibios»: hay que mejorar las reglas del prompt para que los que solo mostraron interés queden en frío.

### Avisos de la plataforma dichos en la clase
- **[105:43-107:13] WhatsApp Business a API.** Ante una caída de unos 20 minutos por actualizaciones de WhatsApp API, recomienda a quien empieza no usar todavía la nueva opción de migrar un número de WhatsApp Business a la API (sin eliminar el número), porque genera errores y no permite enviar plantillas; anuncia que permitirá usar a la vez la aplicación del celular y la API, «está en pruebas» (cita parcial).
- **[107:13-108:44] Ventas en Facebook.** Dice que ya pueden enviar a Meta quién compró y agregar o quitar personas de públicos, y que la métrica de venta para WhatsApp API «ya lo están haciendo» (cita parcial).
- **[115:03-120:21] «Cancelar» mal entendido.** El asistente de postventa confunde «cuánto tengo que Cancelar» (pagar) con cancelar el pedido; el flujo de cancelar pedido «activa el disparador Cancelar pedido sin decirle nada al cliente» (cita parcial). Recomienda quitarlo o trasladar a un humano; dice «No no tengo una solución en estos momentos» (cita parcial) y que lo están arreglando para los nuevos.

### Preguntas del público (cierre)
- **[123:22-124:54] Fallos recientes.** Mensajes de inactividad enviados de una vez: «fue una falla de nuestra herramienta» (cita parcial), ya resuelta. Mensajes no enviados en una franja horaria corta (hacia las 8:20-8:40, según el audio) desde hacía unos días: recomienda filtrar esos contactos y enviarles el flujo inicial a mano.
- **[124:54-126:27] Plantillas de marketing no entregadas.** Atribuye la mayoría a usuarios que bloquearon ese tipo de mensajes en WhatsApp; menciona el registro de errores.
- **[126:27-127:12] Fotos.** Deben ser JPG o PNG («webp No fun», cita parcial) y livianas; el error «falta el parámetro requerido» lo atribuye al problema del momento.
- **[127:12-129:29] Cambiar el número de WhatsApp.** Desconectar el WhatsApp en canales y conectar el nuevo número; dice que no cambian flujos ni conversaciones; en Meta se quita el número anterior.
- **[129:29-134:50] Comunidad y pedidos.** Pide seguir las redes y la comunidad de Facebook; planea un foro de ayuda (mencionan Reddit). Dropi no tiene API para traer el inventario, «Entonces no se puede» (cita parcial). Publicar estados de WhatsApp o crear grupos no es posible por políticas de WhatsApp. Menciona un desarrollo futuro que el subtítulo escribe «obsel» (interpretación dudosa).
- **[134:50-137:49] Descuento aplicado dos veces.** Si en algún texto (por ejemplo, un mensaje de inactividad) dice que hay un descuento, el bot puede aplicarlo sobre el precio ya rebajado; se arregla con reglas en el prompt («eso se arregla con reglas», cita parcial).

## Pendiente de revisión visual
- Ubicación del flujo por defecto en Ajustes y del interruptor de respuestas automatizadas.
- El flujo principal de e-commerce versión 2: orden real de las condiciones, nombres exactos de las etiquetas (compra realizada, mensaje inicial enviado, iniciado desde Shopify) y destino de cada rama.
- Opciones de duplicar y renombrar el asistente; secciones del prompt (objetivo del asesor, reglas, objeciones, flujo conversacional, preguntas frecuentes).
- Acción de Google Sheets «obtener fila» y sus filtros; acción de solicitud de API externa (cabecera, cuerpo, mapeo).
- Pipelines del CRM: creación de etapas, acción de agregar contacto al pipeline (ticket, valor, descripción, administradores, prioridad, estado) y permisos de un usuario limitado al pipeline.
- Desencadenador «basado en fecha y hora» en Herramientas y la fecha de mensaje inicial como referencia.
- Mensaje masivo con filtros de fecha de creación y etiqueta, y el resumen de resultados.
- Todo lo que el presentador señala con «aquí» o «acá».

## Relación con la documentación
- **R1-11, 9800935 «Campos del sistema de Lucid Bot» (Leída, `sintesis-plataforma-api-crm.md`)**: documenta `chat_history_details` (últimos mensajes con quién los envió) y lo sugiere para análisis del bot. Coincide con el campo usado como entrada de la calificación [93:30]; la síntesis registra 50 mensajes para `chat_history` y 200 para la variante `_large`, dato que el audio no da.
- **9816548 (Leída, `cobertura-2026-10-25.md`, hallazgo 6)**: pide desactivar las «respuestas automatizadas» para que mande el flujo por defecto. Coincide con el audio [38:25-39:10]. Es distinto del artículo 9524095 «Respuestas automatizadas» (frase que activa un flujo).
- **R1-14, 8901240 «Disparadores y Acciones» (Leída según `cobertura-2026-10-27.md` §3.6)**: enumera 23 disparadores (etiquetas, secuencias, campos, comercio, correo, chat en vivo…) y no incluye uno «basado en fecha y hora»; el audio sí lo usa [120:21]. Diferencia sin resolver (el artículo es de 2024 y orientado a Messenger).
- **R1-04, 9882328 «Cómo usar Solicitudes Externas / Contenido Dinámico» (Parcialmente revisada)**: la asignación de respuestas guarda campos del JSON en campos personalizados. Coincide en lo general con el audio [55:55-59:00].
- **R1-05/R2-62, 10847173 «Dominando el CRM de LucidBot al 100%» (Parcialmente revisada; el contenido es video)**: pipelines y oportunidades ligados a flujos. Este video aporta, solo por audio, la acción de agregar un contacto al pipeline desde un flujo.
- **R2-13, 9523610 «Cómo duplicar flujos» (Leída, `sintesis-flujos-integraciones-ia.md`)**: «Duplicar» crea una copia que conviene renombrar. El audio duplica y renombra un asistente, no un flujo; no se sabe si es la misma opción.
- **H-9811152 (Leída)** y hallazgo 10 de `cobertura-2026-10-25.md`: plantillas de tienda con etiquetas de producto y subida automática de pedidos; relacionado con el flujo principal de e-commerce versión 2, sin contraste directo.
- Vendedores de un solo producto, calificación de leads y el flujo de cancelar pedido: **No contrastado**; no se encontró artículo con ese tema en las coberturas ni en las síntesis.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Comprobar que las «respuestas automatizadas» con prompt global están apagadas cuando el bot usa flujos [39:10].
- Revisar el orden de condiciones del flujo principal y que cada etiqueta usada en condiciones sea exactamente la que ponen los flujos (compra realizada, mensaje inicial, etiquetas por producto); una diferencia deja contactos en el asistente equivocado [19:20-22:25, 39:55].
- Si hay vendedores por producto, comprobar que cada mensaje inicial pone su etiqueta y que la recompra desde postventa vuelve al vendedor correcto [71:56-74:58].
- Buscar el flujo de cancelar pedido en asistentes de postventa: según el audio, confunde pagar con cancelar y actúa sin avisar al cliente [115:48].
- Revisar prompts con descuentos escritos: riesgo de descuento aplicado dos veces [135:36].
- Usar `chat_history_details` para calificar conversaciones y detectar ventas no cerradas (cliente que confirma con un emoticono o «gracias») [93:30, 98:01]; validar antes con un contacto y no en masa [104:58].
- Revisar si la calificación automática clasifica casi todo en una sola categoría (sesgo del prompt) [121:51].
- Revisar bots con mucha información cargada en el prompt (inventarios grandes): riesgo de precios o referencias inventadas [11:38, 50:36].
- Comprobar formatos de imagen (JPG o PNG, no WebP) y el registro de errores ante plantillas no entregadas [124:54-126:27].
- Nada de esto está comprobado en una cuenta real.
