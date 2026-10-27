# Cómo instalar la plantilla de MasterShop

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=GDQYe9TzOmg |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-09-02 · 1:41 |
| Tarea | T-20261027-06 (ronda R-20261027-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 87 segmentos del subtítulo crudo, fusionados en 3 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos sin puntuación; la plataforma sale como «lucid Bot» y la dirección como «panel.lcd bot.co Store diagonal». El nombre de la plantilla sale deformado («Master Shop asistente de ventas y a by Master Shop lucid Bot»). El último segmento empieza en 01:39 y cierra con un resumen, así que no parece cortado. Contenido de septiembre de 2024 |

## Qué explica (según el audio)
- **[00:00-00:46] Instalación**: ir a la tienda de plantillas, elegir la de MasterShop (asistente de ventas IA, según la transcripción deformada) y pulsar instalar. Luego, en flujos, abrir la carpeta de MasterShop: «Aquí encontrarás todos los flujos instalados de la plantilla de mastershop». Su uso se deja para otros videos.
- **[00:46-01:33] Ajustes de la plantilla**: elegir el país (ejemplo: Colombia). El audio dice que «por defecto este flujo estará asignado a asistente ia ventas por mensaje Master Shop» y pide seleccionarlo si no lo está; luego guardar.
- **[00:46-01:33] Desactivar respuestas automatizadas de OpenAI**: en ajustes > integraciones > «Open Ai chat gpt», comprobar que «la opción de respuestas automatizadas se encuentre desactivada» (cita parcial). Motivo: «si está activada el prom open inicial que se configura aquí en integraciones tomará control de la conversación aquí queremos que el flujo por defecto siempre responda».
- **[01:33-01:41] Cierre**: resumen de los pasos.

## Pendiente de revisión visual
Qué se ve en la sección de ajustes de la plantilla (además del país), dónde se asigna el flujo por defecto, cómo es el interruptor de respuestas automatizadas en la integración de OpenAI y qué flujos instala la plantilla. El audio no enumera los flujos.

## Relación con la documentación
- H-9816548 «Cómo instalar la plantilla de MasterShop - Asistente de Ventas IA» (Leída; `cobertura-2026-10-25.md`): mismo tema. Coincide en instalar la plantilla y en desactivar las «respuestas automatizadas» para que mande el flujo por defecto. El audio añade el ajuste de país y la asignación del flujo «asistente ia ventas por mensaje Master Shop».
- Aclara la duda de la ficha `2026-10-25-CojTW62UBsQ.md` (Respuestas automatizadas): en este video, el ajuste que se desactiva está, según el audio, en integraciones > «Open Ai chat gpt» y se refiere al prompt inicial de esa integración. Eso refuerza (sin confirmarlo visualmente) que no es la misma herramienta *Respuestas automatizadas* por frase activadora del artículo 9524095.
- En `cobertura-2026-10-27.md` y en las síntesis (`sintesis-*.md`) no hay artículo con este título.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- En cuentas con la plantilla de MasterShop, comprobar si las respuestas automatizadas de la integración de OpenAI están desactivadas; si están activas, el prompt de la integración podría tomar la conversación en lugar del flujo por defecto.
- Verificar el país configurado y qué flujo está asignado como flujo por defecto.
- Nada de esto está comprobado en una cuenta real.
