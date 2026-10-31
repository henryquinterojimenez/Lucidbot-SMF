# Mi Futuro: auditoría ampliada de conversaciones, por bloques (hasta 200)

**Cliente**: mi-futuro · **Plataforma**: solo LucidBot · **Inicio**: 2026-10-31
**Autorización**: Henry, 2026-10-31. Al menos 200 conversaciones únicas, incluidas las archivadas ya leídas, en bloques de hasta 20. La muestra y el índice están en `evidencia-mi-futuro/auditoria-conversaciones/`, fuera de Git (`autorizaciones/2026-10-30-u20-henry.md`).
**Base**: las 20 primeras conversaciones (conv-0001 a conv-0020) están en `2026-10-30-muestra-real.md`, contrastadas el 2026-10-31 (§0.1).

**Etiquetas**:
- **[Conv.]**: lo que muestra la conversación.
- **[Config.]**: lo observado en la configuración.
- **[Causa probable]**: interpretación sin confirmar.
- **[Por comprobar]**: lo que falta comprobar.

## Método común a todos los bloques
- **Vía**: Claude in Chrome sobre la bandeja del panel, con el filtro «Archivado» que ya estaba aplicado y la vista «Todo». Cada conversación se abrió con un clic normal, sin escribir, reasignar, etiquetar ni desarchivar.
- **No leídas**: las conversaciones con mensajes sin leer (negrita en la lista) se saltan **sin abrirlas**.
  - Se comprobó el recuento de no leídas antes y después de cada apertura. Solo subió cuando entraban mensajes nuevos de otros chats; ninguna apertura lo redujo.
  - Al empezar había 69 no leídas, y llegaron a 76 por esos mensajes nuevos.
- **Periodo**: conversaciones cuya última actividad cae entre el 2026-10-02 y el 2026-10-30. Son 381 en la lista; de ellas, 32 tenían mensajes sin leer al empezar.
- **Selección**:
  - **Muestreo sistemático**: una de cada dos posiciones dentro de cada fecha de la lista (k = 0, 2, 4…), de la más reciente a la más antigua. No se eligen por contenido.
  - **Duplicados**: se descartan con un índice que compara la fecha, la hora y el emisor de los mensajes, sin texto.
  - **Sesgos**:
    - la lista se ordena por última actividad, así que los clientes recurrentes con actividad reciente están sobrerrepresentados;
    - el panel reordena la lista mientras entran mensajes, y la posición exacta puede variar algunos puestos;
    - casi todo es WhatsApp.

  **No es una muestra estadísticamente representativa.** Las métricas describen solo la muestra.
- **Minimización**:
  - El filtro de la página sustituye correos, teléfonos, URL, documentos, direcciones con patrón, nombres conocidos y, desde el bloque 2, números de documento con tres o más grupos de miles y sin «$», y menciones de salud. Los precios con un solo grupo de miles, como 95.600, no se sustituyen.
  - Lo que el filtro no detecta **llega a la IA**. El agente lo sustituye al guardar, pero eso no evita que haya llegado. Las fugas se registran por bloque.
- **Recorte**: en las conversaciones largas solo se guardan los últimos ~2.500-4.000 caracteres. Los mensajes de coordinación pueden condensarse y las listas de pedido se resumen. Los textos fijos se abrevian ([BIENVENIDA], [PRESENTACION_ASESOR], [FUERA_DE_HORARIO]; definidos en `plantillas.txt`).
- **Horarios**: siguen sin validar por Henry. Se distinguen cuatro conceptos que **no se suponen iguales**: horario de tienda o sede, recepción de pedidos por chat, domicilios y atención humana. Las diferencias entre ellos se registran como **contradicciones pendientes de confirmar**, no como errores.
- **Lenguaje**: no se escribe «venta perdida», «pedido confirmado» ni «pago realizado» sin evidencia explícita. «PAGO CONFIRMADO» es la palabra del asesor, no una compra verificada.

---

## Bloque 2 (conv-0021 a conv-0040) · 2026-10-31 · T-20261031-07
**Nuevas: 20 · Acumulado: 40.** Archivo: `bloque-02.txt`.

**Cómo se seleccionaron**:
- 11 conversaciones (conv-0021 a 0031) salen de una primera lista de posiciones pares de todo el periodo, recorrida desde arriba (fechas 30 a 28 de octubre). Se descartaron 10 abiertas que eran duplicados de las 20 primeras. Según el registro del agente se saltaron 6 con mensajes sin leer, sin abrirlas; esos saltos no dejan rastro en los archivos y no se pueden verificar a posteriori.
- Las otras 9 (conv-0032 a 0040) son las posiciones pares del 28 de octubre (k = 0 a 20). Se saltó 1 no leída y se descartó 1 duplicado.
- **Fechas** de la última actividad: 28-30 de octubre. Las conversaciones de clientes recurrentes tienen historial desde el 2 de octubre.
- **Canal**: 20 de 20 por WhatsApp.

**Tipología observada** (una conversación puede tener varias; n = 20) [Conv.]:

| Tipo | n | Conversaciones |
|---|---|---|
| Pedido (lista o encargo) | 10 | 0023, 0024, 0025, 0026, 0027, 0030 (solo intención), 0035, 0038, 0039, y 0034 como cotización |
| Consulta de precio, existencias o información | 7 | 0022, 0033, 0034, 0036, 0037, 0038, 0040 |
| Cliente recurrente (pedidos en varios días) | 7 | 0023, 0024, 0025, 0027, 0028, 0035, 0039 |
| Fuera del horario que anuncia el bot | 4 | 0021, 0030, 0039, 0040 |
| Reclamo o incidencia | 3 | 0024 (pedido equivocado), 0028 (producto no pedido y facturado), 0032 (cartera) |
| Vacante | 1 | 0031 |
| Saludo sin continuación (abandono) | 3 | 0021, 0028 (el día 29), 0029 |

### Hallazgos del bloque 2
| # | Hallazgo | Evidencia | Tipo |
|---|---|---|---|
| B2-1 | **Respuesta genérica del bot ante una petición explícita.** «Cuéntanos qué necesitas» responde a una pregunta de precio repetida 3 veces (4 respuestas iguales), y a una petición de catálogo. En la vacante, el bot respondió genéricamente 3 veces (al saludo, al nombre y a la primera petición) y la reconoció cuando se pidió por segunda vez | conv-0038, conv-0034, conv-0031 | [Conv.] Coincide con H-C4 (bloque 1) |
| B2-2 | **El flujo de horario por sede no reconoce variaciones del nombre.** Ante «Mer cado», el bot repite «¿De cuál sede deseas conocer el horario?» y el cliente no sigue | conv-0029 | [Conv.]. [Causa probable]: coincidencia exacta del nombre de la sede. [Por comprobar]: la condición del flujo |
| B2-3 | **Contradicciones de horario (pendientes de confirmar):** (a) el miércoles a las 16:40, un asesor dice que «el horario de atencion va hasta las 5pm», mientras el bot anuncia domicilios hasta las 16:30. [Config.] En LinkSedes, CEDI cierra de lunes a sábado a las 17:00, así que el asesor puede referirse al horario de una sede; el dato está sin confirmar (A-3) y no se sabe si alude a la tienda, a la recepción de pedidos por chat, a los domicilios o a la atención humana; (b) el domingo a las 06:19, el bot responde que «seguimos fuera del horario», aunque su propio texto da los domicilios desde las 6:00, y un asesor atiende a las 06:26; (c) el aviso de fuera de horario habla de «atención humana por chat» y da el «horario de atención para domicilios» | conv-0033, conv-0039 y el texto de [FUERA_DE_HORARIO] | [Conv.] + [Config.]. Puede que el horario de atención humana y el de domicilios sean distintos a propósito: **lo confirma Henry** |
| B2-4 | **Fuera de horario el bot no recoge la solicitud; al abrir, el asesor la retoma en 2 de 3 casos.** En el que no la retoma, una clienta deja una intención de pedido («Para encargar una carne») a las 17:14 y a las 06:14 solo recibe la presentación del asesor. En otra conversación el aviso de fuera de horario se envía 2 veces en un minuto | conv-0030; conv-0040 | [Conv.]. Coincide con H-C3 |
| B2-5 | **Tarifa del domicilio, observada por primera vez.** Un asesor dice «$6.000 minimo puede variar de acuerdo al volumen del pedido». En otra conversación la pregunta por la tarifa queda sin respuesta y se deriva al cliente a otra sede | conv-0038; conv-0033 | [Conv.]. **No es una regla confirmada** (Tabla A, tarifa) |
| B2-6 | **Respuesta de la IA generativa sin dato útil.** Ante una pregunta de precio de tortas, el bot (redacción libre, distinta de las plantillas) remite a «consultar en la sede» o a un correo. El asesor da el precio un minuto después | conv-0036 | [Conv.]. [Por comprobar]: qué agente respondió y qué correo dio (se minimizó en la página) |
| B2-7 | **Faltantes de existencias frecuentes, con alternativa solo a veces.** Hay 5 conversaciones con faltantes; en conv-0024 fue temporal. Se ofreció una alternativa en 2: muslo con contramuslo (conv-0023) y queso tajado (conv-0026); en esta última el cliente responde «No me reciben» y el pedido no se concreta. En conv-0025 y conv-0037 no se ofrece alternativa | conv-0023, 0024, 0025, 0026, 0037 | [Conv.] |
| B2-8 | **Domicilio no concretado: el cliente compró en la sede.** [Causa probable]: la espera. Un cliente pide y recibe la tarifa. Pasan unas 2 horas entre la petición y su mensaje final, «ya fui a la sede a comprarlo». No se comprobó el contenido de las imágenes que envió el asesor a las 09:29 y a las 09:51. No es una venta perdida para el negocio, porque compró en la sede, pero el domicilio no se concretó | conv-0038 | [Conv.] Evidencia explícita |
| B2-9 | **Posibles oportunidades de venta perdidas (sin evidencia explícita):** intención de pedido fuera de horario sin retomar (conv-0030); consulta de domicilio derivada a otra sede sin tarifa (conv-0033); cotización de $224.335 con descuentos sin confirmación del cliente (conv-0034) | conv-0030, 0033, 0034 | [Conv.] |
| B2-10 | **Incidencias de entrega y facturación resueltas por el asesor.** Se entregó un pedido equivocado y después se recibió el correcto, con disculpas; producto no pedido y facturado, cambiado al día siguiente | conv-0024, conv-0028 | [Conv.] |
| B2-11 | **Sede no listada.** Un cliente pregunta por la sede «Mayales», que no figura entre las 7 sedes de LinkSedes; el asesor da el número «de allá» | conv-0040 | [Conv.] + [Config.]. Pregunta para Henry (A-2) |
| B2-12 | **Positivo.** En varias conversaciones de clientes recurrentes el asesor responde en minutos con «Ya le confirme el pedido…», un texto fijo del asesor que no es una confirmación verificada. En conv-0023 las esperas fueron de la entrega. Los asesores informan los descuentos de la semana. El bot deriva bien cuando el mensaje dice explícitamente «pedido» o «domicilio» | conv-0025, 0035, 0039; conv-0034; conv-0032, 0033 | [Conv.] |

### Métricas descriptivas del bloque 2 (n = 20)
| Métrica | Valor |
|---|---|
| Resueltas solo por el bot | 1 de 20 (vacante, conv-0031, al segundo intento) |
| Respuesta del bot fuera de contexto | 3 de 20 (conv-0031, 0034, 0038) |
| Bot que no reconoce la sede | 1 de 20 (conv-0029) |
| Fuera del horario anunciado por el bot | 4 de 20 |
| — de ellas, con una solicitud concreta | 3 de 4 (conv-0030, 0039, 0040; conv-0021 solo saludó) |
| — solicitud retomada por el asesor al abrir | 2 de 3 (conv-0039, 0040; en conv-0030 no) |
| Pedido no concretado, con evidencia explícita | 2 de 20 (conv-0026 por falta de existencias; conv-0038, que compró en la sede) |
| Posible oportunidad de venta perdida | 3 de 20 (conv-0030, 0033, 0034) |
| Reclamo o incidencia | 3 de 20 |
| «PAGO CONFIRMADO» escrito por el asesor | 2 de 20 (no es compra verificada) |

### Limitaciones del bloque 2
- **Minimización** (registro): llegaron a la IA sin minimizar un número de documento con puntos de miles y una mención genérica de salud (conv-0032), nombres de una institución y de un barrio y un punto de referencia de una dirección (conv-0026, 0033, 0035), y el nombre de un barrio dentro de un audio transcrito (conv-0024). Además, al inspeccionar la interfaz antes del bloque, llegó el nombre visible de un contacto. Nada de eso se guardó: en los archivos se sustituyó. El filtro de la página se amplió a documentos con puntos y a menciones de salud.
- **Recorte**: 7 conversaciones de clientes recurrentes se guardaron solo con su parte final.
- **Ubicación indirecta**: algunas conversaciones nombran la sede más cercana al cliente o una sede no listada (conv-0023, 0033, 0040). Son nombres de sedes del negocio y se conservan porque sirven para las preguntas de horario y cobertura. No son datos personales directos, pero acercan a la zona del cliente.
- **Selección**: la referencia a las posiciones de la lista no fue estable durante las primeras aperturas, porque el panel reutiliza los elementos al reordenar. Desde conv-0032 se elige por fecha y posición dentro de la fecha. El índice impidió los duplicados.
- **Cambios posteriores a la aprobación de T-20261031-07, no evaluados**: B2-8, B2-12 y B2-3a se ajustaron según las 3 observaciones medias de la 2.ª evaluación.

  Quedan abiertas 6 observaciones bajas:
  - «Mayales» puede ser un barrio y no una sede, y en la lista de ubicaciones indirectas falta conv-0032;
  - las cédulas de 7-8 dígitos (dos grupos de miles) no las cubre el filtro;
  - el artículo faltante de conv-0023 no se cuenta como incidencia;
  - conv-0029 no es un «saludo sin continuación»;
  - B2-4 debe decir «cliente» y citar conv-0039;
  - los 10 duplicados descartados tampoco se pueden verificar con el índice.
- **No comprobado**: el contenido de las imágenes y los audios que no tienen transcripción. Tampoco qué agente o flujo produjo cada respuesta del bot: el panel solo muestra «bot».

---

## Bloque 3 (conv-0041 a conv-0060) · 2026-10-31 · T-20261031-08
**Nuevas: 20 · Acumulado: 60.** Archivo: `bloque-03.txt`. A partir del bloque 4, cada bloque tiene su propio informe (`2026-10-31-bloque-NN.md`).

**Cómo se seleccionaron**: las posiciones pares dentro de cada fecha de la lista.
- **27 de octubre** («martes»): k = 2 a 12, 6 conversaciones (conv-0041 a 0046). k = 0 tenía mensajes sin leer.
- **26 de octubre** («lunes»): k = 0, 2, 4, 8 y 10, 5 conversaciones (conv-0047 a 0051). k = 6 tenía mensajes sin leer.
- **25 de octubre** («domingo»): k = 0, 2 y 6, 3 conversaciones (conv-0052 a 0054). k = 4 tenía mensajes sin leer.
- **Etiqueta «sábado»**: k = 0, 2 y 4, 3 conversaciones (conv-0055 a 0057). Su última actividad es del 24 de octubre.
- **24/10/2026**: k = 0, 2 y 4, 3 conversaciones (conv-0058 a 0060).

No hubo duplicados con el índice. Las 3 conversaciones saltadas por no leídas proceden del registro del agente y no dejan rastro en los archivos.
- **Fechas** de la última actividad: del 24 al 27 de octubre. Las conversaciones de clientes recurrentes tienen historial desde el 4 de octubre.
- **Canal**: 20 de 20 por WhatsApp.

**Tipología observada** (n = 20; una conversación puede tener varias) [Conv.]. **Criterio**: las etiquetas de cada conversación en `bloque-03.txt`. Como en el bloque 2, una intención de pedido cuenta como pedido.

| Tipo | n | Conversaciones |
|---|---|---|
| Pedido o intención de pedido | 12 | 0041, 0043, 0044, 0050, 0052, 0053, 0058, 0059, 0060; 0056 (pedido concreto sin atender); 0047 y 0048 (intención) |
| Consulta de precio, existencias, domicilio o información | 9 | 0041, 0042, 0043, 0045, 0046, 0048, 0054, 0055, 0058 |
| Cliente recurrente (actividad en varios días) | 6 | 0044, 0050, 0052, 0053, 0059, 0060 |
| Fuera del horario que anuncia el bot | 7 | 0045, 0046, 0047, 0051, 0053 (la tarde anterior), 0055, 0056 |
| Cliente negocio o pedido de volumen | 5 | 0041 y 0058 (volumen), 0050 (despensa por volumen), 0056 (negocio), 0059 (negocio; pide factura electrónica) |
| Vacante | 1 | 0057 |
| Reclamo | 1 | 0047 (producto cobrado y no entregado en una sede) |
| Sin continuación tras el saludo o la primera respuesta | 4 | 0042, 0046, 0049, 0051 |

### Hallazgos del bloque 3
| # | Hallazgo | Evidencia | Tipo |
|---|---|---|---|
| B3-1 | **El aviso de fuera de horario sigue activo dentro del horario.** El martes 27 a las 08:19 el bot responde «seguimos fuera del horario», y un asesor contesta en ese mismo minuto. El domingo 25 a las 11:20 el bot responde lo mismo y el cliente replica: «según el msj que me mandaron estoy dentro el horario, dice 12:30». En los dos casos el aviso se había activado la tarde anterior (16:48 y 17:13) | conv-0045, conv-0053 | [Conv.]. [Causa probable]: la conversación queda dentro del flujo de fuera de horario hasta que la atiende un humano. Choca con H15, el archivo tras 11-12 h: aquí el aviso se repite unas 15 h y 18,5 h después. [Por comprobar]: el flujo |
| B3-2 | **El aviso de fuera de horario se activa en conversaciones nuevas, pero no siempre en las ya abiertas.** El domingo 25 a las 15:45 una conversación nueva recibe el aviso. Ese mismo día, a las 15:54, conv-0011 (bloque 1), que ya estaba activa, recibe el **horario de la sede MERCADO**, «6:00 a. m. a 7:00 p. m.». Ese mensaje añade que los pedidos por chat, domicilios y recogidas terminan entre 30 y 45 min antes del cierre. Contradice el horario dominical de MERCADO en LinkSedes (6:00-12:30) y el de domicilios del aviso (12:30). Mezcla tres conceptos: horario de tienda, pedidos por chat y domicilios. Es una contradicción pendiente de confirmar (H-C1, P-1) | conv-0051 frente a conv-0011 | [Conv.] + [Config.]. [Causa probable]: la condición de horario solo se evalúa al entrar por el flujo inicial. Pendiente de confirmar |
| B3-3 | **Contradicciones de horario (pendientes de confirmar):** (a) el lunes 26 a las 17:06 el bot anuncia que no hay atención humana y un asesor responde a las 17:23; (b) el domingo 25, en una recogida en sede, un asesor escribe «Estoy hasta la 1pm», mientras el aviso da domicilios hasta las 12:30. Puede tratarse del horario de atención humana, del de recogida o del de una tienda: en LinkSedes, CEDI cierra el domingo a las 13:00 (sin confirmar). No se supone cuál | conv-0047, conv-0052 | [Conv.] + [Config.]. **Lo confirma Henry** |
| B3-4 | **Pedidos fuera de horario sin respuesta humana.** Un pedido concreto (fruta) del sábado a las 16:48, 18 minutos después del cierre anunciado, recibe el aviso 3 veces y ninguna respuesta. Una consulta de existencias del sábado a las 18:30 tampoco tiene respuesta. Las dos figuran archivadas | conv-0056, conv-0055 | [Conv.]. Coincide con H15 (archivo tras 11-12 h); la causa no se comprobó |
| B3-5 | **Respuesta genérica del bot ante una petición explícita, en 5 de 20.** «Cuéntanos qué necesitas» responde a preguntas de precio repetidas (3 veces en conv-0041), a una consulta de existencias con cantidad (conv-0048), a una solicitud de vacante (3 veces, sin reconocerla nunca, conv-0057) y a una lista de pedido (conv-0059) | conv-0041, 0048, 0054, 0057, 0059 | [Conv.] |
| B3-6 | **El aviso de fuera de horario se repite.** El bot lo envía 2 veces en un minuto en conv-0046 y en conv-0056 (21 de octubre), y 3 veces en dos minutos en conv-0056 (24 de octubre) | conv-0046, 0056 | [Conv.] |
| B3-7 | **Sede no listada.** El cliente menciona la sede «La Esperanza», que no figura entre las 7 de LinkSedes. La mención de Don Campo solo consta en la nota del agente, no en la transcripción guardada | conv-0047 | [Conv.] + [Config.]. Pregunta A-2 |
| B3-8 | **Pagos.** Un QR que no funciona (conv-0041), datáfono (conv-0053), efectivo (conv-0050) y transferencias en las que el cliente envía una imagen (conv-0043, 0044, 0058, 0059, 0060; el contenido de las imágenes no se comprobó, salvo en conv-0059, donde el cliente lo dice). En conv-0052 se anuncia pago en efectivo y después se pide la llave para transferir. La verificación de una transferencia es confusa en conv-0059: el cliente dice que una imagen muestra un pago «viejo» y luego envía otra; es una lectura de un mensaje ambiguo. «PAGO CONFIRMADO» lo escribe el asesor en 3 conversaciones, y no es una compra verificada | conv-0041, 0043, 0044, 0050, 0053, 0058, 0059, 0060 | [Conv.] |
| B3-9 | **Faltantes de existencias en 6 conversaciones; alternativa ofrecida en 2.** Se ofrece una marca sustituta en conv-0050 y 0052. En las demás solo se informa que no hay | conv-0043, 0044, 0050, 0052, 0053, 0058 | [Conv.] |
| B3-10 | **Posibles oportunidades de venta perdidas (sin evidencia explícita; mismo criterio que B2-9):** pedido concreto fuera de horario sin respuesta (conv-0056); consultas de existencias fuera de horario no retomadas (conv-0046, conv-0055); intención de pedido a domicilio derivada a otra sede sin cierre (conv-0047, como conv-0033; puede ser solo el reclamo de un producto ya cobrado); intención de pedido con cantidad, con fotos enviadas y sin confirmación del cliente (conv-0048, como conv-0034). Se excluyen las consultas de precio respondidas sin intento de cierre (conv-0045, conv-0054), igual que en el bloque 2 | conv-0046, 0047, 0055, 0056 | [Conv.] |
| B3-11 | **Positivo.** Los asesores aceptan pedidos de volumen y de negocios (en conv-0059 se pide factura electrónica; no consta su emisión), recogida por el domiciliario del cliente y ventas adicionales a petición del cliente (salmón) | conv-0050, 0059, 0060 | [Conv.] |

### Métricas descriptivas del bloque 3 (n = 20)
| Métrica | Valor |
|---|---|
| Resueltas solo por el bot | 0 de 20 |
| Respuesta genérica del bot ante una petición explícita | 5 de 20 |
| Fuera del horario anunciado por el bot | 7 de 20 |
| — aviso enviado dentro del horario del propio aviso | 2 de 7 (conv-0045, 0053) |
| — sin ninguna respuesta humana | 2 de 7 (conv-0055, 0056) |
| Posible oportunidad de venta perdida | 5 de 20 (conv-0046, 0047, 0048, 0055, 0056) |
| Reclamo | 1 de 20 |
| «PAGO CONFIRMADO» escrito por el asesor | 3 de 20 (no es compra verificada) |

### Limitaciones del bloque 3
- **Minimización** (registro): llegaron a la IA sin minimizar:
  - un apellido (conv-0041);
  - un nombre de pila y parte de una dirección (conv-0043);
  - parte del nombre de un barrio (conv-0044);
  - el nombre del negocio de un cliente (conv-0056);
  - el nombre de otro negocio y una ciudad (conv-0059).

  Nada de eso se guardó: en los archivos se sustituyó.
- **Recorte**: 6 conversaciones se guardaron solo con su parte final.
- **Cambios posteriores a la aprobación de T-20261031-08, no evaluados**: se incluyó conv-0048 en las posibles oportunidades (5 de 20) y se matizó conv-0047.

  Quedan abiertas 5 observaciones bajas:
  - B3-5 no describe conv-0054;
  - en B3-8 falta conv-0052 en la columna de evidencia, y en conv-0059 solo consta lo que dice el cliente;
  - la tipología asigna 0042, 0047 y 0053 por el texto y no por las etiquetas, y conv-0055 encaja también en «sin continuación»;
  - en B3-1 las horas van en orden inverso;
  - en B3-11, donde dice «ventas adicionales» debe decir «productos añadidos a petición del cliente».
- **Etiquetas de fecha**: el panel usa nombres de día para la última semana y fechas para las anteriores. La etiqueta «sábado» agrupó conversaciones con última actividad el 24 de octubre, igual que la etiqueta «24/10/2026». No se encontraron duplicados entre ambas.
- **No comprobado**: el contenido de las imágenes y los audios sin transcripción. Tampoco qué agente o flujo produjo cada respuesta.
