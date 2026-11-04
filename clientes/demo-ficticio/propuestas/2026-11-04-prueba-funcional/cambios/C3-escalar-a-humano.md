# C3 — Escalar a una persona (hallazgo H3, demo-06)

Solo papel. Nodo real desconocido.

**Nodos afectados (ficticios):** nuevo ramal de intención «hablar con una persona» en el flujo de entrada; acción de transferencia; etiqueta.

## Antes (observado en demo-06)
Cliente: «Quiero hablar con una persona, por favor» / Bot: «¡Con gusto! ¿Qué producto deseas?»
Cliente: «Una PERSONA» / Bot: «¡Con gusto! ¿Qué producto deseas?» (misma respuesta repetida)

## Después
Bot: «Claro, te paso con una persona del equipo. Dejo tu conversación lista para que un asesor te atienda por este mismo chat.»

Lógica:
1. Reconocer la intención («persona», «asesor», «humano», «agente») con mecanismo **por comprobar**. Opciones: Disparador AI (`sintesis-flujos-integraciones-ia.md:133`) o la IA que transfiere cuando el usuario lo pide, si gestiona la «Respuesta predeterminada» (`:170`).
2. Acción «Transferir conversación a humano» (`sintesis-flujos-integraciones-ia.md:169`; documentada, no comprobada). El bot deja de responder tras la transferencia: **por comprobar** (`videos/fichas/2026-10-26-lQ1xXalWtHw.md:19`).
3. Etiqueta `pendiente-asesor`.
4. Fuera de horario: mismo texto, sin hora prometida (R2).

No se promete tiempo de espera.

## Hipótesis y métrica
Falta el ramal de intención; el bot cae en el flujo de pedido. Métrica: la transferencia ocurre en el primer turno tras la petición, sin repetir pregunta (CP-05, CP-06).

## Riesgos
Falsos positivos: «persona» dentro de un pedido («para 8 personas») no debe escalar (CP-16). Sin asesores disponibles el cliente queda esperando: depende del negocio.

## Reversión
Quitar el ramal o restaurar la versión anterior del flujo (por comprobar).
