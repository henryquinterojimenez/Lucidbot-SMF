# Cómo enviar una ubicación desde una flujo

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=aHsvcXCijJA |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-07-02 · 1:02 |
| Tarea | T-20261026-11 (ronda R-20261026-03) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 45 segmentos del subtítulo crudo, fusionados en 2 bloques; en `estudio-videos/cache/`). La última marca es 00:59 y el audio termina repitiendo el objetivo del tutorial. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; el nombre de la plataforma sale como «lucid Bot» y, al final, solo «Bot». Sin puntuación. El audio no dice de dónde sacar las coordenadas. Contenido de julio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:07] Objetivo**: enviar una ubicación desde un flujo de trabajo en LucidBot.
- **[00:07-00:21] Crear el flujo**: acceder a «flujos de trabajo», elegir «Añadir», dar un nombre (ejemplo del audio: «ubicación prueba») y pulsar continuar.
- **[00:21-00:31] Contenido**: «Añadir contenido», opción «WhatsApp» y luego «ubicación» (paráfrasis).
- **[00:31-00:44] Dirección**: dar el nombre de la ubicación que se quiere compartir, copiar la dirección y pegarla (paráfrasis).
- **[00:44-00:51] Coordenadas**: buscar la longitud y la latitud, copiarlas y pegarlas en cada campo.
- **[00:51-00:59] Cierre**: continuar, elegir publicar y resumen del objetivo.

## Pendiente de revisión visual
Los nombres exactos de los campos, si la dirección y las coordenadas son obligatorias o alternativas, de dónde se copian las coordenadas (el audio solo dice «ve a buscar la longitud y latitud»), cómo se ve la ubicación en WhatsApp, y qué hace «publicar» sobre un flujo que ya esté en uso. El audio menciona la opción de WhatsApp; no dice si existe en otros canales.

## Relación con la documentación
- R2-37, artículo 9554734 'Cómo enviar una ubicación desde un flujo' ('Localizada', no leída; actualizado 2024-07-02, misma fecha que el video; `sintesis-flujos-integraciones-ia.md` y `cobertura-2026-10-25.md`, que lo lista entre los 15 que siguen 'Localizada'): mismo título. No se puede contrastar el contenido, porque nadie lo ha leído.
- 9530156 'Cómo Crear ubicaciones' (Herramientas, Leída, 27 de junio de 2024): crear ubicaciones con latitud y longitud. Es un tema cercano; el audio no menciona esa herramienta, así que no se afirma que sea el mismo procedimiento.
- 8900844 / R2-09 'Cómo obtener la ubicación del usuario en WhatsApp' (Leída): es el sentido contrario (recibir la ubicación del usuario), no este video.
- Procedencia: copias de Wayback; síntesis R2 leída el 2026-10-23 y cobertura el 2026-10-25. Los artículos están entre los 196 de la cobertura.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar los flujos que envían la ubicación del negocio y comprobar que las coordenadas y la dirección son correctas y coinciden entre sí.
- Verificar que los flujos de prueba (como el del ejemplo) no queden publicados en producción.
- Nada de esto está comprobado en una cuenta real.
