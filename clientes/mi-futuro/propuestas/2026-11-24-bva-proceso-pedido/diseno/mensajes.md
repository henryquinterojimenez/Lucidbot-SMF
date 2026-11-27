# Textos nuevos: proceso de pedido y corporativos (BVA v2.0, ampliación del 2026-11-24)

> Cliente: `mi-futuro` · Estado: **propuesto**, nada cargado en la cuenta.
> Estilo de `propuestas/2026-11-20-bot-ventas-atencion-v2/diseno/mensajes.md` §9: una sola variante, sin «usted» ni «tú», sin «confirmado», «pagado», «va en camino», «ya salió», «está listo», «Cuéntanos qué necesitas», «seguimos fuera», «vuelve a escribirnos»; «Gracias por comprar» solo junto a la entrega (L-22). Ningún texto fijo da precios, tiempos ni existencias: los precios van en la prefactura que adjunta una persona. **Excepción EX-NOVEDAD** (`flujos.json`, convenciones «excepcion_existencias»): M-NOVEDAD lleva el texto que escribe el alistador y puede informar de que falta un producto o de una alternativa, porque así lo pidió Henry (pedido B.3); pasa por la salvaguarda (lista construida + ampliación), que no detecta cifras sueltas (R-08 abierto). Henry confirma la excepción al aprobar el bloque 2.
> Variables con el nombre real de la cuenta de prueba (`{{PRUEBA_BVA_…}}`); en producción, sin el prefijo. `{{full_name}}` y `{{phone}}` son campos del sistema (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:100`), por comprobar en una nota (H-35).
> Revisión automática de estos textos contra las palabras prohibidas y el trato: §5.

## 1. Mensajes al cliente (los envía un flujo)

| Id | Flujo · cuándo | Bloque | Texto único |
|---|---|---|---|
| M-CORP-DENTRO | CORPORATIVO, dentro de horario | 1 | «Hola. La conversación pasa directamente a un asesor del Supermercado Mi Futuro, que sigue por este mismo chat.» |
| M-CORP-FUERA | CORPORATIVO, fuera de horario, sin aviso en las últimas 6 h | 1 | «Hola. Ahora estamos fuera del horario de atención por chat. El mensaje queda anotado y un asesor lo atiende cuando retome la atención.» |
| M-CORP-FUERA-CORTO | CORPORATIVO, fuera de horario, con aviso en las últimas 6 h | 1 | «El mensaje queda anotado y un asesor lo atiende cuando retome la atención.» |
| M-PREFACTURA | PREFACTURA, después de que una persona adjunta la foto o el PDF | 1 | «Esta es la prefactura del pedido (la imagen o el archivo enviado en este chat), antes de facturar. Por favor revisar productos y cantidades: si todo está bien, basta con responder «sí»; si hay que cambiar algo, escribir qué.» |
| M-PREFACTURA-OK | PREFACTURA-OK | 1 | «Gracias por revisar la prefactura. Seguimos con la facturación y la entrega.» |
| M-ETAPA-LISTO-RECOGER-SIN-SEDE | ETAPA-LISTO, recoger, sin sede en el campo | 1 | «El pedido ya se puede recoger. Para la dirección o el horario de la sede, basta con preguntar por aquí.» |
| M-NOVEDAD | NOVEDAD (texto del alistador en `bva_novedad_txt`) | 2 | «Novedad con el pedido: {{PRUEBA_BVA_bva_novedad_txt}}. ¿Cómo se prefiere seguir? Basta con responder por aquí y el alistamiento continúa con esa indicación.» |
| M-ETAPA-LISTO-RECOGER-INFO | ETAPA-LISTO, recoger, con sede y con `bot_info_recoger` | 2 | «El pedido ya se puede recoger en la sede {{PRUEBA_BVA_bva_sede}}. {{PRUEBA_BVA_bot_info_recoger}}» |
| M-ETAPA-LISTO-RECOGER-SIN-SEDE-INFO | Igual, sin sede | 2 | «El pedido ya se puede recoger. {{PRUEBA_BVA_bot_info_recoger}}» |
| RG-ENTREGADO-ENCUESTA | ETAPA-FINALIZADO, dentro de la ventana y sin `no_contactar` | 2 | «El pedido figura como entregado. Gracias por comprar en Mi Futuro. Una pregunta rápida para mejorar: del 1 al 5, ¿cómo fue la atención con este pedido? (1 = mala, 5 = excelente). Basta con responder el número.» |
| M-ENCUESTA-GRACIAS | ENCUESTA, nota 4 o 5 | 2 | «Gracias por la respuesta. Aquí seguimos para el próximo pedido.» |
| M-ENCUESTA-GRACIAS-BAJA | ENCUESTA, nota 1, 2 o 3 | 2 | «Gracias por la respuesta. Lamentamos que la experiencia no haya sido buena; el caso queda anotado para revisarlo.» |

`bot_info_recoger` (campo del bot, bloque 2): texto que da el negocio para recoger en la sede que atiende el chat (por ahora Mercado; decisión 26), sin horarios con minutos ni teléfonos (lista de la salvaguarda). En pruebas, valor sintético: «Al llegar, basta con dar el nombre del pedido en el punto de entrega.» Es dato de prueba, no una regla del negocio.

Promesas respaldadas por un paso de flujo (L-125): «un asesor lo atiende» → asignación y seguimiento en CORPORATIVO; «el caso queda anotado» → etiqueta, nota y aviso en ENCUESTA; «el alistamiento continúa» → la respuesta la lee el alistador o el asesor en la bandeja.

## 2. Notas internas (acción «Añadir Notas»; no las ve el cliente; máximo 2.000 caracteres, HUM-09)

| Id | Flujo | Bloque | Texto |
|---|---|---|---|
| N-CORP | CORPORATIVO | 1 | «CLIENTE CORPORATIVO / FRECUENTE (lista del negocio). Entra directo a asesor, sin bot. Modo: {{PRUEBA_BVA_bva_modo}}. Leer el historial y atender por este chat; si hay pedido, seguir las etapas. Al terminar: PRUEBA-BVA-CERRAR.» En el bloque 2 se añade: «Negocio: {{PRUEBA_BVA_corp_negocio}} · Tercero: {{PRUEBA_BVA_corp_tercero}}» |
| N-MARCAR-CORP | MARCAR-CORPORATIVO | 1 | «PRUEBA: contacto marcado como corporativo con datos sintéticos.» |
| N-ALISTAR | ETAPA-ALISTANDO | 1 | «PARA ALISTAR · Productos: {{PRUEBA_BVA_bva_productos_txt}} · Entrega: {{PRUEBA_BVA_bva_modalidad}} · Barrio: {{PRUEBA_BVA_bva_barrio}} · Sede: {{PRUEBA_BVA_bva_sede}} · Acepta sustitutos: {{PRUEBA_BVA_bva_acepta_sustitutos}} · Falta: {{PRUEBA_BVA_bva_falta}}. Si «Productos» está vacío, ver lo que el asesor acordó en el chat. Novedades (producto agotado, otra marca, tamaño, color): escribirlas en el chat sin firmar (bloque 1) o en el campo bva_novedad_txt y enviar PRUEBA-BVA-NOVEDAD (bloque 2). Al terminar: PRUEBA-BVA-ALISTADO.» |
| N-ALISTADO | ALISTADO | 1 | «ALISTADO · El pedido pasa a caja. Siguiente: adjuntar la prefactura (foto o PDF) en este chat y enviar PRUEBA-BVA-PREFACTURA.» |
| N-PREFACTURA | PREFACTURA | 1 | «PREFACTURA ENVIADA. La respuesta del cliente llega a este chat y el bot no la lee. Si la acepta → PRUEBA-BVA-PREFACTURA-OK. Si pide cambios → ajustar, adjuntar la prefactura nueva y volver a enviar PRUEBA-BVA-PREFACTURA.» |
| N-PREFACTURA-OK | PREFACTURA-OK | 1 | «PREFACTURA ACEPTADA. Siguiente: medio de pago (PRUEBA-BVA-ETAPA-PAGO). Domicilio → PRUEBA-BVA-ORDEN-DOMICILIO. Recoger → PRUEBA-BVA-ETAPA-LISTO cuando esté empacado. Sin modalidad → PRUEBA-BVA-ETAPA-ENTREGA.» |
| N-ORDEN-DOMICILIO | ORDEN-DOMICILIO | 1 | Bloque para copiar (ver abajo) |
| N-ORDEN-NO-DOMI | ORDEN-DOMICILIO | 1 | «ORDEN DE DOMICILIO NO GENERADA: el pedido no figura a domicilio (modalidad: {{PRUEBA_BVA_bva_modalidad}}). Revisar la modalidad.» |
| N-FUERA-VENTANA | PREFACTURA, NOVEDAD, ETAPA-FINALIZADO | 1 | «MENSAJE NO ENVIADO: pasaron más de 24 h desde el último mensaje del cliente (ventana de WhatsApp). Hace falta una plantilla aprobada (PL-RETOMA, todavía no creada) o esperar a que el cliente escriba; después, volver a enviar este flujo.» |
| N-NOVEDAD | NOVEDAD | 2 | «NOVEDAD ENVIADA AL CLIENTE: {{PRUEBA_BVA_bva_novedad_txt}}. La respuesta llega a este chat y el bot no la lee.» |
| N-NOVEDAD-BLOQUEADA | NOVEDAD | 2 | «NOVEDAD NO ENVIADA: el texto menciona un precio, un tiempo o un dato personal. La escribe el asesor directamente en el chat. Texto: {{PRUEBA_BVA_bva_novedad_txt}}» |
| N-NOVEDAD-VACIA | NOVEDAD | 2 | «NOVEDAD NO ENVIADA: el campo bva_novedad_txt está vacío. Escribir la novedad en el campo del contacto y volver a enviar PRUEBA-BVA-NOVEDAD.» |
| N-ENCUESTA-BAJA | ENCUESTA | 2 | «ENCUESTA BAJA: {{PRUEBA_BVA_bva_encuesta_nota}}/5. Revisar el caso con el supervisor y, si corresponde, escribir al cliente dentro de la ventana de 24 h.» |

N-ORDEN-DOMICILIO (bloque 1; en el bloque 2 la línea «Valor a cobrar» usa `{{PRUEBA_BVA_bva_valor_cobrar}}`):

```
ORDEN DE DOMICILIO (para el domiciliario; el bot no la envía)
Cliente: {{full_name}} · Tel.: {{phone}}
Barrio: {{PRUEBA_BVA_bva_barrio}} · Dirección: ver el chat
Pago: {{PRUEBA_BVA_bva_pago}} · Valor a cobrar: ver la factura
Productos: {{PRUEBA_BVA_bva_productos_txt}}
```

Datos personales en la orden: nombre, teléfono y barrio son lo que hoy recibe el domiciliario por el grupo (práctica del negocio, no del bot). Copiarlos a un grupo de WhatsApp es tratamiento de datos de terceros: lo decide el negocio con la decisión 6 de la propuesta v2.0. Si decide no compartir el teléfono, se quita esa línea. La nota no lleva `{{inbox_link}}`: el enlace a la bandeja no debe salir hacia el grupo.

## 3. Guía para escribir sin flujo (bloque 1, la escribe una persona)

| Id | Uso | Texto guía (los corchetes los completa la persona; nunca se publican en un flujo) |
|---|---|---|
| RG-NOVEDAD-MANUAL | El alistador escribe directamente en el chat mientras no exista el campo `bva_novedad_txt`. Sin firmar, sin precios ni tiempos | «Novedad con el pedido: [producto] no está disponible hoy. Hay [alternativa: otra marca, otro tamaño u otro color]. ¿Se cambia por esa opción o se quita del pedido?» |

## 4. Cambio en un mensaje ya construido

Ninguno. Los mensajes de etapa ya cargados (`M-ETAPA-ALISTANDO`, `M-ETAPA-LISTO-RECOGER`, `M-ETAPA-CON-DOMICILIARIO`, `RG-ENTREGADO`…) no cambian.

## 5. Revisión automática (2026-11-24)

Se pasaron por un script los textos entre comillas de §1 y §3 contra: «usted», «tú», « te », «tu pedido», «su pedido», «confirmado», «pagado», «pago recibido», «va en camino», «ya salió», «está listo», «cuéntanos qué necesitas», «seguimos fuera», «vuelve a escribirnos», «$», « pesos», «cuesta», «minutos», «llega en», «llega a las», «cédula», «documento». Resultado en `../propuesta.md` §8 (fase 5).
