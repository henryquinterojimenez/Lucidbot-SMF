# Curso Básico de LucidBot con Luis Molina | Capítulo 3 (más ítems de flujo, pruebas, inactividad y disparador de datos)

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=2GXEkvGrmfY |
| Capítulo y título | Capítulo 3 · «🎓 Curso Básico de LucidBot con Luis Molina \| Capitulo 3🤖» |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha de publicación no consultada en esta tarea |
| Duración | 1:07:20 |
| Tarea | T-20261025-32 (ronda R-20261025-05) |
| Cobertura | **Transcripción leída completa, 00:12-64:46** (subtítulos automáticos en español, 3112 segmentos; último texto: despedida y «[música]» tras 64:46; el resto hasta 67:20 sin texto). **Revisión visual: ninguna; no se marca como visto.** Transcripción en `estudio-videos/cache/2GXEkvGrmfY.es.limpio.md` |
| Limitaciones | Subtítulos automáticos con errores («Lucit Bot/Lucit Sales», «Open/X», «Grock», «Dropy», «UIP bot», «NHN» = n8n probablemente, «CCO» dudoso). Casi todo se muestra en pantalla. Algunas marcas de tiempo son aproximadas (bloques de 120 s). No se oyen datos sensibles; en la demostración el ponente dicta un nombre y una ciudad de ejemplo (no se reproducen). Contenido de finales de octubre de 2025; ya hay menciones a «B3 Pro / Lucid Sales» |

## Qué explica (según el audio)

### Repaso y ítems de flujo
- **[00:12-02:12] Repaso.** Clase 1: plataforma. Clase 2: creación de flujos, mensajes, acciones, condiciones. Hoy: más ítems de flujo y pruebas del bot. Se parte del bot de práctica del capítulo 2 (borrar memoria, fotos, inactividad, flujo con IA con ramas según audio, imagen y texto).
- **[02:12-04:12] Enviar correo electrónico.** El ítem usa la integración de correo conectada en Ajustes > Canales > Email; con Gmail hace falta una clave de aplicación de Google (nivel avanzado); campos de asunto, remitente y cuerpo; úsalo p. ej. para confirmar pedidos [02:12-04:12].
- **[04:12-10:15] Dividir tráfico.** Reparte por probabilidad (p. ej. 50/50). Ejemplo: probar OpenAI frente a xAI con una etiqueta por rama y una condición al inicio que, si la etiqueta ya existe, mantiene al cliente con el mismo modelo; el ponente la describe como la función «como más rara» y lo usa solo de ejemplo. También sirve para variar imágenes (fondo negro o blanco) en el mismo flujo.
- **[10:15-12:15] Tiempos de espera.** Evitan que la imagen llegue después del texto en WhatsApp, porque la imagen pesa más (en el WebChat no hay problema). Se pone p. ej. 2 segundos; lo usa la arquitectura B3 para ordenar mensajes iniciales [12:15].
- **[12:15-14:15] Páginas de inicio** (landing pages en HTML dentro de LucidBot; se mostrarán más adelante, incluido un ejemplo de ruleta) y **añadir notas** (nota interna del constructor, el bot no la usa).

### Disparadores (testimonios) y pruebas seguras
- **[14:15-18:15] Disparador de testimonios.** Nombre «testimonio», «se activa cuando el usuario solicita testimonios», flujo que activa; con producto, variar la instrucción por producto. **En el disparador no se escribe mensaje**, solo el flujo [14:15-16:15]. Prueba: la IA lo activó con una frase que no decía «testimonio» («qué comenta la gente»), porque interpreta la intención.
- **[16:15-20:18] Probar cambios sin afectar ventas.** Advierte que un prompt nuevo agresivo puede bajar ventas si falla. Propone una **condición al inicio del flujo por número de teléfono de prueba**: si el contacto contiene ese número va a un OpenAI duplicado con las reglas nuevas; si no, al OpenAI normal. Con el bot sin WhatsApp conectado se prueba en el WebChat como siempre. En pregunta del público: antes de cambiar el prompt, **guardar copia/backup duplicando el agente** [10:15].

### Mensajes de inactividad con IA
- **[20:18-24:18] Mensaje de inactividad con IA.** El mensaje de texto fijo se repite igual (molesto); se mejora con un flujo con OpenAI que recibe el historial del chat con una variable del sistema (el audio la dice como «chat history details», con dos llaves) y un prompt de objetivo ((paráfrasis; el audio dice «generar un mensaje de actividad para atraer la atención del usuario sobre el producto de interés») generar un mensaje de inactividad sobre el producto de interés). Opción **«recordar conversación» = sí** para que el agente principal sepa lo que se envió. Memoria de OpenAI: «aproximadamente 6 a 8 horas», luego queda en cero (dato del ponente, sin verificar).
- **[24:18-28:20] Imagen según la respuesta.** Condición sobre el campo `respuesta` (contiene «M4») para enviar una imagen, un tiempo de espera de 2 s y luego el texto; botón de **auto-organizar** nodos.
- **[28:20-30:21] Secuencias.** Tiempos acumulados desde el punto cero; en esta plantilla se mencionan «30 minutos, 4 horas y 23 horas» como tres mensajes (23 h por el límite de 24 h de la API). Se pueden poner los que se quiera, pero avisa del riesgo: si el cliente bloquea, **baja la calificación de la cuenta de WhatsApp Business**.
- **[30:21-34:23] Salida para el cliente.** Dos formas: disparador «sin interés» o un botón en el mensaje de inactividad que añade la etiqueta «cliente no interesado». Se añade al inicio del flujo de inactividad una condición «etiqueta no es cliente no interesado», **y el paso inicial debe ser esa condición** (si queda detrás del paso inicial, no hace nada). En la prueba, tras pulsar el botón, el reenvío del flujo ya no llegó.
- **[32:21, chat]** Un asistente nota que solo se envía un mensaje de inactividad. Respuesta: en una actualización (al añadir xAI) la plantilla B3 tuvo un error: las condiciones de los tres mensajes decían «mensaje inactividad uno»; recomienda instalar solo la actualización, no la plantilla completa, porque se pierden las plantillas de WhatsApp de estados de pedido.
- **[34:23-36:24] Fuera de 24 h.** Pasadas 24 h solo se envía **plantilla de WhatsApp**, no texto ni imagen libre. Crear «inactividad uno» y «dos».
- **[36:24-40:26] Crear plantilla de WhatsApp (explicación).** Ajustes > Canales > WhatsApp > Gestionar > Plantilla de mensaje > Añadir: tipos (imagen, video, archivo, carrusel, solo texto), variables con dos llaves y número en secuencia, con un ejemplo por variable; imagen de muestra en JPG o PNG de **menos de 5 MB**; categoría **Utilidad** (pedido o cuenta existente) frente a **Marketing** (promoción), la decide Meta según el contexto aunque se elija otra; idioma; nombre sin tildes, sin números y sin espacios (guion bajo permitido). Aprobación más rápida con API; con WhatsApp Business app puede tardar 24-48 h. También se puede crear en Meta Business.
- **[40:26-46:28] Contexto de una plantilla.** El agente no sabe que la plantilla se envió. Se añade tras ella una acción OpenAI de **contexto** (sin enviar mensaje, porque fuera de 24 h no se puede; el cliente responderá al flujo de respaldo). Ejemplo con descuento: usar un **código ficticio** (p. ej. «LucidBot 20») y reglas en el prompt para que solo se conceda a quien lo mencione; si la IA decide sola, cualquiera consigue descuentos y no puede contradecirse. Esto sirve tanto en el mensaje de inactividad como en anuncios o publicaciones («escríbeme y pide el código»). Añade la regla de que el bot **no muestre el código** [50:39].
- **[46:28-48:30] Dos secuencias.** Menos de 24 h (10 min en la prueba; el mínimo recomendado es 30 min) y más de 24 h (24 h + 10 min, porque se suman). Para que no se repita cada vez que el cliente escribe, añadir etiqueta «recordatorio uno» y condición «no tiene cliente no interesado **o** recordatorio uno» (el campo muestra «and» pero actúa como «o», según el ponente) [48:30].
- **[48:30-50:39] Plantilla con botón.** El botón se conecta a la acción de contexto y luego a «iniciar flujo» del flujo con IA; así la IA continúa la venta.

### Disparador de confirmación de datos
- **[50:39-56:45] Guardar datos con un disparador.** Hay una forma básica: disparador «confirmación de datos», se activa «cuando el usuario responde afirmativamente a la pregunta…» (conviene poner la pregunta exacta); a la izquierda el dato **tal como se pide** («nombre», «correo de Gmail»), que la IA busca en la conversación; a la derecha el campo donde se guarda (nombre, apellido, teléfono…). Si falta el campo, se crea en Flujos de trabajo > campos (ej. «barrio»; la B3 guarda el barrio dentro de la dirección). Lo importante es el texto de la izquierda; la IA no sabe qué hay en el campo de la derecha. Ejemplo de error: guardó la ciudad en el campo del barrio, y solo el primer nombre porque no mapeó «nombre completo» [58:45-60:45].
- **[56:45-58:45] Catálogo.** Mismo patrón que el disparador de fotos: «se activa cuando el usuario solicita el catálogo». Se vio en «ver acciones ejecutadas» que el disparador de catálogo se activó.

### Preguntas del público y respuestas
- **[08:15]** Cómo ver acciones de la prueba: la etiqueta se ve en la bandeja (respuesta del ponente; no es pregunta).
- **[10:15-12:15]** ¿Cómo personalizar cómo atiende el asistente de B3? Respuesta: en el centro de IA se edita el prompt (delicado; hacer backup); en Lucid Sales hay un apartado de «reglas para responder» que el bot siempre toma en cuenta.
- **[28:20-30:21]** ¿Se puede subir con una transportadora según el departamento? Respuesta: no es opción actual; se piensan estrategias, no a corto plazo.
- **[28:20-30:21]** ¿Hasta cuántos mensajes de inactividad? Respuesta: los que quiera, con cuidado por el bloqueo.
- **[30:21-32:21]** Mensajes de inactividad: solo llega uno (ver arriba el error de plantilla).
- **[32:21-36:24]** Trackeo de campañas / métricas: se está trabajando; las métricas deben estar listas antes de Facebook Ads (conversión, ventas, ganancia real); buscador y filtros a punto de salir («ya están a nada de salir», según el audio); sin fecha. Dice que B3 Pro es la misma B3 con actualizaciones.
- **[40:26]** ¿Cuándo está la integración con n8n («NHN»)? Respuesta: ya se puede integrar sin nativa mediante webhook o solicitud API con JSON; el rastreo vía Lucid Sales será más completo.
- **[40:26-44:27]** Duda sobre qué agente usa B3: pide llevar esas dudas al espacio de B3/Lucid Sales (otro canal de la comunidad, nombre dudoso en el subtítulo).
- **[44:27-46:28]** ¿Se puede disparar un flujo o solo palabras clave? Respuesta: con disparador (no palabra clave). Diferencia: la palabra clave repite exactamente el mismo mensaje; el disparador interpreta la intención. Lucid Sales es «B3 y superiores»; no escalarán más allá de B3.
- **[48:30-50:39]** Botón con el código de 20 % en la plantilla (explicado arriba).
- **[56:45-58:45]** ¿Cómo enviar una plantilla de Facebook 15 días después de la entrega? Respuesta: los estados de pedido se envían por el WhatsApp que dejó el cliente, nunca por Facebook; por API de Facebook solo se permiten 7 días; con integración B3, cambiar la plantilla de «entregado» y usar un tiempo de espera (p. ej. 2 días).
- **[60:45-62:45]** ¿Hasta cuántos artículos distintos se pueden vender? Respuesta (cifras de prueba, sin verificar): GPT 4 mini ~60-80 productos, pero no 80 disparadores de fotos; 4.1 mini ~300-350; 5 mini 500-600; Grok 4 Reasoning probado con ~800 productos sin problemas («como si no ha pasado nada», según el audio). Para muchos productos, la próxima clase muestra disparadores inteligentes.
- **[62:45-64:46]** B2 y Dropi: no hay actualización de pedido, hay que cancelar y volver a subir; se corrige el precio en el campo «productos Dropi» (por país) y se reenvía el flujo. Recomienda Grok: más económico y fluido (ya incorporado en B3 Pro / Lucid Sales); el «5 mini» toma las reglas demasiado literal («saluda siempre» lo repite en cada mensaje).
- **[64:46]** Cierre: la siguiente clase trata de «disparadores inteligentes» que identifican el producto o servicio en la conversación.

## Pendiente de revisión visual
- Aspecto del ítem «dividir tráfico», del auto-organizar y de la lista de ítems.
- Formulario de plantilla de WhatsApp (campos, botones, avisos de categoría) y de Ajustes > Canales > Email.
- Pantalla del disparador de «confirmación de datos» (columna izquierda y derecha) y la lista de campos.
- Dónde se ve exactamente la variable del historial del chat y el nombre real del campo de sistema.
- La condición con «y/o» de etiquetas.

## Relación con la documentación
Ids de `conocimiento/lucidbot/cobertura-2026-10-25.md`:
- **H-9816613**, **H-9566054**, **H-9834930**: crear y enviar plantillas de WhatsApp (utilidad y marketing, variables, ejemplos, sincronizar). Coincide en categorías y variables; el audio añade el límite de 5 MB de la imagen de muestra, la regla del nombre y los tiempos de aprobación.
- **H-9524576** y **H-9834337**: secuencias e inactividad de MasterShop. Coinciden en 20-30 min, 2-4 h y 23-24 h; el audio da 30 min / 4 h / 23 h para B3 (diferente de los 20 min / 2 h / 23 h de MasterShop).
- **H-8903349**, **H-9509022**, **H-9518727**, **H-9592523**: fuera de 24 h solo plantilla; coincide [34:23].
- **H-9528255**: pausa y simular escritura (tiempo de espera); la ficha del capítulo no lo cubre, el audio sí [10:15-12:15].
- **H-8899646** y hallazgo 4 de §3: modo desarrollo; el audio propone otra forma de probar (condición por número de teléfono).
- Hallazgo 11 de §3 sobre los tiempos de inactividad y sobre el error de plantilla [32:21].
- **H-9554741**: exportación de contactos (los datos guardados por el disparador de datos).
- Nada comprobado en una cuenta real.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- Inactividad: comprobar que existe una **salida** (etiqueta «no interesado» y condición que la respeta) y que el paso inicial del flujo es esa condición. Sin eso se pueden perder clientes por bloqueo [30:21-32:21].
- Revisar la **plantilla instalada**: la condición de cada mensaje de inactividad debe apuntar a su propia etiqueta (error de plantilla tras añadir xAI) [32:21].
- Tiempos de inactividad: comprobar los reales frente al límite de 24 h y que, pasadas 24 h, se use plantilla (no texto libre) [34:23].
- Si una plantilla se envía fuera del flujo del agente, verificar que existe la acción de **contexto** y que la IA no revela códigos de descuento [40:26-50:39].
- Descuentos: buscar si la IA puede conceder descuentos sin un código controlado en el prompt [42:26].
- Plantillas de WhatsApp: categoría real asignada por Meta (utilidad frente a marketing) y su efecto en costos [38:25].
- Disparadores de datos: revisar el mapeo (texto izquierdo frente a campo derecho), el uso de «nombre completo» y que no se mezclen campos (ciudad guardada en barrio) [54:40-60:45].
- Cantidad de productos frente a disparadores y modelo; con muchos productos, el diseño de disparadores se tratará en el capítulo siguiente [60:45].
- Cambios de prompt: ¿hay copia/backup y un entorno de prueba (número de teléfono interno) antes de cambiar el bot real? [10:15, 16:15]
- Flujos del tipo «dividir tráfico»: comprobar si hay pruebas A/B activas y si el reparto está registrado con etiqueta [04:12].

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. Duración: **1:07:20**. **Instantes vistos (6):** 05:00, 15:30, 38:00, 49:33, 52:03 y 55:03. Son fotogramas sueltos; el resto no se ha visto.
- **05:00 y 52:03, flujo «Flujo con IA»:** «Condición #1» con las reglas «Tipo del Último mensaje Es Audio», «… Es Imagen» y la salida «El usuario no cumple ninguna de estas condiciones»; para imagen, «Establecer Campo Personalizado» `IMAGEN = {{last_input}}` seguido de la acción OpenAI «Analizar imagen»; para audio, OpenAI «Convertir texto a voz»; hay un bloque **«Dividir Tráfico»** en el lienzo (no se vio su configuración).
- **15:30, Disparadores IA > «Add New»:** campos «Nombre», «¿Qué hace este disparador?», «¿Qué datos recopilar?» (con «Añadir Nuevo»), «¿Qué flujo se desencadena?» y «¿Qué mensaje se envía?».
- **38:00, formulario de plantilla de WhatsApp:** «Nombre» (con contador hasta 512), «Idioma», **«Categoría»** (Marketing: «Envía promociones o información sobre tus productos, servicios o negocio») y «Pie de página de la plantilla»; vista previa a la derecha con «Subir imagen» y «+ Añadir Botón».
- **49:33:** lista de flujos con columnas Estado, Bandeja de Entrada y Modificado. **55:03:** página «Campos Personalizados» (Nombre, Tipo, Bandeja de Entrada) y botón «Nueva Carpeta».
- **Sigue sin verse:** la configuración de «Dividir Tráfico», Ajustes > Canales > Email, la condición con «y/o» de etiquetas y la variable del historial del chat.
