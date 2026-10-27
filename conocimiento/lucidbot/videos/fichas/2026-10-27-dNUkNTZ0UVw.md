# Sesión de Dudas y Sistema de Bundless 2025 03 20

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=dNUkNTZ0UVw |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-26 · 1:33:59 |
| Tarea | T-20261027-18 (ronda R-20261027-03) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 4643 segmentos del subtítulo crudo, fusionados en 123 bloques de unos 45 s; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con muchos errores: la plataforma sale como «Lucit», «Lucitbot», «luitbot» o «Lucirbot»; OpenAI como «opene» u «openi»; ElevenLabs como «e Laps» o «elevaps»; *upsell* como «Opsel», «apel», «Axel», «apsel» u «obsel»; *bundle* como «bóndol» o «bondol». Clase en vivo con preguntas del público: se oyen nombres de pila del ponente y de asistentes (no se reproducen). Casi todo es demostración en pantalla («aquí», «acá», «esto»). Las marcas de tiempo son las de los bloques fusionados, por eso son **aproximadas**. Las cifras de precios del ejemplo no cuadran entre sí en el subtítulo (19000, 99,900, 1900, 89800). El audio no nombra ninguna tienda o plataforma de comercio (ni Dropi ni MasterShop); habla de un bot o sistema «e-commerce versión 2». Contenido de marzo de 2025 |

## Qué explica (según el audio)

Resumen del hilo: dos sistemas construidos en vivo sobre el bot «e-commerce versión 2»: (1) un *upsell* o *bundle* que se ofrece después de cerrar la venta y antes de confirmar el pedido; (2) un sistema que acumula varios mensajes seguidos del cliente para responderlos en una sola respuesta. Entre ambos, preguntas del público y un anuncio de un curso desde cero.

### Introducción y resumen del sistema de upsell
- **[00:00-00:45] Grabaciones.** Las clases en YouTube se editan antes de publicarse para quitar números de teléfono y datos de personas; mientras tanto las comparte sin editar en un Drive (paráfrasis). Lo repite en [55:51].
- **[00:45-03:47] Qué se cambió.** Se modificó el flujo de confirmación de pedido (en automatizaciones), se creó un flujo nuevo «asistentes de promociones» y una condición para que el pedido no se suba dos veces (paráfrasis). Además hay que añadir la etiqueta del producto en el mensaje inicial, para saber qué *upsell* corresponde a cada producto. Si el cliente no responde a la oferta en 5 minutos, el bot cierra la venta como si hubiera confirmado (paráfrasis).

### Construcción del asistente de promociones
- **[03:47-04:32] Paso 1: etiqueta de producto.** En el mensaje inicial del producto se añade la acción «añadir etiqueta» con el nombre del producto (escribir y pulsar Enter la crea). Así las personas con esa etiqueta reciben, al final, el *bundle* de ese producto (paráfrasis).
- **[04:32-06:07] Paso 2: flujo nuevo.** En automatizaciones se crea el «asistente de promociones», que arranca con una condición por etiqueta de producto; con dos productos (en el ejemplo, un short y unas camisetas) hay una rama y un *upsell* distintos para cada uno.
- **[06:07-08:25] Imagen, espera y OpenAI.** En cada rama: un mensaje con la imagen del producto comprado más el del *upsell*, una espera de 1 a 2 segundos «para que no se note como tan inmediato» (cita parcial) y una acción OpenAI. En el prompt pega un «flujo conversacional»; **quita el último mensaje del usuario como entrada** y pone en su lugar una pregunta fija (paráfrasis: como si el cliente preguntara si hay promociones), para que la IA redacte la oferta y quede en su contexto.
- **[08:25-10:40] Reglas del prompt.** Si el usuario acepta, se reenvía el resumen del pedido con el nuevo producto y el total. Si no acepta, se activa el disparador de confirmar datos «sin notificar al usuario sobre esta activación». La respuesta se guarda en el campo «respuesta» y, si hay éxito, se envía en un mensaje (paráfrasis).
- **[10:40-12:59] Espera de 5 minutos y control de duplicados.** Después de la oferta se espera 5 o 10 minutos (lo decide cada uno). Luego, una condición: si el contacto **no** tiene la etiqueta «compra realizada», se activa el flujo de confirmación de pedido; si ya la tiene, no se hace nada. Así el pedido no se cierra dos veces (paráfrasis).
- **[12:59-14:31] Otro producto y precio del upsell.** Para otro producto se copia y pega la rama (Ctrl+C, Ctrl+V) y se cambian la foto y el texto. Recomienda un *upsell* barato, «que no valga más de 25.000 para que la gente realmente lo compre» (cita parcial), con el objetivo de cubrir el flete.
- **[14:31-15:16] Varios productos.** Con cinco productos, cinco etiquetas y cinco ramas.

### Preguntas: asistente frente a flujo
- **[15:16-17:33]** Un asistente pregunta si cada acción necesita un asistente. Respuesta: hacer cosas es un flujo, atender a una persona es un asistente. El «e-commerce versión 2» tiene asistente de ventas y de posventa; una inmobiliaria podría tener uno de arrendamientos, otro de ventas y otro de inquilinos. El de promociones **no se queda** hablando con el cliente; se usa IA para que el bot sepa qué ofreció: si la IA no escribe el mensaje, el bot queda «perdido» cuando el cliente responde (paráfrasis).
- **[17:33-19:03] Resumen del recorrido.** El asistente de ventas cierra la venta y pide confirmar los datos; antes de activar la confirmación del pedido se pasa por el asistente de promociones: si dice sí se añade el producto y se reconfirma; si dice no se confirma sin el *upsell*; si no responde, se cierra a los 5 minutos (paráfrasis).

### Cambios en el flujo de confirmación de pedidos
- **[19:03-21:21] Etiqueta «promoción».** Crea la etiqueta en campos personalizados > etiquetas (ruta según el audio) (dice que hay varias maneras). Se añade al entrar al asistente de promociones.
- **[21:21-24:22] Por qué.** La promoción se debe enviar una sola vez; sin esa etiqueta, el flujo de confirmación volvería a mandar la promoción una y otra vez (paráfrasis). La condición del flujo de confirmación: si la etiqueta **no** es «promoción», enviar al asistente de promociones; si la etiqueta es «compra realizada», no hacer nada; en otro caso sigue por la rama de abajo y confirma.
- **[24:22-27:26] «Todas» o «cualquiera» y orden de las reglas.** «Todas» exige cumplir todas las condiciones de una regla; «cualquiera», al menos una (ejemplo con etiqueta y origen Facebook Ads). Si se cumplen dos reglas, gana la de arriba: «siempre se va a activar el el que primero se cumpla en estas reglas» (cita parcial). Recomienda probar: «Entonces siempre testear eso muy bien.» Dice que a veces una opción funciona y la otra no (paráfrasis).
- **[27:26-28:11] Paso inicial.** La condición debe quedar como paso inicial del flujo.

### Regla nueva en el asistente de ventas
- **[28:11-30:29]** Añade la regla 25 al prompt del asistente de ventas: si el cliente responde que no a la pregunta del *upsell*, el bot activa el disparador de confirmar datos «sin notificar al usuario sobre esta activación». Sin ella, el bot volvía a pedir la confirmación de la venta después del no (paráfrasis); dice que era un problema que tenían.

### Preguntas y resultados del upsell
- **[30:29-32:46] Cliente que cambia de opinión.** Si el cliente acepta el *upsell* después del cierre, lo ve complejo (orden, guía ya generadas); sugiere transferir a un humano para cancelar y volver a subir el pedido a mano. Por eso se puede dar 10 minutos en vez de 5 (paráfrasis).
- **[32:46-34:17] Resultado declarado.** Dice que se montó el día anterior y que «ya se está vendiendo el 40% con ese apsel» (cita parcial), con unos 15.000 a 17.000 pesos de utilidad extra; lo hicieron en unos 20 minutos. Es una afirmación del ponente, sin datos que la respalden en el audio. Lo clave: el mensaje y la imagen, un producto relacionado y de bajo costo.
- **[34:17-35:03]** Recuerda poner el paso inicial; él no lo pone porque está en pruebas.

### Prueba del upsell en WebChat
- **[35:03-36:36] Condición de prueba.** Para no afectar el bot en producción, añade una condición: «si el canal es web chat, pues si activa esto» (cita parcial); si no, sigue el camino normal.
- **[36:36-38:59] Canal de prueba.** Busca en Herramientas > simulador de bots, pero dice «no tiene el canal chatbot web» (cita parcial); crea un WebChat de pruebas con el flujo principal como mensaje inicial y usa «obtener el enlace». Lo hace así para no tener que ocultar números en la grabación. El bot va lento por las pausas configuradas (paráfrasis).
- **[38:59-42:49] Resultado.** Tras simular una compra, el bot envía la imagen y la oferta; si se queda quieto se cerraría en unos 5 minutos. Al aceptar, envía el resumen actualizado con el total y, al confirmar, el mensaje de confirmación con los dos productos.
- **[42:49-45:07] Duda sobre el segundo upsell.** Explica que solo se ofrece uno: el de la etiqueta de producto que trae el contacto desde el mensaje inicial (paráfrasis).

### Anuncio de un curso desde cero
- **[45:07-49:42]** La semana siguiente no hay clase; preparan cinco días de clases gratuitas de unas 2 horas, desde lo más básico (etiquetas, condiciones, flujos, WhatsApp). Se transmitirán por YouTube porque Meet «No nos permite agregar más de 150 personas» (cita parcial, [54:20]). Pide invitar gente; menciona una comisión por referido y que se puede cobrar por implementar estos sistemas (paráfrasis).

### Preguntas: dos líneas de negocio en un bot
- **[49:42-53:32]** Un asistente con reparación y venta de accesorios pregunta cómo separarlos. Respuesta: identificar por el ID del anuncio y enviar al asistente que corresponda; si llega sin anuncio, preguntar qué busca; se puede derivar a asistentes especializados (paráfrasis). Los asistentes pueden transferir a otro asistente cuando el cliente cambia de tema, y la transferencia es interna y no se nota (paráfrasis). Afirma que «Lucirbot permite crear asistentes ilimitados» (cita parcial) y que no cobran por producto ni por canal; otro número de WhatsApp, Instagram o Facebook requiere otra licencia (paráfrasis).
- **[53:32-56:36]** Comparte el enlace de clases anteriores: remarketing, CRM, pedidos en oficina, hacer que el asistente hable más pausado y recoja datos, y calificación de *leads* como caliente, tibio o frío (paráfrasis).

### Sistema para acumular varios mensajes del cliente
- **[54:20-56:36] Problema.** Cuando el cliente escribe varios mensajes seguidos, el bot responde uno por uno, y eso no lo hace ver humano (paráfrasis).
- **[56:36-58:57] Punto de partida.** Lo monta en un bot de prueba sobre el asistente de ventas del «e-commerce versión 2». Primero, una condición: si llega imagen va directo al análisis de imágenes; audio o texto pasan al sistema nuevo.
- **[58:57-61:14] Etiquetas y campos.** Crea cuatro etiquetas («mensaje 1» a «mensaje 4») y cuatro campos personalizados con los mismos nombres; dice que se pueden crear desde la propia acción. Más de cuatro le parece innecesario.
- **[60:27-62:47] Condición en cascada.** En modo «todas», de arriba abajo: si tiene la etiqueta mensaje 3, rama 4; si mensaje 2, rama 3; si mensaje 1, rama 2; si ninguna, rama por defecto (primer mensaje).
- **[62:01-64:19] Rama del primer mensaje.** Guarda el *last input* en el campo «mensaje uno» y añade la etiqueta «mensaje uno». Recomienda el orden inverso al que hizo: «es mejor eh poner primero que guarde y después póngale la etiqueta» (cita parcial), por si el sistema va lento.
- **[64:19-66:39] Espera y respuesta.** Una espera de 10 segundos (consideró 15) antes de la acción OpenAI, para que los mensajes se acumulen. Mantiene la condición de voz o texto: si el cliente habló en audio, responde con voz de ElevenLabs; si escribió, en texto.
- **[66:39-70:28] Preguntas.** (a) Dónde poner el «sistema de eliminación de contactos» visto en una clase intermedia: al principio, porque solo pone una etiqueta y no hace falta repetirla con cada mensaje (paráfrasis). (b) Si se puede guardar el modelo de teléfono de interés para remarketing: responde que sí, sin explicar cómo, para no desviarse.
- **[69:43-72:01] Duplicar ramas.** Duplica la rama para los mensajes 2, 3 y 4 (cada una guarda su campo y pone su etiqueta; la cuarta no pone etiqueta porque no hay quinta).
- **[72:01-75:07] Reinicio.** Después de la acción OpenAI hay que quitar las etiquetas «mensaje 1» a «mensaje 4» y limpiar los cuatro campos, para que el siguiente turno vuelva a acumular desde cero.
- **[75:07-75:53]** Pone el paso inicial y publica.

### Prueba del sistema de acumulación
- **[75:53-78:08] Canal.** Prueba en un WebChat: menciona reportes > canales > WebChat > gestionar > obtener enlace (nombres tomados del audio).
- **[78:08-80:25] Error encontrado.** Al enviar tres mensajes, el bot responde solo a uno: «solamente me está trabajando con un mensaje» (cita parcial). La causa: en la acción OpenAI seguía el *last input*; «no le cambié las input por las respuestas» (cita parcial). Lo corrige poniendo los campos mensaje 1 a 4 como entrada.
- **[80:25-82:41] Resultado.** Con tres preguntas seguidas responde a las tres en un solo mensaje; también prueba con tres audios.
- **[83:40-85:14] Ajuste del tiempo.** Hay que equilibrar segundos de espera y número de mensajes que se guardan; el bot ya no responde en unos 3 segundos sino en unos 10 (paráfrasis).
- **[85:14-87:30] Pregunta: aplicarlo en otros asistentes.** Sí en posventa, y también en el flujo principal, en la parte que saluda a quien llega sin ID de anuncio, copiando el bloque y añadiendo el reinicio al final (paráfrasis).
- **[87:30-89:20] Revisión de lo ejecutado.** Revisa en la conversación lo que pasó: cada mensaje quedó en su campo y luego se eliminaron campos y etiquetas. Dice «Ya me di cuenta. Otro problema que hay que hacer.» (cita parcial) pero no explica cuál.
- **[89:20-91:38] Últimas pruebas.** Con tres y cuatro mensajes responde con un solo mensaje. Dice que 10 segundos le parece bien y que lo dejará en un bot que tiene campañas para revisarlo.
- **[91:38-93:55] Cierre.** Insiste en empezar desde cero aunque se esté avanzado; resume la clase como *upsell* y respuestas más humanas: «aquí estamos construyendo humanos» (cita parcial). Anuncia clases diarias de 2 horas, de 7 a 9, a partir de la semana siguiente a la próxima.

## Pendiente de revisión visual
- Cómo se ven las ramas de la condición, el selector «todas» / «cualquiera» y el orden de las reglas; si existe una rama por defecto visible.
- El campo de la acción OpenAI donde se sustituye el último mensaje del usuario por un texto fijo o por los campos de mensaje 1 a 4.
- Dónde se crean las etiquetas (el audio dice «en campos personalizados, etiquetas» (cita parcial)) y desde la acción; la acción de limpiar campos y quitar etiquetas con varios valores.
- La pantalla del WebChat de pruebas, el «simulador de bots» y la opción «obtener el enlace».
- La vista de acciones ejecutadas en la conversación ([87:30]).
- La regla 25 del prompt y el texto completo del «flujo conversacional»; el audio solo lee partes.
- Todo lo que el ponente dice con «aquí», «acá» o «esto».

## Relación con la documentación
- **R2-21 · 9524945 "Crear una condición en un flujo" (Leída)**, en `sintesis-flujos-integraciones-ia.md`: la síntesis recoge el modo «todas» o «cualquiera», varias ramas y una rama por defecto. Coincide con el audio. El audio añade una regla práctica que la síntesis no recoge: si se cumplen dos ramas, gana la de arriba [25:08]. Sin revisión visual no se puede confirmar.
- **R2-20 · 9524910 "Definir una espera en un flujo para continuar" (Leída)**: espera por segundos, minutos, horas o días. Coincide con las esperas de 2 s, 10 s y 5-10 min del audio.
- **R2-31 · 9528228 "Cómo añadir o quitar etiqueta en un flujo" (Leída)** y **9528184 "Establecer o quitar un campo personalizado" (Leída, `cobertura-2026-10-25.md`)**: acciones usadas en los dos sistemas (añadir y quitar etiquetas, establecer y limpiar campos).
- **R2-64 · 10258260 "Cómo funciona el flujo del asistente principal" (Leída)**: describe el flujo "asistente principal" de las plantillas e-commerce con una condición por tipo de archivo (audio, imagen) y una cadena de IA para imágenes. Se parece al asistente de ventas que modifica el audio [56:36-58:09], pero el audio no dice que sea la misma plantilla: **equivalencia no confirmada**.
- **9508895 "Cómo crear un WebChat" (Leída)** y **8893234 "Simulador de Bot" (Leída)**, en `cobertura-2026-10-25.md`: el artículo prueba el WebChat con el simulador. En el audio el simulador «no tiene el canal chatbot web» [37:22] y usa el enlace del WebChat; no se sabe si es un fallo de esa cuenta.
- **9814431 "Cómo enviar un mensaje inicial para un solo producto" (Leída, colección MasterShop)**: trata del mensaje inicial por producto, pero el audio no nombra MasterShop; solo se anota como tema cercano.
- **El *upsell* después del cierre y el sistema de acumulación de mensajes: No contrastado.** Se buscó "upsell", "bundle", "promoci", "acumul" y "varios mensajes" en las dos coberturas y en las síntesis, sin resultado: ningún artículo leído describe estos dos patrones.
- Ninguna capacidad comprobada en una cuenta real.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Si un bot tiene un *upsell* tras el cierre, comprobar que hay una etiqueta (tipo «promoción») que impide ofrecerlo más de una vez y una condición tipo «compra realizada» que impide confirmar el pedido dos veces [21:21, 10:40].
- Revisar en las condiciones el orden de las ramas: si dos se cumplen, según el audio gana la de arriba; buscar ramas que nunca se alcanzan [25:55].
- Comprobar que el prompt del asistente de ventas trata la respuesta negativa al *upsell* y no vuelve a pedir la confirmación [28:57].
- En los bots con acumulación de mensajes, comprobar que la acción OpenAI usa los campos acumulados y no solo el último mensaje, y que al final se quitan las etiquetas y se limpian los campos [79:39, 73:31].
- Medir el tiempo de respuesta: la espera de acumulación lo sube a unos 10 s; valorar si compensa frente a respuestas fragmentadas [84:28].
- Revisar que las ramas de prueba (por ejemplo, la condición de canal WebChat) no queden activas ni mal colocadas en producción [35:49].
- Verificar con datos reales la cifra de conversión del *upsell* que da el ponente (40 %); no tomarla como referencia [32:46].
- Comprobar que las transferencias entre asistentes no dejan al cliente sin respuesta, ya que no se notan en la conversación [52:47].
- Nada de esto está comprobado en una cuenta real.
