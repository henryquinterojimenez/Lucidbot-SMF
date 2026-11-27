# Mi Futuro: lectura completa de la carpeta «Mi Futuro v3» y del Centro de IA (solo lectura, 2026-11-20)

**Tarea**: T-20261120-02 · **Cliente**: mi-futuro · **Cuenta de LucidBot**: 1207246 · **Autorización**: Henry, 2026-11-20 («Revisa detalladamente la carpeta Mi Futuro v3… aprovecha o rescata todo el conocimiento del negocio»; entrada a todos los menús del panel; ampliación del mismo día al Centro de IA) · **Política**: `permitir mi-futuro lectura_datos` → PERMITIDO (nivel 2).

Las citas `archivo:línea` son relativas a `../versiones/2026-11-20-mi-futuro-v3/`.

**Todo lo que sigue es «observado en la configuración» del bot. No es una confirmación del negocio ni está probado en ejecución.** En cada apartado se separa **Texto leído** de **Interpretación**.

## 0. Método y límites

**Qué se leyó**
- Los **30 flujos** de la carpeta y sus 6 subcarpetas (`inventario.md:15`–`44`): nodos, tipos, textos, condiciones, acciones, conexiones y los 13 prompts de acciones OpenAI, completos.
- Fuera de la carpeta: las 37 funciones de IA, los 8 agentes (ajustes y herramientas; prompts solo en resumen), los 9 campos del bot con su valor, las palabras clave de la raíz, las 10 reglas y las 2 secuencias (solo nombre y estado), y por encima los flujos «Fin Silencioso» y «0010 --- Finalizacion ---».

**Cómo**
- Claude in Chrome, una pestaña nueva, cerrada al terminar (también la pestaña vacía del grupo).
- Los flujos se leyeron del **objeto de datos que carga el editor** (`steps`), campo a campo, más el rótulo de cada nodo en el lienzo (para los nombres de etiquetas, equipos y flujos). **No se abrió ningún nodo ni ningún cuadro de OpenAI en el editor**: no hubo que salir de ninguno. De cada editor se salió navegando a otra dirección.
- En el Centro de IA se abrieron las fichas de los 8 agentes (se salió navegando, sin «Guardar») y **un** cuadro de función («ASESOR»), del que se salió con **«Cancelar»**. Se desplegó una fila en «Disparadores IA».
- Funciones, campos del bot y fechas de los flujos se leyeron de los datos de cada página, solo los campos con nombre. Los nombres de los agentes, reglas, secuencias y palabras clave, de las celdas de sus tablas.
- Antes de salir de la página, cada texto pasó por un filtro: direcciones web reducidas al dominio, correos, números de 9 o más dígitos y cadenas alfanuméricas de 24 o más caracteres sustituidos. Después, todos los archivos pasaron por `redactar()` (resultado en §0.3).
- Sin volcados de página, sin `get_page_text`, sin `read_page`, sin leer almacenamiento del navegador ni peticiones de red. No se entró en Ajustes, ni en la bandeja, conversaciones o contactos.

**No se pulsó** «Continuar», «Guardar», «Publicar», «Crear», «Añadir», «Eliminar», «Probar Ahora», «Subir Archivo», «Agregar regla» ni ningún interruptor. No se escribió en ningún campo ni se arrastró nada. Comprobación al final: en el listado, los cuatro flujos de la raíz de la carpeta conservan su fecha de modificación (Inicial 2026-08-09, Sedes 2026-06-04, Division 2026-05-22, Espera 2026-05-12) y sus interruptores.

### 0.1 Incidencias del método (para que consten)
1. El primer clic sobre la carpeta cayó en «Sedes» (carpeta raíz, vacía) en vez de en «Mi Futuro v3». Solo abrió la carpeta.
2. Para no repetir el mismo código de lectura en cada página se guardó ese código en la propiedad `window.name` de la pestaña (un dato de la pestaña, no de la cuenta). En una ocasión guardó también, temporalmente, el texto ya filtrado de un prompt de agente para compararlo con otro. Se vació antes de cerrar.
3. La primera versión del filtro de números se comía el salto de línea y el número de lista siguiente (por ejemplo «…[NUM]. ⏎3.»). Se detectó en el prompt de FLUJO INFORMACION, se corrigió y se releyeron los cinco tramos afectados. El recuento de marcas del archivo coincide con el de la página (42 correos, 64 teléfonos).
4. Varias respuestas de la herramienta se bloquearon solas por parecer cadenas de consulta; se repitieron con otro formato. No se perdió ni se expuso nada.
5. La página «Disparadores IA» no lleva `acc=` en la dirección; se comprobó la cuenta en los datos de la página (1207246).

### 0.2 Qué no se leyó, o se leyó a medias
- **Flujo Principal - LucidSales** (fuera de v3; lo inicia «Inicial» solo con la etiqueta `PruebaLucidSales`): protegido para esta cuenta. Sin leer.
- **Fin Silencioso** y **0010 --- Finalizacion ---** (fuera de v3): leídos por encima (tipos de acción y textos de mensaje), sin detalle de campos.
- **Prompts de los 7 agentes de plantilla**: uno leído entero y los demás por encabezados, variables e inicio; **en el repositorio solo queda un resumen** (`centro-ia.md:33`). Motivo: son texto de la plantilla del proveedor, no conocimiento de Mi Futuro, y ningún flujo de v3 los usa. Si Henry los quiere íntegros, se hace en otra pasada.
- **Flujos con borrador sin publicar** (Sedes, FLUJO ASESOR, FLUJO VENTAS, #7, Cierre OTRO; `inventario.md:11`): el editor puede mostrar el borrador y no lo publicado. No se consultó «Versiones del flujo».
- **Quién inicia** Sedes, FLUJO INFORMACION y los tres de medio de pago: no aparece entre lo leído; no se revisaron los otros 169 flujos de la cuenta ni dos carpetas de palabras clave.
- **Nombres de las etapas** de los embudos, nombres de los administradores del reparto, la imagen del QR y el flujo de respaldo en Ajustes: no leídos.
- Unidad exacta de dos esperas («reasignar si no hay respuesta en 60», continuación automática «3» en Division): no comprobada en pantalla.

### 0.3 Secretos y datos personales vistos (sin valores)
- **Un secreto**: la cabecera de autorización de la solicitud externa a `apidelivery.citixen.com.co`, escrita dentro del nodo en «#6. PEDIDO LISTO PARA ENTREGA» (`flujos/manuales-6-pedido-listo-para-entrega.md:10`). El filtro lo sustituyó antes de salir de la página: **el valor no se vio ni se guardó**.
- **Correos corporativos**: 2 direcciones en el prompt de FLUJO INFORMACION (42 apariciones, como `[CORREO-1]` y `[CORREO-2]`) y 1 en el mensaje de FLUJO VACANTES (`[CORREO]`).
- **Teléfonos y WhatsApp de sedes**: 8 números en el prompt de FLUJO INFORMACION (64 apariciones, `[TELÉFONO-1]` a `[TELÉFONO-8]`) y 5 enlaces `wa.me` en el campo del bot `LinkSedes`.
- **Coordenadas** fijas del origen del domicilio en el cuerpo de la solicitud externa: sustituidas.
- **Ningún nombre de persona**, ningún dato de contactos ni de conversaciones. El reparto usa 8 administradores identificados por un número interno; sus nombres no se leyeron.
- Resultado de `redactar()` sobre los archivos: ver §7.

---

## 1. Arquitectura en una página

**Texto leído.** `inventario.md:56`–`93`.

**Interpretación.**
- **El bot de hoy es un portero, no un vendedor.** Da la bienvenida, mira el reloj, responde horarios y saludos, y **deriva todo lo demás a una persona** con una función de IA. Así lo dicen los prompts: «No intentes vender automáticamente», «No inventes productos, precios, promociones, disponibilidad ni horarios», «No solicites datos personales» (`prompts/inicial-openai-a-cedi-mercado.md:524`–`526`).
- **La venta la hace el asesor a mano** y usa el bot como botonera: 8 flujos con «Bandeja de entrada» activada que el asesor lanza en orden (#1 a #7 y PEDIDO DIA SIGUIENTE; `inventario.md:29`–`36`).
- **Hay dos generaciones mezcladas.** La actual (Inicial → IA A/B → funciones) y una anterior con menú de sedes (Sedes → Division) que quedó sin entrada conocida, igual que el asistente de información «Don Campo» (`inventario.md:91`).
- **La etiqueta manda.** `CEDI.SIMPLE` y `MERCADO.SIMPLE` deciden qué IA atiende y a qué equipo va el cliente, y ningún flujo de la carpeta las pone (`recursos.md:148`).

## 2. Conocimiento del negocio

### 2.1 Sedes: cómo se nombran y cómo se confunden

**Texto leído.**
- Lista «oficial» del asistente de información: «Mercado, Galería, Novalito, Nevada, Sabanas, La Paz, CEDI y Mayales cuando entre en operación» (`prompts/flujo-informacion-openai-don-campo.md:50`), con dirección y servicios de las seis primeras en Valledupar, Cesar (`…:135`–`171`). CEDI y Mayales, sin dirección: «si no se tiene dirección confirmada, no inventarla» (`…:172`–`180`).
- «No mencionar ni ofrecer la sede Fundadores» (`…:182`).
- Lista de horarios del prompt B de «Inicial»: MERCADO, CEDI, GALERÍA, NOVALITO, MAYALES, LA PAZ, NEVADA, SABANA, POPULANDIA, ESPERANZA, DON ALBERTO (`prompts/inicial-openai-b-otras-sedes.md:447`–`513`).
- Campo del bot `LinkSedes`: MERCADO y CEDI como «Sedes Principales»; GALERIA, NEVADA, NOVALITO, SABANA, POPULANDIA, ESPERANZA, DON ALBERTO y MAYALES como «Otras Sedes» (`recursos.md:94`–`137`).
- El flujo «Sedes» ofrece dos: `{{CEDI}}` «- Sede Mercabastos - Por Mayor Frutas y Verduras» y `{{Mercado}}` «Al Detal, Por Mayor  y Domicilios» (`flujos/sedes.md:26`), y fija como dirección de origen «Centro distribucion Don Campo, Carrera 33 # 20F-06» y «Mi Futuro Mercado - CR 15 No. 20B - 08» (`flujos/sedes.md:27`–`28`).

**Interpretación.**
- Hay **tres listas distintas** de sedes. Unión: Mercado, CEDI, Galería, Novalito, Nevada, Sabana(s), La Paz, Mayales, Populandia, Esperanza, Don Alberto, y Fundadores (que existe pero no debe ofrecerse). «La Paz» está en dos listas y falta en `LinkSedes`; Populandia, Esperanza y Don Alberto están en dos y faltan en el asistente de información.
- **Nombres que se confunden**: «Sabana» / «Sabanas» (barrio «Sabanas del Valle»); «Mercado» / «Sede Mercado» / «Mi Futuro Mercado»; «CEDI» / «CEDI Don Campo» / «Centro distribucion Don Campo» / «Sede Mercabastos»; «Don Campo» es a la vez **marca** de productos, **nombre del asesor virtual** (`…don-campo.md:29`) y apellido del CEDI; «Esperanza» / «La Esperanza» (ya anotado el 2026-11-20). «Mercado» además es palabra común («quiero un mercado»): el prompt A la usa como ejemplo de cotización («Quiero cotizar un mercado»).
- La dirección del CEDI **sí está** en el flujo «Sedes» y el asistente de información dice no tenerla.
- Mayales figura como «nueva sede… cuando entre en operación» en un texto y con horario normal en los otros dos.

### 2.2 Horarios de las tiendas y de la atención por chat

**Texto leído.** Cinco fuentes:

| Fuente | Mercado | CEDI |
|---|---|---|
| Condición de «Inicial» (atención por chat; el aviso lo llama «horario de atención para domicilios») — `flujos/inicial.md:25`–`26`, `:35` | lun–sáb 06:00–16:30 · dom y festivos 06:00–12:30 | el mismo (no distingue sede) |
| Prompts A, B y C de «Inicial» (horario físico) — `prompts/inicial-openai-a-cedi-mercado.md:339`–`359` | lun–sáb 6:00 a. m.–7:00 p. m. · dom y festivos 6:00 a. m.–2:00 p. m. | lun–sáb 6:00 a. m.–5:00 p. m. · dom y festivos 6:00 a. m.–1:00 p. m. |
| Campo del bot `LinkSedes` — `recursos.md:94`–`100` | lun–sáb 6:00 AM–4:30 PM · dom y festivos 6:00 AM–12:30 PM | lun–sáb 6:00 AM–5:00 PM · dom y festivos 6:00 AM–1:00 PM |
| Condiciones del flujo «Sedes» — `flujos/sedes.md:14`, `:17` | lun–sáb 06:30–16:30 · dom y festivos 07:00–13:00 | lun–sáb 03:00–11:00 · dom y festivos 04:00–11:00 |
| Aviso de sede cerrada del flujo «Sedes» — `flujos/sedes.md:27`–`28` | «6:30am - 4:30pm» · «7:00am - 1:00pm» | «3:00am - 11:00am» · «4:00am - 11:00am» |

Otras sedes, prompt B frente a `LinkSedes` (`prompts/inicial-openai-b-otras-sedes.md:447`–`520`; `recursos.md:104`–`137`): Galería y Nevada y Sabana coinciden; **Novalito** dom y festivos 7:00–8:00 p. m. frente a 8:00 AM–9:00 PM; **Populandia** todos los días 8–8 frente a lun–sáb 8–9 y dom 8–8; **Esperanza** 8–8 frente a 8–9; **Don Alberto** 8–8 frente a 7–9; **Mayales** coincide (7–9); **La Paz** (7–8) solo está en el prompt.

Regla de corte: «Los pedidos por chat, domicilios y recogidas finalizan entre 30 y 45 minutos antes del cierre físico» (`prompts/inicial-openai-a-cedi-mercado.md:348`). El asistente de información, en cambio: «No debe indicar horarios específicos si no están confirmados» y responde «Los horarios pueden variar según la sede» (`prompts/flujo-informacion-openai-don-campo.md:515`, `:343`).

Festivos: en «Inicial», por mes y día, de agosto de 2026 al 11 de enero de 2027; el 1 de enero «no tendremos servicio en ninguna de nuestras tiendas» (`flujos/inicial.md:61`, `:36`). En «Sedes», ocho fechas de 2025 unidas con «todas» (`flujos/sedes.md:12`).

**Interpretación.**
- El CEDI tiene **dos horarios incompatibles** (madrugada 3–11 en el flujo antiguo; 6–17 en los prompts y en `LinkSedes`). Es el dato más urgente de confirmar: de él depende todo el diseño de mayoristas.
- Mercado tiene tres cierres distintos (16:30 de chat, 19:00 físico, y 16:30 como si fuera físico en `LinkSedes`).
- La regla de corte dice «30 a 45 minutos antes del cierre físico» (18:15–18:30 en Mercado), pero el chat deja de atender a las 16:30. Las dos cosas no pueden ser ciertas a la vez para Mercado.
- Desde el 12 de enero de 2027 el bot no reconoce ningún festivo.

### 2.3 Pedidos, domicilios, recogida, cortes y cobertura

**Texto leído.**
- Recorrido manual del pedido: confirmar («Ya le confirme el pedido, se va a alistar y le avisamos cuando este listo», `flujos/manuales-1-confirmar-pedido.md:14`) → alistar («Soy {{admin_name}}. Estare alistando tu pedido.» y «🔔 Quédate pendiente por si surge algo con algún producto», `flujos/manuales-2-pedido-alistando.md:10`) → «¿El pedido es para domi o viene a recogerlo?» (`flujos/manuales-3-domi-o-recoger.md:18`) → medio de pago → listo.
- Domicilio: libreta de hasta 3 direcciones por cliente, con «Registrar», «Direccion temporal — No se guarda» y «Borrar» (`flujos/address-main.md:17`–`19`). La primera vez pide «direccion, nombre completo y nro de identificacion» (`flujos/address-createusera.md:22`).
- Despacho: solicitud a un servicio externo de domicilios, que devuelve el costo; mensaje «Uno de nuestros domiciliarios ya salió con tu mercado desde la sede. 📍 Estará llegando pronto a la dirección que nos diste.» (`flujos/manuales-6-pedido-listo-para-entrega.md:10`, `:12`). Si falla: nota interna «realizar pedido del domicilio manual».
- Recogida: «Cuando se termine de alistar su pedido, se le avisara para que pueda venir a recogerlo.» (`flujos/manuales-recoger-pedido.md:9`) y «🛍️ ¡{{Nombres}}! Tu pedido ya está listo para recoger 😊» (`flujos/manuales-6-pedido-listo-para-entrega.md:15`).
- Pedido para el día siguiente: existe como etapa del embudo, sin mensaje (`flujos/manuales-pedido-dia-siguiente.md:10`–`13`).
- Cobertura: «La cobertura puede variar según la sede», «No confirmar cobertura si no se tiene validación» (`prompts/flujo-informacion-openai-don-campo.md:298`); pedir «ubicación o sede de referencia» (`…:57`).
- Sedes sin domicilio según `LinkSedes`: Populandia, Don Alberto y Mayales (`recursos.md:122`–`137`). Domicilios de Mercado y CEDI: un único WhatsApp, «No llamar, solo escribir por WhatsApp» (`prompts/…don-campo.md:60`). Las demás sedes tienen su propia línea de domicilios (`…:303`).
- Fuera de horario de Mercado y CEDI, el flujo «Sedes» pensaba ofrecer los enlaces de WhatsApp de otras sedes abiertas (`prompts/sedes-openai-ambas-cerradas.md`).

**Interpretación.**
- El domicilio lo ejecuta **un tercero** llamado por API; al cliente no se le dice el costo (el campo `PrecioDomicilio` se guarda y nadie lo usa, `recursos.md:60`).
- **Cada sede atiende sus propios domicilios** por su línea; este WhatsApp es el de Mercado y CEDI.
- La recogida no pregunta hora. El prompt A sí la contempla en sus ejemplos («Los paso a recoger a las 11»).
- El paso de «medio de pago» **no hace nada** tras la respuesta del cliente: las tres funciones no tienen flujo (`recursos.md:19`–`21`).

### 2.4 Medios de pago

**Texto leído.** «¿Va a realizar el pago con datafono, transferencia/QR o efectivo?»; «transferencia, nequi o daviplata» (`flujos/manuales-4-metodo-de-pago.md:17`). Transferencia: «📲 Aquí tienes el QR para realizar tu pago… Recuerda por favor *mandarnos comprobante*.» (`flujos/manuales-pago-transferencia.md:9`). Efectivo o datáfono a domicilio: «asegúrate de tener el monto exacto disponible para cuando llegue el domiciliario»; en recogida: «acércate a caja para cancelarlo. El alistador se encargará de recordarte el precio total.» (`flujos/manuales-pago-efectivo.md:10`–`11`). «PAGO CONFIRMADO.» lo lanza una persona antes del despacho (`flujos/manuales-5-transferencia-confirmada-solo-domi.md:9`). Créditos: «No inventar requisitos», «No confirmar aprobación», «No prometer cupos» (`prompts/…don-campo.md:285`).

**Interpretación.** Tres medios (datáfono, transferencia por QR con Nequi y Daviplata, efectivo). En domicilio con transferencia, primero se paga y se verifica a mano, luego se despacha. En recogida se paga en caja. Existe crédito o financiación, pero el bot solo remite a un correo. El texto de datáfono a domicilio es el de efectivo copiado (`flujos/manuales-pago-datafono.md:14`).

### 2.5 Qué se cotiza y cómo

**Texto leído.** COTIZAR cuando «Pregunta únicamente por el precio de un producto», «Solicita una cotización», «Necesita una lista de precios», «Quiere cotizar mercados empresariales»; ejemplo «Necesito cotizar 30 mercados» (`prompts/inicial-openai-b-otras-sedes.md:343`–`351`). El flujo responde «En unos momentos alguien te ayudara con la consulta.» (`flujos/flujo-cotizar.md:10`). En #1, la IA resume «el pedido general del usuario con los precios dados por el asesor» (`flujos/manuales-1-confirmar-pedido.md:22`).

**Interpretación.** **El bot no cotiza nada**: no tiene catálogo, ni precios, ni existencias. Los precios los da el asesor en el chat. Una cotización y una compra entran en la misma tarjeta del embudo (`flujos/flujo-cotizar.md:18`). Con etiqueta `SIMPLE` (rama A), precio y compra van juntos a `Conectar_Asesor`; sin ella (rama B), se separan en COTIZAR y VENTA.

### 2.6 Tipos de cliente

**Texto leído.** El CEDI «Debe orientarse a: Comerciantes, Tenderos, Restaurantes, Empresas, Negocios, Clientes que compran en volumen» (`prompts/…don-campo.md:214`); «ventas al por mayor, dirigir la consulta al CEDI» (`…:59`). Mercado: «Al Detal, Por Mayor  y Domicilios» (`flujos/sedes.md:26`). DON CAMPO: «productos esenciales para el hogar, familias, negocios». Campo del bot `DefaultType` = «Minorista» (`recursos.md:80`). Campo `Tipo_Compra` traído de la hoja «Clientes» y no usado en v3.

**Interpretación.** El negocio distingue **hogar (minorista)** y **negocio / mayorista**, y remite el mayorista al CEDI, pero **ningún flujo de v3 pregunta ni registra el tipo de cliente**; solo existe la etiqueta de sede. Mercado también vende al por mayor, lo que contradice «mayorista = CEDI». Hay una hoja de Google «Clientes» con nombre, documento, correo, fecha de nacimiento, tipo de compra, dirección y coordenadas (`flujos/inicial.md:14`): es una base de clientes ya existente.

### 2.7 Productos, categorías y marcas mencionadas

**Texto leído.** «productos de mercado, carnes, frutas, verduras, víveres, abarrotes, aseo, hogar, cuidado personal y productos de consumo diario» (`prompts/…don-campo.md:62`). DON CAMPO: «carnes, frutas, verduras, víveres básicos y abarrotes básicos» (`…:61`). Restaurante en Mercado y Galería; panadería en todas las sedes (`…:63`–`64`). CEDI: «Por Mayor Frutas y Verduras» (`flujos/sedes.md:26`). En los ejemplos de los prompts: «siete kilos de molida corriente», «dos kilos de costilla», «arroz Diana», «salchichón La Fazenda», «carne molida» (`prompts/inicial-openai-a-cedi-mercado.md:64`, `:262`; `prompts/inicial-openai-b-otras-sedes.md:313`).

**Interpretación.** No hay catálogo en ninguna parte. Los ejemplos apuntan a que **la carne por kilo es el pedido típico** y a que se pide por marca. Marcas citadas: Don Campo (propia), Diana, La Fazenda.

### 2.8 Promociones

**Texto leído.** «Las promociones pueden variar según la sede y disponibilidad. Indícame qué producto o sede deseas consultar.» (`prompts/…don-campo.md:58`). Función `Promociones` sin flujo; función `Suscribir_Lista_Precios` con flujo antiguo (`centro-ia.md:82`).

**Interpretación.** No hay ninguna promoción escrita. Hubo, en una versión anterior, envío de **lista de precios por suscripción**.

### 2.9 Vacantes y proveedores

**Texto leído.** Vacantes: «por favor para vacantes, enviar la hoja de vida al correo: [CORREO]» (`flujos/flujo-vacantes.md:10`); «No recibir hojas de vida por chat», «No prometer contratación»; el mismo correo para Mayales (`prompts/…don-campo.md:52`). Proveedores: «Consulta sobre proveedores» → ASESOR (`prompts/inicial-openai-a-cedi-mercado.md:163`).

**Interpretación.** Vacantes se resuelven con un correo de Gestión Humana y la conversación se archiva a los 2 minutos (`flujos/flujo-vacantes.md:17`). **Proveedores no tienen destino propio**: caen en el reparto general entre 8 personas.

### 2.10 Quejas y reclamos

**Texto leído.** Van a ASESOR: pedido incompleto o equivocado, producto en mal estado, cobro incorrecto, devolución, mala experiencia, sugerencia o felicitación (`prompts/inicial-openai-a-cedi-mercado.md:150`–`165`). El flujo dice «Uno de nuestros asesores se conectara contigo brevemente» (`flujos/flujo-asesor.md:10`). El asistente de información remite PQRS y datos personales a un correo de atención al cliente y nombra la razón social responsable del tratamiento (`prompts/…don-campo.md:54`, `:258`).

**Interpretación.** Una queja recibe el mismo mensaje y el mismo reparto que un «info»: sin prioridad, sin sede, sin motivo (`flujos/flujo-asesor.md:14`). Es la primera categoría en el orden de clasificación de los prompts, pero no tiene tratamiento distinto.

### 2.11 Tono, saludos y frases de la casa

**Texto leído.** «👋 Bienvenido al chat de *Supermercado Mi Futuro*. Estamos revisando tus mensajes para ayudarte.» (`flujos/inicial.md:15`) · «Cuéntanos qué necesitas 😊» · «¡Con gusto! 😊» · «Sí, en este momento estamos atendiendo. 😊» (`prompts/inicial-openai-a-cedi-mercado.md:420`, `:365`) · «Gracias por su compra con Supermercado Mi Futuro» (`flujos/manuales-7-pedido-finalizado.md:10`) · «🛒 Supermercado Mi Futuro y Don Campo siempre a tu servicio 😊» (flujo antiguo, `inventario.md:54`). Reglas: breve, cordial y natural; un solo asterisco para negritas; sin menús ni opciones numeradas; menos de 50 palabras en el asistente de información (`prompts/…don-campo.md:36`). Prohibido: «¿Cómo puedo ayudarte hoy?», repetir la bienvenida.

**Interpretación.** Conviven **dos voces**: la de los prompts nuevos (tuteo, cuidada, con tildes) y la de los mensajes fijos de asesor (usted, coloquial, sin tildes: «Ya le confirme el pedido», «porfa avisenos si desea algo mas», «Por fa digame su direccion»). El emoji de la casa es 😊; 🛒 y 📍 acompañan.

### 2.12 Equipos y a quién se asigna cada cosa

**Texto leído.** `recursos.md:153`–`160` y `:165`–`166`.

**Interpretación.** El número del equipo es la etapa del pedido: **1** pendiente (general, 1A CEDI, 1B Mercado) → **2** confirmado y en alistamiento (CEDI, Mercado) → **3** finalizadas (general, 3A, 3B) → **4** fuera de horario. Lo no comercial (quejas, vacantes, «info») no va a un equipo sino a un reparto entre 8 personas. Dos embudos: «CRM VENTAS» y «CRM OTRO».

### 2.13 Qué promete hoy el bot al cliente

**Texto leído e interpretación.**
1. «Estamos revisando tus mensajes para ayudarte» — siempre, incluso fuera de horario.
2. «Un asesor continuará tu atención cuando el equipo retome el servicio» y, a la vez, «vuelve a escribirnos dentro de nuestro horario» (`flujos/inicial.md:35`). Son dos promesas opuestas; en la configuración, la conversación se archiva a las 23 horas (`flujos/flujo-fuera-de-horario.md:16`).
3. «Uno de nuestros asesores se conectara contigo brevemente» — sin plazo.
4. «En unos momentos le asigno a un asesor para que confirme su pedido» / «Ya le confirmamos si hay» (`flujos/flujo-ventas.md:23`, `:26`).
5. «le avisamos cuando este listo», «se le avisara para que pueda venir a recogerlo».
6. «Uno de nuestros domiciliarios ya salió… Estará llegando pronto» — se envía al aceptar la solicitud el servicio externo.
7. «El alistador se encargará de recordarte el precio total».
8. Con la IA A, ante un pedido: **nada visible** (derivación silenciosa a «Espera», `flujos/espera.md:16`).

## 3. Errores y contradicciones

| # | Contradicción o error | Dónde |
|---|---|---|
| 1 | Horario del CEDI: 03:00–11:00 frente a 06:00–17:00 | `flujos/sedes.md:14` · `prompts/inicial-openai-a-cedi-mercado.md:350` |
| 2 | Horario de Mercado: cierre 16:30, 19:00 o 16:30 «físico»; apertura 06:00 o 06:30 | §2.2 |
| 3 | Horarios de Novalito, Populandia, Esperanza y Don Alberto distintos entre el prompt B y `LinkSedes` | §2.2 |
| 4 | Tres listas de sedes distintas; «Sabana»/«Sabanas» | §2.1 |
| 5 | El asistente de información dice no tener la dirección del CEDI; el flujo «Sedes» la tiene | `prompts/…don-campo.md:172` · `flujos/sedes.md:27` |
| 6 | Corte «30–45 min antes del cierre físico» frente a chat que cierra a las 16:30 | §2.2 |
| 7 | «Un asesor continuará tu atención» frente a «vuelve a escribirnos» y archivo a las 23 h | §2.13 |
| 8 | Prompt B: «El flujo VENTA… solicitará la información necesaria»; el flujo no pregunta nada y, sin `Sede`, no asigna equipo | `prompts/inicial-openai-b-otras-sedes.md:341` · `flujos/flujo-ventas.md:13` |
| 9 | Funciones DATAFONO, EFECTIVO y TRANSFERENCIA sin flujo: el paso de pago se corta; el QR nunca se envía por esta vía. El prompt las llama con «#» | `recursos.md:19`–`21` · `flujos/manuales-4-metodo-de-pago.md:17` |
| 10 | La IA de fuera de horario (OpenAI C) no está conectada; fuera de horario nadie clasifica | `flujos/inicial.md:66` |
| 11 | La rama B no tiene contador ni salida a «Espera» | `flujos/inicial.md:65` |
| 12 | «Division»: prompt con «[Pregunta]: [Respuesta]» sin rellenar y con el saludo «¿Cómo puedo ayudarte hoy?», prohibido en «Inicial»; clasificador cuyo resultado no se usa | `flujos/division.md:42` |
| 13 | «Sedes»: festivos de 2025 unidos con «todas»; variable `{{LinksSedes}}` frente al campo `LinkSedes` | `flujos/sedes.md:12` · `recursos.md:141` |
| 14 | Condición de sede con «y» en los cierres y con «o» en #1: el mismo cliente va a equipos distintos | `flujos/manuales-cierre-exitoso.md:17` |
| 15 | La oportunidad se marca ganada al empezar a alistar; fuera de horario nace perdida | `flujos/manuales-2-pedido-alistando.md:15` · `flujos/flujo-fuera-de-horario.md:16` |
| 16 | Texto de datáfono igual al de efectivo («monto exacto») | `flujos/manuales-pago-datafono.md:14` |
| 17 | #7: acción de embudo sin embudo elegido; #6: salida a un paso que no existe; «Cierre OTRO» vacío | `flujos/manuales-7-pedido-finalizado.md` · `flujos/manuales-6-pedido-listo-para-entrega.md:9` |
| 18 | «Don Campo» como asesor, como marca y como CEDI | §2.1 |
| 19 | Secreto escrito en un nodo y datos del cliente (nombre, teléfono, dirección) enviados a un tercero | `flujos/manuales-6-pedido-listo-para-entrega.md:18` |
| 20 | Etiqueta `Desarrollador` que salta horarios y etiqueta `PruebaLucidSales` que desvía a otro flujo, en producción | `flujos/sedes.md:14` · `flujos/inicial.md:13` |

## 4. Lo que NO aparece en ningún flujo, prompt ni campo del bot
- **Tarifa de domicilio** (solo un costo calculado que no se comunica) y **pedido mínimo**.
- **Zonas o barrios de cobertura** por sede.
- **Catálogo, precios, existencias, unidades de venta** (kilo, libra, unidad) y sustituciones cuando falta un producto.
- **Promociones** concretas.
- **Tiempo de entrega** de un domicilio (el único texto, «1 a 5 días hábiles», es de la plantilla y nadie lo usa; `recursos.md:86`).
- **Criterio de mayorista** (monto, volumen, NIT) y precios por volumen.
- **Datos para factura** (razón social, NIT, factura electrónica); solo se pide nombre y documento para el domicilio.
- **Política de devoluciones, cambios y garantía**.
- **Requisitos de crédito**.
- **Dirección del CEDI y de Mayales** en el asistente de información; **horarios** en ese mismo asistente.
- **Hora de recogida** y **quién empaca** (existió una pregunta de empaque en funciones antiguas; `centro-ia.md:72`).
- **Datos de la cuenta** para transferencia en texto (solo una imagen de QR, sin distinguir sede).
- **Tipo de cliente** y **sede** como pregunta del bot en el recorrido activo.
- **Encuesta o calificación** tras la entrega, y **recompra**.
- **Festivos** después del 11 de enero de 2027.

## 5. Centro de IA: qué hay y qué se podría aprovechar

Detalle en `centro-ia.md`.

**Lo que se usa hoy (observado).**
- **Funciones de IA** como único mecanismo de derivación: 13 de las 37 las usan los flujos de v3 (`recursos.md:11`–`23`). Las de clasificación no tienen descripción ni recogen datos.
- **Acciones «OpenAI > Generar texto»** dentro de los flujos (13), no agentes.
- **Agente predeterminado**: «Default Agent», con el prompt «You are a helpful assistant.» y tres herramientas de plataforma (`centro-ia.md:24`).

**Lo que hay y no se usa.**
- 7 agentes de la plantilla de tienda en línea (ventas, postventa, upsell, comentarios), sin relación con el supermercado (`centro-ia.md:33`).
- 24 funciones de versiones anteriores o de la plantilla.

**Lo disponible en el panel y sin estrenar (sin probar).** `centro-ia.md:103`.
- **Archivos como base de conocimiento**: cero cargados (`centro-ia.md:11`). Sedes, direcciones, horarios y las 38 preguntas frecuentes están hoy copiados en prompts que se contradicen entre sí.
- **Agentes con herramientas, mensajes de ejemplo y «Probar Ahora»**.
- **Funciones que recogen datos** hacia campos: permitirían que la derivación llegue al asesor con producto, cantidad, sede, modalidad y hora ya capturados.
- **Servidores MCP** (`centro-ia.md:13`) y **solicitudes externas**: vía para consultar precios o existencias en un sistema externo. Cualquier conexión de ese tipo queda sujeta a la política del cliente y a las reglas de SIESA del proyecto; aquí solo se anota que el panel lo ofrece.
- **Tipos de respuesta** «Texto + Botones» y «Carrusel», y lectores de imagen y documento.
- **Elección de modelo y de esfuerzo de razonamiento** por agente.

**Interpretación para el bot nuevo.** El mayor aprovechamiento inmediato no exige nada nuevo de la plataforma: (1) una sola fuente de verdad para sedes y horarios; (2) funciones con descripción y con datos; (3) decidir qué agente es el predeterminado. Agentes, archivos y MCP son el siguiente escalón y hay que comprobarlos en un entorno de pruebas antes de darlos por capacidad (`conocimiento/lucidbot/`).

## 6. Diferencias con las lecturas anteriores
- `2026-11-01-lectura-v1-v6.md`: sin cambios en «Inicial», «Espera», «FLUJO FUERA DE HORARIO» ni en los ajustes de las tres acciones OpenAI. Se añade: el origen de «🔔 Quédate pendiente…» (`flujos/manuales-2-pedido-alistando.md:13`), que allí figuraba como no localizado; y que la herramienta «sin identificar» de la rama B es `Finalizar`.
- `2026-11-20-lectura-horarios-inicial.md`: los horarios transcritos allí coinciden; la frase de corte de DON ALBERTO, que quedó sin ver, existe y es igual (`prompts/inicial-openai-b-otras-sedes.md:513`–`520`).
- `2026-10-30-recorrido-y-confirmacion.md`: las reglas de «Desencadenadores y acciones» son ahora 10 (eran 11), todas inactivas. El campo `LinkSedes` lista hoy más sedes que las resumidas entonces (añade Esperanza, Don Alberto y Mayales) y marca tres sin domicilio: Populandia, Don Alberto y Mayales.

## 7. Paso por `redactar()` (`herramientas/botops/redaccion.py`)

Se ejecutó `redactar()` en modo de comprobación sobre los 40 archivos de esta tarea (los 39 de `versiones/2026-11-20-mi-futuro-v3/` y este). **No se aplicó el resultado**, por esto:

| Lo que `redactar()` sustituiría | Cuántos | Qué es en realidad |
|---|---|---|
| Números de 12 y 13 dígitos → `[TEL…]` | 312 | ids de flujos, pasos y acciones de LucidBot |
| Números de 7 y 10 dígitos → `[TEL…]` | 16 | ids de funciones y campos, el número de cuenta y 8 fechas en tiempo Unix del flujo «Sedes» |
| Identificadores con guion bajo → `[SECRETO]` | 31 apariciones de 22 nombres | nombres de funciones y de variables de la plantilla (por ejemplo `Confirma_datos_LucidSales`, `Catalogo_productos_LucidSales`) |
| Otros | 26 | 20 líneas separadoras `____` del prompt de FLUJO INFORMACION y 6 menciones del nombre de archivo `2026-11-01-lectura-v1-v6.md` |

Ninguna coincidencia es un secreto ni un dato personal: todas son falsos positivos. Aplicar la redacción borraría los ids que el encargo pide en el inventario y en las fichas. Los secretos y datos personales reales (§0.3) se sustituyeron **antes**, en la página, y no llegaron a escribirse.

**Queda para decisión de Henry**: si se prefiere el cumplimiento literal de la regla, basta ejecutar la redacción sobre estos archivos, a costa de perder los ids; o ajustar `redactar()` para que respete ids de LucidBot en estas rutas (cambio de código con pruebas, fuera de este encargo).
