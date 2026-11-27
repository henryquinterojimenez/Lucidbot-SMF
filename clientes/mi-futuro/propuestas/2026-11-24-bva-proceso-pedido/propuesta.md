# BVA v2.0: proceso de todo pedido y clientes corporativos

> Cliente: `mi-futuro` · cuenta 1207246 · carpeta `PRUEBAS-BVA-2026-11` (855269) · Tarea T-20261120-01 · 2026-11-24 · Procedimiento PROC-CONSTRUIR-BOT-v1, fases 0 a 6 (la evaluación independiente, fase 7, la lanza quien encargó la tarea) · Agente `arquitecto-bot`.
> Estado: **propuesto, corregido tras la evaluación independiente** (`evaluaciones/2026-11-24-bva-proceso-pedido/resultado.json`, no aprobado; correcciones en §14 y cambios sobre lo que se está construyendo en §13). Nada probado. No modifica el diseño v2.0 (`propuestas/2026-11-20-bot-ventas-atencion-v2/`), que se cita como base, ni toca el panel.
> Base de lo construido: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/construccion-2026-11-23.md` (tres sesiones; 29 flujos en la carpeta, todos apagados al cerrar la tercera).

## Índice del paquete

| Archivo | Contenido |
|---|---|
| `diseno/flujos.json` | 8 flujos nuevos del bloque 1, 3 del bloque 2 y los cambios a 5 flujos construidos (ENTRADA, ETAPA-ALISTANDO, ETAPA-LISTO, ETAPA-FINALIZADO, CERRAR) y al prompt de AG-POSTVENTA, con el formato de `diseno/flujos.json` de la v2.0 |
| `diseno/mensajes.md` | 12 mensajes nuevos al cliente, 13 notas internas y una guía para escribir a mano; revisión automática en §5 |
| `diseno/cambios-agente-postventa.md` | Las líneas que se añaden al prompt de PRUEBA-BVA-AG-POSTVENTA |
| `diseno/procedimiento-roles.md` | Quién hace qué en la bandeja (asesor, alistador, caja), paso a paso |
| `conocimiento-aplicado.json` | Las 17 filas del mapa, decisiones D-PP-1 a D-PP-8 y huecos H-30 a H-37 |
| `casos-prueba.json` | CP-301 a CP-351 y escenarios E2E-41 y E2E-42, sintéticos; orden de ejecución y estimación de IA |
| `intervencion-henry-2026-11-24.md` | Recursos nuevos del bloque 2 y la línea 5 exacta de `politica.json` (opciones A y A+B), comprobadas con `politica.permitir` |

## 0. Fase 0 · Ruta y política

- `python herramientas/botops/cli.py permitir mi-futuro escritura_local` → **PERMITIDO** (nivel 2), ejecutado hoy.
- `permitir mi-futuro prueba_sandbox --recurso …` → **PERMITIDO** para la carpeta 855269 y para los recursos que reutiliza el bloque 1: `etiqueta:PRUEBA_BVA_cliente_negocio`, `etiqueta:PRUEBA_BVA_pendiente_apertura`, `etiqueta:PRUEBA_BVA_revisar_mensaje`, `campo:PRUEBA_BVA_decl_tipo_cliente`, `campo:PRUEBA_BVA_bva_etapa_pedido`, `campo:PRUEBA_BVA_bva_etapa_fecha`, `campo:PRUEBA_BVA_bva_motivo_paso`, `campo:PRUEBA_BVA_bva_estado_conv`, `agente-ia:PRUEBA-BVA-AG-POSTVENTA`. `envio_mensaje`, `escritura_externa`, `campana` y `publicacion` → **BLOQUEADO**.
- Producto: **solo LucidBot** (`conocimiento/lucidbot/ecosistema/criterios-seleccion.md:30`; el cliente no usa LucidCalls ni LucidSales, `clientes/mi-futuro/perfil.md:8`). n8n aparece solo como variante de nivel 3 del aviso a domiciliarios (frente 8 del perfil, `perfil.md:21`).
- Datos: solo sintéticos. La lista real de corporativos **no se procesa** (U20); nada de ella entra en este repositorio.

## 1. Fase 1 · Necesidad

**Ficha de necesidad (ampliación).**

| Punto | Contenido |
|---|---|
| Objetivo | (A) Que los clientes corporativos o frecuentes de la lista del negocio no pasen por el bot y lleguen directo a un asesor, que se entere y les haga seguimiento. (B) Que todo pedido, venga del bot o del asesor, siga el proceso real: asesor que valida y da el precio promedio → alistador (con novedades que el bot envía a nombre del supermercado) → prefactura que el cliente revisa → entrega (domicilio con aviso al domiciliario, o recoger) → pago, entrega, encuesta rápida y cierre |
| Público | Clientes de WhatsApp (hogar, negocio y la lista de corporativos/frecuentes); usuarios internos: asesoras, alistadores, caja, domiciliarios (estos fuera de LucidBot) |
| Canal | WhatsApp (sin cambios) |
| Horario | El del chat, ya construido en ENTRADA (lun-sáb 06:00-16:30; dom y festivos 06:00-12:30; festivos 2026-2028 cargados) |
| Procesos clave | Entrada corporativa; traspaso al alistador; novedad; prefactura; orden de domicilio; información para recoger; encuesta; cierre |
| Cuándo pasa a una persona | Corporativo: siempre. Pedido: siempre termina en un asesor asignado (ya lo hace PASO-ASESOR). Respuestas del cliente en modo humano: las lee una persona |
| Datos que pide | Ninguno nuevo al cliente. La lista del negocio aporta teléfono, nombre del tercero y nombre del negocio (bloque 3). El alistador escribe la novedad; el asesor, si quiere, el valor a cobrar para la orden de domicilio |
| Integraciones | Ninguna en los bloques 1 y 2. Aviso automático a domiciliarios: nivel 3 (§3.6) |
| Métrica | §3.8, sin metas hasta la línea base |
| Límites | El bot **nunca** dice por su cuenta precio, total, existencia, tiempo de entrega ni que algo está pagado o confirmado; los precios van en la prefactura que adjunta una persona. **Excepción EX-NOVEDAD**: el mensaje de novedad lleva lo que escribe el alistador y puede decir que falta un producto o qué alternativa hay (pedido B.3 de Henry); pasa por la salvaguarda y Henry la confirma al aprobar el bloque 2. No marca compras verificadas. No avisa a terceros (domiciliarios, grupos) en nivel 2 |

**Supuestos marcados** (no dichos por Henry):

| Id | Supuesto | Si resulta falso |
|---|---|---|
| S-PP-1 | Los corporativos **no** tienen asesor fijo: se reparten como PASO-ASESOR | Línea B de la intervención y paso 6 de CORPORATIVO (variante asesor fijo, ya diseñada) |
| S-PP-2 | Los corporativos también van directo a asesor fuera de horario (quedan asignados, en modo humano y en seguimiento para la apertura) | Se cambia la rama fuera de CORPORATIVO para dejarlos en modo bot como al resto |
| S-PP-3 | El alistador y caja trabajan sobre la conversación del cliente sin quedársela; el asesor sigue siendo el dueño | Si el negocio quiere reasignar al alistador, hace falta saber devolverla al mismo asesor (no hay vía desde un flujo, HUM-03) |
| S-PP-4 | La prefactura la adjunta una persona desde la bandeja (foto o PDF) | Si sale de un sistema con API, la variante es una integración de nivel 3 |
| S-PP-5 | La encuesta es de 1 a 5, una sola pregunta, en el mismo mensaje de la entrega | Se cambia el texto RG-ENTREGADO-ENCUESTA y las ramas de ENCUESTA |
| S-PP-6 | Hoy el aviso al domiciliario lo hace una persona por WhatsApp, grupo o llamada, y así sigue mientras no haya nivel 3 | — |

## 2. Qué se conserva y qué cambia

| Tema | Hoy en la carpeta | Con esta ampliación | Por qué |
|---|---|---|---|
| Entrada | ENTRADA: salvaguarda 3b y modo humano → festivos y horario → multimedia → CLASIFICAR | + Condición #5 (corporativo) antes de la multimedia; en el bloque 2, + Condición #6 (encuesta) antes de la #5 | Un corporativo no pasa por la IA ni por la multimedia (D-PP-2); la respuesta de la encuesta no abre otra atención |
| Traspaso | PASO-ASESOR con Round Robin a 4 asesoras (decisión de Henry del 2026-11-23) | **Sin cambio** | Decisión vigente; lo nuevo asigna en pruebas a «Admin TICDS» |
| Etapas | REVISADO, ALISTANDO, ENTREGA, PAGO, PAGO-VERIFICADO, LISTO, FINALIZADO, DIA-SIGUIENTE, PERDIDO | + ALISTADO, PREFACTURA, PREFACTURA-OK, ORDEN-DOMICILIO; ALISTANDO deja la orden de alistamiento; LISTO sin sede no deja un hueco; FINALIZADO con encuesta (bloque 2) | Proceso real que describió Henry |
| Novedades | No existen | Bloque 1: el alistador escribe sin firmar; bloque 2: campo + flujo NOVEDAD con salvaguarda | El cliente habla con «el supermercado» |
| Cierre | CERRAR vacía el pedido y vuelve al bot | + deja la encuesta pendiente y quita las etiquetas del proceso (bloque 2) | Encuesta sin depender del orden de «Iniciar Flujo» |
| AG-POSTVENTA | Conoce 8 etapas | + 4 etapas nuevas | No improvisar con una etapa desconocida |

## 3. Fase 3 · Diseño

Cada elemento lleva su código y su estado; el detalle paso a paso está en `diseno/flujos.json`.

### 3.1 Recorrido completo

```
Cliente escribe ─► (modo humano: ENTRADA no corre, C-12)
                 ENTRADA ─► [asignada y con_asesor / pendiente_apertura] ─► silencio (Condición #4 tras la corrección de las 11:50)
                         └─► horario ─► [bloque 2: encuesta pendiente] ─► ENCUESTA
                                     └─► [corporativo] ─► CORPORATIVO ─► asesor (asignado, humano, seguimiento, nota)
                                     └─► multimedia / CLASIFICAR ─► agentes ─► PEDIDO-LISTO ─► PASO-ASESOR (reparto)
Asesor: TOMAR ─► valida, da precio promedio en el chat ─► ETAPA-REVISADO ─► ETAPA-ALISTANDO (orden de alistamiento)
Alistador: [novedad: a mano (bloque 1) o NOVEDAD (bloque 2)] ─► ALISTADO
Caja: adjunta prefactura ─► PREFACTURA ─► (cliente responde; lo lee una persona) ─► PREFACTURA-OK | reenvío
Entrega: ETAPA-PAGO ─► domicilio: ORDEN-DOMICILIO (nota para el domiciliario) ─► ETAPA-LISTO (con domiciliario)
                    └► recoger: ETAPA-LISTO (información para recoger)
         ETAPA-PAGO-VERIFICADO (si transferencia) ─► ETAPA-FINALIZADO (+ encuesta, bloque 2) ─► CERRAR ─► ENCUESTA
```

Arquitectura (fase 3.1 de la skill): canal WhatsApp → bienvenida y clasificación con IA **sin cambios** → flujos de proceso deterministas lanzados por personas → paso a humano siempre → fuera de horario con aviso y pendiente → respaldo de producción sin tocar. La IA solo interviene donde ya lo hacía.

### 3.2 Corporativos y frecuentes (pedido A)

- **Marca** (D-PP-1). Bloque 1: etiqueta `PRUEBA_BVA_cliente_negocio` **y** `PRUEBA_BVA_decl_tipo_cliente = corporativo`. El bot escribe `negocio` u `hogar`, nunca `corporativo` (`propuestas/2026-11-20-bot-ventas-atencion-v2/diseno/campos-etiquetas-embudo.md` §0.2), así que la marca solo la pone una persona: decir «soy corporativo» no salta el bot (CP-308). Bloque 2: etiqueta propia `PRUEBA_BVA_cliente_corporativo` y campos `corp_negocio` y `corp_tercero` para la nota. FLU-05, CAM-02; documentada.
- **Ruta**: ENTRADA, Condición #5, después de la salvaguarda de modo humano y del horario, antes de la multimedia (un audio o la foto de un documento de un corporativo tampoco pasan por la IA). L-145; comprobada la condición «Tipo de último mensaje».
- **CORPORATIVO** (sin IA): dentro de horario → M-CORP-DENTRO, nota N-CORP, asignación, transferir a humano, marcar como continuación (seguimiento), aviso; fuera → M-CORP-FUERA (o la versión corta si hubo aviso en 6 h), nota, pendiente de apertura, asignación, modo humano y seguimiento. HUM-01, HUM-03, HUM-09. **Vistas en la cuenta**: mensaje, nota, Transferir a humano, Round Robin, etiqueta y campo (`construccion-2026-11-23.md:107-110`, L-144). **Documentadas y no vistas en la cuenta**: «Asignar conversación a un administrador» (`lucidbot.md:563`) y «Marcar Conversación como Continuación» (`lucidbot.md:631`; contradicción 6). Se buscan en la sonda 1.2; respaldo: Round Robin con «Admin TICDS» como único destinatario y, sin Continuación, el seguimiento lo dan la asignación y la nota.
- **Asignación**: en pruebas, «Admin TICDS»; en producción, Round Robin como PASO-ASESOR (S-PP-1) o asesor fijo con `corp_asesor` (línea B). HUM-03, HUM-04; documentada.
- **Aviso al asesor**: la asignación y el seguimiento siempre; «Notificar a Administradores» solo si se puede elegir destinatario (H-30). HUM-06; observada en video, destinatarios por comprobar.
- **Lista real**: bloque 3 (§6). En pruebas solo se marca el contacto de prueba con MARCAR-CORPORATIVO y se desmarca al terminar.

### 3.3 Asesor → alistador (pedido B.2 y B.3)

- El asesor sigue como hoy (TOMAR, precio promedio escrito por él en el chat, ETAPA-REVISADO). El bot no da precios.
- **ETAPA-ALISTANDO** añade la nota «PARA ALISTAR» con productos, entrega, sustitutos y lo que falta, marca seguimiento y avisa (si H-30 lo permite). HUM-09; observada.
- **Un dueño por pedido** (D-PP-3): la conversación sigue asignada al asesor. El alistador la encuentra por filtro (bloque 1: etapa «alistando» si el filtro admite campos, H-32; bloque 2: etiqueta `por_alistar`) o por el aviso. Reasignar al alistador obligaría a devolverla «al mismo asesor», y un flujo no sabe quién era (HUM-03 pide un administrador fijo).
- El alistador **trabaja dentro de LucidBot como usuario**: crear su usuario y sus permisos (ver todas las conversaciones o solo asignadas; ver teléfono) es de Ajustes (HUM-08), lo hace Henry o el negocio (bloque 3).
- **ALISTADO**: etapa `alistado`, nota «pasa a caja», sin mensaje al cliente.

### 3.4 Novedades del alistamiento (pedido B.3)

- **Bloque 2** (D-PP-4): el alistador escribe la novedad en el campo `PRUEBA_BVA_bva_novedad_txt` del contacto desde la bandeja (artículo 9518907, `conocimiento/lucidbot/cobertura-2026-10-25.md:112`; documentada, por comprobar en la cuenta) y lanza **NOVEDAD**. El flujo: campo vacío → nota y nada; texto con una palabra de la lista → no se envía, nota y `revisar_mensaje`. La lista es **la construida** en CONTINUAR y RESPONDER (`construccion-2026-11-23.md:104`; L-126) **más una ampliación para texto humano** («@», « mil», «vale», «horas», «a las », «mañana», «confirmad», «pagad», «listo», «teléfono», «celular», «whatsapp»). Límite: no detecta cifras sueltas («hay de otra marca, 3.500 más»; CAP-09), así que R-08 queda **parcialmente mitigado y abierto**, con la regla de que el alistador no escribe cifras de dinero, tiempos ni datos de personas (CP-346 a CP-349); ventana cerrada → nota; si no → M-NOVEDAD «Novedad con el pedido: …», nota con el texto, etiqueta `novedad_pendiente` y el campo se vacía. El mensaje sale del número del supermercado y sin firma.
- **Bloque 1**: el alistador escribe en el chat, sin firmar, con la guía RG-NOVEDAD-MANUAL. Que la bandeja no añada su nombre al mensaje de WhatsApp está por comprobar (H-37).
- La respuesta del cliente llega en modo humano y **no ejecuta flujos** (C-12, `propuestas/2026-11-20-bot-ventas-atencion-v2/plan-pruebas-sandbox.md:192`): la lee el alistador o el asesor.

### 3.5 Prefactura (pedido B.4)

- Caja (o el asesor) adjunta la foto o el PDF desde la bandeja (artículo 9518749, `cobertura-2026-10-25.md:116`; documentada) y **después** lanza **PREFACTURA**: etapa `prefactura_enviada`, M-PREFACTURA («revisar productos y cantidades: si todo está bien, basta con responder «sí»…»), nota con instrucciones y seguimiento (D-PP-5).
- Aceptación: la lee una persona y lanza **PREFACTURA-OK** (etapa `prefactura_aceptada`, M-PREFACTURA-OK). Cambios: se ajusta, se adjunta otra y se relanza PREFACTURA (bloque 2: etiqueta `prefactura_cambios`).
- **Sin botones** hasta comprobar H-31 (si un botón ejecuta su rama en modo humano). Con un «Obtener información del usuario» (FLU-04) pasaría lo mismo: no se sabe si captura en modo humano, y dejaría una espera colgada (`conocimiento/lucidbot/procedimientos/lucidbot.md:263`).
- El flujo no puede comprobar que se adjuntó el archivo: procedimiento (`diseno/procedimiento-roles.md` §5) y riesgo R-09.

### 3.6 Domicilio y aviso al domiciliario (pedido B.6)

- **Construible (bloques 1 y 2)**: **ORDEN-DOMICILIO** deja una nota interna con la orden lista para copiar (cliente, teléfono, barrio, «dirección: ver el chat», pago, valor a cobrar —bloque 2—, productos), etapa `listo_despacho`, seguimiento y aviso interno. **No envía nada a nadie** (envío a terceros = `envio_mensaje`, BLOQUEADO). Después, cuando el domiciliario recoge, ETAPA-LISTO (rama domicilio, ya construida).
- **Datos en la orden**: lo que hoy recibe el domiciliario por el grupo. Copiarlo a un grupo es tratamiento de datos que decide el negocio (decisión 6 de la v2.0); la nota no lleva el enlace de la bandeja.
- **Variante automática (bloque 3, nivel 3; preparada, no construida)**. Un grupo de WhatsApp **no** se puede automatizar: WhatsApp API no puede pertenecer a grupos (`conocimiento/lucidbot/videos/fichas/2026-11-10-X09zm4AF2Qg.md:18`, `…/2026-10-27-enudtAyao6I.md:73`; observada en video). Opciones:

| Opción | Cómo | Requisitos y autorización pendiente | Fuentes y estado |
|---|---|---|---|
| A. LucidBot a cada domiciliario | Cada domiciliario como contacto (o como «administrador a notificar») recibe la orden por **plantilla de utilidad** con variables (barrio, pago, valor) desde ORDEN-DOMICILIO | Nivel 3 (`envio_mensaje`); plantilla aprobada por Meta; aceptación del domiciliario; coste por plantilla (dicho en audio, sin verificar); riesgo de calidad del número si no responden; tratamiento de datos | HUM-06 paso 2 (`lucidbot.md:600`, observada en video); WA-02, WA-03, WA-09 (documentada / audio) |
| B. n8n | ORDEN-DOMICILIO → «Solicitud a API externa» → webhook de n8n → software propio de domicilios, servicio de la empresa de domicilios o canal del equipo | Nivel 3 (`escritura_externa`); rotar antes la Key expuesta (decisión 19 de la v2.0); ficha del `integrador-n8n`; webhooks salientes sin documentar (contradicción 9); producción ya llama a un servicio externo de domicilios con un secreto en el nodo (hallazgo informado) | DES-04 (`lucidbot.md:519`, documentada); INT-04 (`lucidbot.md:921`, mención en video); `matriz-integraciones.md:96` |
| C. Como hoy | La persona copia la nota al grupo o llama | Ninguna | — |
| LucidCalls | Descartada: el cliente no la usa; gasto y llamada a un tercero por cada pedido | — | `criterios-seleccion.md:33`; `perfil.md:8` |

  Recomendación: **C** hasta que el negocio diga qué es el «software propio»; después **B** (una sola integración sirve para domiciliarios propios y de empresa). **A** solo para domiciliarios propios que acepten recibir mensajes del número.

### 3.7 Recoger, pago, entrega, encuesta y cierre (pedido B.7 y B.8)

- **Recoger**: ETAPA-LISTO ya envía «ya se puede recoger en la sede …». Cambio del bloque 1: sin sede en el campo, M-ETAPA-LISTO-RECOGER-SIN-SEDE (nunca «en la sede .»). Bloque 2: campo del bot `bot_info_recoger` con el texto del negocio (sintético en pruebas). CAM-01; documentada.
- **Pago**: ETAPA-PAGO y ETAPA-PAGO-VERIFICADO sin cambios (la persona revisa el comprobante; HUM-10).
- **Entrega y encuesta (bloque 2)**: ETAPA-FINALIZADO envía en **un solo mensaje** la entrega y la pregunta «del 1 al 5» (RG-ENTREGADO-ENCUESTA), salvo `no_contactar` o ventana cerrada; marca `encuesta_estado = enviada` e inicia CERRAR. CERRAR, **al final** (después de vaciar), deja `bva_pregunta_pendiente = encuesta` si la etapa es «entregado» (D-PP-7). La respuesta entra por ENTRADA en modo bot → ENCUESTA: «1», «2» o «3» → `encuesta_baja`, nota, aviso y M-ENCUESTA-GRACIAS-BAJA; «4» o «5» → M-ENCUESTA-GRACIAS; cualquier otro texto → no se guarda y vuelve a ENTRADA como un mensaje normal (H-33). Comparación exacta: «1 kilo de arroz» no es una nota (CP-325). No hay recordatorio si no contesta (R-15). **Caducidad**: ETAPA-FINALIZADO inicia ENCUESTA-CADUCA, que a las 24 h vacía la pendiente (V-PP-12; si la espera no sobrevive, residual aceptado R-24).
- **Cierre**: CERRAR como hoy, más quitar las etiquetas del proceso (bloque 2).
- **R-15**: los mensajes nuevos que no responden a un mensaje inmediato del cliente son de etapa y los lanza una persona (cuarta excepción ya declarada en la v2.0); CORPORATIVO y ENCUESTA responden a un mensaje del cliente (CP-342).

### 3.8 Medición

Sin línea base: no hay datos de estos procesos. El primer mes en producción es la línea base; sin metas (REP-01, `lucidbot.md:1023`).

| Id | Indicador | Cómo se mide | Bloque |
|---|---|---|---|
| I-PP1 | Conversaciones de corporativos atendidas directo | Contactos con `bva_motivo_paso = corporativo` por semana; analíticas del flujo CORPORATIVO (REP-02) | 1 |
| I-PP2 | Tiempo hasta la primera respuesta humana a corporativos | `GET /inbox/admins/replies` agregado, sin nombres (API-04; dato laboral sensible) | 3 |
| I-PP3 | Embudo de etapas | Recuento por `bva_etapa_pedido` (solicitado → … → entregado, perdido); compra verificada solo con SIESA | 1 |
| I-PP4 | Pedidos con novedad | Ejecuciones de NOVEDAD / ejecuciones de ALISTADO (REP-02) | 2 |
| I-PP5 | Reenvíos de prefactura | (Ejecuciones de PREFACTURA − de PREFACTURA-OK) / PREFACTURA-OK | 1 |
| I-PP6 | Encuesta | Respondidas / enviadas (`bva_encuesta_estado`); nota media; % con `encuesta_baja` | 2 |
| I-PP7 | Mensajes rechazados por la ventana de 24 h | Registro de errores, error 470 (REP-04) | 1 |

Hueco de medición: `bva_etapa_fecha` es «Fecha» sin hora; los tiempos entre etapas del mismo día no se miden con él.

### 3.9 Campos, etiquetas y embudo

- Etapas nuevas en `bva_etapa_pedido` (ya declarado, «Texto»): `alistado`, `prefactura_enviada`, `prefactura_aceptada`, `listo_despacho`. Orden completo en `diseno/flujos.json` convenciones «etapas_nuevas».
- Embudo de `docs/modelo-comercial.md`: el pedido sigue en `pedido_solicitado` hasta que SIESA diga otra cosa; ninguna etapa nueva marca compra verificada. Sin pipelines: el de producción marca «ganada» al alistar (`versiones/2026-11-20-mi-futuro-v3/recursos.md:162-165`), hallazgo ya informado.
- **Valor provisional** `corporativo` en `decl_tipo_cliente`: fuera del dominio documentado (hogar, negocio, institucion; `campos-etiquetas-embudo.md:27`, `:130` de la v2.0). Solo pruebas del bloque 1; en el bloque 2 lo sustituye la etiqueta propia. Anotado para la revisión de `analista-crm-segmentacion` (V-PP-13).
- Recursos nuevos: §5.

### 3.10 Plantillas e integraciones

- **Plantillas**: ninguna nueva en los bloques 1 y 2. Los mensajes de etapa van dentro de la ventana de 24 h, detrás de la condición «Interactuado en las últimas 24h», que **existe en la cuenta** (comprobada en la sonda PRUEBA-CONDICIONES-01 del 2026-11-08: dio Sí con un mensaje del mismo día; `evaluaciones/2026-11-04-alternativa-sencilla/ejecuciones.json:376-394`). La rama No (ventana cerrada) no se ha visto y no se sabe qué actividad cuenta; por eso se mantiene también el procedimiento de mirar la hora del último mensaje. Fuera de la ventana hace falta PL-RETOMA (decisión 20 de la v2.0, no creada). La opción A de §3.6 necesitaría una plantilla de **utilidad** para domiciliarios (coste dicho en audio, sin verificar: WA-09).
- **Integraciones**: ninguna en los bloques 1 y 2; nada se dispara solo. Bloque 3: §3.6. Se desactiva quitando la acción del flujo o despublicándolo.
- **Prompt**: solo AG-POSTVENTA cambia (`diseno/cambios-agente-postventa.md`, estructura IA-04 conservada).

## 4. Fase 4 · Riesgos

Recorridas las 22 contradicciones de `conocimiento/lucidbot/procedimientos/lucidbot.md:1177-1200` y las 8 afirmaciones de `conocimiento/lucidbot/ecosistema/afirmaciones-a-verificar.md`. Solo las que tocan el diseño:

| Id | Riesgo | Estado | Cómo / qué lo cierra |
|---|---|---|---|
| R-01 | Respuestas del cliente en modo humano no ejecutan flujos (C-12): aceptación de prefactura y respuesta a novedad | **Mitigado** por diseño (las lee una persona; nota con instrucciones) | CP-313 registra la evidencia; botones solo tras H-31 (CP-345) |
| R-02 | Ventana de 24 h: un mensaje de etapa fuera de la ventana lo rechaza WhatsApp | **Abierto** (parcialmente mitigado): la condición «Interactuado en las últimas 24h» existe en la cuenta, pero su rama No no se ha observado y puede contar mensajes salientes | CP-339 (antes de abrir la ventana); si falla, procedimiento y error 470 en REP-04. Contradicción 8 (23 h / 24 h) |
| R-03 | «Notificar a Administradores» podría avisar a todos los administradores, incluidas las asesoras reales | **Abierto** hasta H-30; **mitigado** en pruebas: no se usa si no se puede elegir solo «Admin TICDS» | CP-343, CP-338 |
| R-04 | Asignaciones reales en pruebas | **Mitigado** para lo nuevo («Admin TICDS»); PASO-ASESOR sigue con las 4 asesoras por decisión de Henry: sus casos dentro de horario exigen aviso previo (plan §9 regla 8) | CP-338 |
| R-05 | La marca provisional del bloque 1 se confunde con negocio | **Mitigado**: exige el valor `corporativo`, que el bot nunca escribe; bloque 2 con etiqueta propia | CP-306, CP-308 |
| R-06 | Datos reales de la lista (U20, tratamiento) y cobro por importar contactos (CAM-04) | **Abierto** (decisión de Henry, bloque 3) | No se procesan en pruebas; H-34 |
| R-07 | El alistador ve datos del cliente (teléfono, historial) | **Abierto** (decisión del negocio sobre permisos, HUM-08) | Bloque 3 |
| R-08 | La novedad la escribe una persona y la envía el bot: podría llevar precio, tiempo, existencias o un dato personal | **Parcialmente mitigado, abierto**: lista construida + ampliación; no detecta cifras sueltas ni teléfonos sin palabra clave (CAP-09). Existencias: excepción EX-NOVEDAD pendiente de confirmación de Henry | CP-329, CP-330, CP-346, CP-348, CP-349 (bloqueados); CP-347 (pasa: fallo conocido); regla del alistador y formación |
| R-09 | PREFACTURA lanzado sin adjuntar el archivo | **Abierto** (sin control técnico) | Procedimiento y formación; CP-315 |
| R-10 | La orden de domicilio lleva nombre y teléfono del cliente hacia un grupo | **Abierto** (práctica actual del negocio; decisión 6) | Bloque 3; se puede quitar la línea del teléfono |
| R-11 | No se puede avisar a un grupo de WhatsApp desde LucidBot | **No aplica** a los bloques 1-2 (la orden es una nota); en el bloque 3 se elige A, B o C | §3.6 |
| R-12 | Una respuesta de encuesta mal leída («1 kilo…») | **Mitigado**: comparación exacta | CP-325 |
| R-13 | Re-entrada a ENTRADA desde ENCUESTA (H-33) | **Abierto** | CP-324; alternativa: duplicar la condición de corporativo e iniciar CLASIFICAR |
| R-14 | Encuesta y quien pidió no recibir publicidad | **Mitigado**: sin encuesta con `no_contactar` | CP-326 |
| R-15 | Dos pedidos a la vez del mismo contacto (frecuente en corporativos): los campos guardan uno solo | **Abierto** (bajo): el asesor los lleva uno tras otro; mismo límite que el pipeline (CAM-03, última oportunidad) | Observar en producción |
| R-16 | Más flujos visibles en «Enviar flujo» para las asesoras reales (L-94) | **Mitigado**: Bandeja encendida solo durante la sesión y apagada al terminar | CP-338 |
| R-17 | Corporativo fuera de horario queda en modo humano: no recibe más avisos esa noche | **Aceptado por diseño** (S-PP-2) | Si Henry prefiere modo bot, se cambia la rama |
| R-18 | AVISO-6H: una espera pendiente al cambiar de flujo (heredado) | **Abierto** (heredado de la tercera sesión) | CP-303 |
| R-19 | «Seguimiento» frente a «Continuación» (contradicción 6): la acción no se ha visto en la cuenta | **Abierto** hasta la sonda 1.2 | CP-351; si no existe, se omite y el seguimiento lo dan la asignación y la nota |
| R-20 | Agrupación de mensajes (afirmación 5): «5» y «gracias» seguidos | **Abierto** (heredado, N-09) | Con la entrada real |
| R-21 | Tamaño de la prefactura (contradicción 1) | **No aplica** en la práctica: foto o PDF de una página quedan muy por debajo de todos los límites citados | — |
| R-22 | Coste de IA | **Mitigado**: nada nuevo usa IA; los corporativos dejan de gastar llamadas | — |
| R-23 | Variables del sistema en notas ({{full_name}}, {{phone}}) (H-35) | **Abierto** | CP-316, con evidencia redactada (solo «resuelto» o «vacío») |
| R-24 | Encuesta pendiente que no caduca si la espera de ENCUESTA-CADUCA no sobrevive a otros flujos | **Abierto (residual aceptado)**: un «1» a «5» días después se guardaría como nota | CP-350 |
| R-25 | Método de prueba: desde la corrección de las 11:50, la Condición #4 de ENTRADA solo silencia «asignada + con_asesor/pendiente_apertura»; con el bot pausado, un contacto asignado por un caso anterior (CORPORATIVO) cortaría los casos siguientes, y CERRAR reactiva el bot del contacto | **Mitigado** por procedimiento: contacto sin asignar al empezar; corporativos al final; entre casos, CERRAR + desasignar + recargar + pausar (D-PP-8). La 3b y el silencio en modo humano (CP-304) solo con la entrada real | `casos-prueba.json` «reglas_de_sesion» y «orden_de_ejecucion» |
| R-26 | Llamadas de IA de las sesiones frente al tope de 250 | **Mitigado**: estimación por bloque (≈20 y ≈15 con margen) y acumulado anotado antes de cada sesión | `casos-prueba.json` «estimacion_ia» |

## 5. Recursos

**Reutilizados (declarados, PERMITIDO)**: carpeta 855269; etiquetas `PRUEBA_BVA_cliente_negocio`, `_pendiente_apertura`, `_revisar_mensaje`, `_no_contactar`, `_entro_modo_humano`; campos `PRUEBA_BVA_decl_tipo_cliente`, `_bva_etapa_pedido`, `_bva_etapa_fecha`, `_bva_motivo_paso`, `_bva_estado_conv`, `_bva_modo`, `_bva_aviso_toca`, `_bva_pregunta_pendiente`, `_bva_productos_txt`, `_bva_modalidad`, `_bva_barrio`, `_bva_sede`, `_bva_pago`, `_bva_acepta_sustitutos`, `_bva_falta`; agente `PRUEBA-BVA-AG-POSTVENTA`; flujos construidos (ENTRADA, AVISO-6H, ETAPA-*, CERRAR, TOMAR). Administrador de prueba «Admin TICDS» (existe en la cuenta; no es un recurso nuevo).

**Flujos nuevos** (cubiertos por la 0017: carpeta 855269, prefijo `PRUEBA-BVA-`, sin conectar a entradas): bloque 1 — CORPORATIVO, MARCAR-CORPORATIVO, DESMARCAR-CORPORATIVO, CARGAR-PEDIDO-SINTETICO, ALISTADO, PREFACTURA, PREFACTURA-OK, ORDEN-DOMICILIO; bloque 2 — NOVEDAD, ENCUESTA, ENCUESTA-CADUCA.

**Nuevos de la cuenta (bloque 2, línea de Henry)**: 12 en la línea A (`intervencion-henry-2026-11-24.md`): etiquetas `PRUEBA_BVA_cliente_corporativo`, `_novedad_pendiente`, `_por_alistar`, `_prefactura_cambios`, `_encuesta_baja`; campos «Texto» `PRUEBA_BVA_corp_negocio`, `_corp_tercero`, `_bva_novedad_txt`, `_bva_valor_cobrar`, `_bva_encuesta_nota`, `_bva_encuesta_estado`; campo del bot «Texto» `PRUEBA_BVA_bot_info_recoger`. Línea B opcional: `PRUEBA_BVA_corp_asesor` («Texto»).

## 6. Plan de construcción en el panel

Lo invoca una persona (skill `construir-en-sandbox`). Reglas de cada sesión: `propuestas/2026-11-20-bot-ventas-atencion-v2/plan-pruebas-sandbox.md` §9 (hora con PowerShell `Get-Date` o «Hora Local», L-148; contacto de prueba por búsqueda o URL; nada de Ajustes salvo lo autorizado; parada ante cualquier efecto en otra persona). Antes de cada recurso, `cli.py permitir … --recurso <cadena>`.

### Bloque 1 · construible ya (sin recursos nuevos)

| Paso | Qué se hace en el panel | Código | Comprobación |
|---|---|---|---|
| 1.0 | Preparación: hora real; `permitir` de la carpeta; leer (sin cambiar) que las reglas de Disparadores siguen inactivas; URL con `acc=1207246&folder=855269` | plan §9 reglas 4-5 | Registro de la sesión |
| 1.1 | «Crear Nuevo» de 8 flujos vacíos: `PRUEBA-BVA-CORPORATIVO`, `-MARCAR-CORPORATIVO`, `-DESMARCAR-CORPORATIVO`, `-CARGAR-PEDIDO-SINTETICO`, `-ALISTADO`, `-PREFACTURA`, `-PREFACTURA-OK`, `-ORDEN-DOMICILIO`. Esperar a que abra el diálogo antes de escribir; apagar «Estado» y «Bandeja de Entrada» de cada uno | FLU-01; L-91 | Lista recargada: 37 flujos, los 8 nuevos con nombre exacto y apagados |
| 1.2 | Sonda en el editor de CORPORATIVO, **sin guardar** lo que no se use, y registrar: (a) abrir «Notificar a Administradores» y leer sus opciones (H-30); (b) buscar escribiendo en el selector de acciones «Marcar Conversación como Continuación» y «Asignar conversación a un administrador» (V-PP-02); (c) en una condición, buscar el criterio «Etiquetas» (V-PP-06). La condición «Interactuado en las últimas 24h» ya consta en la cuenta (2026-11-08): no hace falta buscarla. Respaldos si algo no existe: `diseno/flujos.json` (Round Robin solo con «Admin TICDS»; omitir Continuación; rama E1 solo por campo) | DES-03; FLU-05; HUM-03; HUM-09 | CP-343, CP-351 en el registro |
| 1.3 | Construir CORPORATIVO (pasos 1-4 de `diseno/flujos.json`): Establecer campo, Condición por `bva_modo`, ramas dentro y fuera con mensajes, nota, asignación a «Admin TICDS», transferir a humano con «Notificar» **desmarcado**, Continuación, etiqueta y estado. Cada rama de cada condición con salida conectada | FLU-05; HUM-01; HUM-03; HUM-09; CAM-02 | «Éxito» al publicar; pasos releídos tras recargar |
| 1.4 | Construir MARCAR-CORPORATIVO, DESMARCAR-CORPORATIVO y CARGAR-PEDIDO-SINTETICO | DES-03; CAM-02; FLU-10 | Releídos tras recargar |
| 1.5 | Construir ALISTADO, PREFACTURA (sin el paso 0), PREFACTURA-OK y ORDEN-DOMICILIO, con la condición «Interactuado en las últimas 24h» en PREFACTURA (paso 1) y PREFACTURA-OK (paso 2). **Toda rama conectada** («si no → paso N» de `diseno/flujos.json`; «nada» = acción inocua «Limpiar PRUEBA_BVA_bva_respuesta_libre»): en PREFACTURA-OK la rama No va directa a la nota N-PREFACTURA-OK | DES-03; HUM-09; FLU-05; WA-01 | «Éxito» al publicar; releídos |
| 1.6 | Copias antes de cambiar: abrir «Versiones del Flujo» de ENTRADA, ETAPA-ALISTANDO y ETAPA-LISTO y anotar fecha y hora de la versión vigente; copiar el prompt de AG-POSTVENTA al registro | FLU-02; HOR-05 | Registro de la sesión |
| 1.7 | ENTRADA: **recargar el editor** (L-149) → nueva Condición #5 (corporativo) → Iniciar CORPORATIVO; por defecto → Condición #3; repuntar las dos acciones de modo a la #5 | FLU-05; L-149 | «Éxito»; recorrido de pasos releído tras recargar |
| 1.8 | ETAPA-ALISTANDO: nota N-ALISTAR + Continuación (+ «Notificar» solo si 1.2 lo permite) antes del mensaje | HUM-09; HUM-06 | Releído |
| 1.9 | ETAPA-LISTO: condición `bva_sede` tiene valor en la rama recoger → mensaje actual o M-ETAPA-LISTO-RECOGER-SIN-SEDE | FLU-05 | Releído |
| 1.10 | AG-POSTVENTA: añadir las líneas de `diseno/cambios-agente-postventa.md`; guardar | IA-04 | Prompt releído entero tras recargar |
| 1.11 | Apagar «Estado» y «Bandeja» de los 37 flujos | L-91 | Lista recargada (todas las páginas): 0 interruptores encendidos |
| 1.12 | Registrar en `evaluaciones/2026-11-20-bot-ventas-atencion-v2/` (archivo de construcción del día) lo hecho, ids de flujo y hallazgos | AGENTS.md §3 | — |
| 1.13 | Sesión de pruebas del bloque 1, **solo fuera del horario de chat** (V2-PP-03). **Antes**: hora real; acumulado de llamadas de IA + estimación (≈22, con CP-307) ≤ 250; anotar etiquetas, campos declarados y asignación del contacto de prueba (se restaura a ese estado al final, V2-PP-06); contacto **sin asignar** (si lo está, anotar a quién y desasignar); bot pausado comprobado tras recargar. **Orden** (`casos-prueba.json` «orden_de_ejecucion»): CP-339 con la ventana aún cerrada, antes de cualquier mensaje de Henry (V2-PP-02; si la bandeja no deja enviar el flujo, se registra como hallazgo, V2-PP-11) → mensaje de Henry para abrirla → casos sin marca por ENTRADA (CP-335, CP-306, CP-308) → etapas enviadas a mano (CP-310 a CP-313, CP-316 a CP-318, CP-320, CP-334) → CP-332 y CP-333 con la etapa puesta a mano desde la bandeja (V2-PP-05) → **corporativos al final** (MARCAR; `bva_aviso_toca = 1` desde la bandeja, comprobado, V2-PP-01; CP-302; CP-305, CP-336, CP-337; CP-303; CP-301 con envío directo de CORPORATIVO y `bva_modo = dentro` puesto a mano; CP-309; CP-307), con CERRAR + desasignar + recargar + pausar entre casos que pasen por ENTRADA → CP-338. La salvaguarda 3b y el silencio en modo humano (CP-304) **no** se prueban con el bot pausado | PRU-05; PRU-06 | Registro de la sesión con llamadas reales; evaluación independiente |

### Bloque 2 · necesita la línea de Henry

| Paso | Qué se hace | Código | Comprobación |
|---|---|---|---|
| 2.0 | Henry aplica la línea A (o A+B) en `politica.json` | — | `permitir` de cada cadena: PERMITIDO |
| 2.1 | Crear en la carpeta el primer campo y la primera etiqueta; recargar y comprobar el nombre guardado; crear los demás con su tipo; el campo del bot con el texto sintético | CAM-01; CAM-02; L-131; L-133 | Búsqueda tras recargar: nombres y tipos exactos |
| 2.2 | Crear `PRUEBA-BVA-NOVEDAD`, `PRUEBA-BVA-ENCUESTA` y `PRUEBA-BVA-ENCUESTA-CADUCA` (vacíos, apagados) y construirlos; NOVEDAD con la lista construida + ampliación | FLU-01; FLU-05; FLU-06; HUM-09 | Releídos tras recargar |
| 2.3 | Copias (FLU-02) y cambios: ENTRADA (E1b, E2 antes de la #5), CORPORATIVO (N-CORP ampliada; opción B si se eligió), MARCAR/DESMARCAR, ETAPA-ALISTANDO (`por_alistar`), ALISTADO, PREFACTURA (paso 0), ORDEN-DOMICILIO (valor), ETAPA-LISTO (información para recoger), ETAPA-FINALIZADO (tres ramas de F2, todas a F3; inicia ENCUESTA-CADUCA) y CERRAR (C0; C1 con su rama «si no» a la acción inocua). Recargar el editor antes de usar «Iniciar Flujo» hacia los flujos nuevos | FLU-02; FLU-05; L-149 | Releídos tras recargar |
| 2.4 | Apagar todo y registrar | L-91 | 0 interruptores encendidos |
| 2.5 | Pruebas con las mismas reglas que 1.13 (contacto sin asignar, corporativos al final, CERRAR + desasignar + pausar entre casos; tras el CERRAR de CP-321 hay que volver a pausar el bot antes de que Henry responda la encuesta). Acumulado de IA + ≈15 ≤ 250. Casos: CP-314, CP-319, CP-321, CP-326, CP-328 a CP-331, CP-346 a CP-350 → CP-322 a CP-325 → CP-327, CP-340, E2E-42; E2E-41 en sesión propia; CP-345 opcional | PRU-05; PRU-06 | Evaluación independiente |

### Bloque 3 · nivel 3, publicación o decisiones del negocio (no se construye ahora)

1. **Lista real de corporativos**: decisión de Henry sobre tratamiento de datos (U20, decisión 6 de la v2.0). El archivo, si llega, solo en `clientes/mi-futuro/privado/` (fuera de Git). Carga en la cuenta de producción con la etiqueta y los campos de producción por importación (CAM-04; H-34; posible cobro si se supera el plan) o, si son pocos, marcándolos desde la bandeja. Lo hace Henry o se hace con nivel 3.
2. **Usuarios de LucidBot** para alistadores y caja, con sus permisos (HUM-08, Ajustes): Henry o el negocio.
3. **Avisos y reparto reales**: destinatarios de «Notificar a Administradores», reparto de corporativos (Round Robin o asesor fijo), supervisor de encuestas bajas.
4. **Aviso automático a domiciliarios**: opción A o B de §3.6, con su ficha (`integrador-n8n` para B) y la rotación de la Key antes.
5. **Publicación**: dentro de las puertas de la v2.0 (`propuestas/2026-11-20-bot-ventas-atencion-v2/propuesta.md` §8), con los casos `critico` de este paquete aprobados por la evaluación independiente.

## 7. Fase 5 · Casos de prueba

`casos-prueba.json`: 51 casos (33 críticos) y 2 escenarios de extremo a extremo; mínimos PRU-05, PRU-06 y PRU-07 aplicados (PRU-01 a PRU-04 no aplican, con motivo). Adversos incluidos: instrucciones embebidas (CP-308), fuera de horario (CP-302, CP-335), pedido ambiguo con encuesta pendiente (CP-324, CP-325), cliente molesto (CP-334), petición de otro cliente (CP-336), dato sensible (CP-330, CP-337). Todos con datos sintéticos.

## 8. Revisión de textos (2026-11-24)

Script sobre `diseno/mensajes.md` §1 y §3 (13 textos al cliente o guía): **0 apariciones** de «usted», «tú», «confirmado», «pagado», «va en camino», «ya salió», «está listo», «$», «pesos», «cuesta», «minutos», «llega en», «cédula», «documento» y las frases prohibidas de G1; «Gracias por comprar» solo en RG-ENTREGADO-ENCUESTA (1). Es el caso CP-341.

## 9. Reversión

- **Bloque 1**: ENTRADA, ETAPA-ALISTANDO y ETAPA-LISTO vuelven a la versión anotada en 1.6 («Versiones del Flujo» → Restaurar → Publicar; FLU-02, documentada y sin probar en la cuenta; si falla, se quitan a mano los pasos añadidos, que están listados en `diseno/flujos.json`). El prompt de AG-POSTVENTA vuelve a la copia del registro. Los 8 flujos nuevos se apagan y no se borran. El contacto de prueba se desmarca con DESMARCAR-CORPORATIVO y CERRAR, y se comprueba bot activo tras recargar.
- **Bloque 2**: igual para los flujos cambiados; los recursos nuevos se dejan de usar y no se borran sin decisión de Henry; Henry quita las entradas de `politica.json` si quiere cerrar la autorización.
- Ninguna reversión toca producción, porque nada de esto está conectado a la entrada real.

## 10. Huecos y coordinación

- **Huecos** (detalle en `conocimiento-aplicado.json`): H-30 destinatarios de «Notificar»; H-31 botones en modo humano; H-32 filtros por campo; H-33 re-entrada a ENTRADA; H-34 importación sobre contactos existentes; H-35 variables del sistema en notas; H-36 cerrado en parte (la condición «Interactuado en las últimas 24h» existe; falta ver su rama No); H-37 mensajes de bandeja sin firma; y las acciones por ver en la sonda 1.2 (Continuación, asignar a un administrador, condición por etiqueta). Todos se cierran con una sonda o un caso del bloque 1 o 2; ninguno necesita `actualizar-conocimiento` ahora. Lo que se compruebe pasa anonimizado a `conocimiento/lucidbot/` (fase 8).
- **Coordinación pendiente** (no se lanzó ningún especialista en esta tarea; sin dos escribiendo el mismo archivo): `analista-crm-segmentacion` revisa etapas, etiquetas, el embudo y el valor provisional `corporativo` (§3.9, §3.8); `optimizador-prompts-flujos` pule `diseno/mensajes.md` y `diseno/cambios-agente-postventa.md`; `integrador-n8n` prepara la ficha de la opción B de §3.6 cuando el negocio diga qué software usa; `evaluador-independiente` evalúa este paquete (fase 7, la lanza quien encargó la tarea).

## 11. Preguntas para Henry (máximo 3)

1. **Corporativos**: ¿tiene cada uno una asesora fija o se reparten como el resto? (Supuesto: se reparten. Si tienen fija, se aplica la línea A+B y la lista necesita la columna de asesora.) ¿Y fuera de horario deben quedar ya asignados y en modo humano (supuesto S-PP-2)?
2. **Alistador y caja**: ¿quién envía la prefactura (el alistador, caja o el asesor) y tendrán usuario propio en LucidBot con permiso para ver todas las conversaciones o solo las asignadas?
3. **Domiciliarios**: ¿cuál es el «software propio» (o el servicio de la empresa de domicilios) y prefiere el aviso automático por n8n (opción B) o por WhatsApp a cada domiciliario (opción A)? Mientras tanto queda la nota para copiar (opción C).

## 12. Lo que esta propuesta no hace

No toca el panel, la v2.0 ni producción; no crea recursos; no procesa la lista real; no envía mensajes a nadie; no crea usuarios ni cambia permisos o notificaciones; no conecta n8n ni ninguna integración; no edita `politica.json` ni la decisión 0017 (deja el texto propuesto en la intervención).

## 13. Cambio sobre lo que se está construyendo (para aplicar después del paso 1.12)

Correcciones de la evaluación que afectan a los pasos 1.0-1.12 que el coordinador está construyendo ahora. Ninguna invalida lo construido; se aplican después, en este orden:

| # | Qué cambia | Flujo o paso | Origen |
|---|---|---|---|
| C-1 | La sonda 1.2 se amplía: buscar «Marcar Conversación como Continuación», «Asignar conversación a un administrador» y el criterio «Etiquetas». **Si no existe** Continuación: quitar esa acción de CORPORATIVO (ramas dentro y fuera), ETAPA-ALISTANDO, PREFACTURA y ORDEN-DOMICILIO. **Si no existe** Asignar a un administrador: sustituirla en CORPORATIVO por «Round Robin» con «Admin TICDS» como único destinatario. **Si no existe** el criterio por etiqueta: la rama E1 de ENTRADA queda solo con «decl_tipo_cliente Es corporativo» | 1.2, 1.3, 1.5, 1.7, 1.8 | V-PP-02, V-PP-06 |
| C-2 | La condición «Interactuado en las últimas 24h» **existe** (2026-11-08): va siempre en PREFACTURA (paso 1) y PREFACTURA-OK (paso 2), no «solo si 1.2 la encontró» | 1.5 | V-PP-05 |
| C-3 | Ramas conectadas: PREFACTURA-OK, rama No → nota N-PREFACTURA-OK; CORPORATIVO, rama fuera, las dos ramas del aviso (y la salida «Continuar» de Iniciar AVISO-6H) → nota; ORDEN-DOMICILIO, rama «sí es domicilio» → paso 2; PREFACTURA, rama Sí de la ventana → paso 2. Donde el diseño decía «nada», acción inocua «Limpiar PRUEBA_BVA_bva_respuesta_libre» | 1.3, 1.5 | V-PP-08 |
| C-4 | Prompt de AG-POSTVENTA: la aceptación de la prefactura va con motivo «estado_pedido», no «cambio» (`diseno/cambios-agente-postventa.md` §2) | 1.10 | V-PP-09 |
| C-5 | DESMARCAR-CORPORATIVO: sin cambio en el flujo (acciones fijas); la restauración de valores previos es manual desde la bandeja | 1.4 (solo procedimiento) | V-PP-07 |
| C-6 | Sesión 1.13 reescrita (contacto sin asignar, corporativos al final, CERRAR + desasignar + pausar, sin probar la 3b con el bot pausado, estimación de IA). No cambia nada construido | 1.13 | V-PP-01, V-PP-11 |

## 14. Correcciones tras la evaluación independiente (2026-11-24)

| Hallazgo | Gravedad | Corrección | Dónde |
|---|---|---|---|
| V-PP-01 | alta | Sesión 1.13 y 2.5 reescritas con la Condición #4 vigente (rama «transferida a humano» quitada a las 11:50 por el coordinador): contacto sin asignar, orden con corporativos al final, CERRAR + desasignar + recargar + pausar entre casos, 3b y CP-304 solo con la entrada real; R-25 y D-PP-8 | §6, §4, §3.1; `casos-prueba.json` (reglas_de_sesion, orden_de_ejecucion, CP-301, CP-304, CP-322); `diseno/flujos.json` convenciones |
| V-PP-02 | media | Continuación y asignar a un administrador pasan a «documentadas, no vistas en la cuenta»; sonda 1.2 ampliada; respaldos; R-19 abierto | §3.2, §4, §6, §13 C-1; `diseno/flujos.json`; `conocimiento-aplicado.json` áreas 5 y 6; CP-351 |
| V-PP-03 | media | Lista de NOVEDAD = lista construida + ampliación; R-08 parcialmente mitigado y abierto; excepción EX-NOVEDAD declarada (la confirma Henry); regla del alistador; casos adversos CP-346 a CP-349 | §1, §3.4, §4; `diseno/flujos.json` convenciones; `diseno/mensajes.md`; `diseno/procedimiento-roles.md` |
| V-PP-04 | media | No corresponde a este paquete (fallos de la suite ajenos); lo resuelve la sesión principal o Henry | — |
| V-PP-05 | baja | «Interactuado en las últimas 24h» comprobada en la cuenta; rama No por observar; CP-339 centrado en la ventana cerrada | §3.10, §4 R-02, §6; `conocimiento-aplicado.json` área 9 |
| V-PP-06 | baja | Condición por etiqueta añadida a la sonda 1.2, con respaldo por campo | §6, §13 C-1; `diseno/flujos.json` E1 |
| V-PP-07 | baja | DESMARCAR con acciones fijas; restauración manual desde la bandeja | `diseno/flujos.json`; CP-307 |
| V-PP-08 | baja | Conexión de cada rama indicada en el diseño y en 1.5 y 2.3 | §6, §13 C-3; `diseno/flujos.json` (convención «ramas_conectadas») |
| V-PP-09 | baja | Aceptación de prefactura con motivo «estado_pedido» | `diseno/cambios-agente-postventa.md` |
| V-PP-10 | baja | Evidencia de CP-316 redactada («resuelto» o «vacío») | CP-316; R-23 |
| V-PP-11 | baja | Estimación de llamadas de IA por bloque y acumulado antes de cada sesión; R-26 | `casos-prueba.json` «estimacion_ia»; §6 |
| V-PP-12 | baja | Flujo ENCUESTA-CADUCA (24 h); residual aceptado R-24; CP-350 | §3.7, §4, §5; `diseno/flujos.json` |
| V-PP-13 | baja | Valor provisional `corporativo` registrado y enviado a la revisión del embudo | §3.9, §10; `conocimiento-aplicado.json` área 8 |
