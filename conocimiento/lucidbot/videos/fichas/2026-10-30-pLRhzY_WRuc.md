# INTRO - Plantilla Estándar V3

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=pLRhzY_WRuc |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-10-22 (comprobado en Chrome) · 1:10 |
| Tarea | Ronda R-20261030-01. Subtítulos obtenidos el 2026-10-29 a las 11:27, tras instalar yt-dlp-ejs 0.8.0 (H20) |
| Cobertura | **Transcripción obtenida leída entera** (subtítulos automáticos en español, 65 segmentos del subtítulo crudo fusionados en 2 bloques; en `estudio-videos/cache/`). **Cobertura de la fuente por verificar**: el último segmento empieza en 01:01 y el video dura 1:10; no se comprobó si el final está cortado. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos: «prom» es casi seguro «prompt». Es la introducción de una serie («comencemos con el tutorial»): no incluye pasos de configuración |

## Qué explica (según el audio)
- **[00:00-00:20] Para qué sirve**: el «asistente estándar» se puede usar en cualquier nicho creando un prompt, llenando algunos campos del bot y cambiando algunas imágenes (paráfrasis).
- **[00:20-00:41] Humanización**: es la primera plantilla «con humanización» (cita parcial). Permite fijar un tiempo de retraso para que el bot no responda al instante. Los mensajes del cliente que llegan durante ese tiempo se **agrupan** y se responden con un solo mensaje (paráfrasis).
- **[00:41-00:58] Respuesta en varios mensajes**: la respuesta larga puede dividirse en **hasta cinco mensajes** distintos para leerla con más comodidad (paráfrasis; la cifra es del audio).
- **[00:58-01:01] Cierre**: da paso al tutorial.
- El audio no dice dónde se configuran el retraso ni la división en mensajes, ni con qué límites, aparte de los cinco mensajes.

## Pendiente de revisión visual
- Dónde están en el panel el tiempo de retraso y la división en mensajes.
- Qué campos del bot rellena la plantilla.

## Relación con la documentación
- **No aparece en la documentación ya revisada.** Se buscó «agrup», «humaniz», «retraso» y «cinco mensajes» en `cobertura-2026-10-27.md`, `sintesis-plataforma-api-crm.md`, `sintesis-flujos-integraciones-ia.md` y `videos/sintesis-videos-2026-10-26.md`, sin coincidencias sobre esta función. Lo único parecido, «el disparador solo ve unos 5 mensajes recientes» (síntesis de videos, línea 183), habla de otra cosa.
- Queda como afirmación del video, por contrastar con la ayuda oficial.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- En los bots de un cliente, si usan esta plantilla, revisar que el tiempo de agrupamiento no retrase respuestas urgentes, como un reclamo o un pedido.
- Revisar si las respuestas divididas en varios mensajes llegan en orden y completas.
- Nada de esto está comprobado en una cuenta real.
