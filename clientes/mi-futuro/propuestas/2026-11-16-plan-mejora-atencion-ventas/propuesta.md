# Plan de mejora del chatbot de Mi Futuro: atender mejor, vender más y conocer al cliente

> Cliente: `mi-futuro` · cuenta de LucidBot 1207246 · 2026-11-16 · Estado: **propuesto**. Nada de esto está aplicado ni probado en la cuenta.
> Encargo de Henry (2026-11-16): plan aplicable, con criterio de servicio al cliente y ventas en supermercados, usando el conocimiento de LucidBot, n8n y las herramientas del proyecto.
> Textos propuestos: `cambios/textos-propuestos.md` · Ficha del cliente: `cambios/perfil-cliente.md` · Casos: `casos-prueba.json`.
> Versión 3, corregida según `evaluaciones/2026-11-16-plan-mejora/resultado.json` y `resultado-2.json`.

## 0. Resumen

El chatbot hoy **saluda y deriva**: en la muestra de 200 conversaciones resolvió solo 6, todas de vacantes. El plan no busca reemplazar a los asesores, sino que el bot haga tres trabajos que hoy no hace:

1. **Tomar el pedido completo** (productos, sede o domicilio, pago) para que el asesor solo confirme.
2. **Recordar al cliente**: su sede, cómo recibe, cómo paga y qué suele pedir.
3. **Volver a hablarle con algo que le sirva**: su pedido habitual, un sustituto, una oferta de lo que compra.

Va en cuatro etapas, en este orden, porque cada una necesita la anterior:

| Etapa | Qué logra | Depende de |
|---|---|---|
| **1. Atender bien** | Que ningún pedido se pierda ni reciba «Cuéntanos qué necesitas» | Reglas del negocio (§5) y pruebas de P-2/P-3 |
| **2. Conocer al cliente** | Ficha de cada cliente y registro de cada pedido | Etapa 1; decisión de tratamiento de datos |
| **3. Vender más** | Pedido habitual, sustitutos, ofertas por gusto, recompra | Etapa 2; consentimiento (opt-in); nivel 3 |
| **4. Integrar** | Compras reales de SIESA, alertas y medición con n8n | Accesos a SIESA y n8n |

**Lo que se puede hacer ya, sin autorizaciones nuevas, es solo diseño local**: textos, ficha, casos y simulaciones fuera de la cuenta. Construir algo en la carpeta de pruebas necesita más:

- Cada campo, etiqueta, equipo, flujo, respuesta guardada, tablero, secuencia, disparador, plantilla o agente de prueba debe declararse en `recursos_sandbox` de `politica.json`, con prefijo `PRUEBA-`, y en una ampliación de la decisión 0017. Hoy solo está declarada la carpeta 20150, y la 0017 excluye expresamente campos, etiquetas, grupos y el agente de producción. Algunos de esos recursos son visibles para los asesores reales en cuanto existen (por ejemplo, las respuestas guardadas): se crean con prefijo `PRUEBA-` y Henry avisa al equipo.
- Las acciones con IA necesitan la decisión de Henry sobre el gasto de IA, que sigue abierta.
- Las acciones hechas con el navegador no pasan por `politica.py`: la única barrera es este procedimiento, así que no se construye nada que no esté declarado.

**Lo que no se puede todavía**: enviar ofertas o recordatorios (C4 a C6). No consta el consentimiento de ningún contacto, y la política del proyecto prohíbe campañas y envíos antes del nivel 3.

## 1. De dónde sale (evidencia)

| Dato | Valor | Fuente y alcance |
|---|---|---|
| Conversaciones resueltas solo por el bot | 6 de 200 (3 %), todas vacantes | `auditorias/2026-10-31-consolidado-200.md` §2 |
| Respuesta genérica ante una petición explícita | 45 de 200 (22,5 %) | Ídem, C-2. El bloque 1 la midió con otro criterio («fuera de contexto») |
| Solicitudes concretas fuera de horario sin seguimiento observado | 21 de 40 | Ídem, C-4 y §2.1. No prueba que nunca se atendieran |
| Posible oportunidad de venta perdida | 24 de 120 (20 %) | Ídem §2. **Solo bloques 5 a 10; no se extrapola a 200** |
| Pedido no concretado con evidencia explícita | 6 de 200 | Ídem §2. En 2 de los 6 no consta pérdida para el negocio |
| Faltantes con alternativa solo a veces | Muy frecuente (7 de 20 en un bloque) | Ídem, C-9 |
| Clientes de negocio sin ruta propia | Al menos 12 | Ídem, C-12 |
| Agente de ventas escrito para tienda en línea con transportadora | Observado | `auditorias/2026-10-30-auditoria-tecnica.md` H1 |
| Mensajes de todo el historial (2025-11-20 a 2026-11-15) | «bot» 35.397 · «human» 55.272 (61,0 %) | Reportes, 2026-11-15. Cifra del panel, de contraste; el panel no define qué cuenta como «human» |
| Conversaciones movidas a una persona | 704 en septiembre · 736 en octubre | Ídem |
| Contactos | 6.742 según la tarjeta; 6.738 según la serie por día (diferencia de 4 sin explicar) | Ídem |
| Contactos nuevos por mes | Entre 205 y 209 de agosto a octubre; entre 205 y 542 en los meses completos del último año | Ídem |

Límites: la muestra de 200 **no es representativa** y describe solo octubre. La línea base definitiva saldrá de la auditoría trimestral (`auditorias/2026-11/`), que está en F0. **Ninguna meta de este plan es un resultado estimado**: se fijan después de la línea base.

## 2. Criterio de supermercado (por qué estas acciones)

- **El cliente de supermercado compra seguido y casi siempre lo mismo.** La venta que más crece no es la primera, sino la recompra y el tamaño de la canasta. Por eso «lo de siempre» y los sustitutos van antes que las campañas.
- **El pedido por chat es una lista.** Si el cliente manda la lista y recibe una pregunta genérica, se va. La primera respuesta debe demostrar que se leyó la lista.
- **Un faltante sin alternativa es una venta menor.** Ofrecer el sustituto es la acción de venta más barata que existe.
- **La oferta que gusta es la de lo que ya se compra.** Para eso hay que saber qué compra cada quien; primero por lo que pide en el chat y después por la factura.
- **El bot no promete lo que no sabe.** No confirma existencias, precios, pagos ni tiempos mientras no los lea de una fuente autorizada. Hoy no tiene ninguna comprobada.
- **Sin permiso no hay oferta.** En WhatsApp, un cliente molesto bloquea, y eso baja la calificación del número con el que se atiende a todos.

Estos criterios son juicio profesional, no hallazgos. Las acciones que solo se apoyan en ellos van marcadas como «oportunidad por validar» en la columna Origen.

## 3. Acciones

Convenciones:
- **Origen**: el hallazgo de la auditoría que motiva la acción (C-n del consolidado, H-n de la auditoría técnica) o «oportunidad por validar», con el frente de `perfil.md` al que responde. Una oportunidad por validar no tiene evidencia propia: se confirma o se descarta con la línea base.
- **Estado de la capacidad**: «documentada» (centro de ayuda o API de LucidBot), «video» (vista en videos del fabricante), «por comprobar» (sin evidencia; lleva alternativa).
- En esta cuenta solo se han probado dos condiciones, y solo en lo básico: «Conversación transferida a humano», que demuestra que el bot está apagado en esa conversación y no que un asesor atienda, e «Interactuado en las últimas 24h», de la que no se sabe qué actividad cuenta.
- Citas de conocimiento con ruta base `conocimiento/lucidbot/`; `PROC` = `procedimientos/lucidbot.md`, `SINT` = `sintesis-plataforma-api-crm.md`.

### Etapa 1 · Atender bien

| ID | Origen | Cambio | Dónde y con qué | Estado de la capacidad y alternativa | Métrica |
|---|---|---|---|---|---|
| **A1** | C-2 (45 de 200) | Reconocer la intención antes de responder: pedido, consulta de precio o existencia, asesor, vacante, proveedor u otro. Si hay pedido o lista, acusar recibo con lo leído y pasar a un asesor | Clasificador de IA en el flujo de entrada (diseño de P-3, `propuestas/2026-11-04-alternativa-sencilla-p2-p3.md`) | Acción de IA con salida a campo: por comprobar. **Alternativa sin IA:** condiciones por palabras («kilo», «libra», cifras, «asesor», «vacante») y paso directo al asesor, sin resumen | % de respuestas genéricas ante petición explícita |
| **A2** | C-3 | Una bienvenida por conversación activa; el bot calla cuando la conversación está en modo humano | Regla de 24 h y condición de modo humano (P-3) | Condición de modo humano: probada en lo básico. Regla de 24 h con campo propio: por comprobar; **alternativa:** la condición nativa de 24 h, si las pruebas del bloque B la validan | Conversaciones con respuesta duplicada |
| **A3** | C-4, C-5 | El aviso de fuera de horario pide dejar el pedido completo. La conversación queda con la etiqueta `pendiente-apertura` y su contenido, y se revisa primero al abrir. El aviso no sigue activo dentro del horario | Flujo de fuera de horario, etiqueta y equipo de apertura (P-2) | Etiquetas desde flujo: documentada (`PROC:725`). Asignación a un equipo: `PROC:563`. No archivar sin atender: por comprobar; **alternativa:** si el archivo no se puede impedir, la etiqueta se conserva y al abrir se filtra la bandeja por ella | % de solicitudes fuera de horario retomadas al abrir |
| **A4** | C-6, C-7 | Una sola fuente de horarios, por sede y por concepto (tienda, pedidos por chat, domicilios). Sede más cercana por ubicación | Campos del bot para los horarios; «Lugares cerca de mí» para la sede | Campos del bot: documentada (`PROC:715`). Lugares cerca de mí: documentada (`cobertura-2026-10-27.md:121`) | Consultas de horario resueltas sin asesor |
| **A5** | H1, H2, H3 | Agente de pedidos de supermercado: sede o domicilio, pago local, tres estados del pedido, paso a asesor. Se prueba con un **agente de prueba**, nunca con el de producción | `propuestas/2026-10-30-agente-ventas-supermercado.md` (borrador, 20 casos sin ejecutar) | Prompt del agente: video (`PROC:388`). Herramienta de paso a humano: video (`PROC:412`) | % de pedidos que llegan al asesor con sede, modalidad y pago ya dichos |
| **A6** | C-10, C-11, C-15 | Un solo mensaje de confirmación con productos, total, domicilio y pago, que **escribe el asesor** con una respuesta guardada. «Gracias por su compra» solo después de la entrega | Respuestas guardadas con «/» | Documentada (`PROC:631`) | Pedidos con confirmación completa |
| **A7** | C-12, C-14 | Ruta propia para clientes de negocio: se identifica el tipo y se asigna al equipo de ventas institucionales con aviso. Respuestas fijas para vacantes (también de noche), proveedores y patrocinios | Equipo de bandeja, etiqueta y aviso al administrador | Aviso por correo: documentada; por plantilla de WhatsApp: video (`PROC:599`). Equipos: existen en la cuenta (9), pero cómo se crean no se vio en el material (`PROC:564`); los crea Henry en Ajustes | Tiempo hasta la primera respuesta a un cliente de negocio |
| **A8** | C-4 (al abrir, el asesor «solo se presenta») y C-2. Que el asesor repregunte es **oportunidad por validar** | Resumen del pedido antes del traspaso, en nota interna: qué pidió, sede, modalidad, pago y qué falta | Resumen de IA y notas | Video (`PROC:611`). **Alternativa sin IA:** nota con los campos ya capturados | Asesores que responden sobre el pedido en su primer mensaje |
| **A9** | H4, H5, H6 | Inventario de dependencias (lectura), y después archivar sin borrar lo que no se usa y dejar un calendario de festivos mantenible | Panel. **Archivar es un cambio en producción**: nivel 3, lo ejecuta Henry | Aplicación manual | Flujos activos sin uso |

A1, A2 y A3 son P-2/P-3, ya diseñados y con el plan de pruebas en `propuestas/2026-11-08-construccion-p2p3-carpeta.md`. Están en pausa y esperan la intervención de Henry de su §12.

### Etapa 2 · Conocer al cliente

La ficha completa, campo por campo, está en `cambios/perfil-cliente.md`. Tiene tres fuentes, de menor a mayor confianza:

- **Declarado**: lo que el cliente dice una vez (sede, cómo recibe, cómo paga, si es para el hogar o para un negocio).
- **Observado**: lo que se deduce de sus pedidos en el chat (qué categorías pide, cada cuánto, si acepta sustitutos).
- **Verificado**: lo que factura SIESA. Es lo único que cuenta como compra (`docs/modelo-comercial.md`). Hoy no hay acceso.

| ID | Origen | Cambio | Dónde y con qué | Estado de la capacidad y alternativa | Métrica |
|---|---|---|---|---|---|
| **B1** | C-1 (todo depende del asesor). Que cada conversación empiece de cero es oportunidad por validar. Frente 5 de `perfil.md` | Campos y etiquetas de perfil con nombre y tipo fijos, en una carpeta propia | Campos personalizados y etiquetas | Documentada (`SINT:159`) | % de contactos activos con sede y modalidad |
| **B2** | Oportunidad por validar (frente 5) | **Perfil progresivo**: como máximo una pregunta que no sea del pedido por conversación, y nunca dos veces. Cuentan como tal las de perfil, el permiso de ofertas (T9) y el permiso para guardar la lista (T11 b); si coinciden, va primero la que sirve al pedido en curso y las otras esperan | Preguntas del flujo que guardan en campo | Documentada (`PROC:262`) | Campos de perfil llenos por contacto |
| **B3** | Oportunidad por validar (frente 5). Apoyo: C-17, los recurrentes ya reciben buen trato cuando el asesor los conoce | Al cerrar un pedido, guardar las categorías pedidas, la modalidad, el pago y la fecha. Solo lo dicho en la conversación; nada sensible | Disparador de IA con «¿Qué datos recopilar?», o flujo con IA que devuelve JSON | Documentada (`PROC:399`) y video (`PROC:439`). Riesgo conocido: dato en el campo equivocado (`PROC:403`). **Alternativa sin IA:** el asesor marca las categorías con etiquetas al confirmar | Pedidos con categorías registradas; error de campo en una revisión de 30 |
| **B4** | Oportunidad por validar (frentes 7 y 12): hoy no se puede medir cuántos intereses llegan a pedido | Tablero de pedidos: interés → pedido solicitado → confirmado por el asesor → pago confirmado por el asesor → entregado. El flujo crea la tarjeta y la lleva hasta «pedido solicitado». **De ahí en adelante la mueve el asesor a mano**, porque sus mensajes no pasan por ningún flujo. La compra verificada no se marca aquí | CRM nativo. Antes hay que decidir si el CRM es el de LucidBot o uno externo (U7) | Agregar y mover desde el flujo: video (`PROC:737`). Límite: con varias oportunidades en un pipeline, las acciones afectan a la última (`PROC:740`). **Alternativa:** el asesor pone una etiqueta y una regla mueve la tarjeta (`PROC:493`) | Conversión interés → pedido solicitado |
| **B5** | U10: no consta el permiso de ningún contacto. Frente 11 | Pedir el permiso dentro de una conversación de servicio, con texto claro, y guardar sí o no, fecha y origen. Baja disponible en cada envío | Campos de permiso, etiqueta `no-contactar` y exclusión en los filtros | En el material no consta un ajuste nativo de permiso. Exclusión con etiqueta y filtros: documentada (`PROC:852`). Disparador «Baja del bot»: documentada (`SINT:246`); no es una palabra clave. Que una frase inicie un flujo está documentado (`PROC:473`), con un riesgo conocido de coincidencias no deseadas (`PROC:475`); que funcione con «BAJA» en esta cuenta está por comprobar. **Alternativa:** un botón «No recibir más» en cada plantilla, que inicia el flujo de baja (`PROC:790`) | % de contactos activos con permiso vigente |
| **B6** | Oportunidad por validar (frentes 5 y 12) | Registrar cada pedido solicitado en una hoja: fecha, seudónimo del contacto, sede, modalidad, categorías y valor informado por el asesor | En la cuenta existe el flujo «Subir pedido Google Sheet», sin revisar. Se revisa antes de reutilizarlo | Escritura en Google Sheets: documentada (`PROC:891`). El flujo existente: por comprobar; **alternativa:** registro semanal por exportación de contactos (`PROC:749`) | Pedidos registrados frente a conversaciones con pedido |
| **B7** | Oportunidad por validar (frente 10). Apoyo: C-15, cierres incoherentes | Una pregunta después de la entrega: del 1 al 5, y por qué si es 3 o menos. Las notas bajas avisan al supervisor | Flujo con pregunta de tipo Número y registro en hoja | No hay encuesta de satisfacción nativa en el material. Pregunta de tipo Número: documentada (`PROC:262`); registro en hoja: documentada (`PROC:891`). El flujo completo: por comprobar; **alternativa:** el asesor pregunta con una respuesta guardada | Satisfacción media y % de respuesta |

### Etapa 3 · Vender más

Todas respetan tres límites:
- El bot no afirma precio ni existencia: los confirma el asesor.
- **Nada saliente se envía sin permiso vigente (B5), sin nivel 3 y sin la autorización de Henry para cada campaña.**
- **Tope único de contacto:** como máximo un mensaje no solicitado por contacto cada 7 días, sumando ofertas (C4), recordatorios (C5) y mensajes a quien lleva tiempo sin pedir. C6 queda fuera del tope y no exige el permiso de ofertas, porque no es una oferta: es el seguimiento de un pedido que el propio cliente dejó abierto, dentro de su ventana de 24 h. Es un solo mensaje y no lleva promoción. Un contacto sin fecha de último envío se trata como nunca contactado.

| ID | Origen | Cambio | Dónde y con qué | Estado de la capacidad y alternativa | Métrica |
|---|---|---|---|---|---|
| **C1** | C-17 (recurrentes) y oportunidad por validar (frente 9) | **«Lo de siempre»**: al cliente con pedidos anteriores se le pregunta si quiere repetir su último pedido. La lista solo se muestra si él lo pide, y solo se guarda si él aceptó que se guardara | Campo de último pedido y botones | Botones (hasta 3): documentados para contenido dinámico (`SINT:210`); en un mensaje normal de flujo, por comprobar; **alternativa:** responder con 1, 2 o 3 | % de recurrentes que usan el pedido habitual; tiempo hasta pedido solicitado |
| **C2** | C-9 | Preguntar una vez si acepta sustitutos y guardarlo. Pauta para el asesor: ante un faltante, siempre una alternativa concreta antes de cerrar | Campo «acepta sustitutos» (`SINT:159`) y respuesta guardada (`PROC:631`) | Documentada | Faltantes con alternativa ofrecida; % aceptado |
| **C3** | Oportunidad por validar (frente 4). Apoyo: C-17, «promociones informadas» por los asesores | Una sola sugerencia en la confirmación, relacionada con lo pedido o con la promoción vigente de una categoría que el cliente compra | La promoción vigente vive en un campo del bot que actualiza el negocio; la elige el flujo según las categorías del cliente | Campos del bot: documentada. Elegir por categoría con condiciones: por comprobar; **alternativa:** una sola promoción de la semana, igual para todos, en la respuesta guardada del asesor | % de pedidos con sugerencia aceptada (lo marca el asesor) |
| **C4** | Oportunidad por validar (frente 11) | Difusión segmentada: a quien dio permiso y pide esa categoría, la oferta de esa categoría, dentro del tope único. Quien no responde a tres seguidas queda en pausa 30 días (etiqueta `oferta-pausada`) | Mensajes masivos con filtros por etiqueta y campo; plantilla de Marketing. El tope necesita el campo `contacto_ultimo_envio` (fecha), que escribe cada flujo de envío, y un contador de ofertas sin respuesta | Difusión por filtros y plantillas: documentada (`PROC:827`, `PROC:793`). Coste por plantilla: cifra de un video, **sin verificar** (`PROC:873`). Filtrar por «fecha anterior a hace 7 días» y contar ofertas sin respuesta: por comprobar; **alternativa:** la lista de cada envío se prepara fuera, en la hoja de B6, y se marca con una etiqueta de un solo uso | Tasa de lectura y de respuesta; pedidos solicitados en 48 h; bajas |
| **C5** | Oportunidad por validar (frente 9) | Recordatorio según el ritmo de cada cliente (semanal, quincenal o mensual), con la pregunta de si quiere repetir su pedido. Un recordatorio por ciclo, dentro del tope único | Secuencia con plantilla o disparador por fecha | Video (`videos/fichas/2026-10-25-I5yEgCuYJiU.md:33`; `PROC:493`) | % de recordatorios que terminan en pedido solicitado |
| **C6** | Oportunidad por validar. Apoyo: «pedido no concretado con evidencia explícita», 6 de 200; en 2 de ellos no consta pérdida | Un único mensaje dentro de la ventana de 24 h si el cliente dejó un pedido sin terminar; después, silencio | Secuencia de inactividad | Documentada (`PROC:853`): el material recomienda 2 o 3 mensajes como máximo; aquí, 1 | Pedidos retomados |
| **C7** | C-12 | Cliente de negocio con vendedor asignado, lista de pedido recurrente y contacto en el horario del área | Etiqueta de tipo, asignación fija y tarjeta en el tablero | Video (`PROC:737`) | Pedidos de negocio por mes |
| **C8** | Oportunidad por validar (frentes 3 y 11): la base con permiso empieza en cero | Captar el permiso en los puntos de contacto: código QR en caja y en el domicilio, y anuncios que abren WhatsApp, cada uno con su origen registrado | QR y enlaces de entrada; campo del anuncio de origen | Documentada (`cobertura-2026-10-25.md:150`; `SINT:147`) | Permisos nuevos por semana y por origen |

**Lista de comprobación antes de cualquier envío** (la revisa Henry; si un punto falla, no se envía):
1. `python herramientas/botops/cli.py permitir mi-futuro campana` responde PERMITIDO. Hoy responde bloqueado, por la etapa del proyecto.
2. El filtro incluye `permiso_ofertas = si` y excluye `no-contactar` y `oferta-pausada`.
3. El filtro respeta el tope único de 7 días.
4. El número de receptores que muestra el panel coincide con el calculado fuera.
5. La plantilla está aprobada y lleva la opción de baja.
6. La oferta, la vigencia y las sedes vienen del negocio, por escrito.

### Etapa 4 · Integrar

| ID | Para qué | Cambio | Estado real hoy | Lo que lo desbloquea |
|---|---|---|---|---|
| **D1** | Segmentar con compras reales (frentes 5 y 6) | Consulta con nombre a SIESA, de solo lectura: compras por cliente. De ahí salen frecuencia, última compra, valor y categorías, que n8n escribe en los campos `ver_` de la ficha | Bloqueado. Existe la consulta de ejemplo `compras_cliente_por_documento`; guardia probada en local; `herramientas/botops/segmentacion.py` solo con datos sintéticos. **Falta la llave para unir el contacto del chat con el cliente de SIESA**: la consulta es por documento y la ficha no lo guarda | U6, U17, conector local (ADR 0010), reglas comerciales confirmadas (U8), nivel 3 para escribir campos y una decisión sobre la llave: teléfono, si SIESA lo tiene, o un código de cliente. El documento no se guarda en LucidBot |
| **D2** | Que el bot responda precio y existencia (H11) | Consulta de producto por solicitud externa desde el flujo, con respuesta en contenido dinámico | No existe. Hay una consulta de ejemplo de existencias, `disponibilidad_producto`; no hay ninguna de productos ni de precios. Hoy el catálogo sale de una variable que no se pudo leer | Decidir la fuente oficial del catálogo; consultas nuevas revisadas por una persona; U6 y U17 |
| **D3** | Avisar a quien alista y a quien vende (frente 8) | n8n recibe el pedido solicitado y avisa al alistador de la sede y al vendedor institucional | Diseñado (`conectores/n8n/README.md`: `alerta-pedido`); en pruebas locales con destinos simulados | Canal de alerta, que está «por definir» en `perfil.md`; acceso a n8n (H22) |
| **D4** | Medir sin depender del panel (frente 12) | Captura de eventos hacia n8n: pedido solicitado, traspaso, cierre, satisfacción | Diseñado (`docs/monitoreo.md`), no operativo | Verificar la solicitud externa en un flujo; H22 |

Sobre n8n: se desconoce qué hacen los workflows de producción de Mi Futuro. Ningún flujo revisado de LucidBot llama a n8n; lo visible son Google Sheets y MasterShop. Antes de detallar D3 y D4 hace falta la lista de workflows y sus exportaciones saneadas (H22).

**Un dato que vuelve a LucidBot desde fuera antes de la etapa 4:** `obs_ritmo` se calcula sobre la hoja de pedidos. Escribirlo en la ficha necesita una de tres vías, ninguna decidida: la API (nivel 3), la importación de contactos con ese campo (`PROC:749`; puede generar factura si se supera el plan, `PROC:750`) o que el flujo lo calcule con la diferencia entre fechas de pedidos, que está por comprobar. Mientras tanto, C5 usa un ritmo fijo que decida el negocio, y solo para contactos con dos o más pedidos solicitados: con uno solo no hay ritmo y no se recuerda (caso PM-23). La importación de contactos y la API son escrituras en la cuenta de producción: nivel 3.

## 4. Orden de trabajo

| Paso | Qué | Quién | Condición para pasar al siguiente |
|---|---|---|---|
| 0 | Decisiones del negocio (§5), línea base de la auditoría trimestral e inventario de dependencias de A9 (solo lectura) | Henry y el cliente; Claude calcula y lee | Reglas confirmadas; línea base presentada; se sabe cuál es el flujo de entrada |
| 1 | A1 a A3 en la carpeta de pruebas, con el plan ya escrito | Claude construye; Henry prueba como asesor | Intervención de §12 aplicada; casos de P-2/P-3 aprobados por evaluación independiente |
| 2 | A4 a A8 y B1 a B5 en la carpeta de pruebas, con recursos `PRUEBA-` | Claude construye lo que vive en flujos, campos y etiquetas. **Lo que se configura en Ajustes lo hace Henry**: agentes de IA y su prompt (A5), disparadores de IA (`PROC:398`) y equipos. Ajustes está prohibido para agentes y excluido por la 0017. Por eso B3 se prueba primero con la vía que no necesita Ajustes: un flujo con IA dentro de la carpeta (`PROC:439`) | Recursos declarados en `politica.json` y en la 0017; decisión de IA; casos de `casos-prueba.json` aprobados |
| 3 | Publicación de la etapa 1, de la ficha y del archivo de A9 | Henry autoriza y publica | **Todas:** decisión de tratamiento de datos (7), aprobador registrado en `politica.json` (11), instantánea de cada recurso, puertas de `docs/politica-autonomia.md` y nivel 3 |
| 4 | B6, B7, C1, C2, C3 | Ídem | Dos semanas de medición sin regresiones frente a la línea base |
| 5 | C4 a C8, solo con permisos registrados | Henry autoriza cada campaña | Lista de comprobación de §3; bajas y bloqueos bajo el umbral que fije Henry |
| 6 | D1 a D4 | Depende de los accesos | — |

No se dan fechas: los pasos 1 a 3 dependen de sesiones con Henry y de respuestas del cliente que hoy no tienen fecha.

**Condición para las «oportunidades por validar».** Una acción con ese origen solo entra en su paso si la línea base de la auditoría trimestral registra el problema que la motiva, con su cifra. Si no lo registra, la acción se descarta o se aplaza, y se anota. Hasta entonces esas acciones se diseñan y se prueban, pero no se publican. Las acciones con hallazgo (C-n o H-n) no dependen de esta condición.

**Tratamiento de datos e IA.** A1, A8 y B3 hacen que una IA lea mensajes reales de clientes y, en B3, que guarde datos derivados. La regla vigente de `tratamiento-datos-pendiente.md` es «solo datos sintéticos» fuera de la auditoría autorizada. Por eso esas tres acciones se prueban solo con mensajes sintéticos del contacto de prueba, y no se publican sin la decisión 7.

## 5. Decisiones y datos que faltan

**Del negocio** (sin esto, los textos no se pueden cerrar):
1. Horarios por sede, separando tienda, pedidos por chat y domicilios; lista real de sedes, incluidas Mayales y La Esperanza.
2. Tarifa del domicilio y su regla; pedido mínimo, si existe.
3. Medios de pago por modalidad; cómo funciona el «crédito Mi Futuro».
4. Fuente oficial del catálogo, de los precios y de las promociones, y quién la actualiza.
5. Qué categorías usa el negocio para clasificar productos, y cuáles no deben guardarse por ser sensibles (por ejemplo, droguería).
6. Quién atiende a clientes de negocio y en qué horario.

**De Henry:**
7. Tratamiento de datos: si las finalidades autorizadas cubren perfil, segmentación, ofertas y lectura de mensajes por IA (`tratamiento-datos-pendiente.md`).
8. Política de contacto y texto del permiso (U10).
9. Intervención de §12 del documento de construcción de P-2/P-3 y decisión sobre el gasto de IA.
10. Accesos: U6 y U17 (SIESA), H22 (n8n). CRM de LucidBot o externo (U7). Canal de las alertas.
11. Aprobador de publicaciones: `politica.json` tiene la lista vacía.
12. Llave para unir el contacto del chat con el cliente de SIESA (D1).

## 6. Riesgos

| Riesgo | Cómo se controla |
|---|---|
| El bot afirma un precio, una existencia o un plazo que no es | Regla de oro del agente (A5); el asesor confirma; casos adversos en las pruebas |
| La IA guarda un dato en el campo equivocado o un dato sensible | Lista cerrada de campos, revisión de 30 fichas antes de publicar, categorías sensibles excluidas |
| «Lo de siempre» muestra el pedido a otra persona que usa el mismo número | **Reducido, no eliminado.** La lista no se muestra al saludar, solo se guarda con permiso y sin categorías sensibles. Quien use el número y toque «Ver mi último pedido» la verá: el negocio decide si acepta ese riesgo o si C1 se limita a que el asesor ofrezca repetir |
| Ofertas que molestan y bloqueos del número | Permiso previo, tope único de 7 días, baja en cada envío, exclusión por falta de respuesta. Se empieza con grupos pequeños |
| Gasto de IA sin tope | El material no documenta un límite por cuenta; se limita la salida por acción y se revisa el consumo en el proveedor (P-2/P-3 §4) |
| Más conversaciones que asesores | La etapa 1 reduce el tiempo por pedido antes de que la etapa 3 traiga más. No se activa C4 ni C5 si la espera por asesor empeora |
| Cambios sobre una configuración duplicada | El inventario de A9 va en el paso 0: saber qué flujo es el de entrada antes de tocarlo |
| El perfil «observado» se confunde con compra | Los campos llevan el origen en el nombre; las métricas reportan interés, pedido solicitado y compra verificada por separado |

## 7. Recursos afectados y reversión

| Recurso | Acciones | Reversión |
|---|---|---|
| Flujo de entrada «Inicial» (Mi Futuro v3) y flujo de fuera de horario (id 1786314177338) | A1 a A4 | Restaurar la instantánea |
| Agente de ventas (id 640295) y agente predeterminado (id 795720) | A5 | Restaurar el mensaje del sistema guardado |
| Respuestas guardadas | A6, C2, C3 | Borrar las nuevas; las actuales no se tocan |
| Equipos de bandeja y reglas de asignación | A3, A7, C7 | Volver a la asignación anterior, anotada antes del cambio |
| «Lugares cerca de mí» (lista de sedes) | A4 | Desactivar el paso en el flujo |
| Campos y etiquetas nuevos | B1 a B5, C1 a C4 | No se borran: se dejan de usar |
| Tablero nuevo del CRM | B4, C7 | Dejar de alimentarlo; no se borra sin decisión de Henry |
| Hoja de Google y el flujo «Subir pedido Google Sheet» | B6, B7 | Desconectar el paso; la hoja se conserva o se elimina según la decisión de conservación |
| Secuencias y disparadores | C5, C6 | Desactivarlos |
| Plantillas de WhatsApp y difusiones | C4, C5 | **Sin reversión**: un mensaje enviado no se retira. Por eso cada campaña lleva autorización propia |
| Flujos archivados | A9 | Desarchivar |

- Los identificadores de lo nuevo se registran al crearlo.
- **Instantánea**: `clientes/mi-futuro/versiones/` no tiene ninguna. Sin ella no se puede publicar: antes de cualquier cambio se guarda la versión actual de cada recurso.
- **Capacidad de API**: ninguna en las etapas 1 a 3, que son aplicación manual en el panel, con la excepción de `obs_ritmo` (§3, etapa 4). D1 usa escritura de campos por la API, nivel 3.

## 8. Lo que este plan no hace

- No confirma que LucidBot haga cada cosa: lo marcado «por comprobar» se prueba en la carpeta de pruebas y lleva alternativa.
- No fija metas numéricas ni promete un aumento de ventas: no hay línea base ni fuente de compras verificadas.
- No da precios de plantillas ni límites de Meta: las cifras del material son de videos y están sin verificar.
- No toca producción, no envía mensajes y no activa campañas.
