# PASO 8 - Automatización de Comentarios

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=tuCGJVZYz_g |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 2:53 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 162 segmentos del subtítulo crudo, fusionados en 4 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos. El audio no nombra la plataforma. Fecha sin dato. Las opciones se nombran de palabra, pero no se ve su texto exacto en pantalla |

## Qué explica (según el audio)
- **[00:00-00:34] Dónde**: en herramientas hay dos funciones, «automatización de comentarios en Facebook y automatización de comentarios en Instagram». Se crea una nueva con un nombre cualquiera; la configuración se repite en ambas redes (paráfrasis).
- **[00:34-00:52] Configuración base**: «seleccionar siempre todas las publicaciones» (cita parcial); en respuesta privada se elige el flujo principal y en respuesta pública el flujo de comentarios (paráfrasis).
- **[00:52-01:09] Excluir y ocultar**: se escriben palabras y se marca ocultar comentarios con esas palabras; así «el mismo bot se va a encargar de limpiar tus redes sociales».
- **[01:09-01:35] Opciones de respuesta**: responder solo a nuevos contactos («cosa que no recomiendo tanto»); responder solo una vez a cada usuario en el post, que recomienda activar para que la conversación siga por mensaje directo, donde el bot atiende hasta la compra o el agendamiento (paráfrasis).
- **[01:35-02:00] Otras opciones**: «me gusta» en el comentario, activo; responder a usuarios que ya comentaron en otro post; no responder a las respuestas de los comentarios (a gusto de cada uno); rastrear si un usuario etiqueta a otros, que considera poco importante (paráfrasis).
- **[02:00-02:41] Demora**: en «responder después de» recomienda aleatorio en 3 minutos para que no parezca un bot (paráfrasis).
- **[02:41-02:51] Activar**: «tenemos que activar la automatización porque sin eso no va a responder nada» (cita parcial). Para Instagram se repiten los mismos pasos.

## Pendiente de revisión visual
El menú Herramientas y los nombres exactos de las opciones, el campo de palabras excluidas frente al de ocultar (el audio los mezcla en un solo paso), los valores posibles de «responder después de» y el interruptor de activación. No se ve qué contienen el «flujo principal» y el «flujo comentarios» del ejemplo.

## Relación con la documentación
- H-9524102 «Cómo automatizar los comentarios de facebook por publicación» (Leída): elegir flujo, 5 variantes de respuesta para evitar bloqueos de Facebook, ocultar por palabras. El audio no menciona variantes de respuesta pública; usa un flujo.
- H-9529874 «Automatización de comentarios en Instagram» (Leída): respuesta pública y ocultar por palabras. Coincide.
- 8900454 y 8896331 (Leídas según `cobertura-2026-10-27.md` §3.1): todas las publicaciones o una concreta, respuesta privada y pública, excluir palabras, responder a no suscriptores, «Me gusta» automático, responder a respuestas y ocultar por palabras. Coincide en casi todo; el audio añade «responder solo una vez», «rastrear si un usuario etiqueta a otros usuarios» y la demora aleatoria, que esos artículos no citan según la cobertura.
- H-9508991 «Cómo ocultar comentarios en Facebook» (Leída): ocultar por lista de palabras. Coincide.
- Hallazgo 8 de la cobertura del 2026-10-25: la automatización de comentarios de Instagram no funciona en anuncios (H-8895779). El audio no lo menciona.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Comprobar que la automatización está activada en cada red y que los flujos de respuesta privada y pública existen.
- Revisar la lista de palabras ocultadas (que no oculte quejas legítimas) y si hay demora configurada.
- Revisar si responde varias veces al mismo usuario en un post.
- Nada de esto está comprobado en una cuenta real.
