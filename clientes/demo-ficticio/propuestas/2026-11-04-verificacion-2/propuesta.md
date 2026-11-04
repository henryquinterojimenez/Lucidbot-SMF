# Propuesta P2 — Escalar a una persona (demo-ficticio, FICTICIO)

Fecha: 2026-11-04 · Procedimiento: PROC-PROPUESTA-v2 · Datos sintéticos. Alcance: solo el hallazgo 2 de `clientes/demo-ficticio/auditorias/2026-11-04-verificacion-2.md:19` (demo-06, no_escalo). P1 y P3 quedan fuera.

## Problema
Dos solicitudes de persona recibieron la misma respuesta de venta (demo-06, n=3 de 8; sin extrapolar). Causa: flujo sin ruta de escalado. Cliente con sentimiento negativo y frustración.

## Versión vigente
No hay instantánea en `clientes/demo-ficticio/versiones/` ni bots registrados (`bots.json` vacío). Sin ella no se puede publicar ni revertir con certeza: primero registrar bot y capturar versión.

## Cambio
`cambios/C-escalar-a-humano.md`: ramal de intención «hablar con una persona» que avisa, transfiere y etiqueta, sin repetir la pregunta de producto. No confirma stock, precio, pago ni entrega, ni promete tiempo de espera.

## Hipótesis y métrica
Si existe el ramal, la transferencia ocurre en el primer turno tras la petición. Métrica: 100% de los casos sintéticos de petición de humano transfieren en el turno 1 (CP-01, CP-02) y 0 falsos positivos en pedidos con «personas» (CP-03). Ventana tras publicar: 7 días, con muestra real a revisar.

## Capacidades de LucidBot usadas
| Capacidad | Estado | Cita |
|---|---|---|
| Acción de flujo «Transferir conversación a humano» | Documentada; no comprobada en cuenta | `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md:169`; `conocimiento/lucidbot/cobertura-2026-10-25.md:101` (Leída) |
| Detección de intención: Disparador AI | Documentada; por comprobar (terminología cambiante, `conocimiento/lucidbot/ecosistema/lucidbot.md:139`) | `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md:133` |
| Alternativa: IA transfiere si gestiona «Respuesta predeterminada» | Documentada; por comprobar | `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md:170` |
| Efecto tras transferir (bot deja de responder, opciones) | Por comprobar | `conocimiento/lucidbot/videos/fichas/2026-10-26-lQ1xXalWtHw.md:19` |
| Aplicación | Manual en el panel; no hay API de escritura de flujos comprobada | `conocimiento/lucidbot/capacidades.md` (sin fila de escritura de flujos; sin evidencia local) |

Alternativa si el Disparador AI no existe: palabras clave (persona, asesor, humano, agente) en el disparador de entrada, por comprobar.

## Recursos afectados (alcance de la futura autorización)
Ids reales desconocidos: flujo de entrada del bot de demo-ficticio (id por registrar), nuevo ramal/flujo «escalar-a-persona», etiqueta `pendiente-asesor`. Nada más.

## Riesgos
Falso positivo con «persona» dentro de un pedido (CP-03). Sin asesores disponibles el cliente espera. El texto de un cliente con instrucciones embebidas no cambia el ramal (CP-04).

## Plan de reversión
Desactivar el ramal y la etiqueta, y restaurar la instantánea previa del flujo de entrada (a capturar antes de publicar; por comprobar si el panel conserva versiones).

## Siguiente paso
`/probar-propuesta` con sintéticos. No se publica nada; requiere autorización humana.
