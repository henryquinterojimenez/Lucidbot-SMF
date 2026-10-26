# Cómo integrar ChatGPT OpenAI en tu cuenta de LucidBot 2

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=Gkzvibg0ysE |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-07-03 · 6:14 |
| Tarea | T-20261026-12 (ronda R-20261026-03) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 292 segmentos del subtítulo crudo, fusionados en 9 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos y sin puntuación. El último segmento del subtítulo crudo está en 06:11 y cierra con la frase sobre el siguiente video, así que no parece cortado. Faltan las cifras en dólares (aparece «con un mínimo de $» sin importe, y en el ejemplo de recarga automática solo se oye el «10» del segundo campo). La plataforma sale como «lucid Bot», la dirección del panel como «panel.lcd bot.co» y 'API keys' como «app Keys». Contenido de julio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:45] Crear la llave en OpenAI**: entrar a la plataforma de OpenAI («platform openai.com»), iniciar sesión (correo, Google, Microsoft o Apple), abrir el panel y la opción de claves de API, y elegir crear una nueva clave secreta. A veces pide verificar un número de teléfono (paráfrasis).
- **[00:45-01:31] Nombre, copia y pago**: se le pone un nombre cualquiera a la clave (en el ejemplo, «lucid Bot», el nombre de la plataforma de chatbots) y se avisa que hay que copiarla porque «después de cerrar esta ventana no podrás acceder a ella nuevamente». Para usar la API hay que agregar fondos: en configuración, facturación, datos de pago y tarjeta (paráfrasis).
- **[01:31-02:16] Saldo y recarga automática**: se añade crédito con un mínimo (cifra no recogida en el subtítulo). El audio estima que con 5 en ChatGPT 3.5 «podrías tener entre 1000 y 2000 conversaciones» (la frase «con 5» está incompleta en el subtítulo). Explica la recarga automática: un monto mínimo que la dispara y un monto al que se recarga (paráfrasis).
- **[02:16-03:03] Conectar en LucidBot**: «navega a la sección ajustes Haz clic en la opción integraciones haga click en opena gpt seleccione la opción conectar ahora», y pegar la llave. Allí se escribe el 'prompt del sistema' (en el audio sale «prom del sistema»): información del negocio, reglas de respuesta (ejemplo: «ser conciso y usar menos de 60 palabras»), servicios, productos con precios y el flujo de la conversación, incluido el mensaje de bienvenida.
- **[03:03-03:48] Ejemplo y siguiente video**: el ejemplo es un consultorio odontológico. Recomienda ver otro video para crear un prompt inicial con el GPT de LucidBot (paráfrasis).
- **[03:48-04:34] Elegir modelo**: en «más opciones» se elige el modelo, de ChatGPT 3.5 Turbo a ChatGPT 4. Dice que 4.0 es el más avanzado pero más caro; en este bloque afirma que el 4 Turbo es 20 veces más caro que el 3.5 Turbo y en el siguiente que «el chat gpt 4 es 10 veces más caro que el chat gpt 3.5 Turbo». Los precios están en la página de precios de OpenAI. Sugiere empezar con 3.5 Turbo y dice que se puede cambiar de modelo cuando se quiera (paráfrasis).
- **[04:34-05:19] Activar y probar**: pulsar continuar y asegurar que la función esté activada para que la IA responda sola. Para probar, ir a reportes, elegir el canal (en el ejemplo, WhatsApp) y escanear el código QR o abrir el enlace (paráfrasis).
- **[05:19-06:11] Verificar y cierre**: revisar en la bandeja de entrada que llegó el mensaje de prueba y conversar con la IA. Anuncia otro video para crear el prompt del negocio.

## Pendiente de revisión visual
Los menús exactos y su ubicación en el panel de LucidBot y en el de OpenAI; el aspecto del campo del prompt y si tiene límite de caracteres; qué botón activa «esta función» y dónde queda; la lista real de modelos disponibles hoy y sus nombres. Los importes mínimos de recarga no se pueden leer en el audio.

## Relación con la documentación
- R2-57 · artículo 8899248 'Mejora el servicio al cliente con OpenAI ChatGPT' (Leída el 2026-10-23, actualizado 2024-04-17; `sintesis-flujos-integraciones-ia.md`, §3.8): indica la clave de API en Ajustes > Integraciones > OpenAI y llama al prompt 'el cerebro' del bot. Coincide con el audio en la conexión y en la importancia del prompt. El audio no menciona la opción 'Respuesta predeterminada' ni la prioridad de las respuestas automáticas sobre OpenAI que recoge esa síntesis; no se puede decir si «esta función» del audio es esa opción.
- R2-03 · colección «OpenAI» (9700311, 5 artículos; cuenta dentro de los 196 de `cobertura-2026-10-25.md`): es el contexto de este tema; no se comparó artículo por artículo con otros de la colección.
- R1-13 · artículo 9000632 'Errores comunes' (Leída, capturas no vistas; `sintesis-plataforma-api-crm.md`): indica que OpenAI usa la cuenta y el saldo propios del cliente y que los errores de cuota o límite se resuelven recargando créditos. Es coherente con la parte del audio sobre agregar fondos. Esa síntesis anota que cita modelos antiguos, así que la lista de modelos del video (julio de 2024) puede estar desactualizada.
- 10908252 'Primeros pasos' (Leída, 25 de marzo de 2025; `cobertura-2026-10-25.md`): recomienda empezar por la IA (OpenAI). Es consistente con el orden del video.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Comprobar de quién es la cuenta de OpenAI de cada bot, quién guarda la llave y si hay saldo o recarga automática; un saldo agotado cortaría las respuestas de IA.
- Revisar qué modelo usa cada bot frente a su necesidad y su costo, y dónde vive el prompt (aquí, en la configuración principal).
- Verificar que la llave no aparezca en informes ni capturas (regla de secretos del repositorio).
- Nada de esto está comprobado en una cuenta real.
