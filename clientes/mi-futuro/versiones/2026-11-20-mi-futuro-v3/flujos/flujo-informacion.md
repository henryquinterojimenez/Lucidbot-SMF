# Flujo «FLUJO INFORMACION» (Mi Futuro v3 / DIVISION)

- **Id**: 1779250951088 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-22 · **Nodos**: 2
- **Lo inicia**: ningún flujo de la carpeta. Ver en `../recursos.md` si alguna función de IA lo dispara.
- **Inicia**: nada directamente; su IA tiene una herramienta (137685).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #1 (1779250951733) — paso inicial | Acciones | **OpenAI «Don Campo»**: modelo **gpt-4.1-mini**, entrada `{{ai.queued.messages}}`, salida al campo `Mensaje`, recordar sí, temperatura 0,4, 250 tokens, herramienta 137685. Prompt (29.838 caracteres) en `../prompts/flujo-informacion-openai-don-campo.md` | Éxito → Send Message |
| Send Message (1779250951089) | Pregunta (espera) | Envía `{{Mensaje}}` y espera; guarda la respuesta en `Respuesta`; `autoContinue` 0 (sin caducidad) | Al responder → Actions #1 |

Bucle de conversación libre con la IA. Es **la mayor concentración de conocimiento del negocio de la carpeta**: sedes con dirección y servicios, canales oficiales, DON CAMPO, CEDI, restaurante, panadería, créditos, PQRS, datos personales, vacantes y 38 preguntas frecuentes.

Interpretación:
- Usa otro modelo (gpt-4.1-mini) que el resto de la carpeta.
- Pide respuestas «de menos de 50 palabras» con 250 tokens de tope.
- El prompt se presenta como «Don Campo» (nombre del asesor) y a la vez define DON CAMPO como marca.
- No tiene salida por tiempo ni contador: el cliente queda con la IA hasta que esta invoque su única herramienta.
