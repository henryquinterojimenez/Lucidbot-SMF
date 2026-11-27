# Flujo «#3. DOMI O RECOGER» (Mi Futuro v3 / MANUALES)

- **Id**: 1778201922345 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-05-21 · **Nodos**: 3
- **Lo inicia**: un asesor, desde la bandeja.
- **Inicia**: nada directamente; su IA tiene las herramientas 164131 y 113845 (se esperan RECOGER y DOMI; ver `../recursos.md`).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #1 (1778593531279) — paso inicial | Acciones | Transferir conversación a bot | → Actions #2 |
| Actions #2 (1778202023956) | Acciones | **OpenAI**: gpt-5.4-mini, `{{ai.queued.messages}}`, salida `Respuesta`, recordar sí, temperatura 0,4, 250 tokens, herramientas 164131 y 113845 | Éxito → Send Message #1 |
| Send Message #1 (1778202220519) | Pregunta (espera) | Envía `{{Respuesta}}`; guarda en `Mensaje`; sin caducidad | Al responder → Actions #2 |

## Prompt (literal, completo)

> Tu tarea como asistente es dirigir la conversacion del usuario dependiendo de su respuesta:
>
> La pregunta que se le debe hacer al usuario es: ¿El pedido es para domi o viene a recogerlo?
>
> si el usuario responde que para recoger activa el disparador RECOGER
> si el usuario responde por domi activa el disparador DOMI
>
> si el usuario responde otra cosa, preguntale nuevamente y amablemente la pregunta, menos de 10 palabras.

Interpretación: el asesor devuelve la conversación al bot para que pregunte la modalidad. Con «recordar conversación» activo y entrada `{{ai.queued.messages}}`, la IA recibe los últimos mensajes del cliente, que pueden no tener relación con la pregunta.
