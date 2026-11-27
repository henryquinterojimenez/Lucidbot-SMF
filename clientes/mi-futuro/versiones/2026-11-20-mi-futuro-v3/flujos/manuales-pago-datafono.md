# Flujo «Datafono» (Mi Futuro v3 / MANUALES / METODO DE PAGO)

- **Id**: 1778202949350 · **Estado**: activo · **Bandeja de entrada**: no · **Modificado**: 2026-05-07 · **Nodos**: 4
- **Lo inicia**: ningún flujo directamente; se espera la función de IA DATAFONO (ver `../recursos.md`). · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (177820312122) — primero | Condición, 2 ramas | etiqueta `DOMI` · etiqueta `RECOGER` | DOMI → Send Message #2 · RECOGER → Send Message #4 · ninguna: sin salida |
| Send Message #2 (177820312121) | Mensaje | «Por favor, asegúrate de tener el monto exacto disponible para cuando llegue el domiciliario. 😊» | → Actions #1 |
| Send Message #4 (177820312123) | Mensaje | «Una vez te entreguemos el pedido en la sede, por favor acércate a caja para cancelarlo. El alistador se encargará de recordarte el precio total. 😊» | → Actions #1 |
| Actions #1 (177820324301) | Acciones | Pipelines «Add comment» en «CRM VENTAS»: «PAGO POR DATAFONO» | — |

Interpretación: los dos mensajes son **idénticos a los del flujo «Efectivo»**. Para datáfono a domicilio, «ten el monto exacto» no tiene sentido: es el texto de efectivo copiado. No dice si el domiciliario lleva datáfono.
