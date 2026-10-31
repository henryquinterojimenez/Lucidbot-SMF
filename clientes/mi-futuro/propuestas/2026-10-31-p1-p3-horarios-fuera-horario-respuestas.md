# Mi Futuro: propuestas P-1, P-2 y P-3 (preparadas, **no aplicadas**)

**Fecha**: 2026-10-31 · **Tarea**: T-20261031-04 · **Cliente**: mi-futuro · **Plataforma**: solo LucidBot
**Autorización**: Henry, 2026-10-31, autoriza *preparar* las tres propuestas, con las reglas comerciales sin confirmar marcadas. **No autoriza aplicarlas**: ningún cambio en el bot hasta que Henry confirme las reglas de las Tablas A y B y revise esta propuesta.
**Base**:
- hallazgos: `../auditorias/2026-10-30-muestra-real.md` (H-C1, H-C1b, H-C3, H-C4; muestra de 20 conversaciones);
- configuración observada: `../auditorias/2026-10-30-recorrido-y-confirmacion.md` (H13, H15) y `../auditorias/2026-10-30-auditoria-tecnica.md` (H3, H4, H5);
- reglas pendientes: `../auditorias/2026-10-30-acciones-humanas.md` §1 (Tablas A y B);
- pruebas: `2026-10-31-pruebas-p1-p3.json`.

**Etiquetas**:
- **[Config.]**: visto en el panel el 2026-10-30.
- **[Conv.]**: visto en la muestra.
- **[Hipótesis]**: sin comprobar.
- **[Por comprobar en LucidBot]**: no se ha probado que la función exista o se comporte así en esta cuenta.
- **DATO_PENDIENTE**: regla del negocio que solo Henry puede dar. No se rellena con suposiciones.

---

## P-1. Horarios por sede

**Problema (evidencia)**:
- Domingo 2026-10-25 a las 15:54, el bot dijo que MERCADO «está abierto hoy» hasta las 7:00 p. m. Según el horario configurado en LinkSedes (sin confirmar, A-3), MERCADO estaba fuera de horario, y no se activó «FLUJO FUERA DE HORARIO». [Conv.] conv-0011.
- «Inicial» (Mi Futuro v3) aplica a todas las sedes un solo horario: lun-sáb 06:00-16:30, domingos y festivos 06:00-12:30. Coincide con el de MERCADO en LinkSedes. [Config.]
- Ningún horario de LinkSedes, de ninguna sede, termina a las 19:00. [Config.] Por tanto, el texto de «7:00 p. m.» no sale de LinkSedes. [Hipótesis] Posibles orígenes, ninguno comprobado: un agente de IA (el Default Agent u otro, H3 de la auditoría técnica); el nodo OpenAI «Generar texto» de «Inicial», que redacta los mensajes de CEDI, MERCADO u OTRAS SEDES (`../auditorias/2026-10-30-recorrido-y-confirmacion.md`); un flujo protegido; o una condición de horario que no distingue el domingo (H-C1b).
- Los festivos están fijados a mano en «Inicial», de agosto de 2026 a enero de 2027. [Config.] Esta propuesta no repite H4 de la auditoría técnica (calendario mantenible); lo enlaza.

**Cambios concretos propuestos**:

| # | Cambio | Dónde | Depende de |
|---|---|---|---|
| 1.1 | Localizar qué respondió «7:00 p. m.». Es una lectura, no un cambio: el texto de instrucciones del Default Agent y de los flujos que responden a «¿tienen servicio?». Si fue un agente de IA, se le añade la regla «no des horarios de memoria; usa solo el dato de horario del flujo o de LinkSedes». | Agentes de IA de la cuenta; flujos protegidos si procede | Lectura autorizada de esos textos (los protegidos siguen sin acceso) |
| 1.2 | **Horario general o por sede**. (a) Si es general, se deja una sola condición, documentada como general. (b) Si es por sede, la condición de horario de «Inicial» se evalúa con la sede del cliente y con su horario, no con el de MERCADO. [Por comprobar en LucidBot]: en «Inicial» solo se observaron las etiquetas CEDI.SIMPLE y MERCADO.SIMPLE, no una «sede elegida»; y LinkSedes es un campo de texto, así que los horarios tendrían que pasar a campos o condiciones por sede. | Flujo «Inicial» | **DATO_PENDIENTE** A-3 |
| 1.3 | Separar dos respuestas: «horario de la sede» y «hasta qué hora se reciben pedidos por chat». Según conv-0011, el bot indicó que los pedidos cierran entre 30 y 45 min antes del cierre (paráfrasis), pero esa regla no está confirmada. | Texto de respuesta en «Inicial» o en el agente | **DATO_PENDIENTE** A-4 (hora límite de pedidos por chat) |
| 1.4 | Comprobar que la condición distingue el domingo. A las 15:53 de un domingo debía saltar el flujo de fuera de horario y no saltó. Se prueba con el caso P1-01 en el entorno de prueba (ver «Cómo se probaría») y, si falla, se corrige la condición del día de la semana. | Condiciones #3/#4 de «Inicial» | Entorno de prueba; la causa es [Hipótesis] |
| 1.5 | Festivos: aplicar H4 de la auditoría técnica (calendario mantenible) con la lista y la regla que confirme Henry. | «Inicial» | **DATO_PENDIENTE** A-5 |

**Texto propuesto** para la respuesta de horario. Las variables las rellena el flujo, no el agente. [Por comprobar en LucidBot]: que el flujo pueda calcular `apertura`, `cierre`, `hora_limite_pedidos` y `proxima_apertura` según la sede y el día; si no puede, se usa un texto fijo por sede.
> «La sede {{sede}} atiende hoy de {{apertura}} a {{cierre}}. Los pedidos por chat se reciben hasta las {{hora_limite_pedidos}}.»
> Si la sede está cerrada: se pasa a P-2.

**Pruebas**: P1-01 a P1-04 (`2026-10-31-pruebas-p1-p3.json`). **No ejecutadas.**

---

## P-2. Atención y captura de solicitudes fuera de horario

**Problema (evidencia)**:
- Fuera de horario, el bot envía el horario de domicilios y pide al cliente que vuelva a escribir. [Conv.] conv-0010, conv-0013 y conv-0019. En conv-0010 y conv-0019, al abrir, el asesor solo saluda y no retoma lo pedido; en conv-0013 el pedido sí se atendió a las 06:04; posibles oportunidades de venta perdidas en conv-0010 y conv-0019.
- «FLUJO FUERA DE HORARIO» (id 1786314177338) asigna la conversación a «4. FUERA DE HORARIO» por turno rotativo, espera 11 o 12 h y la archiva con «Cerrar» (id 1778199416107). [Config.] [Hipótesis] Una conversación que nadie atendió queda archivada y puede no verse al abrir.

**Cambios concretos propuestos.** Hay dos variantes y Henry elige una (**DATO_PENDIENTE** A-6). Ninguna envía mensajes por iniciativa propia: el bot responde solo al mensaje del cliente.

| # | Variante A: se aceptan solicitudes fuera de horario | Variante B: solo se informa |
|---|---|---|
| 2.1 Mensaje | «Ahora estamos fuera de horario. La sede {{sede}} abre {{proxima_apertura}}. Si quieres, déjanos tu pedido (productos y cantidades), si es domicilio o recogida, y tu medio de pago. Un asesor lo confirmará al abrir. Hasta esa confirmación el pedido no está aceptado.» | «Ahora estamos fuera de horario. La sede {{sede}} abre {{proxima_apertura}}. Tu mensaje queda guardado y un asesor lo verá al abrir.» No pide que vuelva a escribir. |
| 2.2 Etiqueta | `pendiente-apertura` cuando el cliente deja contenido después del aviso | `pendiente-apertura` también, para que se vea al abrir |
| 2.3 Aviso una sola vez | El aviso de fuera de horario se envía **una sola vez** por periodo de cierre; los siguientes mensajes no lo repiten (relacionado con P-3). [Por comprobar en LucidBot]: requiere guardar en un campo que el aviso ya se envió | Igual |
| 2.4 Archivo automático | Las conversaciones con `pendiente-apertura` **no** se archivan con «Cerrar» tras 11-12 h, o la espera se alarga hasta la apertura | Igual. Si archivar es la práctica deseada, Henry lo confirma (A-7) |
| 2.5 Apertura | Procedimiento del primer turno (no es un cambio del bot): filtrar `pendiente-apertura`, leer lo que el cliente dejó y retomarlo, sin enviar solo el saludo de plantilla | Igual |

**Límites**:
- No se promete hora de entrega, cobertura ni tarifa. Esos datos están pendientes (A-8 a A-10).
- [Por comprobar en LucidBot]: que el flujo pueda poner una etiqueta según haya mensajes después del aviso y que «Cerrar» pueda condicionarse a una etiqueta.
- [Hipótesis] Tras más de 24 h sin mensaje del cliente, WhatsApp puede limitar la respuesta del asesor. Las esperas observadas son más cortas, pero se comprueba en la prueba.

**Pruebas**: P2-01 a P2-04. **No ejecutadas.** La P2-04 es operativa (la cola al abrir), no del bot.

---

## P-3. Prevención de respuestas repetidas o fuera de contexto

**Problema (evidencia)**, con los identificadores de la muestra:
- **Fuera de contexto (3)**:
  - conv-0008: «Cuéntanos qué necesitas» 3 veces, ante una consulta de tortas y ante «Un asesor»;
  - conv-0013: la misma frase ante un pedido de 6 kg;
  - conv-0006: «¡Con gusto!» 4 veces seguidas ante «¿Ya salió el pedido?».
- **Solo repetidas (3)**:
  - conv-0011: bienvenida y «¡Con gusto!» repetidos tras «Gracias»;
  - conv-0012: bienvenida repetida en dos días;
  - conv-0016: 3 bienvenidas en un minuto ante un reclamo.
- [Config.] El orden de atención de la cuenta es palabras clave → IA → respaldo («Inicial», id 1778196538813). Hay dos «Inicial», funciones solapadas y la palabra clave «MifuturoV2» (H3 y H5 de la auditoría técnica).
- [Hipótesis] Cada mensaje suelto vuelve a entrar por el respaldo o por el Default Agent, aunque la conversación ya esté con un asesor.

**Cambios concretos propuestos**:

| # | Cambio | Dónde | Depende de |
|---|---|---|---|
| 3.1 | **Localizar el origen** de «Cuéntanos qué necesitas», «¡Con gusto!» y la bienvenida de la cuenta: qué flujo o agente envía cada texto. Es una lectura previa obligatoria. | «Inicial» (ambas), Default Agent, funciones | Lectura de los textos; los flujos protegidos siguen sin acceso |
| 3.2 | **Una sola bienvenida por conversación activa**: un campo de usuario con la fecha de la última bienvenida, y una condición que la omite si fue en las últimas {{ventana}} horas. | Inicio de «Inicial» o del flujo que da la bienvenida | **DATO_PENDIENTE** B-6 (ventana, p. ej. 12 h); [Por comprobar en LucidBot]: guardar y comparar fecha en un campo |
| 3.3 | **Silencio del bot cuando un asesor tiene la conversación**: si está asignada a un grupo humano y abierta, el bot no envía bienvenidas, «¡Con gusto!» ni «Cuéntanos qué necesitas». | Ajuste de pausa del bot al asignar a humano, o condición al inicio del respaldo | [Por comprobar en LucidBot]: qué ajuste existe |
| 3.4 | **No pedir «qué necesitas» si ya lo dijo**: si el mensaje trae un pedido (producto con cantidad o peso), pide un asesor o es un reclamo, se deriva a «Espera» sin la pregunta genérica. [Por comprobar en LucidBot]: reconocer pedido, asesor o reclamo en texto libre desde el respaldo | Instrucciones del Default Agent o condición del respaldo | 3.1 |
| 3.5 | **«¡Con gusto!» como máximo una vez** por conversación y nunca como respuesta a una pregunta («¿Ya salió el pedido?» → derivar o dar el estado). [Por comprobar en LucidBot]: contador por conversación | Donde se origine (3.1) | 3.1 |

**Pruebas**: P3-01 a P3-05. **No ejecutadas.**

---

## Preguntas del negocio que usa esta propuesta
Numeración propia de esta propuesta. Las preguntas salen de las Tablas A y B (`../auditorias/2026-10-30-acciones-humanas.md` §1), salvo B-6, que es nueva.

| Id | Pregunta | Ya se sabe (configurado u observado, sin validar) |
|---|---|---|
| A-1 | ¿Domicilio local, recogida, envío nacional o una combinación? | Funciones `DOMI`, `RECOGER` y `Domicilio`. POPULANDIA «no tiene atención por domicilio». El agente de la plantilla habla de envío nacional |
| A-2 | ¿Está vigente la lista de sedes? | MERCADO y CEDI (principales), GALERIA, NEVADA, NOVALITO, SABANA y POPULANDIA |
| A-3 | ¿Son correctos los horarios de LinkSedes? ¿El bot debe usar el horario de cada sede o uno general? | Valores de LinkSedes por sede (Tabla A). «Inicial» usa el de MERCADO para todas |
| A-4 | ¿Hasta qué hora se reciben pedidos por chat (antes del cierre)? | El bot indicó entre 30 y 45 min antes del cierre (conv-0011, paráfrasis). No hay regla configurada a la vista |
| A-5 | ¿Los festivos se atienden con el horario de domingo? ¿Quién mantiene la lista desde febrero de 2027? | Festivos fijados a mano hasta enero de 2027 |
| A-6 | Fuera de horario, ¿se reciben pedidos para atender al abrir (variante A) o solo se informa (variante B)? | Hoy solo se informa y se pide volver a escribir |
| A-7 | ¿Es correcto archivar tras 11-12 h una conversación sin atender? | Así está configurado («Cerrar») |
| A-8 | ¿Cuál es el tiempo real de entrega del domicilio y, si existe, del envío nacional? | El texto configurado dice «1 a 5 días hábiles» |
| A-9 | ¿Qué zonas cubre cada sede? | Sin dato |
| A-10 | ¿Cuáles son la tarifa del domicilio y el pedido mínimo? | Campo `PrecioDomicilio`, con valor no leído. Hay confusión en conv-0003, conv-0005 y conv-0020 |
| B-1 | ¿Qué medios de pago se aceptan en domicilio y cuáles en recogida? | Funciones `DATAFONO`, `EFECTIVO` y `TRANSFERENCIA` |
| B-2 | ¿Quién verifica la transferencia y en cuánto tiempo? ¿Qué cuenta oficial puede dar el bot? | Flujo «0007 PAGO VERIFICADO TRANSFERENCIA», sin revisar. Esperas en el pago: el valor a pagar llegó 1 h 40 min después del pedido (conv-0016) y un pedido quedó una noche a la espera del área financiera (conv-0020) |
| B-3 | ¿Cuál es la fuente autorizada del catálogo, los precios y las promociones? | `catalogo_de_productos` y `Precio_1` a `Precio_4`, con valores no leídos |
| B-4 | ¿Qué convierte a un cliente en mayorista? | `Tipo_Compra = Mayorista` deriva a un flujo de vendedor del CEDI, en el «Inicial» de Mi Futuro Nuevo, sin conexión confirmada |
| B-5 | ¿Cuándo está confirmado y cuándo pagado un pedido? ¿La factura en SIESA es la prueba de compra? | Flujos «#1. CONFIRMAR PEDIDO» y «0002 PEDIDO TOMADO VENDEDOR». Los asesores escriben «PAGO CONFIRMADO» |
| B-6 | ¿Durante cuántas horas se considera activa una conversación para no repetir la bienvenida? | Nueva. Se observaron repeticiones en un mismo minuto y en dos días distintos |
| B-7 | ¿En qué horario atiende cada grupo humano y quién? | Grupos «1A. PENDIENTE CEDI», «1B. PENDIENTE MERCADO», «1. PENDIENTE GENERAL» y «4. FUERA DE HORARIO» |

## Cómo se probaría y cómo se revierte (cuando Henry lo autorice; hoy no)
**Nivel de cada paso** (`docs/politica-autonomia.md`):
- **Nivel 2**: probar solo en un bot o sandbox de pruebas marcado explícitamente como tal, con datos sintéticos y nunca con contactos reales.
- **Escritura externa**: crear copias de flujos, campos o etiquetas en la cuenta real de Mi Futuro, aunque sea en modo desarrollo. Hoy la etapa (`etapa_global`) lo bloquea. Solo se haría con una decisión registrada de Henry y el cambio de etapa correspondiente.
- **Nivel 3**: publicar exige todas las puertas de publicación de `docs/politica-autonomia.md` §Puertas de publicación.
- **Hoy no hay sandbox**: `recursos_sandbox` de `../politica.json` está vacío, así que no se puede probar hasta que una persona registre un bot o sandbox de pruebas.

**Pasos**:
1. Probar en el bot o sandbox de pruebas marcado. Los flujos originales no se tocan.
2. Ejecutar los 13 casos del JSON y registrar el resultado en `../evaluaciones/`.
3. Publicar solo por las puertas de nivel 3.

**Reversión por tipo de cambio.** Antes de cualquier cambio se guarda una copia del original.

| Tipo de cambio | Cambios | Copia previa | Cómo se revierte |
|---|---|---|---|
| Flujos (condiciones, textos, «Cerrar» condicionado) | 1.2-1.5, 2.1, 2.3, 2.4, 3.2 | El flujo original se conserva sin cambios | Volver a apuntar la palabra clave o el respaldo al flujo original |
| Instrucciones de agentes de IA | 1.1, 3.4, 3.5 | Texto completo de las instrucciones anteriores, guardado fuera de Git si contiene datos | Restaurar ese texto |
| Ajuste de la cuenta (pausa del bot al asignar a humano) | 3.3 | Valor anterior del ajuste, anotado con fecha | Volver al valor anotado |
| Campos y etiquetas nuevos (`pendiente-apertura`, fecha de bienvenida, aviso enviado) | 2.2, 2.3, 3.2 | Lista de lo creado | Dejar de usarlos en los flujos. No se borran hasta confirmar que nada depende de ellos |
| Procedimiento del primer turno | 2.5 | — | Volver a la práctica anterior. No es un cambio del bot |

> **Cambios posteriores a la aprobación (2026-10-31), no evaluados**: corrección de las 7 observaciones bajas de la 2.ª evaluación (sandbox inexistente, puertas por enlace, marcas en 3.4 y 3.5, «por periodo de cierre», «en dos días distintos», bienvenida sin texto literal; en el JSON, horario de P1-01 referido a A-3, entradas generalizadas y ejecución solo en sandbox registrado).

## Qué no hace esta propuesta
- No fija horarios, cobertura, tarifas ni condiciones de pedido. Todo eso va como DATO_PENDIENTE.
- No usa productos distintos de LucidBot.
- No resuelve P-4 a P-9. Los problemas del cobro del domicilio, el traspaso de turno y los clientes recurrentes siguen en `../auditorias/2026-10-30-muestra-real.md` §5.

## Estado
| Elemento | Estado |
|---|---|
| Propuesta P-1 a P-3 | Preparada; revisión independiente en T-20261031-04 |
| Pruebas sintéticas (13) | Preparadas, **no ejecutadas** |
| Cambios en el bot | **Ninguno** |
| Reglas del negocio | Pendientes de Henry: A-1 a A-10 y B-1 a B-7. P-1 a P-3 dependen directamente de A-3 a A-7 y B-6 |
