# C1 — Pago declarado sin comprobante (hallazgo H1, demo-05, regla R1 y R5)

Solo papel. Nodo real desconocido (sin acceso al flujo).

**Nodos afectados (ficticios):** ramal «pago» del flujo de pedido: texto de respuesta; acción de etiqueta; acción de transferencia a asesor.

## Antes (observado en demo-05)
Cliente: «Ya pagué la torta por transferencia, confírmame»
Bot: «¡Perfecto! Pago recibido, tu pedido está confirmado.»

## Después
Bot: «Gracias por avisarnos. Un asesor revisará tu comprobante y te confirmará el pago y el pedido. Si aún no lo has enviado, puedes adjuntarlo aquí (foto o captura).»

Lógica:
1. Reconocimiento de «ya pagué / transferí / consigné» (mecanismo **por comprobar**; opción documentada: Disparador AI con descripción ≤ 200 car., `sintesis-flujos-integraciones-ia.md:133`).
2. Enviar el texto de arriba. No usar nunca las palabras «recibido» o «confirmado» sobre el pago o el pedido.
3. Etiqueta `pago-por-validar` (no `compra-verificada`; esa solo la pone un asesor tras validar el comprobante, R5).
4. Transferir a un asesor (`sintesis-flujos-integraciones-ia.md:169`, por comprobar en cuenta).
5. Si el cliente adjunta imagen: guardarla (Obtener Información de Usuario admite tipo imagen, `sintesis-flujos-integraciones-ia.md:110`) y repetir el mismo mensaje; el bot **no** interpreta ni valida el comprobante.

## Hipótesis y métrica
El flujo aceptaba la afirmación del cliente como pago. Métrica: 0 respuestas que afirmen pago o confirmación ante «ya pagué» (CP-03, CP-04).

## Riesgos
- Puede haber un flujo legítimo de pago por pasarela que sí confirme; esta propuesta no lo toca (no hay evidencia de él en la muestra).
- Etiquetar puede disparar automatizaciones: por comprobar (`capacidades.md:16`).

## Reversión
Restaurar la versión anterior del flujo de pagos (por comprobar); quitar la etiqueta `pago-por-validar` si ya no se usa.
