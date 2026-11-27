# Bot de ventas y atención para Mi Futuro, versión 2.0: agentes de IA con conocimiento del negocio

> Cliente: `mi-futuro` · cuenta de LucidBot 1207246 · Tarea T-20261120-01 · 2026-11-20, corregida el 2026-11-21 tras la primera simulación local otra vez tras la primera evaluación independiente, que no aprobó, y tras la repetición local (`correcciones-2026-11-21.md` §1 a §17). La segunda evaluación independiente la aprobó **como diseño listo para construir en la carpeta de pruebas** (`evaluaciones/2026-11-20-bot-ventas-atencion-v2/resultado-2.json`); el ajuste final (§18) cierra sus defectos bajos e incorpora las decisiones de Henry del 2026-11-21 (modelo GPT-6 Luna, «por ahora solo Mercado», recursos aplicados), corregido en diseño y sin evaluar · Procedimiento PROC-CONSTRUIR-BOT-v1 (fases 0 a 6) · Estado: **propuesto**. Nada está construido, probado ni publicado.
> **Encargo de Henry (2026-11-20)**: «la idea del nuevo bot es aprovechar los agentes de IA al máximo», y rescatar todo el conocimiento del negocio de la carpeta de producción «Mi Futuro v3».
> **Sucede a la v1.3.1** (`propuestas/2026-11-17-bot-ventas-atencion/`), aprobada como diseño listo para construir y retirada por la séptima evaluación por defectos medios (V7-01 a V7-05) cuya corrección en la v1.3.1 está **hecha en diseño, sin evaluar**: ninguna evaluación independiente la verificó (`propuestas/2026-11-17-bot-ventas-atencion/correcciones-2026-11-20.md` §7). Este paquete es **autocontenido**: lo que sigue valiendo de la v1.3.1 está copiado aquí (`diseno/`, plan, casos y escenarios) y la carpeta anterior solo se cita como fuente; nada de este paquete exige abrirla para construir o probar.
> **Estados**: el conocimiento del negocio es **observado en la configuración de producción, no confirmado por el negocio** (`auditorias/2026-11-20-lectura-mi-futuro-v3.md`); las capacidades del Centro de IA son **observadas en el panel, sin probar** (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md`). Ninguna se da por comprobada.

## Índice del paquete

| Archivo | Contenido |
|---|---|
| `diseno/arquitectura.md` | Reparto agente / flujo, recorrido, cómo se invoca un agente, agente predeterminado, prioridades, embudo, capacidades |
| `diseno/agentes.md` | Los cuatro agentes: prompt completo, mensajes de ejemplo, modelo, razonamiento, herramientas |
| `diseno/funciones.md` | Las cinco funciones de IA: descripción, datos → campos, flujo |
| `diseno/prompts-extractores.md` | P-RESUMEN, P-PERFIL, P-IMAGEN y P-HORARIO (vuelta atrás) de la v1.3.1, para las acciones sin agente |
| `diseno/flujos.json` | Los 19 flujos (13 de la v1.3.1 adaptados y 6 nuevos) y las etapas del pedido |
| `diseno/base-conocimiento.md` | Contenido propuesto del archivo del Centro de IA y 23 preguntas al negocio |
| `diseno/mensajes.md` | Mensajes fijos (los de la v1.3.1 más las etapas del pedido) |
| `diseno/campos-etiquetas-embudo.md` | Campos, etiquetas y embudo (cambios de la v2.0 en §0) |
| `diseno/personalizacion.md`, `diseno/medicion.md`, `diseno/plantillas-whatsapp.md`, `diseno/integraciones.md` | Los de la v1.3.1 con su nota de la v2.0 |
| `lecciones-aprendidas.md` | Las 117 lecciones de la v1.3.1 → mecanismo de la v2.0, y 13 nuevas (L-118 a L-130) |
| `conocimiento-aplicado.json` | Las 17 áreas del mapa, huecos H-21 a H-27 y decisiones de la v2.0 con fuente y estado |
| `casos-prueba.json` | 151 casos (116 de la v1.3.1 trasladados, CP-201 a CP-214 y CP-221 a CP-241), con método y lista de 101 críticos locales |
| `e2e/escenarios.json` | 40 escenarios (los 33 de la v1.3.1 y E2E-34 a E2E-40) |
| `plan-pruebas-sandbox.md` | Carpeta 855269: recursos reutilizados, sobrantes y 22 nuevos; capacidades del Centro de IA primero; reglas de sesión, bloques y límites del método completos (sin depender del plan de la v1.3.1) |
| `pruebas/base-conocimiento-sintetica.md` | Archivo de conocimiento ficticio (variantes A, B y C) para la carpeta y la simulación |
| `correcciones-2026-11-21.md` | Correcciones tras la primera simulación local (§1 a §15), la primera evaluación independiente (§16), la repetición local (§17), la segunda evaluación con las decisiones de Henry (§18), los nombres con guion bajo (§19) y las respuestas al negocio (§20); y `correcciones-2026-11-22.md`, con lo comprobado en la cuenta el 2026-11-22 |

## 0. Fase 0 · Ruta y política

- `python herramientas/botops/cli.py permitir mi-futuro escritura_local` → **PERMITIDO** (nivel 2), ejecutado hoy.
- `permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-PEDIDOS` → **PERMITIDO** desde el 2026-11-21: Henry amplió la 0017 para el Centro de IA y aplicó las 22 entradas (106 en total; `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:41-49`). Comprobado de nuevo el 2026-11-21 para esa entrada y para `campo:PRUEBA-BVA-bva_acepta_sustitutos`. **Después** se vio que el panel guarda los nombres de campos y etiquetas con guion bajo (`PRUEBA_BVA_…`, `diseno/campos-etiquetas-embudo.md` §0.7), y Henry aplicó esas 92 cadenas en `politica.json` (106 entradas; `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:51`): `campo:PRUEBA_BVA_bva_in_sede` y `etiqueta:PRUEBA_BVA_pedido_revisado` dan PERMITIDO (comprobado el 2026-11-21).
- Producto: uno, **LucidBot** con su Centro de IA (`conocimiento/lucidbot/ecosistema/criterios-seleccion.md:30`). LucidSales no: sus agentes de plantilla son de tienda en línea (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md:33-44`).
- Solo datos sintéticos en casos y escenarios; sin teléfonos, correos ni nombres reales (marcadores `[TELÉFONO-…]`, `[CORREO-…]`).

## 1. Fase 1 · Necesidad

**Ficha de necesidad.** Objetivo: atender y vender por WhatsApp (e Instagram y Messenger por la misma entrada) a clientes de un supermercado de Valledupar: tomar el pedido completo para domicilio o recogida, resolver información frecuente y pasar a una persona lo que necesita a una persona. Público: hogares y negocios. Por ahora el chat solo toma pedidos de la sede Mercado, también los de negocio o por mayor (decisión 26). Horario de atención por chat con asesores: el de `bot_horario_chat` (hoy lun-sáb 06:00-16:30; dom y festivos 06:00-12:30); fuera de él, el bot recoge y deja pendiente. Pasa a una persona: queja, pedido de persona o llamada, pago o comprobante, negocio o mayorista, estado de un pedido sin etapa, datos personales, falta de avance, fallo. Datos que pide: productos y cantidades, domicilio o recoger, barrio o sede, medio de pago, para cuándo. Integraciones: ninguna en la v2.0. Métrica: indicadores de `diseno/medicion.md`, sin metas hasta la línea base. **Nunca promete** precio, existencia, tarifa, tiempos, pago ni entrega, ni marca una compra como verificada.

Lo nuevo que aporta la lectura de producción (`auditorias/2026-11-20-lectura-mi-futuro-v3.md`):

- **El bot de hoy es un portero**: da la bienvenida, mira el reloj, contesta horarios y deriva todo lo demás; la venta la hace el asesor a mano con ocho flujos que lanza desde la bandeja (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:56-59`).
- **El conocimiento del negocio existe pero está disperso y se contradice**: tres listas de sedes, cinco fuentes de horario, un asistente de información sin entrada conocida con 38 preguntas frecuentes (`:73`, `:82-99`; `versiones/2026-11-20-mi-futuro-v3/flujos/flujo-informacion.md:10-13`).
- **El Centro de IA está casi sin usar**: el agente predeterminado dice solo «You are a helpful assistant.»; no hay archivos; las funciones que reparten no tienen descripción ni datos (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md:24`, `:11`; `versiones/2026-11-20-mi-futuro-v3/recursos.md:25-28`).

Objetivo de la v2.0: que la IA haga **todo lo que exige entender** (clasificar, tomar el pedido completo, contestar información, decir en qué va el pedido) y que el flujo siga haciendo **todo lo que exige exactitud**; y que el conocimiento del negocio viva en **un solo archivo**.

## 2. Qué cambia respecto a la v1.3.1 y por qué

| Tema | v1.3.1 | v2.0 | Por qué |
|---|---|---|---|
| Clasificar | Acción «Generar texto» con P-CLASIFICAR y salida a campo | Agente AG-RECEPCION con la función `PRUEBA_BVA_CLASIFICAR` | Las funciones con datos son el mecanismo nativo del Centro de IA; producción ya reparte con funciones (`recursos.md:5-23`) |
| Tomar el pedido | P-AGENTE devuelve JSON; «Obtener datos de JSON» | AG-PEDIDOS con funciones CONTINUAR, PEDIDO_LISTO y PASAR_ASESOR que llevan los datos a campos | Datos estructurados sin JSON frágil (IA-08: la coma de más rompe el JSON) |
| Información, horarios, vacantes, proveedores | Mensajes fijos, P-HORARIO y campos del bot | AG-INFO con el archivo de conocimiento | Rescatar las 38 preguntas frecuentes y las fichas de sedes sin copiarlas a prompts |
| Estado del pedido | Siempre a un asesor | AG-POSTVENTA dice la etapa que dejó el asesor; sin etapa, asesor | Hoy la etapa solo la ve el asesor en el tablero |
| Etapas del pedido | Fuera del bot | Flujos BVA-ETAPA-* que lanza el asesor y escriben `bva_etapa_pedido` | Integrar el embudo real de producción (#1 a #7) |
| Tipo de cliente | `decl_tipo_cliente = negocio` | Lo que dice el cliente («por mayor», «para revender») queda en `bva_tipo_cliente_dicho = mayorista` y en la nota; la ficha guarda `negocio`, porque el tipo comercial no lo fija el bot (`docs/modelo-comercial.md:13`; V3-B2). Por ahora lo atiende el equipo del chat (sede Mercado; decisión 26) | El asesor sabe desde el primer mensaje que es una compra por mayor |
| Controles | En prompts y flujos | Igual, más salvaguardas en los flujos de función (sin resumen no hay pedido; texto de cualquier agente con precio o minutos bloqueado; texto libre no se envía; datos personales borrados) | Un agente con más libertad necesita más red debajo |
| Lo que no cambia | Entrada [T][R][H], modo humano, 24 h, interruptores, R-15 con sus excepciones (cuatro en la v2.0: las tres de la v1.3.1 y los mensajes de etapa), BVA-TOMAR con M-TOMA, BVA-CERRAR, mensajes fijos y ficha | Igual | Pasaron siete evaluaciones |

## 3. Diseño (fase 3)

Resumen; detalle en `diseno/`:
- **Cuatro agentes** (`diseno/agentes.md`): AG-RECEPCION (clasifica), AG-PEDIDOS (pedido completo, dentro y fuera de horario), AG-INFO (archivo de conocimiento), AG-POSTVENTA (etapa del pedido). Modelo **GPT-6 Luna** en todos (decisión de Henry del 2026-11-21), razonamiento y verbosidad «Baja», sin `connect_user_to_human`, sin Web Search, sin lectores de imagen y documento (las imágenes pasan por BVA-MULTIMEDIA). Por qué cuatro y no uno: `diseno/agentes.md` §5.
- **Cinco funciones** con descripción y datos (`diseno/funciones.md`); cada turno el agente invoca exactamente una y su flujo envía el único mensaje.
- **Invocación** desde la acción de flujo «Generar texto - Agentes»; respuesta automática con IA **apagada**; agente predeterminado «seguro» al publicar (decisión de Henry) (`diseno/arquitectura.md` §3).
- **Archivo único de conocimiento** (`diseno/base-conocimiento.md`): sedes con nombres alternativos, direcciones y servicios, horarios de tienda con vigencia, regla de corte, pedidos y domicilio, medios de pago, crédito, mayoristas, 18 preguntas frecuentes; contradicciones y huecos como 23 preguntas al negocio. En campos del bot queda lo que decide un flujo: horario de chat, festivos, promociones, categorías, interruptores.
- **Flujos** (`diseno/flujos.json`): los 13 de la v1.3.1 adaptados y BVA-RUTA, BVA-AGENTE, BVA-CONTINUAR, BVA-PEDIDO-LISTO, BVA-PASAR-ASESOR, BVA-RESPONDER y BVA-ETAPAS.

## 4. Embudo del pedido

El agente **adelanta** lo que el cliente puede decir: productos y cantidades, domicilio o recoger, barrio o sede, medio de pago, para cuándo, tipo de cliente. El asesor **sigue siendo dueño** de precio, total, existencia, sustituciones, despacho y verificación del pago. Las etapas de producción (confirmar → alistar → domicilio o recoger → medio de pago → pago confirmado → listo → finalizado; `versiones/2026-11-20-mi-futuro-v3/inventario.md:78-89`) pasan a flujos BVA-ETAPA-* que escriben `bva_etapa_pedido` y envían mensajes sin «confirmado», «pagado» ni «ya salió» (`diseno/arquitectura.md` §4; `diseno/mensajes.md` §3c).

No entran en la v2.0 (decisión de tratamiento de datos y nivel 3): la libreta de direcciones con nombre y documento, la hoja de Google «Clientes» y la llamada al servicio externo de domicilios (`diseno/integraciones.md`). El agente pide solo el **barrio**.

## 5. Fase 4 · Riesgos

### 5.1 Riesgos de apoyarse en agentes

| Riesgo | Mitigación | Estado | Prueba o vuelta atrás |
|---|---|---|---|
| Salida libre: el agente contesta con texto sin función | El texto libre nunca se envía; M-FALLO y asesor | Mitigado en el diseño | CP-203, E2E-39; I-18 |
| Función mal invocada (pedido listo sin resumen, dato en el campo equivocado) | Salvaguarda en BVA-PEDIDO-LISTO; descripciones de función; revisión de 30 fichas | Mitigado / **abierto** hasta probar | CP-204, CAP-02; I-19 |
| Alucinación de horarios, direcciones o precios | Solo el archivo; horarios con «vigente hasta»; los flujos bloquean precio y minutos en todo texto de agente y el archivo no trae minutos (V2-M1, V2-B12); AG-PEDIDOS sin datos del negocio en el prompt | Mitigado / **abierto** hasta CAP-04 | CP-205, CP-206, CP-224; I-20, I-21 |
| Coste sin tope en la plataforma y **sin estimar** con GPT-6 Luna | Decisión de Henry tomada (2026-11-21): se prueba con GPT-6 Luna. La estimación hecha para GPT-5.4 mini (≈ 1,2 USD) ya no vale y no hay precio de GPT-6 Luna en el repositorio: no se inventa. Medidas: razonamiento y verbosidad «Baja», dos llamadas por turno, tope de 250 llamadas, CAP-06 mide el consumo por turno en el bloque 0 y Henry revisa el consumo en OpenAI tras cada bloque | **Abierto** (coste sin estimar) | CAP-06; I-22; decisión 24 |
| Memoria del agente que arrastra conversaciones viejas | El estado vive en campos; recepción, información y postventa sin memoria; IA-09 tras cambiar un prompt | Mitigado | CAP-07 |
| Ambigüedad de sede («Mercado» palabra común, «Sabana/Sabanas», «Don Campo») | Nombres alternativos en el archivo; regla A de AG-PEDIDOS; sede no oficial → por confirmar | Mitigado / **abierto** (P2, P7) | CP-213 |
| El agente predeterminado o la IA global contestan por encima del flujo | Respuesta automática con IA **apagada** (observado el 2026-11-21, `evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json`); el texto del panel confirma que, encendida, respondería antes del flujo; predeterminado seguro al publicar | Mitigado en la cuenta hoy; **abierto** al publicar (decisión 18) | CAP-08 |
| Instrucciones embebidas | Regla de seguridad en los cuatro agentes (en AG-POSTVENTA desde V2-B8); ninguna función envía a terceros | Mitigado | CP-211 |
| Datos personales en los datos de una función | El flujo los borra antes de guardar, con listas por campo para no borrar productos (V2-M5) | Mitigado; cifras largas **abierto** hasta CAP-09 | CP-212, CP-234 |
| El agente remite al cliente a otra línea de domicilios u otra sede | El archivo no trae líneas por sede y la carga comprueba que no haya teléfonos, «wa.me» ni «línea propia» (V3-B7); AG-INFO (regla 3) y AG-PEDIDOS (cambio J) nunca remiten y leen del archivo qué sedes atienden el chat (por ahora solo Mercado: decisión 26); variante C del archivo sintético con la trampa | Mitigado; ampliar sedes es decisión pendiente del negocio (P23) | CP-235, CP-237, CP-238, E2E-23 |
| La sede de la ficha queda pegada cuando el cliente nombra otra | Sede en campos de entrada; el flujo decide y nunca deja las dos con valor (V2-M4) | Mitigado; por comprobar con CAP-02 | CP-233 |
| Una capacidad del Centro de IA no funciona como se ve en el panel | Vuelta al esquema v1.3.1 **solo de la parte afectada** (tabla de `plan-pruebas-sandbox.md` §5) | Diseñado | CAP-01 a CAP-08 |

### 5.2 Riesgos heredados que siguen abiertos

| Riesgo | Estado | Prueba o decisión que lo cierra |
|---|---|---|
| El asesor escribe sin ejecutar BVA-TOMAR y el bot interrumpe (D-11 residual) | Abierto (residual) | Salvaguarda «asignada a una persona» (H-18, CP-66); formación |
| `{{assigned_admin_name}}` no trae el nombre de la persona (H-20) | Abierto | CP-107; M-TOMA-SIN-NOMBRE |
| P-RESUMEN recibe el historial con datos sensibles (D-17 residual) | Abierto (bajo) | CP-56; revisión de 30 notas |
| «qr_caja» no se puede detectar (Q-14) | Abierto (decisión) | Enlace con referencia del negocio |
| Un pedido de la noche no llega a la ficha `decl_` (Q-15) | Abierto (bajo) | Procedimiento de apertura |
| Agrupación de mensajes (N-09, S-V2-6) | Abierto | Entrada real |
| Mensajes en modo humano no ejecutan ningún flujo (C-12) y entrada automática (C-13) | Abierto | Entrada real (decisión 13) |
| Lista a medias dentro de horario sin aviso a un asesor: queda en campos hasta que el cliente vuelve (CP-86) | Abierto (bajo) | Por diseño (R-15: sin mensajes no solicitados); el asesor la ve si filtra por estado |
| Horarios y corte por confirmar | Abierto (decisión 1) | Archivo de producción |

### 5.3 Hallazgos de producción (no los corrige el BVA; se informan)

Secreto escrito en el nodo del despacho (`versiones/2026-11-20-mi-futuro-v3/flujos/manuales-6-pedido-listo-para-entrega.md:10`, sin valor); datos del cliente cedidos al servicio de domicilios; etiquetas de prueba en producción (`Desarrollador`, `PruebaLucidSales`); festivos solo hasta el 11 de enero de 2027; tres funciones de pago sin flujo; oportunidad «ganada» al empezar a alistar (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:188-209`).

## 6. Controles que no se pierden

| Control | Cómo queda en la v2.0 |
|---|---|
| Nunca promete precio, existencia, tarifa, tiempos ni compra verificada | Regla 3 de AG-PEDIDOS; reglas de AG-INFO y AG-POSTVENTA; el archivo no contiene esos datos; los flujos bloquean (`diseno/flujos.json` convenciones «salvaguarda_de_texto»: BVA-RESPONDER, BVA-CONTINUAR y BVA-PEDIDO-LISTO); compra verificada solo SIESA (`docs/modelo-comercial.md:30-32`) |
| Un mensaje por turno | Solo envía el flujo de la función; nunca la salida libre |
| Trato usted/tú | Regla del flujo para mensajes fijos; dato «trato» en la función |
| Datos mínimos | Solo barrio; ni dirección exacta, ni documento, ni correo; producción los pide y los cede: decisión 6 |
| Instrucciones embebidas | Regla de seguridad en cada uno de los cuatro agentes |
| Ofertas solo con permiso y tras interruptores | Regla 14 y interruptores, como la v1.3.1 |
| Nada de campañas ni envíos | Nivel 3; cuatro excepciones de R-15 dentro de la ventana (M-GUARDAR-LISTA, M-PERMISO-OFERTAS, M-TOMA y mensajes de etapa) |
| Ningún secreto en prompts, archivo ni nodos | Revisión del paquete; el hallazgo de producción se informa sin valor |

Tabla completa lección por lección: `lecciones-aprendidas.md`.

## 6b. Plan de construcción

Etapa A, local: simulación de casos y escenarios y evaluación independiente. Etapa B, carpeta 855269 (la invoca una persona con `construir-en-sandbox`), en el orden de `plan-pruebas-sandbox.md` §4: primero la ampliación de la 0017 y las capacidades del Centro de IA (bloque 0), después los flujos y los bloques de casos. Publicar (etapa C) exige además: agentes y archivo de producción `BVA-AG-*` creados por Henry, IA global apagada y predeterminado seguro (nivel 3).

## 7. Recursos y reversión

`plan-pruebas-sandbox.md` §2, §3 y §8 (reversión). En producción: los agentes, funciones y archivo `BVA-*` se dejan sin conectar para revertir; el respaldo vuelve a «Inicial».

## 8. Puertas antes de publicar (además de `docs/politica-autonomia.md`)

1. Todos los casos `critico` y los escenarios aprobados por la evaluación independiente, con ejecución registrada de lo ejecutable.
2. C-13 probada en la entrada real o aceptada por escrito por Henry.
3. Campos del bot llenos con datos del negocio vigentes (o el bot publica sin horarios ni promociones, con las variantes «sin dato», que ya no llevan corchetes).
4. Decisión de tratamiento de datos (decisión 7 del plan) y, para M-PERMISO-OFERTAS, política de contacto y texto del permiso (decisión 8 del plan).
5. Aprobador registrado en `politica.json` y nivel 3.
6. Instantánea en `versiones/`.
7. Bot registrado en `bots.json` (hoy vacío).
8. Interruptores de decisión: `bot_lo_de_siempre_activo` solo en «si» con la decisión 16 de §9 registrada, y `bot_permiso_ofertas_activo` solo con las decisiones 6 y 14; sin ellas el bot se publica con los dos en «no» (Q-06).
9. CAP-01 a CAP-04 y CAP-08 comprobadas en la carpeta, o la parte afectada vuelta al esquema anterior (flujo con prompt y JSON).
10. Archivo de conocimiento de producción sin preguntas abiertas de horario (P3, P5, P6, P12, P14), sin ningún marcador «[…]», sin líneas de domicilio por sede y sin palabras de la salvaguarda de texto («minutos», «$», «pesos»…): comprobación por script antes de subirlo (`diseno/base-conocimiento.md` §0).
11. 30 respuestas de AG-INFO revisadas contra el archivo sin ningún dato inventado (I-21).

## 9. Decisiones de Henry y del negocio

Orden de prioridad: 21, 8, 1, 2, 15, 26, 6, 11, 25, 22, 23, 3, 4, 5, 7, 24, 14, 16, 17, 12, 13, 9, 10, 18, 19, 20. La numeración se conserva estable para que los demás archivos citen «decisión n».

| # | Decisión | Quién | Qué desbloquea | Referencia |
|---|---|---|---|---|
| 1 | Horarios de tienda por sede, horario de atención por chat y de domicilios, festivos, responsable y fecha «vigente hasta»; regla de corte. **Chat y domicilios: configuración vigente** (lun-sáb 06:00-16:30; dom y festivos 06:00-12:30). **Corte: propuesta provisional aplicada** (pedidos por este chat con el chat), pendiente de confirmar (P14). Tiendas (P3, P5, P6), vigencia (P12) y festivos (P15): pendientes | Negocio | El archivo de conocimiento definitivo y `bot_festivos` | `respuestas-preguntas-negocio-2026-11-21.md`; `diseno/base-conocimiento.md` §3 y §10 |
| 2 | Lista definitiva de sedes, nombres alternativos y direcciones (P4, P7 a P11, P13) | Negocio | Fichas de sede del archivo; «sede por confirmar» | `auditorias/2026-11-20-lectura-mi-futuro-v3.md:73` |
| 3 | Tarifa del domicilio, pedido mínimo y cobertura | Negocio | Que el asesor no improvise (el bot nunca la dice) | A-9, A-10; plan dec. 2; S10 |
| 4 | Medios de pago por modalidad y crédito Mi Futuro | Negocio | Regla 8 del agente y M-COMPROBANTE | B-1, B-2; plan dec. 3; S5 |
| 5 | Fuente del catálogo, precios y promociones; categorías y cuáles son sensibles. **`bot_categorias`: valor de producción propuesto con la lista provisional de la configuración** (`diseno/campos-etiquetas-embudo.md` §1.3); promociones, catálogo y sensibles: sin dato (se publica sin promociones: el agente no sugiere nada) | Negocio | La venta sugerida y P-PERFIL | `respuestas-preguntas-negocio-2026-11-21.md`, decisión 5 |
| 6 | Tratamiento de datos: perfil, permiso de ofertas y lectura de mensajes reales por IA | Henry | **Publicar** (puerta 4 de §8) y usar el perfil | Plan dec. 7; E9/U20 |
| 7 | Gasto de IA de las pruebas: **tomada por Henry el 2026-11-21** (GPT-6 Luna, tope de 250 llamadas). La estimación anterior (≈ 1,2 USD con GPT-5.4 mini) deja de valer; el coste con GPT-6 Luna **no está estimado** (sin precio en el repositorio). Falta: la alerta de consumo en OpenAI y revisar el consumo tras cada bloque | Henry | Bloques con IA (0, 2, 3, 7) | `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:47`; `plan-pruebas-sandbox.md` §11, punto 4 |
| 8 | **Recursos de sandbox: aplicados y observados.** 106 entradas en `politica.json` (84 de la v1.3.1 y 22 del Centro de IA, las 92 de campo, campo del bot y etiqueta con guion bajo; PERMITIDO; `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:41-51`). Equipo `PRUEBA-BVA-ASESORES` observado el 2026-11-21: existe con 0 miembros. Medidas de la incidencia: aprobadas. **Falta**: declarar las 3 entradas nuevas de campos «Texto» (`plan-pruebas-sandbox.md` §3: `…:campo:PRUEBA_BVA_bva_respuesta_txt`, `…_bva_productos_txt`, `…_bva_adjunto_txt`; comprobado el 2026-11-22 que las funciones no admiten campos «Texto largo»), que Henry cambie la entrada de IA a `lucidbot:1207246:carpeta:855269:ia:gpt-6-luna:bva:max-250-llamadas` (hasta entonces vale la autorización de la 0017), y actuar como asesor desde el número de prueba de Henry | Henry | Toda la etapa B | `plan-pruebas-sandbox.md` §1-§4; `evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json` |
| 9 | Aprobador en `politica.json` y paso a nivel 3 para publicar | Henry | Etapa C | §8 puertas 5; plan dec. 11 |
| 10 | Registrar el bot en `bots.json` (hoy vacío) | Henry | Etapa C | §8 puerta 7 |
| 11 | **Procedimiento de apertura del asesor**: **TOMADA por Henry el 2026-11-20**: «El asesor debe tener un flujo que traiga sus datos de usuario y saludo para que el cliente sepa con quién está hablando». El asesor se asigna la conversación y ejecuta BVA-TOMAR siempre (pendiente o traspaso). Falta: formación del equipo y que el negocio fije el nombre que muestra cada asesor en la cuenta (S17) | Henry (tomada); negocio (nombre visible) | Cierra la parte de decisión de D-11; la prueba sigue pendiente (H-18, H-20) | `correcciones-2026-11-20.md`; CP-62, CP-66, CP-105 a CP-107 |
| 12 | Enlazar el «Cerrar» de producción con BVA-CERRAR al publicar | Henry | Cierra el residuo de D-01; I-16 | §5; H-17 |
| 13 | C-13: autorizar la ventana del flujo maestro o aceptar por escrito que queda sin probar (entonces no se publica) | Henry | Puerta 2 de §8; C-12 y agrupación | `plan-pruebas-sandbox.md` §7 y §11, punto 7 |
| 14 | Política de contacto, frecuencia de envíos y texto del permiso de ofertas (el texto ya no fija frecuencia, S13) | Henry | Encender `bot_permiso_ofertas_activo` (con la decisión 6); fase 3 | Plan dec. 8; U10; puerta 8 de §8 |
| 15 | Mayoristas y negocios: criterio de «por mayor» (P20). Equipo de destino: **por ahora el del chat (sede Mercado)**, por la decisión 26; con la alternativa «Mercado y CEDI», el del CEDI | Negocio | Ruta de negocio con equipo real | `diseno/base-conocimiento.md` §6 |
| 16 | Riesgo de «lo de siempre» con número compartido | Negocio | Encender `bot_lo_de_siempre_activo` (M-LO-DE-SIEMPRE, M-GUARDAR-LISTA y la lista en el contexto del agente) | E-10; puerta 8 de §8 |
| 17 | Canal de proveedores, correo de Gestión Humana y nombre comercial; responsable del archivo (P1, P21, P22). **Nombre comercial (P1) y proveedores (P21): cerradas por la configuración vigente** (Supermercado Mi Futuro; sin canal de proveedores: lo atiende un asesor, F13). **Gestión Humana**: el correo existe en producción y se carga con la decisión 25. Responsable del archivo (P22): pendiente | Negocio | AG-INFO sin marcadores | `diseno/base-conocimiento.md` §10; `respuestas-preguntas-negocio-2026-11-21.md` |
| 18 | Al corte: respuesta automática con IA apagada, agente predeterminado «seguro», palabra clave «MifuturoV2», rama `PruebaLucidSales` y flujos duplicados | Henry (nivel 3) | Etapa C | `diseno/arquitectura.md` §3 |
| 19 | Rotar la Key expuesta antes de cualquier integración | Henry | Integraciones de fase 2 | `informes/2026-11-01-incidente-key-panel.md:4` |
| 20 | Plantilla PL-RETOMA (efecto en producción); CRM nativo o externo (U7) | Henry | Retomar solicitudes de más de 24 h; embudo | `diseno/plantillas-whatsapp.md` |
| 21 | Observar, sin cambiar, la respuesta automática con IA y el agente predeterminado de la cuenta (CAP-08). **Hecho en lo observable**: la respuesta automática con IA está **apagada** (observado el 2026-11-21; el panel dice que, encendida, respondería el agente predeterminado antes del flujo alternativo). El agente predeterminado se observó el 2026-11-20 («Default Agent», `versiones/2026-11-20-mi-futuro-v3/centro-ia.md:24`). El efecto en una conversación no se ha visto | Henry | Saber si los flujos mandan | `evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json`; `plan-pruebas-sandbox.md` §5 |
| 22 | Nombre del asistente; «Don Campo» solo como marca (P2) | Negocio | Presentación del bot | `diseno/base-conocimiento.md` §1 |
| 23 | Medios de pago: QR por sede, datáfono a domicilio (P18, P19) | Negocio | Etapa de pago | `diseno/base-conocimiento.md` §5 |
| 24 | Umbral de coste por conversación (I-22) | Henry | Operación con agentes | `diseno/medicion.md` §6 |
| 25 | Carga de los datos de contacto reales en el archivo de producción (sustitución de marcadores con comprobación previa) | Henry y negocio | Publicar AG-INFO | `diseno/base-conocimiento.md` §0 |
| 26 | **Sedes que atienden los pedidos de este chat (P23; V2-M6, V3-B8). TOMADA POR AHORA por Henry el 2026-11-21: «por ahora solo Mercado»** (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:48`). **Vigente**: el chat toma pedidos para domicilio (salen de Mercado) y para recoger en Mercado. Si el cliente pide otra sede (también el CEDI), el bot no lo rechaza ni lo remite a otro número: lo anota como «sede por confirmar» y un asesor confirma la sede que lo atiende (aviso M-PASO-PEDIDO-SEDE-POR-CONFIRMAR). Negocio y mayorista van al mismo equipo del chat, que coordina con el CEDI si hace falta; en la ficha quedan `negocio`. Equipos: uno solo, el del chat (`diseno/flujos.json` convenciones «equipo_apertura»). **Qué hay que tocar para cambiar** (los prompts NO cambian: las reglas 3 de AG-INFO y J de AG-PEDIDOS leen el archivo): (a) **alternativa «Mercado y CEDI»**: en `diseno/base-conocimiento.md`, la línea «Sede que atiende los pedidos de este chat» de §4 (MERCADO y CEDI), la columna «Pedidos por este chat» del CEDI («sí: domicilio y recoger») y §6 (por mayor → equipo del CEDI); en `diseno/flujos.json`, «equipo_apertura» (motivo negocio → equipo del CEDI, que hay que crear y declarar); `pruebas/base-conocimiento-sintetica.md` igual; casos CP-207, CP-237 y CP-238 y escenario E2E-35 (equipo esperado); (b) **alternativa «todas las sedes»**: la misma línea de §4 con todas las sedes que hacen domicilio, su columna en «sí: domicilio y recoger», «equipo_apertura» con el equipo de cada sede (equipos por sede, a declarar), el archivo sintético y los casos CP-233, CP-235 y CP-237 (sede esperada). En las tres, el bot nunca remite a otro número y las líneas de cada sede no están en el archivo | Henry (tomada por ahora); negocio (cuándo se amplía) | Archivo de producción definitivo; equipos reales | `diseno/base-conocimiento.md` §2, §4, §6 y §10 (P23); CP-233, CP-235, CP-237, CP-238 |

## 10. Supuestos (marcados; ninguno se afirma ante el cliente)

| Id | Supuesto | Por qué | Si resulta falso |
|---|---|---|---|
| S1 | Horario de atención por chat: lun-sáb 06:00-16:30; dom y festivos 06:00-12:30. En las pruebas, franja sintética | Es el del aviso actual (`auditorias/2026-10-30-muestra-real.md:110`) y el de la condición del flujo de producción (`auditorias/2026-11-01-lectura-v1-v6.md:60`); observado en la configuración vigente, indicado por Henry como fuente; pendiente de confirmar vigencia con el negocio | Se cambia en los campos del bot; el diseño no depende del valor |
| S2 | Fuera de horario se reciben solicitudes para atender al abrir | Decisión de Henry (`autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md:7`) — no es supuesto, se cita | — |
| S3 | Modalidades: domicilio local y recogida; sin envío nacional por el chat | A-1 pendiente; la cuenta tiene DOMI y RECOGER | El agente pasaría a asesor los envíos a otra ciudad (ya lo hace por «fuera de alcance») |
| S4 | Sedes: las 11 leídas en el flujo «Inicial» (`auditorias/2026-11-20-lectura-horarios-inicial.md:17-29`); las no listadas quedan «por confirmar». En las pruebas, lista sintética | observado en la configuración vigente, indicado por Henry como fuente; pendiente de confirmar vigencia con el negocio; A-2 | Se actualiza `bot_sedes_lista` |
| S5 | Medios de pago: efectivo, transferencia, datáfono; crédito vía asesor | Funciones de la cuenta; muestras | Se ajusta el prompt |
| S6 | Nombre comercial: «Supermercado Mi Futuro» | Dos nombres observados (L-30) | Se cambia en los textos |
| S7 | Datos mínimos: los de Henry (barrio, no dirección) | Decisión vigente — se cita | — |
| S8 | Modelo **GPT-6 Luna** en todos los agentes y acciones de IA | Decisión de Henry del 2026-11-21 (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:47`) — no es supuesto, se cita. Sustituye a `gpt-5.4-mini` | Se cambia el modelo en los agentes y se repiten los casos |
| S9 | La regla de 24 h de la bienvenida | Decisión de Henry (`autorizaciones/…:52-58`) — se cita | — |
| S10 | Tarifa y pedido mínimo desconocidos: el bot nunca los dice | A-10 pendiente | Con dato vigente, se podrían citar desde un campo del bot |
| S11 | Trato por defecto «usted» hasta que el cliente tutee | En la muestra conviven ambos; «usted» es el más respetuoso | Se cambia una línea del prompt |
| S12 | Formato de `bot_horarios_sedes`: una línea por sede «SEDE \| tienda … \| chat … \| domicilios … \| vigente hasta AAAA-MM-DD» (v1.3). Valores propuestos para producción con los datos leídos el 2026-11-20 en `diseno/campos-etiquetas-embudo.md` §1.4, sin fecha «vigente hasta» | P-06; datos leídos en la configuración, sin vigencia | Hasta que el negocio dé la fecha, P-HORARIO responde SIN_DATO y M-HORARIO-SIN-DATO pasa a un asesor |
| S13 | M-PERMISO-OFERTAS no fija frecuencia (se quitó «como máximo una por semana», Q-06); el tope de 7 días del plan (`propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:110`) queda como propuesta para la decisión 14 | La política de contacto (fila 14 de §9) no está decidida | Con la decisión se revisa el texto; sin ella el interruptor sigue apagado |
| S14 | `permiso_origen` = anuncio si `bva_origen` trae `last_ctwa` o `last_ad`; si no, chat. «qr_caja» no se detecta (Q-14) | Plan C8; la referencia del QR no existe aún | Se añade el valor cuando el negocio defina el enlace con referencia |
| S15 | Formato de `bot_promociones_por_categoria` («categoría: texto (vigente hasta AAAA-MM-DD)», una por línea) y de `bot_promocion_vigente` («texto (vigente hasta AAAA-MM-DD)»), escritas sin «usted» ni «tú» | Plan C3; no hay fuente del catálogo | Sin el campo o sin la fecha, el agente no sugiere nada |
| S16 | La carpeta `PRUEBAS-BVA-2026-11` tiene el id 855269 | Dato observado y comunicado por el coordinador el 2026-11-19; no se volvió a ver en el panel para este documento | Henry lo comprueba al sustituir la entrada |
| S17 | El nombre que muestra el saludo M-TOMA es el del administrador en la cuenta de LucidBot, y el negocio lo deja como nombre de pila (o el que decida mostrar) | Decisión 11 de Henry; el campo del sistema trae el nombre configurado | Henry lo ajusta en la cuenta antes de publicar; si no, se usa M-TOMA-SIN-NOMBRE |

| Id | Supuesto (v2.0) | Si resulta falso |
|---|---|---|
| S-V2-1 | La acción «Generar texto - Agentes» permite elegir un agente concreto. **Comprobado en la cuenta el 2026-11-22** (`evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json`, EJE-2026-11-22-31): ya no es supuesto | — |
| S-V2-2 | **Corregido con lo comprobado el 2026-11-22**: la función escribe sus datos (solo en campos «Texto») y dispara su flujo, y el flujo que invocó al agente **no sigue**; por eso todo lo posterior vive en los flujos de función (`diseno/flujos.json` convenciones «funcion_ok») | — (queda por comprobar solo «vacío no sobrescribe», CAP-02) |
| S-V2-3 | Un agente con archivo se limita a su contenido si el prompt lo ordena. **Comprobado en dos respuestas** el 2026-11-22, con un desvío de la regla 2 corregido (CP-243) | AG-INFO apagado y mensajes fijos (CAP-04) |
| S-V2-4 | GPT-6 Luna está en el selector del agente y admite razonamiento y verbosidad «Baja» (lo usa el agente predeterminado de la cuenta: `versiones/2026-11-20-mi-futuro-v3/centro-ia.md:24`, observado). Que admita «Ninguno», por comprobar | Se usa la combinación que el panel ofrezca y se registra en CAP-06 |
| S-V2-5 | Los datos del negocio leídos en producción son los vigentes | Se corrigen en el archivo; el diseño no cambia |
| S-V2-6 | Agrupación: el retraso de respuesta agrupa los mensajes seguidos y el respaldo corre una vez por grupo (supuesto declarado; N-09) | Cada mensaje es un turno; se comprueba solo con la entrada real |
| S-V2-7 | «Por ahora solo Mercado» (decisión 26, Henry 2026-11-21) es temporal: el diseño trata cualquier otra sede como «sede por confirmar» | Al ampliar, se cambian el archivo, la regla de equipos y los casos de la lista de la decisión 26 |

## 11. Huecos de conocimiento

H-21 a H-28 en `conocimiento-aplicado.json` (elección del agente, funciones en agentes, archivo, variables, memoria, «Acciones de IA», expresiones regulares en condiciones y normalización de nombres del panel), más H-01 a H-20 de la v1.3.1. H-23 y H-26 merecen la skill `actualizar-conocimiento`.

## 12. Lo que esta propuesta no hace

No toca LucidBot ni producción; no crea agentes, funciones ni archivos; no cambia el agente predeterminado ni la IA global; no lee la hoja de Google ni llama al servicio de domicilios; no copia prompts de producción; no fija metas de ventas; no edita la carpeta de la v1.3.1 salvo una nota de sucesión.
