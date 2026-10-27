# Clase de capacitación Lucid Bot  2025 03 18

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=AelKBfGrrfw |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-20 · 1:20:02 |
| Tarea | T-20261027-13 (ronda R-20261027-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 4521 segmentos del subtítulo crudo, fusionados en 105 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos, con errores («Icomm versión 2» por e-commerce versión 2, «las input» o «assets input» por last input). Clase en vivo: el audio parece empezar a mitad de la clase (interpretación: no hay saludo ni presentación) («Listo. Entonces, ¿qué contactos vamos a eliminar?» en 00:03), y termina con la despedida en 79:58. Casi todo es demostración en pantalla («aquí», «acá»); los nombres de menús y acciones salen del audio, no de la imagen. Las marcas de tiempo son las de los bloques fusionados (unos 45 s cada uno), por tanto **aproximadas**. El nombre de la plataforma solo se oye una vez, como «Lucid», en boca de un asistente; el ponente dice «nuestra plataforma». Se oyen nombres de pila del ponente y de asistentes (no se reproducen). Contenido de marzo de 2025, basado en la plantilla «e-commerce versión 2» |

## Qué explica (según el audio)

Resumen del hilo: clase práctica de preguntas y respuestas. Dos construcciones principales (eliminar contactos que nunca respondieron y agrupar varios mensajes seguidos antes de que responda la IA) y una ronda de preguntas del público.

### Flujo para eliminar contactos que nunca respondieron
- **[00:03-01:35] Motivo.** Con un filtro de la lista de contactos por «Fecha de creación de contactos es mayor o igual a 1600 minutos» (cita parcial) el ponente busca personas que recibieron el mensaje inicial y los mensajes de inactividad y nunca contestaron; dice que no le sirve guardarlas. Admite: «No sé por qué no me funcionó el filtro».
- **[01:35-03:55] Etiqueta «interesado».** En el asistente de ventas de la plantilla e-commerce versión 2 añade, antes del asistente, una condición: si ya tiene la etiqueta «interesado» sigue su rumbo; si no, se le añade la etiqueta y continúa. Así no se pone la etiqueta en cada mensaje (paráfrasis).
- **[03:55-07:46] Recorrido de la plantilla.** En Ajustes está el flujo por defecto «flujo principal e-commerce versión 2». El flujo principal pregunta en cascada: compra realizada (va a postventa), etiqueta mayorista (asistente mayorista, caso propio del ponente), etiqueta de mensaje inicial enviado (asistente de ventas); si no tiene nada, se guarda el post ID, el enlace del inbox, se suscribe a la inactividad y se envía el mensaje inicial según el post ID. Al terminar un flujo, el siguiente mensaje de la persona vuelve a recorrer los flujos: el primer mensaje activa el mensaje inicial y el segundo llega al asistente de ventas (paráfrasis). Por eso la etiqueta «interesado» marca a quien respondió al mensaje inicial.
- **[07:46-09:18] Fecha de llegada.** El flujo principal guarda en un campo la fecha del mensaje inicial enviado. Crea un flujo «eliminar contactos» con una condición (la etiqueta no es «interesado») y la acción «borrar información de usuario».
- **[09:18-11:36] Desencadenador.** En Herramientas crea un desencadenador con una «activación basada en en fecha y hora» (cita parcial): 48 horas después de la fecha del mensaje inicial, iniciar el flujo «eliminar contactos». Sugiere 24 o 48 horas. Advierte varias veces: «mucho cuidado con esto», y pide hacer pruebas.
- **[11:36-14:46] Riesgo detectado en vivo.** Se da cuenta de que la regla también afectaría a contactos antiguos sin la etiqueta, que pueden ser clientes con ventas. Primera solución: añadir la condición «Fecha de creación de contacto es menor que esta fecha» (cita parcial; usa la fecha del día) y exigir que se cumplan todas las condiciones (paráfrasis).
- **[14:46-19:25] Prueba manual.** Duplica el flujo sin la condición, busca un contacto que no respondió y le envía el flujo a mano: «Eso nunca lo he hecho.» y luego «Ya se eliminó.» Los filtros por fecha de creación le dan resultados que no entiende; lo atribuye a contactos antiguos que vuelven a escribir (interpretación del ponente).
- **[19:25-21:44] Solución elegida.** Crea un campo personalizado nuevo, «fecha para eliminar contactos», que el flujo principal llena con la hora de la acción solo para los contactos nuevos, y cambia el desencadenador para usar ese campo. Dice que el desencadenador «siempre que se crea un Un se se queda apagado» (cita parcial) y hay que activarlo.
- **[21:44-23:15] Recomendaciones.** Ver los videos de asistente de IA y el curso de flujos (dice que se sube «el día de mañana»). Un asistente propone clasificar por nivel de interacción; el ponente sugiere combinarlo con la calificación de leads de la clase anterior (por ejemplo, eliminar también el lead frío).

### Agrupar varios mensajes antes de responder (experimental)
- **[23:15-26:22] Problema.** Algo desarrollado para un cliente: hay usuarios que escriben en varios mensajes y el bot responde a cada uno. «Hay gente que le gusta hablar de a pedacitos.» [34:00-34:45]
- **[26:22-34:00] Lógica.** Antes de la acción de Open AI, una condición revisa las etiquetas «mensaje uno», «mensaje dos», «mensaje tres». Sin etiqueta: guarda el last input en el campo personalizado «mensaje uno», pone la etiqueta «mensaje uno» y espera 20 segundos. Si llega otro mensaje y ya tiene la etiqueta, va a la rama siguiente y lo guarda en «mensaje dos», y así hasta cuatro mensajes. En la acción de Open AI, el mensaje de usuario deja de ser el last input y pasa a ser mensaje uno, dos, tres y cuatro (los campos vacíos no aportan nada).
- **[34:00-35:31] Limpieza obligatoria.** Tras enviar la respuesta hay que borrar las etiquetas y los campos de mensajes «para que vuelva otra vez a funcionar» (cita parcial); si no, el siguiente mensaje no arranca de cero [49:20].
- **[35:31-41:38] Demostración.** En el bot de prueba (con la etiqueta «activar servicio» de ese cliente) envía tres mensajes y recibe una sola respuesta basada en los tres; al revisar la ejecución muestra las etiquetas y campos llenos (paráfrasis). Ventaja: responde a quien escribe a pedazos. Desventaja: responde más lento (20 s en vez de unos segundos). El número de mensajes y el tiempo los decide cada uno.
- **[41:38-43:11] Notas de voz.** No lo había probado con audios; en la prueba, el audio se tomó como texto y funcionó: «me está tomando el el audio como texto» (cita parcial). Las imágenes van por otra rama.
- **[43:11-46:16] Repaso.** «Si la persona habla más de cuatro veces, pues ya el último no no lo está recibiendo el bot.» En el repaso habla de 15 segundos en lugar de 20.
- **[46:16-53:09] Estado.** Insiste en que es experimental: «ahorita ni siquiera se ha puesto a prueba con pues con personas reales» [40:52]. No tiene aún el tiempo ni el número de mensajes ideales; promete construirlo desde cero en la próxima clase y llevarlo a la plantilla e-commerce versión 2 como actualización.

### Preguntas del público y respuestas
- **[53:09-54:41] Dónde va el bloque.** Se pone antes de Open AI (normalmente iba después), como paso inicial, en el asistente de ventas y también en el de postventa.
- **[54:41-58:34] Memoria y seguimiento a las 23 horas.** Un asistente dice haber oído que la memoria de ChatGPT es como de 6 horas y que, tras un seguimiento a las 23 horas, el bot saludó desde cero. Respuesta: en el flujo de inactividad o remarketing, además del mensaje, ejecutar una acción de Open AI con el campo del sistema «chat history details» y la instrucción de continuar con la venta; su respuesta se guarda en un campo y no se envía al cliente: «esto simplemente es para recuperar la memoria al bot» (cita parcial).
- **[57:49-60:51] Reprogramar contacto.** El asistente de ventas tiene un disparador que, según el asistente que pregunta, «activa cuando el cliente solicita ser contactado en otro momento» (cita parcial), ligado a un flujo «reprogramar contacto» en «automatizaciones de procesos internos». El ponente dice que se activa cuando el cliente da una fecha; lo prueba con «¿Me puedes escribir mañana que me pagan?» y muestra un campo «fecha de reprogramación» y una tarea programada.
- **[60:51-63:55] Código QR para un evento.** En Herramientas, «generador de códigos QR»: se elige un flujo de inicio (ejemplo «feria») que añade una etiqueta y luego inicia el flujo principal. Así se filtra a quien llegó por el evento.
- **[63:55-67:43] Aviso de spam de WhatsApp.** Un asistente activó los flujos recomendados nuevos sin apagar los mensajes de inactividad antiguos y recibió un aviso de posible suspensión por spam. Respuesta: la cuenta tiene un puntaje que sube o baja; no enviar más de dos o tres mensajes de inactividad (ejemplo: uno a 30 minutos y otro a 3 horas), «No no mandar más de 24 horas» (cita parcial), y apagar los flujos y disparadores antiguos al instalar la plantilla nueva.
- **[66:58-70:44] Retrasar todo el sistema.** Poner una espera antes de responder solo hace la respuesta más lenta: si el cliente envía tres mensajes, recibe tres respuestas. No sustituye la agrupación (paráfrasis).
- **[69:14-70:44] Varios productos en un bot.** La plantilla e-commerce versión 2 trae hasta cinco productos y hay un video para añadir más; «no recomiendo más de 15 productos con mucha información» (cita parcial).
- **[70:44-78:27] Productos de Shopify.** Un asistente que confirma pedidos de Shopify ve que el bot habla de los productos de venta por mensajes. Respuesta: duplicar el asistente de ventas como «asistente de ventas Shopify», cargarle esos productos (catálogo por categoría, colores, precios) y, en el flujo principal, crear una condición por la etiqueta Shopify que inicie ese asistente.
- **[77:41-79:58] Cierre.** Ofrecen «horas de implementación $30 la hora» (cita parcial). Las clases se suben a YouTube, aunque las que tienen información de algún cliente «en YouTube no se pueden subir» (cita parcial) y se comparten por Drive. Clases los martes y jueves.

## Pendiente de revisión visual
- Dónde está el filtro de contactos por «fecha de creación de contacto» (mayor que, menor que, intervalo) y por qué devolvía resultados inesperados.
- La pantalla de Herramientas para crear el desencadenador basado en fecha y hora: campos, unidades, si se crea apagado y cómo se activa.
- La acción «borrar información de usuario» y si pide confirmación.
- El bloque de agrupación: ramas de la condición, paso de espera, campos «mensaje uno» a «mensaje cuatro» y el campo de mensaje de usuario de la acción de Open AI.
- La pantalla de ejecución que muestra etiquetas y campos llenos.
- La pantalla del generador de códigos QR y el selector de flujo.
- El campo «fecha de reprogramación» y la tarea programada.
- Todo lo que el ponente señala con «aquí» o «acá».

## Relación con la documentación
Fuentes: `conocimiento/lucidbot/cobertura-2026-10-25.md`, `cobertura-2026-10-27.md` y las síntesis. No hay un artículo de ayuda con el mismo título (es una clase en vivo); se contrasta por temas. El script de cruces no relaciona esta ficha con ningún artículo.
- **R2-28 · 9528154** «Cómo borrar todos los datos de un usuario en flujos» (Leída): la síntesis cita la acción «Borrar Información del Usuario»; coincide con la acción que usa el audio. **8897308** «Cómo eliminar un contacto» (Leída): eliminar desde la bandeja o con la acción del flujo.
- **R1-14 · 8901240** «Disparadores y Acciones» (Leída según la cobertura del 2026-10-27) y **8895667** (Leída): reglas en Herramientas con estado activo o inactivo. La lista de 23 disparadores de la cobertura no incluye una activación por fecha y hora de un campo, que es la que usa el audio. **No contrastado**: la documentación leída no describe ese tipo de desencadenador.
- **R2-20 · 9524910** «Definir una espera en un flujo para continuar» (Leída): Esperar por duración o por fecha y hora. Coincide con la espera de 20 s del bloque de agrupación. La técnica completa de agrupar mensajes no aparece en la documentación leída.
- **R1-11 · 9800935** «Campos del sistema de Lucid Bot» (Leída): la síntesis cita `chat_history_details`, que añade quién envió cada mensaje; coincide con el «chat history details» del audio. Lo de una memoria de unas 6 horas lo dice un asistente (paráfrasis); no está contrastado.
- **8895479** y **9540968** «Generador de códigos QR» (Leídas): QR hacia un flujo, con selector de flujo. Coincide con el audio.
- **9524576** (secuencias de mensajes, Leída) y **9834337** (inactividad de MasterShop, Leída, seguimientos a 20 min, 2 h y 23 h): el audio recomienda dos o tres mensajes de inactividad y no pasar de 24 horas; es coherente con el límite de 23 h, pero el puntaje de WhatsApp no figura en esos artículos.
- Reprogramar contacto y la plantilla e-commerce versión 2: **No contrastado**; no se encontró artículo sobre ellos en las coberturas ni en las síntesis.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Buscar flujos o desencadenadores con «borrar información de usuario»: comprobar sus condiciones, a quién afectan (también contactos antiguos) y si se probaron antes de activarse [09:18-14:46].
- Revisar si el bot responde a cada mensaje cuando el usuario escribe a pedazos; si se usa un bloque de agrupación, comprobar que limpia etiquetas y campos al final y que la espera no retrasa demasiado la respuesta [26:22-49:20].
- En los seguimientos tardíos (por ejemplo, a 23 horas), comprobar si la IA recibe el historial («chat history details») o si saluda desde cero [54:41].
- Contar los mensajes de inactividad activos y buscar flujos o disparadores duplicados de plantillas antiguas, por el riesgo de avisos de spam de WhatsApp [63:55-67:43].
- Comprobar que el disparador de reprogramación guarda la fecha y crea la tarea cuando el cliente pide que le escriban otro día [57:49].
- Si hay pedidos de Shopify, comprobar que el asistente que los atiende conoce esos productos [70:44].
- Nada de esto está comprobado en una cuenta real.
