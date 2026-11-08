# Curso Básico de LucidBot con Luis Molina | Capítulo 2 (flujos, acciones y primer bot con IA)

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=9MhYFoERYWc |
| Capítulo y título | Capítulo 2 · «🎓 Curso Básico de LucidBot con Luis Molina \| Capitulo 2 🤖» |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha de publicación no consultada en esta tarea (el capítulo 1 es de 2025-10-28) |
| Duración | 1:06:20 |
| Tarea | T-20261025-32 (ronda R-20261025-05) |
| Cobertura | **Transcripción leída completa, 03:42-64:20** (subtítulos automáticos en español, 3188 segmentos, limpiados en bloques de 120 s; el texto termina en 64:20 con la despedida y «[música]»; 64:20-66:20 sin texto). **Revisión visual: ninguna; no se marca como visto.** Transcripción en `estudio-videos/cache/9MhYFoERYWc.es.limpio.md` |
| Limitaciones | Subtítulos automáticos con errores («Lucitbot», «Open AI/Open», «Sapier», «Publ», «Lucit Boys», «prom» = prompt, «Group/X» = Grok/xAI). Casi todo es demostración en pantalla («aquí», «este botón», «esta cajita»). Los nombres de menús salen del audio, no de la imagen. Se oyen nombres de pila de asistentes del chat (no se reproducen). Sin datos sensibles oídos. Contenido de finales de octubre de 2025 (continuación del capítulo 1) |

## Qué explica (según el audio)

Resumen del hilo: el ponente construye desde cero un bot de práctica, «de menos a más»: primero un flujo con botones, luego uno con IA, luego disparadores, acciones y condiciones.

### Preparación y flujo básico
- **[03:42-05:43] Objetivo y verificación previa.** Segundo capítulo; el primero fue el recorrido por la plataforma. Hoy: flujos y configuraciones iniciales. Primero ir a Ajustes > Integraciones, comprobar que OpenAI está conectado (aparece el botón «desconectar») y **apagar las respuestas automáticas** para que el bot no conteste hasta terminar la automatización. Todo parte de un flujo (con IA o con botones).
- **[05:43-07:43] Flujo «principal» y mensajes.** Crear un flujo; cada «cajita» es un ítem con una función. «Enviar mensaje»: texto, imagen, tarjetas y carruseles (dice que para Meta en WhatsApp solo permite enviar uno). Un mensaje de texto puede llevar un botón que: envía otro mensaje, abre un sitio web, llama a un número (con código de país), realiza una acción, inicia otro flujo, inicia otro paso. Sobre la ejecución: el mensaje se envía cada vez que se active el flujo.
- **[07:43-09:43] Iniciar otro paso e iniciar un paso externo.** «Iniciar otro paso» llama a un paso del mismo flujo; «iniciar un paso externo» llama a un paso de otro flujo, y su ID se copia del icono de huella digital del paso. El título del botón es indiferente: lo que cuenta es a qué ítem está conectado [10:00-11:44].
- **[09:43-11:44] Cómo probar.** En Ajustes se elige el flujo de «respuesta por defecto» (el que siempre se activa); se prueba en Reportes > WebChat, que es la prueba más sencilla frente a Messenger, WhatsApp, Instagram o Telegram. Lo describe como «bots más viejitos», de hace unos 5 años (sin IA).
- **[11:44-13:44] «Obtener información de usuario».** Pregunta al usuario y guarda la respuesta en un campo personalizado, según un tipo de respuesta (número, texto, correo, teléfono…). Si el tipo no coincide, muestra un mensaje de error configurable («use solo dígitos»); hay botón «saltar» opcional (lo quita en el ejemplo). Con el tipo número, extrae solo la cifra de un texto mezclado (en el ejemplo, de un país y unos números (paráfrasis; el audio dice «le digo Colombia y le pongo números») guarda solo el número) y se ve en la bandeja. Ejemplo: pedir el número de cédula y confirmar con un mensaje de éxito.

### Primer bot con IA
- **[13:44-15:46] Paso inicial.** El botón de «play» marca el paso inicial; una acción «en el aire» (sin conexión desde el inicio) nunca se activa. Conviene que la IA sea el paso inicial del flujo.
- **[15:46-17:46] Elegir modelo.** Acción «OpenAI» (también Gemini, xAI, DeepSeek, Claude, según el audio): generar texto, agente, analizar imagen, generar o editar imagen, voz a texto, texto a voz, **eliminar historial de mensajes** (borra la memoria de la IA, no el chat). Opinión: xAI (Grok) es la más fluida y barata pero no transcribe audio ni analiza imágenes, así que hay que combinarla con OpenAI. Sobre modelos: «4 mini» no calcula bien (predice), «4.1» razona mejor, «nano» para respuestas rápidas con reglas simples, los modelos de razonamiento (como «5 mini») gastan tokens de razonamiento y son más caros. Todo es opinión de directo.
- **[17:46-19:46] Campos de la acción.** «Mensaje de usuario» = el último input; arriba van el prompt (reglas); abajo, el campo donde se guarda la respuesta (campo «respuesta»). **Quitar el disparador por defecto «connect user to human»** en proyectos nuevos: desconecta el bot y pasa a un humano sin avisar, y el chat «queda congelado».
- **[19:46-21:49] La IA no envía sola.** La acción solo piensa y guarda; hay que añadir en «éxito» un «enviar mensaje» con la variable `{respuesta}` (con llave; si el teclado no la da, hay una barra de código). Se publica para ver los cambios. «Ver acciones ejecutadas» en la bandeja muestra lo que hizo el bot en cada paso [19:46, 56:10].

### Disparadores y flujos encadenados
- **[21:49-25:58] Imágenes y disparador.** Crear un flujo «fotos» con una imagen (JPG o PNG; video MP4; un WebP no sirve con las aplicaciones de Meta). El bot no sabe que ese flujo existe: se crea un **disparador** (título «fotos», instrucción «se activa cuando el usuario pide fotos», flujo que activa) y se añade en Herramientas del agente.
- **[25:58-28:00] Conectar flujos.** Ejemplo: «iniciar flujo» desde «fotos» hacia otro flujo «descripción» con un texto; sirve para que un flujo «ancla» reutilice pasos comunes. Todo debe estar conectado; lo suelto no sirve.
- **[28:00-30:02] Cómo comprobar.** Sin contexto el segundo flujo pregunta lo mismo en todos los productos (el contexto se verá después).

### Acciones de flujo (recorrido del menú)
- **[30:02-32:03] Bandeja de entrada.** Transferir a humano (apaga el bot) o a bot; asignar a un administrador; **asignación automática** equitativa (al que menos conversaciones tiene) con un rango de tiempo (desde el inicio, última hora, 8 h, 24 h) y personas elegidas; la usan en su propio soporte. «Quitar tarea» elimina la asignación.
- **[32:03-33:04] Más acciones de bandeja.** Añadir nota (aparece en el apartado de notas), marcar o quitar seguimiento (estrella), archivar, desarchivar, bloquear contacto. Recuerda que un flujo con acciones debe activarse para que se ejecuten.
- **[33:04-34:04] IA en acciones.** OpenAI, Gemini y xAI funcionan igual; **Gemini no tiene disparadores**; xAI ya tiene; OpenAI siempre.
- **[34:04-36:04] Etiquetas.** Añadir etiqueta (ejemplo «pidió foto del robot») y filtrar después en la bandeja con «más opciones > condición > etiqueta»; hay que recargar la página para ver la etiqueta nueva. Sirve, p. ej., para saber de qué producto viene cada contacto.
- **[34:04-36:04] Notificar administradores.** Envía un mensaje; llega al correo o al Messenger de Facebook según la cuenta de acceso vinculada en el perfil.
- **[36:04-40:08] Campos personalizados.** «Establecer campo» (ejemplo: «producto de interés» = robot); sirve igual que una etiqueta para filtrar (condición «contiene»). Opciones **anexar al final / al inicio**: acumula valores (robot, camiseta, computador…), útil para guardar el historial de productos de compra, dice que sirve en B2 y B3. «Limpiar campo» borra el valor.
- **[40:08-42:08] Otras acciones.** Pipelines (se verán en otra clase), Google Sheets (el campo ya debe tener datos), suscribirse o darse de baja de una secuencia. Advierte que los recordatorios muy seguidos pueden provocar bloqueos de Meta.
- **[40:08-44:08] Secuencia de inactividad (ejemplo).** Flujo «inactividad» + Herramientas > Secuencias de mensajes: 1 min y 2 min como prueba (**no para casos reales**); el tiempo se cuenta desde la suscripción y luego de cada envío (3 min en total para el segundo). En el flujo con IA hay que hacer **primero darse de baja y luego suscribirse**, para que el cronómetro se reinicie con cada mensaje del cliente [42:08-44:08]. En la prueba [46:08-48:09] llegaron «No te duermas» al minuto y a los tres.
- **[44:08-46:08] Otras acciones del menú.** Registro de eventos personalizados (métricas), SMS vía Twilio (caro y tedioso), acciones de Messenger (públicos personalizados, personas), actualizar datos de contacto (útil en e-commerce), ElevenLabs y la voz propia de LucidBot («un cuarto del precio», dice que la versión Pro mejoró), suscribirse o darse de baja de transmisiones (masivos), **borrar información del usuario** (borra el contacto y su chat), solicitud de API externa, gestor de reservas, cuestionarios, disparadores hacia Zapier, Make y otro («Publ») de forma nativa, webhook.
- **[46:08-48:09] Ubicaciones y cancelaciones.** Buscar ubicaciones cerca de mí (pide ubicación y muestra la más cercana); «iniciar otro paso/paso externo»; **cancelar entrada de usuario pendiente** (si un «obtener información» quedó esperando, sin esto espera indefinidamente).

### Condiciones y multimedia
- **[48:09-50:09] Condición.** Verde si cumple, rojo si no. Ejemplo: tipo del último mensaje (video: «no recibo videos»; audio: responder en audio). Menciona conectar una API que resuma videos como uso avanzado.
- **[50:09-52:10] Responder con voz.** Acción OpenAI «texto a voz», texto de entrada = `{respuesta}`, guarda en un campo «respuesta audio»; luego un mensaje con archivo de audio, «insertar URL» con ese campo. Conectar desde **éxito** y no desde continuar: si OpenAI falla, desde continuar se repetiría la respuesta anterior ya guardada en el campo.
- **[52:10-58:17] Analizar imágenes.** Orden en cascada: 1) guardar `last input` (URL de la imagen) en un campo; 2) acción OpenAI «analizar imagen» con prompt específico (ej. «transcribe la referencia arriba a la derecha»); 3) guardar el resultado en otro campo («imagen recibida») y enviarlo. La primera prueba falló (campo equivocado: llamaba a un campo vacío); se corrigió viendo «acciones ejecutadas». Advierte que «5 mini» es caro y usa «4 mini» para el ejemplo.

### Campos del bot, memoria y cierre
- **[58:17-60:18] Campos del bot** (frente a campos personalizados): datos iguales para todos los contactos y usables en varios agentes (info de producto, reglas, tiempo de entrega). Ejemplo «info productos» insertado en el prompt con `{...}`; recargar la página para ver campos nuevos.
- **[60:18-62:19] Cambios drásticos de prompt y memoria.** Tras cambiar de especialidad el prompt (de Nike a Apple), la IA conservó el historial; para eso crea un flujo «borrar memoria» con acción OpenAI «eliminar historial de mensajes». Distingue «borrar información de usuario» (elimina al usuario) frente a «eliminar historial» (solo la memoria de la IA).
- **[61:30-62:19] Varios asesores.** Plantea un primer agente informativo y otro de compra, compartiendo información vía campos del bot.
- **[62:19-64:20] Cierre.** Clases lunes, miércoles y viernes de 17:00 a 18:00 (con extensión ocasional); invita a dejar qué temas quieren ver (intermedio y avanzado); el viernes sigue.

### Preguntas del público y respuestas (chat)
- **[08:30-09:43]** Cómo se dispara ese flujo o mensaje (pregunta de un asistente). Respuesta: hay diversas formas, por un disparador o por un inicio de flujo; «nos estamos adelantando», se verá paso a paso.
- **[26:05-28:00]** ¿Los flujos son para B2 o B3? Respuesta: el curso no es para B2 ni B3; enseña la herramienta, incluso se puede construir una plantilla propia a medida.
- **[26:05-28:00]** ¿El disparador se ubica en el centro de la IA? Respuesta: el disparador se define aparte (instrucción y qué hace) y luego se añade en las herramientas del OpenAI.
- **[26:05-28:00]** ¿Se puede por producto? Respuesta: sí, pero este es un disparador simple solo para fotos; se verá más avanzado.
- **[28:00-30:02]** ¿Se sube la clase a Skool? Respuesta: «creo» que no, pero queda en YouTube. (Contradice el capítulo 1, que dijo que luego irían a Skool: comprobar.)
- **[28:00-30:02]** ¿Cómo hacer que el flujo con IA siga una estructura de conversación hacia la compra? Respuesta: estructurar el prompt con un ejemplo de flujo de conversación; queda para más adelante.
- **[39:00-40:08]** ¿Hay una etiqueta de carrito abandonado en B2/B3? Respuesta: no hay una diseñada para eso («ahora que lo pienso está buena»); se puede añadir una etiqueta en la carpeta de plantillas de mensajes (B3) o de Shopify (B2) y filtrar desde ese momento.
- **[36:04-38:08]** Una pregunta sobre «descripción por defecto» no se entendió; sin respuesta útil.

## Pendiente de revisión visual
- Ubicación exacta de «Ajustes > Integraciones» y de la opción de respuestas automáticas, el botón de «play» del paso inicial, el icono de huella digital del ID de paso, los botones «éxito/continuar», el botón «ver acciones ejecutadas», la lista de ítems y acciones de «+» y los campos reales de cada acción (tipo de respuesta, asignación automática, anexar, secuencias).
- Cómo se ve la barra de código para llamar variables y la pantalla de campos del bot.
- Todo lo que el ponente dice con «aquí» o «este».

## Relación con la documentación
Ids de `conocimiento/lucidbot/cobertura-2026-10-25.md`:
- **H-8895667** (Disparadores y Acciones) y **H-9811152**: reglas, disparadores y acciones; no cubre las acciones de IA ni el paso «obtener información» tal como se muestran aquí.
- **H-9524576** y **H-9528184** (secuencias de mensajes; establecer o quitar campo personalizado): coinciden en secuencias y campos; el audio añade anexar al final/inicio.
- **H-8900800**, **H-8900499**, **H-8900413**, **H-8895964**, **H-8897308**, **H-8896371**, **H-8897705**: acciones de bandeja citadas (transferir, nota, seguimiento, bloquear, eliminar, archivar, asignar).
- **H-9816548**: pide desactivar «respuestas automatizadas» para que mande el flujo por defecto; el audio hace lo mismo [03:42].
- **H-9508895**: WebChat como prueba [09:43].
- **H-9554741** y hallazgo 9 de §3: exportar contactos con campos elegidos (los campos acumulados con «anexar»).
- Comprobado en la documentación: nada nuevo. Esta ficha no comprueba ninguna capacidad en una cuenta real.
- Seguimiento: el capítulo 1 ya cubrió disparadores y agentes; este añade los detalles prácticos. Diferencias: el capítulo 1 dijo «quitar connect user to human»; este lo repite y explica el efecto.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- Buscar el disparador por defecto «connect user to human» en los agentes: provoca chats congelados sin aviso [17:46].
- Comprobar que cada acción de IA tiene salida conectada desde **éxito** y no desde «continuar»; si no, puede repetirse una respuesta antigua tras un fallo [50:09].
- Auditar secuencias de inactividad: orden «darse de baja y luego suscribirse» al final del flujo con IA y tiempos reales (no de prueba); el riesgo es enviar varios mensajes seguidos o seguir tras la compra [42:08].
- Comprobar que los flujos con acciones (etiquetas, campos, notas) están conectados al paso inicial; acciones sueltas nunca se ejecutan [13:44, 28:00].
- Con xAI como respuesta, revisar que otro modelo transcribe audios y analiza imágenes [15:46].
- Verificar el orden de la cascada «guardar entrada > analizar imagen > responder» y que no se usen campos vacíos o equivocados [54:10-56:10].
- Revisar si hay acciones destructivas en flujos automáticos (bloquear, borrar información del usuario, eliminar historial de mensajes); deben estar fuera del alcance automático [44:08, 60:18].
- Etiquetas o campos acumulados con «anexar» pueden servir para reconstruir el historial de productos por contacto; comprobar que existen y se usan [38:08].
- Cambios drásticos de prompt sin borrar la memoria dejan a la IA con comportamientos anteriores [60:18].
- Con vendedores humanos, comprobar la asignación automática equitativa y las notificaciones a administradores [30:02, 34:04].

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. **Instantes vistos (13):** 04:30, 08:50, 10:30, 11:10, 14:30, 16:50, 18:30, 19:20, 20:40, 21:30, 30:50, 31:40, 37:20, 38:50 y 59:00. Son fotogramas sueltos dentro de los tramos de la sección anterior; **el resto del video no se ha visto**. No se transcriben nombres de personas ni datos de la cuenta del ponente.
- **04:30, Ajustes:** pestañas «General», «Canales», «Integraciones» y «Administradores». En General: **«Flujo de respaldo»**, con el texto «Si el mensaje del usuario no coincide con ninguna palabra clave y la IA falla, se activará este flujo»; «País»; «Color de Marca»; **«Modo Desarrollo»**, con el texto «Tu bot funcionará sólo para los administradores de bots…»; «Borrar Cuenta». No se vio la pestaña Integraciones (el audio la cita, la imagen no en este instante).
- **08:50, botón de un mensaje:** el editor «Cuando se pulsa este botón» ofrece Enviar mensaje, Abrir sitio Web, Número de Llamada, Realizar Acción, Iniciar Otro Flujo, Iniciar Otro Paso e Iniciar Paso Externo.
- **10:30:** pantalla de prueba del WebChat (en negro en ese instante). **11:10:** «Paso Inicial» con un botón «Saludame» conectado a «Enviar mensaje #1».
- **14:30:** bandeja vacía («Elige un hilo para empezar»); el botón de «play» del paso inicial **no** se vio en este instante.
- **16:50, acción OpenAI:** tipos Generar texto, Generar texto - Agentes, Analizar imagen, Generar imagen, Editar imagen, Convertir voz a texto, Convertir texto a voz y **Eliminar historial de mensajes**. Campos: Guardar respuesta en un campo personalizado, Herramientas de IA (con `connect_user_to_human` ya puesta), Recordar conversación, **Temperatura** (0,4) y un máximo de tokens (250).
- **18:30-19:20:** modelo «GPT-4o mini»; «Mensaje de Usuario» = `{{last_input}}`; a las 19:20 «Herramientas de IA» ya está vacía (se quitó `connect_user_to_human`) y la respuesta se guarda en el campo «Respuesta».
- **20:40-21:30:** la salida **«Éxito»** de la acción OpenAI se conecta a «Enviar mensaje #1», cuyo texto es `{{Respuesta}}`; también existe la salida «Fallo».
- **30:50:** acción «Asignar conversación a un administrador» con un selector de administrador. **31:40:** diálogo «Asignación automática de conversación a un administrador»: lista de administradores y modo **«Distribuir equitativo (todo el tiempo)»**; la acción tiene salidas Éxito y Fallo.
- **37:20:** en la bandeja, el panel del contacto muestra el campo «Producto de interés = Robot» y el aviso «El bot está activo».
- **38:50:** diálogo **«Establecer Campo Personalizado»**: campo, **Operación «Anexar al final»** y Valor.
- **59:00:** la página de campos personalizados tiene debajo una sección **«Campos de Bot»** (Nombre, Tipo, Valor), con un valor largo de texto.
- **Diferencia con la cuenta de Mi Futuro (2026-11-08):** allí la acción OpenAI no mostró «Temperatura» y su máximo de salida por defecto era 8 000; el modelo por defecto era otro. La interfaz cambió o depende del modelo: no se da por igual.
- **Sigue sin verse:** el icono de huella digital del ID de paso, el botón de «play», la barra de código de variables y la pestaña Integraciones.
