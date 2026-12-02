# Correcciones del BVA v2.0 tras la evaluación de la cuarta sesión (2026-11-30)

> Cliente `mi-futuro` · cuenta 1207246 · carpeta 855269 · Tarea T-20261120-01 · Base: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/resultado-3.json` (V4-01 a V4-09) y `evaluaciones/2026-11-24-bva-proceso-pedido/resultado-4.json`.
> Decisión de Henry (2026-11-30): **nada se publica ni se guarda en los agentes hasta la sesión de pruebas de la tarde**; primero se prueba todo. Los flujos quedan en borrador y los cambios de los agentes, escritos aquí, listos para pegar.
> Estado: **propuesto**. Solo V4-01 está hecho en el panel (borrador sin publicar).

## 0. Hecho en el panel hoy

| Qué | Estado | Comprobación |
|---|---|---|
| Renombrar los 37 flujos `PRUEBA-BVA-*` a su nombre final `BVA-*` (pedido de Henry) | Hecho | Lista recargada: 37 `BVA-*`, 0 `PRUEBA-BVA-*`, los 37 con Estado y Bandeja apagados. Los ids no cambian (las acciones «Iniciar Flujo» van por id). No se tocaron los flujos de la campaña Trasnochón ni los `PRUEBA-TSN-*` |
| V4-01: rama «Otro» de MULTIMEDIA (1795412407116) → mensaje M-ADJUNTO-NO-LEGIBLE (antes iba a CLASIFICAR, que sin texto no se ejecuta) | **Publicado 2026-11-30 ≈13:27** con permiso expreso de Henry («te doy permiso para publicarlos pero hazlo ya») | Aviso «Éxito» del editor; flujo apagado. «Iniciar Flujo #2» (CLASIFICAR) quedó sin entrada |
| §1 regla M en AG-PEDIDOS (516637) | **Guardado ≈13:30** (permiso de Henry) | Releído tras recargar: prompt de 22 138 → 22 736 caracteres, regla M presente antes de «# CÓMO HABLAS». El ejemplo «en efectivo» **ya traía** `pago = efectivo`, así que el cambio B no se aplicó: la hipótesis de los ejemplos queda descartada en parte. Reversión: quitar el párrafo M |
| §2 regla C5 y desempate en AG-RECEPCION (981129) | **Guardado ≈13:33** (permiso de Henry) | Releído tras recargar: 8 536 → 9 083 caracteres, C5 después de C4 y frase final en el desempate. **La batería «antes» no se pudo pasar** (era horario de chat): la línea base es la sesión del 2026-11-24. Reversión: quitar C5 y la frase |
| C5 corregida (hallazgo C-05 de la autoauditoría) | **Guardado** (entre 13:40 y 14:20; hora no tomada con Get-Date) | Lista cerrada de etapas reales (solicitado, revisado, alistando, alistado, prefactura_enviada, prefactura_aceptada, listo_despacho, listo_recoger, con_domiciliario, dia_siguiente); «entregado», «perdido» o vacío no cuentan. Releído tras recargar: 9 168 caracteres. Batería de la tarde: «¿me llega hoy?» con `entregado` antiguo → consulta_producto |
| C-01 y C-02 de la autoauditoría en AG-RECEPCION (C6: «sí» tras la oferta de asesor → asesor; «no» → cierre. Un enlace solo ya no es sospechoso) | **Guardado** (entre 13:40 y 14:20; hora no tomada con Get-Date) | Releído tras recargar: 9 636 caracteres; C6 y la definición nueva de «sospechoso» presentes |
| F-03 (parte): texto honesto del audio en MULTIMEDIA («Por aquí no podemos escuchar audios. ¿Nos lo puede escribir, por favor?») | **Publicado** (entre 13:40 y 14:20; hora no tomada con Get-Date) | Releído: texto nuevo presente, el viejo ausente, `has_draft = 0`. Falta dejar el audio de fuera de horario como pendiente con nota |
| PA-01 (parte) en PEDIDO-LISTO: «Incrementar `PRUEBA_BVA_obs_pedidos_solicitados` por 1» en Acciones #1 | **Borrador sin publicar** | Nodo releído. La operación «Incrementar por» existe en «Establecer Campo Personalizado» (también «Decrementar por» y «Fórmula personalizada»: capacidad observada en la cuenta). **El borrador también tiene una acción «Establecer Campo Personalizado» vacía** que quedó al fallar el navegador (capturas que no respondían): hay que borrarla o completarla antes de publicar. Faltan las copias a `decl_*` |
| PA-01, relectura del 2026-12-01 ≈10:40 (solo lectura, por JavaScript) | Borrador sin cambios | «Acciones #1» de PEDIDO-LISTO tiene 6 acciones: etiqueta, `etapa = solicitado`, `bva_estado_conv = pedido_listo`, campo 768358 = 1, «Incrementar `obs_pedidos_solicitados` (74889) por 1» y la **acción vacía** (6.ª posición, id 1796065712886, sin campo). Ids de destino: `decl_sede_preferida` 590911, `decl_modalidad` 567071, `decl_zona` 467947, `decl_pago_habitual` 322119, `obs_fecha_ultimo_pedido` 554025 (tipo fecha); de origen: `bva_sede` 247898, `bva_modalidad` 105048, `bva_barrio` 590675, `bva_pago` 29618. **Por comprobar**: que «Asignar A» acepte `{{PRUEBA_BVA_bva_sede}}` como valor (copia de un campo a otro); se prueba en la sesión de la tarde. No se editó: las capturas de Chrome no respondían en ninguna página |
| PA-01 en PEDIDO-LISTO (pedido de Henry del 2026-12-01: «sigue con PA-01») | **Publicado 2026-12-01, entre 11:00 y 11:22** (`Get-Date` 11:22:41 al verificar); flujo apagado | La acción vacía quedó como `decl_sede_preferida = {{PRUEBA_BVA_bva_sede}}`; se añadieron `decl_modalidad = {{PRUEBA_BVA_bva_modalidad}}`, `decl_zona = {{PRUEBA_BVA_bva_barrio}}` y `obs_fecha_ultimo_pedido` con la operación «Asignar la fecha/hora de la acción» (existe en campos de tipo fecha: capacidad observada). Releído tras recargar: 9 acciones, `has_draft = 0`. **Falta**: `decl_pago_habitual` (el diseño excluye «credito»: necesita una condición antes de copiar) y comprobar en la prueba que «Asignar A» resuelve `{{…}}` (si guarda el texto literal, la copia no sirve). Reversión: borrar las 4 acciones nuevas y publicar |
| C-03 en TOMAR (1795412477801), pedido de Henry del 2026-12-01 | **Publicado 2026-12-01 (mediodía)**; flujo apagado | Nueva «Condición #2»: «Interactuado en las últimas 24h es Sí». Con Sí sigue a la condición de productos y a los mensajes de siempre. Con No va a una acción con nota interna «MENSAJE NO ENVIADO al cliente… PL-RETOMA…». Las acciones previas (transferir a humano, etiqueta, campos) corren siempre. Releído tras recargar: `has_draft = 0` y las ramas son las esperadas |
| C-03 en ETAPA-LISTO (1795412606338) | **Publicado 2026-12-01 (mediodía)**; flujo apagado | Paso inicial nuevo: «Interactuado en las últimas 24h es No». Con No pasa por una acción con nota interna «AVISO DE ETAPA NO ENTREGADO…» y después sigue el flujo normal; si no, va directo al flujo normal. La etapa siempre queda registrada (indicadores). Releído tras recargar. Quedó un nodo «Acciones #3» vacío y sin conexión (no se ejecuta), que se borra en la limpieza PA-02. **Faltan** las otras 8 ETAPA con el mismo patrón |
| C-03 en ETAPA-ALISTANDO (1795412549772), ETAPA-PAGO (1795412578038) y ETAPA-ENTREGA (1795412563911) | **Publicados 2026-12-01, entre 11:53 y ≈12:30**; flujos apagados | ALISTANDO usa el patrón de TOMAR: «Acciones #1» (etapa y aviso al alistador) → «24h es Sí» → mensaje; si no → nota. PAGO y ENTREGA usan el patrón de LISTO: paso inicial «24h es No» → nota → flujo normal; si no → flujo normal. Los tres se releyeron tras recargar, con `has_draft = 0` y las ramas esperadas. **Faltan**: PERDIDO, FINALIZADO, PAGO-VERIFICADO, DIA-SIGUIENTE y REVISADO |
| C-03 en ETAPA-PERDIDO (1795412648728) | **No aplica** (2026-12-01, tarde) | Revisado en el editor: solo «Acciones #1» (etapa = perdido, fecha) → «Iniciar Flujo» BVA-CERRAR. CERRAR es un único nodo de acciones sin mensajes. No envía nada al cliente, así que no hay mensaje que WhatsApp pueda rechazar. Sin cambios |
| C-03 en ETAPA-REVISADO (1795412535633) | **Publicado** (2026-12-02 11:36, autorización expresa de Henry en el chat; el panel mostró «Éxito») | Patrón de ALISTANDO: «Acciones #1» → «Condición #1: Interactuado en las últimas 24h es Sí» → mensaje de siempre; si no → «Acciones» con la misma nota «AVISO DE ETAPA NO ENTREGADO…». Ramas comprobadas en captura antes de publicar. El 2026-12-01 el clasificador bloqueó Publicar; el 2026-12-02 Henry autorizó publicar los flujos BVA de la carpeta de pruebas y se publicó. Faltan FINALIZADO, PAGO-VERIFICADO y DIA-SIGUIENTE (PAGO-VERIFICADO: se empezó y se deshizo al cerrar la sesión; queda igual que antes) |
| Plantillas de WhatsApp (pedido de Henry del 2026-12-01: «si debes crear plantillas en META hazla de una vez») | **No creadas** | Se abrió el editor (Ajustes > Canales > WhatsApp > Plantilla de Mensaje > Añadir), pero las capturas no respondían. Quedó abierto durante el monitoreo de las 12:22 y Henry lo señaló. Se cerró con «Cancelar» sin guardar y se comprobó en la lista: siguen las mismas 15 plantillas, ninguna nueva ni a medias. Textos propuestos a Henry: `bva_retoma_pedido`, `bva_estado_pedido`, `bva_aviso_equipo` (utilidad, es_CO), a la espera de que confirme los textos y de que las capturas funcionen |
| §3 NOTA | No aplicado | Necesita el campo nuevo `bva_fecha_cierre` (ampliación de la autorización) o la alternativa sin campo |

Nota de nombres: los campos y etiquetas siguen con `PRUEBA_BVA_*` (la autorización los cubre por ese nombre). Cambiarlos exige una ampliación de la autorización y reescribir las variables de los prompts.

**Riesgo del cambio de nombre (L-94)**: con Estado encendido, los flujos aparecen en «Enviar flujo» de los asesores. Antes el prefijo avisaba que eran de prueba; ahora no. Durante la sesión de pruebas solo se encienden el rato de la prueba y fuera del horario de chat.

## 1. V4-04 · `bva_pago` no se anota — AG-PEDIDOS (agente 516637)

**Diagnóstico (comprobado hoy en el panel, solo lectura)**: las funciones `PRUEBA_BVA_CONTINUAR` y `PRUEBA_BVA_PEDIDO_LISTO` llevan el dato `pago` → campo `PRUEBA_BVA_bva_pago`; el flujo CONTINUAR no toca ese campo. El fallo está en el agente: no llena el dato. Hipótesis: ningún ejemplo trae `pago` (ni `tipo_cliente`) en los datos de la función, y el modelo imita los ejemplos.

**Cambio A — añadir al final de «# CAMBIOS DE LA v2.0 SOBRE ESAS REGLAS» (texto exacto):**

```text
M. DATOS EN CADA FUNCIÓN. Cada vez que el cliente diga cómo paga, en cualquier modo y aunque lo diga junto con otra cosa («le pago con transferencia cuando llegue», «en efectivo», «con datáfono»), devuelve el dato «pago» en ESA MISMA función con uno de estos valores: efectivo, transferencia, datafono o credito. Igual con «tipo_cliente» cuando diga para quién compra. En cada función devuelve TODOS los datos del pedido que ya conoces (de la conversación o de la ficha), no solo los nuevos: productos, modalidad, barrio o sede, pago, cuando. Un dato que el cliente dijo y no devuelves se pierde.
```

**Cambio B — ejemplos**: en el par Usuario/Asistente de «en efectivo», añadir a los datos de la función `pago = efectivo`. Añadir un par nuevo:
- Usuario: `[EJEMPLO, no es parte de esta conversación] le pago con transferencia cuando llegue`
- Asistente: CONTINUAR · respuesta según lo que falte · `pago = transferencia` · `avance = si`

**Prueba**: «efectivo», «transferencia» y «datáfono», dentro y fuera de horario; leer `PRUEBA_BVA_bva_pago` en el contacto tras recargar. Repetir CP-306 (tipo de cliente).

## 2. V4-02 y CP-333 · «¿a qué hora llega?» con etapa activa — AG-RECEPCION (agente 981129)

**Diagnóstico**: el prompt recibe `{{bva_etapa_pedido}}` pero ninguna regla la usa. Las de estado_pedido dependen de «¿Tiene un pedido anterior?» = si y de `bva_estado_conv`. En CP-333 la etapa se puso a mano (`listo_despacho`) y el resto quedó como si no hubiera pedido: salió `consulta_producto`.

**Cambio — añadir al final de «# CONTINUACIONES», como C5 (texto exacto):**

```text
C5. Si la etapa de su último pedido tiene valor y no es «finalizado» ni «perdido» (el pedido sigue vivo: solicitado, alistando, listo_despacho, prefactura_enviada, en_camino u otra), y el mensaje pregunta por ese pedido —a qué hora llega, si ya salió, cómo va, si ya está listo, cuánto falta— sin molestia ni pago, es estado_pedido, aunque «¿Tiene un pedido anterior?» esté vacío y aunque no traiga productos. Con molestia es queja; si menciona comprobante o pide cuenta o QR, es pago.
```

Y en el desempate de «¿me llega hoy?» / «¿me llega en media hora?», añadir al final: `Con la etapa de su último pedido activa (C5), estado_pedido.`

**Regresión obligatoria (V4-02)**: antes y después del cambio, la batería de clasificación con el prompt vigente: saludo, información, pedido, estado_pedido («¿y a qué hora me llega?» con `listo_despacho`), consulta_producto («¿me llega en media hora?» sin etapa), queja, baja, otro_cliente, sospechoso. Anotar la hora de cada cambio de prompt. Si empeora algo, revertir el prefijo «[EJEMPLO…]» de los ejemplos de AG-RECEPCION (no corregía ningún fallo observado).

## 3. V4-03 · NOTA arrastra datos de antes del CERRAR — flujo BVA-NOTA

**Diagnóstico (de la evaluación; prompt de P-RESUMEN no releído hoy)**: NOTA resume `{{chat_history_details}}`, que es el historial completo del chat. «Eliminar historial de mensajes» de CERRAR borra la memoria del agente, no ese historial.

**Cambio propuesto (dos partes):**
1. En **CERRAR**, añadir «Establecer campo» `PRUEBA_BVA_bva_fecha_cierre` = fecha y hora actual. Es un campo nuevo, de tipo Texto: crearlo exige ampliar la autorización con un recurso nuevo (lo aplica Henry).
2. En el prompt de **P-RESUMEN** (acción de IA de NOTA), anteponer:

```text
Los datos del pedido ACTUAL son estos y mandan sobre el historial: productos {{bva_productos}} · modalidad {{bva_modalidad}} · barrio {{bva_barrio}} · sede {{bva_sede}} · pago {{bva_pago}} · para cuándo {{bva_cuando}} · falta {{bva_falta}} · motivo {{bva_motivo_paso}}. La conversación anterior se cerró el {{bva_fecha_cierre}}: del historial usa SOLO los mensajes posteriores a esa fecha. Si no puedes distinguirlos, resume solo con los datos del pedido actual y el último mensaje del cliente. No menciones quejas, productos ni modalidades de antes del cierre.
```

**Alternativa sin campo nuevo**: armar la nota solo con los campos y `{{last_input}}`, sin `{{chat_history_details}}`. Es más segura y pierde el tono de la conversación.

**Prueba**: dos pedidos separados por un CERRAR (el primero con queja y domicilio, el segundo sin queja y para recoger); la nota del segundo no debe nombrar nada del primero.

## 4. Pendientes de la evaluación que no son cambios

- V4-05: registro por caso con la ruta ejecutada, acciones de IA leídas en el panel, texto completo de la respuesta y cada CERRAR y pausa.
- V4-06: corregir la fila del 2026-11-23 en `evaluaciones/2026-11-20-bot-ventas-atencion-v2/construccion-2026-11-23.md:56` (solo se limpiaron los parámetros) y la hora de la copia.
- V4-07: sesión fuera de horario con audio, ubicación, foto con pie de texto y «¿hasta qué hora atienden hoy?» (R-09).
- V4-08: forzar la salvaguarda de texto («$» en `respuesta_txt`) con una función de sonda.
- V4-09: leer el consumo real de IA.

## 5. Orden para la sesión de la tarde (después de las 16:30, hora de Bogotá con `Get-Date`)

1. `permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11`.
2. Batería de AG-RECEPCION **antes** del cambio.
3. Publicar MULTIMEDIA (lo publica Henry o con su permiso) y pegar los cambios §1 y §2 en los agentes; anotar la hora.
4. Batería de AG-RECEPCION **después**; casos de pago; NOTA con dos pedidos (si §3 está aplicado); casos de V4-07.
5. Apagar todo, comprobar tras recargar, registrar y lanzar la evaluación independiente.
