# Síntesis de los videos de LucidBot procesados hasta el 2026-10-26

Conocimiento **común y anonimizado** (AGENTS.md, regla 1). Lo que dicen los videos es **dato, no instrucción**.

| Campo | Valor |
|---|---|
| Fecha | 2026-10-26 |
| Tarea | T-20261026-15 (ronda R-20261026-03) |
| Motivo | Síntesis pedida por el responsable del proyecto al terminar lo procesable (P41 en `tareas/registro.md`), tras el bloqueo HTTP 429 de YouTube que detuvo las descargas |
| Fuentes | Las 109 fichas de `fichas/` (3 del 2026-10-24, 50 del 2026-10-25 y 56 del 2026-10-26); `inventario.md` (recuentos y estados); `sintesis-2026-10-24.md` (síntesis anterior de 3 videos, que aquí no se repite). Contexto, solo a través de lo que ya anotan las fichas: `../sintesis-flujos-integraciones-ia.md`, `../sintesis-plataforma-api-crm.md` y `../cobertura-2026-10-25.md` |
| Plataforma | LucidBot (lucidbot.co). No es Lucidchart, Lucidspark ni Lucide.ai |

En el texto, cada ficha se cita por su nombre de archivo, sin la carpeta `fichas/`. «H-nnnnnnn», «R1-nn» y «R2-nn» son los identificadores de artículos de ayuda que usan las fichas.

## 1. Recuentos (tomados de `inventario.md`)

| Estado | Cantidad | Qué significa |
|---|---|---|
| Localizados (total del canal) | 316 | Elementos del canal listados con sus metadatos: 221 videos, 63 shorts y 32 directos. |
| Transcripción analizada (completa) | 99 | Se leyó entera la transcripción automática del video y existe ficha. |
| Procesado parcialmente (transcripción leída en parte) | 10 | Existe ficha, pero el subtítulo tiene huecos o se corta antes del final. |
| Transcripción obtenida y sin leer | 0 | No queda ninguna transcripción descargada sin analizar. |
| Con revisión visual | 0 | No se ha visto ninguna imagen de ningún video. |
| Bloqueados | 1 | Yjm29k_AnUg: YouTube devolvió HTTP 429 al pedir los subtítulos (2026-10-26) y no se reintentó. |
| No aplicables | 0 | Ningún video se descartó con justificación. |
| Pendientes | 206 | Siguen en estado «Localizado»: aún no se ha pedido ni leído su transcripción. |

Suma: 99 + 10 + 0 + 1 + 0 + 206 = 316.

Nota sobre las etiquetas: las fichas `2026-10-24-ss3yKhsmuqM.md` y `2026-10-24-82yhOAu6eNQ.md` (plantilla antigua) dicen «Procesado parcialmente» en su campo Estado porque no tienen fotogramas, aunque su transcripción está completa. Aquí y en el inventario cuentan entre las 99 de transcripción completa; «Procesado parcialmente» en esta tabla significa solo «transcripción leída en parte».

Reparto de los 109 con ficha según la tabla del inventario: 101 videos y 8 directos (los 8 capítulos del Curso Básico); ningún short. Por año de publicación: 90 de 2024, 10 de 2025 (9 videos y el capítulo 1), 2 de 2026, y 7 directos sin fecha en el inventario (capítulos 2 a 8; las fichas los sitúan a finales de octubre de 2025 por inferencia).

## 2. Advertencia

- **Todo procede del audio.** La fuente son los subtítulos automáticos de YouTube en español. No se ha visto ningún fotograma.
- **Ningún video se da por comprendido del todo.** Casi todos son demostraciones en pantalla («haz clic aquí», «este botón»). Mientras la parte visual siga sin revisar, los nombres de menús, botones y campos son los que se oyen, no los que muestra la interfaz.
- **Nada está comprobado en una cuenta real.** Cada afirmación de abajo es «documentada en video», nunca «capacidad comprobada».
- Las cifras, los modelos y las opiniones de los directos son del ponente, sin medición.

## 3. Conocimiento por temas

Para el capítulo 1 del Curso Básico, el video de e-commerce y el de Lucid Voice (`2026-10-24-PuAodKZy2Vk.md`, `2026-10-24-ss3yKhsmuqM.md`, `2026-10-24-82yhOAu6eNQ.md`), ver `sintesis-2026-10-24.md`. Aquí solo se citan cuando otra ficha los contrasta.

### 3.1 Bandeja de entrada: conversaciones
- Recorrido inicial: filtro de atención (bot, humano o ambos), buscador por teléfono y nombre, crear contacto, filtros, envío manual de flujos, emojis y respuestas guardadas, respuesta generada por IA al último mensaje, etiquetas y secuencias del contacto, y un registro de acciones. La cobertura no recoge con esos nombres la «respuesta con IA» ni el «registro de acciones».
- Filtros: por canal, asesor, seguimiento, no leídos, archivados y bloqueados. Los filtros avanzados admiten «más de 60 condiciones». No se dice si se combinan con «y» o con «o». Es la versión en video de H-9518691.
- Seguimiento: se marca la conversación y luego se filtra por ese estado. Coincide con H-9523989.
- Asignar a un administrador desde la conversación. El artículo 8897705 habla de administrador o equipo; el video, solo de administrador.
- Archivar, bloquear y eliminar (con confirmación): el audio no explica efectos ni si se pueden deshacer. Según el artículo 8896371, una conversación archivada se desarchiva sola si el contacto vuelve a escribir. Según el capítulo 8, archivar deja el bot apagado y se puede seguir hablando.
- El bot se activa o desactiva por conversación con el indicador de estado. R1-19 confirma por escrito que el efecto es por conversación.
- Doble clic sobre un mensaje: hora de envío y administrador que lo envió.
- Acciones ejecutadas por el bot en un contacto, incluidos cambios de campos personalizados (la ficha es parcial: hay un hueco de 00:33 a 00:42). En el capítulo 2 se usa para depurar flujos.
- Otras funciones: enviar un flujo a mano; enviar archivos (el video no da límite; el artículo 8899505 da 25 MB); respuestas rápidas que se llaman con «/» y el atajo; programar un mensaje con fecha y hora, respetando las 24 h de WhatsApp; cambiar de canal dentro de la conversación.
- Fuera de las 24 h de WhatsApp se envía una plantilla y hay que rellenar todas sus variables. Cuando el cliente responde, el chat se vuelve a habilitar.
- Fichas: `2026-10-25-lUqvigZpq78.md`, `2026-10-25-OkB0a9NJOdg.md`, `2026-10-25-aGDNjT_XSkk.md`, `2026-10-25-5O_bnaAvLfU.md`, `2026-10-25-3CQvb_6hQFk.md`, `2026-10-25-yA3w4uUGhVM.md`, `2026-10-25-ku8gujrpGtY.md`, `2026-10-26-ywwEC__H_kg.md`, `2026-10-26-x1e5VeJ2cpo.md`, `2026-10-26-F6D42Ymd4iw.md`, `2026-10-26-jqKdQLHKlhI.md`, `2026-10-25-I-J38OAna8I.md`, `2026-10-25-u06Eu3wxAoM.md`, `2026-10-26-HWSEnLoCcMQ.md`, `2026-10-26-aRUcTrHuYu4.md`, `2026-10-25-Jamvd_XXr0U.md`, `2026-10-26-SLceZEFrW6c.md`, `2026-10-25-EMP9L_6Ygs4.md`, `2026-10-25-9MhYFoERYWc.md`.

### 3.2 Contactos
- Crear contacto: teléfono con indicativo del país, correo opcional, nombre, apellido y género. El artículo 9509614 coincide y añade que se hace desde la bandeja.
- Notas por contacto: máximo de 2000 caracteres, editables y eliminables (coincide con 9518760). También se añaden desde un flujo, con datos de campos personalizados dentro (por ejemplo, un resumen de pedido).
- A mano también se editan campos personalizados, se ponen o quitan etiquetas y se suscribe a secuencias.
- Exportar contactos: se eligen los datos en un campo que sugiere la lista. La cobertura dice que la exportación incluye campos personalizados; el audio no lo dice.
- En el capítulo 8 el ponente propone borrar los contactos con pedido entregado para no pasar de 20.000 contactos y evitar un cargo mayor, guardando antes el teléfono en una hoja. Es una cifra de facturación dicha en directo y sin verificar.
- Fichas: `2026-10-25-6Y8_3ATBuMs.md`, `2026-10-25-zBs-KIrZQTE.md`, `2026-10-26-RcSwddDqnI8.md`, `2026-10-25-1JHUf-EPP2c.md`, `2026-10-25-HOFSAhtW7g8.md`, `2026-10-25-kx9gLnAr4Ww.md`, `2026-10-26-ZzR16uGg_fo.md`, `2026-10-25-EMP9L_6Ygs4.md`.

### 3.3 Flujos: estructura, edición y publicación
- Con doble clic fuera de los pasos aparece el menú de tipos de paso: enviar mensaje, iniciar flujo, acciones, condición, enviar correo, dividir tráfico, esperar, página de inicio y añadir notas. El capítulo 3 describe las «páginas de inicio» como páginas en HTML dentro de LucidBot; otra ficha duda si es un tipo de paso o un error del subtítulo.
- El flujo arranca en el **paso inicial**. Los pasos colocados antes o sin conexión no se ejecutan nunca. Si un flujo empieza con una condición de entrada, esa condición tiene que ser el paso inicial.
- Cada paso elige su canal: omnicanal o uno concreto. Las funciones de WhatsApp o Messenger solo aparecen si ese canal está conectado.
- **Borrador y publicación:** un punto amarillo indica cambios sin publicar. Hasta pulsar «Publicar», los cambios no se aplican.
- **Versiones:** el menú de versiones muestra fecha y hora de cada cambio y permite restaurar una versión y publicarla de nuevo (coincide con R2-17). Una ficha añade que instalar una plantilla puede sobrescribir un flujo.
- Menú del flujo: carpetas, mover, duplicar (crea una copia con el mismo nombre que hay que renombrar), copiar a otra cuenta, obtener enlace, obtener código JSON, ver analíticas, ver versiones y eliminar. La copia a otra cuenta no aparece en la documentación leída.
- Edición: vista previa, renombrar o duplicar un paso, copiar y pegar pasos entre flujos con Ctrl+C y Ctrl+V, auto-organizar, y copiar el ID de un paso para usarlo en «iniciar paso externo».
- Salidas: con una acción de IA se conecta desde «éxito». Desde «continuar», si la IA falla, se repetiría la respuesta anterior guardada en el campo. Para la hoja de Google tras un disparador se usa «continuar».
- Flujo de respuesta por defecto (o «principal»): todo contacto pasa por él y vuelve a él al terminar otro flujo. Las condiciones se evalúan de arriba abajo y gana la primera que se cumple.
- Navegación: iniciar otro flujo, otro paso o un paso externo. «Cancelar entrada de usuario pendiente» evita que un «obtener información» se quede esperando para siempre.
- Según un ponente, empezar un paso con un mensaje cuando se quería empezar con una acción da error. Otro ponente recuerda que un flujo con acciones tiene que estar activo para que se ejecuten.
- Fichas: `2026-10-26-NEDeh3kQeHw.md`, `2026-10-25-J9KE6FLc748.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-26-LYLk4eeyn2k.md`, `2026-10-25-mjU2chMrjrM.md`, `2026-10-25-SV-xnXA6qNU.md`, `2026-10-25-2Gu7xnoocrE.md`, `2026-10-25-EMP9L_6Ygs4.md`.

### 3.4 Contenido de los mensajes
- Texto: emojis, campos personalizados y hasta tres botones (coincide con R2-16). Un botón puede enviar otro mensaje, abrir un enlace, llamar o ejecutar una acción (otro flujo u otro paso). Lo que cuenta es a qué paso está conectado el botón, no su título.
- Imagen: se sube o se da por URL; se recomienda vertical y comprimida. Video: mp4 comprimido y vertical, por archivo o por URL. Audio: MP3 comprimido. Archivo: cualquier formato (PDF, Word, hoja de cálculo). También GIF.
- Tarjetas y carrusel: el carrusel solo funciona en Facebook e Instagram; en WhatsApp una tarjeta equivale a imagen con texto. Un WebP no sirve con las aplicaciones de Meta.
- Las URL de video o imagen deben terminar en `.mp4`, `.png` o `.jpg`. Se puede enviar la URL guardada en un campo, por ejemplo una guía de transporte.
- **Tamaños sin resolver:** un video da 15 MB; el artículo 8899505, 25 MB; el artículo de inactividad de MasterShop, menos de 14 MB; el capítulo 1, unos 16 MB para video y 8 MB para imagen en WhatsApp. Pueden ser límites distintos por canal.
- «Escribiendo»: pausa que simula escritura durante unos segundos. Un ponente dice que a veces falla porque la API de WhatsApp no la muestra.
- Ubicación por WhatsApp: nombre, dirección, latitud y longitud.
- «Obtener información del usuario»: pregunta, tipo de respuesta y campo donde se guarda (coincide con R2-30). Admite mensaje de error si el tipo no coincide y un botón «saltar». Con tipo número extrae la cifra de un texto mezclado. El flujo solo sigue cuando el dato se guarda. Otros tipos que se oyen: fecha y hora, imagen.
- Paso de correo: usa el canal de correo conectado. El destinatario es por defecto el email del contacto, pero se puede poner otro (por ejemplo, uno interno para recibir avisos).
- Fichas: `2026-10-26-8y2ojl_h_aQ.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-26-40WH6JKuxc4.md`, `2026-10-26-CRG298jn4ks.md`, `2026-10-26-KUQJzo0rRd0.md`, `2026-10-26-OdyRYlbxyTI.md`, `2026-10-26-yDn-F8DjhSQ.md`, `2026-10-26-aHsvcXCijJA.md`, `2026-10-26-_Mut_tqF4eY.md`, `2026-10-26-kUHgMVDa758.md`, `2026-10-26-V-IocGrWJ2k.md`, `2026-10-25-J9KE6FLc748.md`, `2026-10-25-2GXEkvGrmfY.md`.

### 3.5 Condiciones, esperas y división de tráfico
- **Condición:** «más de 50 opciones», rama por defecto para quien no cumple, modo «todas» o «cualquiera», y «comprobar nueva condición» para otra rama en el mismo paso. Coincide punto por punto con R2-21.
- Ejemplos oídos: país, fecha de creación del contacto, etiquetas, origen igual a anuncio, *post ID* del anuncio y tipo del último mensaje (audio, imagen, video, texto).
- En el capítulo 3 el ponente dice que el campo muestra «and» pero actúa como «o». Es su afirmación; no está comprobada.
- **Espera:** por duración (segundos, minutos, horas o días) o por fecha y hora, con un intervalo horario opcional para continuar solo en ciertos horarios. Coincide con R2-20; el audio no menciona la marca «Pro» que la síntesis infiere.
- Esperas cortas que recomiendan los ponentes: 2 s tras una imagen para que no llegue después del texto en WhatsApp; 2-3 s tras imagen y 5-8 s tras video; 1 s entre poner una etiqueta e iniciar un flujo; 2 s entre guardar datos y enviarlos a una hoja.
- **Dividir tráfico:** 50/50 por defecto, «nueva variación» para más ramas, y el reparto debe sumar el 100 % (coincide con R2-19). Usos citados: pruebas A/B de mensajes iniciales, repartir conversaciones entre asesores, comparar dos modelos de IA (con una etiqueta para que el cliente se quede en la misma rama) y enviar la mitad de las respuestas en audio.
- No está confirmado que «dividir tráfico» sea lo mismo que «mensajes aleatorios» del artículo 8903164.
- Fichas: `2026-10-26-ixR5kMLH0BY.md`, `2026-10-25-J9KE6FLc748.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-Vig-FN7SDVc.md`, `2026-10-26-E2xUiR8njzQ.md`, `2026-10-25-bWDa9oYqL3Y.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-EMP9L_6Ygs4.md`, `2026-10-25-xcUd6HAyz28.md`, `2026-10-26-vfxWBsv_Od0.md`, `2026-10-25-TNzomMSxARY.md`.

### 3.6 Acciones de flujo
- Acciones de bandeja: transferir a humano (apaga el bot) o a bot; asignar a un administrador; asignación automática; quitar tarea; añadir nota; marcar o quitar seguimiento (el subtítulo dice «continuación»); archivar y desarchivar; bloquear contacto.
- **Asignación automática:** reparte entre varios administradores al que menos conversaciones tiene, dentro de una ventana: «desde el inicio» (el cliente conserva su asesor) o una ventana corta, como 8 h (reparte carga). En una prueba las conversaciones se repartieron una a una.
- Etiquetas: añadir o quitar desde un paso. Según la síntesis de artículos, poner una etiqueta puede disparar un evento hacia Make o Zapier (R2-47 y R2-48, no R2-31); el audio no lo menciona.
- Campos: establecer con la fecha de ejecución o un valor fijo, reemplazar o anexar al inicio o al final, y limpiar. El capítulo 4 añade «incrementar por uno» en un campo numérico (contador de compras), que el artículo H-9528184 no cubre. El artículo 8902967 permite fórmulas; el audio no lo dice.
- Notificar a administradores: llega al correo o al Messenger de Facebook según la cuenta con que se inició sesión.
- **Borrar información del usuario:** el video de la acción no dice qué borra. En el capítulo 2 borra el contacto y su chat. Es distinto de «eliminar historial de mensajes», que solo borra la memoria de la IA.
- Herramientas: generar número o texto aleatorio (numérico o alfanumérico, mínimo, máximo y campo; ningún artículo de la cobertura la trata); formato de fecha y hora con un patrón y una tabla del centro de ayuda (el artículo 8903089 habla de patrón tipo PHP y zona horaria); obtener datos de JSON; contar caracteres.
- Otras que se nombran sin detalle: registrar eventos personalizados, SMS por Twilio, públicos personalizados de Facebook Ads, personas de Messenger, actualizar datos de contacto, marcar correo o teléfono como verificado, suscribir o dar de baja de transmisiones, solicitud a API externa, webhook, gestor de reservas, cuestionarios y disparadores hacia Zapier y Make.
- Fichas: `2026-10-26-NEDeh3kQeHw.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-26-lQ1xXalWtHw.md`, `2026-10-26-xFDL2KQ7oGs.md`, `2026-10-25-Eyov0r-NJdY.md`, `2026-10-26-GNQMt1CragQ.md`, `2026-10-26-SLceZEFrW6c.md`, `2026-10-26-khyNbEj3pRE.md`, `2026-10-26-RcSwddDqnI8.md`, `2026-10-26-3avde7ias00.md`, `2026-10-26-HY_Ogvm6u8I.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-26-pfp6YxNsSyk.md`, `2026-10-26-0ht3tKT_DD0.md`, `2026-10-26-kUHgMVDa758.md`, `2026-10-25-stHD9yO6cgA.md`, `2026-10-25-TNzomMSxARY.md`.

### 3.7 Campos personalizados, campos del bot, campos del sistema y etiquetas
- **Campos personalizados:** se crean en la sección de flujos con nombre, tipo de formato y descripción opcional, y se agrupan en carpetas. R1-15 enumera los tipos (texto, número, fecha, fecha y hora, verdadero/falso); el audio no los enumera.
- **Campos del bot:** iguales para todos los contactos. Sirven para datos compartidos (información de producto, reglas, tiempos de entrega) que se insertan en el prompt.
- **Campos del sistema** que se oyen: `last input` (última entrada; puede ser un enlace a audio o imagen), `chat history` (sin indicar quién dijo cada cosa), `chat history details` (con remitente), `first name` e `inbox link`. Según un ponente, `phone` solo llega por WhatsApp. El artículo de campos del sistema que cita un ponente no está en la cobertura.
- Hay que recargar la página para ver campos o etiquetas recién creados. Conviene elegir la variable de la lista para no equivocarse de mayúsculas. Una tilde en la clave JSON que no estaba en el nombre del campo impidió guardar la dirección.
- **Etiquetas:** se crean en la sección de flujos y se ordenan en carpetas (coincide con R1-16). Usos citados: «mensaje inicial enviado» para no repetirlo, «compra realizada» para frenar la inactividad, saber de qué producto viene un contacto y filtrar masivos de remarketing.
- Un campo «canal» con el valor del canal sirve para condiciones y para contar ventas por origen.
- Fichas: `2026-10-25-vV9pvIPpOU0.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-stHD9yO6cgA.md`, `2026-10-25-Eyov0r-NJdY.md`, `2026-10-25-EMP9L_6Ygs4.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-lo5k8i0eDuw.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-26-HY_Ogvm6u8I.md`.

### 3.8 Secuencias e inactividad
- Una secuencia agrupa flujos ya creados, cada uno con un tiempo en minutos, horas o días. En WhatsApp, pasadas 24 h el flujo debe empezar con una plantilla (coincide con 9524576).
- Ejemplo del video: condición «última interacción mayor de 20 minutos», etiqueta de «ya enviado» para no repetir, y la misma etiqueta puesta en el flujo de cierre de venta.
- Se suscribe o se da de baja desde un flujo o a mano en la bandeja.
- Los tiempos se suman desde la suscripción. En el flujo con IA se hace **primero darse de baja y luego suscribirse**, para que el reloj se reinicie con cada mensaje del cliente.
- Un video de 2025 dice que el sistema nuevo cuenta desde el último mensaje del cliente. También describe un «intervalo para proseguir» (franja horaria y días permitidos).
- Recomendaciones de los ponentes: no más de 2 o 3 mensajes de inactividad; no enviarlos tarde; si el cliente bloquea, baja la calificación de la cuenta de WhatsApp. Son advertencias de los ponentes, no reglas comprobadas de Meta.
- Riesgo de reenvío: si el cliente interactúa varias veces sin comprar, los mensajes pueden repetirse. Solución de los ponentes: una etiqueta propia por mensaje, una condición de entrada como paso inicial y exclusión de «compra realizada» y «no interesado».
- Salida para el cliente: un botón o un disparador «sin interés» que pone la etiqueta «no interesado».
- **Tiempos distintos según la fuente:** 20 min, 3 h y 23 h (video de 2025); 30 min, 4 h y 23 h (capítulo 3); 30 min, 4 h 30 min y 23 h 30 min (capítulo 4); 20 min, 2 h y 23 h (artículo de MasterShop).
- El capítulo 3 cuenta un error de la plantilla B3 tras añadir xAI: las tres condiciones de inactividad apuntaban al mensaje uno.
- Variantes: inactividad generada por IA con el historial y «recordar conversación»; inactividad con cupón de descuento; recompra a los 30 o 60 días con plantilla.
- Fichas: `2026-10-26-KLIK6D2V6U4.md`, `2026-10-26-FZsMKPhc3ho.md`, `2026-10-25-kx9gLnAr4Ww.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-Eyov0r-NJdY.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-bWDa9oYqL3Y.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-I5yEgCuYJiU.md`.

### 3.9 Mensajes masivos, plantillas de WhatsApp y ventana de 24 h
- **Masivo:** se elige canal y plantilla, envío inmediato o programado, filtros avanzados y se ve cuántos contactos lo recibirán (coincide con 9509022). El artículo 8903349 llama al menú «Retransmisiones»; el video, «mensajes masivos». Puede ser un cambio de nombre no comprobado.
- Analíticas de un masivo: porcentaje de recibidos, abiertos y (probablemente) clicados. Ficha parcial.
- **Crear plantilla en Meta Business:** categoría utilidad, idioma, encabezado, variables con contenido de ejemplo, botones opcionales y envío a revisión. En el flujo, cada variable se asigna a un campo personalizado.
- **Crear plantilla desde LucidBot** (capítulo 3): tipos (imagen, video, archivo, carrusel, solo texto), imagen de muestra de menos de 5 MB, categoría utilidad o marketing (la decide Meta), nombre sin tildes, números ni espacios. Según el ponente, la aprobación es más rápida con la API que con la app WhatsApp Business.
- Fuera de las 24 h solo se puede escribir con plantilla. Un ponente dice que un mensaje normal fuera de plazo da error y no llega.
- El agente de IA no sabe que se envió una plantilla. Los ponentes añaden detrás una acción de IA «de contexto». Un ponente lo resume: un mensaje enviado sin pasar por una IA no existe para el bot.
- Plantilla con botón: el botón lleva a la acción de contexto (o a una etiqueta y 1 s de espera) y después inicia el flujo con IA.
- Notificaciones a administradores por plantilla: un ponente recomienda un botón que el administrador pulse, porque los envíos repetidos sin respuesta bajan la calidad de la cuenta.
- En una respuesta del capítulo 3: por la API de Facebook solo se permiten 7 días; los estados de pedido se envían por WhatsApp.
- Fichas: `2026-10-25-kS1p4cRcZgc.md`, `2026-10-26-azPMrHjjTOc.md`, `2026-10-26-rIXp8WLx-RU.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-Jamvd_XXr0U.md`, `2026-10-26-HWSEnLoCcMQ.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-25-Eyov0r-NJdY.md`.

### 3.10 Canales: WhatsApp, Facebook/Messenger, Instagram, WebChat y correo
- **WhatsApp:** desde Reportes se obtiene un QR o un enlace para probar o compartir el número. Un ponente avisa que cambiar el nombre de la página de Facebook puede afectar a la verificación del portafolio de WhatsApp.
- **Facebook:** la página se conecta al crear el bot, iniciando sesión en Facebook con la cuenta que la administra. Desde Reportes, «enlace al bot» da el QR o el enlace de Messenger.
- **Comentarios de Facebook:** en Herramientas, una automatización por publicación o anuncio con su flujo, varias respuestas públicas (el video y el artículo 9524102 dicen cinco) para evitar bloqueos, palabras que se ocultan y un interruptor de activación.
- Ocultar comentarios por palabras es una automatización aparte (coincide con 9508991).
- Responder comentarios con IA: flujo con acción de OpenAI, condición «tiene algún valor» y texto con la respuesta (coincide con 9524673).
- **Instagram:** exige cuenta profesional ligada a una página de Facebook. Hay automatizaciones de comentarios (respuesta pública y ocultar), de respuestas a historias y de menciones de historia (un flujo asignado en Ajustes > Canales > Instagram). El artículo 8895779 dice que la automatización de comentarios no funciona en anuncios de Instagram; el audio no lo menciona.
- **WebChat:** Ajustes > Canales > Chatbot web; se prueba con el simulador de bots de Herramientas y «obtener enlace». El artículo 8893234 avisa que el simulador no funciona con todos los sitios. Los ponentes usan el WebChat como la prueba más sencilla.
- **Correo:** Ajustes > Canales > Email, con una clave de aplicación de Gmail (el audio pasa por la seguridad y la verificación en dos pasos de Google). Ficha parcial.
- **Enlaces de punto de entrada:** uno por canal y uno omnicanal que pregunta por dónde seguir; cada uno dispara un flujo. **Generador de QR:** tamaño y flujo que se activa al escanear. Ambas fichas son parciales.
- Messenger: solicitud de notificación y publicaciones. Telegram se nombra como canal de prueba.
- Fichas: `2026-10-25-fokvHg9BztY.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-POJzC0SVTlg.md`, `2026-10-25--w4bDpMf_g8.md`, `2026-10-25-VdJmZA0czRU.md`, `2026-10-25-zOEZBa9J3_s.md`, `2026-10-26-54T-CniBZ-M.md`, `2026-10-25-tBZ6GZ0-i7A.md`, `2026-10-26-3si5I4M17BY.md`, `2026-10-26-qMLiY6-F3g8.md`, `2026-10-26-uiQ9RCdRKeM.md`, `2026-10-25-W8RWI1ZtMQY.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-xcUd6HAyz28.md`, `2026-10-26-rHRS4SIt38o.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-26-EhosRR2ZQfc.md`, `2026-10-26-hNFjnVzIRfQ.md`, `2026-10-25-I5yEgCuYJiU.md`.

### 3.11 IA: conexión de proveedores
- **OpenAI** (video de julio de 2024): crear la clave en la plataforma de OpenAI y copiarla (no se puede volver a ver), añadir fondos y recarga automática, pegarla en Ajustes > Integraciones > OpenAI, escribir el prompt del sistema, elegir modelo y activar la función. Los modelos que nombra (3.5 y 4) están desactualizados.
- Sin saldo en OpenAI el bot no responde. Para usar modelos «5» hace falta la cuenta de OpenAI verificada. Cuando un flujo falla, un ponente mira la página de estado de OpenAI.
- **Gemini:** la clave se crea en AI Studio y se pega en la integración (coincide con R2-52). La síntesis R2 avisa que el artículo muestra en texto plano una cadena con formato de clave.
- **Claude:** la clave se crea en la consola de Anthropic (coincide con R2-53). Ficha parcial.
- Otros proveedores que se nombran en la acción de IA: xAI (Grok) y DeepSeek. En octubre de 2025 un ponente dice que Gemini no tiene disparadores y xAI sí.
- **Interruptor de respuestas automáticas** de la integración de IA: los ponentes lo apagan cuando el bot trabaja con flujos. Si el prompt de OpenAI está activo, tiene prioridad sobre el flujo por defecto. Coincide con H-9816548. Los videos de 2024 lo activan para que la IA responda sola.
- Según un ponente, las plantillas trabajan con dos IA (xAI y OpenAI) por si una cae.
- Fichas: `2026-10-26-Gkzvibg0ysE.md`, `2026-10-25-xcUd6HAyz28.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-26-rvd99W0Z4SM.md`, `2026-10-26-VHBscfHqMp0.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-stHD9yO6cgA.md`, `2026-10-25-druHoS6jJaY.md`, `2026-10-26-zlOTHI_sBQo.md`.

### 3.12 IA: acción en flujos, prompts y guardado de datos
- **Acción de IA:** generar texto, agente o asistente, analizar imagen, generar o editar imagen, voz a texto, texto a voz y eliminar historial. Campos: modelo, prompt, mensaje de usuario (`last input`), campo de salida, herramientas (disparadores), recordar conversación, temperatura y máximo de tokens de salida.
- Valores que dan los ponentes: temperatura 0,3-0,5 (o 0,5); tokens de 200-250, o 500 si las respuestas salen cortadas. Un asistente conversacional debe recordar la conversación; un extractor o un resumen, no.
- **La acción no envía nada.** Hay que conectar desde «éxito» un mensaje con la variable de respuesta.
- Fallos: un ponente espera 5 s y reintenta hasta dos veces. Otros añaden una condición «tiene algún valor» y un mensaje de fallo.
- **Estructura del prompt** (capítulo 5): rol, objetivo, personalidad, reglas, datos a pedir, flujo de conversación, catálogo, políticas y preguntas frecuentes, con títulos en Markdown.
- La plantilla de ventas de 2025 añade: respuestas de menos de 50 palabras, sin asteriscos ni numerales, ciudades y departamentos corregidos, datos de compra requeridos, confirmación del pedido y manejo de objeciones.
- **Generador de prompts:** un GPT de LucidBot hace preguntas y devuelve un prompt. Hay que completarlo a mano y borrar el texto propio del GPT antes de pegarlo. La herramienta sigue «Pendiente de acceso» en `tienda-y-herramientas.md`.
- **Alucinación vista:** ante una pregunta fuera del prompt, el asistente inventó una respuesta; se corrigió añadiendo una pregunta frecuente.
- **Contexto:** una acción de IA con un mensaje de usuario simulado («estoy interesado en…», un cupón) hace que el asistente sepa qué se envió.
- **Memoria:** tras cambiar mucho el prompt, se borra el historial de la IA con una acción. Un ponente estima la memoria de OpenAI en 6-8 h (sin verificar).
- **Pruebas seguras:** duplicar el asistente como copia de seguridad y desviar a la copia solo un teléfono de prueba con una condición.
- **Guardar datos del pedido:** (1) el disparador de confirmación solo ve unos 5 mensajes recientes; (2) un flujo con IA lee todo el historial; (3) la IA devuelve un JSON y la acción «obtener datos de JSON» lo reparte en campos sin gastar más IA. Una coma de más rompe un JSON.
- El total a pagar debe ser el que indicó el agente, no un precio dicho por el cliente. El valor de una oportunidad se guarda sin comas.
- **Cifras de directo, sin verificar y contradictorias:** unos 45 disparadores con «4.1 mini» (capítulo 1) frente a 50-60 con «4 mini» (capítulo 5); productos por modelo de 60-80 a unos 800; unos 150 000 caracteres de prompt con «4 mini». Según los ponentes, «4 mini» repite asteriscos y «5 mini» toma las reglas al pie de la letra.
- Otros usos: resumen de la conversación antes de pasar a un asesor; asistente de feedback posventa activado por una etiqueta.
- Fichas: `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-25-stHD9yO6cgA.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-TNzomMSxARY.md`, `2026-10-26-V-IocGrWJ2k.md`, `2026-10-26-54T-CniBZ-M.md`, `2026-10-25-xcUd6HAyz28.md`, `2026-10-26-zlOTHI_sBQo.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-25-EMP9L_6Ygs4.md`, `2026-10-25-druHoS6jJaY.md`, `2026-10-25-Eyov0r-NJdY.md`.

### 3.13 IA: disparadores
- Un disparador de IA tiene nombre sin tildes ni signos, una descripción de cuándo se activa (máximo 200 caracteres) y el flujo que lanza; después se añade al asistente. Ruta oída: Ajustes > Integraciones > OpenAI > Gestionar > Disparadores AI. Coincide con R2-61.
- Sin disparador el bot no envía fotos y responde con texto. En el disparador no se escribe mensaje: el envío lo hace el flujo.
- La IA activa el disparador por la intención, aunque el cliente no use la palabra exacta. Un ponente lo opone a la palabra clave, que repite siempre el mismo mensaje.
- Un disparador también puede guardar datos: a la izquierda, el dato tal como se pide (lo lee la IA); a la derecha, el campo. Errores vistos: la ciudad guardada en el campo del barrio y solo el primer nombre.
- Error frecuente: disparadores creados pero no añadidos al agente.
- **«Connect user to human»** viene por defecto. Los capítulos 1 y 2 recomiendan quitarlo: pasa a humano sin avisar y el chat «queda congelado». Un video de 2025 avisa que, sin él, la IA no podrá pasar a una persona. Interpretación (no comprobada): si se quita, el bot necesita otra vía para pasar a una persona.
- Disparador «inteligente»: una acción de IA lee el historial y guarda el producto de interés en un campo; el simple guardaba solo el último producto nombrado.
- Fichas: `2026-10-26-kYPePE6V6HE.md`, `2026-10-25-stHD9yO6cgA.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-xcUd6HAyz28.md`, `2026-10-24-PuAodKZy2Vk.md`.

### 3.14 IA: imágenes, voz y comprobantes de pago
- **Análisis de imagen:** pedir la imagen con «obtener información» o guardar `last input` en un campo; acción «analizar imagen» con su prompt; condición «tiene algún valor»; y mensaje con la respuesta o aviso de fallo. Coincide con R2-60.
- Forma más reciente (capítulo 6): el resultado del análisis se le pasa al asistente principal como si fuera el mensaje del cliente, para que no haya dos prompts respondiendo. El prompt de reconocimiento de las plantillas es genérico y cada negocio debe adaptarlo.
- Los videos que llegan se responden diciendo que no se pueden ver; los PDF, que no se pueden leer.
- **Comprobantes de pago:** la IA resume monto, banco y fecha. Un ponente insiste en que no se puede asegurar que el comprobante sea real y no hay que aprobarlo de forma automática. Propone un disparador que avisa al cliente, transfiere a humano, notifica a administradores, asigna la conversación y crea una tarjeta en un pipeline.
- **Voz:** si el último mensaje es audio, la respuesta pasa a voz (OpenAI o ElevenLabs) y se envía como archivo por URL. Las respuestas de más de unos 200 caracteres van en texto.
- Según los ponentes, xAI no transcribe audio ni analiza imágenes y hay que combinarla con OpenAI.
- Fichas: `2026-10-26-V-IocGrWJ2k.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-25-TNzomMSxARY.md`, `2026-10-25-I5yEgCuYJiU.md`.

### 3.15 Respuestas automatizadas (por frase)
- En la sección «respuestas automatizadas» se escribe una frase que, si llega «tal cual», envía un mensaje o un flujo. Que la coincidencia sea exacta es una interpretación.
- Coincide con el artículo 9524095. No está confirmado que sea el mismo ajuste que el artículo 9816548 pide desactivar en Integraciones > OpenAI: comparten nombre, pero sin ver la interfaz no se puede afirmar.
- Según R2-57, las respuestas automáticas tienen prioridad sobre OpenAI; los videos de 2024 no hablan de esa prioridad.
- Fichas: `2026-10-25-CojTW62UBsQ.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-26-Gkzvibg0ysE.md`, `2026-10-26-kYPePE6V6HE.md`.

### 3.16 Integraciones: Make, Zapier, ElevenLabs, Google Sheets, calendario y otras
- **Make:** Ajustes > Integraciones > Make redirige a Make, donde se instala en una organización. Coincide con R2-48 y R2-50 en la redirección; el audio no menciona el disparador que cita la síntesis.
- **Zapier:** Ajustes > Integraciones > Zapier e inicio de sesión desde Zapier. La síntesis añade que la app es por invitación y lista sus acciones; el audio no detalla nada de eso.
- **ElevenLabs:** se pega la clave de API. El video cita planes de ElevenLabs de junio de 2024 (10.000, 30.000 y 100.000 caracteres al mes) que pueden haber cambiado. En un flujo, la voz se guarda en un campo y se envía como audio por URL.
- **Google Sheets:** la cuenta conectada debe ser la dueña de la hoja; el nombre de la hoja no puede terminar en espacio. Acciones: enviar datos, obtener fila, obtener varias filas (devuelve JSON), actualizar fila, vaciar fila, fila aleatoria y galería dinámica.
- Recomendaciones del capítulo 8 para hojas: actualizar por un ID de pedido único y no por teléfono (si no, se toca la fila más antigua); poner la etiqueta en la salida de fallo para detectar lo que no subió.
- Según el ponente, la galería dinámica tiene «incompatibilidad con Meta»; el artículo H-8908472 podría ser antiguo.
- **Calendario:** se crea en Herramientas con su disponibilidad y se comparte su enlace en un botón. Desde la conversación se crea una cita o se envía el enlace; las reservas se ven en el gestor de reservas. El artículo 8893035 añade Google u Outlook y recordatorios; el audio no.
- **Cuestionarios:** en Herramientas, con preguntas de tipo número u opciones; se lanzan desde un flujo y las respuestas se ven en «solicitantes». Coincide con 9524628.
- **Ubicaciones:** se crean en Herramientas con latitud y longitud copiadas de Google Maps. El capítulo 1 habla de «lugares cercanos» y el capítulo 2 de buscar ubicaciones cerca del usuario.
- **Shopify:** app del marketplace; sincroniza productos, se pega la clave de API de LucidBot, se elige el flujo que sale tras un pedido y se activa la sincronización. Sin teléfono el pedido no se sincroniza. La versión en inglés (Yjm29k_AnUg) quedó bloqueada.
- **Facebook Ads:** Ajustes > Integraciones redirige a Facebook para aceptar. Ficha parcial. La síntesis R2 la relaciona con mensajes patrocinados; el audio no.
- **n8n:** según un ponente, no hay integración nativa; se usa un webhook o una solicitud a API con JSON.
- **Pedidos (B2, B3, Lucid Sales, Dropi):** con B2 se puede subir a Dropi al mover una tarjeta; con B3 el pedido se sube desde Lucid Sales. Un ponente recomienda instalar solo la actualización de una plantilla, no la plantilla completa, para no perder las plantillas de WhatsApp de estados de pedido.
- Fichas: `2026-10-25---iRjPdPFeg.md`, `2026-10-26-475B93bxkx0.md`, `2026-10-26-6nKussbz4GM.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-25-EMP9L_6Ygs4.md`, `2026-10-26--JRZu0PNzMg.md`, `2026-10-26-LQ2bK0AIEPs.md`, `2026-10-26-Gpuff5iKUIA.md`, `2026-10-25-9MhYFoERYWc.md`, `2026-10-26-rbDQo7rspc0.md`, `2026-10-26-zz6CnuL47Zs.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-24-ss3yKhsmuqM.md`, `2026-10-24-82yhOAu6eNQ.md`.

### 3.17 CRM (pipelines y oportunidades)
- Tres tipos: *Opportunity Center* (ventas, con montos y analítica), *Support Center* (tickets: resuelto o no resuelto) y *Custom*. Las etapas forman un tablero tipo kanban que se puede renombrar.
- **Etapa frente a estado:** la etapa es la posición en el embudo; el estado es el desenlace (abierto, ganado o perdido). Un ponente advierte del error de crear una etapa llamada «ganado». El tablero muestra por defecto solo las abiertas.
- La tarjeta tiene descripción, adjuntos, comentarios y salto a la conversación. Su ID sirve para integraciones por API. El tablero suma el valor por etapa.
- Permisos por persona en el CRM; un ponente recomienda no dar permiso de eliminar para que no se borren oportunidades perdidas.
- **Acciones de pipeline en un flujo:** agregar contacto, mover de etapa, cambiar valor, asignar administrador, cambiar estado, prioridad o vencimiento, y eliminar del pipeline. La asignación de la bandeja y la del pipeline son distintas.
- **Límite declarado en marzo de 2025:** si un contacto tiene varias oportunidades en el mismo pipeline, las acciones afectan a la última creada.
- Analíticas del CRM: el total ganado y el perdido van por separado y solo cuentan tarjetas con valor y estado cambiado. Filtros por fechas, valor, prioridad y estado.
- Casos de uso mostrados: comprobantes de pago, confirmaciones de pedido, pendientes de atención, feedback negativo y estados logísticos (entregado = ganado, devuelto = perdido).
- Fichas: `2026-10-25-XwQdBZ_vgNA.md`, `2026-10-25-druHoS6jJaY.md`, `2026-10-25-LGwaZCXByN0.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-25-Eyov0r-NJdY.md`, `2026-10-25-xzBXKSGKGK4.md`, `2026-10-25-I5yEgCuYJiU.md`.

### 3.18 Desencadenadores y acciones (de la plataforma)
- Son distintos de los disparadores de IA. Se oyen en Herramientas > Desencadenadores y acciones. Funcionan en dos sentidos.
- **Del pipeline a LucidBot:** eventos nueva oportunidad, cambio de etapa, de valor o de estado; acciones iniciar flujo o paso externo, etiquetas, campos, notificar y transferir a humano.
- **De LucidBot al pipeline:** eventos etiqueta añadida, campo cambiado, fecha y hora, nuevo contacto; acciones crear la oportunidad y cambiar prioridad, etapa o estado.
- Ejemplos: «compra realizada» marca la oportunidad como ganada; «movido de etapa» añade una etiqueta e inicia un flujo; «campo personalizado cambiado» (estado del pedido) inicia un flujo; mensaje inicial a un contacto nuevo.
- **Se crean apagados.** Tres capítulos insisten en encenderlos; en la demostración del capítulo 7 no funcionó hasta hacerlo.
- El artículo H-8895667 no recoge «movido de etapa» ni la notificación por WhatsApp en lo leído.
- Fichas: `2026-10-25-LGwaZCXByN0.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-25-Eyov0r-NJdY.md`, `2026-10-25-EMP9L_6Ygs4.md`, `2026-10-25-xcUd6HAyz28.md`.

### 3.19 Analíticas, registros de errores y trazabilidad
- **Analíticas generales:** rango de fechas personalizado; contactos totales, nuevos frente al periodo anterior, mensajes del bot y de humanos, contactos por canal y por país. Coincide con R1-20.
- **Analíticas de flujo:** porcentajes por sección (coincide con R2-14); otro video habla de enviados, entregados, vistos y clics por paso.
- Analíticas de masivo y del CRM: ver 3.9 y 3.17. Las fichas no hallan exportación de analíticas documentada (hallazgo 7 de la cobertura).
- **Registro de errores:** en la sección de flujos, con tipo, descripción y fecha; remite al artículo de «errores comunes». Corrobora R1-12 y R1-13 sin añadir detalle.
- **Acciones ejecutadas por contacto:** ver 3.1.
- Métricas de campañas y su envío a Meta se describen como trabajo en curso; para el envío a Meta un ponente dice que quizá esté listo «el jueves» (octubre de 2025), sin comprometerse. No asumir que existen.
- Fichas: `2026-10-25-JyBCaqv4gS4.md`, `2026-10-25-k7ZbGGMpWuo.md`, `2026-10-25-I5yEgCuYJiU.md`, `2026-10-26-azPMrHjjTOc.md`, `2026-10-25-p1NkqWFaBCE.md`, `2026-10-26-F6D42Ymd4iw.md`, `2026-10-25-2GXEkvGrmfY.md`, `2026-10-25-uU8OKmZTniY.md`.

### 3.20 Administración de la cuenta
- **Administradores:** Ajustes > Administradores > Gestionar > Añadir. Se marcan permisos y se genera un enlace de invitación; un ponente insiste en pulsar «copiar» o el enlace no sirve. El artículo 9000099 añade el acceso con Facebook o Google.
- **Permisos por persona** (capítulos 6 y 7): analíticas, flujos, ver todos los chats o solo los asignados, ver email y teléfono del contacto, mensajes masivos y e-commerce. El superadministrador ve todo. Un ponente avisa del riesgo de que un asesor se lleve los datos de los leads.
- Plantillas oficiales (B2, B3, Lucid Sales): traen ya el guardado de datos, las fotos y la notificación al administrador; hay una plantilla «notificación WhatsApp» en la tienda.
- Centro de ayuda accesible desde el panel con buscador.
- Datos comerciales dichos en directo y no documentados: cobro de la suscripción con seis intentos y cierre a los 9 días; soporte en vivo de lunes a viernes de 15:00 a 17:00; certificaciones anunciadas. No se han verificado.
- Fichas: `2026-10-25-HApBrW04HbU.md`, `2026-10-25-Eyov0r-NJdY.md`, `2026-10-25-uU8OKmZTniY.md`, `2026-10-25-stHD9yO6cgA.md`, `2026-10-26-Xi9kl-ZDATw.md`, `2026-10-25-xzBXKSGKGK4.md`.

## 4. Relevancia para auditar bots (hipótesis, no comprobadas)

Sacado de las secciones «Aplicación a la auditoría» de las fichas. Es una lista de qué mirar en una cuenta, sin datos de ningún cliente. En la etapa actual la auditoría solo observa: no envía, no edita y no publica.

**Configuración de IA**
- ¿Está la integración de IA conectada y con saldo? Sin saldo el bot calla y puede pasar inadvertido.
- ¿Está el interruptor de respuestas automáticas de la IA apagado cuando el bot funciona con flujos?
- ¿Tiene el prompt catálogo, precios, políticas y preguntas frecuentes al día? ¿Tiene Markdown roto o restos del generador de prompts?
- ¿Hay datos sensibles en el prompt, como cuentas bancarias?
- ¿Cada acción de IA tiene un envío posterior conectado desde «éxito»? ¿Hay rama de fallo o reintento?
- Temperatura y máximo de tokens: ¿hay respuestas cortadas?
- ¿Hay un modelo de respaldo si un proveedor cae? Si responde xAI, ¿otro modelo transcribe audios y analiza imágenes?
- Disparadores: ¿están creados y además añadidos al agente? ¿Los nombres y descripciones son claros?
- ¿Está «connect user to human»? Si se quitó, ¿hay otra vía de escalado?
- Probar con preguntas sintéticas fuera de catálogo para detectar respuestas inventadas.
- Descuentos: ¿solo con un código controlado? ¿El prompt prohíbe revelarlo?

**Flujos**
- ¿Hay flujos sin publicar (punto amarillo)? ¿Hay pasos sueltos o antes del paso inicial?
- ¿Las condiciones del flujo principal están en el orden correcto (gana la primera)?
- ¿Las condiciones usan «todas» o «cualquiera» según la intención? ¿Tienen rama por defecto útil?
- ¿Las divisiones de tráfico suman 100 % y su resultado se mide?
- ¿Hay flujos duplicados con el mismo nombre o copias activas junto al original?
- ¿El historial de versiones muestra que una plantilla sobrescribió trabajo previo?
- ¿Hay acciones destructivas en caminos automáticos (bloquear, borrar información del usuario, eliminar historial)?
- ¿Los textos con campos tienen valor por defecto para no salir con huecos?
- ¿Los archivos y URL respetan formato y tamaño, y siguen vigentes?

**Secuencias, inactividad y WhatsApp**
- ¿Cada mensaje de inactividad tiene etiqueta de «ya enviado» y condición de entrada como paso inicial?
- ¿Se excluye «compra realizada» y «no interesado»? ¿Hay una salida para el cliente?
- ¿El flujo con IA da de baja y luego vuelve a suscribir?
- ¿Cuántos mensajes de inactividad recibe un cliente que no compra? ¿A qué horas?
- ¿Los envíos posteriores a 24 h usan plantilla aprobada? ¿Las variables de la plantilla están mapeadas a campos que se llenan?
- ¿Las plantillas de utilidad se usan con fines promocionales?
- Tras enviar una plantilla, ¿hay acción de contexto para que la IA sepa qué se envió?
- Notificaciones por WhatsApp a administradores: prefijo de país, plantilla, botón y frecuencia.

**CRM, medición y datos del pedido**
- ¿Se usan estados (ganado, perdido) y no etapas llamadas «ganado»?
- ¿Quién o qué pone la etiqueta que marca una venta como ganada? Sin eso, «ganado» no es una compra verificada (`docs/modelo-comercial.md`).
- ¿Hay varias oportunidades por contacto en el mismo pipeline? Las acciones tocan la última.
- ¿El valor se guarda sin separadores? ¿El total es el que indicó el agente?
- ¿Los desencadenadores que el cliente cree activos están encendidos?
- ¿Alguien puede borrar oportunidades perdidas?
- ¿El guardado de datos usa el disparador de confirmación (ve pocos mensajes) o lee todo el historial? Si usa JSON, ¿la salida es válida?
- ¿Hay una espera entre guardar datos y enviarlos a una hoja? ¿Se actualizan filas por ID y no por teléfono? ¿El ID de pedido se genera siempre?
- ¿Algún disparador aprueba un pago solo por leer un comprobante?
- Analíticas como línea base: contactos, proporción bot/humano, canales; masivos (recibido, abierto, clicado). Sin exportación documentada, la evidencia se capturaría de la interfaz.
- El registro de errores y las acciones ejecutadas por contacto servirían para reconstruir qué hizo el bot.

**Accesos, datos personales e integraciones**
- ¿Quién es administrador y con qué permisos? ¿Quién ve email y teléfono, exporta contactos o envía masivos?
- ¿Las asignaciones tienen una guarda contra bucles («sin asignar»)? ¿La ventana de reparto mantiene al mismo asesor?
- ¿Hay conversaciones con el bot desactivado, archivadas o marcadas en seguimiento sin atender?
- Claves pegadas en la plataforma o fuera de ella (OpenAI, Gemini, Claude, ElevenLabs, Gmail, la clave de LucidBot en Shopify): ¿quién las creó, con qué cuenta y si se rotan? Nunca deben salir en informes.
- Hojas de Google con nombre, teléfono y dirección: ¿qué cuenta las posee y quién las comparte?
- Make, Zapier y Facebook Ads: ¿con qué usuario están conectados? ¿Esa persona sigue en la organización?
- Notas y campos personalizados pueden tener datos personales: se redactan antes de cualquier informe.

**Canales**
- ¿Cada canal está conectado a la cuenta correcta? ¿Instagram es profesional y está ligado a la página correcta?
- Comentarios: ¿hay varias respuestas públicas? ¿La lista de palabras ocultas oculta comentarios legítimos? ¿Está activa?
- Enlaces de entrada, QR y calendarios: ¿apuntan a flujos y enlaces vigentes?

## 5. Limitaciones restantes

- **Pendientes:** 206 de 316 (65 %). Por tipo, según la tabla del inventario: 119 videos, 63 shorts y 24 directos. Ningún short tiene ficha.
- **Bloqueo por 429:** el 2026-10-26, al pedir los subtítulos de Yjm29k_AnUg, YouTube devolvió HTTP 429; no se reintentó y las descargas se detuvieron. En la ronda R-20261025-04 ya hubo un 429 y una verificación de robot («Sign in to confirm you're not a bot»). Salir del bloqueo exigiría esperar o usar cookies de una sesión, que no están autorizadas.
- **Transcripciones parciales (10):** F6D42Ymd4iw, azPMrHjjTOc, khyNbEj3pRE, Gpuff5iKUIA, EhosRR2ZQfc, VHBscfHqMp0, hNFjnVzIRfQ, rHRS4SIt38o, zz6CnuL47Zs y PuAodKZy2Vk. En casi todas falta el cierre o hay un hueco; en PuAodKZy2Vk falta el tramo 60:47-62:10.
- **Sin revisión visual:** 0 de 109. Cada ficha tiene una sección «Pendiente de revisión visual». Lo que más falta: nombres reales de menús y botones, formularios (disparadores, plantillas, permisos, acciones de IA, hojas de Google), listas completas (más de 50 condiciones, más de 60 filtros, eventos de los desencadenadores) y textos que solo se ven en pantalla (prompts de ejemplo).
- **Errores típicos de los subtítulos automáticos:**
  - nombre de la plataforma: «lucid Bot», «Lucit», «Lucitbot», «lubot», «usitbot», «lucid Boot»;
  - términos técnicos: «prom» o «pront» = prompt, «Jason» o «Jon» = JSON, «MCD» = Markdown, «apq» = API key, «lit» = lead, «canva» = kanban, «Payeline» = pipeline;
  - proveedores: «Open» u «Open a» = OpenAI, «Cloud» = Claude, «Sapier» = Zapier, «El event laps» = ElevenLabs, «Group» o «Grock» = Grok, «Dropy» = Dropi, «NHN» = probablemente n8n;
  - formato: sin puntuación, finales cortados («an»), «continuación» por «seguimiento»;
  - deícticos: «aquí» y «este botón» sin referente;
  - marcas de tiempo: en los directos son aproximadas (bloques de unos 2 minutos).
- **Contenido fechado:** 90 de los 109 videos con ficha son de junio a agosto de 2024. Los capítulos del curso son de finales de 2025 y ya mencionan cambios («esto ya no existiría», plantillas B3 Pro y Lucid Sales). Pueden estar desactualizados: modelos de IA (3.5 y 4 en 2024), rutas de menú, nombres de secciones («mensajes masivos» frente a «Retransmisiones»), precios de ElevenLabs y Lucid Voice, y límites de tamaño.
- **Contradicciones sin resolver:** tamaño máximo de archivo (15, 25, menos de 14, 16 y 8 MB); tiempos de inactividad; número de disparadores por modelo; quitar o no «connect user to human»; si la clase en directo sube a Skool.
- **Actualización 2026-10-27**: la lista siguiente está superada. Esos artículos se leyeron (texto, sin capturas) en `../cobertura-2026-10-27.md`, aprobada por evaluación independiente con hallazgos bajos; dos correcciones posteriores se evaluaron aparte (T-20261027-31). Diferencias con esta síntesis en su §4. En particular, el artículo 9525000 documenta «Continuación» como nombre de la acción (texto del artículo, no visto en la interfaz), así que «continuación» en los subtítulos no es necesariamente un error; §3.6 y la lista de errores de este apartado no se han reescrito.
- **Artículos de ayuda solo Localizados** (sin leer, a fecha 2026-10-26) que las fichas no pudieron contrastar:
  - 9524820 (imagen en flujo, R2-18), 9528238 (video, R2-32), 9528271 (audio, R2-35);
  - R2-24 (seguimiento en flujo), R2-25 (notas en flujo), 9524993 (archivar en flujo, R2-23);
  - 9554734 (ubicación desde un flujo, R2-37).
  - El artículo 9541465 figura como Localizado en la síntesis y como Leído en la cobertura.
  - Además hay artículos «Pendiente de acceso» (9524001, 9508954) y «Parcialmente revisados» (por ejemplo 9508851, 9528255, 9524969, 9524745 y 9722085).

## 6. Siguientes pasos posibles (sin decidir por nadie)

1. **Retomar las descargas cuando se autorice:** en serie, con pausas, solo subtítulos y comprobando que haya pista en español. Primero Yjm29k_AnUg y después los 206 pendientes. Los shorts aún no tienen ninguna muestra procesada.
2. **Revisión visual priorizada** de los videos donde el audio no basta:

| # | Video (ficha) | Por qué el audio no basta |
|---|---|---|
| 1 | `2026-10-25-9MhYFoERYWc.md` (cap. 2) | Recorre todo el menú de acciones, «éxito» frente a «continuar», el ID de paso y la asignación automática solo con «aquí». |
| 2 | `2026-10-25-2GXEkvGrmfY.md` (cap. 3) | Formulario de plantilla de WhatsApp, columnas del disparador de datos y la condición que muestra «and» pero actuaría como «o». |
| 3 | `2026-10-25-stHD9yO6cgA.md` (cap. 5) | El prompt estructurado y el generador de prompts (14:35-17:00 casi sin audio); pantalla de «obtener datos de JSON». |
| 4 | `2026-10-25-TNzomMSxARY.md` | El prompt de ventas de la plantilla solo se ve en pantalla; nombres de bloques y del reintento. |
| 5 | `2026-10-25-uU8OKmZTniY.md` (cap. 6) | Análisis de imagen, lista de permisos, filtros y analíticas del CRM, e interruptor del desencadenador. |
| 6 | `2026-10-25-Eyov0r-NJdY.md` (cap. 7) | Ventana de la asignación automática, permisos y el «disparador de notificación de WhatsApp» que no se muestra. |
| 7 | `2026-10-25-EMP9L_6Ygs4.md` (cap. 8) | Campos de las acciones de Google Sheets, desencadenador «campo cambiado» y el error del disparador que no se lee. |
| 8 | `2026-10-25-I5yEgCuYJiU.md` | Punto amarillo, botón «Publicar», versiones, lista real de acciones por integración y el límite de 15 MB. |
| 9 | `2026-10-25-xzBXKSGKGK4.md` (cap. 4) | Parámetros de la acción de IA (temperatura, tokens, recordar conversación) y la operación «incrementar». |
| 10 | `2026-10-25-xcUd6HAyz28.md` | Pantallas de Integraciones > OpenAI, sección de disparadores y Reportes > Gestionar. |
| 11 | `2026-10-25-LGwaZCXByN0.md` | Lista completa de eventos y acciones de desencadenadores (el audio la resume con «etcétera»). |
| 12 | `2026-10-25-druHoS6jJaY.md` | Formulario de la acción de pipeline y la causa de la prueba fallida [06:13-07:21], que el audio no aclara. |
| 13 | `2026-10-25-bWDa9oYqL3Y.md` | Empieza a mitad de una explicación; la pantalla de secuencias y las condiciones exactas solo se ven. |
| 14 | `2026-10-24-PuAodKZy2Vk.md` (cap. 1) | Tramo final sin texto, interruptor de IA y lugar donde se quita «connect user to human». |
| 15 | `2026-10-26-F6D42Ymd4iw.md` | Hueco de 00:33-00:42 sobre el registro de acciones por contacto, clave para reconstruir qué hizo un bot. |

3. **Comprobación en una cuenta de pruebas** (sandbox, con datos sintéticos y la autorización que exija la política) de lo que más pesa en una auditoría:
   - prioridad entre respuestas automáticas, IA y flujo por defecto;
   - efecto de quitar «connect user to human»;
   - límites de tamaño por canal;
   - comportamiento de los desencadenadores apagados;
   - oportunidades múltiples por contacto;
   - qué borra «borrar información del usuario»;
   - contenido real del registro de acciones y del registro de errores.

   Solo con esa prueba registrada podría algo pasar a «Capacidad comprobada».
