# PASO 5 - Configura tu Mensaje de Bienvenida

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=rfykFPvtCMw |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-10-22 · 3:16 |
| Tarea | T-20261028-14 (ronda R-20261028-07) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 196 segmentos del subtítulo crudo, fusionados en 5 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos. El audio no nombra LucidBot; en el mensaje de ejemplo sale «Hola, bienvenido a Lucy». El título dice *PASO 5*, pero el audio lo presenta como «la segunda parte de la configuración básica». Forma parte de una serie sobre una plantilla con la carpeta del «asistente estándar». Varias indicaciones dependen de la pantalla («acá», «Desde acá») |

## Qué explica (según el audio)
- **[00:00-00:19] Por qué importa**: la bienvenida es clave porque «hay personas que tienen tu número de teléfono y de pronto ni saben de qué se trata tu empresa»; cada empresa define aquí sus características (paráfrasis).
- **[00:19-00:41] Dónde está**: flujos de trabajo, carpeta de asistente estándar, carpeta de automatizaciones y ahí el mensaje de bienvenida. Si no dice en qué carpeta entrar, la ruta se indica en la parte superior del video (paráfrasis).
- **[00:41-01:14] Contenido del flujo**: un mensaje de voz explicativo, imágenes, videos y por último un texto. El texto debe resumir lo que hace la empresa, porque hay quien no puede escuchar el audio, y cerrar con «una pregunta que sea un llamado a la acción» (cita parcial).
- **[01:14-01:31] Paso de OpenAI**: dentro del paso «Open AI», abajo está el texto «Hola, quiero más información.» Sirve para que «no hayan variables que dependan del usuario» (cita parcial), porque el usuario puede llegar con buenos días o buenas tardes, y así siempre llega el mismo mensaje (paráfrasis).
- **[01:31-02:14] Texto propio**: donde dice «coloca aquí tu mensaje de bienvenida personalizado» se borra y se escribe el mensaje propio con una pregunta. El ejemplo pregunta «desde qué ciudad nos escribes», para no vender de forma directa ni agendar de entrada, sino hacer que el usuario se sienta atendido primero; luego se pulsa continuar (paráfrasis).
- **[02:14-02:28] Cambiar multimedia**: clic en el elemento, clic en «el multimedia» y se elige el archivo nuevo; así se cambian audio, imagen y texto (paráfrasis).
- **[02:28-02:50] Quitar elementos**: si algo no se usa, se borra poniendo el cursor encima. Después hay que «hacer la conexión de vuelta» (cita parcial), arrastrando desde el paso anterior hasta el siguiente, para que se envíen audio, imagen y texto.
- **[02:50-03:13] Procesamiento de respuesta**: este flujo aparece en muchos flujos; toma el texto y, según la configuración, lo divide en varios párrafos o lo envía en uno solo. Se hizo único para no repetirlo en cada flujo (paráfrasis).
- **[03:13-03:16] Cierre**: con el mensaje de bienvenida termina la segunda parte de la configuración (paráfrasis).

## Pendiente de revisión visual
La ruta exacta de carpetas en pantalla, cómo es el paso «Open AI» y dónde está el texto «Hola, quiero más información.», el editor del mensaje y el botón continuar, cómo se cambia el archivo multimedia, cómo se borra un paso y se reconecta, y qué ajuste decide si el texto se divide en párrafos. Tampoco se sabe qué hace exactamente el paso de OpenAI con ese texto fijo (el audio solo da el motivo).

## Relación con la documentación
- Artículos 8908691 *Cómo configurar el mensaje de bienvenida* (Leída) y 8901122 *Cómo configurar un mensaje de bienvenida para Messenger* (Leída): tratan la bienvenida nativa de Messenger (8901122 dice que solo Messenger la admite). **No es el mismo tema**: el video configura un flujo de bienvenida dentro de una plantilla, no la función de Messenger.
- Artículo 9528271 *Agregar una nota de voz o audio al flujo* (R2-35; Localizada en la síntesis, Leída según la cobertura del 2026-10-27): el audio se añade como mp3 comprimido desde Archivo > Audio. Relacionado con la nota de voz del flujo; el video no habla de formato ni tamaño.
- R2-64, 10258260 *Cómo funciona el flujo del asistente principal* (Leída): describe el flujo principal de las plantillas e-commerce con varias IA. Es de la misma familia de plantillas, pero no trata el mensaje de bienvenida.
- Flujo de procesamiento de respuesta (división en párrafos) y carpetas «asistente estándar» y «automatizaciones»: **No contrastado**. No aparecen en las coberturas ni en las síntesis.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar que el mensaje de bienvenida de cada bot no conserve el texto de ejemplo de la plantilla y que termine con una pregunta.
- Tras borrar pasos del flujo, comprobar que no queden pasos sin conectar que corten la bienvenida.
- Revisar el ajuste de división en párrafos del flujo compartido, porque afecta a todas las respuestas.
- Nada de esto está comprobado en una cuenta real.
