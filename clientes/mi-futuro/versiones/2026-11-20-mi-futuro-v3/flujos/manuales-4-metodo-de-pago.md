# Flujo «#4. METODO DE PAGO» (Mi Futuro v3 / MANUALES)

- **Id**: 1778197587724 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-05-21 · **Nodos**: 2
- **Lo inicia**: «LoadUser» (ADDRESS) y un asesor desde la bandeja.
- **Inicia**: nada directamente; su IA tiene las herramientas 179160, 171053 y 179898 (se esperan DATAFONO, TRANSFERENCIA y EFECTIVO; ver `../recursos.md`).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #1 (1778202608440) — paso inicial | Acciones | **OpenAI**: gpt-5.4-mini, `{{ai.queued.messages}}`, salida `Respuesta`, recordar sí, temperatura 0,4, 250 tokens, 3 herramientas | Éxito → Send Message #2 |
| Send Message #2 (1778202614369) | Pregunta (espera) | Envía `{{Respuesta}}`; guarda en `Mensaje`; sin caducidad | Al responder → Actions #1 |

## Prompt (literal, completo)

> Tu tarea como asistente es dirigir la conversacion del usuario dependiendo de su respuesta:
>
> La pregunta para hacer al usuario es: ¿Va a realizar el pago con datafono, transferencia/QR o efectivo?
>
> si el usuario responde datafono activa el disparador #DATAFONO
> si el usuario responde transferencia, nequi o daviplata activa el disparador #TRANSFERENCIA
> si el usuario responde efectivo, con billete, activa el disparador #EFECTIVO

Observado en la configuración: tres medios de pago (datáfono, transferencia/QR con mención de Nequi y Daviplata, efectivo). El prompt no dice qué hacer con otra respuesta.
