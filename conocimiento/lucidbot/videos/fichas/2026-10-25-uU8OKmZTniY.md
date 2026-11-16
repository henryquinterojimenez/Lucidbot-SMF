# Curso Básico de LucidBot con Luis Molina | Capítulo 6 (lectura de imágenes, comprobantes de pago, CRM y permisos)

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=uU8OKmZTniY |
| Capítulo y título | Capítulo 6 · «🎓 Curso Básico de LucidBot con Luis Molina \| Capitulo 6 🤖» |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha de publicación no consultada en esta tarea |
| Duración | 1:01:50 |
| Tarea | T-20261025-32 (ronda R-20261025-05) |
| Cobertura | **Transcripción leída completa, 02:23-58:55+** (subtítulos automáticos en español, 2746 segmentos; el texto termina con la despedida y «[música]» poco después de 58:55; el resto hasta 61:50 sin texto). **Revisión visual: ninguna; no se marca como visto.** Transcripción en `estudio-videos/cache/uU8OKmZTniY.es.limpio.md` |
| Limitaciones | Subtítulos automáticos con errores («Lucit/UIT Sales», «Dropy», «nanobanana», «Jason»). Casi todo es demostración en pantalla; las cifras del comprobante de ejemplo se oyen de forma poco clara (no se reproducen). Se oyen nombres de pila de asistentes y de compañeros (no se reproducen) y un nombre de cliente ficticio. No se oye ningún dato sensible real. Contenido de finales de octubre de 2025 |

## Qué explica (según el audio)

### Repaso
- **[02:23-04:23] Recuento.** Clase 1 onboarding; 2 flujos sin prompts; después prompts, disparadores y un asistente sencillo; la clase 5, prompts de guardado de datos y de último producto. Hoy: prompt de **lectura de imágenes**, pedido por el público por WhatsApp.

### Lectura de imágenes
- **[04:23-06:23] Estructura de la trampa.** El asistente principal «es ciego y mudo», por eso hay ramas: si el último mensaje es audio se convierte; si es imagen se analiza. Pasos: (1) acción «establecer campo personalizado» que guarda `last input` (la URL de la imagen) en un campo «imagen» (solo la imagen; si es un video, que el bot responda que no puede verlo); (2) acción OpenAI en modo **«analizar imagen»**, con el campo de la imagen, un prompt y un modelo.
- **[06:23-08:25] Elección del modelo.** Empezar con «4 mini»; subir a «4.1 mini» o «5 mini» si no basta; «4.1» solo para casos muy complejos (un profesor que resuelve problemas de matemáticas a partir de una foto). **Para usar un modelo «5» hace falta la cuenta de OpenAI verificada** (hay tutoriales en la plataforma).
- **[08:25-10:25] Prompt de lectura.** Objetivo, en paráfrasis (el prompt se ve en pantalla; el audio dice «Tu objetivo es conseguir … en la imagen, la referencia escrita»): leer la referencia escrita en la imagen; «arriba a la derecha» es solo un ejemplo hablado (el lugar depende de cómo cada negocio ponga la referencia: abajo a la izquierda, etc.), con ejemplos del formato de referencia («Adidas 001», «Nike 001»). Para el ejemplo generó una imagen con una herramienta de Google (cita «nanobanana», con suscripción a Gemini Pro; el audio dice que le salió al centro, no arriba). La primera prueba devolvió la referencia correcta.
- **[10:25-14:28] Dos formas de encadenar.** (a) La antigua (B1/B2): un OpenAI que analiza y otro que responde; (b) la actual: el análisis guarda su resultado y **el asistente principal lo recibe como si fuera el mensaje del cliente**: condición «tipo de último mensaje es imagen» → rama de análisis; rama «no» → guardar el texto del cliente en otro campo («pregunta»). El asistente principal lee el campo «pregunta» (con el texto o con la salida del análisis), así **no hay dos prompts «pensando»**. Ejemplo de salida, en paráfrasis: pedir información sobre la referencia 035 [12:26].
- **[16:29-18:30] Prueba y falla del proveedor.** Primera prueba sin respuesta: el flujo estaba bien y OpenAI estaba caído en ese momento; el ponente recomienda mirar la **página de estado de OpenAI** (status.openai.com) cuando un flujo falla. Las plantillas de LucidBot trabajan con dos IA (xAI y OpenAI) por si una cae. Tras reintentar, el bot responde con la información del producto.
- **[18:30-20:30] Prompt genérico y variantes.** Cada plantilla trae un prompt de reconocimiento de imagen **genérico**; cada negocio lo hace específico: referencia, color de camiseta o pantalón, tipo de obra (entradas de teatro). Sirve para cualquier nicho.

### Comprobantes de pago
- **[20:30-24:31] Prompt de comprobante.** Otro objetivo, en paráfrasis: hacer un resumen del comprobante de pago, con un formato de salida (nombre del cliente, monto, fecha, banco). En la prueba el banco no se pudo leer porque la captura no lo mostraba; el modelo transcribe lo que aparece (si dice «Nequi», saldrá «Nequi»). Primera lectura de la fecha dio un valor extraño.
- **[24:31-26:31] No automatizar la aprobación.** El ponente aclara que **no se puede asegurar que el comprobante sea real**, y que no se debe decir al bot «si parece real, haz el envío»: lo mejor es un disparador que **notifique a un humano** y transfiera la conversación.
- **[24:31-30:32] Disparador «comprobante de pago».** Mensaje al cliente («gracias, facturación lo comprobará»); acciones: **transferir a humano** (para no gastar tokens), **notificar a administradores** (llega al correo o al Messenger de Facebook según el inicio de sesión; la notificación por WhatsApp se verá más adelante) y **asignar la conversación** a una persona. El disparador «se activa cuando el usuario envía un resumen de pago» y se añade en las herramientas del agente [26:31-28:31]. En la prueba se activó, asignó la conversación y mostró el mensaje de espera [28:31-30:32]. Dice que es una de las funciones más pedidas.
- **[30:32-32:35] Por qué el CRM.** Filtrar solo por asignado mezcla comprobantes con garantías y novedades; para eso se usa el pipeline. Tres tipos: centro de **oportunidades** (con montos y analítica de ganado/perdido), de **soporte** (solo tarjetas) y **custom** (como soporte con otro nombre).
- **[32:35-36:49] Pipeline «comprobantes de pago».** Etapas: «comprobante recibido», «comprobante revisado», «pendiente por enviar». Parte automática (recibir y notificar) y parte manual (revisar y avisar al cliente). Crea campos personalizados «banco transferencia» y «monto transferido» (texto), los añade al disparador (a la izquierda con IA, a la derecha el campo), y usa la acción «**agregar contacto al pipeline**» con nombre de oportunidad (nombre, monto, banco) y valor (total a pagar). Prueba: apareció la tarjeta con monto y banco; desde la tarjeta se salta al chat y se puede responder [36:49-38:49]. Sugiere guardar también el producto y usarlo en el nombre de la oportunidad.
- **[38:49-40:50] Subir pedido.** Con B2 (sin subida previa) se puede automatizar la subida a Dropi cuando se mueve la tarjeta; con **B3 / Lucid Sales** no se sube automáticamente porque el pedido ya está dentro de Lucid Sales: se sube desde allí. Menciona plantillas de la tienda (Lucid Boys para voces, Dropi, otros) que dejan un flujo para subir pedidos [40:50].
- **[40:50-46:51] Desencadenadores del CRM.** Herramientas > Desencadenadores y acciones: «oportunidad/ticket movido de etapa» (en el pipeline y la etapa «comprobante revisado») → añadir etiqueta (ej. «calm») + iniciar un flujo; en el flujo, un OpenAI de **contexto** (mensaje de usuario controlado, respuesta guardada) para que el asistente sepa que se envió «ya revisamos tu comprobante». Un mensaje enviado sin pasar por una IA **no existe para el bot**. Advierte que **hay que activar el desencadenador** (interruptor) [42:50]. La asignación de bot se hace en el flujo, no desde el desencadenador [44:51]. También se puede iniciar el flujo de subida a Dropi al mover la tarjeta. Prueba: la etiqueta se aplicó y se envió el mensaje [44:51-46:51].
- **[46:51-48:53] Acciones de pipeline.** Agregar contacto (si no existe), mover entre etapas, cambiar el valor de la oportunidad (p. ej. tras un upsell), asignar administrador (la asignación de la bandeja y la del pipeline son **distintas**: hay que asignar en ambas), cambiar estado (abierto, ganado, perdido; «perdido» también sirve para devoluciones y calcular el costo del flete [48:53]), cambiar prioridad (ej. citas con menos de 2 días), cambiar fecha de vencimiento (campos personalizados con fechas: de contacto, de datos guardados, de reprogramación) [50:54].
- **[50:54-54:55] Filtros y analíticas del CRM.** Búsqueda por nombre; filtros por administrador asignado, estado, prioridad, valor (rangos), fechas de creación, actualización, ganado, perdido, cambio de estado y de etapa (la interfaz de fechas aún sale en alemán; trabajan en el español). Orden de las tarjetas. **Analíticas**: el total «ganado» y el «perdido» vienen por separado (no resta uno al otro) y solo si la tarjeta tiene valor y estado cambiado. Prefiere hacerlo en un flujo y no en el desencadenador, para añadir esperas y mensajes (gusto personal).
- **[54:55-58:55] Permisos de administradores.** Ajustes > Administradores: por persona se pueden apagar reportes/analíticas, flujos, contactos (con la opción «administrar solo conversaciones asignadas»), ver información de leads (para que no se lleven los datos y vendan por fuera), retransmisiones (mensajes masivos) y e-commerce. Se genera un enlace para que la persona entre. También quitar a un asesor del CRM para que no vea que se miden sus tarjetas abiertas. Los superadministradores ven todo.
- **[56:55-58:55] E-commerce externo.** Catálogo tipo WhatsApp Business: no se recomienda porque el bot no tiene esa información y hay que programar dos veces.

### Preguntas del público y respuestas
- **[26:31-28:31]** ¿Cuál es la ruta de la plantilla para organizar esta configuración o ya viene integrada? Respuesta: ya viene en la B3 de Lucid Sales; solo hay que configurarla; la comunidad y los cursos están en Skool.
- **[28:31-30:32]** ¿Cómo enviar a Meta la información de ventas por WhatsApp para que suba la métrica? Respuesta: lo están trabajando; **quizá** esté listo «el jueves» con los lanzamientos de actualización; la aplicación debe pasar la revisión de Meta; en Lucid Sales hay un apartado «Meta» con la automatización (en verificación). «No me comprometo.»
- **[38:49-40:50]** ¿Se pueden poner etiquetas al mover tarjetas? Sí; se muestra con desencadenadores.
- **[56:55-58:55]** Pide feedback; la próxima clase es el lunes (editar imágenes y otros prompts). Los cursos forman parte de la **certificación** para vender implementaciones y asesorías.

## Pendiente de revisión visual
- Pantalla de la acción de análisis de imagen y sus campos; el icono o ruta para activar el desencadenador.
- Aspecto de la tarjeta del pipeline, sus filtros, los rangos de fecha (que salen en alemán) y las analíticas ganado/perdido.
- Pantalla de permisos de administradores (lista exacta de interruptores).
- Dónde se ve la asignación del pipeline frente a la de la bandeja.
- Página de estado de OpenAI (se menciona su dirección, no se ve en el audio).

## Relación con la documentación
Ids de `conocimiento/lucidbot/cobertura-2026-10-25.md`:
- **R1-17 / R1-18** (mapa de la bandeja, hallazgo 3 de §3), **H-8900800**, **H-8897705**: transferir a humano, asignar, notas; coinciden.
- **H-9000099** y **H-9509010**: añadir administradores con permisos limitados; este capítulo da la lista de interruptores por persona (reportes, flujos, contactos, solo conversaciones asignadas, información de leads, retransmisiones, e-commerce) y la advertencia de seguridad sobre filtración de datos. Hallazgo 14 de §3.
- **H-10847173** (artículo «Dominando el CRM…», Parcialmente revisada) y la ficha `2026-10-25-XwQdBZ_vgNA.md`: el CRM, etapa frente a estado, permisos. Este capítulo añade las acciones de pipeline y los filtros (fechas, valor), no cubiertos allí. Importante para la medición de ventas: el total ganado y el perdido se muestran por separado.
- **H-8895667** (Disparadores y Acciones): el desencadenador «oportunidad movida de etapa» no figura en lo leído; la lista de disparadores del artículo se vio incompleta.
- **H-9811152** y **H-10136038**/**H-10908328** [retirado del centro de ayuda el 2026-11-14; solo lectura de archivo]: subida de pedidos a MasterShop y Dropi; este capítulo aclara que con B3 (Lucid Sales) la subida no es automática desde el CRM.
- **H-9554741** y **H-9528184**: campos personalizados (banco, monto) usados por disparadores.
- Nada comprobado en una cuenta real.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- Flujo de comprobantes de pago: comprobar que **ningún disparador confirma o envía un pedido solo por leer un comprobante** y que existe una revisión humana con notificación, transferencia a humano y asignación [24:31-30:32].
- Lectura de imágenes: ver el modelo elegido, el campo donde se guarda la imagen, la rama «no es imagen» y el comportamiento con videos [04:23-14:28]; comprobar si el prompt de reconocimiento sigue siendo el genérico de la plantilla [18:30].
- Revisar que una rama que falla no deja al cliente sin respuesta (caída del proveedor): ¿hay modelo de respaldo? [16:29-18:30]
- Pipelines: uso de estado (abierto, ganado, perdido) con valor, para que las analíticas sean fiables; ganado y perdido van separados [50:54-54:55].
- Asignación doble (bandeja y pipeline) y permisos: revisar quién ve contactos, información de leads y retransmisiones; el riesgo de extracción de leads por asesores [54:55-56:55].
- Desencadenadores del CRM: ¿están activos? ¿envían mensajes con contexto de IA o mensajes que el bot desconoce? [42:50]
- Acciones sensibles que se disparan por mover una tarjeta (subir pedidos a Dropi, etiquetas): auditar quién puede mover tarjetas y qué sucede después [44:51-46:51].
- Campos de comprobante (banco, monto) como texto, no numérico, lo que limita sumas y filtros por valor [34:35].
- Dato de roadmap dicho en directo: sincronización de métricas con Meta «quizá el jueves»; no asumir que existe [28:31].

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. Duración: **1:01:50**. **Instantes vistos (4):** 34:02, 47:33, 52:13 y 56:43. Son fotogramas sueltos; el resto no se ha visto. No se transcriben nombres de personas.
- **34:02, flujo «Comprobante de pago»:** la acción **«Transferir conversación a humano»** tiene una casilla **«Notificar a Administradores»**; le sigue «Asignar conversación a un administrador» y la acción «Pipelines» con «Agregar contacto al pipeline» (Pipeline, Nombre de la Oportunidad, Valor, Descripción, Administradores asignados, Prioridad).
- **47:33, acción «Pipelines»:** opciones Agregar contacto al pipeline · Mover el contacto a una etapa · Cambiar valor de la oportunidad · Asignar a administradores · Cambiar estado · Cambiar prioridad · Cambiar fecha de vencimiento.
- **52:13, tablero del pipeline:** columnas por etapa («Comprobante Recibido», «Comprobante Revisado», «Pedido enviado»), botones Buscar, **Filtro**, Sort, **Analíticas** y Ajustes; tarjeta con contacto, valor, número de oportunidad y una bandera.
- **56:43, Ajustes > Administradores > «Añadir Nuevo», permisos:** Super Administrador · Analíticas · Flujos · Contactos / Bandeja de Entrada · Ver email y teléfono de contactos · Retransmisiones · Ecommerce. La tabla de administradores tiene una columna **«Notificaciones»** (un valor visible «Desactivado»).
- **Interés para Mi Futuro:** las notificaciones parecen configurarse **por administrador**, y la transferencia a humano puede avisar a los administradores con su propia casilla. Los flujos de prueba no deben marcarla. No se vio cómo se crean los **equipos**. Visto en un video, no comprobado en la cuenta.
- **Sigue sin verse:** la acción de análisis de imagen, los rangos de fecha del filtro y la página de estado de OpenAI.
