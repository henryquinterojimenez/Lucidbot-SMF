# Avisos por WhatsApp al alistador y al domiciliario, y resumen de cada conversación en notas y CRM

> Cliente: `mi-futuro` · cuenta 1207246 · carpeta `PRUEBAS-BVA-2026-11` (855269) · tablero de prueba «prueba_bva_pedidos» (279321) · Tarea T-20261120-01 · 2026-11-24 · Procedimiento PROC-CONSTRUIR-BOT-v1, fases 0 a 6 (la fase 7, evaluación independiente, la lanza quien encargó la tarea) · Agente `arquitecto-bot`.
> Estado: **propuesto, versión 1.3**, corregido tras tres evaluaciones independientes (`evaluaciones/2026-11-24-avisos-equipo-whatsapp/resultado.json`, `resultado-2.json` y `resultado-3.json`, no aprobadas; la tercera sin hallazgos altos; correcciones en §16, §17 y §18) y con los datos de las sondas del 2026-11-24 (`evaluaciones/2026-11-24-avisos-equipo-whatsapp/sondas-2026-11-24.md`). Nada construido ni probado. No toca el panel, el navegador ni producción. Amplía `propuestas/2026-11-24-bva-proceso-pedido/` (bloques 1 y 2) sin modificar sus archivos.
> Pedido de Henry (textual): «Los alistadores se quejan porque sienten que lucidbot no es amigable, las alertas no le llegan, ¿cómo va un domiciliario que tiene un domicilio? ¿Le debemos crear plantillas de Meta para avisarle?». Propuesta aceptada: armarlo en la carpeta de pruebas con el contacto de prueba haciendo de alistador y de domiciliario, y dejar redactadas las plantillas para que Henry las mande a aprobar. **Requisito añadido el mismo día**: «cada conversación debe siempre arrojar resumen por notas en cada flujo donde creas que deben estar y esa información debe trasladarse al CRM» (§7 y `diseno/notas-crm.md`).

## Índice del paquete

| Archivo | Contenido |
|---|---|
| `diseno/plantillas-whatsapp.md` | Plantillas `pedido_para_alistar` y `orden_de_domicilio` (Utilidad, español, variables numeradas, botones «enviar flujo»), la opcional de turno y los mensajes libres al equipo dentro de la ventana de 24 h |
| `diseno/flujos.json` | 18 flujos nuevos (equipo, puente de prueba, CRM-SYNC, CRM-COMENTARIO, CRM-CORP, CRM-CIERRE) y los cambios a 24 flujos construidos o diseñados (en 18 entradas) |
| `diseno/notas-crm.md` | Inventario de notas-resumen por flujo, plantillas de texto, paso al CRM, etapas del tablero ↔ `bva_etapa_pedido` |
| `conocimiento-aplicado.json` | Las 17 filas del mapa, decisiones D-AV-1 a D-AV-10 y huecos H-AV-1 a H-AV-15 |
| `casos-prueba.json` | CP-401 a CP-453 (53 casos, 37 críticos) y escenarios E2E-43 y E2E-44, sintéticos, con lo que **no** se puede probar marcado (CP-440, CP-441, E2E-44: nivel 3) |
| `intervencion-henry.md` | Línea 5 definitiva de `politica.json` (opción 1, 141 entradas, comprobada con `politica.permitir`; sustituye a la línea A del paquete anterior), entradas de plantillas para después de la aprobación de Meta, plantillas a crear en Ajustes, decisiones D-H1 a D-H8 |

## 0. Fase 0 · Ruta y política

- `python herramientas/botops/cli.py permitir mi-futuro escritura_local` → **PERMITIDO** (nivel 2), hoy.
- `permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11` → **PERMITIDO**; `--recurso lucidbot:1207246:pipeline:PRUEBA-BVA-PEDIDOS` → **PERMITIDO** (el tablero ya está declarado).
- `envio_mensaje` → **BLOQUEADO** (requiere nivel 3); `escritura_externa` → **BLOQUEADO**. Consecuencia directa: **en esta etapa nada puede escribir al número de un alistador o domiciliario real** ni llamar a n8n o a la API de LucidBot. Todo lo construible usa solo el contacto de prueba.
- La Key de la cuenta (y la variable del sistema `{{api_key}}`, que la contiene: `conocimiento/lucidbot/sintesis-plataforma-api-crm.md:118`) **no la usa Claude** (AGENTS.md §2.6). Toda opción que la necesite queda marcada «solo Henry».
- Producto: **LucidBot** para todo lo construible (`conocimiento/lucidbot/ecosistema/criterios-seleccion.md:29`). **n8n** solo como puente de producción, nivel 3 (`criterios-seleccion.md:33`; frente 8 del perfil, `clientes/mi-futuro/perfil.md:21` y `:29-34`). LucidCalls descartado (el cliente no lo usa, `perfil.md:8`).
- Datos: solo sintéticos.

## 1. Fase 1 · Necesidad

| Punto | Contenido |
|---|---|
| Objetivo | Que el alistador y el domiciliario **reciban el aviso en su WhatsApp** y respondan con un botón, sin abrir el panel de LucidBot; que su botón actualice el pedido del **cliente** (etapa, nota, tarjeta del CRM, mensaje al cliente). Y que cada conversación deje un resumen en notas que pase al CRM |
| Problema hoy | El aviso al equipo es «Notificar a Administradores» (construido en ETAPA-ALISTANDO y ORDEN-DOMICILIO, solo a «Admin TICDS»: `evaluaciones/2026-11-24-bva-proceso-pedido/construccion-bloque1.md:25`, `:32`). Esa acción llega **por correo o Messenger** según la cuenta de acceso (HUM-06 paso 1, `conocimiento/lucidbot/procedimientos/lucidbot.md:599`; observada en video). Es la explicación más probable de «las alertas no le llegan» (inferencia; nadie ha comprobado a dónde llega en esta cuenta: sonda SO-4) |
| Público | Interno: alistadores y domiciliarios propios (supuesto SUP-AV-1). Los clientes siguen como hoy |
| Canal | WhatsApp, mismo número del supermercado. Grupos de WhatsApp: **no** (la API no puede pertenecer a grupos; `conocimiento/lucidbot/videos/fichas/2026-11-10-X09zm4AF2Qg.md:18`, observada en video) |
| Horario | El del equipo, no el del chat: el aviso sale cuando una persona lanza la etapa |
| Procesos | Alistador: «Pedido para alistar» → «Listo» (pasa a caja) o «Falta algo» (novedad al cliente a nombre del supermercado). Domiciliario: «Orden de domicilio» → «Recogido» (aviso al cliente) y «Entregado» (cierre y encuesta). Turno: «Estoy en turno» abre la ventana de 24 h |
| Cuándo pasa a una persona | Siempre hay un asesor dueño de la conversación del cliente (D-PP-3 del paquete anterior). Si el aviso al equipo falla, nota al asesor |
| Datos que pide | Al alistador, la novedad (texto). Al asesor, la dirección y el valor a cobrar para la orden (campos que escribe desde la bandeja) |
| Integraciones | Ninguna en nivel 2. Puente de producción por n8n (nivel 3, §4.3) |
| Métrica | §5.8 |
| Límites | El bot **nunca** dice al cliente precio, total, existencias ni tiempos; el valor a cobrar va solo al domiciliario. «Ganado» en el CRM **no** es compra verificada (`docs/modelo-comercial.md:28-30`; CAM-05, `lucidbot.md:760`). No se escribe a nadie distinto del contacto de prueba |

**Supuestos marcados** (no dichos por Henry):

| Id | Supuesto | Si es falso |
|---|---|---|
| SUP-AV-1 | Los domiciliarios a avisar son **propios**; los de la empresa externa (la solicitud externa de producción a un servicio de domicilios, `versiones/2026-11-20-mi-futuro-v3/flujos/manuales-6-pedido-listo-para-entrega.md:10`) siguen por esa vía | Si todos son externos, la orden de domicilio por WhatsApp no aplica; queda la integración existente |
| SUP-AV-2 | Cada alistador y domiciliario acepta recibir mensajes del número del supermercado en su WhatsApp personal o de trabajo | Sin aceptación no se le escribe (decisión D-H2) |
| SUP-AV-3 | Un alistador lleva **un pedido a la vez** (el botón «Listo» se aplica al último aviso recibido) | Con varios simultáneos hace falta el puente n8n con emparejamiento (§4.3) o escribir el código del pedido |
| SUP-AV-4 | Tarjeta del CRM solo para pedidos (etapa `solicitado` en adelante) y corporativos; las consultas y quejas solo dejan nota | Variante: tablero aparte de atención (CAM-03 admite «Support Center», `lucidbot.md:734`) |

## 2. Qué se conserva y qué cambia

| Tema | Hoy (construido o diseñado) | Con esta propuesta | Por qué |
|---|---|---|---|
| Aviso al equipo | «Notificar a Administradores» a «Admin TICDS» | Se **conserva** como respaldo y se añade el aviso por WhatsApp (equipo) | El correo o Messenger no llega a tiempo al celular del alistador |
| Clic del alistador | En el panel, «Enviar flujo» ALISTADO | Botón «Listo» en su WhatsApp; el panel sigue disponible | Pedido de Henry |
| Novedad | Bloque 1: a mano en el chat; bloque 2: campo + NOVEDAD | «Falta algo» en el WhatsApp del alistador → misma NOVEDAD del bloque 2 (con su salvaguarda) | Un solo camino de salida al cliente |
| Orden de domicilio | Nota para copiar (ORDEN-DOMICILIO) | Nota + aviso al domiciliario por WhatsApp | Pedido de Henry |
| Recogido / Entregado | La persona lanza ETAPA-LISTO / ETAPA-FINALIZADO | El botón del domiciliario los lanza | Mismos flujos de cliente, otro disparador |
| Entrada | ENTRADA trata todo número como cliente | Primera condición: contacto con etiqueta `equipo` → menú del equipo, sin IA | Un alistador que escribe no debe recibir el bot de ventas |
| Notas | Solo en algunos flujos | Nota-resumen en todo flujo de etapa o de paso, y campo `bva_resumen_crm` | Requisito de Henry |
| CRM | Sin tarjeta en la carpeta de prueba | CRM-SYNC (solo flujos de etapa) crea y mueve; CRM-COMENTARIO, CRM-CORP y CRM-CIERRE; CERRAR solo cierra pedidos intermedios (tablero 279321) | Requisito de Henry |

## 3. El problema central: el mensaje entre contactos

Un flujo de LucidBot corre **en la conversación de un contacto**. El aviso al alistador tiene que salir en **otra** conversación (la del número del alistador). Opciones, con fuente y estado:

| Opción | Cómo | Fuente | Estado | Requisitos | Valoración |
|---|---|---|---|---|---|
| **O1. «Notificar a Administradores»** | Acción de flujo; el destinatario es un usuario del panel | DES-03 (`lucidbot.md:512`); HUM-06 paso 1 (`lucidbot.md:599`) | Acción **comprobada en la cuenta** (deja elegir destinatarios y texto, `construccion-bloque1.md:32`). Canal de entrega (correo o Messenger): **observado en video, por comprobar en la cuenta** (SO-4) | Cada alistador con usuario del panel (HUM-08) | No llega a WhatsApp. Sirve de **respaldo** y, con `{{inbox_link}}` en el texto, lleva directo a la conversación (variable del sistema documentada, `conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md:72`; no probada en una nota ni en un aviso: SO-9) |
| **O2. Plantilla de la tienda «notificación WhatsApp»** | Tres «Establecer campo» (nombre, número, resumen con enlace) + «disparador de notificación de WhatsApp», que envía al número del campo; la plantilla del aviso lleva un botón «enviar flujo». Sonda 2026-11-24: las plantillas aprobadas de la cuenta (`alerta_cliente_nuevo`, `contacto`, `encuesta_investigacion_digital_mi_futuro_v1`, `gran_50tazo_fruver`, `ruteo_sedes_compra`) son todas de **Marketing**, y `tempo_prueba_aviso` es de Utilidad pero de otro proyecto (`evaluaciones/2026-11-24-avisos-equipo-whatsapp/sondas-2026-11-24.md`). **Ninguna se reutiliza** para el aviso al equipo: un aviso operativo va en Utilidad (D-AV-5) y Marketing cuesta más | HUM-06 paso 2 (`lucidbot.md:600-601`); `videos/fichas/2026-10-25-Eyov0r-NJdY.md:45-48`; `videos/fichas/2026-11-08-iZdd6K_kjSA.md`; en V3 los administradores a notificar van en campos del bot (`videos/fichas/2026-11-08-5tOVSeR2cXw.md`, [01:33-02:19]) | **Observada en video**; la estructura del disparador **no se mostró** (`Eyov0r-NJdY.md:62`). El ponente dice que el disparador «envía la información a través del API» (`Eyov0r-NJdY.md:46`): **por comprobar** si lleva dentro la clave de la cuenta | Instalar la plantilla crea una carpeta con flujos (FLU-09) fuera de 855269 → autorización de Henry; plantilla de WhatsApp aprobada; número con prefijo de país | Es la vía **más nativa** para que el aviso salga al número del alistador. **No resuelve la vuelta** (§4): su botón abre un flujo en la conversación del administrador, no en la del cliente |
| **O3. API de LucidBot desde una «Solicitud de API externa»** | El flujo del cliente llama a `POST /contacts` (teléfono + `actions`: `set_field_value`, `send_flow`) o a `POST /contacts/{id}/send/{flow_id}` | DES-04 (`lucidbot.md:519-531`); `conocimiento/lucidbot/api-swagger.md:87`, `:92`; API-05 (`lucidbot.md:999-1007`) | **Documentada en la especificación, no probada** (solo `GET /accounts/me` está comprobado, `lucidbot.md:976`) | La cabecera `X-ACCESS-TOKEN` lleva la Key o `{{api_key}}` → **solo Henry** la configura; nivel 3 (`envio_mensaje`, `escritura_externa`) | Funciona sin n8n, pero deja la Key en un nodo que ve todo editor de flujos (el mismo hallazgo que el nodo de domicilios de producción, `manuales-6-pedido-listo-para-entrega.md:23`). **No recomendada** |
| **O4. n8n como puente** | El flujo del cliente envía a un webhook de n8n `{{user_id}}` y los datos del pedido; n8n elige a la persona en turno y usa la API (credencial guardada en n8n) para llenar sus campos y enviarle el flujo del aviso | DES-04 (saliente documentada); `conocimiento/lucidbot/ecosistema/matriz-integraciones.md:96-97` (LucidBot → n8n documentada parcial; n8n → LucidBot documentada); INT-04 (`lucidbot.md:921-929`, mención en video) | **Por comprobar** de extremo a extremo; ninguna pieza probada en esta cuenta | Nivel 3; Key en una credencial de n8n que crea Henry; secreto propio del webhook (sin firma documentada, `matriz-integraciones.md:96`); ficha del `integrador-n8n` | **Recomendada para producción**: la Key no queda en LucidBot, n8n lleva el turno y empareja aviso ↔ pedido (resuelve SUP-AV-3) |
| O5. Make o Zapier | Acción «Enviar flujo al usuario» | INT-05 (`lucidbot.md:931-943`), documentada | Documentada, no usada por el cliente | Cuenta y coste nuevos | Descartada frente a n8n (frente 8) |
| O6. Acción nativa de flujo que envíe a **otro** contacto | — | DES-03; DES-01; **sonda del 2026-11-24**: entre las 79 acciones del menú no hay ninguna con ese nombre; las más cercanas son «Iniciar Otro Flujo», «Iniciar Otro Paso», «Iniciar Paso Externo», «Solicitud de API Externa» y disparadores Zapier/Make/Pabbly. En el menú de contenido existe «Solicitud de notificación» (Pro) | **Comprobado que no hay una acción con ese nombre**; «Iniciar Paso Externo» (SO-1b) y «Solicitud de notificación» (SO-2b) **por comprobar** (inferencia sin comprobar: la segunda podría ser la solicitud de notificación de Messenger que cita WA-01) | — | Si SO-1b o SO-2b muestran un envío a otro contacto, sustituye al puente sin Key |
| O7. Telegram | Canal de Telegram de LucidBot para el equipo (admite grupos), sin plantillas | La API de LucidBot acepta `channel: telegram` en envíos (`api-swagger.md:93`); el catálogo comercial cita Telegram (`ecosistema/catalogo.md:83`); **el canal aparece en Ajustes > Canales de la cuenta** (`evaluaciones/2026-11-24-avisos-equipo-whatsapp/sondas-2026-11-24.md`) | Canal visto en la cuenta; uso para avisos **por comprobar**; fuera del alcance de esta propuesta | Nivel 3; que el equipo use Telegram | Alternativa si el negocio prefiere un grupo |

**Recomendación (D-AV-1).**
1. **Ahora (nivel 2)**: construir en la carpeta todo lo que vive **en la conversación del equipo** (aviso con botones, «Estoy en turno», captura de la novedad, respuestas) y los flujos del cliente que esos botones disparan, unidos por un **puente de prueba** (PUENTE-ALISTAR y PUENTE-DOMICILIO): con el contacto de prueba en los dos papeles, el puente es un simple «Iniciar Flujo» en el mismo contacto. Así los flujos del equipo y del cliente son **los mismos** que irán a producción; solo cambia el puente.
2. **Respaldo inmediato**: «Notificar a Administradores» con un texto corto y `{{inbox_link}}` (O1), una vez que SO-4 confirme a dónde llega.
3. **Producción (nivel 3, decisión de Henry)**: puente **O4 (n8n)**. Si SO-3 muestra que el disparador de O2 envía sin exponer la Key, O2 puede llevar el aviso de ida, pero la vuelta sigue necesitando O4 (o el panel).

## 4. La vuelta del botón

Cuando el alistador toca «Listo» **en su chat**, el flujo del botón corre en **su** contacto. Hay que saber de qué pedido se trata y actualizar campos, etapa y tarjeta **del cliente**.

### 4.1 Identificar el pedido

- El puente copia al contacto del equipo los datos del aviso en campos `eq_*` (nombre de pila del cliente, productos, entrega; al domiciliario además barrio, dirección, pago y valor) y **`eq_cliente_id` = `{{user_id}}` del cliente** (variable del sistema documentada, `conocimiento/lucidbot/sintesis-plataforma-api-crm.md:103`; no probada en la cuenta: SO-9).
- Los flujos del equipo leen **solo** campos `eq_*`. «Listo» usa `eq_cliente_id` para saber a qué cliente aplicar el cambio y, al terminar, vacía los `eq_*`. Un segundo toque sin pedido responde «no hay pedido pendiente» (CP-408).
- Los botones «enviar flujo» de WhatsApp abren un flujo fijo; **no hay en la base un botón con dato variable** (WA-02, WA-03, `lucidbot.md:790`, `:806`): por eso la referencia va en el campo del contacto del equipo, no en el botón.
- Límite (SUP-AV-3): un segundo aviso al mismo alistador antes de que toque «Listo» sobrescribiría `eq_cliente_id`. En prueba, PUENTE-ALISTAR no envía si `eq_cliente_id` ya tiene valor (nota al asesor). En producción lo controla n8n (cola o siguiente persona en turno).

### 4.2 Aplicar el cambio al cliente

| Mecanismo | Fuente | Estado | Uso |
|---|---|---|---|
| A. Mismo contacto («Iniciar Flujo») | FLU-01, DES-03 | **Comprobado en la cuenta** («Iniciar Flujo» se usa en ENTRADA, CORPORATIVO, ETAPA-FINALIZADO) | Solo en prueba (cliente y equipo son el mismo contacto) |
| B. API `POST /contacts/{eq_cliente_id}/send/{flow_id}` y `POST /contacts/{id}/custom_fields/{cf}` | `conocimiento/lucidbot/api-swagger.md:90`, `:92` | **Documentado, no probado**. Por comprobar además que un flujo enviado por API se ejecute en una conversación **en modo humano** (la del cliente lo está durante el alistamiento; desde la bandeja sí funciona, pero por API no hay evidencia) | Producción vía n8n (O4) o, no recomendado, desde LucidBot con la Key (O3) |
| C. El alistador sigue usando el panel para ese clic | HUM-09; «Enviar flujo» desde la bandeja (en uso desde el 2026-11-08) | **Comprobado en la cuenta** | Respaldo sin nivel 3: el aviso (O1 u O2) lleva `{{inbox_link}}`; el alistador abre la conversación y envía ALISTADO |
| D. Acción nativa que escriba en otro contacto | — | **Sin evidencia local; por comprobar** (SO-1) | — |

**Recomendación (D-AV-2)**: **A** en prueba; **B por n8n** en producción; **C** como respaldo desde el primer día. Los flujos del cliente que se disparan (ALISTADO, NOVEDAD, ETAPA-LISTO, ETAPA-FINALIZADO) son los ya construidos o diseñados: no se duplica la lógica.

### 4.3 Puente de producción por n8n (preparado, no construido; nivel 3)

Tres webhooks (detalle para la ficha del `integrador-n8n`, que no se lanzó en esta tarea):

| Webhook | Lo llama | n8n hace | API de LucidBot usada (documentada, no probada) |
|---|---|---|---|
| `aviso-equipo` | PUENTE-ALISTAR / PUENTE-DOMICILIO (cliente), con `{{user_id}}`, rol, sede y los datos `eq_*` | Elige la persona en turno de esa sede y rol; si está ocupada, cola o siguiente; guarda el par persona ↔ cliente; deduplica (`ecosistema/escenarios-y-pruebas.md`, S14) | `POST /contacts/{persona}/custom_fields/{cf}` (cada `eq_*`) y `POST /contacts/{persona}/send/{EQ-AVISO-*}` |
| `turno` | EQ-EN-TURNO / EQ-FIN-TURNO (equipo) | Marca la persona en turno o fuera | — |
| `vuelta` | EQ-LISTO / EQ-FALTA / EQ-RECOGIDO / EQ-ENTREGADO (equipo), con `{{user_id}}` de la persona y `eq_cliente_id` | **Comprueba que ese par existe** (un número del equipo no puede tocar otro pedido); aplica | `send/{ALISTADO}`; para la novedad, `custom_fields/{bva_novedad_txt}` + `send/{NOVEDAD}`; `send/{ETAPA-LISTO}`; `send/{ETAPA-FINALIZADO}` |

Cada llamada desde LucidBot ramifica por `http_status_code` (DES-04, `lucidbot.md:525`): si no es 200, nota al asesor «aviso no enviado: avisar a mano». LucidBot no documenta tiempo de espera, reintentos ni firma (`lucidbot.md:527`): n8n valida un secreto propio y deduplica.

## 5. Fase 3 · Diseño

Detalle paso a paso en `diseno/flujos.json`; textos en `diseno/plantillas-whatsapp.md` y `diseno/notas-crm.md`.

### 5.1 Recorrido

```
Asesor: ETAPA-ALISTANDO ─► nota N-ALISTAR + CRM-SYNC (Alistando) ─► PUENTE-ALISTAR (nota literal, no toca el CRM)
PUENTE-ALISTAR (cliente): copia datos a eq_* ─► [prueba: Iniciar EQ-AVISO-ALISTAR en el mismo contacto]
                                              [producción: solicitud a n8n «aviso-equipo»]
EQ-AVISO-ALISTAR (equipo): ¿interactuó en 24 h? ─ Sí ─► mensaje libre con botones Listo / Falta algo
                                                 └ No ─► plantilla pedido_para_alistar (mismos botones)
  Listo ─► EQ-LISTO: confirma ─► [prueba: Iniciar ALISTADO] / [producción: n8n «vuelta»] ─► vacía eq_*
  Falta algo ─► EQ-FALTA: pide la novedad (Obtener información) ─► eq_novedad_txt
              ─► [prueba: bva_novedad_txt = eq_novedad_txt; Iniciar NOVEDAD] / [producción: n8n]
Cliente: ALISTADO (etapa alistado, nota, CRM-SYNC) · NOVEDAD (salvaguarda del bloque 2, mensaje al cliente)

Asesor: ORDEN-DOMICILIO ─► nota + CRM-SYNC (Listo para despacho) ─► PUENTE-DOMICILIO ─► EQ-AVISO-DOMICILIO
  Recogido ─► EQ-RECOGIDO ─► ETAPA-LISTO (rama domicilio: «ya está con el domiciliario»)
  Entregado ─► EQ-ENTREGADO ─► ETAPA-FINALIZADO (guarda: no se repite; entrega + encuesta) ─► CRM-CIERRE (Entregado, ganado, quita crm_tarjeta) ─► CERRAR (en serie)

Equipo escribe ─► ENTRADA: Condición #0 «etiqueta equipo» ─► EQ-ENTRADA (menú por texto y botones; sin IA)
  «Estoy en turno» ─► EQ-EN-TURNO (abre la ventana de 24 h)   «Terminar turno» ─► EQ-FIN-TURNO
```

### 5.2 Flujos nuevos (carpeta 855269, prefijo `PRUEBA-BVA-`, sin conectar a entradas)

| Flujo | Corre en | Qué hace | Códigos |
|---|---|---|---|
| EQ-MARCAR-EQUIPO / EQ-QUITAR-EQUIPO | equipo (prueba) | Herramientas de prueba: ponen o quitan la etiqueta `equipo`, `eq_rol` y vacían `eq_*` | CAM-01, CAM-02 |
| EQ-ENTRADA | equipo | Menú sin IA: por texto («turno», «terminar», «listo», «falta», «recogido», «entregado») o botones; si no entiende, M-EQ-MENU | FLU-05, FLU-03 |
| EQ-EN-TURNO / EQ-FIN-TURNO | equipo | `eq_en_turno` sí/no, fecha, respuesta. En producción, avisa a n8n | FLU-03, CAM-01 |
| EQ-AVISO-ALISTAR / EQ-AVISO-DOMICILIO | equipo | Ventana → mensaje libre con dos botones; sin ventana → plantilla (WA-03), con relleno de campos vacíos para no dar el error #131008 (`lucidbot.md:794`) | WA-01, WA-03, FLU-05 |
| EQ-LISTO / EQ-FALTA / EQ-NOVEDAD-ENVIAR / EQ-RECOGIDO / EQ-ENTREGADO | equipo | Respuesta a cada botón; guardas de «sin pedido» y de rol; vuelta al cliente | FLU-04, FLU-05, DES-03 |
| PUENTE-ALISTAR / PUENTE-DOMICILIO | cliente | Copian los datos a `eq_*` y lanzan el aviso (prueba) | DES-03 |
| CRM-SYNC | cliente | **Solo desde flujos de etapa** de un pedido vivo: crea la tarjeta (estado abierto) si no hay `crm_tarjeta`, o reutiliza la abierta sin reabrir nada; la mueve según la etapa recién fijada; añade el comentario | CAM-03 |
| CRM-COMENTARIO | cliente | Desde NOTA, TOMAR, RUTAS-FIJAS, ENTREGA, PAGO, NOVEDAD, ENCUESTA: comentario si hay tarjeta abierta; **nunca crea** | CAM-03 |
| CRM-CORP | cliente | Desde CORPORATIVO: sin tarjeta, vacía la etapa heredada y crea un Lead abierto (prioridad alta); con tarjeta, solo comenta | CAM-03 |
| CRM-CIERRE | cliente | Último paso de ETAPA-FINALIZADO y ETAPA-PERDIDO, con la etapa recién fijada: ganado (mueve a «Entregado») o perdido y quita `crm_tarjeta`; no crea tarjetas; su último paso es Iniciar CERRAR | CAM-03 |

### 5.3 Cambios a flujos ya construidos o diseñados

ENTRADA (Condición #0 de equipo), ETAPA-ALISTANDO (PUENTE-ALISTAR), ORDEN-DOMICILIO (PUENTE-DOMICILIO), ALISTADO, ETAPA-LISTO, ETAPA-FINALIZADO, CERRAR, CARGAR-PEDIDO-SINTETICO (dirección sintética), PEDIDO-LISTO y la nota-resumen + CRM-SYNC, CRM-COMENTARIO o CRM-CORP en los flujos de §7. Lista completa en `diseno/flujos.json` («cambios»).

### 5.4 Guarda de equipo en ENTRADA

Primera condición después del Paso Inicial, **antes** de horario e IA: etiqueta `PRUEBA_BVA_equipo` → Iniciar EQ-ENTRADA → fin (FLU-05; existe el criterio «Etiquetas» —**comprobado en la cuenta**; la guarda en sí no se ha ejecutado: CP-403—, `evaluaciones/2026-11-24-bva-proceso-pedido/construccion-bloque1.md:31`). Motivos: el equipo trabaja fuera del horario del chat; nunca debe recibir mensajes de ventas ni gastar llamadas de IA; sus mensajes no deben contarse como clientes. En producción la misma guarda va en el flujo de entrada real (publicación, nivel 3). Riesgo R-AV-7 (empleado que quiere comprar).

### 5.5 Plantillas de WhatsApp

`diseno/plantillas-whatsapp.md`. Dos plantillas de **Utilidad** que solo se usan si la persona no ha escrito en 24 h; lo normal es que «Estoy en turno» abra la ventana y el aviso salga como mensaje libre (WA-01, `lucidbot.md:770-781`, documentada). Coste dicho por un ponente, sin verificar: utilidad ≈ 1 peso colombiano (WA-09, `lucidbot.md:873`). La categoría la decide Meta (WA-02, `lucidbot.md:793`). Las crea **solo Henry** en Ajustes > Canales > WhatsApp > Plantillas y las manda a revisión (WA-02); se declaran en la política solo cuando Meta las aprueba y entonces se insertan en la rama «sin ventana» (WA-03). No se reutiliza ninguna existente: las plantillas aprobadas de la cuenta (`alerta_cliente_nuevo`, `contacto`, `encuesta_investigacion_digital_mi_futuro_v1`, `gran_50tazo_fruver`, `ruteo_sedes_compra`) son todas de **Marketing**, y `tempo_prueba_aviso` es de Utilidad pero de otro proyecto (`evaluaciones/2026-11-24-avisos-equipo-whatsapp/sondas-2026-11-24.md`). **Ninguna se reutiliza** para el aviso al equipo: un aviso operativo va en Utilidad (D-AV-5) y Marketing cuesta más.

### 5.6 Campos, etiquetas y embudo

Recursos nuevos en §10. El embudo no cambia de reglas: el bot solo llega a `pedido_solicitado`; «entregado» se refleja en el CRM como estado **ganado = entregado según el equipo**, nunca compra verificada (solo SIESA, `docs/modelo-comercial.md:28-30`). Revisión pendiente de `analista-crm-segmentacion` (§13).

### 5.7 Integraciones

Nivel 2: ninguna; nada se dispara solo. La acción de flujo «Hojas de Google» (Pro) existe en la cuenta (sonda 2026-11-24): podría registrar pedidos y novedades en la hoja «TICDS-MiFuturo-Datos», pero es escritura externa desde el bot (nivel 3, decisión D-H8) y no sirve para avisar al equipo. Producción: O4 (§4.3), con dueño de cada dato: pedido y conversación en LucidBot; turno y emparejamiento en n8n. Se desactiva quitando la solicitud del PUENTE (vuelve a la nota y a O1). Datos personales al equipo: nombre de pila, barrio y dirección; teléfono solo si Henry lo decide (D-H3).

### 5.8 Medición

Sin línea base de avisos (hoy no se miden). Primer mes = línea base, sin metas (REP-01, `lucidbot.md:1023`).

| Id | Indicador | Cómo |
|---|---|---|
| I-AV1 | Avisos enviados / respondidos con botón | Ejecuciones de EQ-AVISO-* frente a EQ-LISTO, EQ-RECOGIDO, EQ-ENTREGADO (REP-02, `lucidbot.md:1033`) |
| I-AV2 | Avisos que necesitaron plantilla | Ejecuciones de la rama «sin ventana» (coste) |
| I-AV3 | Avisos fallidos | Notas «aviso no enviado» y errores 470 o #131008 (REP-04, `lucidbot.md:1053`) |
| I-AV4 | Tiempo aviso → Listo | Hoy no se puede: `bva_etapa_fecha` es «Fecha» sin hora (hueco del paquete anterior); con n8n, sello de tiempo en n8n |
| I-AV5 | Tarjetas por etapa y estado | Tablero 279321; «ganado» se reporta como «entregado (equipo)» |

## 6. Qué se puede probar con el contacto de prueba y qué no

Con el contacto de prueba **como cliente y como equipo a la vez**, el caso «entre contactos» **no se prueba de verdad**: el puente de prueba es un «Iniciar Flujo» en el mismo contacto, así que no hay dos conversaciones ni dos números.

| Se prueba (nivel 2) | No se prueba (y qué lo probaría) |
|---|---|
| Que el aviso se arma bien (variables `eq_*`, sin huecos) y llega con sus dos botones | Que llegue a **otro número** (O2, O3 u O4; nivel 3, o un segundo número de prueba de TICDS declarado por Henry: D-H4) |
| Que «Listo», «Falta algo», «Recogido» y «Entregado» ejecutan su flujo (si funcionan con el bot pausado: H-31, SO-6) | Que la vuelta encuentre al cliente **desde otra conversación** (API `send/{flow_id}` en un contacto en modo humano) |
| Que la novedad capturada llega al cliente por NOVEDAD con la salvaguarda | Dos alistadores o dos pedidos a la vez (SUP-AV-3) |
| Que ALISTADO, ETAPA-LISTO y ETAPA-FINALIZADO hacen lo mismo lanzados por el botón que desde la bandeja | Que Meta clasifique las plantillas como Utilidad y su coste real |
| La guarda de equipo en ENTRADA (sin IA) | El efecto en la calidad del número si el equipo no responde (HUM-06, `lucidbot.md:603`) |
| La rama «sin ventana» (solo después de aprobar la plantilla y con la ventana del contacto cerrada) | La latencia real del aviso |
| Notas-resumen y tarjeta del CRM en cada etapa | — |

## 7. Requisito añadido: resumen en notas y CRM

Resumen; detalle completo en `diseno/notas-crm.md`.

1. **Notas (D-AV-8)**: cada flujo de etapa, de paso a persona, de cierre y del equipo deja una nota con plantilla fija (solo variables de campos; ningún dato inventado). Antes de la nota, el mismo texto se guarda en `PRUEBA_BVA_bva_resumen_crm` (una sola fuente). Flujos por mensaje (ENTRADA, CLASIFICAR, RUTA salvo sus ramas finales, CONTINUAR, RESPONDER, MULTIMEDIA, AVISO-6H) **no** dejan nota: inundarían la bandeja. Las conversaciones que el bot resuelve solo (información, vacantes, proveedores, saludo) dejan **una** nota por día (guarda `bva_resumen_dia`). Así toda conversación deja al menos un resumen: por NOTA (con IA, ya construida) si pasa a una persona, o por R-BOT si no.
2. **CRM (D-AV-9, corregido por V-AE-01)**: solo los **flujos de etapa** de un pedido vivo pueden crear la tarjeta (CRM-SYNC, con estado abierto: PEDIDO-LISTO, ETAPA-REVISADO si el pedido llegó directo al asesor, y los demás de etapa); CORPORATIVO crea en «Lead» con CRM-CORP; NOTA, TOMAR, RUTAS-FIJAS, PAGO, NOVEDAD y ENCUESTA solo comentan (CRM-COMENTARIO, nunca crea). Descripción al crear = `bva_resumen_crm` (R-PEDIDO o R-REVISADO). En cada cambio de etapa, CRM-SYNC **mueve** la tarjeta y **añade un comentario** con el resumen («agregar comentario», observado en video: `videos/fichas/2026-11-10-EJWjxo93f3w.md:83`; por comprobar en la cuenta: SO-11). Si el comentario no existe, la descripción queda la del alta y el historial vive en las notas del contacto (respaldo).
3. **Etapas** del tablero «prueba_bva_pedidos» (hoy solo «Lead»): Lead · Pedido solicitado · Revisado por asesor · Día siguiente · Alistando · Alistado (caja) · Prefactura · Listo para despacho · Listo para recoger · Con domiciliario · Entregado. **Ganado** solo lo pone CRM-CIERRE desde ETAPA-FINALIZADO (etapa Entregado; entregado según el equipo, **no** compra verificada) y **perdido** CRM-CIERRE desde ETAPA-PERDIDO o CERRAR para un pedido intermedio. CERRAR deja **abiertos** el Lead de un corporativo sin pedido (se reutiliza en su siguiente contacto) y los pedidos **en espera** (día siguiente, listo para recoger o despacho, con domiciliario; se reutiliza la tarjeta al retomarlos). ETAPA-FINALIZADO no se repite (guarda) y la cadena FINALIZADO/PERDIDO → CRM-CIERRE → CERRAR va en serie (v1.3). Invariante: con `crm_tarjeta` puesta, la etapa es del ciclo de esa tarjeta (`diseno/notas-crm.md` §0 regla 6); ninguna etapa se llama «ganado» (CAM-03, `lucidbot.md:741`).
4. **Ajustes del tablero**: «Asignar el contacto a un administrador cuando se asigne una oportunidad» se deja **desmarcado** (evita asignar a personas reales, R-04 del paquete anterior). «Limitar el número de tickets abiertos por contacto» se deja como está hasta SO-12; la duplicidad la evita la etiqueta `crm_tarjeta`. Con varias oportunidades del mismo contacto, las acciones afectan a la última (CAM-03, `lucidbot.md:740`): quien gana o pierde la tarjeta quita la etiqueta en el mismo flujo; después ningún flujo que no sea de etapa puede crear ni mover, y el pedido siguiente crea una tarjeta nueva y abierta. Validado con un modelo sintético local de 12 escenarios (`diseno/notas-crm.md` §4.3); falta la prueba en la cuenta.

## 8. Fase 4 · Riesgos

Recorridas las 23 contradicciones de `conocimiento/lucidbot/procedimientos/lucidbot.md:1177-1200` y las 8 afirmaciones de `conocimiento/lucidbot/ecosistema/afirmaciones-a-verificar.md`. Solo las que tocan este diseño:

| Id | Riesgo | Estado | Cómo / qué lo cierra |
|---|---|---|---|
| R-AV-1 | No hay vía nativa comprobada para escribir a otro contacto | **Abierto** | SO-1, SO-2, SO-3; producción con O4 (nivel 3) |
| R-AV-2 | La vuelta por API en una conversación en modo humano | **Abierto** | Solo se cierra en nivel 3 (prueba de n8n con dos números de TICDS) |
| R-AV-3 | La Key en un nodo (O3) o en `{{api_key}}` | **Mitigado por diseño**: O3 no recomendada; Claude nunca la usa; en O4 la guarda n8n | Henry decide; auditoría de `{{api_key}}` (`sintesis-plataforma-api-crm.md:347`) |
| R-AV-4 | Calidad del número: avisos repetidos a quien no responde (HUM-06, `lucidbot.md:603`; afirmación 8, causa de bloqueos sin causalidad demostrada) | **Parcialmente mitigado**: aviso solo con turno abierto, botones que generan respuesta, un aviso por pedido | I-AV1 en producción |
| R-AV-5 | Meta clasifica la plantilla como Marketing o la rechaza (WA-02, `lucidbot.md:793`; contradicción 12) | **Abierto** | Revisión de Meta; textos sin promoción, sin emojis; ajustar palabras si la reclasifica (`videos/fichas/2026-11-08-7EHCrghp1V8.md:14`) |
| R-AV-6 | Variable vacía → error #131008; reglas de Meta sobre variables (saltos de línea, longitud) **no documentadas en la base local** | **Parcialmente mitigado**: relleno «sin dato» antes de la plantilla; productos en una línea con « · » | CP-418; H-AV-5 |
| R-AV-7 | Un empleado etiquetado `equipo` que escribe como cliente no recibe el bot | **Abierto (bajo)** | M-EQ-MENU explica cómo pedir; decisión D-H5 |
| R-AV-8 | Un segundo aviso sobrescribe `eq_cliente_id` (SUP-AV-3) | **Mitigado en prueba** (PUENTE no envía si ocupado); **abierto en producción** sin n8n | CP-410; O4 |
| R-AV-9 | Toque repetido de «Listo» o «Entregado» | **Mitigado**: los flujos del equipo vacían `eq_*` y responden «sin pedido» | CP-408, CP-416 |
| R-AV-10 | Botones y «Obtener información» con el bot pausado (H-31; C-12: en modo humano el mensaje entrante no ejecutó flujos, `propuestas/2026-11-20-bot-ventas-atencion-v2/plan-pruebas-sandbox.md:192`) | **Abierto** | SO-6, CP-406; respaldo de prueba: EQ-NOVEDAD-ENVIAR desde la bandeja |
| R-AV-11 | Datos del cliente al WhatsApp del domiciliario (nombre, dirección; teléfono si se decide) | **Abierto** (decisión 6 de la v2.0 y D-H3) | Minimización: nombre de pila, barrio, dirección |
| R-AV-12 | Ventana de 24 h del **equipo**: rama No de «Interactuado en las últimas 24h» no observada (contradicción 8) | **Abierto (heredado, R-02)** | CP-419 |
| R-AV-13 | Variables del sistema (`{{user_id}}`, `{{inbox_link}}`, `{{assigned_admin_name}}`) no probadas en notas ni campos (H-35) | **Abierto** | SO-9 |
| R-AV-14 | Notas en exceso (ruido) | **Mitigado**: sin notas en flujos por mensaje; una nota por día en conversaciones del bot | CP-430 |
| R-AV-15 | «Ganado» leído como venta o contado dos veces | **Abierto** (diseño v1.2: ganado solo en CRM-CIERRE con la etapa recién fijada por ETAPA-FINALIZADO, rotulado «entregado (equipo)»; CERRAR nunca pone ganado; un Lead de corporativo con etapa heredada «entregado» no suma ganado). Se cierra al pasar CP-434, CP-444, CP-445, CP-447 y CP-450 en la cuenta | CP-434, CP-444, CP-445, CP-447, CP-450 |
| R-AV-16 | Tarjetas duplicadas o acciones sobre una tarjeta vieja (CAM-03, `lucidbot.md:740`) | **Abierto** (la v1.0 creaba tarjetas tras CERRAR: V-AE-01). Diseño v1.2: solo crean los flujos de etapa, el resto solo comenta, CRM-SYNC reutiliza sin reabrir, el cierre depende solo del ciclo actual, el día siguiente y el Lead sin pedido quedan abiertos. Residual: ejecución cortada entre «Cambiar estado» y «Quitar etiqueta». Se cierra con CP-425, CP-432, CP-433, CP-443 a CP-445, CP-448 y CP-449 | CP-425, CP-432, CP-433, CP-443, CP-444, CP-445, CP-448, CP-449 |
| R-AV-17 | «Agregar contacto al pipeline» no deja elegir etapa (el fotograma no la muestra, `videos/fichas/2026-10-25-druHoS6jJaY.md:47`; el audio sí la nombra, `:18`) | **Abierto** | SO-10; respaldo: agregar + esperar 1 s + mover |
| R-AV-18 | Etiquetas o campos que disparan reglas (CAM-02, `lucidbot.md:726`; API-05) | **No aplica en la carpeta**: las reglas de Disparadores siguen inactivas (se lee en la preparación) | Paso 0 del plan |
| R-AV-19 | Coste de IA | **Mitigado**: nada nuevo usa IA; la guarda de equipo ahorra llamadas | — |
| R-AV-20 | Instalar la plantilla de la tienda (O2) crea flujos fuera de 855269 o sobrescribe (FLU-02, `lucidbot.md:238`) | **Mitigado**: no se instala; SO-3 solo lee | D-H6 |
| R-AV-21 | Orden de subflujos: si «Iniciar Flujo» no espera, una nota o comentario puede llevar el texto de otro flujo (H-AV-15; V-AE-05) | **Parcialmente mitigado**: CRM-* antes de cualquier otro subflujo; PUENTE-* y equipo no tocan `bva_resumen_crm`; cadena de cierre en serie (FINALIZADO/PERDIDO → CRM-CIERRE → CERRAR, v1.3). Queda PEDIDO-LISTO → NOTA (`diseno/notas-crm.md` §4.5). SO-15 dirá si «Iniciar Flujo» es síncrono | CP-416, CP-423, CP-431 |
| R-AV-23 | Un pedido en espera (día siguiente, listo para recoger o despacho, con domiciliario) que nadie retoma deja la tarjeta abierta (V-AE-17) | **Parcialmente mitigado**: procedimiento (se cierra con ETAPA-PERDIDO si no se va a entregar) y PEDIDO-LISTO lo pasa a perdido con R-SUSTITUIDA si llega un pedido nuevo por el chat. **Residual abierto**: (a) si el pedido anterior sí se entregó después, ese perdido es falso y se corrige a mano (la nota lo indica); (b) si el contacto no vuelve a pedir por el chat, la tarjeta sigue abierta hasta que alguien lance ETAPA-FINALIZADO o ETAPA-PERDIDO | CP-452, CP-453 |
| R-AV-24 | Un pedido nuevo que llega directo al asesor después de uno entregado: la guarda de ETAPA-FINALIZADO lo bloquea si nadie lanzó antes un flujo de etapa (la etapa sigue en «entregado») | **Mitigado por procedimiento**: la nota R-FINALIZADO-REPETIDO dice lanzar antes ETAPA-REVISADO. Además, un pedido entregado que nunca tuvo tarjeta no la crea (V-AE-15); queda fuera del tablero, con sus notas | CP-451 |
| R-AV-22 | Un agente crea o envía a Meta una plantilla en el número de producción | **Mitigado**: las `plantilla-wa` ya no se declaran hasta la aprobación (V-AE-02); crearlas y enviarlas lo hace solo una persona | `intervencion-henry.md` §1 y §2.4 |

## 9. Sondas del editor (solo leer; no guardar lo que no se use)

| Id | Dónde | Qué mirar y anotar | Cierra |
|---|---|---|---|
| SO-1 | Editor de un flujo de 855269 > Añadir contenido > Acciones | **Hecha el 2026-11-24**: 79 acciones, ninguna con nombre de envío a otro contacto (`sondas-2026-11-24.md`) | O6 (R-AV-1) |
| SO-1b | Abrir «Iniciar Paso Externo» (sin guardar) | ¿Qué es un «paso externo»? ¿Permite elegir otro contacto? | O6, D |
| SO-2b | Abrir «Solicitud de notificación» (Pro) del menú de contenido (sin guardar) | ¿Canal (Messenger o WhatsApp)? ¿Destinatario? | O2, O6 (H-AV-13) |
| SO-15 | «Ver acciones ejecutadas» de CP-416 | ¿«Iniciar Flujo» espera a que termine el flujo lanzado o sigue enseguida? (la cadena de cierre ya va en serie) | H-AV-15, R-AV-21 |
| SO-14 | Plantilla de Mensaje > `alerta_cliente_nuevo` y `ruteo_sedes_compra` (solo leer texto, variables y botones); buscar qué flujo de producción las usa (lectura) | Solo para conocer qué hace hoy producción con esas dos plantillas de Marketing; **no** se reutilizan para el aviso al equipo | H-AV-14 |
| SO-2 | Herramientas > Disparadores y Acciones > Añadir regla (sin guardar) y, si existe, la lista de «Disparadores AI» | ¿Hay un evento o acción «notificación de WhatsApp»? | O2 (R-AV-1) |
| SO-3 | Tienda o plantillas de flujos (FLU-09) | Ficha de «notificación WhatsApp»: qué instala, si pide la clave o un token, dónde crea la carpeta. **No instalar** | O2, R-AV-3, R-AV-20 |
| SO-4 | Acción «Notificar a Administradores» (abrir, sin guardar) y Ajustes > Administradores (columna «Notificaciones»; evitar Ajustes > General) | ¿Elige canal (correo, Messenger, WhatsApp)? ¿Qué tiene marcado «Admin TICDS»? Tras CP-401, Henry mira si le llegó y por dónde | O1 |
| SO-5 | Mensaje de un flujo > Añadir contenido > Texto > botón | Tipos de botón (iniciar flujo); límite de 3 y 20 caracteres en WhatsApp (DES-04, `lucidbot.md:527`) | Botones de M-EQ-* |
| SO-6 | Prueba CP-406 | ¿El botón ejecuta su flujo con el bot pausado? ¿«Obtener información» captura con el bot pausado? | H-31, R-AV-10 |
| SO-7 | Paso «Obtener información del usuario» | Tipos (Texto), mensaje de no válido, botón «saltar», y la acción «cancelar entrada de usuario pendiente» (`lucidbot.md:263`) | EQ-FALTA |
| SO-8 | Mensaje > «Plantilla de Mensaje Pro» (tras la aprobación) | Que aparezca tras sincronizar; mapeo de cada variable a un campo; rama de cada botón (WA-03) | Rama «sin ventana» |
| SO-9 | Nota de prueba en EQ-MARCAR-EQUIPO | Que `{{user_id}}`, `{{inbox_link}}`, `{{assigned_admin_name}}` y `{{first_name}}` se resuelven (evidencia redactada: «resuelto» o «vacío»; el enlace y el id no se copian) | H-35, R-AV-13 |
| SO-10 | Acción Pipelines > «Agregar contacto al pipeline» | Campos: nombre, valor, descripción, administradores, prioridad, **estado** y **etapa inicial**; si la descripción acepta `{{variables}}` | R-AV-17 |
| SO-11 | Acción Pipelines (lista completa) | «Mover de etapa», «Cambiar estado», «Cambiar valor», «Agregar comentario», ¿«cambiar descripción»? ¿campos personalizados del tablero? | Paso del resumen al CRM |
| SO-12 | Ajustes del tablero 279321 | Qué hace «Limitar el número de tickets abiertos por contacto» (¿la acción falla o actualiza?) | R-AV-16 |
| SO-13 | Condición: valor con variable | ¿Admite «`bva_resumen_dia` Es `{{PRUEBA_BVA_bva_fecha_hoy}}`»? Y el criterio «Tiene oportunidad» (`lucidbot.md:272`) | Guarda de R-BOT; alternativa a `crm_tarjeta` |

SO-1b, SO-2b, SO-2 a SO-5, SO-7, SO-10 a SO-14 se hacen en una sesión de solo lectura (sin recursos nuevos); SO-6, SO-8 y SO-9 necesitan lo construido. SO-2 queda en parte respondida por la sonda del 2026-11-24 (no hay una acción «notificación de WhatsApp»; sí «Solicitud de notificación», que es SO-2b). SO-5: el menú de contenido tiene «Botón» y «Lista de opciones» (sonda 2026-11-24); límites por comprobar.

## 10. Recursos

**Reutilizados (declarados, PERMITIDO)**: carpeta 855269; tablero `pipeline:PRUEBA-BVA-PEDIDOS` (279321); campos `bva_etapa_pedido`, `bva_etapa_fecha`, `bva_productos_txt`, `bva_modalidad`, `bva_barrio`, `bva_sede`, `bva_pago`, `bva_acepta_sustitutos`, `bva_motivo_paso`, `bva_fecha_hoy`, `bva_resumen_pedido`, `bva_respuesta_libre`; flujos construidos.

**Del bloque 2 del paquete anterior (línea A, aún no aplicada; incluida en la opción 1, que la sustituye)**: `bva_novedad_txt`, `bva_valor_cobrar`, `bva_encuesta_*` y los flujos NOVEDAD, ENCUESTA y ENCUESTA-CADUCA (se construyen en el paso 2b). Sin ellos (opción 2), CP-409, CP-411, CP-412, CP-414 y CP-444 no son ejecutables y el valor a cobrar sale «sin dato».

**Nuevos (19; línea en `intervencion-henry.md` §2.2)**: etiquetas `PRUEBA_BVA_equipo`, `PRUEBA_BVA_crm_tarjeta`; campos «Texto» `PRUEBA_BVA_eq_rol`, `_eq_en_turno`, `_eq_turno_fecha`, `_eq_cliente_id`, `_eq_cliente_nombre`, `_eq_sede`, `_eq_productos`, `_eq_entrega`, `_eq_sustitutos`, `_eq_barrio`, `_eq_direccion`, `_eq_pago`, `_eq_valor`, `_eq_novedad_txt`, `_bva_direccion`, `_bva_resumen_crm`, `_bva_resumen_dia`. Las plantillas de WhatsApp `pedido_para_alistar` y `orden_de_domicilio` **no** se declaran ahora: las crea y envía a Meta solo Henry, y se declaran cuando estén aprobadas (`intervencion-henry.md` §2.4; V-AE-02). Opcional (D-H3): `PRUEBA_BVA_eq_cliente_tel`.

**Flujos nuevos (18, cubiertos por la carpeta)**: EQ-MARCAR-EQUIPO, EQ-QUITAR-EQUIPO, EQ-ENTRADA, EQ-EN-TURNO, EQ-FIN-TURNO, EQ-AVISO-ALISTAR, EQ-LISTO, EQ-FALTA, EQ-NOVEDAD-ENVIAR, EQ-AVISO-DOMICILIO, EQ-RECOGIDO, EQ-ENTREGADO, PUENTE-ALISTAR, PUENTE-DOMICILIO, CRM-SYNC, CRM-COMENTARIO, CRM-CORP, CRM-CIERRE (EQ-MARCAR-EQUIPO y EQ-QUITAR-EQUIPO son herramientas de prueba).

**Etapas del tablero**: 10 etapas nuevas en 279321 (recurso ya declarado).

## 11. Plan de construcción en la carpeta 855269

Lo invoca una persona (skill `construir-en-sandbox`). Reglas de sesión: `propuestas/2026-11-20-bot-ventas-atencion-v2/plan-pruebas-sandbox.md` §9 (hora real con PowerShell `Get-Date` o «Hora Local», L-148; contacto de prueba por búsqueda o URL; parada ante cualquier efecto en otra persona). Antes de cada recurso, `cli.py permitir mi-futuro prueba_sandbox --recurso <cadena>`.

| Paso | Qué se hace | Código | Comprobación |
|---|---|---|---|
| 0 | Preparación: hora real; `permitir` de la carpeta y del tablero; leer (sin cambiar) que las reglas de Disparadores siguen inactivas; anotar estado del contacto de prueba (etiquetas, campos, asignación) | plan §9 | Registro |
| 1 | **Sondas de solo lectura** que faltan: SO-1b, SO-2b, SO-3 a SO-5, SO-7, SO-10 a SO-14 (SO-1 ya hecha el 2026-11-24). Anotar nombres exactos. Si SO-1b o SO-2b muestran un envío a otro contacto: parar y replantear el puente con Henry | DES-01, DES-03, FLU-09, HUM-06, CAM-03 | Registro de sondas |
| 2 | Henry sustituye la línea 5 de `politica.json` por la opción 1 (141 entradas; no pega la línea A del paquete anterior) y, si quiere, la ampliación de la 0017 | — | `permitir` de cada cadena: PERMITIDO |
| 2b | Construir el **bloque 2** del paquete `2026-11-24-bva-proceso-pedido` (su §6, pasos 2.1 a 2.4: campos y etiquetas, NOVEDAD, ENCUESTA, ENCUESTA-CADUCA y sus cambios), requisito de CP-409, CP-411, CP-412, CP-414 y CP-444 (V-AE-09) | Paquete anterior §6 | Releídos tras recargar |
| 3 | Crear el primer campo y la primera etiqueta; recargar y comprobar el nombre guardado; crear el resto, todos «Texto» | CAM-01, CAM-02; L-131, L-133 | Búsqueda tras recargar |
| 4 | Tablero 279321: crear las 10 etapas en el orden de `diseno/notas-crm.md` §3; no tocar los dos ajustes | CAM-03 | Tablero recargado |
| 5 | «Crear Nuevo» de los 18 flujos, vacíos, con «Estado» y «Bandeja» apagados | FLU-01; L-91 | Lista recargada |
| 6 | Construir CRM-SYNC, CRM-COMENTARIO, CRM-CORP y CRM-CIERRE (si SO-10/SO-11 cambian algo, aplicar el respaldo de `diseno/notas-crm.md` §5) | CAM-03, FLU-05, FLU-06 | «Éxito»; releídos tras recargar |
| 7 | Construir EQ-MARCAR-EQUIPO, EQ-QUITAR-EQUIPO, EQ-ENTRADA, EQ-EN-TURNO, EQ-FIN-TURNO | FLU-03, FLU-05, CAM-02 | Releídos |
| 8 | Construir EQ-AVISO-ALISTAR y EQ-AVISO-DOMICILIO **solo con la rama de ventana**; la rama «sin ventana» queda con la nota N-EQ-SIN-VENTANA hasta que la plantilla esté aprobada | WA-01, FLU-05 | Releídos |
| 9 | Construir EQ-LISTO, EQ-FALTA, EQ-NOVEDAD-ENVIAR, EQ-RECOGIDO, EQ-ENTREGADO | FLU-04, FLU-05, DES-03 | Releídos |
| 10 | Construir PUENTE-ALISTAR y PUENTE-DOMICILIO (variante de prueba) | DES-03 | Releídos |
| 11 | **Copias antes de cambiar** (falló en el bloque 1, `evaluaciones/2026-11-24-bva-proceso-pedido/construccion-bloque1.md:36`): abrir «Versiones del Flujo» de cada flujo a cambiar y anotar fecha y hora de la versión vigente | FLU-02; HOR-05 | Registro con una línea por flujo |
| 12 | Cambios: ENTRADA (recargar el editor antes, L-149; Condición #0), ETAPA-ALISTANDO, ORDEN-DOMICILIO, ALISTADO, ETAPA-LISTO, ETAPA-FINALIZADO, CERRAR, CARGAR-PEDIDO-SINTETICO, PEDIDO-LISTO y notas-resumen + CRM-* del inventario (`diseno/notas-crm.md` §1) | FLU-05; HUM-09; CAM-03; L-149 | «Éxito»; releídos tras recargar |
| 13 | Apagar «Estado» y «Bandeja» de todos los flujos de la carpeta | L-91 | Lista recargada (todas las páginas): 0 encendidos |
| 14 | Registro en `evaluaciones/2026-11-24-avisos-equipo-whatsapp/construccion.md` con ids y hallazgos | AGENTS.md §3 | — |
| 15 | Sesión de pruebas (`casos-prueba.json`, «orden_de_ejecucion»), fuera del horario del chat, bot pausado salvo lo que Henry autorice para SO-6 | PRU-05, PRU-06 | Evaluación independiente |
| 16 | Cuando Meta apruebe las plantillas y Henry las declare (`intervencion-henry.md` §2.4): SO-8, rama «sin ventana» de EQ-AVISO-*, CP-418, CP-420 y CP-446 | WA-03 | Releídos; casos |

**Fuera de este plan (nivel 3 o decisión del negocio)**: puente n8n (§4.3), plantilla de la tienda (O2), acción «Hojas de Google» (D-H8), contactos reales del equipo, guarda en el flujo de entrada de producción, publicación.

## 12. Reversión

- Flujos cambiados: «Versiones del Flujo» → la versión anotada en el paso 11 → Restaurar → Publicar (FLU-02, documentada, sin probar en la cuenta); si falla, se quitan a mano los pasos de `diseno/flujos.json` («cambios»).
- Flujos nuevos: apagados, no se borran. Etapas del tablero: se dejan; las tarjetas de prueba se cierran (perdido) y no se borran sin decisión de Henry.
- Contacto de prueba: EQ-QUITAR-EQUIPO (quita `equipo`, vacía `eq_*`) y CERRAR; comprobar tras recargar.
- Plantillas: si Meta las aprueba y no se usan, quedan sin efecto; las borra Henry si quiere.
- Política: Henry quita las entradas.
- Nada toca producción.

## 13. Huecos y coordinación

- **Huecos** (detalle en `conocimiento-aplicado.json`): H-AV-1 acción a otro contacto (sin acción con ese nombre; quedan SO-1b y SO-2b); H-AV-2 estructura del disparador de notificación de WhatsApp; H-AV-3 canal real de «Notificar a Administradores»; H-AV-4 `send/{flow_id}` en modo humano; H-AV-5 reglas de Meta sobre variables; H-AV-6 botones con datos variables; H-AV-7 etapa inicial al crear tarjeta; H-AV-8 «agregar comentario» y «cambiar descripción»; H-AV-9 límite de tickets; H-AV-10 condición con variable; H-AV-11 aplicación móvil (solo iOS según un directo, `videos/fichas/2026-11-10-NE_Z6v_3beE.md:94`); H-AV-12 canal Telegram; H-AV-13 «Solicitud de notificación»; H-AV-14 texto de las plantillas aprobadas existentes; H-AV-15 orden de subflujos. Se cierran con las sondas o en nivel 3; H-AV-2 y H-AV-12 podrían pedir `actualizar-conocimiento` (investigador-lucidbot) si SO-2/SO-3 no bastan.
- **Coordinación pendiente** (no se lanzó ningún especialista; nadie más escribió en esta carpeta): `analista-crm-segmentacion` revisa etapas, estados y etiquetas de §7 y `diseno/notas-crm.md`; `integrador-n8n` prepara la ficha del puente §4.3 cuando Henry autorice nivel 3; `optimizador-prompts-flujos` pule `diseno/plantillas-whatsapp.md` y las notas; `evaluador-independiente` evalúa este paquete (fase 7, la lanza quien encargó la tarea).

## 14. Revisión de textos (CP-435, local, 2026-11-24)

Script sobre los bloques de plantilla y las filas M-EQ-* de `diseno/plantillas-whatsapp.md` y R-* de `diseno/notas-crm.md` (39 textos en la v1.0; repetido en la v1.1 sobre los textos corregidos, §16): **0 apariciones** reales de «$», «pesos», «cuesta», «llega en», «minutos», «cédula», «va en camino», «ya salió» (las dos coincidencias de «cuesta» son la palabra «encuesta»); 0 emojis; botones de 5 a 14 caracteres; nombres de plantilla `pedido_para_alistar` y `orden_de_domicilio` solo con minúsculas y guion bajo. Ningún mensaje nuevo va al cliente: los textos al cliente son los ya construidos o diseñados. **v1.1**: 40 textos, con búsqueda por palabra completa y dos términos más («recibido», «precio promedio», por V-AE-03): 0 hallazgos, 0 emojis, mismos botones y nombres.

## 15. Lo que esta propuesta no hace

No toca el panel ni el navegador; no crea plantillas ni las envía a Meta; no escribe a ningún número; no instala plantillas de la tienda; no usa la Key ni `{{api_key}}`; no conecta n8n; no edita `politica.json` ni la decisión 0017; no modifica los archivos del paquete `2026-11-24-bva-proceso-pedido`.

## 16. Correcciones tras la evaluación independiente (2026-11-24, versión 1.1)

| Hallazgo | Gravedad | Corrección | Dónde |
|---|---|---|---|
| V-AE-01 | alta | CRM-SYNC solo desde flujos de etapa (crea con estado abierto o vuelve a abierto); CRM-COMENTARIO, que nunca crea, para NOTA, TOMAR, RUTAS-FIJAS, ENTREGA, PAGO, NOVEDAD y ENCUESTA; CRM-CORP para corporativos (no lee la etapa); el cierre (ganado o perdido) en CERRAR antes de quitar `crm_tarjeta`; ETAPA-FINALIZADO y ETAPA-PERDIDO sin CRM propio. Modelo sintético local: 0 tarjetas tras CERRAR, 1 ganada por entrega, tarjeta nueva y abierta en el pedido siguiente. R-AV-15 y R-AV-16 pasan a **abierto** hasta los casos en la cuenta; CP-425 crítico; casos nuevos CP-443 a CP-445 | §5.2, §7, §8; `diseno/flujos.json`; `diseno/notas-crm.md` §0, §1, §3, §4; `casos-prueba.json` |
| V-AE-02 | media | Fuera de la línea las dos `plantilla-wa` (ahora dan BLOQUEADO); se declaran tras la aprobación de Meta (§2.4 de la intervención); crearlas y enviarlas, solo una persona; línea regenerada y comprobada (141 / 142 / 129 entradas; las 110 actuales en su orden, con el tablero; `recursos_hojas` intacto) | §5.5, §10; `intervencion-henry.md`; R-AV-22 |
| V-AE-03 | media | R-PUENTE-OK → R-PUENTE-LANZADO («lanzado», no «enviado»); R-EQ-AVISO solo en la rama que envía y después del envío («enviado», no «recibido»); R-REVISADO con «Precio: no lo registra el bot» | `diseno/notas-crm.md` §2; `diseno/flujos.json` |
| V-AE-04 | media | Orden de ejecución rehecho: CP-417, CP-413 y la captura con el bot pausado con un aviso pendiente; CP-406 solo el botón; EQ-QUITAR-EQUIPO antes de la encuesta (CP-444) | `casos-prueba.json` |
| V-AE-05 | baja | CRM-* antes de cualquier otro subflujo; PUENTE-* y flujos del equipo con notas literales, sin tocar `bva_resumen_crm`; R-AV-21 | `diseno/notas-crm.md` §0 y §4.5 |
| V-AE-06 | baja | PUENTE-* sin CRM en el inventario; «entonces» explícito en PUENTE-DOMICILIO; CP-428 con el texto de R-PERDIDO; CP-430 con N-NOVEDAD y R-EQ-NOVEDAD; D-AV-3 «criterio comprobado; guarda por probar» | `diseno/notas-crm.md`; `diseno/flujos.json`; `casos-prueba.json`; `conocimiento-aplicado.json`; §5.4 |
| V-AE-07 | baja | Aviso al alistador solo con el nombre de pila; CP-446 (productos en varias líneas); proporción de variables dentro de H-AV-5 | `diseno/plantillas-whatsapp.md`; `diseno/flujos.json`; `casos-prueba.json` |
| V-AE-08 | baja | La intervención dice que la opción 1 sustituye a la línea A del paquete anterior y que esa no debe pegarse | `intervencion-henry.md` §1 |
| V-AE-09 | baja | Paso 2b del plan: construir el bloque 2 antes de las pruebas; con la opción 2, esos casos no son ejecutables | §11; `casos-prueba.json` («dependencia») |
| Sondas 2026-11-24 | — | SO-1 hecha (sin acción a otro contacto por nombre); SO-1b, SO-2b y SO-14 nuevas; plantillas aprobadas existentes; acción «Hojas de Google» (D-H8) | §3, §5.5, §5.7, §9; `conocimiento-aplicado.json` |

## 17. Correcciones tras la segunda evaluación (2026-11-24, versión 1.2)

La línea de política **no cambia** (opción 1, 141 entradas, validada en `resultado-2.json`): la v1.2 no añade campos ni etiquetas; el flujo nuevo CRM-CIERRE queda cubierto por la carpeta 855269.

| Hallazgo | Gravedad | Corrección | Dónde |
|---|---|---|---|
| V-AE-10 | alta | El cierre ya no depende de la etapa heredada. **Invariante**: con `crm_tarjeta` puesta, la etapa es del ciclo de esa tarjeta (la fija un flujo de etapa, o CRM-CORP la vacía al crear un Lead). **Ganado** solo en CRM-CIERRE, lanzado por ETAPA-FINALIZADO con la etapa recién fijada; **perdido** en CRM-CIERRE (ETAPA-PERDIDO) o en CERRAR para un pedido intermedio; CERRAR nunca pone ganado. **Lead de corporativo sin pedido**: queda **abierto** al cerrar y se reutiliza en el siguiente contacto (§3 alineada). Casos CP-447 (corporativo con etapa heredada «entregado» → 0 ganadas nuevas), CP-422 redefinido (Lead reutilizado), CP-448 (Lead → pedido en la misma tarjeta) y CP-450 (cierre cortado a medias sin ganado doble) | `diseno/flujos.json` (CRM-CORP, CRM-CIERRE, cambios de FINALIZADO, PERDIDO, CERRAR, CORPORATIVO); `diseno/notas-crm.md` §0, §1, §3, §4.2, §4.3; `casos-prueba.json` |
| V-AE-11 | media | CERRAR con etapa `dia_siguiente` deja la tarjeta abierta y la etiqueta puesta; al día siguiente CRM-SYNC la reutiliza. Caso CP-449 | Ídem |
| V-AE-12 | baja | CRM-SYNC ya no reabre: con la etiqueta puesta la tarjeta está abierta por construcción; residual declarado en R-AV-16 | `diseno/flujos.json` (CRM-SYNC paso 3); `diseno/notas-crm.md` §4.1 |
| V-AE-13 | baja | (a) CP-409 sin lanzar otro aviso; (b) CP-423 con R-PEDIDO en la descripción y R-CHAT como comentario; (c) excepción a D-PP-8 en el bloque del pedido con equipo; (d) quitar `no_contactar` después de CP-443; (e) paso 1 del plan con SO-1b, SO-2b y SO-14 | `casos-prueba.json`; §11 |
| V-AE-14 | baja | Las plantillas existentes son de Marketing (y `tempo_prueba_aviso`, de Utilidad pero ajena): no se reutilizan; SO-14 queda solo para conocer producción | §3 (O2), §5.5, §9; `diseno/plantillas-whatsapp.md`; `intervencion-henry.md` §1; `conocimiento-aplicado.json` |
| Sonda 2026-11-24 | — | El canal Telegram aparece en Ajustes > Canales: O7 pasa a «canal visto en la cuenta; uso por comprobar» | §3 (O7); H-AV-12 |

Validación local de la lógica v1.2 con un modelo sintético (12 escenarios, `diseno/notas-crm.md` §4.3): una ganada por entrega en todos; el corporativo con etapa heredada «entregado» deja su Lead abierto sin ganado nuevo; el día siguiente cerrado por la noche usa una sola tarjeta y ningún perdido falso. No sustituye a los casos en la cuenta.

## 18. Correcciones tras la tercera evaluación (2026-11-24, versión 1.3)

La línea de política **no cambia** (opción 1, 141 entradas): la v1.3 no añade campos, etiquetas ni flujos.

| Hallazgo | Gravedad | Corrección | Dónde |
|---|---|---|---|
| V-AE-15 | media | (1) **Guarda** al inicio de ETAPA-FINALIZADO: si la etapa ya es `entregado`, solo la nota R-FINALIZADO-REPETIDO (sin mensaje, encuesta, CRM ni CERRAR). (2) CRM-CIERRE **ya no crea** tarjetas: con los campos actuales no se distingue un pedido que nunca tuvo tarjeta de uno ya cerrado (R-AV-24). (3) CERRAR deja **abiertos** los pedidos en espera de entrega (`listo_recoger`, `listo_despacho`, `con_domiciliario`, además de `dia_siguiente`). Casos CP-451 (FINALIZADO dos veces → 1 ganada) y CP-452 (recoger cerrado y entregado después → 1 tarjeta, 0 perdidas) | `diseno/flujos.json`; `diseno/notas-crm.md` §0, §1, §2, §3, §4.2, §4.3; `casos-prueba.json` |
| V-AE-16 | media | Cadena de cierre en serie: ETAPA-FINALIZADO y ETAPA-PERDIDO lanzan CRM-CIERRE como último paso, y CRM-CIERRE lanza CERRAR como el suyo (ya no lanzan los dos). Sonda SO-15 (¿«Iniciar Flujo» es síncrono?), observada en CP-416 | `diseno/flujos.json`; `diseno/notas-crm.md` §4.5 y §5; §9; R-AV-21 |
| V-AE-17 | baja | Salida para un pedido en espera nunca retomado: procedimiento (ETAPA-PERDIDO) y PEDIDO-LISTO lo pasa a perdido con R-SUSTITUIDA si llega un pedido nuevo por el chat; riesgo declarado R-AV-23. Caso CP-453 | `diseno/flujos.json` (PEDIDO-LISTO); `diseno/notas-crm.md` §2, §3, §4.3; §8 |

Validación local de la lógica v1.3 con un modelo sintético (11 escenarios, `diseno/notas-crm.md` §4.3): una ganada por entrega, también con FINALIZADO repetido; el pedido de recoger cerrado antes de entregar no deja perdido falso; el día siguiente no retomado pasa a perdido al llegar un pedido nuevo. No sustituye a los casos en la cuenta. Estimación de IA de la sesión actualizada a ≈22 llamadas (`casos-prueba.json`).

## 19. Requisito nuevo: foto del pedido grande para que el domiciliario cotice (Henry, 2026-11-30)

**Pedido de Henry (textual)**: «los domiciliario siempre debemos mandarles fotos para que ellos vean lo que van a llevar y así nos dan precios, ocurre mucho con los pedidos grandes».

**Respuestas de Henry (2026-11-30)**:
- Domiciliarios: **hay propios y externos**. Corrige SUP-AV-1, que suponía que el aviso por WhatsApp era solo para los propios.
- Foto: **solo en los pedidos grandes**. Qué pedido es grande **lo decide el alistador**: no hay un umbral fijo ni lo calcula el bot.

- P-COT-1 (respondida): «generalmente a uno, pero si ven que es muy caro buscan otro que lo haga más barato». Se cotiza **en serie, uno a uno**. Lo caro lo juzga el asesor: no hay umbral ni lo decide el bot. Consecuencia en el esbozo: la nota del precio trae dos botones para el asesor, «**Aceptar**» (lanza la orden de domicilio a ese domiciliario) y «**Pedir a otro**» (vuelve al paso 3 con el siguiente). Cada cotización queda en la nota para comparar.

- P-COT-2 (respondida): los externos **siguen con el servicio de domicilios de producción** (la solicitud externa de `versiones/2026-11-20-mi-futuro-v3/flujos/manuales-6-pedido-listo-para-entrega.md:10`). La cotización con foto y los avisos por WhatsApp son **solo para los domiciliarios propios**. Para los externos el BVA no cambia nada: el asesor elige «externo» y se usa la vía actual. Ese nodo de producción lleva la autorización escrita (hallazgo ya registrado, `manuales-6-pedido-listo-para-entrega.md:23`); el BVA no lo copia.

Sin preguntas pendientes para este requisito. Siguiente paso: diseño detallado (flujos, plantilla `cotizacion_domicilio`, casos de prueba) con la skill `construir-bot`, y las dos comprobaciones de abajo.

**Esbozo (propuesto, sin diseñar en detalle ni construir)**:
1. El alistador termina de empacar. En su aviso, además de «Listo» y «Falta algo», tiene un tercer botón: «**Pedido grande: cotizar**».
2. Con ese botón el bot le pide la foto del pedido empacado, en su propia conversación. La foto queda en un campo del pedido (como hace hoy MULTIMEDIA con `bva_adjunto_txt`), sin mostrársela al cliente.
3. COTIZAR-DOMICILIO envía la foto y el barrio a **un** domiciliario propio (lo elige el asesor; los externos van por el servicio de producción, P-COT-2) y le pide que responda con su precio.
   - Mensaje libre si el domiciliario escribió en las últimas 24 h.
   - Si no, plantilla de **Utilidad con imagen en el encabezado**. Es una tercera plantilla a aprobar en Meta (`cotizacion_domicilio`).
4. La respuesta del domiciliario (precio) queda como nota para el asesor con «Aceptar» o «Pedir a otro». Con «Aceptar» se lanza la orden de domicilio (§5) a ese domiciliario; con «Pedir a otro» se repite el paso 3 con otro, y las cotizaciones anteriores siguen en la nota. **El bot nunca le dice ese precio al cliente**: lo confirma el asesor con el total, igual que hoy.
5. Un pedido que no es grande sigue el camino de §5, sin foto.

**Lo que hay que comprobar**:
- Que una plantilla con imagen pueda tomar la imagen de un campo del contacto (variable de URL). No consta en la base de conocimiento.
- Que la foto que envía el alistador quede con una URL utilizable para reenviarla.

**Dependencias**: las mismas de §3 y §4 (puente n8n en producción, nivel 3, Key solo en n8n). Con el contacto de prueba se puede probar el recorrido completo en una sola conversación (puente de prueba).

