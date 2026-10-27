# 4. Clonar voz y recomendaciones

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=Jn3mlRbHwQs |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-07-11 · 5:50 |
| Tarea | T-20261027-21 (ronda R-20261027-03) |
| Cobertura | **Transcripción leída en parte** (subtítulos automáticos en español, 316 segmentos del subtítulo crudo, fusionados en 8 bloques; en `estudio-videos/cache/`). El subtítulo se corta a mitad de frase en [05:40] («los audios desde la plataforma de Sí, por»); el video dura 5:50 y falta el final. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con muchas marcas «[música]» intercaladas. El audio no dice "Lucid Voice": habla de «clonar voz», de «Lucit Flash» y de subir el audio a «la plataforma de Lucitbot»; que la herramienta sea Lucid Voice es una interpretación (es el 4.º video de la serie numerada de Lucid Voice e incrustado en el artículo 11828347). La lista de formatos de audio sale cortada por el subtítulo. Contenido de julio de 2025 |

## Qué explica (según el audio)
- **[00:04-00:51] Restricciones del audio de muestra**: se entra en «clonar voz». Restricciones: «no audios de más de 5 minutos y que no sean audios que pesen más de 20 megas». Formatos: MP3, M4A y otros que el subtítulo no recoge bien (paráfrasis). Si se pasa de esos límites, sale un error (paráfrasis).
- **[00:51-01:38] Clonación y calidad**: se pone un nombre a la voz, se confirma y se pulsa «convertir»; tarda «aproximadamente unos 20 segundos» (cita parcial). Recomendaciones: grabar con un buen micrófono (puede ser el de un celular), sin ruidos externos, y «que no sea una persona leyendo» (cita parcial), porque se nota (paráfrasis). Las muletillas no son problema; según el audio hacen la voz más natural (paráfrasis).
- **[01:38-02:23] Ajustes de la voz**: se puede escuchar la voz y configurar una emoción: feliz, triste, enojo, temor, disgusto, sorpresa o neutral (paráfrasis). Hay dos versiones, una «flash» de algo menor calidad y otra más cara; recomienda probar ambas, aunque «con Lucit Flash eh pueden trabajar perfectamente» (cita parcial).
- **[02:23-03:10] Más ajustes**: velocidad, volumen, tono, «frecuencia de muestreo, tasa de bits y canales». Recomienda probar, pero dice que se puede usar con la configuración predeterminada (paráfrasis).
- **[03:10-03:55] Voz pública o privada y crear audios**: la voz se puede dejar pública para que otras personas la usen, u ocultarla para que quede privada (paráfrasis). Se guarda la configuración. Para crear un audio se pega el texto, se elige la voz y el idioma y se pulsa generar (paráfrasis).
- **[03:55-04:41] Descarga**: el ejemplo es un texto publicitario de una faja. El audio se descarga en MP3 para subirlo a LucidBot (por ejemplo, para mensajes iniciales) o a un editor de video para anuncios (paráfrasis).
- **[04:41-05:40] Advertencias**: los audios generados se pierden al cambiar de pestaña: «si ustedes cambian de pestaña, se van a eliminar», así que hay que descargarlos enseguida. En el texto no se deben poner emojis ni signos raros, solo comas y puntos: «nada de corchetes ni de signos extraños» (cita parcial), para evitar ruidos o pausas extrañas. Aquí se corta el subtítulo.

## Pendiente de revisión visual
La pantalla de «clonar voz», el nombre exacto de las dos versiones (el audio solo dice «flash» y «Lucit Flash»), el control de voz pública o privada, la lista completa de formatos aceptados y los idiomas disponibles. El final del video (últimos 10 segundos), que el subtítulo no recoge.

## Relación con la documentación
- 11828347 "Integración - Lucid Voice" (R2-38; Parcialmente revisada según `cobertura-2026-10-27.md`): entre sus encabezados está "Clonar voz" y este video es uno de sus 6 videos incrustados. El artículo no tiene texto con el que contrastar los límites (5 minutos, 20 MB) ni las recomendaciones.
- 9528271 "Agregar una nota de voz o audio al flujo" (R2-35; Leída según `cobertura-2026-10-27.md`): el audio se sube como mp3 comprimido desde Archivo > Audio. Encaja con el uso que propone el video (descargar el MP3 y subirlo a LucidBot); el artículo no menciona Lucid Voice.
- 10929000 "Integración - Elevenlabs" (Leída, `cobertura-2026-10-25.md`): otra opción de audios realistas; el video no la compara.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Si el bot convierte en voz las respuestas de la IA, revisar que el prompt evite emojis, corchetes y signos extraños, porque según el audio producen ruidos o pausas.
- Si la voz clonada es la de una persona del cliente, comprobar que esté marcada como privada y que haya autorización de esa persona.
- Los audios generados no quedan guardados en la herramienta; los mensajes iniciales con audio deberían tener su archivo de origen archivado por el cliente.
- Nada de esto está comprobado en una cuenta real.
