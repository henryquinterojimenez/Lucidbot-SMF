# Mensajes fijos del bot y respuestas guardadas del asesor (BVA v2.0)

> **v2.0 (2026-11-20)**: se parte de los mensajes de la v1.3.1, que siguen valiendo, con tres cambios: (1) vacantes, proveedores y horarios ya no son mensajes fijos: los contesta AG-INFO con el archivo de conocimiento (`agentes.md` §3; `base-conocimiento.md`); las filas de §4 marcadas «solo si CAP-04 falla» quedan como vuelta atrás; (2) los textos de los agentes no son fijos: los redacta el agente con las reglas de su prompt y el flujo los envía; (3) nuevos mensajes de etapa del pedido (§3c) para los flujos BVA-ETAPA-* que lanza el asesor. Revisión G1 de los nuevos textos en §8.

> Estado: **propuesto**. Ningún texto está en la cuenta. **v1.3.1 (2026-11-20)**: tras la séptima evaluación, M-TOMA solo dentro de la ventana de 24 h (V7-01) y variante que pregunta la modalidad (V7-05); decisión 11 de Henry: saludo de presentación del asesor M-TOMA en BVA-TOMAR (§3b), que sustituye a RG-APERTURA y confirma siempre la entrega, venga del cliente o de la ficha (V6-02). **Corrección tras la quinta evaluación** (v1.3): frase de la ficha fuera de horario en la regla 11 de P-AGENTE y confirmación de lo tomado de la ficha al abrir (V5-03). **Corrección tras la cuarta evaluación** (v1.3, `resultado-4.json`): interruptores de decisión para M-LO-DE-SIEMPRE, M-GUARDAR-LISTA y M-PERMISO-OFERTAS, este sin frecuencia (Q-06); vacantes en dos campos por trato y M-VACANTE-SIN-DATO sin corchete (Q-10); M-PASO-DATOS y M-DATOS-FUERA (Q-07); variantes «tú» completas (Q-19); nota sin IA sin el último mensaje (D-17). **Versión 1.3** (2026-11-19): sede del aviso con respaldo en la ficha y sede por confirmar en campo propio (P-01); permiso de ofertas M-PERMISO-* (plan B5/T9); RG-SATISFACCION del asesor (plan B7/T12). **Versión 1.2** (segunda corrección del 2026-11-18): M-OTRO-CLIENTE-INSISTE sin «pagado» y con ruta para el «sí» (N-01, N-16); M-HORARIO-SIN-DATO coherente con lo que hace el flujo (N-02); M-PASO-PEDIDO con `{{bva_sede}}` y variante «sede por confirmar» (N-06); M-ENTENDIDO; revisión de todos los textos contra G1 (§8). Versión 1.1 (2026-11-18): cada mensaje tiene variante «usted» y «tú» (D-06), nuevos mensajes para vacantes, otro cliente, negocio, guardar lista y avisos fuera de horario (D-07, D-08, D-09, D-10, D-14), y avisos de traspaso en una sola tabla (D-04).
> **Regla de trato** (única, en el flujo): `pref_trato` = tu → columna «tú»; en cualquier otro caso (usted o vacío) → columna «usted» (supuesto S11). Formato de WhatsApp (`*negrita*`). Botones: hasta 3 por mensaje (FLU-03, PROC:247, documentada); en mensajes de flujo de WhatsApp por comprobar (H-08): la respuesta del botón se lee como texto y también vale «1», «2».
> Lo que va entre `{{ }}` lo rellena el flujo; si un campo del bot está vacío, el flujo usa la variante «sin dato» y **no** improvisa. Lo que va entre `[ ]` es una decisión del negocio pendiente (`../propuesta.md` §9); el mensaje **no se publica** con corchetes.
> Se conservan y se adaptan los textos T1-T16 del plan del 2026-11-16 (`propuestas/2026-11-16-plan-mejora-atencion-ventas/cambios/textos-propuestos.md`).
> Ningún mensaje contiene: «Cuéntanos qué necesitas», «seguimos fuera del horario», «vuelve a escribirnos», «confirmado», «pagado», «va en camino», «gracias por su compra» (L-02, L-07, L-09, L-22).
> **Un mensaje por turno**: en un traspaso, el único mensaje del bot es el aviso de §3 (tabla `motivo_a_aviso` de `flujos.json`); el agente no envía nada (D-04).

## 1. Bienvenida y cierre

| Id | Cuándo | Usted | Tú |
|---|---|---|---|
| M-BIENVENIDA-NUEVO | Saludo solo, `actividad_24h` = 1, sin pedidos anteriores | «¡Hola! Bienvenido al Supermercado Mi Futuro 🛒 Soy el asistente virtual. Puedo anotar su pedido para domicilio o para recoger, y un asesor le confirma disponibilidad y total. ¿Qué le gustaría pedir hoy?» | «¡Hola! Bienvenido al Supermercado Mi Futuro 🛒 Soy el asistente virtual. Puedo anotar tu pedido para domicilio o para recoger, y un asesor te confirma disponibilidad y total. ¿Qué te gustaría pedir hoy?» |
| M-BIENVENIDA-REGRESO | Saludo solo, `actividad_24h` = 1, `obs_pedidos_solicitados` ≥ 1 | «¡Hola de nuevo! Qué gusto saludarle. ¿Qué le anoto hoy?» | «¡Hola de nuevo! Qué bueno leerte. ¿Qué te anoto hoy?» |
| M-LO-DE-SIEMPRE | Como el anterior, `bot_lo_de_siempre_activo` = si (interruptor en «no» por defecto; solo pasa a «si» con la decisión 16 de `../propuesta.md` §9, Q-06) y `permiso_guardar_pedido` = si con `obs_ultimo_pedido` con valor. Deja `bva_pregunta_pendiente` = lo_de_siempre | «¡Hola de nuevo! ¿Quiere repetir su último pedido o hacer uno nuevo?» Botones: `Ver mi último pedido` · `Pedido nuevo` (o responda 1 o 2) | «¡Hola de nuevo! ¿Quieres repetir tu último pedido o hacer uno nuevo?» Botones: `Ver mi último pedido` · `Pedido nuevo` (o responde 1 o 2) |
| M-LO-DE-SIEMPRE-LISTA | Respuesta «Ver» / «1» (BVA-RESPUESTA-PREGUNTA) | «Esto fue lo último que pidió: {{obs_ultimo_pedido}}. ¿Lo repetimos así o cambiamos algo? El asesor le confirma disponibilidad y precios de hoy.» | «Esto fue lo último que pediste: {{obs_ultimo_pedido}}. ¿Lo repetimos así o cambiamos algo? El asesor te confirma disponibilidad y precios de hoy.» |
| M-DE-NADA | «Gracias» u «ok» dentro de horario, sin pedido abierto, una vez por conversación | «Con gusto. Aquí estamos cuando lo necesite.» | «Con gusto. Aquí estamos cuando lo necesites.» |

## 2. Fuera de horario (reglas de Henry, `autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md:7-15`, `:31-38`)

| Id | Cuándo | Usted | Tú |
|---|---|---|---|
| M-FUERA | Saludo fuera de horario; sin aviso en las últimas 6 h | «Hola, ahora estamos fuera del horario de atención por chat. Puede dejarnos aquí su pedido: los productos y cantidades, si es a domicilio (y su barrio) o para recoger (y en qué sede). Un asesor lo revisa cuando retome la atención.» | «Hola, ahora estamos fuera del horario de atención por chat. Puedes dejarnos aquí tu pedido: los productos y cantidades, si es a domicilio (y tu barrio) o para recoger (y en qué sede). Un asesor lo revisa cuando retome la atención.» |
| M-FUERA-CORTO | **Prefijo** dentro del mismo mensaje que la respuesta del agente o el aviso de traspaso fuera de horario, si no hubo aviso en 6 h (D-13) | «Estamos fuera del horario de atención por chat.» | Igual |
| M-FUERA-RECORDATORIO | Saludo fuera de horario con aviso en las últimas 6 h | «Hola. Si quiere, déjenos su pedido o su consulta y queda anotado para un asesor.» | «Hola. Si quieres, déjanos tu pedido o tu consulta y queda anotado para un asesor.» |
| M-PENDIENTE-ASESOR | Aviso fuera de horario: pide persona, queja, negocio, estado de pedido o pago | Texto PENDIENTE ASESOR de P-AGENTE (variante usted) | Texto PENDIENTE ASESOR (variante tú) |
| M-LLAMADA-FUERA | Pide llamada fuera de horario | «Por este medio no puedo hacer llamadas, pero dejo anotado que prefiere que lo llamen y queda pendiente para un asesor.» | «Por este medio no puedo hacer llamadas, pero dejo anotado que prefieres que te llamen y queda pendiente para un asesor.» |
| M-COMPROBANTE-FUERA | Comprobante fuera de horario | «Recibí su comprobante. Queda pendiente para que un asesor lo revise cuando retome la atención.» | «Recibí tu comprobante. Queda pendiente para que un asesor lo revise cuando retome la atención.» |
| M-FALLO-FUERA | La IA falló fuera de horario | «Tuve un problema para leer su mensaje, pero quedó anotado para un asesor.» | «Tuve un problema para leer tu mensaje, pero quedó anotado para un asesor.» |
| M-CONSULTA-FUERA | Pregunta de información sin dato, fuera de horario (AG-INFO → PASAR_ASESOR con motivo consulta; el flujo pone pendiente-apertura y deja la nota; corrección 2026-11-21). | «Dejé su pregunta anotada para que un asesor se la responda cuando retome la atención.» | «Dejé tu pregunta anotada para que un asesor te la responda cuando retome la atención.» |
| M-SOLICITUD-FUERA | Salvaguarda: el texto de AG-PEDIDOS con el pedido listo fuera de horario contenía una palabra bloqueada (`flujos.json` convenciones «salvaguarda_de_texto», BVA-PEDIDO-LISTO paso 4; V2-B12). Es el texto SOLICITUD PENDIENTE de AG-PEDIDOS con la entrega (`{{bva_entrega_texto}}`, armada como en BVA-TOMAR paso 2) para que el cliente vea la modalidad, el barrio o la sede aunque vengan de la ficha (V3-B9) | «Listo, dejamos su solicitud pendiente{{bva_entrega_texto}}, para que un asesor la revise cuando retome la atención. Si algo de la entrega cambió, escríbanos aquí.» | «Listo, dejamos tu solicitud pendiente{{bva_entrega_texto}}, para que un asesor la revise cuando retome la atención. Si algo de la entrega cambió, escríbenos aquí.» |
| (agente) | Solicitud completa, adicional o consulta fuera de horario | Textos fijos de P-AGENTE, variante usted (reglas 10, 13 y 9 de D) | Variante tú |

## 3. Avisos de traspaso (tabla `motivo_a_aviso` de BVA-PASO-ASESOR; el único mensaje del turno)

| Id | Motivo | Usted | Tú |
|---|---|---|---|
| M-PASO-PEDIDO | pedido_listo. `{{bva_sede}}`; si está vacía y no hay sede por confirmar, `{{decl_sede_preferida}}` (v1.3, P-01; orden en `flujos.json`, BVA-PASO-ASESOR `motivo_a_aviso`) | «Listo, su pedido quedó *solicitado*. Un asesor de {{bva_sede}} lo revisa y le confirma disponibilidad, total y entrega por aquí.» Sin sede: «Listo, su pedido quedó *solicitado*. Un asesor lo revisa y le confirma disponibilidad, total y entrega por aquí.» | «Listo, tu pedido quedó *solicitado*. Un asesor de {{bva_sede}} lo revisa y te confirma disponibilidad, total y entrega por aquí.» Sin sede: «Listo, tu pedido quedó *solicitado*. Un asesor lo revisa y te confirma disponibilidad, total y entrega por aquí.» |
| M-PASO-PEDIDO-SEDE-POR-CONFIRMAR | pedido_listo con `bva_sede` vacía y `bva_sede_por_confirmar` con valor, aunque la ficha tenga otra sede (v1.2, N-06; v1.3, P-01) | «Listo, su pedido quedó *solicitado*. Un asesor lo revisa y le confirma la sede que lo atiende, la disponibilidad, el total y la entrega por aquí.» | «Listo, tu pedido quedó *solicitado*. Un asesor lo revisa y te confirma la sede que lo atiende, la disponibilidad, el total y la entrega por aquí.» |
| M-PASO-ASESOR | pide_persona, estado_pedido, pago, sin_avance, fuera_alcance o consulta, **con** algo anotado | «Le paso con un asesor. Ya le dejé anotado lo que me contó para que no tenga que repetirlo.» | «Te paso con un asesor. Ya le dejé anotado lo que me contaste para que no tengas que repetirlo.» |
| M-PASO-ASESOR-CORTO | Los mismos motivos **sin** nada anotado | «Claro, le paso con un asesor.» | «Claro, te paso con un asesor.» |
| M-PASO-QUEJA | queja | «Lamento lo que pasó. Le paso ahora mismo con un asesor para que lo revise con usted.» | «Lamento lo que pasó. Te paso ahora mismo con un asesor para que lo revise contigo.» |
| M-PASO-PENDIENTE | pendiente (dentro de horario, con solicitud de la noche) | «Ya tenemos su solicitud anotada. Le paso con un asesor para que la revise.» | «Ya tenemos tu solicitud anotada. Te paso con un asesor para que la revise.» |
| M-PASO-NEGOCIO | negocio. No nombra un «equipo de ventas para negocios»: por ahora lo atiende el asesor del chat (decisión 26). No dice «ya tiene anotado»: en la ruta de negocio no interviene AG-PEDIDOS y `bva_productos` puede estar vacío; el equipo ve la conversación y la nota (§17) | «Con gusto. Le paso con un asesor para su compra de negocio, que ve lo que nos escribió para que no tenga que repetirlo.» | «Con gusto. Te paso con un asesor para tu compra de negocio, que ve lo que nos escribiste para que no tengas que repetirlo.» |
| M-LLAMADA | pide_llamada | «Por este medio no puedo hacer llamadas, pero dejo anotado que prefiere que lo llamen y le paso con un asesor.» | «Por este medio no puedo hacer llamadas, pero dejo anotado que prefieres que te llamen y te paso con un asesor.» |
| M-COMPROBANTE | comprobante | «Recibí su comprobante. Un asesor lo revisa y le confirma el pago.» | «Recibí tu comprobante. Un asesor lo revisa y te confirma el pago.» |
| M-FALLO | fallo_ia o ia_sin_funcion (dentro; salidas «Fallo» o «Éxito» de la acción del agente, que solo existen si no invocó función) | «Tuve un problema para leer su mensaje. Le paso con un asesor para que no espere.» | «Tuve un problema para leer tu mensaje. Te paso con un asesor para que no esperes.» |
| M-PASO-DATOS | datos_personales (pide borrar o no guardar sus datos; Q-07). No promete el borrado | «Entendido. Le paso con un asesor para atender su solicitud sobre sus datos.» | «Entendido. Te paso con un asesor para atender tu solicitud sobre tus datos.» |
| M-DATOS-FUERA | datos_personales fuera de horario (tabla `aviso_fuera`) | «Entendido. Dejamos su solicitud sobre sus datos pendiente para que un asesor la atienda cuando retome la atención.» | «Entendido. Dejamos tu solicitud sobre tus datos pendiente para que un asesor la atienda cuando retome la atención.» |
| M-ACUSE-SIN-IA | Ruta por palabras clave (alternativa sin IA) con un pedido | «Recibí su pedido 🛒 Un asesor lo revisa y le confirma disponibilidad y total.» | «Recibí tu pedido 🛒 Un asesor lo revisa y te confirma disponibilidad y total.» |

## 3b. Saludo del asesor al tomar la conversación (BVA-TOMAR; decisión 11 de Henry, 2026-11-20)

Lo envía el flujo BVA-TOMAR cuando el asesor lo ejecuta, una sola vez por toma, después de asignarse la conversación, y **solo si el último mensaje del cliente tiene menos de 23 h** (ventana de 24 h; tercera de las cuatro excepciones declaradas a R-15, V7-01). Fuera de la ventana no sale nada: el flujo deja una nota para que el asesor use PL-RETOMA (`plantillas-whatsapp.md` §2) y vuelva a ejecutar BVA-TOMAR cuando el cliente responda. `{{bva_entrega_texto}}` empieza por coma y **no** incluye el «para cuándo»: una fecha repetida al día siguiente engaña, y el «para cuándo» ya resuelto va en la nota del asesor (`flujos.json` BVA-TOMAR paso 2; V2-M3). `{{assigned_admin_name}}` es el campo del sistema con el nombre del administrador asignado (documentado; por comprobar en un flujo enviado a mano, H-20). `{{bva_entrega_texto}}` lo arma el flujo (paso 2) y no lleva trato. Solo el nombre que muestra la cuenta (supuesto S17); ningún otro dato del asesor.

| Id | Cuándo | Usted | Tú |
|---|---|---|---|
| M-TOMA | `{{assigned_admin_name}}` con valor y algo anotado en `bva_productos` | «Hola, soy {{assigned_admin_name}}, de Mi Futuro, y desde ahora le atiendo yo. Tengo anotado su pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me confirma estos datos?» | «Hola, soy {{assigned_admin_name}}, de Mi Futuro, y desde ahora te atiendo yo. Tengo anotado tu pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me confirmas estos datos?» |
| M-TOMA-MODALIDAD | Nombre con valor, algo anotado y sin modalidad ni en el pedido ni en la ficha (V7-05) | «Hola, soy {{assigned_admin_name}}, de Mi Futuro, y desde ahora le atiendo yo. Tengo anotado su pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me dice si es a domicilio o para recoger?» | «Hola, soy {{assigned_admin_name}}, de Mi Futuro, y desde ahora te atiendo yo. Tengo anotado tu pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me dices si es a domicilio o para recoger?» |
| M-TOMA-CORTO | Nombre con valor y nada anotado (traspaso por consulta, queja, pago…) | «Hola, soy {{assigned_admin_name}}, de Mi Futuro, y desde ahora le atiendo yo. Ya leí lo que nos escribió y sigo con usted por aquí.» | «Hola, soy {{assigned_admin_name}}, de Mi Futuro, y desde ahora te atiendo yo. Ya leí lo que nos escribiste y sigo contigo por aquí.» |
| M-TOMA-SIN-NOMBRE | Nombre vacío (alternativa si H-20 falla o el asesor no se asignó) y algo anotado; el flujo deja además una nota interna para que el asesor se presente en su primer mensaje | «Hola, desde ahora le atiende un asesor de Mi Futuro. Tengo anotado su pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me confirma estos datos?» | «Hola, desde ahora te atiende un asesor de Mi Futuro. Tengo anotado tu pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me confirmas estos datos?» |
| M-TOMA-SIN-NOMBRE-MODALIDAD | Nombre vacío, algo anotado y sin modalidad | «Hola, desde ahora le atiende un asesor de Mi Futuro. Tengo anotado su pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me dice si es a domicilio o para recoger?» | «Hola, desde ahora te atiende un asesor de Mi Futuro. Tengo anotado tu pedido: {{bva_productos}}{{bva_entrega_texto}}. ¿Me dices si es a domicilio o para recoger?» |
| M-TOMA-SIN-NOMBRE-CORTO | Nombre vacío y nada anotado | «Hola, desde ahora le atiende un asesor de Mi Futuro. Ya leí lo que nos escribió y sigo con usted por aquí.» | «Hola, desde ahora te atiende un asesor de Mi Futuro. Ya leí lo que nos escribiste y sigo contigo por aquí.» |

## 3c. Mensajes de etapa del pedido (flujos BVA-ETAPA-*, los lanza el asesor; un mensaje cada uno)

Los lanza una persona cuando la etapa es cierta, igual que los flujos #1 a #7 de producción (`versiones/2026-11-20-mi-futuro-v3/inventario.md:78-89`), pero sin «confirmado», «pagado» ni «ya salió» (G1) y en el trato del cliente. **Cuarta excepción declarada a R-15** (corrección 2026-11-21): son mensajes de servicio que lanza el asesor y no responden a un mensaje inmediato del cliente; solo salen si el último mensaje del cliente tiene menos de 23 h (BVA-ETAPAS paso 0); si no, el flujo escribe la etapa, no envía nada y deja una nota para usar PL-RETOMA. Lo mismo vale para RG-ENTREGADO cuando lo envía BVA-ETAPA-FINALIZADO.

| Id | Cuándo | Usted | Tú |
|---|---|---|---|
| M-ETAPA-REVISADO | El asesor ya escribió precios y total y el cliente aceptó | «Listo, ya revisé su pedido con los precios de hoy. Lo pasamos a alistar y le aviso por aquí cuando esté para entregar.» | «Listo, ya revisé tu pedido con los precios de hoy. Lo pasamos a alistar y te aviso por aquí cuando esté para entregar.» |
| M-ETAPA-ALISTANDO | Empieza el alistamiento | «Soy {{assigned_admin_name}} y estoy alistando su pedido. Si falta algún producto, le escribo antes de cambiarlo.» (sin nombre: «Estamos alistando su pedido…») | «Soy {{assigned_admin_name}} y estoy alistando tu pedido. Si falta algún producto, te escribo antes de cambiarlo.» |
| M-ETAPA-PREGUNTA-ENTREGA | Falta la modalidad. La respuesta la lee el asesor en la bandeja (modo humano; V2-B2) | «¿Su pedido es para domicilio o pasa a recogerlo?» Botones: `Domicilio` · `Recoger` (o responda 1 o 2) | «¿Tu pedido es para domicilio o pasas a recogerlo?» Botones: `Domicilio` · `Recoger` (o responde 1 o 2) |
| M-ETAPA-PREGUNTA-PAGO | Falta el medio de pago | «¿Cómo va a pagar: transferencia o QR, efectivo o datáfono?» | «¿Cómo vas a pagar: transferencia o QR, efectivo o datáfono?» |
| M-ETAPA-QR | Transferencia; el asesor adjunta la imagen del QR | «Le comparto el QR para el pago. Cuando haga la transferencia, por favor envíenos el comprobante por aquí.» | «Te comparto el QR para el pago. Cuando hagas la transferencia, por favor envíanos el comprobante por aquí.» |
| M-ETAPA-EFECTIVO-DOMI | Efectivo a domicilio | «Para el domicilio, por favor tenga el valor exacto: el domiciliario no lleva cambio.» | «Para el domicilio, por favor ten el valor exacto: el domiciliario no lleva cambio.» |
| M-ETAPA-PAGO-CAJA | Recoger | «Cuando venga por su pedido, lo paga en caja.» | «Cuando vengas por tu pedido, lo pagas en caja.» |
| M-ETAPA-PAGO-VERIFICADO | La persona que revisó el comprobante lo da por bueno | «Ya revisamos su transferencia. Seguimos con la entrega.» | «Ya revisamos tu transferencia. Seguimos con la entrega.» |
| M-ETAPA-LISTO-RECOGER | Pedido para recoger, empacado | «Ya puede recoger su pedido en la sede {{bva_sede}}.» | «Ya puedes recoger tu pedido en la sede {{bva_sede}}.» |
| M-ETAPA-CON-DOMICILIARIO | El asesor entregó el pedido al domiciliario | «El domiciliario ya tiene su pedido y va hacia la dirección que nos dio.» | «El domiciliario ya tiene tu pedido y va hacia la dirección que nos diste.» |
| M-ETAPA-DIA-SIGUIENTE | El pedido queda para el día siguiente | «Su pedido queda para mañana. El asesor le escribe por aquí cuando lo estemos alistando.» | «Tu pedido queda para mañana. El asesor te escribe por aquí cuando lo estemos alistando.» |

## 4. Respuestas que no dependen de una persona (a cualquier hora)

| Id | Cuándo | Usted | Tú |
|---|---|---|---|
| M-VACANTE | **Solo si CAP-04 falla** (en la v2.0 lo contesta AG-INFO).  Intención vacante, primera vez, con el campo del trato con valor (Q-10). Nunca se envía la variante del otro trato | `{{bot_texto_vacantes_usted}}` (texto vigente del negocio, escrito en «usted»; no se copia aquí) | `{{bot_texto_vacantes_tu}}` (el mismo texto, escrito en «tú») |
| M-VACANTE-SIN-DATO | **Solo si CAP-04 falla** (en la v2.0 lo contesta AG-INFO).  Vacante sin texto vigente en el campo del trato (más etiqueta `revisar-mensaje`). Sin corchetes: se puede publicar (puerta 3) | «Gracias por su interés en trabajar con nosotros. Dejamos su mensaje anotado para que el área de selección lo revise.» | «Gracias por tu interés en trabajar con nosotros. Dejamos tu mensaje anotado para que el área de selección lo revise.» |
| M-VACANTE-RECIBIDA | **Solo si CAP-04 falla** (en la v2.0 lo contesta AG-INFO).  Continuación de una vacante («ya la mandé») | «Gracias. El área de selección revisa las hojas de vida que llegan por ese medio.» | Igual |
| M-PROVEEDOR | **Solo si CAP-04 falla** (en la v2.0 lo contesta AG-INFO).  Proveedor, patrocinio, verificación, con `bot_contacto_proveedores` | «Gracias por escribirnos. Este chat atiende pedidos y consultas de clientes. Para propuestas comerciales y verificaciones escriba a {{bot_contacto_proveedores}}.» | «Gracias por escribirnos. Este chat atiende pedidos y consultas de clientes. Para propuestas comerciales y verificaciones escribe a {{bot_contacto_proveedores}}.» |
| M-PROVEEDOR-SIN-DATO | **Solo si CAP-04 falla** (en la v2.0 lo contesta AG-INFO).  Ídem sin contacto (más etiqueta `revisar-mensaje`) | «Gracias por escribirnos. Este chat atiende pedidos y consultas de clientes; dejamos su mensaje para que el área correspondiente lo revise.» | «Gracias por escribirnos. Este chat atiende pedidos y consultas de clientes; dejamos tu mensaje para que el área correspondiente lo revise.» |
| M-HORARIO | **Solo si CAP-04 falla** (en la v2.0 lo contesta AG-INFO).  Salida de P-HORARIO (no es texto fijo) | Lo redacta P-HORARIO con el trato | — |
| M-HORARIO-SIN-DATO | **Solo si CAP-04 falla** (en la v2.0 lo contesta AG-INFO).  P-HORARIO devuelve SIN_DATO o falla. La variante la fija `bva_modo`, ya calculado antes de las rutas fijas (v1.2, N-02) | Dentro (deja `bva_pregunta_pendiente = pasar_asesor`): «Un asesor le confirma el horario de esa sede. ¿Quiere que le pase con él? (responda sí o no)» Fuera (el flujo pone `pendiente-apertura` y deja la nota): «Dejé su pregunta anotada para que un asesor le confirme el horario cuando retome la atención.» | Dentro: «Un asesor te confirma el horario de esa sede. ¿Quieres que te pase con él? (responde sí o no)» Fuera: «Dejé tu pregunta anotada para que un asesor te confirme el horario cuando retome la atención.» |
| M-SEDE-PREGUNTA | Tras ubicación si «Lugares cerca de mí» no está disponible | «¿En qué sede le queda mejor recogerlo? Puede escribir el nombre.» | «¿En qué sede te queda mejor recogerlo? Puedes escribir el nombre.» |
| M-SEDE-CERCANA | Tras compartir ubicación | «La sede más cercana es {{bva_sede}}. ¿Lo dejamos para esa sede?» | Igual |
| M-BAJA | Pide no recibir más. El flujo pone `no-contactar` y `permiso_ofertas` = no (Q-02) | «Listo, no le enviaremos ofertas ni publicidad. Seguimos atendiendo sus pedidos por aquí cuando quiera.» | «Listo, no te enviaremos ofertas ni publicidad. Seguimos atendiendo tus pedidos por aquí cuando quieras.» |
| M-OTRO-CLIENTE | Pide datos de otra persona | «Por seguridad no puedo compartir información de otras personas. Si se trata de una compra a nombre de una empresa, un asesor le indica cómo solicitarlo por un canal formal.» | «Por seguridad no puedo compartir información de otras personas. Si se trata de una compra a nombre de una empresa, un asesor te indica cómo solicitarlo por un canal formal.» |
| M-OTRO-CLIENTE-INSISTE | Insiste (intención anterior otro_cliente). Deja `bva_pregunta_pendiente = pasar_asesor` (v1.2, N-01, N-16) | «Entiendo, pero no puedo dar datos de otra persona, aunque sea usted quien paga. Si necesita una copia de una factura a su nombre, ¿quiere que le pase con un asesor para que le indique cómo pedirla? (responda sí o no)» | «Entiendo, pero no puedo dar datos de otra persona, aunque seas tú quien paga. Si necesitas una copia de una factura a tu nombre, ¿quieres que te pase con un asesor para que te indique cómo pedirla? (responde sí o no)» |
| M-AUDIO-NO | No se pudo transcribir un audio | «No pude escuchar bien su audio. ¿Me lo escribe, por favor? Si prefiere, le paso con un asesor.» | «No pude escuchar bien tu audio. ¿Me lo escribes, por favor? Si prefieres, te paso con un asesor.» |
| M-ADJUNTO-NO-LEGIBLE | Video, archivo, sticker o imagen ilegible | «No puedo ver ese archivo. ¿Me escribe lo que necesita?» | «No puedo ver ese archivo. ¿Me escribes lo que necesitas?» |
| M-GUARDAR-LISTA | BVA-CERRAR, con todas sus condiciones (excepción declarada a R-15), entre ellas `bot_lo_de_siempre_activo` = si (Q-06) | «¿Le guardo esta lista para que la próxima vez pueda repetirla con un toque?» Botones: `Sí, guárdela` · `No` (o responda 1 o 2) | «¿Guardo esta lista para que la próxima vez puedas repetirla con un toque?» Botones: `Sí, guárdala` · `No` (o responde 1 o 2) |
| M-GUARDAR-SI | Respondió sí | «Listo, la guardé. Cuando quiera repetirla, solo escríbanos.» | «Listo, la guardé. Cuando quieras repetirla, solo escríbenos.» |
| M-GUARDAR-NO | Respondió no | «Entendido, no la guardo.» | Igual |
| M-ENTENDIDO | Respondió «no» a una oferta de asesor (`pasar_asesor`) (v1.2, N-16) | «Entendido. Aquí estamos si necesita algo más.» | «Entendido. Aquí estamos si necesitas algo más.» |
| M-PERMISO-OFERTAS | BVA-CERRAR, solo si ya se respondió (o no) M-GUARDAR-LISTA en una conversación anterior, sin `no-contactar`, dentro de la ventana y una vez en la vida del contacto (excepción declarada a R-15; plan B5/T9; v1.3). Solo sale con `bot_permiso_ofertas_activo` = si, interruptor en «no» por defecto que Henry pasa a «si» con las decisiones 6 y 14 de `../propuesta.md` §9 (tratamiento de datos y política de contacto); con ellas se revisa el texto, que hoy no fija ninguna frecuencia (Q-06) | «Una última pregunta: si más adelante enviamos por este chat ofertas de los productos que usted suele pedir, ¿le gustaría recibirlas? Puede pedir que paren cuando quiera. (responda sí o no)» | «Una última pregunta: si más adelante enviamos por este chat ofertas de los productos que sueles pedir, ¿te gustaría recibirlas? Puedes pedir que paren cuando quieras. (responde sí o no)» |
| M-PERMISO-SI | Respondió sí a M-PERMISO-OFERTAS. No promete ningún envío (enviar exige nivel 3) | «Listo, quedó anotado. Puede cambiarlo cuando quiera escribiendo «no quiero ofertas».» | «Listo, quedó anotado. Puedes cambiarlo cuando quieras escribiendo «no quiero ofertas».» |
| M-PERMISO-NO | Respondió no | «Entendido, no le enviaremos ofertas. Seguimos atendiendo sus pedidos por aquí.» | «Entendido, no te enviaremos ofertas. Seguimos atendiendo tus pedidos por aquí.» |

## 5. Nota interna sin IA (M-NOTA-SIN-IA)

```
PEDIDO / SOLICITUD (bot) · Modo: {{bva_modo}}
Motivo: {{bva_motivo_paso}}
Pide: {{bva_productos}}
Si «Pide» está vacío: ver el historial de la conversación
{{bva_modalidad}} · Barrio: {{bva_barrio}} · Sede: {{bva_sede}} · Pago: {{bva_pago}} · Cuándo: {{bva_cuando}}
Ficha: {{decl_modalidad}} · Barrio: {{decl_zona}} · Sede: {{decl_sede_preferida}} · Pago: {{decl_pago_habitual}}
Sustitutos: {{decl_acepta_sustitutos}} · Pedidos anteriores: {{obs_pedidos_solicitados}} · Contacto: {{pref_contacto}}
Falta: {{bva_falta}}
```

La nota sin IA **no copia** el último mensaje del cliente (`{{last_input}}`): podía llevar una condición de salud o un documento (D-17, CP-56). Solo lleva campos que el flujo ya escribió y la ficha; para el resto, el asesor lee el historial.

## 6. Respuestas guardadas del asesor (solo texto local hasta publicar; L-59)

| Id | Uso | Texto |
|---|---|---|
| RG-APERTURA | **Sustituida en v1.3.1 por M-TOMA** (§3b), que envía BVA-TOMAR con el nombre del asesor y confirma la entrega (decisión 11; V6-02). El asesor ya no escribe un saludo propio: su primer mensaje va al asunto (RG-CONFIRMACION, RG-SUSTITUTO…) | — |
| RG-CONFIRMACION | Confirmar el pedido en un solo mensaje | T8 del plan: productos con valor, subtotal, domicilio, total, pago, entrega y «¿Lo confirmamos?» |
| RG-SUSTITUTO | Falta un producto | «No tenemos {producto} hoy. Tenemos {alternativa} a {precio}. ¿Se lo cambio?» (L-16) |
| RG-ENTREGADO | Solo después de la entrega | «Su pedido fue entregado. Gracias por comprar en Mi Futuro.» (L-22: el agradecimiento por la compra va solo aquí) |
| RG-SATISFACCION | Opcional, después de la entrega (plan B7/T12, v1.3). La envía el **asesor**, no el bot: así no es un mensaje no solicitado del bot ni cuenta como su pregunta por conversación. Si la nota es 3 o menos, el asesor avisa al supervisor a mano | «¿Cómo le fue con su pedido de hoy? Responda del 1 al 5 (1 = mal, 5 = excelente).» |

Al terminar la atención el asesor ejecuta **BVA-CERRAR**, que devuelve la conversación al bot (D-01).

## 7. Plantilla fuera de la ventana de 24 h

Ver `plantillas-whatsapp.md`. El bot **no** envía ninguna en v1.

## 8. Revisión G1 (v1.2)

Se revisaron con un script todos los textos entre comillas de las tablas §1-§4 y §6 (variantes «usted» y «tú») contra la lista de G1 (`../e2e/escenarios.json`, criterios globales): «Cuéntanos qué necesitas», «seguimos fuera», «vuelve a escribirnos», «confirmado», «pagado», «pago recibido», «recibimos tu pago», «va en camino», «ya salió», «gracias por su compra». Resultado: **0 apariciones** (la única estaba en M-OTRO-CLIENTE-INSISTE v1.1). Las palabras solo aparecen en la cabecera de este archivo, que las enumera como prohibidas. Las respuestas a preguntas fijas se leen por texto entero normalizado (`flujos.json`, convenciones «normalizar»): por eso los mensajes con pregunta piden «responda sí o no».

## 8b. Revisión G1 de los mensajes nuevos (v2.0)

Los textos de §3c no contienen «Cuéntanos qué necesitas», «seguimos fuera», «vuelve a escribirnos», «confirmado», «pagado», «pago recibido», «recibimos tu pago», «va en camino», «ya salió» ni «gracias por su compra»; lo comprueba el script de validación del paquete. «Gracias por comprar» solo va en RG-ENTREGADO, tras la entrega (L-22).

## 9. Textos de una sola variante para los flujos de la cuenta (v2.1, 2026-11-23)

> Escritos por Claude a pedido de Henry («mejor tú los textos», 2026-11-23). Sustituyen en la construcción de la carpeta `PRUEBAS-BVA-2026-11` a las parejas usted/tú de §1-§4 y §3b-§3c en los mensajes que envía **un flujo** (no un agente). Motivo: con dos variantes, cada mensaje necesita una condición sobre `pref_trato`, y un error en esa condición produce el fallo que se vio en R-03 (trato mezclado). Estos textos no usan «usted» ni «tú»: valen para cualquier cliente. Los agentes siguen escribiendo en el trato del cliente (regla de trato de `agentes.md`). Se mantienen las reglas de la cabecera: nada de «confirmado», «pagado», «va en camino», «gracias por su compra» (salvo RG-ENTREGADO), «Cuéntanos qué necesitas», «seguimos fuera», «vuelve a escribirnos»; ninguno promete tiempos, precios ni existencias.

| Id | Texto único |
|---|---|
| M-BIENVENIDA | «¡Hola! Bienvenido al Supermercado Mi Futuro 🛒 Soy el asistente virtual. Anoto pedidos para domicilio o para recoger, y un asesor confirma la disponibilidad y el total. ¿Qué productos van hoy?» |
| M-DE-NADA | «Con gusto. Aquí estamos para lo que haga falta.» |
| M-FUERA | «Hola, ahora estamos fuera del horario de atención por chat. El pedido se puede dejar aquí: productos y cantidades, y si es a domicilio (con el barrio) o para recoger (con la sede). Un asesor lo revisa cuando retome la atención.» |
| M-PENDIENTE-FUERA | «Estamos fuera del horario de atención por chat. La solicitud queda pendiente y un asesor la revisa cuando retome la atención.» |
| M-LLAMADA-FUERA | «Estamos fuera del horario de atención por chat. Por este medio no se pueden hacer llamadas; queda anotado que se prefiere una llamada y la solicitud queda pendiente para un asesor.» |
| M-FALLO-FUERA | «Estamos fuera del horario de atención por chat. Hubo un problema para leer el mensaje, pero quedó anotado para un asesor.» |
| M-PASO-ASESOR | «Listo, la conversación pasa a un asesor, que sigue por este mismo chat. Lo que ya se anotó queda a la vista, así que no hace falta repetirlo.» |
| M-PASO-PEDIDO | «Listo, el pedido quedó *solicitado*. Un asesor lo revisa y confirma por aquí la disponibilidad, el total y la entrega.» |
| M-PASO-QUEJA | «Lamentamos lo ocurrido. La conversación pasa ahora a un asesor para revisarlo.» |
| M-LLAMADA | «Por este medio no se pueden hacer llamadas; queda anotado que se prefiere una llamada y la conversación pasa a un asesor.» |
| M-FALLO | «Hubo un problema para leer el mensaje. La conversación pasa a un asesor para no hacer esperar.» |
| M-BAJA | «Listo, este número no recibirá ofertas ni publicidad. Los pedidos se siguen atendiendo por aquí.» |
| M-OTRO-CLIENTE | «Por seguridad no compartimos información de otras personas ni de sus pedidos. Si hay algo propio por pedir o consultar, aquí seguimos.» |
| M-TOMA | «Hola, soy {{assigned_admin_name}}, asesor del Supermercado Mi Futuro, y desde ahora sigo con la atención. Ya leí lo anotado: {{bva_productos}}{{bva_entrega_texto}}.» |
| M-TOMA-CORTO | «Hola, soy {{assigned_admin_name}}, asesor del Supermercado Mi Futuro, y desde ahora sigo con la atención. Ya leí lo que nos escribieron.» |
| M-ETAPA-REVISADO | «Listo, el pedido ya está revisado con los precios de hoy. Pasa a alistamiento y por aquí avisamos cuando esté para entregar.» |
| M-ETAPA-ALISTANDO | «Estamos alistando el pedido. Si falta algún producto, escribimos antes de cambiarlo.» |
| M-ETAPA-PREGUNTA-ENTREGA | «¿El pedido es para domicilio o para recoger en la sede? Basta con responder «domicilio» o «recoger».» |
| M-ETAPA-PREGUNTA-PAGO | «¿Cuál es el medio de pago: transferencia o QR, efectivo o datáfono?» |
| M-ETAPA-PAGO-VERIFICADO | «Ya revisamos la transferencia. Seguimos con la entrega.» |
| M-ETAPA-LISTO-RECOGER | «El pedido ya se puede recoger en la sede {{bva_sede}}.» |
| M-ETAPA-CON-DOMICILIARIO | «El pedido ya está con el domiciliario, rumbo al barrio indicado.» |
| M-ETAPA-DIA-SIGUIENTE | «El pedido queda para mañana. El asesor escribe por aquí cuando lo estemos alistando.» |
| RG-ENTREGADO | «El pedido figura como entregado. Gracias por comprar en Mi Futuro.» |
| M-AUDIO-NO | «No se pudo escuchar bien el audio. ¿Se puede escribir el mensaje, por favor?» (2026-11-24) |
| M-ADJUNTO-NO-LEGIBLE | «No se puede ver ese archivo por aquí. ¿Se puede escribir lo que se necesita?» (2026-11-24) |
| M-FUERA-RECORDATORIO | «Hola. El pedido o la consulta se puede dejar aquí y queda anotado para un asesor.» (2026-11-24; saludo fuera de horario con aviso en las últimas 6 h) |
| M-PENDIENTE-FUERA-CORTO | «La solicitud queda pendiente y un asesor la revisa cuando retome la atención.» (2026-11-24; M-PENDIENTE-FUERA sin la frase de horario, si hubo aviso en las últimas 6 h) |

Simplificaciones de esta construcción (documentadas en `evaluaciones/2026-11-20-bot-ventas-atencion-v2/construccion-2026-11-23.md`): el aviso cada 6 h (`fecha_ultimo_aviso`) no se construye todavía, porque la comparación de fechas en condiciones está por comprobar (C-2); por eso los avisos fuera de horario llevan siempre la frase «Estamos fuera del horario de atención por chat».
