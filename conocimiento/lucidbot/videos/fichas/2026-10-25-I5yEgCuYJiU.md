# 5. Funcionalidades y acciones en flujos

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=I5yEgCuYJiU |
| Título | «5. Funcionalidades y acciones en flujos» |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-27 (fecha del inventario del canal) · 59:44. El propio audio dice que «acabamos de actualizar precisamente la semana pasada» el CRM [24:14], dato que habría que fechar |
| Duración | 59:44 |
| Tarea | T-20261025-33 (ronda R-20261025-05) |
| Cobertura | **Transcripción leída completa, 00:05-58:24+** (subtítulos automáticos en español, 3019 segmentos; el texto termina con el cierre del mensaje inicial hacia 59:00). **Revisión visual: ninguna; no se marca como visto.** Transcripción en `estudio-videos/cache/I5yEgCuYJiU.es.limpio.md` |
| Limitaciones | Subtítulos automáticos con errores («Open Ai», «Eleven laps/l laaps», «sapier make o public» = el tercer nombre es ininteligible, «Cloud» = Claude, «gifty» = probablemente Giphy, «ida/ía» = IA). El limpiador agrupa el texto en bloques de unos 2 minutos, así que las marcas de tiempo son **aproximadas (±2 min)**. Es un tutorial grabado (un solo presentador), no un directo; el texto describe pantallas que no se ven. En el tramo final empieza otra lección («En este video ya vamos a entrar en materia de cómo construir los flujos…», hacia 48:22) pegada a la primera. No se oyen datos sensibles. Contenido probablemente de 2025; puede haber cambiado |

## Qué explica (según el audio)

### Guardar, versiones y herramientas del flujo
- **[00:05-02:06] Borrador frente a publicado.** Si el flujo muestra un **punto amarillo**, está en borrador: se puede editar, pero los cambios no se aplican hasta **«Publicar»**. Muchos cambios «no funcionan» solo porque no se publicaron. **Versiones de flujo** permiten restaurar una anterior; cuenta que a veces una plantilla instalada reescribe el flujo y se pierde lo anterior, y que en ese caso se busca la última versión y se restaura. Hay también analíticas del flujo (enviados, entregados, vistos, clics por paso), duplicar, eliminar y probar.

### Mensajes (primera fase del paso)
- **[02:06-04:07] Variables y emojis.** Los textos aceptan variables (nombre del contacto, campos personalizados) y emoticonos. Las funciones de WhatsApp y de Messenger solo aparecen si ese canal está conectado en la cuenta. En WhatsApp: **plantilla** (necesaria cuando han pasado más de 24 horas desde el último mensaje del cliente; un mensaje normal fuera de ese plazo «generaría error» y no llegaría), ubicación y otras poco usadas. En Messenger: solicitud de notificación y publicaciones con la URL de Facebook.
- **[04:07-06:07] Texto con botones.** Hay un límite de caracteres por mensaje (cortado si se supera, por WhatsApp). Hasta **tres botones** por texto, con acciones: enviar un mensaje, abrir un enlace, llamar o realizar una acción (dirigir a otra parte del flujo).
- **[06:07-08:07] Imagen, tarjeta y carrusel.** Imágenes comprimidas; **ni archivos, fotos ni videos de más de 15 MB** (dicho dos veces, también para archivos [12:08]). Las **tarjetas** sirven sobre todo en Facebook e Instagram; en WhatsApp solo equivalen a imagen con texto. El **carrusel** solo está en Facebook e Instagram; para WhatsApp (API) dice que no está disponible.
- **[08:07-10:07] Obtener información del usuario.** Se pregunta algo (nombre, imagen de la cédula, ubicación), se elige el tipo de respuesta y **el campo personalizado donde se guarda**; si la respuesta no tiene el formato esperado se puede ofrecer «saltar». El flujo continúa solo cuando el dato se guardó.
- **[10:07-12:08] Video, URL y campos.** Un video o imagen por URL debe terminar en `.mp4` o `.png`/`.jpg`. Se pueden usar **campos personalizados con la URL** (ejemplo del ponente: la guía de la transportadora que llega como enlace a imagen o PDF y se guarda en un campo antes de enviarla).
- **[12:08-14:09] GIF, archivos y «escribiendo».** GIF desde Giphy (nombre inferido), audios y archivos (zip, PDF…) de menos de 15 MB. La función **«escribiendo»** (pausa que simula escritura) está fallando a veces porque la API de WhatsApp no la muestra; dicen que lo están trabajando.

### Acciones
- **[12:08-14:09] Cómo se empieza.** Para ejecutar acciones hay que elegir el campo «acciones» y **no un mensaje**: según el ponente, si se quiere arrancar con una acción pero se arranca con un mensaje, da error; en cambio, enviar un mensaje y después una acción no da problema. Las opciones visibles dependen de las integraciones conectadas (él tiene OpenAI, Claude, hojas de cálculo, Messenger, Instagram y ElevenLabs).
- **[14:09-20:11] Acción de OpenAI.** Opciones: agentes avanzados, asistentes, generar imagen, analizar imagen, voz a texto, texto a voz, eliminar historial. Modelo: «4 mini» (por defecto; el audio lo describe como «el modelo más económico y más … poderoso que hay actualmente»). Prompt de capacitación; **`last input` = el mensaje que envía el cliente**; hay que indicar el **campo donde se guarda la respuesta**. Aquí se agregan **disparadores a la IA** (ejemplo: «quiero imágenes» activa un flujo que envía fotos; cuando el cliente ya cerró el pedido, otro recopila datos; el audio dice «puede ser que ya cerró el pedido»): advierte que a veces se crean disparadores y **no se agregan al agente**. Hay uno que viene por defecto (se oye «Connect user to human»), que desconecta el bot cuando la persona pide un asesor; si se elimina, la IA no podrá pasar a una persona. Opciones avanzadas: recordar conversación, temperatura (recomienda 0,5; más alto, más creativo) y máximo de tokens (ejemplo 200, o 500 si el mensaje queda cortado). Si solo se ejecuta la acción **no se responde al cliente**: hay que conectar «éxito» a un envío de texto con el campo de la respuesta.
- **[20:11-22:13] Otras IA y etiquetas.** Claude y otras funcionan igual. **Añadir etiqueta** (se puede crear desde ahí): usos: marcar «mensaje inicial enviado» para no repetirlo; «compra realizada» para no mandar el mensaje de inactividad; remarketing (filtrar por varias etiquetas en un mensaje masivo, ejemplo de compra más producto).
- **[22:13-24:14] Notificar y campos.** **Notificar a administradores** (mensaje de notificación), **establecer campo personalizado** (con fecha y hora: la del paso, libre, o sumar minutos o días; o un valor fijo) y **limpiar campo**. Ejemplo: campo «canal» con el valor WhatsApp o Facebook, que luego sirve para una condición y para analizar en una hoja cuántas ventas llegan de cada canal.
- **[24:14-26:16] CRM.** Dice que el CRM se actualizó la semana anterior; promete un video aparte; solo resume: tableros de pedidos o de leads calificados (frío, tibio, caliente) por una IA, o tableros por estado de envío (guía generada, en reparto, en oficina) con cantidad y valor.
- **[26:16-32:18] Hojas de cálculo.** Con la integración conectada: **enviar datos** (columnas = campos personalizados: nombre, estado del lead, celular, resumen, notas, enlace a la bandeja), **obtener fila** (con filtros, para traer valores cambiados en la hoja), obtener fila aleatoria (no se usa), **actualizar fila** (buscando la fila por un identificador que coincida con un campo, ejemplo ID = ID de usuario) y **vaciar fila**. No explica la integración en este video.
- **[32:18-34:19] Secuencias y otros.** **Suscribirse a una secuencia** (ejemplo: recompra a los 30 o 60 días con **plantilla**, porque pasadas 24 h solo se puede escribir con plantilla), darse de baja, **registrar eventos personalizados**, marcar un correo o un teléfono como **verificado**.
- **[34:19-36:19] Facebook/Instagram.** **Públicos personalizados** de Facebook Ads (añadir al público a quien compró para remarketing o públicos similares), establecer personas (Messenger), actualizar datos de contacto (Instagram).
- **[36:19-38:20] ElevenLabs.** Texto de entrada (por ejemplo, la respuesta de OpenAI) → voz elegida entre las configuradas en ElevenLabs → guarda el audio en un campo; luego se envía el audio con «archivo > audio > insertar URL > campo» (como con OpenAI, la acción sola no envía nada). **Baja de difusiones**, **borrar información del usuario** (ejemplo: si no compra ni responde en 3 días se borra el contacto).
- **[38:20-42:22] Avanzado: solicitud de API externa, gestor de reservas, cuestionarios, disparadores externos.** Solicitud de API externa (CRM, PMS, contabilidad; URL, cabeceras, mapeo de respuesta). **Gestor de reservas** con calendarios creados en herramientas: reservar, cancelar o consultar disponibilidad. **Cuestionarios.** **Disparadores** de herramientas externas (Zapier, Make y un tercero ininteligible). En «más opciones»: iniciar otro flujo, otro paso, otro paso externo, cancelar entrada del usuario pendiente; en herramientas: obtener datos de JSON, cambiar formato de fecha y hora, **generar número aleatorio** y **contar caracteres** (ejemplo: si la respuesta tiene más de 200 caracteres, se envía en texto; si no, en audio con ElevenLabs).
- **[42:22] Bandeja de entrada.** Transferir a humano o a bot, asignar a un administrador, quitar la asignación, añadir notas, marcar con estrella (seguimiento; ellos la usan para marcar ventas), archivar y desarchivar, bloquear contacto.

### Estructura del flujo principal y mensaje inicial
- **[42:22-48:22] Flujo principal.** Hay siempre un flujo inicial (en Ajustes, «respuesta por defecto»; en algunas plantillas se llama flujo principal) por el que pasa toda persona que llega; al terminar cualquier flujo se vuelve a él. Ejemplo del ponente: un paso inicial que, si hay etiqueta, envía al asistente de IA y, si no, identifica el anuncio de origen y guarda el nombre de la campaña para llevarlo a la hoja. **Las condiciones se evalúan de arriba abajo: la primera que se cumple es la que ejecuta**; puede hacer falta reordenarlas. Ejemplo de etiqueta «asistente de postventa» para dirigir a un asistente distinto después de la compra.
- **[48:22-52:22] Construir un flujo inicial.** Condición «etiqueta mensaje inicial enviado» → iniciar el flujo del asistente; si no la tiene → flujo de mensaje inicial. En ese flujo: primer paso, etiqueta «mensaje inicial enviado» (para que no se repita); después un audio de saludo, una **espera de 2 segundos** para que parezca natural y varias imágenes o un video.
- **[52:22-58:24] Mensaje inicial.** Recomienda **máximo tres archivos** y que sustituya a una página de aterrizaje (imagen con detalle o testimonio, video, precio), seguido de un texto con descripción, precio, «pago contraentrega» y «envío gratis» (ejemplos). Con varios productos la IA no sabe qué se envió; para **contextualizarla** se añade una acción de OpenAI con un mensaje de usuario simulado («estoy interesado en…») y una respuesta literal entre comillas, guardada en `respuesta`, que luego se envía; así el bot continúa la conversación y no vuelve a preguntar el producto. Termina con una pregunta que mantenga la conversación (talla, color).

## Pendiente de revisión visual
- Aspecto del punto amarillo y del botón «Publicar»; menú de versiones y botón «Restaurar».
- Lista exacta de acciones por integración (los nombres reales pueden diferir de lo que dice el audio).
- Pantalla de «obtener información del usuario» (tipos de respuesta, «saltar»).
- Pantalla de la acción de OpenAI (dónde se añaden disparadores; cuál es el disparador por defecto («Connect user to human»)).
- Configuración de «respuesta por defecto» y el orden visual de las condiciones.
- Si realmente es 15 MB o la cifra varía por canal.

## Relación con la documentación
Ids de `conocimiento/lucidbot/cobertura-2026-10-25.md`:
- **R2-17** (versiones del flujo y «Restaurar»): coincide con lo explicado; aquí se añade la advertencia de que instalar una plantilla puede sobrescribir un flujo.
- **Contradicción por resolver (§6.2):** este video da **15 MB** para archivos, imágenes y videos; la cobertura recoge **25 MB** (H-8899505) y «menos de 14 MB» (H-9834337, MasterShop). Probablemente límites distintos por canal; sin resolver.
- **Ventana de 24 h** (H-8903349, H-9509022, H-9518727, H-9524576): coincide con el hallazgo 1 de §3.
- **H-9524576** (secuencias) y **H-9834337**: coinciden con el uso de secuencias para recompra e inactividad.
- **H-9528184** (campos personalizados), **H-8895667** (Disparadores y Acciones): coinciden en el catálogo de acciones; las acciones de CRM, ElevenLabs y reservas aparecen aquí con poca información.
- **H-10929000** (ElevenLabs) y colección ElevenLabs: coincide con el uso de voz; aquí se agrega el truco del contador de caracteres.
- **H-8903164** (tráfico dividido/mensajes aleatorios), **H-9528255** (espera): no tratados aquí; sí el uso de espera de 2 segundos.
- **Hallazgo 3 de §3** (mapa de la bandeja): coincide con la lista de acciones de bandeja.
- **Ficha `J9KE6FLc748`** (cuarto video): este es el siguiente de la serie y repite el paso inicial, las condiciones y los pasos de flujo.
- Nada comprobado en una cuenta real.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- **Flujos sin publicar:** buscar el indicador de borrador en cada flujo; los cambios pueden no estar en producción [00:05].
- **Plantilla instalada sobre un flujo existente:** comprobar versiones del flujo para confirmar que no se perdió trabajo previo [02:06].
- **Disparadores creados pero no añadidos al agente de IA:** cruzar la lista de disparadores con las herramientas de cada acción de OpenAI [16:11-18:11].
- Si se eliminó el disparador por defecto de pasar a humano, el cliente no puede pedir un asesor [18:11].
- Acción de IA sin paso de envío posterior (el cliente no recibe respuesta) [18:11-20:11].
- Temperatura y máximo de tokens: respuestas cortadas o incoherentes [18:11].
- Archivos mayores de 15 MB o URLs sin extensión válida [06:07, 10:07].
- Plantillas de WhatsApp después de 24 h: ¿las secuencias y los seguimientos usan plantilla? [32:18]
- Orden de las condiciones del flujo inicial (la primera que cumple gana) y flujos que no vuelven al inicial [44:22-46:22].
- Mensaje inicial: etiqueta puesta una sola vez; contexto para el asistente si hay varios productos; máximo de tres archivos [50:22-58:24].
- Borrado automático de contactos tras N días sin respuesta: revisar que no elimine casos abiertos [36:19].
- Datos del campo «canal» como base de análisis de ventas por origen [22:13-24:14].

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. **Instantes vistos (7):** 0:40, 1:30, 8:50, 15:00, 16:40, 43:20 y 49:20. Son fotogramas sueltos; **el resto del video no se ha visto**. El reproductor ofrecía el audio doblado al inglés de forma automática; los subtítulos con que se hizo la ficha son los españoles.
- **0:40, lista de flujos:** el flujo en borrador lleva un **icono amarillo** junto al nombre; columnas «Estado», «Bandeja de Entrada» y «Modificado». Coincide con lo observado en la cuenta de Mi Futuro el 2026-11-08 (punto amarillo en un borrador sin publicar).
- **1:30, «Versiones del Flujo»:** diálogo con la fecha y hora de cada versión y un botón **«Restaurar»**; botón «Publicar» arriba a la derecha.
- **8:50, «Obtener Información de Usuario»:** «Tipo de Respuesta» con Número, Texto, Dirección Email, Número de Teléfono, Imagen, Archivo, Enlace, Ubicación, Fecha, Fecha y Hora, Opciones Múltiples y QR Code Reader (Viber); debajo, campo personalizado de destino y mensaje de respuesta no válida.
- **15:00, lista de acciones:** Claude · Añadir Etiqueta · Quitar Etiqueta · Notificar a Administradores · Establecer Campo Personalizado · Limpiar Campo Personalizado · Pipelines · Hojas de Google · Suscribir a Secuencia · Darse de baja de Secuencia · Registro de Eventos Personalizados · Email › · SMS › · Ecommerce · Messenger › · Instagram ›.
- **16:40, acción OpenAI:** «Generar texto - Avanzado», modelo «GPT-4o mini», «Mensaje de Usuario» `{{last_input}}`, **«Disparadores de AI» con `connect_user_to_human` puesto por defecto**, y «Temperature».
- **43:20, submenú «Bandeja de Entrada»:** Transferir conversación a humano · **Transferir conversación a bot** · Asignar conversación a un administrador · Asignación automática de conversación a un administrador · Quitar Tarea · (un elemento tapado) · Marcar Conversación como Continuación · Quitar Conversación De Continuación · Archivar · Desarchivar · Bloquear contacto.
- **49:20, condición:** «Condición #1» con la regla «Etiquetas Es Mensaje_Inicial_Enviado_Ecommerce» y la salida «El usuario no cumple ninguna de estas condiciones».
- **Sigue sin verse:** la pantalla de «respuesta por defecto» en Ajustes, el orden visual de varias condiciones y el límite de 15 MB en pantalla.
