# Curso Básico de LucidBot con Luis Molina | Capítulo 4 (inactividad con descuento, feedback posventa y remarketing)

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=xzBXKSGKGK4 |
| Capítulo y título | Capítulo 4 · «🎓 Curso Básico de LucidBot con Luis Molina \| Capitulo 4 🤖» |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha de publicación no consultada en esta tarea |
| Duración | 1:04:40 |
| Tarea | T-20261025-32 (ronda R-20261025-05) |
| Cobertura | **Transcripción leída completa, 03:47-61:18+** (subtítulos automáticos en español, 2787 segmentos; último texto: despedida con «[música]» poco después de 61:18; el resto hasta 64:40 sin texto). **Revisión visual: ninguna; no se marca como visto.** Transcripción en `estudio-videos/cache/xzBXKSGKGK4.es.limpio.md` |
| Limitaciones | Subtítulos automáticos con errores («Lucit», «Open/X/XI», «Dropy», «Payeline» = pipeline, «PROM» = prompt, «6 Pro» probablemente B3 Pro). Casi todo es demostración en pantalla. El ponente se equivoca y corrige varias veces en directo (se anota abajo donde afecta). Marcas de tiempo aproximadas (bloques de 120 s). Se oyen nombres de pila de asistentes (no se reproducen). Sin datos sensibles. Contenido de finales de octubre de 2025; menciona que «hoy todavía siguen en festivo» (sin fecha) |

## Qué explica (según el audio)

### Repaso y mensaje de inactividad con descuento
- **[03:47-05:48] Repaso.** Clase 1 onboarding; clase 2 flujos; clase 3 mensajes de inactividad y prompts; hoy se refuerza qué se puede hacer en inactividad (descuentos, fotos, videos). Se parte del flujo con IA del curso (cerebro, ramas para audio e imagen).
- **[05:48-07:48] Estructura de tres mensajes.** Inactividad uno (a los 30 minutos), dos (p. ej. 4 horas, más información del producto) y tres (descuento, o un regalo como un PDF; decide cada negocio). Regla: todo lo que necesite contexto en la IA empieza con una **acción** del mismo proveedor que el asistente principal (OpenAI, xAI o Gemini).
- **[07:48-12:01] Acción de contexto con código de cupón.** Crear un flujo «inactividad tres» con una acción OpenAI cuyo **mensaje de usuario** es lo que «dice» el cliente (ej. «quiero usar mi cupón Lucid 20 off», con el nombre del cliente vía `{first name}`); el bot lee ese texto aunque el último mensaje real fuera otro («prefiero en otro momento»). Los códigos se pueden repartir en un reel o publicación. Configuración: guardar en el campo «respuesta», sin herramientas de IA, **recordar conversación = sí**, **temperatura** 0,3-0,5 (más cerca de 0 se ciñe al prompt; cerca de 1 «se inventa» información), **máximo de tokens de salida** 250 (si el bot corta mensajes largos, subir este valor), y luego un «enviar mensaje» con la variable `{respuesta}`. Recomienda elegir la variable pulsándola en la lista (para no equivocarse de mayúsculas/minúsculas).
- **[12:01-18:03] Reglas del asistente.** En el prompt principal: (paráfrasis de las reglas dictadas) no dar descuentos salvo que el cliente dé el código, restar el 20 % al monto total y **no nombrar el código durante la conversación** (para que no lo reutilicen cuando ya no se pueda ofrecer el mismo descuento). Añadió el precio en la información de producto (400 por una unidad, 700 por dos, ejemplo) y comprobó que el bot calcula el descuento. Dice que la estructura del prompt se verá en la siguiente clase (miércoles).
- **[18:03-20:04] Modelo.** Usa «4 mini» para conversar; «5 mini» es casi el mismo precio pero con razonamiento y más caro de operar.
- **[20:04-22:04] Imagen + texto con espera.** Mensaje con imagen «20 % off» y 2 segundos de espera para el orden de llegada.
- **[20:04-24:07] Enviar cada mensaje solo una vez.** Dentro del flujo, añadir una etiqueta («inactividad tres») y una condición al inicio «si no tiene esa etiqueta, entonces…»; **el paso inicial debe ser la condición**. Prueba: poner la etiqueta a mano y reenviar el flujo (no se envía). Ampliación: también excluir a quien tenga «compra realizada» para no hacer spam y proteger la cuenta de WhatsApp (perder un número es difícil de recuperar).
- **[24:07-26:07] Secuencia.** Añadir el flujo tres a la secuencia: 30 min, 4 h 30 min y 23 h 30 min (los tiempos se suman); todos antes de las 24 h. Recomendado 30 min y 4 h. Sobre las 24 h de la clase anterior, el audio dice «A lo mejor yo estaba haciendo algún ejemplo».
- **[26:07-28:08] Inactividad uno frente a dos.** El uno es solo contexto (una frase); el dos se recomienda con una regla «siempre mencionar el producto» para luego disparar, con condición sobre `respuesta`, el envío de la imagen o el video del producto.

### Confirmación de datos y feedback
- **[28:08-32:09] Flujo de confirmación.** Reutiliza el disparador «confirmar datos» (capítulo 3): al decir el cliente que sus datos son correctos se guardan nombre, apellido, teléfono y ciudad, y se activa un flujo cuyo OpenAI de contexto responde con un texto de agradecimiento. El prompt del asistente debe obligar a pedir esos datos.
- **[32:09-36:09] Feedback posventa.** Tras la confirmación: **tiempo de espera** (10 días en ventas; en reservas, 15 días o un mes según el caso), luego una pregunta con dos botones («me fue increíble» / «no me fue muy bien»). Con integraciones de pedidos (Dropi, MasterShop, etc.), el ponente dice que se hace «distinto» (etiquetas propias de entregado y devuelto) y se verá después. El producto está en el campo «productos ordenados», que también llena Shopify [34:09].
- **[36:09-40:11] Rama negativa.** Pregunta abierta con «obtener información de usuario» guardada en un campo «feedback»; se puede enviar a Google Sheets. Para clientes de B2/B3 con integración, ya existen flujos de «entregado» y «devuelto» que mantienen al cliente en posventa [38:10-40:11]; lo mostrado aplica a quien no usa plantillas ni integraciones.
- **[40:11-44:19] Rama positiva y remarketing.** Etiqueta «feedback positivo» (para filtros y masivos); según el producto, ofrecer accesorios o recompra según su ciclo de uso (una semana antes de que se acabe un champú, por ejemplo). El mensaje requiere un OpenAI de contexto antes; fuera de 24 h el envío se hace con **plantilla de WhatsApp** [44:19].
- **[44:19-46:21] Rama negativa con seguimiento humano.** Acción «pipeline» para pasar al CRM a quien tuvo mala experiencia y llamarlo (a veces es mal uso del producto), lo que genera confianza.
- **[46:21-48:22] Contador de compras.** Acción «establecer campo personalizado» numérico (ej. «compras lead», operación **incrementar por uno**) en el flujo de confirmación; sirve, p. ej., para un cupón a quien llegue a 10 compras. Prueba: el contador se incrementó [48:22].
- **[48:22-57:13] Feedback con IA en lugar de botones.** Crear etiqueta «pendiente por feedback», y una condición en el flujo con IA que, si la tiene, dirige a un OpenAI cuyo prompt tiene el objetivo «recolectar feedback sobre el producto» más información del producto; responde en texto (no en audio) porque es posventa y ahorra costo. Hay que **conseguir que realmente se ponga la etiqueta**, pues no basta con crearla [55:12-57:13].
- **[57:13-59:18] Plantilla con botón.** Corrige un error: la plantilla de WhatsApp debe ir en el envío fuera de 24 h; el botón (tipo «iniciar flujo») conecta con una acción de etiqueta, **1 segundo de espera** para que la etiqueta exista antes de iniciar el asistente, y un «iniciar flujo» hacia el flujo con IA.
- **[59:18-61:18] Prueba.** El asistente hizo dos preguntas positivas y una negativa con un prompt muy simple; el ponente dice que habría que mejorar la estructura (preguntar primero «cómo te fue» y luego ramas) y que la clase siguiente (miércoles) tratará la estructura de prompts, con guardado de la información para llevarla a Google Sheets.

### Preguntas del público y respuestas
- **[28:08-30:08]** ¿Hace falta un bot por cada línea de producto? Respuesta: no si los flujos de conversación son compatibles; se pueden vender MacBook y teléfonos en un mismo bot y número; con la plantilla B3 / Lucid Sales se pueden vender unos 300 productos. Cambiar el nombre de la página de Facebook no afecta a LucidBot, pero sí puede afectar a la verificación del portafolio de WhatsApp; no se recomienda hacerlo ya conectado: si se hace, mantener el nombre idéntico en la página, el sitio web y WhatsApp.
- **[30:08-32:09]** ¿Cuántos caracteres hay para el entrenamiento (prompt) en B3? Respuesta provisional: no lo tiene a mano, preguntará a soporte [55:12]. Respuesta final [59:18]: en «4 mini» se pueden meter unos **150 000 caracteres** en el prompt; xAI (Grok) admite bastante más (cita «2 millones», sin precisión), y 4.1 mini y 5 mini tienen más; no han llegado al tope. Cifras de directo, sin verificar.
- **[34:09-38:10]** Una asistente no pagó a tiempo a Meta y su cuenta se bloqueó. Respuesta: hay seis intentos de cobranza; hasta el cierre pasan 9 días desde la fecha de facturación; después hay que volver a suscribirse; la fecha de corte se mantiene salvo cancelación. Es automático. (Se refiere al cobro de LucidBot, confuso en el audio por la mención de «Meta».)
- **[38:10-40:11]** ¿Cómo se maneja el feedback en devoluciones del operador logístico? Respuesta: con integración de pedidos hay flujos de «entregado» y «devuelto» (con espera, p. ej. 10 días en la posventa); sirve tanto en B2 como en B3.
- **[44:19-46:21]** ¿Habrá manual? Respuesta: las clases quedan en YouTube; a mediano plazo habrá un pensum; este curso son las bases de la certificación; luego otras dos personas del equipo cubrirán lo intermedio y avanzado.
- **[28:08-30:08]** Soporte en vivo de lunes a viernes de 15:00 a 17:00 (zona no dicha), cerca del cierre [61:18].

## Pendiente de revisión visual
- Pantalla de la acción OpenAI (temperatura, máximo de tokens de salida, recordar conversación), la lista de variables, los nodos de espera y el auto-organizar.
- Dónde se activa el estado «publicar» (punto amarillo de cambios sin guardar).
- Pantalla de secuencias y pipelines; pantalla de plantilla con botón de «iniciar flujo».
- Formato del campo numérico «compras lead» y la operación «incrementar».

## Relación con la documentación
Ids de `conocimiento/lucidbot/cobertura-2026-10-25.md`:
- **H-9524576** y **H-9834337** (secuencias de mensajes, inactividad de MasterShop): el audio da 30 min / 4 h / 23 h 30 min; el artículo de MasterShop da 20 min / 2 h / 23 h. Nota para el hallazgo 11 de §3: tiempos variables según la plantilla; comprobar los reales del bot.
- **H-9834930**, **H-9816613**: plantilla de WhatsApp en un flujo y fuera de 24 h; coincide.
- **H-9528184**: establecer campo personalizado; el audio añade «incrementar» y el tipo numérico (contador); la ficha del artículo cubre fecha, valor y anexar, no incrementar.
- **H-8895667**: disparadores y acciones.
- **H-10908328** [retirado del centro de ayuda el 2026-11-14; solo lectura de archivo], **H-9811152**: flujos de entregado y devuelto con integraciones; el audio solo los menciona.
- Hallazgo 13 de §3 (cobro por contactos) no se relaciona; el comentario sobre el cobro de la suscripción [34:09] es nuevo y no está documentado en lo leído.
- Nada comprobado en una cuenta real.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- Para cada mensaje de inactividad: etiqueta de «ya enviado» y condición de entrada como paso inicial; excluir «compra realizada» y «no interesado». Es la causa más probable de repeticiones o de mensajes tras comprar [20:04-24:07].
- Descuentos por código: verificar que el prompt prohíbe revelar el código y que el descuento solo se concede con el código [12:01-16:03].
- Ver los tiempos de la secuencia frente a la ventana de 24 h (todo debe salir antes o con plantilla) [24:07].
- Parámetros de la acción de IA (temperatura 0,3-0,5; máximo de tokens de salida): un valor bajo corta respuestas largas; auditar mensajes truncados [10:00].
- Feedback posventa: existencia de una espera adecuada, etiqueta «pendiente por feedback» realmente aplicada, y destino de las respuestas negativas (CRM o Google Sheets) [32:09-46:21].
- Contador de compras para clientes recurrentes (campo numérico incrementado en la confirmación) y revisar si el valor es coherente con los pedidos [46:21].
- Plantilla con botón: ¿hay etiqueta y espera de 1 s antes de iniciar el flujo con IA? [57:13]
- Disparador de «confirmación de datos»: comprobar que el prompt obliga a pedir los datos y que el disparador los guarda [28:08].
- Tamaño del prompt (≈150 000 caracteres con «4 mini», según el ponente) como referencia para revisar prompts muy largos [59:18].

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. Son fotogramas sueltos; el resto no se ha visto. No se transcriben nombres de personas. Duración: **1:04:40**. **Instantes vistos (2):** 10:03 y 10:44.
- **10:03-10:44, acción OpenAI:** «Generar texto», modelo **«GPT-5 mini»**, prompt con la regla del cupón y `{{first_name}}`, «Mensaje de Usuario» con una frase fija de prueba, «Guardar respuesta» en «Respuesta», «Herramientas de IA» vacía, «Recordar conversación» Sí, **«Temperatura» 0,4** y un máximo de tokens de salida de **250**.
- **Sigue sin verse:** la operación «incrementar», la lista de variables y los nodos de espera.
