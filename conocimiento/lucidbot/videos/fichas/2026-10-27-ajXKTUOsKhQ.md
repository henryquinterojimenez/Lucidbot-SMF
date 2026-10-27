# Cómo enviar un mensaje inicial de tu producto

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=ajXKTUOsKhQ |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-10-24 · 5:27 |
| Tarea | T-20261027-07 (ronda R-20261027-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 267 segmentos del subtítulo crudo, fusionados en 8 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; el nombre de la plataforma sale como «lucid Bot» y el panel como «panel.lcd bot.co». Sin puntuación. La carpeta se transcribe como «propy» y luego «dropy»; que se refiera a Dropi es una interpretación. El audio no nombra MasterShop. Contenido de octubre de 2024 |

## Qué explica (según el audio)
- **[00:00-00:29] Alcance**: «esto es válido solo si estás promocionando un solo producto hay otro video que explica cómo configurarlo para múltiples productos».
- **[00:29-00:58] Flujo de ejemplo**: «dirijámonos a flujos de trabajo y luego a la carpeta propy»; la plantilla trae un mensaje inicial de ejemplo que se edita (paráfrasis).
- **[00:58-01:16] Acción de fecha**: «esa acción no la debes modificar lo que hace es guardar la fecha en la que se envió El primer mensaje del producto esta fecha la usaremos para enviar mensajes de inactividad».
- **[01:16-01:31] Etiqueta del producto**: «aquí deberás crear la etiqueta del producto por ejemplo si estás vendiendo jeans solo escribe jeans y dale enter»; se puede borrar la etiqueta de ejemplo (paráfrasis).
- **[01:31-01:58] Imágenes**: reemplazar, eliminar o añadir imágenes del producto con Añadir contenido (paráfrasis).
- **[01:58-02:36] Texto con IA**: en la sección de Open Ai, «Este es un prom que hemos creado para ti para que la guía escriba siempre un mensaje inicial diferente para tu cliente»; hay que ir al final del texto y «reemplaza la información del producto de ejemplo por la de tu propio producto», con «detalles importantes como el precio los beneficios y cualquier característica destacada». Luego se publica (paráfrasis).
- **[02:36-03:09] Flujo principal**: «ingresa a la sección de dropy entra en el flujo principal para editarlo elija la opción asistente y a ventas por mensaje dropy»; se usará una condición simple (paráfrasis).
- **[03:09-03:59] Condición**: se añade una condición al inicio; «la condición sería contacto existente es sí es decir si el contacto es existente se cumple la condición»; luego «conecta la condición que se cumple a la acción de Open Ai». Si el contacto ya existe, la IA vendedora toma la conversación (paráfrasis).
- **[03:59-04:52] Rama de contacto nuevo**: se añade una acción con «más opciones» e «iniciar otro flujo» que apunta al flujo del mensaje inicial; «ahora conecta la opción cuando no se cumple ninguna de las condiciones» a esa acción (paráfrasis y cita).
- **[04:52-05:12] Paso inicial**: «coloca el cursor sobre la condición sin hacer clic y luego Haz clic en la opción que parece un signo de Play esto hará que esa condición se convierta en El Paso inicial del flujo»; luego publicar.
- **[05:12-05:27] Pruebas**: «Recuerda que este mensaje inicial solo Se enviará a los contactos nuevos si quieres hacer pruebas y no te funcionan deberás borrar tu contacto y volver a intentarlo».

## Pendiente de revisión visual
El nombre real de la carpeta («propy» / «dropy») y del flujo principal, la ubicación del botón más y del menú de acciones, el aspecto de la condición «contacto existente», el icono de Play que fija el paso inicial y cómo se ven las conexiones entre condición, OpenAI e iniciar otro flujo. El audio dice «tal como lo muestra la imagen», pero no se ha visto.

## Relación con la documentación
- H-9814431 «Cómo enviar un mensaje inicial para un solo producto» (`cobertura-2026-10-25.md`, colección MasterShop, Leída, archivada 2026-05-13): edición de imágenes, texto y etiqueta del producto; acción que guarda la fecha del primer mensaje y alimenta la inactividad; condición «contacto existente es Sí» hacia OpenAI y mensaje inicial para el resto; solo contactos nuevos y borrar el contacto para probar. **Coincide** con el audio en todos esos puntos. **Diferencia**: el artículo sitúa la plantilla en la carpeta MasterShop; el audio habla de «propy» y «dropy».
- H-10136038 «Instalar plantillas Dropi» (Leída): instala Asistente de ventas IA desde la tienda; podría ser el origen de la carpeta del audio (interpretación, no confirmada).
- H-9834337 (Leída): la inactividad cuenta desde el mensaje inicial, lo que encaja con la acción que guarda la fecha.
- R2-64 «Cómo funciona el flujo del asistente principal» (`sintesis-flujos-integraciones-ia.md`, Leída): describe el flujo de asistente principal de las plantillas e-commerce; no habla del mensaje inicial.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Verificar que el flujo principal tenga la condición de contacto existente como paso inicial; si no, los contactos recurrentes podrían recibir otra vez el mensaje inicial.
- Revisar que la etiqueta de producto exista y que el texto del prompt tenga precio y características actualizados.
- Tener en cuenta en las pruebas que el mensaje inicial solo llega a contactos nuevos.
- Nada de esto está comprobado en una cuenta real.
