# Arquitectura del BVA v2.0: agentes que entienden, flujos que deciden

> Cliente: `mi-futuro` · 2026-11-20 · Estado: **propuesto**. Encargo de Henry: «la idea del nuevo bot es aprovechar los agentes de IA al máximo» y rescatar el conocimiento de «Mi Futuro v3».
> Capacidades del Centro de IA: **observadas en el panel, sin probar** (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md`). Conocimiento del negocio: **observado en la configuración de producción, no confirmado por el negocio** (`auditorias/2026-11-20-lectura-mi-futuro-v3.md`).

## 1. Principio

Lo que exige **entender lenguaje** lo hace un agente; lo que exige **ser exacto** lo hace un flujo. La v1.3.1 ya usaba IA para clasificar y para tomar el pedido; la v2.0 lleva esa IA a **agentes del Centro de IA con funciones que guardan datos**, y deja que una **base de conocimiento** sustituya a los textos fijos de información. Los controles de las 117 lecciones se conservan en el flujo (salvaguardas) además de en los prompts.

| Lo hace un agente | Lo hace un flujo |
|---|---|
| Entender la intención con contexto (AG-RECEPCION) | Modo humano, salvaguarda 3b, nueva conversación, 24 h, horario de atención por chat, festivos, interruptores |
| Tomar el pedido completo, resumirlo y pedir confirmación; una sugerencia vigente y con permiso (AG-PEDIDOS) | Escribir la ficha `decl_` solo dentro de horario; contar el pedido una vez; etiquetas; pendiente de apertura |
| Contestar información desde el archivo (AG-INFO) | Bloquear una respuesta con precio o tiempo (BVA-RESPONDER paso 2) |
| Decir la etapa del pedido que dejó el asesor (AG-POSTVENTA) | Escribir la etapa (flujos BVA-ETAPA-* que lanza el asesor) |
| Elegir la función y llenar sus datos | Enviar el único mensaje del turno; nota al asesor; equipo; traspaso y vuelta al bot; saludo del asesor (decisión 11); ventanas de 24 h |

## 2. Recorrido

```
Mensaje ──► BVA-ENTRADA (flujo de respaldo en producción; «Enviar flujo» en pruebas)
  [T] 24 h · [R] fechas · [H] modo humano → silencio · 3b asignada a persona → silencio
  nueva conversación · tipo de mensaje → BVA-MULTIMEDIA (audio a texto, imagen; COMPROBANTE → persona)
  pregunta fija pendiente → BVA-RESPUESTA-PREGUNTA (sin IA)
  └► BVA-CLASIFICAR
        AG-RECEPCION ──función PRUEBA_BVA_CLASIFICAR (intencion, tipo_cliente, sede_mencionada)──► BVA-RUTA
        (si el agente o la función fallan: palabras clave, BVA-CLASIFICAR paso 4)
        sospechoso → revisar-mensaje · bva-atendido · modo dentro/fuera (bot_horario_chat, bot_festivos)
        pendiente de apertura dentro de horario → su motivo o M-PASO-PENDIENTE
        baja · otro_cliente · datos_personales → rutas fijas deterministas
        informacion · vacante · proveedor ─────────────► BVA-AGENTE(AG-INFO) ──► RESPONDER / PASAR_ASESOR
        estado_pedido (con etapa) ─────────────────────► BVA-AGENTE(AG-POSTVENTA) ──► RESPONDER / PASAR_ASESOR
        asesor · queja · pago · llamada · negocio ─────► BVA-PASO-ASESOR (dentro) / BVA-FUERA paso 4 (fuera)
        pedido · consulta · dato · otro ───────────────► BVA-AGENTE(AG-PEDIDOS) ──► CONTINUAR / PEDIDO_LISTO / PASAR_ASESOR
  Cada función ─► su flujo: escribe datos (vacío no sobrescribe), aplica salvaguardas y envía UN mensaje
  BVA-NOTA (P-RESUMEN o nota sin IA) · BVA-PERFIL · BVA-PASO-ASESOR (un aviso, equipo por sede o CEDI, transferir)
Asesor ─► BVA-TOMAR (se asigna y presenta con M-TOMA, dentro de 24 h) ─► atiende ─► BVA-ETAPA-* ─► BVA-CERRAR (vuelta al bot)
```

Detalle paso a paso: `flujos.json`. Agentes: `agentes.md`. Funciones: `funciones.md`. Archivo: `base-conocimiento.md`.

## 3. Cómo se invoca un agente y qué pasa con el predeterminado

| Opción | Qué es | Decisión |
|---|---|---|
| Acción de flujo «Generar texto - Agentes» | El flujo elige el agente y le pasa el mensaje | **Principal**. Deja al flujo el control de horario, modo humano y ventanas. Documentada (IA-03, `conocimiento/lucidbot/procedimientos/lucidbot.md:368`) y vista en video (`conocimiento/lucidbot/videos/fichas/2026-10-25-9MhYFoERYWc.md:102`); **cómo se elige el agente, por comprobar (CAP-01)** |
| Agente predeterminado con «respuesta automática con IA» encendida | El agente contesta todo sin pasar por flujos | **No**. Deja los flujos sin efecto: «tener activos open AI y respuesta automática con IA hace que el agente predeterminado conteste siempre» (`conocimiento/lucidbot/procedimientos/lucidsales.md:69`, observado en video); prioridad entre IA y flujo sin resolver (contradicción 4, `conocimiento/lucidbot/procedimientos/lucidbot.md:1182`). Perdería modo humano, 24 h, interruptores y un mensaje por turno |
| Ambos | Agentes por acción y además un predeterminado «seguro» | **Sí, como defensa**, al publicar: el agente predeterminado de hoy dice solo «You are a helpful assistant.» y tiene `connect_user_to_human` (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md:24`, `:48`). Si por un ajuste la capa de IA contestara antes que el flujo, contestaría sin saber nada del negocio. Propuesta para producción (decisión de Henry, nivel 3): mantener la respuesta automática con IA **apagada** y poner como predeterminado una copia de AG-RECEPCION sin funciones que solo diga «Un asesor le responde por aquí» |

**Prioridad entre palabra clave, IA global y respaldo** (sin resolver en la documentación, contradicción 4): hoy hay una palabra clave activa «MifuturoV2» que lleva a otro flujo de inicio (`versiones/2026-11-20-mi-futuro-v3/recursos.md:36`). Al corte (nivel 3): palabra clave apagada o dirigida a BVA-ENTRADA, IA global apagada, respaldo = BVA-ENTRADA. En pruebas no se toca nada de esto: los flujos se envían a mano.

## 4. El embudo del pedido

| Etapa | Quién | Qué deja | Fuente de hoy |
|---|---|---|---|
| Pedido solicitado | AG-PEDIDOS (función PEDIDO_LISTO) | productos y cantidades, modalidad, barrio o sede, medio de pago, para cuándo, tipo de cliente; `bva_etapa_pedido = solicitado`; nota | Hoy lo hace el asesor a mano (`versiones/2026-11-20-mi-futuro-v3/inventario.md:78-89`) |
| Revisado (precios y total) | Asesor (escribe precios; lanza BVA-ETAPA-REVISADO) | etiqueta `pedido-revisado` | Flujo #1 de producción |
| Alistando | Asesor (BVA-ETAPA-ALISTANDO) | etapa; mensaje con su nombre | Flujo #2 |
| Entrega y pago | Asesor (BVA-ETAPA-ENTREGA, BVA-ETAPA-PAGO); solo pregunta lo que el agente no capturó | QR que adjunta el asesor; comprobante → persona | Flujos #3 y #4 (en producción el paso de pago se corta: las tres funciones no tienen flujo) |
| Pago verificado | La persona que revisó el comprobante | etapa | Flujo #5 |
| Listo o con domiciliario | Asesor | etapa; el despacho por el servicio externo sigue fuera del BVA | Flujo #6 |
| Entregado | Asesor (BVA-ETAPA-FINALIZADO → BVA-CERRAR) | etapa; vuelta al bot | Flujo #7 |
| Día siguiente / perdido | Asesor | etapa; motivo en nota | Flujos de producción |

El agente **adelanta** todo lo que el cliente puede decir (qué, cuánto, cómo lo recibe, dónde, cómo paga, cuándo); el asesor **sigue siendo dueño** de precio, total, existencia, sustituciones, despacho y verificación del pago. Tipos de cliente: hogar (AG-PEDIDOS), negocio o mayorista (paso al equipo de `flujos.json` «equipo_apertura»: por ahora el del chat, sede Mercado, decisión 26; con la alternativa «Mercado y CEDI», el del CEDI, pregunta P20).

## 5. Qué capacidades usa y su estado

| Capacidad | Código | Estado | Prueba | Si falla |
|---|---|---|---|---|
| Invocar un agente concreto desde un flujo | IA-03 | **Comprobada en la cuenta** el 2026-11-22 (EJE-2026-11-22-31, -32); «Mensaje de Usuario» siempre `{{ai.queued.messages}}` | CAP-01 | El prompt del agente va en una acción «Generar texto» con las funciones como herramientas (como hoy en producción) |
| Funciones con datos a campos que disparan un flujo | IA-05 | **Comprobada en la cuenta** con campos «Texto»; con un «Texto largo», OpenAI rechaza la función (EJE-2026-11-22-30, -31). «Vacío no sobrescribe», por comprobar | CAP-02 | Prompt con salida JSON + «Obtener datos de JSON» (IA-08) en una acción «Generar texto» |
| Orden: función y su flujo frente a la salida de la acción | — | **Comprobada**: si el agente invoca una función, la acción no sigue por «Éxito» ni «Fallo» y el flujo que la invocó termina; sigue el flujo de la función (EJE-2026-11-22-31) | CAP-03 | — (el diseño ya pone todo lo posterior en los flujos de función) |
| Archivo como base de conocimiento | — | **Comprobada en dos respuestas** (horario y regla de corte; servicio de una sede), sin precios ni minutos (EJE-2026-11-22-31, -32). Desvío corregido en la regla 2 de AG-INFO | CAP-04 | Mensajes fijos M-VACANTE, M-PROVEEDOR y M-HORARIO con P-HORARIO (`prompts-extractores.md`) |
| Variables `{{campo}}` en el prompt del agente | — | Observado en prompts de plantilla; indicio en la cuenta (EJE-2026-11-22-31) | CAP-05 | Contexto en el «Mensaje de Usuario» no es posible (siempre `{{ai.queued.messages}}`): reducir el contexto a lo que el agente pueda pedir |
| Modelo (GPT-6 Luna) y razonamiento por agente; coste | — | Observado (`centro-ia.md:24`) | CAP-06 | Razonamiento «Ninguno» si GPT-6 Luna lo ofrece; si no, reducir llamadas (clasificador por palabras de `flujos.json` BVA-CLASIFICAR paso 4) |
| Memoria del agente por contacto | IA-09 | Observado en video | CAP-07 | El estado vive en campos (ya es así) |
| Respuesta automática con IA apagada no responde por encima del flujo | IA-02 | Contradicción 4 abierta | CAP-08 | No publicar |
| Comparar y guardar fechas (24 h, 6 h, 23 h) | FLU-05, FLU-10 | Por comprobar (C-2, C-3) | Bloque 1 | Condición nativa «interactuado en las últimas 24 h» |
| Asignar a un equipo desde un flujo | HUM-03 | Solo el artículo | Bloque 4 | Etiqueta de sede y filtro de bandeja |
| Transferir a humano o a bot; quitar la asignación; condición «asignada a una persona» | HUM-01, HUM-04, HUM-05 | Documentada / observada / solo audio (H-17, H-18) | Bloque 4 | Icono del robot (HUM-02); procedimiento de apertura |
| Respuesta de un botón como texto | FLU-03 | Por comprobar (H-08) | Bloque 5 | Responder 1 o 2 |
| Voz a texto e imagen | IA-07 | Documentada; multimodal por comprobar | Bloque 2 | M-AUDIO-NO, M-ADJUNTO-NO-LEGIBLE |

## 6. Lo que no se construye

`flujos.json` («no_se_construye_en_v2»): campañas, secuencias, difusiones, disparadores, MCP, Web Search, «Acciones de IA» de los agentes, solicitudes externas (servicio de domicilios, hoja de Google, SIESA), cambios en el agente predeterminado o en la IA global de la cuenta.

## 7. Decisiones de la corrección del 2026-11-21

- **Una sola fuente de sedes y horarios de tienda**: el archivo de conocimiento (con «vigente hasta»). El horario de atención por chat está en `bot_horario_chat` porque lo usa un flujo. `bot_sedes_lista` y `bot_horarios_sedes` solo existen para la vuelta atrás. En pruebas, el archivo sintético `../pruebas/base-conocimiento-sintetica.md`.
- **Mensajes que no responden a un mensaje inmediato (R-15)**: cuatro excepciones declaradas, todas dentro de la ventana de 24 h (convenciones «ventana_24h» de `flujos.json`): M-GUARDAR-LISTA, M-PERMISO-OFERTAS, M-TOMA y los mensajes de etapa (BVA-ETAPAS paso 0), con RG-ENTREGADO cuando lo envía la etapa final.
- **Postventa y comprobante**: mientras un asesor lleva el pedido (de BVA-TOMAR o BVA-PASO-ASESOR a BVA-CERRAR) la conversación está en modo humano: el bot calla y el asesor ve en la bandeja las preguntas de estado y los comprobantes. AG-POSTVENTA y M-COMPROBANTE actúan solo cuando el bot está activo: antes de la toma o después del cierre (por eso BVA-CERRAR conserva la etapa). Así no hay mensajes del bot encima del asesor y la salvaguarda 3b sigue igual.
- **Información fuera de horario**: AG-INFO recibe el modo; si no tiene el dato fuera de horario no ofrece un asesor «ahora»: pasa por BVA-FUERA paso 4 (pendiente, nota y M-CONSULTA-FUERA, que es un aviso de pendiente y sí lleva el prefijo cuando toca, como todo aviso fuera de horario). Sus respuestas con RESPONDER no llevan el prefijo (L-11).
- **Mensaje del cliente**: no se guarda en ningún campo propio; llega a los agentes como «Mensaje de Usuario».
- **Negocio y mayorista**: un solo destino. Por ahora, el equipo del chat (sede Mercado; decisión 26, Henry 2026-11-21); con la alternativa «Mercado y CEDI», el equipo del CEDI (pregunta P20). En la ficha, los dos quedan `negocio` (V3-B2).

## 8. Decisiones de la segunda corrección del 2026-11-21 (tras la primera evaluación independiente)

- **Salvaguarda de texto única** (`flujos.json` convenciones «salvaguarda_de_texto»): la misma lista bloquea precio y tiempo en todo texto de agente (AG-INFO, AG-POSTVENTA y AG-PEDIDOS). Para que no bloquee lo legítimo, el archivo de conocimiento no trae cifras de minutos y la carga lo comprueba (V2-M1, V2-B12).
- **Una ruta por caso**: el proveedor sin canal va siempre por RESPONDER con nota y revisar-mensaje, a cualquier hora; ni PASAR_ASESOR ni M-CONSULTA-FUERA lo nombran (V2-M2).
- **El flujo decide lo que depende de una condición**: sede y estilo llegan a campos de entrada `bva_in_*` y el flujo elige; los sustitutos son dato del pedido y pasan a la ficha al confirmar (V2-M4, V2-B6).
- **La limpieza va por campo**: en productos solo «@» y documento; dirección, «c.c», «nit» y «#» solo en barrio, cuándo, falta y sede por confirmar (V2-M5).
- **Ningún agente remite a otro número**: el archivo no trae las líneas de domicilio de cada sede. Por ahora el chat solo toma pedidos de la sede Mercado (decisión 26, Henry 2026-11-21): una petición para otra sede se anota como «sede por confirmar» y un asesor confirma la sede que lo atiende (V2-M6). Qué sedes atienden el chat lo dice el archivo, no los prompts: cambiar de alternativa es editar el archivo, la regla de equipos y los casos (V3-B8; lista en `../propuesta.md` §9, decisión 26).
- **Modelo**: GPT-6 Luna en todos los agentes y acciones de IA, razonamiento y verbosidad «Baja» (decisión de Henry del 2026-11-21; `agentes.md` §0). Coste sin estimar: CAP-06 lo mide por turno.
- **El trato lo escribe también AG-RECEPCION**, para las rutas sin agente (V2-B4).

## 9. Lo comprobado en la cuenta el 2026-11-22 y cómo cambia el diseño

- **El flujo que invoca al agente termina cuando el agente llama a una función**: las reglas, el único mensaje, el estado y el vaciado de fin de turno viven en los flujos de función; las salidas «Éxito» (texto sin función) y «Fallo» de la acción solo existen sin función y van a la ruta de fallo (`flujos.json` convenciones «funcion_ok», BVA-AGENTE paso 3). En BVA-CLASIFICAR, los pasos 5 a 10 se construyen dentro de BVA-RUTA.
- **Campos de destino de funciones y de condiciones «contiene» o «empieza por»: siempre «Texto»** (`campos-etiquetas-embudo.md` §0.8).
- **El «Mensaje de Usuario» del agente es siempre `{{ai.queued.messages}}`**: la transcripción o descripción de un adjunto va como variable del prompt.
- **Un flujo enviado a mano solo corre con «Estado» encendido**, y las pruebas con mensajes entrantes se hacen fuera del horario de chat (`../plan-pruebas-sandbox.md` §4 y §9).
