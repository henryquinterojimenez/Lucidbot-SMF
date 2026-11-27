# Flujo «#1. CONFIRMAR PEDIDO» (Mi Futuro v3 / MANUALES)

- **Id**: 1778197264633 · **Estado**: activo · **Bandeja de entrada**: **sí** (el asesor lo lanza a mano desde la conversación) · **Modificado**: 2026-05-21 · **Nodos**: 9
- **Lo inicia**: un asesor, desde la bandeja. Ningún flujo.
- **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1778580067350) — primero | Condición, 2 ramas | Tiene oportunidad abierta en «CRM OTRO» (207329) · en «CRM VENTAS» (713045) | OTRO → Actions #2 (…466808) · VENTAS → Actions #1 (IA) · ninguna → Actions #2 (…516118) |
| Actions #2 (1778580466808) | Acciones | Pipelines: trasladar la tarjeta de «CRM OTRO» a «CRM VENTAS», etapa 1 | → Actions #1 (IA) |
| Actions #2 (1778580516118) | Acciones | Pipelines «Add contact to pipeline»: «CRM VENTAS», etapa 1, título «Oportunidad de Venta», campo 237069 = `{{Sede}}` | → Actions #1 (IA) |
| Actions #1 (177820172991) | Acciones | **OpenAI**: gpt-5-mini, entrada **`{{chat_history_large}}`** (historial de la conversación), salida al campo `Resumen del pedido`, sin recordar, temperatura 0,4, 250 tokens, sin herramientas. Prompt abajo | Éxito → Enviar mensaje |
| Enviar mensaje (177820163142) | Mensaje | «Ya le confirme el pedido, se va a alistar y le avisamos cuando este listo» | → Enviar mensaje #1 |
| Enviar mensaje #1 (177820163143) | Acciones | Pipelines: mover a etapa 3 de «CRM VENTAS» · comentario «Alistado por: {{admin_name}} ⏎Pedido: {{Resumen del pedido}}» · Transferir a humano | → Condition #1 (…671670) |
| Condition #1 (1778590671670) | Condición, 2 ramas | etiqueta `CEDI.SIMPLE` **o** `Sede` es «CEDI» · etiqueta `MERCADO.SIMPLE` **o** `Sede` es «Mercado» | CEDI → …698444 · Mercado → …715148 |
| Actions #3 (1778590698444) | Acciones | Asignar conversación a «2. CEDI» | — |
| Actions #3 (1778590715148) | Acciones | Asignar conversación a «2. MERCADO» | — |

## Prompt (literal, completo)

> Saca de la conversacion el pedido general del usuario con los precios dados por el asesor y enlistalo asi:
>
> - PRODUCTO 1 - $XXXX (EN PESO COLOMBIANO)
> - PRODUCTO 2 - $XXXX (EN PESO COLOMBIANO)
> - PRODUCTO 3 - $XXXX (EN PESO COLOMBIANO)
> ETC...

Interpretación: **el asesor cotiza y da los precios a mano en el chat**; la IA solo extrae el resumen del historial para dejarlo en el CRM. El comentario dice «Alistado por» con el nombre del asesor que confirma. El paso de «1. PENDIENTE…» a «2. CEDI / 2. MERCADO» marca el pedido como confirmado.
