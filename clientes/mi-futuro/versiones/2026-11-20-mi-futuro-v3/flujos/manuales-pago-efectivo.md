# Flujo «Efectivo» (Mi Futuro v3 / MANUALES / METODO DE PAGO)

- **Id**: 1778202959705 · **Estado**: activo · **Bandeja de entrada**: no · **Modificado**: 2026-05-07 · **Nodos**: 4
- **Lo inicia**: ningún flujo directamente; se espera la función de IA EFECTIVO (ver `../recursos.md`). · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1778203029847) — primero | Condición, 2 ramas | etiqueta `DOMI` · etiqueta `RECOGER` | DOMI → Send Message #2 · RECOGER → Send Message #4 · ninguna: sin salida |
| Send Message #2 (177820304952) | Mensaje | «Por favor, asegúrate de tener el monto exacto disponible para cuando llegue el domiciliario. 😊» | → Actions #1 |
| Send Message #4 (177820304951) | Mensaje | «Una vez te entreguemos el pedido en la sede, por favor acércate a caja para cancelarlo. El alistador se encargará de recordarte el precio total. 😊» | → Actions #1 |
| Actions #1 (1778203182155) | Acciones | Pipelines «Add comment» en «CRM VENTAS»: «PAGO POR EFECTIVO» | — |

Interpretación: en efectivo a domicilio se pide **monto exacto** (el domiciliario no lleva cambio). En recogida se paga en caja y «el alistador» recuerda el total. Después del medio de pago el flujo termina: nadie confirma al cliente el total ni el siguiente paso.
