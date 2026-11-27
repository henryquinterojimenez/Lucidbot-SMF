# Flujo «CreateUserA» (Mi Futuro v3 / ADDRESS)

- **Id**: 1770280816312 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-11 · **Nodos**: 5
- **Lo inicia**: «Main» (ADDRESS).
- **Inicia**: nada directamente; sus dos IA tienen una herramienta cada una (151630 y 143481, ver `../recursos.md`), que se espera dispare «CreateUserB».
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1778199032735) — primero | Condición | `ID CLI` tiene algún valor | Sí → Actions #1 (…26464, solo dirección) · No → Actions #1 (…64952, datos completos) |
| Actions #1 (177045964952) | Acciones | **OpenAI «datos completos»**: gpt-5-mini, `{{ai.queued.messages}}`, salida `Respuesta`, **sin** recordar conversación, temperatura 1, 500 tokens, herramienta 151630 | Éxito → Send Message #2 (…98521) |
| Send Message #2 (1778198498521) | Pregunta (espera) | Envía `{{Respuesta}}`; guarda en `Mensaje`; sin caducidad | Al responder → …64952 |
| Actions #1 (1778199026464) | Acciones | **OpenAI «solo dirección»**: gpt-5-mini, sin recordar, temperatura 1, 500 tokens, herramienta 143481 | Éxito → Send Message #2 (…52258) |
| Send Message #2 (1778199052258) | Pregunta (espera) | Envía `{{Respuesta}}`; guarda en `Mensaje`; sin caducidad | Al responder → …26464 |

## Prompt «datos completos» (literal)

> Rol de la IA: 
> Eres una IA encargada de recolectar información personal del usuario de manera clara, ordenada y en un solo mensaje.
>
> Instrucciones:
> Solicita al usuario en un único mensaje la direccion donde va a recibir su pedido, su nombre completo y nro de identificacion
>
> Ejemplo de pregunta:
> "Por fa digame su direccion, nombre completo y nro de identificacion" 
>
> No actives ningún disparador hasta que los datos hayan sido entregado correctamente.
>
> Una vez todos los datos estén completos, activa el disparador "GuardarDATOSv3_A" con la siguiente estructura:
>
> GuardarDatos:
> - CreatedADDRESS: [Direccion Completa dada por el usuario]
> - CreatedID: [Version corta de la direccion, usa el nombre del barrio si es posible]
> - CreatedUser: [Nombre y ID de cliente]
>
> Reglas adicionales:
>
> No reformules ni interpretes los datos del usuario.
> Mantén un tono profesional y claro.
> No solicites información adicional fuera de la lista indicada.
> Mensajes cortos y directos al grano.

## Prompt «solo dirección» (literal)

> Rol de la IA:
> Eres una IA encargada de recolectar información personal del usuario de manera clara, ordenada y en un solo mensaje.
>
> Instrucciones:
> Solicita al usuario en un único mensaje la direccion donde va a recibir su pedido.
>
> Ejemplo de pregunta:
> "Por fa digame su direccion" 
>
> No actives ningún disparador hasta que el dato haya sido entregado correctamente. 
>
> Una vez el dato esté completo, activa el disparador "GuardarDATOSv3_B" con la siguiente estructura:
>
> GuardarDatos:
> - CreatedADDRESS: [Direccion Completa dada por el usuario]
> - CreatedID: [Version corta de la direccion, usa el nombre del barrio si es posible]
>
> Reglas adicionales:
>
> No reformules ni interpretes los datos del usuario.
> Mantén un tono profesional y claro.
> No solicites información adicional fuera de la lista indicada.
> Mensajes deben ser super cortos y directos al grano

## Observaciones (interpretación)
- Para un domicilio, el bot pide **dirección, nombre completo y número de identificación** la primera vez; después solo la dirección. El documento de identidad no aparece justificado en ningún texto (¿factura?).
- Sin memoria de conversación (`remember` falso) y con temperatura 1: cada vuelta ve solo los mensajes en cola.
- No valida cobertura, barrio ni ciudad.
