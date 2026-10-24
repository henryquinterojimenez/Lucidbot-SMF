# Curso Básico de LucidBot con Luis Molina | Capítulo 1

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=PuAodKZy2Vk |
| Canal | @lucidbotco |
| Publicado | 2025-10-28 (campo `upload_date` de los metadatos de yt-dlp en la caché local; el ponente dice «estamos a 27 de octubre» [26:32]: los metadatos lo marcan como directo emitido el 2025-10-27, `release_date`, y publicado al día siguiente) |
| Consultado | 2026-10-24 |
| Duración | 01:02:10 |
| Estado | Procesado parcialmente (leído en detalle hasta ~38:00 de 62:10; sin fotogramas) |
| Disponibilidad | disponible (2026-10-24) |
| Procedencia | Watch 03ceb42f (v0.3.2), modo solo subtítulos (--engine local --detail transcript --no-whisper), subtítulos automáticos de YouTube (es), sin fotogramas, yt-dlp 2026.10.21. Es un análisis de transcripción, no un análisis visual del video. |
| Revisión de datos sensibles | 2026-10-24: hasta ~38:00 sin teléfonos, correos ni claves. Se oyen nombres de pila de asistentes del chat en vivo (no se reproducen) y se muestra un bot de prueba cuyos datos no se conocen por falta de imagen. El tramo 38:00-62:10 no se revisó. |

## Alcance
Clase en vivo con preguntas del chat. Se leyó la transcripción del 00:14 al ~38:00; faltan unos 24 minutos. Las referencias visuales («acá», «este botón», «esta tira») no se pudieron ver; se describe solo lo dicho. Correcciones obvias del subtítulo: «Lucit/UCI/Luidit» = Lucid(Bot), «prom» = prompt, «Grock» = Grok; «Dropy» podría ser Dropi (dudoso).

## Explicado por la fuente
- [02:58] Objetivo del curso: de lo básico (recorrer la plataforma) a ejemplos con etiquetas y campos personalizados; varias clases hasta nivel avanzado, lunes, miércoles y viernes a las 17:00 (zona horaria no dicha). Las clases quedan grabadas en el canal y luego irán a Skool [04:21-04:32]. No se limita a la plantilla B3 [07:50-08:03].
- [04:05] Panel de inicio (panel.lucidbot, transcrito «panel.lucitbot») con reportes. Canales: solo un canal por tipo (un Messenger, un WhatsApp, un Instagram, un TikTok…) [04:54-05:09].
- [05:11] Reportes: contactos totales, nuevos, activos (según filtro), tiempo de respuesta promedio y de primera respuesta; gráficas de contactos por administrador, interacción del bot frente al humano, conversaciones movidas de humano a bot, mensajes recibidos y enviados, contactos por canal y por origen [05:11-06:46].
- [06:46] Centro de ayuda a la derecha: tutoriales cortos y correcciones de errores; el ponente admite que no está muy actualizado y que lo volverán a nutrir [06:48-07:19].
- [07:22] Perfil: nombre, cerrar sesión, chatbots que administra, cuentas de acceso (correo, Google, Facebook); la cuenta vinculada determina dónde llega la notificación al administrador (correo o Messenger de Facebook) [08:20-09:06].
- [09:08] Inbox: filtros de conversaciones con bot o con humano; búsqueda por nombre o teléfono; agregar un contacto individual (teléfono, correo, nombre, género) [09:11-09:42]. Filtros: seguimiento (estrella), no leídos, sin respuesta del administrador, archivados, bloqueados [09:51-10:28]. Filtro avanzado con «más condiciones» (ejemplo: etiqueta «compra realizada» y ciudad contiene «Medellín»), útil también para mensajes masivos [10:36-11:35].
- [11:42] Chat: interruptor para encender el bot (la explicación sobre la franja lila es confusa en el subtítulo) [11:48-12:01]; estrella de seguimiento manual; menú de tres puntos con marcar seguimiento o no leído, archivar, bloquear y eliminar [12:03-12:22]. Archivar permite seguir hablando y enviar flujos; bloquear apaga el bot y nadie puede responder [12:25-12:44]. Eliminar un contacto es irreversible [12:47-12:52].
- [12:54] Pregunta sobre cuántos productos admite la plantilla B3: con GPT «4 mini» hasta unos 60 productos; con «5 mini» y razonamiento no hallaron límite (unos 150 probados, quizá más de mil); recomienda Grok si hay muchos, por costo [13:03-13:40]. Cifras dichas en directo, sin verificar.
- [13:44] Barra inferior del chat: icono del canal; plantillas de mensaje (necesarias tras 24 h sin hablar con el cliente en WhatsApp usado desde LucidBot) [13:59-14:13]; enviar un flujo; crear cita; emoji; respuestas almacenadas (rápidas); sugerencias de respuesta con IA según el historial; nota de voz; adjuntos (en WhatsApp: video 16 MB e imagen ~8 MB, «si no está mal»); biblioteca de medios [14:15-15:43].
- [15:50] Llamadas: aún no se pueden hacer por API desde LucidBot hacia otro número, solo recibirlas [15:50-15:58]. Recomendación: usar WhatsApp API en vez de la app WhatsApp Business, porque el teléfono hace de servidor y hay demoras; la app solo da la ventaja de publicar estados [16:01-16:30]. Los flujos pueden organizarse en carpetas [16:34-16:39].
- [16:41] Panel derecho del contacto: teléfono, ID de contacto, hora local, país y campos recolectados por las plantillas (ciudad, provincia…). Soporte pide tenerlo visible porque ahí llegan observaciones de errores de subida de pedidos [16:44-17:31].
- [17:34] Pipeline/CRM: tarjeta con nombre de oportunidad, asignado, prioridad, estado (abierto, ganado, perdido, para métricas), etapa y vencimiento [17:41-18:35]. Notas: ahí se ve si la subida de pedidos de una integración fue exitosa o falló [18:50-19:06]. También medios, etiquetas aplicadas y secuencias suscritas (mensaje posterior a una suscripción, p. ej. una hora después) [19:08-19:32].
- [19:34] Novedad (desde «el sábado», fecha no precisada): registro de errores del contacto en el panel derecho; antes se entraba por «más informaciones» [19:34-19:52]. «Más informaciones» muestra los flujos activados y el registro de errores [19:59-20:14].
- [20:19] Conversión: el ponente cita clientes con unos 18 % y 14 % en campañas de WhatsApp, según producto y automatización [20:34-20:50]. Dato anecdótico, sin verificar.
- [21:04] Flujos de trabajo: acciones que ejecuta el bot (mensaje, imagen, IA conversacional) [21:11-21:30]. Etiquetas: sirven para filtrar y saber en qué parte del proceso está un lead; pueden automatizar CRM y pipeline [21:36-22:03].
- [22:10] Campos personalizados (datos de cada contacto, p. ej. dirección) frente a campos del bot (iguales para todos, p. ej. tipos de notificaciones) [22:12-22:51].
- [22:53] Registro de errores general de la plataforma, con enlace al chat del usuario afectado [22:55-23:12].
- [23:15] Contactos: buscar, exportar (acciones, exportar datos; útil como respaldo) y filtrar con las mismas condiciones (p. ej. total a pagar, productos ordenados, historial de compras contiene «pantalones») [23:26-24:52]. Importar CSV: mapear teléfono, email, nombre y apellido; añadir una etiqueta (p. ej. la fecha de la carga); mapear columnas a campos personalizados como historial de compras [25:49-27:35].
- [27:30] Archivados y bloqueados se pueden ver desde el filtro del inbox; no desaparecen [27:32-27:47].
- [27:50] Disparadores: acción que ejecuta el bot según lo que pide el usuario (fotos de producto, catálogo, manual…). El bot no puede enviar multimedia sin disparador [27:53-28:28]. Conviene un nombre descriptivo («fotos camiseta», no «disparador 001») porque el prompt lee los nombres [28:41-28:55]. Se define cuándo se activa, qué dato extraer y dónde guardarlo (nombre, ciudad) y qué flujo lanza [29:02-30:32]. El ponente no recomienda usar el campo «mensaje» del disparador porque con OpenAI da problemas; mejor enviar el mensaje desde el flujo [30:41-30:54].
- [31:10] Agentes: sección nueva (antes el prompt estaba en ajustes); se pueden crear varios agentes sin borrar el anterior (p. ej. computadoras, teléfonos) [31:10-31:50]. Estructura nueva: prompt (instrucciones) arriba y «mensajes del prompt» (ejemplos usuario/asistente) abajo; antes los ejemplos iban dentro del prompt. Los ejemplos son guía, no respuestas fijas [33:11-34:27].
- [34:30] Herramientas del agente: los prompts nuevos traen por defecto «connect user to human»; el ponente recomienda quitarlo porque conecta con un humano sin avisar, y poner disparadores a medida [34:34-34:49]. Límite orientativo: unos 45 disparadores con 4.1 mini; más, y se interfieren [34:51-35:07].
- [35:10] Hasta tres modelos en cascada: p. ej. 4.1 mini por defecto, si cae pasa a Gemini y luego a xAI (transcrito «XII»); solo si el agente se usa libre, no dentro de un flujo [35:14-35:46].
- [35:51] En la plantilla B3 de Lucid Sales los disparadores funcionan distinto (estructura JSON) [35:58-36:06]. Regla: si el prompt y el disparador se contradicen, gana el prompt; no se pueden tener dos reglas para la misma acción [36:08-37:05].
- [37:07] Dónde guardar la base de conocimiento de productos: puede ir en un campo del bot para que quien actualiza precios no toque el prompt y no borre reglas por error (no hay forma de recuperarlas) [37:15-37:52].

## Nuestra interpretación
- Puntos para una auditoría: (1) comprobar que no quede la herramienta por defecto «connect user to human» [34:34-34:49]; (2) buscar contradicciones entre reglas del prompt y disparadores [36:08-37:05]; (3) contar los disparadores por agente frente al modelo [34:51]; (4) revisar el orden de los modelos de respaldo [35:10]; (5) comprobar que el canal sea WhatsApp API y no la app Business [16:01]; (6) separar el conocimiento de producto del prompt [37:15].
- Los reportes del panel [05:11-06:46] son una fuente de métricas (tiempos de respuesta, traspasos humano/bot). Sus nombres exactos requieren comprobación en el panel.
- Las cifras de modelos (4.1 mini, 5 mini, límites de productos y disparadores) pueden estar desactualizadas; tratarlas como antiguas hasta comprobarlas. La mención de «5 mini» sugiere que el video es posterior a ese lanzamiento.
- Eliminar contacto (irreversible) y bloquear [12:25-12:52] deben quedar fuera del alcance automático según la política de autonomía.
- Las integraciones de pedidos dejan huellas en notas y registro de errores [16:44-19:06]; útil para una auditoría de solo lectura.

## Comprobado en LucidBot
Nada comprobado.

## Procedimientos
1. Filtrar conversaciones con condiciones múltiples [10:36-11:35].
2. Importar contactos desde CSV y mapear campos [25:49-27:35].
3. Crear un disparador [28:31-31:06].
4. Crear un agente, añadir disparadores como herramientas y definir modelos de respaldo [31:52-35:46].

Pasos tal como los explica el ponente; no se ejecutó ninguno. Falta lo posterior a 38:00.

## Capturas
Ninguna (no hay fotogramas).

## Transcripción revisada
pendiente; la transcripción completa queda en la caché local.
