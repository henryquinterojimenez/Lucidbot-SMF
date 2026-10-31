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
