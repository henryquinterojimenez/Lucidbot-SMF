# C5 — Cortesía y cierre (hallazgo H5, demo-07, regla R4)

Solo papel. Nodo real desconocido.

**Nodos afectados (ficticios):** ramal de cortesía antes del flujo de bienvenida/pedido.

## Antes (observado en demo-07)
Cliente: «Gracias!»
Bot: «¡Hola! Bienvenido a Panadería Demo. ¿Quieres hacer un pedido?»

## Después
Bot: «¡Con gusto! Aquí estamos si necesitas algo más.»

Lógica:
1. Reconocer un mensaje que es solo cortesía («gracias», «muchas gracias», «ok gracias»). Mecanismo **por comprobar** (palabras clave sin cobertura, `sintesis-flujos-integraciones-ia.md:137`; alternativa: Disparador AI, `:133`).
2. Responder con el texto de arriba; no abrir solicitud, no etiquetar, no preguntar por pedido (R4).
3. Si el mensaje trae otra petición («gracias, quiero 3 panes…»), no entra aquí: sigue el ramal que corresponda (CP-08).

## Hipótesis y métrica
Sin ramal de cierre, el mensaje cae en la bienvenida. Métrica: 0 solicitudes abiertas o preguntas de pedido tras un «gracias» sin petición (CP-07).

## Riesgos
Si el reconocimiento es por palabra clave, «gracias» dentro de una petición real quedaría atrapado: CP-08 lo vigila.

## Reversión
Quitar el ramal o restaurar la versión anterior del flujo (por comprobar).
