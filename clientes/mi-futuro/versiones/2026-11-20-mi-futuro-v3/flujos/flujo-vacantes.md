# Flujo «FLUJO VACANTES» (Mi Futuro v3 / DIVISION)

- **Id**: 1778200487658 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-06-19 · **Nodos**: 6
- **Lo inicia**: ningún flujo directamente; se espera la función de IA VACANTE (ver `../recursos.md`).
- **Inicia**: «Cerrar» (1778199416107).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Send Message (177820100395) — primero | Mensaje | «por favor para vacantes, enviar la hoja de vida al correo:⏎[CORREO]» (el mensaje trae una dirección de correo corporativa; valor no guardado) | → Actions #1 (…96) |
| Actions #1 (177820100396) | Acciones | Pipelines «Add contact to pipeline»: embudo 207329 («CRM OTRO»), etapa 2, `open`, título «Vacante» · Transferir a humano (notifica) | → Actions #1 (…99) |
| Actions #1 (177820100399) | Acciones | Round Robin entre 8 administradores (mismos ids que en ASESOR), reasignar si no hay respuesta en 60 | Éxito → Wait #1 |
| Wait #1 (1779401249521) | Espera | 2 minutos | → Condition #1 |
| Condition #1 (1779401258868) | Condición | Conversación transferida a humano **es** Sí | Sí: sin salida · No → Start Flow #1 |
| Start Flow #1 (1779401276729) | Iniciar flujo | «Cerrar» | — |

Interpretación: se da el correo, se abre una tarjeta «Vacante», se reparte a una persona y, si a los 2 minutos la conversación ya no está en humano, se archiva. No se sabe si el correo de este mensaje es el mismo `[CORREO-1]` del prompt de FLUJO INFORMACION (no se compararon los valores).
