# Flujo «Recoger Pedido» (Mi Futuro v3 / MANUALES / DOMI O RECOGER)

- **Id**: 1778202303120 · **Estado**: activo · **Bandeja de entrada**: no · **Modificado**: 2026-05-11 · **Nodos**: 2
- **Lo inicia**: ningún flujo directamente; se espera la función de IA RECOGER (ver `../recursos.md`). · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Send Message #2 (177820242510) — primero | Mensaje | «Cuando se termine de alistar su pedido, se le avisara para que pueda venir a recogerlo.» | → Actions #1 |
| Actions #1 (1778202419286) | Acciones | Añadir etiqueta `RECOGER` · Pipelines «Add comment» en «CRM VENTAS»: «PEDIDO PARA RECOGER» | — |

Interpretación: a diferencia del domicilio, la recogida **no pasa a medio de pago**: se paga en caja al recoger (ver «Datafono» y «Efectivo»). No se pregunta ni se registra la hora de recogida.
