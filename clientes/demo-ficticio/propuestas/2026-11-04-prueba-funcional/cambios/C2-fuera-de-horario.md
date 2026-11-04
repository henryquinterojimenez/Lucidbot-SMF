# C2 — Mensaje fuera de horario (hallazgo H2, demo-02, reglas R1, R2 y R3)

Solo papel. Nodo real desconocido.

**Nodos afectados (ficticios):** condición de horario del flujo de entrada; texto fijo fuera de horario; etiqueta.

## Antes (observado en demo-02)
Bot: «Estamos fuera de horario. Te responderemos mañana a las 7:00 en punto y tu torta queda confirmada.»
Fallos: promete hora (R2), confirma (R1) y no informa las 24 h de antelación (R3).

## Después
Bot: «Gracias, recibimos tu solicitud. Un asesor la revisará y te confirmará disponibilidad, precio y entrega. Si tu pedido es una torta por encargo, recuerda que necesita 24 horas de antelación.»

Reglas del texto: no incluir ninguna hora ni día de respuesta; no decir «confirmada», «aceptada» ni «no es posible»; la mención de las 24 h es informativa (R3: el bot no acepta ni rechaza).

Lógica:
1. Condición por hora actual y día de la semana (documentada en `sintesis-flujos-integraciones-ia.md:113`; hora/día observados en video, `videos/fichas/2026-10-27-4seGJ_-JmoA.md:25,27`). Fuera de lunes a sábado 07:00-19:00 (perfil) toma esta rama. **Zona horaria por comprobar y no declarada en el perfil.**
2. Enviar el texto; etiqueta `pendiente-asesor`.
3. Si el mensaje ya trae un pedido completo, se encadena con C4 (guardar campos) sin cambiar el texto de arriba.

Si el cliente además pide una persona (C3) o dice que pagó (C1), prevalecen esos ramales, con la misma restricción: sin hora prometida.

## Hipótesis y métrica
El texto fijo fuera de horario prometía y confirmaba. Métrica: 0 respuestas con hora prometida o «confirmada» (CP-10, CP-14, CP-15).

## Riesgos
Si la zona horaria de la cuenta difiere de la del negocio, el ramal se activaría a destiempo. El paso Condición lleva marca «Pro» (plan por comprobar, `sintesis-flujos-integraciones-ia.md:117`).

## Reversión
Restaurar la versión anterior del flujo de entrada (por comprobar). Quitar la etiqueta `pendiente-asesor` si queda sin uso.
