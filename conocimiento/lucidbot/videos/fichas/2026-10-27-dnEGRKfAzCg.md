# 6. Configuración de Mensajes Iniciales y asistentes de IA

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=dnEGRKfAzCg |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-07-11 · 4:53 |
| Tarea | T-20261027-21 (ronda R-20261027-03) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 234 segmentos del subtítulo crudo, fusionados en 7 bloques; en `estudio-videos/cache/`). El último segmento es [04:51]; el video dura 4:53. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con errores. El producto de voz sale como «Lucit Boys», «Lucid Boys», «los boys» o «los seat boys»; se entiende que es Lucid Voice (interpretación: el video es el 6.º de la serie numerada de Lucid Voice y está incrustado en el artículo 11828347). ElevenLabs sale como «elevlabs», «el levels» y «elevenlabs». El último segmento solo dice «No, no, no, no.», sin relación con lo anterior (interpretación: probablemente ruido o música mal transcritos). En la prueba aparece el nombre de pila de un contacto; aquí se omite. Contenido de julio de 2025 |

## Qué explica (según el audio)
- **[00:04-00:49] Mensaje inicial**: configura los mensajes iniciales y deja el asistente integrado con Lucid Voice. Entra en «versión dos, mensajes iniciales» y en «producto uno» (cita parcial), cuya configuración actual usa ElevenLabs. Se quita el paso de ElevenLabs y el de enviar el audio, porque «ya el mismo Lucit Boys envía el audio».
- **[00:49-01:34] Campo «respuesta»**: en el paso se elige la acción «establecer un campo personalizado» sobre el campo «respuesta», porque «los boys trabaja con todo lo que esté en el campo respuesta». Se escribe un saludo con el nombre del contacto (en el audio, «hola first name que estés teniendo un gran día») y después se inicia otro flujo, el de Lucid Voice, conectándolo (paráfrasis).
- **[01:34-02:20] Prueba**: desde la bandeja de entrada se envía al contacto el mensaje inicial uno; el saludo llega unos 3 segundos después (paráfrasis). Concluye que queda «probado que funciona bien el eh audio del saludo inicial». La transcripción no permite saber si lo que se oye es el audio generado o una lectura del texto (interpretación).
- **[02:20-03:05] Audios del asistente**: en el «asistente de ventas» de la versión 2 hay una rama para cuando el mensaje es audio; ahí se inicia otro flujo, el de Lucid Voice (paráfrasis). Lo mismo se repite en el asistente de postventa. Dice que «el chat GPT tiene una opción de que cuando le mandan audios pues se manda automáticamente a los boys» (cita parcial).
- **[03:05-03:57] Respaldo en texto**: «si por algún motivo los boys se llega a quedar sin créditos o llega a botar error, el sistema va a responder a la persona en texto». Antes, al acabarse el saldo de ElevenLabs, el bot dejaba de responder (paráfrasis). Prueba con un audio que pregunta por colores; la respuesta del bot habla de un producto en negro y beige y pide la talla (paráfrasis).
- **[03:57-04:51] Advertencia**: Lucid Voice toma el texto del campo «respuesta», lo convierte y lo envía. Si una automatización guarda el texto en otro campo, Lucid Voice no lo tomaría, porque «él toma lo que está en el campo respuesta» (paráfrasis más cita).

## Pendiente de revisión visual
Dónde están «versión dos» (carpeta, plantilla o versión de flujos), «mensajes iniciales» y «producto uno». Cómo se ve la rama «cuando es audio» del asistente de ventas y la opción de ChatGPT que manda audios a Lucid Voice. Cómo se llama exactamente el flujo de Lucid Voice que se inicia. Si el saludo y la respuesta de la prueba llegaron como audio o como texto.

## Relación con la documentación
- 11828347 "Integración - Lucid Voice" (R2-38; Parcialmente revisada según `cobertura-2026-10-27.md`): solo tiene encabezados, entre ellos "Agregar voz a flujos", y 6 videos incrustados, uno de ellos este. No hay texto con el que contrastar el audio.
- 10929000 "Integración - Elevenlabs" (Leída, `cobertura-2026-10-25.md`): describe ElevenLabs para audios más realistas. El video explica cómo sustituir ElevenLabs por Lucid Voice en el mensaje inicial; no dice que ElevenLabs deje de estar disponible.
- 10258260 "Cómo funciona el flujo del asistente principal" (R2-64, Leída en `sintesis-flujos-integraciones-ia.md`): la plantilla tiene una condición por tipo de archivo (audio, imagen) y detecta enlaces "http" para no convertirlos a voz. Coincide con la rama «cuando es audio» del video; el artículo no menciona Lucid Voice ni el campo «respuesta» según la síntesis.
- 9814431 "Cómo enviar un mensaje inicial para un solo producto" (Leída, `cobertura-2026-10-25.md`, MasterShop): el mensaje inicial se edita en una carpeta de la plantilla. El video usa otra estructura («versión dos», «producto uno»); no se puede afirmar que sea la misma plantilla.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Si el bot usa Lucid Voice, comprobar que todo texto destinado a voz se guarda en el campo «respuesta»; un flujo que use otro campo no generaría audio.
- Revisar que el respaldo en texto existe: con el saldo agotado o un error de voz, el bot debería seguir respondiendo por texto. Buscar en conversaciones respuestas que pasen de audio a texto como señal de saldo agotado.
- En bots que aún usen ElevenLabs, verificar qué ocurre al acabarse el saldo, porque el audio describe que antes el bot dejaba de responder.
- Nada de esto está comprobado en una cuenta real.
