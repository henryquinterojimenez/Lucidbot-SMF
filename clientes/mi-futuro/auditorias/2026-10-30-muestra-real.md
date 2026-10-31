# Mi Futuro: auditoría de conversaciones reales (muestra parcial, 20 de 30)

**Fecha**: 2026-10-30 · **Cliente**: mi-futuro · **Autorización**: U20 (`../autorizaciones/2026-10-30-u20-henry.md`), H23 opción A.
**Plataforma**: solo LucidBot. Los nombres heredados de flujos o variables («LucidSales») no demuestran otro producto.
**Estado**: informe sobre **20 conversaciones**. No se ha modificado el bot, ningún flujo, estado ni configuración, y no se ha enviado ningún mensaje.
- **2026-10-30**: las 10 restantes quedaron pendientes porque la extensión de Chrome se desconectó durante la extracción.
- **2026-10-31**:
  - se reanudó la extracción y se leyeron **2 conversaciones nuevas**. Ese día estaban en las posiciones 32 y 33 de la lista: en las posiciones 0 a 10 había conversaciones con mensajes sin leer, que se saltaron, y en las 11 a 31, las 21 abiertas el 2026-10-30, desplazadas por la actividad nueva. La posición no identifica una conversación de forma estable;
  - **no se guardaron**: la escritura en la muestra quedó bloqueada por la regla de permisos que deniega la carpeta privada (`Edit` rechazado: «File is covered by a Read deny rule»). No se cambió de herramienta para esquivarlo;
  - esas 2 conversaciones **no forman parte** de la muestra, de las métricas ni de los hallazgos;
  - su texto llegó a la IA (ver §1.1).
  - **Estado de las conversaciones el 2026-10-31** (*añadido después de la evaluación aprobada; no evaluado*):
    - no se recargó la bandeja: se usó la pestaña ya abierta, así que el panel no abrió por su cuenta la conversación más reciente;
    - solo se abrieron conversaciones sin marca de no leído;
    - el conjunto de conversaciones marcadas como no leídas (12, en las posiciones 0 a 10 y 54) era el mismo antes y después de la lectura, según la marca en negrita de la lista;
    - el contador lateral «No leído» marcaba 0 pese a esas 12 marcas, así que no sirve de prueba.

## 0. Estado de verificación (separado)
| Comprobación | Estado |
|---|---|
| Informe revisado por un evaluador independiente | **Sí**: 2.ª evaluación aprobada el 2026-10-30. Los cambios del 2026-10-31 (§0, §1.1, H-C1, H-C4, métricas) se evalúan aparte |
| Formato validado automáticamente | **Sí, el archivo completo** (2026-10-31): 20 conversaciones, 0 errores (§0.1) |
| Citas y métricas contrastadas con la muestra por alguien distinto del autor | **Sí** (2026-10-31, T-20261031-06): evaluación independiente aprobada sobre la muestra trasladada, con los matices de §0.1 |

## 0.1 Contraste con la muestra (2026-10-31, T-20261031-06)
Hecho por el agente sobre la muestra trasladada por Henry a la carpeta externa autorizada (`evidencia-mi-futuro/auditoria-conversaciones/`, fuera de Git). Un script local buscó en la muestra las citas del informe y los recuentos principales. Es una comprobación automática más una revisión del agente; **no es una revisión humana**.
- **Recuento real**: 20 conversaciones. Por grupo: pedido 8, asesor 5 y azar 7, como en §4. Por canal: 19 de WhatsApp y 1 de Instagram.
- **Citas literales encontradas** en la conversación indicada (algunas difieren solo en mayúsculas o tildes): «ya lo solucionaron por otra parte» y «quedé en cero» (conv-0008); «Ya lo compré ayer» y «está abierto hoy» (conv-0011); «ya iba incluido y cobraron 23 mil», «No incluiste el domicilio», «El valor es sin domicilio» y «el domicilio está incluido»; «llave»; «si solo necesitas información…»; «Gracias por su compra»; «PAGO CONFIRMADO»; «Cuéntanos qué necesitas».
- **Citas que son paráfrasis**, no literales. El sentido coincide:
  - «la compañera salió a las 5»: el texto real es más largo y dice que la compañera que tomaba el pedido salió a las 5 (conv-0008);
  - «Confírmeme o cancele»: son dos mensajes, uno pide confirmar y otro dice que si no, cancele (conv-0003);
  - «le doy el contacto de la sede Novalito»: el texto real es «voy a darle el contacto de la sede Novalito» (conv-0009);
  - «¿Ya salió el pedido?» y «¿tienen domicilios ahora?»: coinciden salvo en signos y mayúsculas;
  - el texto de fuera de horario lleva formato y saltos de línea.
- **Recuentos comprobados**:
  - conv-0008: «Cuéntanos qué necesitas» 3 veces;
  - conv-0006: «¡Con gusto!» 4 veces, entre las 11:03 y las 11:09;
  - conv-0016: 3 bienvenidas en un minuto;
  - conv-0015: 8 adjuntos sin respuesta.
- **Corregido**: en §4, conv-0005 es del grupo azar, no del grupo pedido. Ahora figura así: confusión sobre el domicilio en pedido 1, asesor 1 y azar 1; el total, 3, no cambia.
- **Matices**:
  - conv-0012: el informe dice «7 pedidos entre el 22 y el 30». En la muestra hay mensajes del cliente en 6 días distintos y 4 bienvenidas. El número exacto de pedidos no se ha comprobado.
  - conv-0011: la bienvenida aparece 2 veces en 3 días y «¡Con gusto!» 1 vez. La primera bienvenida y el «¡Con gusto!» llegan tras «Gracias» el día 25; la del 28 es la bienvenida normal ante un pedido nuevo. Clasificarla como «solo repetida» es una interpretación.
- **Horarios (H-C1), con más contexto**: a las 15:53 del domingo el bot preguntó primero de qué sede quería el horario. A «Mercado» respondió con un horario de 6:00 a. m. a 7:00 p. m. y añadió que «los pedidos por chat, domicilios y recogidas» terminan 30-45 min antes del cierre. El mensaje de fuera de horario, en cambio, habla de «horario de atención humana por chat» y de «horario de atención para domicilios», con lun-sáb 6:00-16:30 y dom/festivos 6:00-12:30. Henry pidió no dar por hecho cuál es correcto. Hay al menos **cuatro horarios distintos**: tienda, recepción de pedidos por chat, domicilios y atención humana. Ninguno está confirmado, así que lo que consta en H-C1 es una **contradicción pendiente de confirmar**, no un error comprobado. Se incorporará a P-1 cuando se actualice con los bloques nuevos; la versión actual de la propuesta todavía no hace esta distinción.
- **Validación automática del archivo completo** (2026-10-31): `preparar_muestra.preparar` + `formato_conversaciones.validar(permitir_reales=True)` dan 20 conversaciones, 531 mensajes, **0 errores y 0 avisos**. El minimizador local marcó 78 sustituciones de nombre y 122 líneas para revisar; no se imprimieron.
- **No comprobado**: la revisión humana íntegra de la muestra.

> *Cambios posteriores a la aprobación de T-20261031-06 (2026-10-31), no evaluados*: se actualizaron §0, §1.2, §2, H-C1 y §6 para que no contradigan §0.1, y se precisó conv-0011. Quedan abiertas 4 observaciones bajas de esa evaluación:
> - en conv-0006, los cuatro «¡Con gusto!» no son seguidos y 3 responden a agradecimientos;
> - en conv-0012, el agradecimiento que precede a la bienvenida cambia de un día a otro;
> - la muestra etiqueta 5 conversaciones de clientes recurrentes (incluida conv-0011), y el informe dice 4;
> - «si hay» va sin tilde en la fuente.

## 1. Método y límites
- **Vía**: Claude in Chrome sobre la bandeja (Inbox) del panel, en modo lectura. Filtro «Archivado» y vista «Todo». El contador «No leído» estaba en **0** al empezar, así que todas las conversaciones abiertas ya estaban leídas. Se abrió cada una con un clic normal, sin escribir, sin reasignar y sin tocar el interruptor del bot.
- **Efecto observado**: al entrar en la bandeja, el panel abre solo la conversación más reciente. No se observó ningún cambio en «No leído».
- **Quién hizo cada paso y con qué autorización**: la extracción, la minimización y la revisión las hizo **el agente (Claude)**, no Henry. La vía Chrome y la preparación de la muestra por el agente las autorizó Henry por escrito en la sesión del 2026-10-30 («Autorizo esa lectura y la preparación local de la muestra»). Esa autorización cubre la lectura y la preparación por el agente. Respecto de la condición de U20 «minimizar antes del análisis» y del paso «Henry copia y revisa antes de la IA» del procedimiento, **hubo una desviación parcial**, descrita en el punto siguiente (`u20-preparacion-2026-10-29.md` §4, `autorizaciones/2026-10-30-u20-henry.md` punto 2).
- **Extracción y minimización**: un script en la página sustituyó correos, URL, teléfonos, documentos, direcciones con patrón y los nombres del contacto y del personal **antes** de devolver el texto. **Ese filtro no fue completo**: llegaron a la IA sin minimizar algunos nombres de clientes y de personal, un nombre unido a un teléfono, dos direcciones sin patrón y una notificación bancaria con los últimos dígitos de una tarjeta. El agente los sustituyó a mano al escribir la muestra; no se copiaron a la muestra ni a este informe. **La revisión íntegra por Henry no se ha hecho**: es recomendable antes de cualquier uso adicional de la muestra. Los audios aparecen con la transcripción que muestra el panel, a veces resumida.
### 1.1 Incidente de minimización (registro permanente)
- **2026-10-30, 20 conversaciones**:
  - Datos identificativos que **llegaron a la IA sin minimizar**: nombres de clientes y de personal, un nombre unido a un teléfono, dos direcciones sin patrón y una notificación bancaria con los últimos dígitos de una tarjeta.
  - Se sustituyeron después, al escribir la muestra. **Sustituirlos después no significa que no llegaran a la IA**: llegaron.
- **2026-10-31, 2 conversaciones leídas y no guardadas**:
  - Se reforzó el filtro de la página, que ahora cubre tratamientos («don», «sr.», «hola X»), nombres en mayúsculas, nombres pegados a teléfonos, notificaciones bancarias y más formas de dirección.
  - Aun así llegaron a la IA el nombre de una entidad cliente, un nombre de pila en minúsculas tras un tratamiento y el nombre de un barrio.
  - El filtro se amplió a los tratamientos seguidos de minúsculas, pero no se aplicó a más conversaciones porque la extracción se detuvo.
- **2026-10-31, inspección de la interfaz antes del bloque 2**: una consulta del agente para localizar los controles de la cabecera de la lista devolvió el nombre visible de un contacto, tal como figura en la lista de chats. **Llegó a la IA.** No se copió a ningún archivo. Desde entonces, las consultas de la interfaz excluyen los textos de la lista de chats.
- **Límites del método**: el filtro funciona por patrones. No detecta nombres en minúsculas sin tratamiento, barrios o lugares sin palabra clave, ni datos dentro de imágenes o audios no transcritos. **Ningún método disponible garantiza que la IA no vea datos identificativos**: solo los reduce.

- **Procedimiento para reanudar con conversaciones nuevas** (propuesto; se aplica solo si Henry lo acepta en H26):
  1. Henry permite la escritura en el archivo de la muestra o indica otra ruta autorizada.
  2. Henry acepta por escrito el riesgo residual descrito arriba, o hace él la copia y la minimización (procedimiento original).
  3. El agente salta las conversaciones con mensajes sin leer y detecta duplicados por la fecha, la hora y el emisor del primer mensaje, no por la posición.
  4. El agente aplica el filtro reforzado y revisa cada conversación antes de guardarla.
  5. Las 2 conversaciones leídas el 2026-10-31 solo se pueden incorporar volviéndolas a leer, y eso expone su texto a la IA una segunda vez.

### 1.2 Muestra y selección
- **Muestra**: desde el 2026-10-31 está en `evidencia-mi-futuro/auditoria-conversaciones/muestra-2026-10.txt`. La trasladó Henry desde la carpeta privada del cliente. Está fuera de Git y solo en este equipo (H23).
  - **Validación automática**: con el validador real (`preparar_muestra.preparar` + `formato_conversaciones.validar`) solo se validó la **conversación 1**, con 0 errores. *Superado el 2026-10-31: el archivo completo se validó con 0 errores (§0.1).*
- **Selección**: se abrieron 21 conversaciones (posiciones 0 a 20 de la lista) y se incluyeron 20. La posición 18, una segunda consulta de vacantes, no se incluyó porque esa categoría ya estaba representada. No se excluyó ninguna por datos sensibles. Criterio de los grupos:
  - grupo-pedido (n = 8): el cliente pide productos, precio o cotización;
  - grupo-asesor (n = 5): la conversación gira en torno a la intervención humana (pidió una persona, hubo un reclamo o la gestión del asesor es el centro);
  - grupo-azar (n = 7): no es una muestra aleatoria estricta, sino las primeras de la lista que no entraban en los otros grupos.
- **Recorte**: en cada conversación solo se leyeron los mensajes cargados, unos 20 a 60, desde el 2026-10-02. En las conversaciones muy largas de clientes recurrentes se recortaron los días repetidos.
- **Sesgo**: la lista está ordenada por actividad reciente; casi todo es del 29 y 30 de octubre, y 19 de las 20 conversaciones son de WhatsApp. Las métricas describen **solo esta muestra**, por grupo, y no se extrapolan.
- **Etiquetas de evidencia**: **[Config.]** = configuración observada en la auditoría técnica; **[Conv.]** = comportamiento visto en las conversaciones (`conv-NNNN` = orden en el archivo de la muestra); **[Hipótesis]** = sin confirmar.

## 2. Resumen
1. **El bot no atiende ventas: solo saluda y deriva.** En 18 de 20 conversaciones toda la gestión fue humana. El bot resolvió solo la de vacantes (conv-0001), y la de Instagram (conv-0015) no tuvo ninguna respuesta. [Conv.]
2. **Venta perdida con evidencia explícita: 1** (conv-0008: la clienta dice que lo de las tortas «ya lo solucionaron por otra parte» y que con los deditos «quedé en cero»). **Posibles oportunidades de venta perdidas: 3**:
   - conv-0011: «Ya lo compré ayer», sin decir dónde;
   - conv-0010 y conv-0019: sin seguimiento después de la atención fuera de horario.

   Las causas observadas son un horario dado por el bot que contradice otros horarios configurados (pendiente de confirmar, §0.1), el cambio de turno sin traspaso y la atención fuera de horario sin recoger el pedido. [Conv.]
3. **Respuestas del bot defectuosas en 6 de 20 conversaciones**:
   - **fuera de contexto** en 3: conv-0006, conv-0008 y conv-0013;
   - **solo repetidas**, con la bienvenida o «¡Con gusto!» repetidos sin contradecir lo pedido, en otras 3: conv-0011, conv-0012 y conv-0016.

   Detalle en H-C4. [Conv.]
4. **El cobro del domicilio y el pago por transferencia generan fricción**: hay 3 conversaciones con confusión sobre el domicilio y 4 con demoras o dudas de pago. [Conv.]
5. **Hay una base de clientes recurrentes con pedidos casi diarios** (4 en la muestra) que el bot trata como desconocidos en cada ocasión. [Conv.]

## 3. Hallazgos con evidencia (priorizados por impacto comercial × frecuencia)

| # | Hallazgo | Evidencia | Tipo | Prioridad |
|---|---|---|---|---|
| H-C1 | **El bot da un horario que contradice el de domicilios (pendiente de confirmar, §0.1): posible oportunidad de venta perdida.** El **domingo** 2026-10-25 a las 15:54 el bot dice que MERCADO «está abierto hoy» hasta las 7:00 p. m. y que los pedidos cierran 30-45 min antes. El cliente pide a las 15:56 y nadie le atiende. El lunes a las 06:02 el asesor le envía el horario de domicilios (domingos y festivos hasta las 12:30 p. m.) y el cliente responde «Ya lo compré ayer». No dice dónde: **no hay evidencia explícita** de que comprara en otro sitio. | conv-0011 (2026-10-25 15:53-15:56 y 2026-10-26 06:02-06:04) | [Conv.] | Alta |
| H-C1b | **El bot no reconoció que estaba fuera de horario.** El valor configurado en LinkSedes para MERCADO los domingos y festivos es 6:00-12:30, y existe el flujo «FLUJO FUERA DE HORARIO». A las 15:53 de un domingo no se activó ese flujo y el bot dio un horario (7:00 p. m.) que no coincide con ningún valor de LinkSedes para MERCADO. Puede que la comprobación de horario no distinga el domingo o que la respuesta de horarios salga de otra fuente. | Tabla A (`2026-10-30-acciones-humanas.md`) y mapa del recorrido frente a conv-0011 | [Config.] + [Conv.]; la causa es [Hipótesis] | Alta |
| H-C2 | **Cambio de turno sin traspaso.** Un encargo de repostería (tortas y unos 70 «deditos») queda sin datos de transferencia de un día para otro porque «la compañera salió a las 5». Al día siguiente ya no hay capacidad y la clienta dice «quedé en cero». | conv-0008 (29-30 oct) | [Conv.] | Alta |
| H-C3 | **Fuera de horario, el bot pide que el cliente vuelva a escribir y no recoge el pedido.** Al día siguiente el asesor solo saluda y no retoma lo que se pidió. El mensaje de fuera de horario del bot dice: «Horario de atención para domicilios: Lunes a sábado: 6:00 a. m. a 4:30 p. m. Domingos y festivos: 6:00 a. m. a 12:30 p. m.» (conv-0010, conv-0013 y conv-0019; un asesor envía el mismo texto en conv-0011). | conv-0010 (pide la cuenta para transferir a las 16:40 y al día siguiente solo recibe un saludo); conv-0019 (21:41, «¿tienen domicilios ahora?», y al día siguiente solo un saludo); conv-0013 (pedido de 7 kg el martes 27 a las 03:17, que se atendió a las 06:04; es un pedido distinto del de 6 kg del día 24) | [Conv.] | Alta |
| H-C4 | **Respuestas del bot defectuosas (6 conversaciones).** **(a) Fuera de contexto**: la respuesta no corresponde a lo que pidió el cliente (3). **(b) Solo repetidas**: mensajes duplicados que no contradicen la petición (3). | **(a)** conv-0008: «Cuéntanos qué necesitas» 3 veces, ante una consulta de tortas y ante «Un asesor». conv-0013: «Cuéntanos qué necesitas» ante un pedido de 6 kg. conv-0006: «¡Con gusto!» ante «¿Ya salió el pedido?» (4 veces seguidas, así que además se repite). **(b)** conv-0011: bienvenida y «¡Con gusto!» repetidos tras «Gracias». conv-0012: bienvenida repetida tras «Muchas gracias» en dos días. conv-0016: 3 bienvenidas en un minuto ante un reclamo | [Conv.]. Coincide con H5 de la auditoría técnica, sobre funciones solapadas y rutas imprevisibles | Alta |
| H-C5 | **Cobro del domicilio confuso o erróneo.** | Doble cobro («ya iba incluido y cobraron 23 mil», conv-0003). «No incluiste el domicilio» sin respuesta antes del cierre (conv-0005). «El valor es sin domicilio» y, minutos después, «el domicilio está incluido» (conv-0020) | [Conv.]. La tarifa sigue sin dato (Tabla A) | Media-alta |
| H-C6 | **Fricción en el pago por transferencia.** | El cliente pide la «llave» (conv-0007). El cliente espera el valor 1 h 40 min después de pedir (conv-0016). Pedido de $390.540 en pausa toda la noche, a la espera del área financiera (conv-0020). «Confírmeme o cancele» (conv-0003) | [Conv.] | Media-alta |
| H-C7 | **Consultas de precio sin intento de cierre.** El asesor responde el precio o «sí hay» y no ofrece enviarlo. Después llega el cierre genérico «si solo necesitas información…». | conv-0004, conv-0010, conv-0014 | [Conv.] | Media |
| H-C8 | **Cotización derivada a otra sede** en lugar de responderla. | conv-0009 («le doy el contacto de la sede Novalito») | [Conv.] | Media |
| H-C9 | **Preguntas sin respuesta antes del mensaje de cierre.** | conv-0005 (pregunta por el domicilio a las 09:59; a las 11:23 llega «Gracias por su compra» sin respuesta). conv-0003 y conv-0010 (el cliente escribe «?» tras 13-28 min de espera) | [Conv.] | Media |
| H-C10 | **Clientes recurrentes sin trato diferenciado.** Hay pedidos casi idénticos día tras día; cada vez reciben la bienvenida genérica, la derivación y la presentación del asesor. | conv-0012 (7 pedidos entre el 22 y el 30 de oct.), conv-0013, conv-0017 (recogida), conv-0018 | [Conv.] | Media (oportunidad) |
| H-C11 | **Instagram sin respuesta.** Un contacto envía 8 adjuntos en un mes y ninguno tiene respuesta. | conv-0015 | [Conv.]. [Hipótesis]: menciones en historias | Baja-media |
| H-C12 | **Reclamo de calidad sin cierre en el chat** (arroz con gorgojo): se pide la factura y se informa a calidad, pero no consta el resultado. | conv-0016 (16 oct) | [Conv.] | Media |
| H-C13 | **Presentación duplicada e incoherente.** La plantilla «Gracias por escribirnos… Soy …» se repite en una misma conversación, y se usan dos nombres comerciales: «Mi Futuro» y «Mi Futuro y Don Campo». | conv-0008, conv-0016, conv-0007 | [Conv.] | Baja |
| H-C14 | **Positivo**: la consulta de vacantes se resuelve bien con el bot; los pedidos de clientes habituales se cierran con «PAGO CONFIRMADO» en 1-2 h; los asesores envían fotos de los productos. | conv-0001, conv-0018, conv-0002 | [Conv.] | — |

## 4. Métricas de la muestra (n = 20; solo descriptivas)
| Métrica | pedido (n = 8) | asesor (n = 5) | azar (n = 7) | Total |
|---|---|---|---|---|
| Resueltas solo por el bot | 0 | 0 | 1 (vacante) | 1 (5 %) |
| Respuesta del bot fuera de contexto | 2 (conv-0006, conv-0013) | 1 (conv-0008) | 0 | 3 (15 %) |
| Respuesta del bot solo repetida | 1 (conv-0012) | 1 (conv-0016) | 1 (conv-0011) | 3 (15 %) |
| Venta perdida con evidencia explícita | 0 | 1 (conv-0008) | 0 | 1 (5 %) |
| Posible oportunidad de venta perdida | 0 | 1 (conv-0010) | 2 (conv-0011, conv-0019) | 3 (15 %) |
| Confusión sobre el domicilio | 1 (conv-0003) | 1 (conv-0020) | 1 (conv-0005) | 3 (15 %) |
| Fricción de pago | 2 (conv-0003, conv-0007) | 2 (conv-0016, conv-0020) | 0 | 4 (20 %) |
| Estado de oportunidad | pedido_solicitado 6, interes 2 | pedido_solicitado 4, interes 1 | pedido_solicitado 3, interes 2, sin_actividad 2 (vacante e Instagram) | pedido_solicitado 13, interes 5, sin_actividad 2 |

«PAGO CONFIRMADO» es la palabra del asesor, **no** una compra verificada en el sistema de ventas: ninguna conversación se clasifica como `compra_verificada` (`docs/modelo-comercial.md`).

## 5. Propuestas (preparadas, **no aplicadas**)
Todas funcionan con LucidBot y con las funciones ya existentes, sin productos nuevos. Cada una necesita autorización y prueba antes de aplicarse. Se integran como casos adicionales del borrador `propuestas/2026-10-30-agente-ventas-supermercado.md`.

| # | Propuesta | Resuelve | Requisito previo |
|---|---|---|---|
| P-1 | **Una sola fuente de horarios** (LinkSedes por sede, con lun-sáb y domingos/festivos) y respuesta separada para «horario de la sede» y «hora límite de domicilio por chat». Comprobar que la condición de fuera de horario distingue el domingo y quitar o corregir la fuente que dijo 7:00 p. m. | H-C1, H-C1b | Localizar el flujo o variable que generó esa respuesta (lectura del flujo «Inicial» o de los protegidos) y confirmar los horarios de la Tabla A |
| P-2 | **Fuera de horario, recoger el pedido en lugar de «vuelve a escribirnos»**: pedir la lista, la dirección y el medio de pago, etiquetar «pendiente-apertura» y que el primer turno atienda esa cola a las 6:00 | H-C3 | Decisión del negocio sobre si se aceptan pedidos fuera de horario (Tabla A) |
| P-3 | **Eliminar las respuestas genéricas en bucle**: si el mensaje ya trae un pedido o pide un asesor, no responder «Cuéntanos qué necesitas»; dar «¡Con gusto!» como máximo una vez; no repetir la bienvenida en una conversación activa (por ejemplo, en las 12 h siguientes) | H-C4 | Identificar las palabras clave o reglas que disparan esas respuestas (H5 técnico) |
| P-4 | **Mensaje de confirmación con total, domicilio y datos de pago** en un solo texto (respuesta guardada para los asesores o paso de flujo) | H-C5, H-C6, H-C9 | Tarifa de domicilio y cuentas oficiales (Tabla A y B; variable de cuentas sin verificar) |
| P-5 | **Traspaso de turno**: al cerrar el turno, etiquetar o asignar las conversaciones con pedido abierto, y revisar «Sin responder» al empezar | H-C2, H-C9 | Horario de los grupos humanos (Tabla B) |
| P-6 | **Cierre en las consultas de precio**: una respuesta guardada del tipo «¿Te lo enviamos? Domicilio $X, llega en …» | H-C7, H-C8 | Tarifa y tiempos de entrega (Tabla A) |
| P-7 | **Recurrentes**: detectar al cliente habitual (etiqueta o campo con el último pedido) y responder «¿Repetimos tu pedido de siempre?». Solo como respuesta a un mensaje del cliente, sin campañas | H-C10 | Permisos de contacto (U10) si algún día se quiere hacer de forma proactiva |
| P-8 | **Instagram**: revisar si los adjuntos son menciones y definir qué respuesta dar | H-C11 | Ver el tipo de adjunto en el panel |
| P-9 | **Unificar la presentación** del asesor y el nombre comercial, y no repetirla en una misma conversación | H-C13 | Decisión del negocio sobre el nombre |

**Casos de prueba nuevos** para la propuesta (texto, no ejecutados):
- pedido explícito sin saludo;
- «Un asesor»;
- «¿Ya salió el pedido?» después de «Gracias por su compra»;
- pedido a las 15:56 de un domingo (fuera del horario de domingo);
- pedido a las 21:41;
- «¿Me regalas la llave?»;
- «¿El domicilio va incluido?»;
- cliente recurrente con el mismo pedido.

## 6. Pendiente
- **Completar la muestra a 30**, con unas 2 de pedido, 5 de asesor y 3 de azar. Bloqueado desde el 2026-10-31: la regla de permisos deniega editar el archivo de la muestra. Para seguir hace falta que Henry ajuste el permiso o decida otra ubicación autorizada. Las 2 conversaciones leídas el 2026-10-31 no se guardaron. Para incorporarlas habría que volver a leerlas (ver el procedimiento de §1.1). Tarea T-20261031-03, bloqueada por la decisión H26.
  - *Actualización 2026-10-31 (no evaluada)*: **H26 resuelta por Henry, opción A**. Autoriza leer y editar solo este archivo de muestra, acepta el riesgo residual de la minimización, exige mantenerla fuera de Git y de la nube y no borrar las 20 existentes. No se vuelve a pedir. T-20261031-03 queda **bloqueada técnicamente**: la herramienta de lectura devuelve «File is in a directory that is denied by your permission settings», por la regla `Read(privado/**)` de `.claude/settings.json`. Una regla de denegación prevalece sobre cualquier permiso y también bloquea la edición. El agente no modifica esa configuración ni cambia de herramienta. El cambio mínimo lo hace Henry (ver `tareas/registro.md`, P75). No se leyó ninguna conversación nueva.
- **Propuestas P-1 a P-3 concretas**: `propuestas/2026-10-31-p1-p3-horarios-fuera-horario-respuestas.md` (T-20261031-04, aprobada en la 2.ª evaluación; no aplicada).
- **Pruebas sintéticas de P-1, P-2 y P-3**: `propuestas/2026-10-31-pruebas-p1-p3.json` (no ejecutadas).
- ~~Henry: ejecutar la validación automática del archivo completo~~. La hizo el agente el 2026-10-31 (§0.1).
- **Conservación**: al terminar la auditoría se propondrá eliminar la muestra; decide Henry.
