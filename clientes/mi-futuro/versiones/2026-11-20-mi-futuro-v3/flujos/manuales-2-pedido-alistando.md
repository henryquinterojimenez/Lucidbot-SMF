# Flujo «#2. PEDIDO ALISTANDO» (Mi Futuro v3 / MANUALES)

- **Id**: 1778197279610 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-05-21 · **Nodos**: 3
- **Lo inicia**: un asesor, desde la bandeja. · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Acciones #1 (177820177932) — paso inicial | Acciones | Marcar conversación como continuación · Añadir etiqueta `Pedido Confirmado` · Campo `TOTAL PEDIDO` = 0 · Campo `Now` = ahora | → Enviar mensaje |
| Enviar mensaje (177820177933) | Mensajes | «Soy {{admin_name}}. Estare alistando tu pedido. » · pausa de 5 s con «escribiendo» · «🔔 Quédate pendiente por si surge algo con algún producto» | → Acciones #1 (…34) |
| Acciones #1 (177820177934) | Acciones | Pipelines en «CRM VENTAS»: mover a etapa 6 con estado `won` · cambiar prioridad a 2 · comentario «Alistador: {{admin_name}}⏎Fecha: {{Now}}» | — |

Nota: aquí está el origen de «🔔 Quédate pendiente…», que `2026-11-01-lectura-v1-v6.md:126` daba como no localizado.

Interpretación: la oportunidad se marca **ganada** (`won`) al empezar a alistar, antes del pago y la entrega. El mensaje presenta al alistador por su nombre de administrador.
