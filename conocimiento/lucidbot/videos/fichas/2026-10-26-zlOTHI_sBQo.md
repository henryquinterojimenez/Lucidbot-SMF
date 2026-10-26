# Crea tu Prompt con nuestro GPT de Lucid Bot

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=zlOTHI_sBQo |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-06-28 · 3:38 |
| Tarea | T-20261026-10 (ronda R-20261026-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 156 segmentos del subtítulo crudo, fusionados en 5 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; el nombre de la plataforma sale como «lucid Bot». Sin puntuación y con errores («pront», «prom», «openat gpt», «aadido»). El subtítulo termina en una frase de cierre (último segmento 03:35 de 3:38). Contenido de junio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:49] Generador de prompts**: crear un prompt con el GPT de LucidBot en ChatGPT. Se pulsa «generador de prompts chat gpt», se elige la opción de ayuda para crear un prompt para el negocio y se responden las preguntas del GPT; el ejemplo dice que si el bot se especializa en ventas se escribe ventas, y se da el nombre de la empresa (paráfrasis).
- **[00:49-01:35] Resultado**: tras responder, se envía y el GPT entrega un prompt que según el audio «está listo para utilizar» (cita parcial). El audio avisa de responder con información real del negocio y de que se puede agregar, modificar o eliminar información con el GPT en cualquier momento (paráfrasis).
- **[01:35-02:21] Ajuste y copia**: el ejemplo añade una instrucción para consultas de compras al por mayor; luego se copia la respuesta del GPT y se vuelve a LucidBot (paráfrasis).
- **[01:35-02:21] Pegado en la plataforma**: ajustes, integraciones, campo de OpenAI GPT (el subtítulo dice «openat gpt»), editar, pegar el prompt y borrar el texto del GPT que no sea del negocio, como «perfecto te ayudaré con este pront» (cita parcial).
- **[02:21-03:07] Activar y guardar**: continuar, activar un campo «para que open cargue de todas las respuestas» (cita parcial; el audio no nombra el campo) y guardar.
- **[02:21-03:35] Prueba**: reportes, elegir el canal (el ejemplo usa WhatsApp), escanear el código QR o copiar el enlace, y mirar la conversación en la bandeja de entrada. El audio afirma que la inteligencia artificial funciona para todos los canales (paráfrasis).
- **[03:07-03:35] Cierre**: el prompt se puede reeditar en ajustes, integraciones, OpenAI, editar; con más información y reglas responde mejor (paráfrasis).

## Pendiente de revisión visual
Qué campo exacto se activa para que OpenAI responda todo (posible 'Respuesta predeterminada', interpretación no confirmada por el audio), el aspecto del GPT y de su resultado, y los menús reales. No se ve cómo es el prompt generado.

## Relación con la documentación
- `conocimiento/lucidbot/tienda-y-herramientas.md`: T-08 'Generador de Prompts LucidBot' (GPT en ChatGPT), estado **Pendiente de acceso** (sin sesión solo se ve el armazón). Este video es la fuente del flujo de uso del GPT; el GPT en sí no se ha comprobado.
- R2-57, artículo 8899248 'Mejora el servicio al cliente con OpenAI ChatGPT' (Leída; `sintesis-flujos-integraciones-ia.md`): el prompt global vive en Ajustes > Integraciones > OpenAI ChatGPT con la opción 'Respuesta predeterminada', que consulta a OpenAI con cada mensaje que no coincida con una respuesta automática; las respuestas automáticas tienen prioridad. Es coherente con la ruta del audio, pero el audio no habla de esa prioridad ni de que cada mensaje genere una llamada.
- Los videos ya fichados 2026-10-25-stHD9yO6cgA y 2026-10-25-xcUd6HAyz28 también tratan el generador de prompts.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Pedir al cliente el prompt vigente y compararlo con la estructura que produce el GPT; revisar que no queden restos de texto del GPT dentro del prompt pegado.
- Revisar si el prompt incluye reglas para casos como compras al por mayor, y si el bot responde con IA en todos los canales, como afirma el audio.
- Considerar el riesgo de pegar datos del negocio en un GPT de terceros.
- Nada de esto está comprobado en una cuenta real.
