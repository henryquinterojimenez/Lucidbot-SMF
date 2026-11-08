# PASO 6 - Crea tu Prompt

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=fhrcXXl7FTo |
| Canal / fecha | Lucid Bot (@lucidbotco) · sin dato (fecha no registrada en el inventario) · 2:33 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 128 segmentos del subtítulo crudo, fusionados en 4 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos («prom» por prompt, «promucit»). El título dice PASO 6, pero el audio termina con «la tercera parte de la configuración». Al inicio el audio habla de «un mensaje de bienvenida», mientras que el PASO 4 (5tOVSeR2cXw) lo llamó «mensaje de agradecimiento»; no se sabe si es el mismo campo. |

## Qué explica (según el audio)
- **[00:00-00:45] Generador de prompt**: tras configurar el sistema del bot, «Ahora nos falta el cerebro de esta operación.» Ruta: herramientas de ayudas, generador de prompt, ir a la página; se abre una página de GPT y se pulsa «ayúdame a crear mi prom» (paráfrasis). El asistente pregunta nombre de la empresa, de qué trata, objetivo y productos.
- **[00:45-01:30] Uso del resultado**: también pregunta preguntas frecuentes y genera un prompt. Recomienda leer con detenimiento cada pregunta. El prompt no es definitivo: es la base para mejorar con reglas y flujos de conversación (paráfrasis).
- **[01:30-02:15] Completar y pegar**: se pueden añadir datos que no se dieron, como el nombre del asesor (paráfrasis). Se copia el prompt «sin el flujo de conversación» (cita parcial) y se pega en el asistente principal. El flujo de conversación va en la parte de abajo.
- **[02:15-02:33] Flujo de conversación**: viene vacío; «añadir nuevo» crea un turno de usuario y otro «añadir nuevo» uno de asistente (paráfrasis). Así se arma un ejemplo de conversación que se ajusta según las pruebas.

## Pendiente de revisión visual
- Dónde está «herramientas de ayudas» y el «generador de prompt» en el panel.
- Pantalla del asistente principal: campo del prompt y sección del flujo de conversación con turnos usuario/asistente. La interpretación de que son ejemplos de diálogo es mía, no del audio.

## Relación con la documentación
- R2-57, 8899248 «Mejora el servicio al cliente con OpenAI ChatGPT» (Leída): la síntesis recoge que el prompt es «el cerebro» del bot. Coincide con el audio.
- R2-64, 10258260 «Cómo funciona el flujo del asistente principal» (Leída): describe el flujo «asistente principal» de las plantillas e-commerce. El video pega el prompt en un «asistente principal»; mismo nombre, sin confirmar que sea el mismo elemento.
- `cobertura-2026-10-25.md` §4.3: el GPT «Generador de Prompts» de `herramientas.lucidbot.co` (T-08) no se pudo ver sin sesión de ChatGPT. Las preguntas que hace el GPT según el audio no están contrastadas.
- No se encontró en la documentación revisada la sección «flujo de conversación» con turnos usuario/asistente: **No contrastado**.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar si el prompt del asistente es el generado sin cambios o si tiene reglas propias, y si los ejemplos de conversación reflejan casos reales.
- Nada de esto está comprobado en una cuenta real.
