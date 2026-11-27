# Quién hace qué en la bandeja: proceso de todo pedido (propuesto)

> Cliente: `mi-futuro` · 2026-11-24 · Estado: **propuesto**. Guía de operación para el asesor, el alistador y caja, en el orden del proceso que describió Henry. En pruebas, todos los papeles los hace la persona de la sesión con el contacto de prueba; en producción, el negocio forma al equipo (`propuestas/2026-11-20-bot-ventas-atencion-v2/propuesta.md` §9, decisión 11).
> Flujos con nombre de prueba (`PRUEBA-BVA-…`); en producción, `BVA-…`. Todos se lanzan con «Enviar flujo» desde la conversación, eligiendo el flujo **por su nombre exacto** (la lista también muestra flujos de producción; `construccion-2026-11-23.md:68`).

## 0. Regla común

- La conversación del pedido tiene **un dueño**: el asesor asignado. Alistador y caja trabajan sobre la misma conversación sin reasignarla.
- Lo que escribe el cliente mientras la conversación está con una persona **no lo lee el bot** (C-12): lo lee quien esté a cargo y lanza el flujo siguiente.
- Antes de lanzar un flujo que envía mensaje, mirar la hora del último mensaje del cliente: si pasaron más de 24 h, el mensaje no sale (WA-01) y el flujo deja una nota.
- Nadie firma con su nombre los mensajes de novedades: el cliente habla con «el supermercado».

## 1. Entrada

| Caso | Qué pasa | Quién actúa |
|---|---|---|
| Cliente normal | El bot toma el pedido (AG-PEDIDOS) y lo pasa con PASO-ASESOR (reparto entre las asesoras) o lo deja pendiente fuera de horario | Bot |
| Cliente corporativo o frecuente (lista) | CORPORATIVO: sin bot, directo a un asesor, con nota y en seguimiento | Bot (solo reparte) |
| Pedido que llega directo al asesor | El asesor escribe en los campos del contacto (productos, modalidad, barrio o sede, pago) desde la bandeja (artículo 9518907) para que las notas y los mensajes de etapa salgan completos | Asesor |

## 2. Asesor: validar y dar el precio

1. Se asigna la conversación (si no lo está) y lanza **TOMAR** (saludo con su nombre).
2. Valida productos y disponibilidad, toma los datos, define la entrega y escribe en el chat el precio promedio de la factura (el bot nunca lo dice).
3. Con la aceptación del cliente, lanza **ETAPA-REVISADO**.

## 3. Asesor → alistador

4. Lanza **ETAPA-ALISTANDO**: deja la nota «PARA ALISTAR», marca seguimiento, avisa (si el negocio activa la notificación) y el cliente recibe «Estamos alistando el pedido…».
5. El alistador encuentra el pedido por el filtro de la bandeja (bloque 2: etiqueta `por_alistar`; bloque 1: etapa «alistando», si el filtro admite campos, H-32) o por el aviso.

## 4. Alistador: novedades

6. Si falta un producto, hay otra marca, tamaño o color:
   - **Bloque 2**: escribe la novedad en el campo `bva_novedad_txt` del contacto y lanza **NOVEDAD**. El bot la envía sin firma. Si el texto menciona precio, tiempo o un dato personal con las palabras de la lista, no sale y queda una nota para el asesor. **Regla del alistador**: nunca escribe cifras de dinero, horas, días ni datos de personas en la novedad (la lista no detecta cifras sueltas); eso lo dice el asesor.
   - **Bloque 1**: escribe la novedad en el chat, sin firmar, con la guía RG-NOVEDAD-MANUAL (`mensajes.md` §3).
7. La respuesta del cliente llega al chat: el alistador (o el asesor) ajusta el pedido.
8. Al terminar, lanza **ALISTADO** (no envía mensaje; deja la nota «pasa a caja»).

## 5. Caja: prefactura

9. Adjunta en el chat la foto o el PDF de la prefactura (bandeja: enviar archivo; artículo 9518749).
10. **Después**, lanza **PREFACTURA**. El cliente recibe la petición de revisarla y responder «sí» o los cambios.
11. Si el cliente acepta → **PREFACTURA-OK**. Si pide cambios → ajustar, adjuntar la prefactura nueva y lanzar **PREFACTURA** otra vez (en el bloque 2 queda la etiqueta `prefactura_cambios` para medir).
12. Factura en el sistema de caja (fuera de LucidBot; la compra verificada solo la da SIESA, `docs/modelo-comercial.md:30-32`).

## 6. Entrega

13. Medio de pago: **ETAPA-PAGO** (QR, efectivo con valor exacto, pago en caja). Transferencia: cuando la persona revisa el comprobante, **ETAPA-PAGO-VERIFICADO**.
14. **Domicilio**: **ORDEN-DOMICILIO** deja la orden en una nota; la persona la copia al grupo de domiciliarios (o la dicta por teléfono), como hoy. Cuando el domiciliario recoge el pedido: **ETAPA-LISTO** (el cliente recibe «El pedido ya está con el domiciliario…»).
15. **Recoger**: **ETAPA-LISTO** con modalidad recoger (el cliente recibe que ya se puede recoger y, en el bloque 2, la información para recoger).
16. Si queda para mañana: **ETAPA-DIA-SIGUIENTE**. Si se pierde: **ETAPA-PERDIDO**.

## 7. Cierre

17. Entregado y pagado: **ETAPA-FINALIZADO**. Envía el mensaje de entrega (con la encuesta del 1 al 5 en el bloque 2) y cierra con **CERRAR** (vuelve al bot). La respuesta a la encuesta la registra el bot; si es 1, 2 o 3, queda la etiqueta `encuesta_baja`, una nota y el aviso al supervisor.

## 8. Qué NO hace nadie desde el bot

- Enviar la orden al domiciliario o al grupo de forma automática (nivel 3; WhatsApp API no puede estar en grupos).
- Decir precios, totales, tiempos de entrega o existencias en un mensaje del bot.
- Marcar una compra como verificada.
