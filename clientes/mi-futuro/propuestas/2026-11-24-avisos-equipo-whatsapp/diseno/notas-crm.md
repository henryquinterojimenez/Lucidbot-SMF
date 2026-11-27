# Resumen de cada conversación en notas y su paso al CRM

> Cliente `mi-futuro` · 2026-11-24 · Estado: **propuesto, versión 1.3** (v1.3 tras `resultado-3.json`: V-AE-15, V-AE-16, V-AE-17; v1.1 tras `evaluaciones/2026-11-24-avisos-equipo-whatsapp/resultado.json`: V-AE-01, V-AE-03, V-AE-05, V-AE-06; v1.2 tras `resultado-2.json`: V-AE-10, V-AE-11, V-AE-12). Requisito de Henry (textual): «cada conversación debe siempre arrojar resumen por notas en cada flujo donde creas que deben estar y esa información debe trasladarse al CRM».
> Tablero de prueba: CRM nativo, tipo Opportunities Center, id 279321, nombre de referencia «prueba_bva_pedidos», declarado en la política como `lucidbot:1207246:pipeline:PRUEBA-BVA-PEDIDOS`; hoy solo tiene la etapa «Lead». Ajustes observados por el coordinador: «Asignar el contacto a un administrador cuando se asigne una oportunidad» (desmarcado) y «Limitar el número de tickets abiertos por contacto». La acción «Pipelines» (Pro) existe en el menú de acciones (sonda del 2026-11-24, sin abrir el submenú).
> Fuentes del CRM: CAM-03 (`conocimiento/lucidbot/procedimientos/lucidbot.md:732-744`, observada en video con fotogramas); campos de «Agregar contacto al pipeline» (`videos/fichas/2026-10-25-druHoS6jJaY.md:18`, `:47`); descripción con el resumen de la IA (`druHoS6jJaY.md:29`; `videos/fichas/2026-10-27-mgAYA5xG8no.md:17`); acción «agregar comentario» (`videos/fichas/2026-11-10-EJWjxo93f3w.md:83`, solo audio). **Nada de esto está comprobado en la cuenta**: sondas SO-10 a SO-13.

## 0. Reglas

1. **Una sola fuente por resumen en los flujos del cliente**: el flujo escribe el texto en `PRUEBA_BVA_bva_resumen_crm` («Establecer campo», reemplazar), añade la nota con `{{PRUEBA_BVA_bva_resumen_crm}}` y, si toca, llama al CRM, que lee ese campo. **Los flujos del equipo y los PUENTE-* no tocan ese campo**: escriben su nota con texto literal y no comentan en el CRM (en prueba corren en el mismo contacto y lo pisarían; V-AE-05). Si SO-9 muestra que las variables no se resuelven en notas (H-35), la nota se escribe con el texto literal y el campo se mantiene para el CRM.
2. **Solo hechos respaldados por un campo o por el paso que acaba de ocurrir**; nada inventado. Una nota que dice «enviado» va **después** del paso que envía y solo en esa rama (V-AE-03). Campo vacío = se ve vacío. Máximo 2.000 caracteres por nota (HUM-09, `lucidbot.md:631`).
3. **Sin precios, totales ni existencias que el bot no conoce**; el valor a cobrar solo en la orden de domicilio y en el valor de la tarjeta.
4. **No dejan nota** los flujos que corren en cada mensaje (ENTRADA, CLASIFICAR, RUTA en sus pasos intermedios, CONTINUAR, RESPONDER, MULTIMEDIA, AVISO-6H) ni las herramientas de prueba sin efecto de negocio (SONDA-AGENTE). Motivo: una nota por mensaje inunda la bandeja (R-AV-14).
5. **Toda conversación deja al menos un resumen**: si pasa a una persona, por NOTA (IA P-RESUMEN, construida); si el bot la resuelve solo, por R-BOT (una por día y contacto, guarda `bva_resumen_dia`); si es del equipo, por R-EQ-*; si es corporativo, por N-CORP.
6. **Crear tarjeta solo con un pedido vivo y cerrar solo con datos del ciclo actual** (V-AE-01, V-AE-10): solo los flujos de **etapa** que acaban de fijar `bva_etapa_pedido` llaman a CRM-SYNC (que puede crear); los demás llaman a CRM-COMENTARIO, que **nunca crea**. **Invariante**: mientras el contacto tiene `crm_tarjeta`, `bva_etapa_pedido` es del ciclo de esa tarjeta (la fija un flujo de etapa antes de llamar a CRM-SYNC, o CRM-CORP la vacía al crear un Lead). **Ganado** solo lo pone CRM-CIERRE desde ETAPA-FINALIZADO, con la etapa recién fijada; **perdido**, CRM-CIERRE desde ETAPA-PERDIDO o CERRAR para un pedido intermedio. CERRAR deja abiertos el Lead sin pedido y los pedidos **en espera** (`dia_siguiente`, `listo_recoger`, `listo_despacho`, `con_domiciliario`). **v1.3**: ETAPA-FINALIZADO no se repite (guarda: si la etapa ya es `entregado`, solo nota); CRM-CIERRE no crea tarjetas y lanza CERRAR como su último paso (cadena en serie); PEDIDO-LISTO cierra como perdida una tarjeta en espera que nadie retomó. Sin `crm_tarjeta`, nada lee la etapa conservada de un pedido cerrado.

## 1. Inventario por flujo

Estado del flujo: **C** construido en la carpeta (v2.0 o bloque 1); **D2** diseñado en el bloque 2 del paquete `2026-11-24-bva-proceso-pedido`; **N** nuevo en este paquete.

| Flujo | Estado | Nota hoy | Nota-resumen propuesta | CRM |
|---|---|---|---|---|
| ENTRADA, CLASIFICAR, CONTINUAR, RESPONDER, MULTIMEDIA, AVISO-6H, SONDA-AGENTE | C | — | **Ninguna** (regla 4) | — |
| RUTA (ramas finales resueltas por el bot: saludo, información, vacante, proveedor, sospechoso, cierre) | C | — | **R-BOT**, una vez por día (guarda `bva_resumen_dia`; SO-13) | Ninguno (SUP-AV-4) |
| RUTA (rama fuera de horario → NOTA) | C | NOTA (IA) | La de NOTA | Lo hace NOTA |
| RUTAS-FIJAS | C | — | **R-BAJA** / **R-OTRO-CLIENTE** | CRM-COMENTARIO |
| NOTA | C | IA P-RESUMEN → nota; sin IA → nota con campos | + `bva_resumen_crm` = R-CHAT en las dos ramas | CRM-COMENTARIO al final (nunca crea) |
| PEDIDO-LISTO | C | (fuera: NOTA) | **R-SUSTITUIDA** (solo si había una tarjeta en espera sin cerrar); **R-PEDIDO** justo después de fijar la etapa `solicitado`; luego, la de NOTA | Antes de la etapa: tarjeta en espera de un pedido anterior → **perdido** + comentario + quitar `crm_tarjeta` (V-AE-17). Después **CRM-SYNC** (alta en «Pedido solicitado»); NOTA añade R-CHAT como comentario |
| PASAR-ASESOR | C | (fuera: NOTA) | Lo da NOTA | Lo hace NOTA (comentario) |
| PASO-ASESOR | C | NOTA | Lo da NOTA | Lo hace NOTA (comentario) |
| TOMAR | C | — | **R-TOMA** | CRM-COMENTARIO |
| CERRAR | C | — | **R-CIERRE**, **antes** de vaciar los campos | Lo lanza CRM-CIERRE (FINALIZADO, PERDIDO) o una persona. Solo si `crm_tarjeta` sigue puesta (§4.3): perdido y quitar la etiqueta para un pedido intermedio; Lead sin pedido y pedidos en espera quedan **abiertos** con la etiqueta; nunca pone ganado |
| ETAPA-REVISADO | C | — | **R-REVISADO** | **CRM-SYNC** (crea si el pedido llegó directo al asesor; si no, mueve a «Revisado por asesor») |
| ETAPA-ALISTANDO | C (+ bloque 1) | N-ALISTAR | N-ALISTAR también en `bva_resumen_crm` | **CRM-SYNC** a «Alistando»; después PUENTE-ALISTAR |
| ETAPA-ENTREGA | C | — | **R-ENTREGA** | CRM-COMENTARIO |
| ETAPA-PAGO | C | — | **R-PAGO** | CRM-COMENTARIO |
| ETAPA-PAGO-VERIFICADO | C | — | **R-PAGO-VERIFICADO** | CRM-COMENTARIO (pago no es etapa del tablero; nunca «ganado») |
| ETAPA-LISTO | C (+ bloque 1) | — | **R-LISTO-RECOGER** / **R-CON-DOMICILIARIO** | **CRM-SYNC** a «Listo para recoger» o «Con domiciliario» |
| ETAPA-DIA-SIGUIENTE | C | — | **R-DIA-SIGUIENTE** | **CRM-SYNC** a «Día siguiente»; si la conversación se cierra por la noche, la tarjeta sigue abierta y al día siguiente se reutiliza (V-AE-11) |
| ETAPA-FINALIZADO | C (+ D2) | — | **R-ENTREGADO**; si se repite, **R-FINALIZADO-REPETIDO** y nada más | Guarda al inicio (etapa ya `entregado` → solo nota). Si no, como **último** paso, **CRM-CIERRE**: mueve a «Entregado», pone **ganado**, quita `crm_tarjeta` y lanza CERRAR. Sin tarjeta, no crea ninguna |
| ETAPA-PERDIDO | C | — | **R-PERDIDO** (antes de fijar la etapa) | Como último paso, **CRM-CIERRE**: **perdido**, quita `crm_tarjeta` y lanza CERRAR |
| CORPORATIVO | C (bloque 1) | N-CORP | N-CORP también en `bva_resumen_crm` | **CRM-CORP**: sin tarjeta, vacía la etapa heredada y crea un Lead abierto (prioridad alta); con tarjeta, solo comentario |
| MARCAR-, DESMARCAR-CORPORATIVO, CARGAR-PEDIDO-SINTETICO | C (prueba) | N-MARCAR-CORP | Sin cambio | — |
| ALISTADO | C (bloque 1) | N-ALISTADO | N-ALISTADO también en `bva_resumen_crm` | **CRM-SYNC** a «Alistado (caja)» |
| PREFACTURA / PREFACTURA-OK | C (bloque 1) | N-PREFACTURA / N-PREFACTURA-OK | Las mismas en `bva_resumen_crm` | **CRM-SYNC** a «Prefactura» |
| ORDEN-DOMICILIO | C (bloque 1) | N-ORDEN-DOMICILIO / N-ORDEN-NO-DOMI | Las mismas | **CRM-SYNC** a «Listo para despacho»; «Cambiar valor» = `bva_valor_cobrar` (bloque 2; solo dígitos); después PUENTE-DOMICILIO |
| NOVEDAD | D2 | N-NOVEDAD / -BLOQUEADA / -VACIA | Las mismas | CRM-COMENTARIO |
| ENCUESTA | D2 | N-ENCUESTA-BAJA | + **R-ENCUESTA** para 4 y 5 | CRM-COMENTARIO: llega después de CERRAR, sin tarjeta abierta → solo nota |
| ENCUESTA-CADUCA | D2 | — | Ninguna (no es una conversación) | — |
| PUENTE-ALISTAR / PUENTE-DOMICILIO | N | — | **R-PUENTE-LANZADO** / **R-PUENTE-OCUPADO** (literal; en producción, **R-PUENTE-FALLA**) | Ninguno |
| EQ-EN-TURNO / EQ-FIN-TURNO | N | — | **R-EQ-TURNO** (literal, contacto del equipo) | — |
| EQ-AVISO-ALISTAR / EQ-AVISO-DOMICILIO | N | — | **R-EQ-AVISO** (literal) solo en la rama que envía, después del mensaje o la plantilla; la rama sin ventana deja N-EQ-SIN-VENTANA | — |
| EQ-LISTO / EQ-NOVEDAD-ENVIAR / EQ-RECOGIDO / EQ-ENTREGADO | N | — | **R-EQ-LISTO** / **R-EQ-NOVEDAD** / **R-EQ-RECOGIDO** / **R-EQ-ENTREGADO** (literal) | En el cliente, el flujo que disparan (ALISTADO, NOVEDAD, ETAPA-LISTO, ETAPA-FINALIZADO) |
| EQ-ENTRADA, EQ-FALTA, EQ-MARCAR-, EQ-QUITAR-EQUIPO | N | — | Ninguna (menú, pregunta y herramientas de prueba) | — |
| CRM-SYNC, CRM-COMENTARIO, CRM-CORP, CRM-CIERRE | N | — | Ninguna (leen `bva_resumen_crm`) | Son el paso al CRM |

## 2. Plantillas de texto de las notas nuevas

En el panel las variables se escriben con el nombre completo `PRUEBA_BVA_…`; aquí, sin prefijo **solo en esta tabla**.

| Id | Dónde va | Texto |
|---|---|---|
| R-CHAT | `bva_resumen_crm` + nota | «RESUMEN DEL CHAT ({{bva_motivo_paso}}): {{bva_resumen_pedido}}» (la salida de P-RESUMEN; en la rama sin IA, el texto de la nota sin IA ya construida) |
| R-PEDIDO | `bva_resumen_crm` + nota | «PEDIDO SOLICITADO POR EL CHAT · Productos: {{bva_productos_txt}} · Entrega: {{bva_modalidad}} · Barrio: {{bva_barrio}} · Sede: {{bva_sede}}» |
| R-BOT | `bva_resumen_crm` + nota | «RESUMEN · atendió el bot sin asesor · intención: {{bva_intencion}} · tema: {{bva_tema}} · fecha: {{bva_fecha_hoy}}» y después `bva_resumen_dia` = `{{bva_fecha_hoy}}` |
| R-BAJA | `bva_resumen_crm` + nota | «BAJA · pidió no recibir mensajes (etiqueta no_contactar) · fecha: {{bva_fecha_hoy}}» |
| R-OTRO-CLIENTE | `bva_resumen_crm` + nota | «PREGUNTA POR OTRA PERSONA · no se dieron datos de terceros · fecha: {{bva_fecha_hoy}}» |
| R-TOMA | `bva_resumen_crm` + nota | «TOMADA POR ASESOR: {{assigned_admin_name}} · motivo: {{bva_motivo_paso}} · etapa: {{bva_etapa_pedido}}» (variable del sistema; SO-9) |
| R-REVISADO | `bva_resumen_crm` + nota | «REVISADO POR ASESOR · Productos: {{bva_productos_txt}} · Entrega: {{bva_modalidad}} · Barrio: {{bva_barrio}} · Sede: {{bva_sede}} · Pago: {{bva_pago}} · Sustitutos: {{bva_acepta_sustitutos}} · Precio: no lo registra el bot» |
| R-ENTREGA | `bva_resumen_crm` + nota | «ENTREGA DEFINIDA · modalidad: {{bva_modalidad}} · barrio: {{bva_barrio}} · sede: {{bva_sede}}» |
| R-PAGO | `bva_resumen_crm` + nota | «MEDIO DE PAGO INDICADO: {{bva_pago}}. El bot no confirma pagos.» |
| R-PAGO-VERIFICADO | `bva_resumen_crm` + nota | «PAGO REVISADO POR UNA PERSONA · medio: {{bva_pago}}. No es conciliación ni compra verificada (eso lo da SIESA).» |
| R-LISTO-RECOGER | `bva_resumen_crm` + nota | «LISTO PARA RECOGER · sede: {{bva_sede}}» |
| R-CON-DOMICILIARIO | `bva_resumen_crm` + nota | «CON DOMICILIARIO · barrio: {{bva_barrio}} · pago: {{bva_pago}}» |
| R-DIA-SIGUIENTE | `bva_resumen_crm` + nota | «QUEDA PARA EL DÍA SIGUIENTE · productos: {{bva_productos_txt}} · entrega: {{bva_modalidad}}» |
| R-ENTREGADO | `bva_resumen_crm` + nota | «ENTREGADO (según el equipo) · entrega: {{bva_modalidad}} · pago: {{bva_pago}} · encuesta: {{bva_encuesta_estado}}. La compra verificada solo la da SIESA.» (`bva_encuesta_estado` existe en el bloque 2; antes, se omite ese tramo) |
| R-FINALIZADO-REPETIDO | nota literal | «ETAPA-FINALIZADO YA SE HABÍA LANZADO para este pedido (etapa: entregado): no se repite la entrega, la encuesta ni el CRM. Si es un pedido nuevo, lanzar antes ETAPA-REVISADO.» |
| R-SUSTITUIDA | `bva_resumen_crm` + nota | «PEDIDO ANTERIOR SIN CERRAR (etapa {{bva_etapa_pedido}}): su tarjeta pasa a perdida porque llegó un pedido nuevo por el chat. Si el anterior sí se entregó, corregir la tarjeta a mano.» (se escribe antes de fijar `solicitado`) |
| R-PERDIDO | `bva_resumen_crm` + nota | «PERDIDO · etapa en la que se perdió: {{bva_etapa_pedido}} · motivo: ver el chat» (se escribe **antes** de fijar la etapa «perdido») |
| R-CIERRE | `bva_resumen_crm` + nota | «CIERRE · etapa final: {{bva_etapa_pedido}} · productos: {{bva_productos_txt}} · entrega: {{bva_modalidad}} · pago: {{bva_pago}}» (antes de vaciar) |
| R-ENCUESTA | `bva_resumen_crm` + nota | «ENCUESTA: {{bva_encuesta_nota}}/5» |
| R-PUENTE-LANZADO | nota literal | «AVISO AL EQUIPO LANZADO ({{eq_rol}}) · prueba: mismo contacto» (en producción: «… solicitud enviada a n8n»). No afirma que llegó |
| R-PUENTE-OCUPADO | nota literal | «AVISO AL EQUIPO NO LANZADO: la persona tiene otro pedido pendiente. Avisar a mano o esperar a que toque «Listo».» |
| R-PUENTE-FALLA (producción) | nota literal | «AVISO AL EQUIPO NO ACEPTADO (respuesta {{eq_http_estado}}). Avisar a mano; el pedido sigue en el chat.» (campo de mapeo de `http_status_code`, DES-04, `lucidbot.md:524`; se crea en nivel 3) |
| R-EQ-TURNO | nota literal | «TURNO {{eq_en_turno}} · rol: {{eq_rol}} · sede: {{eq_sede}}» |
| R-EQ-AVISO | nota literal, después del envío | «AVISO ENVIADO (mensaje libre)» o «AVISO ENVIADO (plantilla)» · rol: {{eq_rol}} · pedido de: {{eq_cliente_nombre}}. «Enviado» no significa leído |
| R-EQ-LISTO | nota literal | «MARCÓ LISTO · pedido de: {{eq_cliente_nombre}}» |
| R-EQ-NOVEDAD | nota literal | «REPORTÓ NOVEDAD · pedido de: {{eq_cliente_nombre}} · texto: {{eq_novedad_txt}}» |
| R-EQ-RECOGIDO / R-EQ-ENTREGADO | nota literal | «MARCÓ RECOGIDO · pedido de: {{eq_cliente_nombre}}» / «MARCÓ ENTREGADO · pedido de: {{eq_cliente_nombre}}» |

Las notas existentes (N-CORP, N-ALISTAR, N-ALISTADO, N-PREFACTURA, N-PREFACTURA-OK, N-ORDEN-DOMICILIO, N-ORDEN-NO-DOMI, N-NOVEDAD*, N-ENCUESTA-BAJA) no cambian de texto: `propuestas/2026-11-24-bva-proceso-pedido/diseno/mensajes.md` §2.

## 3. Etapas del tablero «prueba_bva_pedidos» ↔ `bva_etapa_pedido`

Etapa = posición; estado = abierto, ganado o perdido (CAM-03, `lucidbot.md:740`). Ninguna etapa se llama «ganado» (`lucidbot.md:741`).

| Posición | Etapa del tablero | `bva_etapa_pedido` (o condición) | Quién mueve | Estado |
|---|---|---|---|---|
| 1 | Lead (ya existe) | Corporativo sin pedido (CRM-CORP vacía la etapa heredada) | CRM-CORP | **abierto**, también tras CERRAR: es la relación con el corporativo; se reutiliza en su siguiente contacto y pasa a «Pedido solicitado» o «Revisado por asesor» cuando hay pedido |
| 2 | Pedido solicitado | `solicitado` | CRM-SYNC | abierto |
| 3 | Revisado por asesor | `revisado` | CRM-SYNC | abierto |
| 4 | Día siguiente | `dia_siguiente` | CRM-SYNC | abierto, también tras CERRAR (V-AE-11) |
| 5 | Alistando | `alistando` | CRM-SYNC | abierto |
| 6 | Alistado (caja) | `alistado` | CRM-SYNC | abierto |
| 7 | Prefactura | `prefactura_enviada`, `prefactura_aceptada` | CRM-SYNC | abierto |
| 8 | Listo para despacho | `listo_despacho` | CRM-SYNC | abierto, también tras CERRAR (en espera de entrega, V-AE-15) |
| 9 | Listo para recoger | `listo_recoger` | CRM-SYNC | abierto, también tras CERRAR (en espera de entrega, V-AE-15) |
| 10 | Con domiciliario | `con_domiciliario` | CRM-SYNC | abierto, también tras CERRAR (en espera de entrega, V-AE-15) |
| 11 | Entregado | `entregado` recién fijado por ETAPA-FINALIZADO | **CRM-CIERRE** | **ganado** = «entregado según el equipo». **No es compra verificada** (`docs/modelo-comercial.md:28-30`; CAM-05, `lucidbot.md:760`). En informes se rotula «entregado (equipo)». CERRAR nunca pone ganado |
| — | (sin mover) | `perdido` recién fijado por ETAPA-PERDIDO | **CRM-CIERRE** | **perdido** |
| — | (sin mover) | CERRAR con `crm_tarjeta` y una etapa intermedia que no es de espera (solicitado, revisado, alistando, alistado, prefactura_*) | **CERRAR** | **perdido** + comentario «cerrada sin entrega» |
| — | (sin mover) | Pedido en espera nunca retomado y llega un pedido nuevo por el chat | **PEDIDO-LISTO** | **perdido** + comentario R-SUSTITUIDA (V-AE-17) |

Comparación con producción: el tablero de producción marca «ganada» al alistar (`versiones/2026-11-20-mi-futuro-v3/recursos.md:165`), hallazgo ya informado; este diseño no lo repite.

## 4. Cómo pasa el resumen al CRM

### 4.1 CRM-SYNC (solo flujos de etapa)

Lo llaman únicamente PEDIDO-LISTO, ETAPA-REVISADO, ETAPA-DIA-SIGUIENTE, ETAPA-ALISTANDO, ALISTADO, PREFACTURA, PREFACTURA-OK, ORDEN-DOMICILIO y ETAPA-LISTO, **inmediatamente después** de fijar la etapa y `bva_resumen_crm`.

1. Sin etiqueta `crm_tarjeta` → «Agregar contacto al pipeline»: nombre «Pedido {{first_name}} · {{PRUEBA_BVA_bva_fecha_hoy}}»; valor 0 (el bot no conoce el precio); descripción `{{PRUEBA_BVA_bva_resumen_crm}}`; sin administradores; prioridad media; **estado abierto**; etapa inicial «Pedido solicitado» si SO-10 muestra el campo (si no, se crea en la primera y se mueve en el paso 3, tras Esperar 1 s; DES-03, `lucidbot.md:514`). Añadir `crm_tarjeta`.
2. Con `crm_tarjeta` → la tarjeta se reutiliza **sin reabrirla** (v1.2, V-AE-12): con la etiqueta puesta está abierta porque quien la gana o la pierde (CRM-CIERRE, CERRAR) quita la etiqueta en el mismo flujo, justo después. Residual: si una ejecución se cortara entre «Cambiar estado» y «Quitar etiqueta», el pedido siguiente se movería sobre una tarjeta cerrada; se vería en el tablero y se corrige a mano (R-AV-16).
3. «Mover de etapa» según §3 (Condición por `bva_etapa_pedido` «Es»; comparación comprobada en la cuenta para campos de texto: ENTRADA y RUTA).
4. «Agregar comentario» con `{{PRUEBA_BVA_bva_resumen_crm}}` (observado en video: `EJWjxo93f3w.md:83`; SO-11). Si no existe y SO-11 encuentra «cambiar descripción», se reemplaza la descripción. Si no hay ninguna de las dos: la tarjeta guarda el resumen del alta y el historial vive en las notas del contacto. Respaldo de nivel 3: comentarios por la API desde n8n (`conocimiento/lucidbot/api-swagger.md`, sección CRM; documentada, no probada).

### 4.2 CRM-COMENTARIO y CRM-CORP

- **CRM-COMENTARIO** (NOTA, TOMAR, RUTAS-FIJAS, ETAPA-ENTREGA, ETAPA-PAGO, ETAPA-PAGO-VERIFICADO, NOVEDAD, ENCUESTA): si hay `crm_tarjeta`, comentario; si no, nada. **Nunca crea**: una consulta, una baja, TOMAR o la respuesta a la encuesta después de un pedido cerrado no abren tarjeta.
- **CRM-CORP** (CORPORATIVO): sin `crm_tarjeta`, **vacía `bva_etapa_pedido`** (sin tarjeta, la etapa es de un ciclo cerrado; su valor queda en la nota R-CIERRE de aquel cierre) y crea en «Lead», prioridad alta, estado abierto; con ella (Lead abierto o pedido en curso), solo comentario. Vaciar la etapa no afecta a AG-POSTVENTA: los corporativos van directo a asesor (ENTRADA, Condición #5) y no pasan por la IA.
- **CRM-CIERRE** (último paso de ETAPA-FINALIZADO y ETAPA-PERDIDO): con tarjeta y `entregado` → mueve a «Entregado», **ganado**, comentario y quita `crm_tarjeta`; con tarjeta y `perdido` → **perdido**, comentario y quita la etiqueta; sin tarjeta, nada (**ya no crea**, V-AE-15: con los campos actuales no se distingue un pedido que nunca tuvo tarjeta de uno cuya tarjeta ya se cerró). Su **último** paso es Iniciar CERRAR, para que CERRAR nunca se adelante al ganado (V-AE-16).
- **Guarda de ETAPA-FINALIZADO** (paso 0, V-AE-15): si `bva_etapa_pedido` ya es `entregado` → nota R-FINALIZADO-REPETIDO y fin (sin mensaje, encuesta, CRM ni CERRAR). Cubre el botón «Entregado» del domiciliario más el envío del asesor desde el panel. Límite: un pedido nuevo que llega directo al asesor tras uno entregado debe pasar antes por ETAPA-REVISADO (lo dice la nota).
- **Valor**: «Cambiar valor» en ORDEN-DOMICILIO con `bva_valor_cobrar` escrito **solo con dígitos** (CAM-03 paso 3). No es el valor facturado.

### 4.3 Cierre (en CERRAR, antes de vaciar campos)

1. R-CIERRE en `bva_resumen_crm` y nota.
2. **Solo si `crm_tarjeta` sigue puesta** (ETAPA-FINALIZADO y ETAPA-PERDIDO ya la quitaron con CRM-CIERRE). Por el invariante (regla 6), la etapa es del ciclo actual:

   | `bva_etapa_pedido` | Qué hace CERRAR | Por qué |
   |---|---|---|
   | vacía | Comentario «conversación cerrada sin pedido; el Lead sigue abierto». **No** cambia estado **ni** quita la etiqueta | Lead de corporativo sin pedido (V-AE-10): queda abierto y se reutiliza en su siguiente contacto |
   | en espera: `dia_siguiente`, `listo_recoger`, `listo_despacho`, `con_domiciliario` | Comentario «conversación cerrada; el pedido sigue pendiente (etapa …)». **No** cambia estado **ni** quita la etiqueta | Pedido vivo (V-AE-11, V-AE-15): lo retoma un flujo de etapa o se cierra con ETAPA-FINALIZADO o ETAPA-PERDIDO; si nadie lo retoma y llega un pedido nuevo por el chat, PEDIDO-LISTO lo cierra como perdido (V-AE-17). **Procedimiento**: un pedido en espera que no se va a entregar se cierra con ETAPA-PERDIDO |
   | `entregado` | Comentario y quitar la etiqueta, **sin** poner ganado | Solo si CRM-CIERRE falló a medias (en serie ya no hay carrera); nunca dos ganados |
   | cualquier otra (solicitado, revisado, alistando, alistado, prefactura_*) | «Cambiar estado» perdido + comentario «cerrada sin entrega (etapa …)» + quitar la etiqueta | Pedido intermedio que el asesor cierra sin entrega |

3. Lo de hoy (vaciar campos, transferir a bot…). `bva_etapa_pedido` y `bva_motivo_paso` se conservan como en la v2.0 (AG-POSTVENTA los lee); sin `crm_tarjeta` nada los usa para el CRM.

Validación local con un modelo sintético de esta lógica v1.3 (2026-11-24, script en el área temporal de la sesión, no en el repositorio; recuento de tarjetas / ganadas / perdidas / abiertas):

| Escenario | Resultado |
|---|---|
| Entrega normal | 1 / 1 / 0 / 0 |
| ETAPA-FINALIZADO repetido (botón «Entregado» + asesor; E8 del evaluador) | 1 / 1 / 0 / 0, un solo mensaje de entrega |
| Pedido de recoger cerrado antes de entregar (E9) | 1 / 0 / 0 / 1 (sin perdido falso) |
| … se entrega después | 1 / 1 / 0 / 0 (misma tarjeta) |
| Día siguiente cerrado y retomado | 1 / 1 / 0 / 0 |
| Día siguiente nunca retomado + pedido nuevo por el chat (E10) | 2 / 0 / 1 / 1 (la anterior perdida con R-SUSTITUIDA; la nueva abierta) |
| Pedido perdido | 1 / 0 / 1 / 0 |
| Cerrada sin entrega (revisado) | 1 / 0 / 1 / 0 |
| Corporativo con etapa heredada «entregado», consulta y CERRAR | 2 / 1 / 0 / 1 (Lead abierto, 0 ganadas nuevas) |
| Entregado sin ninguna tarjeta (sin flujos de etapa) | 0 / 0 / 0 / 0 (no se crea; límite declarado) |
| Dos pedidos seguidos entregados | 2 / 2 / 0 / 0 |

No sustituye a los casos en la cuenta: CP-425, CP-432, CP-433, CP-443 a CP-445 y CP-447 a CP-453.

### 4.4 Ajustes del tablero

| Ajuste | Valor | Motivo |
|---|---|---|
| Asignar el contacto a un administrador cuando se asigne una oportunidad | **Desmarcado** (como está) | Evita asignar conversaciones a personas reales en pruebas (R-04 del paquete anterior) |
| Limitar el número de tickets abiertos por contacto | **Sin cambio** hasta SO-12 | Si al alcanzar el límite la acción falla con salida «Fallo», se activa en 1 como segunda barrera; la etiqueta `crm_tarjeta` y el cierre en CERRAR ya evitan duplicados |

### 4.5 Orden de subflujos (R-AV-21, abierto)

No se sabe si «Iniciar Flujo» espera a que termine el flujo lanzado (H-AV-15). Para que no importe: (a) cada flujo de etapa fija `bva_resumen_crm` y llama a CRM-SYNC **antes** de lanzar cualquier otro subflujo; (b) los PUENTE-* y los flujos del equipo no tocan `bva_resumen_crm`; (c) **v1.3 (V-AE-16)**: la cadena de cierre va en serie: ETAPA-FINALIZADO y ETAPA-PERDIDO lanzan CRM-CIERRE como su último paso y CRM-CIERRE lanza CERRAR como el suyo; aunque «Iniciar Flujo» no espere (la cuenta muestra que el flujo sigue después de lanzar otro, `evaluaciones/2026-11-20-bot-ventas-atencion-v2/construccion-2026-11-23.md:194`), CERRAR siempre corre después del ganado o perdido. Si se confirma que es síncrono (SO-15), nada cambia. Queda un caso: PEDIDO-LISTO → CRM-SYNC y después NOTA (R-CHAT). Si NOTA reescribe el campo antes de que CRM-SYNC lo lea, la descripción de la tarjeta sería R-CHAT en vez de R-PEDIDO (las dos son resúmenes válidos). CP-423 y CP-431 lo observan; si pasa, se pone «Esperar 2 s» antes de seguir.

## 5. Qué hay que comprobar en el editor (no comprobado)

| Sonda | Qué | Si no se cumple |
|---|---|---|
| SO-9 | Variables del sistema y `{{PRUEBA_BVA_…}}` dentro de «Añadir Notas» y de la descripción | Nota con texto literal; el CRM sigue leyendo el campo |
| SO-10 | Campos de «Agregar contacto al pipeline»: ¿etapa inicial, estado, descripción con variables? | Agregar + esperar 1 s + mover; descripción fija «ver notas del contacto» |
| SO-11 | Lista de acciones de Pipelines: «Mover de etapa», «Cambiar estado», «Cambiar valor», «Agregar comentario», «cambiar descripción» | Sin comentario: historial en notas (respaldo) |
| SO-12 | Qué hace «Limitar el número de tickets abiertos por contacto» | Se deja desactivado |
| SO-13 | Condición con valor variable (`bva_resumen_dia` Es `{{PRUEBA_BVA_bva_fecha_hoy}}`); criterio «Tiene oportunidad» (`lucidbot.md:272`) | R-BOT sin guarda (una nota por cada respuesta final del bot en RUTA; aceptable por volumen bajo) |
| SO-15 | Si «Iniciar Flujo» espera a que termine el flujo lanzado (síncrono) o sigue enseguida por «Continuar» (mencionada en `propuestas/2026-11-24-bva-proceso-pedido/propuesta.md:289`); se mira en «Ver acciones ejecutadas» de CP-416 (orden y hora de CRM-CIERRE y CERRAR) | La cadena de cierre ya va en serie; en el resto, Iniciar CRM-* como **último** paso de cada flujo (R-AV-21) |
| — | Que NOTA guarde la salida de P-RESUMEN en `bva_resumen_pedido` (diseño de la v2.0, `propuestas/2026-11-20-bot-ventas-atencion-v2/diseno/prompts-extractores.md:5`) | R-CHAT con la nota sin IA |
