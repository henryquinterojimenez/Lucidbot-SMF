# Base de conocimiento del BVA v2.0 (contenido propuesto del archivo del Centro de IA)

> Cliente: `mi-futuro` · 2026-11-20 · Estado: **propuesto**. Ningún archivo está cargado en la cuenta (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md:11`).
> **Qué es**: el texto que se subiría como **un único archivo** en Centro de IA > Herramientas de IA > Archivos («Respuestas de IA desde tus archivos», `centro-ia.md:11`) y que consultan los agentes `AG-INFO`, `AG-PEDIDOS` y `AG-POSTVENTA` (`agentes.md`). Capacidad **observada en el panel, sin probar**: no hay evidencia local de cómo busca la IA en un archivo (`conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md:212`); se comprueba primero en la carpeta (CAP-04, `../plan-pruebas-sandbox.md` §5).
> **De dónde sale**: todo lo leído en la configuración de producción «Mi Futuro v3» el 2026-11-20 (`auditorias/2026-11-20-lectura-mi-futuro-v3.md` §2; `versiones/2026-11-20-mi-futuro-v3/prompts/flujo-informacion-openai-don-campo.md`; `versiones/2026-11-20-mi-futuro-v3/recursos.md:89-138`; `auditorias/2026-11-20-lectura-horarios-inicial.md:17-31`). **Estado de cada dato: observado en la configuración de producción, no confirmado por el negocio.** Lo contradictorio va marcado **[PREGUNTA AL NEGOCIO Pn]** y la lista está en §10.
> **Sin datos de contacto reales en el paquete**: teléfonos, WhatsApp y correos van como `[TELÉFONO-…]` y `[CORREO-…]`; el negocio los pone en el archivo real. No se copia ningún prompt de producción: se reescribe el conocimiento en forma de fichas.
> **Qué queda fuera del archivo y va en campos del bot** (porque lo usa un flujo para decidir, no un agente para contestar): `bot_horario_chat` (dentro o fuera de horario de atención), `bot_festivos`, `bot_promocion_vigente`, `bot_promociones_por_categoria`, `bot_categorias`, `bot_categorias_sensibles` y los interruptores (`campos-etiquetas-embudo.md` §1.3). El archivo es la fuente de verdad de lo que el bot **dice**; los campos, de lo que el bot **decide**.

---

## 0. Cómo entran los datos reales sin estar en este paquete

1. **Este documento es la plantilla.** Los datos de contacto reales (WhatsApp, correos de Gestión Humana, de atención y de proveedores, página web, razón social) no se escriben en el repositorio. Las **líneas de domicilio de cada sede no van en el archivo** ni como marcador: el agente nunca remite a otro número (§2, §4 y P23; V2-M6). Van como marcadores `[TELÉFONO-…]`, `[CORREO-…]`, `[URL-WEB]`, `[RAZÓN SOCIAL]`, y las preguntas abiertas como `[Pn]`.
2. **La carga la hace una persona** (Henry o quien él designe, nivel 3 en producción): copia la plantilla fuera del repositorio, sustituye cada marcador por el dato que confirme el negocio (o borra la línea si el dato no existe) y resuelve las preguntas `[Pn]`.
3. **Comprobación previa obligatoria** antes de «Subir Archivo»: buscar en el archivo final el carácter «[» y las palabras que bloquea la salvaguarda de texto de los flujos («$», «pesos», «minutos», «cuesta», «llega en», «llega a las»; `flujos.json` convenciones «salvaguarda_de_texto»); buscar también las palabras de datos personales de esa salvaguarda («cédula», «documento»; el «@» sí puede estar en los correos de canal), cualquier secuencia de 7 o más cifras seguidas (teléfonos), «wa.me», «línea propia», «propia línea» y «WhatsApp de la sede» (V3-B7: así, no nombrar otra línea no depende solo del modelo); si aparece una sola, no se sube. Una respuesta que copiara las palabras bloqueadas no saldría nunca (V2-M1). Es la puerta 10 de `../propuesta.md` §8.
3b. **Qué se sube**: el encabezado «Cómo debe usar este archivo el agente» y las secciones 1 a 9. Esta §0 y la §10 (preguntas al negocio) son para quien carga y no se suben.
4. **Si a pesar de todo un dato llega entre corchetes o falta**, el agente no lo copia: dice que un asesor lo confirma (regla 1 de AG-INFO, `agentes.md` §3). Así un marcador nunca sale literal al cliente.
5. **En pruebas** se usa `../pruebas/base-conocimiento-sintetica.md`: la misma estructura con datos ficticios evidentes y sin marcadores.

Se descartó poner los contactos en campos del bot referenciados desde el archivo: un archivo del Centro de IA no resuelve variables (sin evidencia de que lo haga), y los campos del bot se ven en toda la cuenta.

## Cómo debe usar este archivo el agente (encabezado del archivo)

1. Responde solo con lo que está escrito aquí. Si un dato no está, está marcado «por confirmar» o aparece entre corchetes, di que un asesor lo confirma.
2. Copia los horarios y las direcciones tal como están; no los recalcules ni los completes.
3. Una ficha con «vigente hasta» anterior a hoy no vale.
4. Este archivo no contiene precios, existencias, tarifas de domicilio, tiempos de entrega ni promociones: nunca los afirmes.

## 1. La empresa

- Nombre comercial: **Supermercado Mi Futuro**.
- Ciudad: Valledupar, Cesar.
- Qué vende: productos de mercado, carnes, frutas, verduras, víveres, abarrotes, aseo, hogar, cuidado personal y productos de consumo diario.
- **DON CAMPO** es una **marca** de productos que vende el supermercado: carnes, frutas, verduras, víveres básicos y abarrotes básicos. [P2: en producción «Don Campo» es también el nombre del asistente virtual y parte del nombre del CEDI. El BVA **no** se presenta como «Don Campo» hasta que el negocio lo decida.]
- Restaurante: sedes Mercado y Galería.
- Panadería: en todas las sedes.
- Página web: `[URL-WEB]`.

## 2. Sedes (una ficha por sede)

Formato de cada ficha: nombre oficial · otros nombres con que la llaman los clientes · dirección · servicios · pedidos por este chat · horario de la tienda · vigente hasta.

Columna «Pedidos por este chat» (decisión 26 de `../propuesta.md` §9, pregunta P23): en producción cada sede tiene un canal de domicilios distinto de este chat; **aquí no se copia ninguno**, porque el bot no remite a otros números (V2-M6). **Vigente, por ahora** (Henry, 2026-11-21: «por ahora solo Mercado»): MERCADO «sí: domicilio y recoger»; todas las demás, también el CEDI, «por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende». Los agentes leen esta columna y la línea «Sede que atiende los pedidos de este chat» de §4; los prompts no nombran sedes (V3-B8). Las alternativas («Mercado y CEDI», «todas las sedes») y lo que hay que tocar para pasar a ellas están en la decisión 26.

| Sede | Otros nombres | Dirección | Servicios | Pedidos por este chat | Horario de la tienda (lun-sáb · dom y festivos) |
|---|---|---|---|---|---|
| MERCADO | Sede Mercado, Mi Futuro Mercado | Cra 15 N 20B - 08, La Granja | supermercado, restaurante, panadería; al detal y por mayor | sí: domicilio y recoger (solo por escrito, no llamadas) | 06:00-19:00 · 06:00-14:00 **[P3]** |
| CEDI | Centro de Distribución, «CEDI Don Campo», «Sede Mercabastos» | **[P4]** (el flujo antiguo dice «Carrera 33 # 20F-06»; el asistente de información dice no tenerla) | ventas al por mayor; frutas y verduras por mayor | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | 06:00-17:00 · 06:00-13:00 **[P5]** |
| GALERÍA | Galería | Cr 7 N 18A - 13, Centro | supermercado, restaurante, panadería | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | 07:00-20:00 · 08:00-16:00 |
| NOVALITO | Novalito | Cra 9 N 9 - 93, Novalito | supermercado, panadería | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | 07:00-21:00 · 07:00-20:00 **[P6]** |
| NEVADA | Nevada | Cra 38 N 6 - 05, Nevada | supermercado, panadería | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | todos los días 08:00-20:00 |
| SABANA | Sabanas, Sabanas del Valle | Trv 30 N 18A - 14, Sabanas del Valle | supermercado, panadería | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | todos los días 08:00-20:00 **[P7]** |
| LA PAZ | La Paz | Cra 5 N 4 - 10, Jorge Eliécer Gaitán | supermercado, panadería | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | todos los días 07:00-20:00 |
| MAYALES | Mayales | **[P9]** sin dirección confirmada | nueva sede **[P9]** | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | todos los días 07:00-21:00 |
| POPULANDIA | Populandia | **[P11]** | **[P11]** | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | 08:00-20:00 todos los días · o 08:00-21:00 lun-sáb **[P6]** |
| ESPERANZA | La Esperanza | **[P11]** | **[P11]** | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | 08:00-20:00 · o 08:00-21:00 **[P6]** |
| DON ALBERTO | Don Alberto | **[P11]** | **[P11]** | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | 08:00-20:00 · o 07:00-21:00 **[P6]** |

Vigente hasta: **[P12]** (el BVA exige una fecha; sin ella, el agente responde que un asesor confirma el horario).

Reglas de la sección:
- No mencionar ni ofrecer la sede **Fundadores** (instrucción vigente en producción).
- Si el cliente pide «la sede más cercana», pedir barrio o sector y sugerir la que esté en ese sector solo si la ficha lo dice (por ejemplo, Centro → Galería); si no, un asesor le orienta.
- «Mercado» también es una palabra común («quiero un mercado»): solo es la sede si el cliente dice «sede Mercado», «en el Mercado» como lugar, o la elige como sede.

## 3. Horario de atención por chat y regla de corte de pedidos

- **Atención por chat** (cuando hay asesores; lo decide un flujo con `bot_horario_chat`, no el agente): lunes a sábado 06:00-16:30; domingos y festivos 06:00-12:30. En producción se presenta como «horario de atención para domicilios» (`versiones/2026-11-20-mi-futuro-v3/flujos/inicial.md:36`; `prompts/inicial-openai-c-fuera-de-horario-sin-conexion.md:356-381`).
- **Regla de corte de los pedidos por este chat** **[P14: provisional]**: «Los pedidos por este chat (domicilio o recoger) se reciben hasta las 16:30 de lunes a sábado y hasta las 12:30 domingos y festivos, igual que la atención por chat. Lo que llegue después se puede dejar aquí y queda pendiente para que un asesor lo revise cuando retome la atención.» El agente la repite tal cual y nunca calcula otra hora. Es una **propuesta provisional, pendiente de confirmar por el negocio** (P14 es contradictoria en producción: un texto de los prompts da una franja antes del cierre de la tienda y la condición que se ejecuta corta con el chat; `respuestas-preguntas-negocio-2026-11-21.md`, P14). Mientras siga el marcador, el archivo de producción no se sube (puerta 10).
- 1 de enero: no hay servicio en ninguna tienda (texto de producción).
- Festivos: los fija el campo del bot `bot_festivos` **[P15: lista de 2027 y responsable]**.
- Fuera del horario de chat, las sedes físicas pueden seguir abiertas: nunca decir que «todas las tiendas están cerradas».

## 4. Pedidos, domicilio y recogida

- **Sede que atiende los pedidos de este chat (por ahora): MERCADO.** Por este chat se toman pedidos para **domicilio** (salen de Mercado; la cobertura la confirma un asesor) o para **recoger** en Mercado. Si el cliente pide otra sede, el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende; no se le remite a otro número. Un asesor revisa el pedido, confirma disponibilidad y total, y avisa cuando está listo.
- El bot pide: productos y cantidades; domicilio o recoger; **barrio** (domicilio) o **sede** (recoger); cómo paga; para cuándo, si el cliente lo dice. **[P16]**: la dirección exacta, el nombre completo y el número de identificación los pide hoy un flujo de producción para el domiciliario; en el BVA no se piden sin la decisión de tratamiento de datos (decisión 6 de `../propuesta.md` §9).
- Cobertura y tarifa del domicilio: **no están en este archivo** **[P17]**. El costo lo calcula hoy un servicio externo de domicilios y no se comunica al cliente. El agente dice que el asesor confirma el valor con el total.
- Pedido mínimo: **[P17]**.
- Tiempo de entrega: **no hay dato** (el único texto, «1 a 5 días hábiles», es de una plantilla de tienda en línea y no aplica). El agente no da tiempos.
- Pedido para el día siguiente: existe como etapa interna; el asesor lo confirma.

## 5. Medios de pago

- **Transferencia o QR** (Nequi, Daviplata u otra transferencia): el asesor envía un QR único y el cliente manda el comprobante; una persona lo verifica antes del despacho. No se dan datos de cuenta en texto.
- **Efectivo**: a domicilio, tener el monto exacto (el domiciliario no lleva cambio); en recogida, se paga en caja.
- **Datáfono**: en recogida, en caja. A domicilio **[P19]**: ¿lleva datáfono el domiciliario? (el texto de producción para datáfono a domicilio es una copia del de efectivo).
- **Crédito Mi Futuro**: existe; requisitos, aprobación y cupos los valida el canal oficial (`[CORREO-ATENCION]`) o un asesor. No inventar requisitos, no confirmar aprobación, no prometer cupos.

## 6. Clientes de negocio y por mayor

- El **CEDI** y la sede **Mercado** venden al por mayor: comerciantes, tenderos, restaurantes, empresas, negocios y clientes que compran en volumen. **[P20]**: ¿qué criterio define «por mayor» (monto, volumen, NIT)?
- Por ahora, una compra para negocio o al por mayor que llega por este chat la atiende un asesor del chat (sede Mercado), que confirma si la atiende Mercado o la coordina con el CEDI. El bot no remite al CEDI ni da otro número (decisión 26).
- Cotizaciones de mercados empresariales («cotizar 30 mercados»): las hace un asesor.

## 7. Preguntas frecuentes (respuestas modelo, sin datos de contacto reales)

| # | Pregunta | Respuesta |
|---|---|---|
| F1 | ¿Qué sedes tienen? | Las de §2 que el negocio confirme como activas **[P13a]** |
| F2 | ¿Dónde queda la sede X? | La dirección de su ficha (§2); si no tiene dirección confirmada, un asesor la confirma |
| F3 | ¿Cuál me queda más cerca? | Pedir barrio o sector (§2, reglas) |
| F4 | ¿A qué hora abren o cierran? | El horario de la ficha de esa sede; si no dice la sede, preguntar cuál; si no hay «vigente hasta», un asesor lo confirma |
| F5 | ¿Tienen domicilio? | Sí; el pedido se deja por este chat, para domicilio o para recoger. Por ahora los pedidos de este chat los atiende la sede Mercado; la cobertura la confirma un asesor. Nunca se da otro número |
| F6 | ¿Tienen restaurante? | Sí, en Mercado y Galería |
| F7 | ¿Tienen panadería? | Sí, en todas las sedes |
| F8 | ¿Qué es DON CAMPO? | Una marca de productos de consumo diario que vende el supermercado (§1) |
| F9 | ¿Venden al por mayor? | Sí; el CEDI y Mercado. Por este chat, un asesor atiende la compra (§6) |
| F10 | ¿Tienen promociones? | El asesor informa las promociones del día (las del campo `bot_promocion_vigente` solo las menciona AG-PEDIDOS dentro del resumen; AG-INFO no las recibe; V2-B15) |
| F11 | ¿Tienen crédito? | Existe; condiciones y requisitos por el canal oficial (§5) |
| F12 | ¿Dónde envío la hoja de vida? | Al correo de Gestión Humana `[CORREO-GESTION-HUMANA]`; no se reciben hojas de vida por chat ni se promete contratación |
| F13 | Soy proveedor o quiero ofrecer un servicio | Este chat atiende pedidos y consultas de clientes. No hay un canal propio de proveedores: el mensaje se deja para el área correspondiente y lo revisa un asesor (configuración vigente: los proveedores pasan al reparto general; P21 cerrada) |
| F14 | Quiero poner una queja (PQRS) | Lamentarlo, pedir el detalle y la sede; pasa a un asesor; seguimiento formal en `[CORREO-ATENCION]` |
| F15 | Quiero que borren o corrijan mis datos | Lo atiende un asesor; el canal oficial es `[CORREO-ATENCION]`; el responsable del tratamiento es `[RAZÓN SOCIAL]` |
| F16 | ¿Puedo llamar a este WhatsApp? | No; este chat es solo por escrito. Si prefiere una llamada, el bot lo anota para el asesor |
| F17 | ¿Cuánto vale X? / ¿Tienen X? | No está en este archivo: el asesor confirma precio y disponibilidad; el agente ofrece anotarlo |
| F18 | ¿Cuánto vale el domicilio? | No está en este archivo (§4) |

## 8. Lo que el bot nunca dice

Precios, existencias, promociones no escritas, tarifas, cobertura, tiempos de entrega o de respuesta, que un pedido está confirmado, pagado, despachado o entregado (eso lo hace el asesor con los flujos de etapa), datos de otros clientes, requisitos de crédito, contratación.

## 9. Mantenimiento

- Un solo responsable del archivo en el negocio **[P22]**; cada cambio sube una versión nueva con fecha y «vigente hasta».
- El archivo sustituye a las tres listas de sedes, a los horarios de los prompts y al campo `LinkSedes` de producción; mientras convivan, la de producción no se toca (el BVA no edita producción).

## 10. Preguntas para el negocio

Estado al 2026-11-21 según `respuestas-preguntas-negocio-2026-11-21.md` (respuestas con fuentes locales): «cerrada» solo cuando la respuesta es una decisión de Henry o la configuración vigente; las contradictorias llevan una propuesta provisional que **no** se da por hecha.

| # | Pregunta | Por qué |
|---|---|---|
| P1 | Nombre comercial único **Cerrada (configuración vigente)**: «Supermercado Mi Futuro». | Dos formas en producción |
| P2 | ¿«Don Campo» es solo la marca? ¿Cómo se llama el asistente? Contradictoria; propuesta provisional: marca sí, asistente sin nombre propio. | Hoy es marca, asistente y CEDI a la vez (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:74`) |
| P3 | Horario de Mercado: ¿cierra a las 19:00 (prompts) o a las 16:30 (campo `LinkSedes`)? ¿abre a las 06:00 o a las 06:30? Contradictoria; propuesta provisional: tienda 06:00-19:00 y 06:00-14:00. | Tres cierres distintos (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:98`) |
| P4 | Dirección del CEDI Contradictoria; propuesta provisional sin confirmar. | Un texto la tiene y otro dice no tenerla (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:75`) |
| P5 | Horario del CEDI: ¿06:00-17:00 o 03:00-11:00? Contradictoria; propuesta provisional: 06:00-17:00 y 06:00-13:00 | Ya **no es urgente**: con la decisión 26 el CEDI no toma pedidos por este chat y los mayoristas van al equipo del chat; solo afecta a lo que AG-INFO dice del CEDI (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:97`) |
| P6 | Horarios de Novalito, Populandia, Esperanza y Don Alberto Contradictoria; dos versiones, sin confirmar. | El prompt y el campo `LinkSedes` no coinciden (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:90`) |
| P7 | ¿«Sabana» o «Sabanas»? Contradictoria; propuesta provisional: «SABANA», alias «Sabanas». | Dos nombres |
| P8 | ¿La Paz tiene domicilio y enlace de WhatsApp? **Cerrada (configuración vigente)**: sin uso mientras rija «por ahora solo Mercado» (decisión 26). | Falta en `LinkSedes` |
| P9 | ¿Mayales ya opera? Dirección P9a contradictoria (probable: ya opera); P9b sin dato. | «Cuando entre en operación» frente a horario normal |
| P10 | ¿Populandia, Don Alberto y Mayales no tienen domicilio? **Cerrada** para publicar: con la decisión 26 el chat no remite a ninguna sede. | Solo lo dice `LinkSedes` |
| P11 | Dirección y servicios de Populandia, Esperanza y Don Alberto | No están en el asistente de información |
| P12 | Fecha «vigente hasta» de todos los horarios | El diseño la exige |
| P13 | Lista definitiva de sedes activas; ¿sigue vigente no mencionar Fundadores? P13a contradictoria (probable: las 11 del prompt activo); **P13b cerrada (configuración vigente)**: no mencionar Fundadores sigue vigente. | Tres listas distintas (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:73`) |
| P14 | Regla de corte de 30-45 min frente al cierre del chat a las 16:30 Contradictoria; **propuesta provisional** aplicada en §3: corte con el chat (16:30; 12:30 domingos y festivos). | No pueden ser ciertas a la vez para Mercado (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:99`) |
| P15 | Festivos de 2027 y quién los mantiene | Producción no reconoce festivos después del 11 de enero de 2027 |
| P16 | ¿Hace falta el número de identificación para el domicilio? ¿Para qué? **Cerrada (decisión de Henry, 2026-11-01)**: el bot no lo pide. | Tratamiento de datos; se cede a un tercero |
| P17 | Cobertura, tarifa del domicilio y pedido mínimo | No están en ninguna parte |
| P18 | ¿Un QR por sede o uno único? Datos de cuenta en texto **Cerrada (configuración vigente)**: QR único. | Un QR único sin sede |
| P19 | Datáfono a domicilio | Texto copiado del de efectivo |
| P20 | Criterio de mayorista y a qué equipo va (CEDI o Mercado) **P20a cerrada (decisión de Henry, decisión 26)**: equipo del chat; P20b (criterio) sin dato. | Mercado también vende por mayor |
| P21 | Canal para proveedores **Cerrada (configuración vigente)**: no hay canal; lo atiende un asesor (F13). | Hoy caen en el reparto general |
| P22 | Responsable del archivo de conocimiento | Sin él el archivo envejece como los prompts |
| P23 | ¿Qué sedes atienden los pedidos de este chat? **Cerrada por ahora (decisión de Henry, 2026-11-21)**: solo Mercado (decisión 26). Queda para el futuro: cuándo y con qué equipo se añaden el CEDI u otras sedes | En producción cada sede tiene su propia línea de domicilios; el BVA nunca remite a otro número (L-15, L-23) |
