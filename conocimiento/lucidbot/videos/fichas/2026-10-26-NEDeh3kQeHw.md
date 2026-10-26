# Recorrido inicial en la creación de flujos

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=NEDeh3kQeHw |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-07-04 · 4:19 |
| Tarea | T-20261026-12 (ronda R-20261026-03) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 232 segmentos del subtítulo crudo, fusionados en 6 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos y sin puntuación. El último segmento del subtítulo crudo está en 04:16 y cierra con la frase de resumen, así que no parece cortado. El audio señala con «esta opción» muchos elementos de pantalla; sin imagen no se sabe cuál es cada uno. Los nombres de dos integraciones salen ininteligibles («clock», «el laps»). La plataforma sale como «lucid Bot». Contenido de julio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:45] Crear un flujo y el paso inicial**: abrir los flujos de trabajo, añadir uno nuevo y ponerle nombre. Sobre el paso inicial, describe opciones de menú para obtener un enlace de prueba, copiar el ID del paso, renombrarlo, duplicarlo con toda su configuración y eliminarlo con el icono de la caneca (paráfrasis).
- **[00:45-01:30] Tipos de paso y canal**: con doble clic derecho fuera de los pasos salen las opciones «Enviar mensaje iniciar flujo acciones condición Enviar correo electrónico dividir tráfico esperar página de inicio Añadir notas». Al abrir un paso, la primera opción elige el canal («omnicanal o un canal en específico»).
- **[01:30-02:16] Añadir contenido y acciones**: contenido posible: «Enviar texto imagen tarjeta de presentación video gif y otros archivos», además de mostrar que se está escribiendo por un tiempo y obtener información del usuario. En «acciones» aparecen las integraciones activas (se nombran ChatGPT y hojas de cálculo, y otras que el subtítulo no deja leer) y acciones como «Añadir o quitar etiquetas notificar a administradores establecer o eliminar Campos personalizados suscribirse o darse de baja a una secuencia o a una transmisión borrar información del usuario y hacer solicitudes a Api externa».
- **[02:16-03:01] Bandeja de entrada, más opciones y Messenger**: acciones de bandeja: «transferir conversación a un humano o a un Bot asignar conversación a un administrador quitar tarea Añadir nota a contacto marcar o quitar seguimiento a la conversación archivar desarchivar chat y bloquear contacto». En más opciones: «iniciar otro flujo paso de un flujo o paso externo y cancelar entrada de usuario pendiente». Para Messenger menciona añadir contacto a un público personalizado «entre otros». También se pueden reordenar las acciones arrastrando (paráfrasis).
- **[03:01-03:47] Duplicar, eliminar, conector y menú del flujo**: duplicar o eliminar una acción, «continuar» crea el conector y la siguiente acción, y el conector se elimina con una papelera. En los tres puntos del flujo: renombrar y duplicar, obtener enlace para ejecutarlo, «copiar en otra cuenta», «obtener código json», ver analíticas, ver versiones anteriores y eliminar (paráfrasis salvo lo citado).
- **[03:47-04:16] Mapa y cierre**: opciones para «restablecer y recuperar acciones ejecutadas en el flujo» (sin más detalle en el audio), organizar todos los pasos, ampliar o reducir el mapa y ejecutar el flujo. Cierra con un resumen del recorrido.

## Pendiente de revisión visual
Dónde está cada icono y menú; qué hace exactamente «restablecer y recuperar acciones ejecutadas» (el audio no lo aclara); qué contiene «obtener código json» y «copiar en otra cuenta»; la lista real de integraciones que salen en acciones; si «página de inicio» es un tipo de paso o un texto mal transcrito; qué botón publica el flujo (el audio no habla de publicar).

## Relación con la documentación
- R2-07 · artículo 8900365 'Empezar con Lucid Bot' (Leída el 2026-10-23, contenido casi solo en imágenes; `sintesis-flujos-integraciones-ia.md`): según la síntesis (§3.1) respalda el constructor visual (el paso inicial lo cita con R2-21 y R2-60), pero al estar en imágenes no permite contrastar el detalle del recorrido.
- R2-13 · 9523610 'Cómo duplicar flujos' (Leída): menú del flujo con «Duplicar». Coincide con el audio sobre duplicar el flujo.
- R2-14 · 9524030 'Cómo ver analíticas de flujos' (Leída): coincide con la opción de ver analíticas.
- R2-17 · 9524805 'Cómo restaurar una versión anterior de un flujo publicado' (Leída, actualizado 2025-05-22): versiones del flujo con 'Restaurar'. Coincide con ver las versiones anteriores.
- R2-19 · 9524873 'Dividir el tráfico en un flujo' (Leída) y R2-16 · 9524593 'Cómo agregar textos a flujos' (Leída): corresponden a tipos de paso que el audio solo nombra.
- Las acciones de bandeja tienen artículos propios en la colección de Flujos (por ejemplo R2-26 · 9528073 «Asignar conversación a un administrador», Leída; R2-23 · 9524993 sobre archivar, Localizada); no se contrastó su contenido con el audio.
- «Copiar en otra cuenta» y «código json»: R2-63 · 8901370 'Copiar flujos a otras cuentas utilizando plantillas' (artículo de otra colección, según la síntesis) trata el copiado entre cuentas con plantillas; la síntesis anota que ninguna fuente describe una exportación a archivo. No se puede afirmar que sea lo mismo que la opción del video.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Usar este recorrido como lista de tipos de paso y acciones a inventariar en los flujos de un bot (acciones de bandeja, solicitudes a API externa, campos y etiquetas).
- Comprobar si el menú del flujo ofrece de verdad ver versiones, copiar a otra cuenta y código JSON, porque podrían servir de respaldo o reversión.
- Revisar si hay pasos duplicados con configuraciones divergentes.
- Nada de esto está comprobado en una cuenta real.
