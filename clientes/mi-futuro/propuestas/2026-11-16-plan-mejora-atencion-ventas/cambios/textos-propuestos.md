# Textos propuestos para el bot y para los asesores

> Estado: **propuesto**. Ninguno está en la cuenta. Formato nativo de WhatsApp (`*negrita*`, `_cursiva_`), un dato por línea. Lo que va entre llaves lo rellena el flujo con campos; lo que va entre corchetes es una regla del negocio **sin confirmar** (§5 del plan).
> Ningún texto del bot confirma existencias, precios, pagos ni entregas: eso lo escribe el asesor.
> «Antes»: los textos actuales no se copian aquí porque no hay instantánea de la configuración (`versiones/` está vacío); solo se citan las frases observadas en la auditoría.

## T1 · Acuse de un pedido o una lista (A1)
Antes (observado, C-2): «Cuéntanos qué necesitas», también ante una lista completa.

```
¡Hola{, nombre}! Recibí tu pedido 🛒

*Lo que entendí:*
{resumen de la lista}

Un asesor de la sede *{sede}* te confirma disponibilidad y total.
```
Variante sin sede conocida: la última línea es «Un asesor te confirma disponibilidad y total.», seguida de T4.
Si falta la sede o la modalidad, se añade **una** pregunta (T4 o T5), no las dos. El texto no promete un tiempo de respuesta.

## T2 · Fuera de horario (A3)
Antes (observado, C-4): el aviso pide «vuelve a escribirnos».

```
Ahora estamos fuera del horario de atención por chat.

Déjanos aquí tu pedido completo:
• Productos y cantidades
• Si es domicilio o para recoger
• Cómo vas a pagar

Cuando abramos, *[día y hora de la próxima apertura]*, un asesor lo revisa y te confirma.
```
Al abrir, el asesor responde sobre lo que el cliente dejó; no se presenta con un saludo genérico.

## T3 · Petición de asesor (A1)
```
Claro, te paso con un asesor.

Si quieres, cuéntame qué necesitas y se lo dejo anotado.
```
Fuera de horario no se usa este texto: se usa T2.

## T4 · Pregunta de sede (B2)
```
¿De cuál sede te queda mejor?

Puedes escribir el nombre o compartirme tu ubicación 📍 y te digo la más cercana.
```

## T5 · Pregunta de modalidad (B2), con botones
```
¿Cómo prefieres recibirlo?
```
Botones: `A domicilio` · `Paso a recoger`

## T6 · Sustitutos (C2), con botones
```
Si algún producto no está disponible, ¿te ofrecemos uno parecido?
```
Botones: `Sí, ofrézcanme` · `No, solo lo pedido`

## T7 · Resumen para el asesor (A8), nota interna
```
PEDIDO SOLICITADO
Sede: {sede} · {modalidad} · Pago: {pago}
Cliente: {tipo} · Pedidos anteriores: {n}
Acepta sustitutos: {sí/no/sin dato}
Lista: {resumen}
Falta: {datos que faltan}
```
No sale al cliente.

## T8 · Confirmación del pedido (A6), respuesta guardada del asesor
Antes (observado, C-10 y C-15): tarifa y pago en mensajes sueltos; «Gracias por su compra» antes de la entrega.

```
*Tu pedido quedó así:*
{productos con cantidad y valor}

Subtotal: ${subtotal}
Domicilio: ${domicilio}
*Total: ${total}*

Pago: {medio}
Entrega: {domicilio a la dirección indicada / para recoger en sede}

¿Lo confirmamos?
```
Lo completa el asesor con los valores reales. Una sugerencia opcional al final (C3): «Esta semana tenemos {promoción de una categoría que el cliente compra}. ¿Te lo agrego?».

## T9 · Permiso para ofertas (B5), con botones
Se pregunta una sola vez, después de un pedido atendido, nunca al inicio.

```
¿Te gustaría recibir por este chat las ofertas de los productos que más pides?

Te escribiremos como máximo una vez por semana. Puedes dejar de recibirlas cuando quieras.
```
Botones: `Sí, quiero` · `No, gracias`

«Una vez por semana» es el tope único del plan y cubre ofertas, recordatorios de recompra y mensajes a quien lleva tiempo sin pedir. No cubre el recordatorio de un pedido que el cliente dejó a medias (C6), que es seguimiento de su propia conversación y no lleva promoción. La forma de darse de baja (palabra «BAJA» o botón en cada envío) depende de lo que se compruebe en LucidBot (B5). El texto definitivo y su mención de la política de tratamiento de datos dependen de las decisiones 7 y 8 del plan.

## T10 · Baja
```
Listo, no te enviaremos más ofertas.

Seguimos atendiendo tus pedidos por aquí cuando quieras.
```

## T11 · «Lo de siempre» (C1), con botones
**a) Al saludar** (solo si `permiso_guardar_pedido` = si y hay un pedido guardado). No muestra la lista: otra persona puede estar usando el mismo número.
```
¡Hola de nuevo{, nombre}!

¿Quieres repetir tu último pedido o hacer uno nuevo?
```
Botones: `Ver mi último pedido` · `Pedido nuevo`

Si toca «Ver mi último pedido», el bot muestra `{obs_ultimo_pedido}` y pregunta «¿Lo repetimos así o cambiamos algo?». El asesor confirma disponibilidad y precios actuales: pueden haber cambiado.

**b) Permiso para guardar** (una sola vez, después de un pedido atendido):
```
¿Guardo esta lista para que la próxima vez puedas repetirla con un toque?
```
Botones: `Sí, guárdala` · `No`

## T12 · Satisfacción (B7)
```
¿Cómo te fue con tu pedido de hoy?

Responde del *1* al *5*
(1 = mal · 5 = excelente)
```
Con 3 o menos: «Lamento que no saliera bien. ¿Qué pasó? Se lo paso al supervisor.» y aviso al supervisor.

## T13 · Recompra (C5), plantilla de Marketing
Requiere aprobación de Meta, permiso vigente y nivel 3.

```
Hola {nombre}, ¿ya toca mercar? 🛒

¿Quieres repetir tu pedido habitual?
```
Botones: `Sí, repetir` (inicia el flujo de T11) · `No recibir más`

No dice que el pedido esté preparado: nada se alista hasta que el cliente confirma con un asesor.

## T14 · Oferta por categoría (C4), plantilla de Marketing
```
Hola {nombre}, esta semana en *{categoría}*:

{oferta}

Válido hasta {fecha} en {sedes}.
```
Botones: `Pedir ahora` · `No recibir más`

La oferta, la vigencia y las sedes las entrega el negocio; el bot no las inventa.

## T15 · Cliente de negocio (A7, C7)
```
Con gusto. Para pedidos de negocio o institucionales te atiende nuestro equipo de ventas.

¿Me cuentas el nombre del negocio y qué productos necesitas?

Horario del área: *[horario de ventas institucionales]*
```

## T16 · Mensajes que no son de clientes (A7)
- Vacantes (a cualquier hora): la respuesta automática actual de vacantes, sin que el aviso de fuera de horario la tape.
- Proveedores y patrocinios: «Gracias por escribirnos. Estas propuestas las recibe [área o correo]. Por este chat solo atendemos pedidos y consultas de clientes.»
- Mensajes con enlaces sospechosos: sin respuesta automática; etiqueta para revisión, sin abrir el enlace.
