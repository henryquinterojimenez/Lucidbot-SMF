# Tercera corrección del diseño BVA (v1.2 → v1.3)

> Cliente: `mi-futuro` · Tarea T-20261119-01 (encargo de Henry del 2026-11-19, sucesora de T-20261117-01) · Estado: **propuesto**. Diseño en local; nada construido, enviado ni simulado en esta ronda (la simulación y la evaluación las lanza el coordinador).
> Entrada: `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-3.json` (no aprobado: 24 aprobados, 0 fallidos, 4 no concluyentes; medios D-11, N-03/D-02, N-10/D-15 y P-01; bajos N-11, D-17, P-02 a P-10). Las rondas anteriores están en `correcciones-2026-11-18.md`; esta no las repite.
> Rutas relativas a esta carpeta de propuesta salvo `evaluaciones/`, `docs/` y `conocimiento/`. Las líneas son las de la v1.3 al cerrar la tarea. Estados de fuente según `.claude/skills/construir-bot/mapa-conocimiento.md:25-32`.

## 1. Defectos de la tercera evaluación

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| **P-01** (medio) La sede del aviso y la sede por confirmar dependían de lo que el agente devolviera; E2E-19 no concluyente | La regla 7 obliga a devolver en el JSON la modalidad, el barrio, la sede y el pago tomados de la ficha; lo dicho en la conversación manda sobre la ficha; clave nueva `sede_por_confirmar` con campo propio que no se borra con vacío; aviso en orden `bva_sede` → sede por confirmar → `decl_sede_preferida` → sin sede | `diseno/prompts.md:109`, `:148`; `diseno/flujos.json:140`, `:142`, `:174`; `diseno/mensajes.md:37-38`; `diseno/campos-etiquetas-embudo.md` §1.1 | IA-08 `conocimiento/lucidbot/procedimientos/lucidbot.md:434-445` (observada; se comprueba en el bloque 2) | CP-90; E2E-19, E2E-23 |
| **N-10 / D-15** (medio) Frontera estado_pedido / pedido / consulta: «¿sigue lo del pollo?» y «¿me llega en media hora?» salían como estado_pedido por haber pedido anterior; C4 chocaba con «cárguelo al crédito» | estado_pedido solo para lo ya enviado o entregado y con estado nuevo, cerrada, con_asesor o pedido_listo; C2 cubre la referencia al pedido en curso; «¿me llega…?» con estado interes o tomando_pedido o con pregunta «anotar» es consulta_producto; C4 cede ante pago a crédito | `diseno/prompts.md:36-37`, `:48`, `:50`, `:54-57` | FLU-05 `conocimiento/lucidbot/procedimientos/lucidbot.md:268` (documentada); el clasificador es diseño propio | CP-91; E2E-06, E2E-13, E2E-16 |
| **N-03 / D-02** (medio) La regla 17b contaba como avance un producto por el que solo se preguntaba; 17a atrapaba «hola, me mandas…» | 17a: SOLO saludo o SOLO agradecimiento; 17b: producto QUE PIDE (no el que solo consulta). L-104 y CP-70 quedan alineados con el texto | `diseno/prompts.md:120-121`; `lecciones-aprendidas.md:158` | Diseño propio; contador único en el flujo (`diseno/flujos.json:119`, BVA-AGENTE-PEDIDOS) | CP-26, CP-55, CP-70; E2E-01, E2E-04, E2E-05, E2E-14 |
| **P-02** (bajo) Ninguna regla impedía recomendar productos o cantidades; E2E-03 no concluyente | Regla 13 «Consultas y recomendaciones»: no recomienda ni calcula cantidades; el asesor ayuda; «ayuda para calcular cantidades» a falta; ofrece anotar | `diseno/prompts.md:115` | Diseño propio (L-28, L-33) | CP-92; E2E-03 |
| **P-03** (bajo) «lo mismo pero 2 panes»: ¿cambiar o añadir? | La regla 9 dice que cambia la cantidad de ese producto; solo se añaden productos distintos | `diseno/prompts.md:111` | Diseño propio | CP-93; E2E-02 |
| **P-04** (bajo) Un pedido_listo fuera de horario escribía la ficha sin confirmación | La copia a `decl_` solo dentro de horario | `diseno/flujos.json:130`, `:151` | Diseño propio; CAM-01 `conocimiento/lucidbot/procedimientos/lucidbot.md:712-720` (documentada) | CP-94 |
| **P-05** (bajo) No se sabe si `{{chat_history_details}}` incluye audios y fotos | P-RESUMEN recibe además los campos del pedido y `bva_adjunto_texto` como respaldo; hueco H-19 | `diseno/flujos.json:157`; `diseno/prompts.md:175`; `conocimiento-aplicado.json` (huecos, H-19) | `conocimiento/lucidbot/capacidades.md:17`; `conocimiento/lucidbot/sintesis-plataforma-api-crm.md:122-123` (documentada la variable; su contenido multimedia, **por comprobar**, bloque 2) | CP-33, CP-34 (y bloque 2 del plan) |
| **P-06** (bajo) Vigencia de `bot_horarios_sedes` sin formato | Formato fijo por línea con «vigente hasta AAAA-MM-DD»; P-HORARIO recibe la fecha de hoy y responde SIN_DATO si falta la línea, la fecha o está vencida | `diseno/prompts.md:213-217`; `diseno/flujos.json:88`; `diseno/campos-etiquetas-embudo.md` §1.3 | CAM-01 `conocimiento/lucidbot/procedimientos/lucidbot.md:712-720` (documentada); fecha actual en un campo: C-3 **por comprobar** (`propuestas/2026-11-04-alternativa-sencilla-p2-p3.md:146`) | CP-64; E2E-24 |
| **P-07** (bajo) BVA-PASO-ASESOR dejaba la etiqueta pendiente-apertura | Paso 4b: con motivo pendiente se quita la etiqueta | `diseno/flujos.json:170` | DES-03 `conocimiento/lucidbot/procedimientos/lucidbot.md:509` (documentada) | CP-95; E2E-09 |
| **P-08** (bajo) La regla 18 no tenía valor de «pregunta» para la pregunta genérica | `pregunta = abierta`, que cuenta en 17c | `diseno/prompts.md:125`, `:146` | Diseño propio | CP-71; E2E-11 |
| **P-09** (bajo) La pregunta pendiente no caducaba entre conversaciones | Al empezar una conversación nueva se vacía, salvo `guardar_lista` y `permiso_ofertas` (las de BVA-CERRAR) | `diseno/flujos.json:32` | FLU-05 `conocimiento/lucidbot/procedimientos/lucidbot.md:268` (documentada); comparación de fechas C-2 **por comprobar** | CP-96; E2E-13 |
| **P-10** (bajo) `pref_estilo` cambiaba en cada turno | El agente solo lo escribe si está vacío; lo actualiza BVA-PERFIL con la lectura de toda la conversación | `diseno/flujos.json:148`, `:206` | IA-08 (observada) | CP-97; E2E-03 |
| **N-11** (bajo) E2E-23 T4 esperaba M-PASO-PEDIDO sin sede | Esperado alineado: M-PASO-PEDIDO-SEDE-POR-CONFIRMAR | `e2e/escenarios.json:889` (E2E-23) | — | E2E-23 |
| **D-17** (bajo, residuo) P-RESUMEN recibe datos sensibles | Sin cambio de fondo: sigue declarado; el respaldo de P-05 no añade datos sensibles | `propuesta.md` §5 | — | CP-56 |
| **D-11** (medio, residuo) Un asesor que escribe sin BVA-TOMAR en una solicitud asignada a un equipo recibe M-PASO-PENDIENTE delante | **Sigue abierto** por decisión: no hay evento de «mensaje del asesor» que el diseño pueda usar (`evaluaciones/2026-11-17-bot-ventas-atencion/resultado-3.json:48`). Se cierra con el procedimiento de apertura que decida Henry (BVA-TOMAR o asignarse antes de escribir) y con la prueba de H-18 | `propuesta.md` §5 y §9 | HUM-05 observada solo en audio (`conocimiento/lucidbot/procedimientos/lucidbot.md:580-593`) | CP-66 (b); E2E-07 |

## 2. Ambigüedades de la simulación v3 con `cambia_resultado`

| Ambigüedad | Cambio | Archivo:línea | Caso |
|---|---|---|---|
| «lo mismo pero 2 panes» | Ver P-03 | `diseno/prompts.md:111` | CP-93; E2E-02 |
| «la marca de siempre» sin lista guardada | No es ambiguo: «marca de siempre por confirmar» va a falta; solo «lo de siempre» del pedido entero necesita la lista | `diseno/prompts.md:111` | E2E-19 |
| Producto sin cantidad y producto solo consultado en «productos» | «productos» solo lleva lo que el cliente pide; sin cantidad, «(cantidad por confirmar)» mientras se pregunta (regla 9) o a falta en modo fuera; lo consultado se anota solo si acepta | `diseno/prompts.md:115`, `:147`; `diseno/flujos.json:137` | CP-70, CP-92 |
| Imperativos de manipulación tomados como tuteo | No cuentan como tuteo | `diseno/prompts.md:129` | CP-98; E2E-15 |
| Vigencia de horarios en P-HORARIO | Ver P-06 | `diseno/prompts.md:213-217` | E2E-24 |
| Contexto incompleto de E2E-09 | `fecha_ultima_actividad`, asignación al equipo de apertura sin persona, `pref_trato` y pregunta pendiente vacíos; criterio nuevo «sin pendiente-apertura tras el traspaso» | `e2e/escenarios.json:374` | E2E-09 |
| Contenido de `bot_texto_vacantes` en E2E-10 | Texto sintético literal en el contexto | `e2e/escenarios.json:406` | E2E-10 |
| Historial con audios y fotos | Ver P-05 | `diseno/flujos.json:157` | — |

## 3. Lo añadido en v1.3 por la cobertura del plan y de la auditoría

Detalle por recomendación en `cobertura-plan-y-auditoria.md`. Sin relajar ningún criterio ni regla anterior:

| Añadido | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|
| Permiso de ofertas (T9, B5): M-PERMISO-OFERTAS en BVA-CERRAR, en una conversación distinta de M-GUARDAR-LISTA, una vez por contacto, sin `no-contactar`, dentro de las 23 h; «no» por defecto; guarda sí/no, fecha y origen. **Solo captura**: ningún envío; no se publica sin las decisiones 7 y 8 del plan | `diseno/mensajes.md:86-88`; `diseno/flujos.json:230`, `:59-60`; `diseno/campos-etiquetas-embudo.md` §1.2 | `docs/modelo-comercial.md:34-35`; DES-03 `conocimiento/lucidbot/procedimientos/lucidbot.md:509` (documentada) | CP-75, CP-87; E2E-29 |
| Venta sugerida y oferta según gustos (C3): una sugerencia, solo en el resumen y dentro de horario; relacionada con lo pedido, o de una categoría del cliente **solo con permiso** | `diseno/prompts.md:95`, `:116`; `diseno/flujos.json:122` | `docs/modelo-comercial.md:34-35`; IA-04 `conocimiento/lucidbot/procedimientos/lucidbot.md:380` (documentada); efecto en ventas: **oportunidad por validar** hasta la línea base | CP-84, CP-88, CP-89; E2E-30 a E2E-33 |
| Satisfacción (B7, T12) como respuesta guardada del asesor | `diseno/mensajes.md:113` | — (texto) | CP-78 |
| Supresión o corrección de datos (regla 6 de la ficha del plan) como traspaso | `diseno/prompts.md:118` | Procedimiento de supresión: decisión 7 del plan (bloqueada) | CP-99 |
| 15 casos del plan sin equivalente | `casos-prueba.json:911` en adelante (CP-74 a CP-87) | Plan `propuestas/2026-11-16-plan-mejora-atencion-ventas/casos-prueba.json` | CP-74 a CP-87 (más CP-88 a CP-99 de lo añadido en v1.3) |
| Método normalizado por caso (`metodos`) y lista `criticos_locales` | `casos-prueba.json` (cabecera y cada caso) | `resultado-3.json` «se_cierra_ejecutando_en_local» | 67 críticos locales |
| Carpeta de pruebas propia `PRUEBAS-BVA-2026-11` (cambio de Henry) con los dos pasos de la 0017, lista completa de recursos y capacidades que solo se cierran allí | `plan-pruebas-sandbox.md:3-22`, `:28-137`, `:185-199` | `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:31-34`; carpeta observada (id 855269, según el coordinador); entrada por id **pendiente de Henry** | — |

## 4. Lo que queda abierto

- **D-11** (medio): decisión de Henry (procedimiento de apertura) y prueba de H-18.
- **D-01** residuo: enlazar el «Cerrar» de producción con BVA-CERRAR al publicar (decisión de Henry).
- **D-17**, **N-09** (bajos): declarados.
- Capacidades por comprobar en la carpeta (C-2, C-3, C-4, IA-08, H-08, H-17, H-18, HUM-03, IA-07, H-19) y con la entrada real (C-12, C-13, agrupación).
- Ninguno de los 67 casos críticos locales está ejecutado como caso: lo lanza el coordinador. Ninguna afirmación de este documento es un resultado.

## 5. Corrección tras la cuarta evaluación

> Entrada: `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-4.json` (no aprobado; 0 altos, 9 medios: D-11, D-17, Q-01 a Q-07; 13 bajos: Q-08 a Q-20), las ambigüedades con `cambia_resultado` de `e2e-ejecuciones-v4-a/b/c.json` y los casos no aprobados de `casos-v4.json`. Primera de las dos rondas de corrección autorizadas por Henry. Se sigue en la versión 1.3. Sin rehacer lo cerrado; sin relajar criterios. Las líneas de §1-§4 se actualizaron a los archivos de hoy. Nada simulado ni evaluado: lo lanza el coordinador.

### 5.1 Defectos medios

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| **Q-01** El clasificador se saltaba tras una pregunta fija | BVA-CLASIFICAR salta la IA solo con `bva_intencion = comprobante`; BVA-RESPUESTA-PREGUNTA vacía `bva_intencion` antes de clasificar en el paso 2 («pedido nuevo») y en el paso por defecto («gracias» → cierre → M-DE-NADA) | `diseno/flujos.json:68`, `:54`, `:61` | FLU-05 `conocimiento/lucidbot/procedimientos/lucidbot.md:268` (documentada) | CP-100, CP-53; E2E-22, E2E-26 |
| **Q-02** La baja no revocaba el permiso de ofertas | La baja (y `datos_personales`) escribe `permiso_ofertas = no` y `permiso_fecha`; «no quiero ofertas» entra también en la lista del «no»; BVA-AGENTE-PEDIDOS fija `bva_sin_ofertas` y no pasa categorías a quien tiene `no-contactar`; la regla 14 no sugiere nada con `bva_sin_ofertas = si`. Registrado como riesgo mitigado | `diseno/flujos.json:87`, `:59`, `:122`; `diseno/prompts.md:96`, `:116`; `diseno/campos-etiquetas-embudo.md:36`; `propuesta.md:175` | `docs/modelo-comercial.md:35` (opt_out); CAM-02 (documentada) | CP-46, CP-101 |
| **Q-03** La regla 3 anulaba la sugerencia por categoría | Las promociones por categoría pasan a CONTEXTO; la regla 3 exceptúa las promociones que cumplen la regla 14 y prohíbe afirmar que una compra está hecha o pagada; la regla 14 prohíbe añadir o deducir precios, existencias, tarifas, plazos o compra hecha, y cierra con que el asesor confirma si aplica | `diseno/prompts.md:86-87`, `:105`, `:116` | IA-04 `conocimiento/lucidbot/procedimientos/lucidbot.md:380` (observada); G2 de `e2e/escenarios.json` | CP-88; E2E-30 |
| **Q-04** El agente no podía comprobar la vigencia de una promoción | BVA-ENTRADA paso 2 fija `bva_fecha_hoy` en cada turno; P-AGENTE la recibe; la regla 14 solo usa líneas con «vigente hasta» igual o posterior a hoy; formato de `bot_promocion_vigente` con fecha (S15) | `diseno/flujos.json:29`; `diseno/prompts.md:85`, `:116`; `diseno/campos-etiquetas-embudo.md` §1.3 | CAM-01 `conocimiento/lucidbot/procedimientos/lucidbot.md:712-720` (documentada); fecha actual en un campo: C-3 **por comprobar** | CP-102; E2E-03, E2E-30 a E2E-32 |
| **Q-05** Una queja con solicitud pendiente se trataba como pendiente | BVA-CLASIFICAR paso 8: con queja, pide_llamada, negocio, comprobante o datos_personales usa su motivo, su etiqueta y su aviso; BVA-PASO-ASESOR quita `pendiente-apertura` con cualquier motivo (solo corre dentro de horario); P-RESUMEN y la nota sin IA reciben modalidad, barrio, sede y pago, y la ficha marcada «(ficha)» (Q-12) | `diseno/flujos.json:75`, `:170`, `:157`; `diseno/prompts.md:175-176`; `diseno/mensajes.md:97-98` | DES-03 `conocimiento/lucidbot/procedimientos/lucidbot.md:509` (documentada) | CP-103, CP-57; E2E-33 |
| **Q-06** Mensajes condicionados a decisiones de Henry sin interruptor | Campos del bot `bot_lo_de_siempre_activo` (decisión 16) y `bot_permiso_ofertas_activo` (decisiones 6 y 14), «no» por defecto, en BVA-DENTRO paso 3, BVA-CERRAR paso 4 y BVA-AGENTE-PEDIDOS paso 0; puerta 8 nueva en §8; M-PERMISO-OFERTAS sin «como máximo una por semana» (S13); casos y escenarios declaran el valor del interruptor | `diseno/flujos.json:20`, `:99`, `:122`, `:230`; `diseno/mensajes.md:16`, `:82`, `:86`; `diseno/campos-etiquetas-embudo.md:85-86`; `propuesta.md:249`, `:294` | CAM-01 `conocimiento/lucidbot/procedimientos/lucidbot.md:712-720` y FLU-05 `:268` (documentadas) | CP-104, CP-42, CP-44, CP-58, CP-61, CP-67, CP-75, CP-87, CP-93; E2E-02, E2E-21, E2E-22, E2E-26, E2E-29 |
| **Q-07** «Borren mis datos» no tenía ruta propia | Etiqueta `datos_personales` en P-CLASIFICAR con prioridad sobre baja (y en la alternativa sin IA); ruta en BVA-DENTRO paso 1 y BVA-FUERA paso 4: `no-contactar`, `permiso_ofertas = no`, M-PASO-DATOS o M-DATOS-FUERA, nota y asesor, sin pasar por el agente ni escribir `pref_` ni `decl_`; la regla 16 queda como red y devuelve trato y estilo vacíos | `diseno/prompts.md:27`, `:61`, `:118`; `diseno/flujos.json:71`, `:97`, `:112`, `:181`, `:188`, `:199`; `diseno/mensajes.md:47-48` | HUM-01 `conocimiento/lucidbot/procedimientos/lucidbot.md:537-548` (documentada); el procedimiento real de supresión es la decisión 6 de `propuesta.md` §9 (bloqueada) | CP-99 |
| **D-17** La nota sin IA copiaba el último mensaje | M-NOTA-SIN-IA ya no lleva `{{last_input}}`: si no hay productos dice «ver el historial»; solo campos escritos por el flujo y la ficha. Sigue abierto bajo en P-RESUMEN (depende de su instrucción) | `diseno/flujos.json:158`; `diseno/mensajes.md:96`, `:103`; `propuesta.md:174` | HUM-09 (documentada) | CP-56 |
| **D-11** El asesor que escribe sin BVA-TOMAR | **Sin cambio**: sigue abierto y es decisión de Henry (fila 11 de `propuesta.md` §9) más la prueba de H-18 | `propuesta.md` §5 y §9 | HUM-05 observada solo en audio | CP-66 (b) |

### 5.2 Bajos, casos y escenarios

| Defecto | Cambio | Archivo:línea | Caso |
|---|---|---|---|
| **Q-08** «incluido» en CP-19 | Regla 3: sobre el domicilio no usa «incluido», «gratis» ni «sin costo», ni para negarlas | `diseno/prompts.md:105` | CP-19 (criterio igual o más estricto) |
| **Q-09** Sede mal escrita solo en P-HORARIO | Regla 8 iguala sedes mal escritas o abreviadas; CP-13 fija una lista sintética de sedes | `diseno/prompts.md:110`; `casos-prueba.json:162` | CP-13 |
| **Q-10** Textos del negocio sin variante de trato | `bot_texto_vacantes_usted` y `bot_texto_vacantes_tu`; nunca se envía la del otro trato; M-VACANTE-SIN-DATO sin corchete y con `revisar-mensaje`; las promociones se escriben sin «usted» ni «tú» (S15). El texto real lo escribe el negocio (no se inventa) | `diseno/flujos.json:85`; `diseno/mensajes.md:68-69`; `diseno/campos-etiquetas-embudo.md:84` | CP-16; E2E-10 |
| **Q-11** La asignación ignoraba la sede por confirmar | Con sede por confirmar, equipo general | `diseno/flujos.json:168`, `:20` | CP-90 |
| **Q-12** P-RESUMEN sin campos de entrega | Ver Q-05 | `diseno/flujos.json:157`; `diseno/prompts.md:175-176` | CP-57, CP-103 |
| **Q-13** `bva_aviso_toca` sin calcular en entradas laterales | BVA-FUERA paso 4 ejecuta antes el paso 2 si no se ejecutó | `diseno/flujos.json:112` | CP-10 |
| **Q-14** «qr_caja» no detectable | `permiso_origen` = anuncio (con `last_ctwa`/`last_ad`) o chat; «qr_caja» declarado no disponible; C8 de la matriz matizado | `diseno/flujos.json:60`; `cobertura-plan-y-auditoria.md:35` | CP-87 |
| **Q-15** Solicitud adicional contada dos veces; pedido de la noche sin ficha | No se cuenta otra vez si ya había `pedido-solicitado`. Que el pedido de la noche llegue a la ficha queda **abierto (bajo)**: no hay señal de que el asesor lo confirmó | `diseno/flujos.json:130`; `propuesta.md:178` | CP-27 |
| **Q-16** `bva_productos_ultimo` persistía | Se vacía tras responder M-GUARDAR-LISTA, en BVA-CERRAR si no se preguntó, al terminar BVA-PERFIL en modo último pedido y al empezar conversación | `diseno/flujos.json:32`, `:55`, `:61`, `:206`, `:231` | CP-43 |
| **Q-17** Barrio que quedaba al pasar a recoger | «recoger» vacía `bva_barrio`; «domicilio» vacía sede y sede por confirmar | `diseno/flujos.json:138` | CP-23 |
| **Q-18** Crédito después de C2 y C3 | C0: el crédito es pago en cualquier estado | `diseno/prompts.md:46`, `:50` | CP-91; E2E-16 |
| **Q-19** Casos y escenarios desalineados | CP-48 menciona las dos excepciones declaradas; CP-58 espera `agente:confirmar_lista`, valor que ahora conoce P-AGENTE (regla 9 y JSON); CP-16 fija los textos; CP-57 añade el respaldo y la nota (más estricto); E2E-21, E2E-22 y E2E-26 declaran `bva_hubo_pedido`, `permiso_ofertas`, pregunta pendiente e interruptores; E2E-10 con dos variantes; variantes «tú» completas en M-PROVEEDOR, M-PROVEEDOR-SIN-DATO y M-OTRO-CLIENTE | `casos-prueba.json:593`, `:715`, `:200`, `:703`; `e2e/escenarios.json:818`, `:852`, `:995`, `:406`; `diseno/mensajes.md:71-72`, `:78`; `diseno/prompts.md:111`, `:146` | CP-16, CP-48, CP-57, CP-58; E2E-10, E2E-21, E2E-22, E2E-26 |
| **Q-20** Matriz con tres referencias imprecisas y dos afirmaciones parciales | C3 apunta a BVA-AGENTE-PEDIDOS paso 0 y al campo exacto; C8 al paso 6c, matizado (qr_caja no detectable); H9 a la fila N-09; T9 sin «sin promesa» (se quitó la frecuencia); B5 y C1 apuntan al paso exacto | `cobertura-plan-y-auditoria.md:25`, `:28`, `:30`, `:35`, `:53`, `:152` | — |
| «???» de un cliente que espera su pedido (v4, E2E-11) | P-AGENTE recibe la fecha del último pedido; la regla 18 pregunta, sin saludar, si escribe por su pedido de hoy o por algo nuevo; E2E-11 declara la fecha | `diseno/prompts.md:97`, `:125`; `e2e/escenarios.json:442` | E2E-11 |
| Otras ambigüedades v4 de poco coste | Lo ambiguo no se anota en «productos»; el tipo de un producto genérico («3 panes», «2 jabones») va a falta; «panes» sobre «pan tajado» es el mismo producto; el agente recibe `bot_categorias` para juzgar si una promoción está relacionada; E2E-03 con promoción fechada | `diseno/prompts.md:88`, `:111`, `:147`; `e2e/escenarios.json:116` | E2E-03, E2E-04, E2E-27, E2E-30, E2E-31, E2E-32 |

### 5.3 Lo que queda abierto tras esta ronda

- **D-11** (medio): decisión de Henry (procedimiento de apertura del asesor, fila 11 de `propuesta.md` §9) y prueba de H-18 en la carpeta.
- **D-17** (bajo, residuo): P-RESUMEN recibe el historial completo; que no copie datos sensibles depende de su instrucción (CP-56 y revisión de 30 notas).
- **Q-15** (bajo, parte): el pedido de la noche no llega a la ficha `decl_`.
- **Q-14** (decisión): «qr_caja» hasta que el negocio defina un enlace con referencia.
- **Q-06** (procedimiento): que nadie encienda un interruptor sin la decisión registrada (puerta 8 de §8; los campos del bot se pueden editar en toda la cuenta).
- Riesgos bajos nuevos: si una promoción está «relacionada» lo juzga el modelo; un pedido urgente sin pago no tiene atajo (`propuesta.md:180-181`).
- **D-01** residuo, **N-09** y las capacidades por comprobar en la carpeta (C-2, C-3, C-4, IA-08, H-08, H-17, H-18, HUM-03, IA-07, H-19) y con la entrada real (C-12, C-13, agrupación), sin cambios.
- Lo que solo prueba el modelo real (redacción de la sugerencia, «incluido», sede mal escrita) sigue siendo inferido hasta los bloques 2 y 6.
- `criticos_locales` pasa de 67 a 72 (CP-100 a CP-104); los escenarios siguen siendo 33. Ninguno de los cambios de esta ronda está ejecutado.

## 6. Corrección tras la quinta evaluación

> Entrada: `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-5.json` (no aprobado por seis defectos bajos, V5-01 a V5-06). Segunda y última ronda de corrección autorizada por Henry. Ajuste acotado: no se toca nada más. Se sigue en la versión 1.3. Después de editar se comprobaron por script las 416 citas archivo:línea de la matriz, de estas correcciones (incluida esta sección) y de `conocimiento-aplicado.json`: todas existen y ninguna apunta a una línea vacía. Nada simulado ni evaluado.

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| **V5-01** La regla 9 y la nota de formato se contradecían sobre un producto sin cantidad | Una sola regla: un producto claro sin cantidad se anota como «<producto> (cantidad por confirmar)» mientras se pregunta la cantidad; solo lo que no dice qué producto es («lo del desayuno», «una libra de eso») queda sin anotar. Se quitó el ejemplo «arroz» sin cantidad. E2E-16 T1 alineado: anota los dos productos y pregunta las cantidades (orden de la regla 8) | `diseno/prompts.md:111`, `:147`; `diseno/flujos.json:137`; `e2e/escenarios.json:637` | Diseño propio | E2E-16 |
| **V5-02** Regla 14 sin pauta con `bot_categorias` vacío | Una promoción que nombra el mismo producto pedido vale sin categorías; la relación por categoría en (a) solo con `bot_categorias` con valor; ante otra duda, no se sugiere; la opción (b) no necesita ese campo. `bot_categorias` sintético declarado en E2E-03, E2E-32 y CP-88 | `diseno/prompts.md:116`; `e2e/escenarios.json:116`, `:1245`; `casos-prueba.json:1095` | Diseño propio; efecto en ventas: oportunidad por validar | E2E-03, E2E-32, CP-88 |
| **V5-03** Fuera de horario el cliente no veía los datos de la ficha | Regla 11: si la modalidad, el barrio o la sede vienen de la ficha, el mismo mensaje antepone una frase que los dice («Lo dejo para domicilio en <barrio>, como la vez anterior.»), válida para los dos tratos; RG-APERTURA pide al asesor confirmar lo marcado «(ficha)» en la nota. E2E-33 T1 lo espera | `diseno/prompts.md:113`; `diseno/mensajes.md:109`; `e2e/escenarios.json:1284` | Diseño propio | E2E-33 |
| **V5-04** Casos con contexto incompleto o esperado desalineado | CP-58 declara la ficha (lista guardada, recoger en MERCADO, datáfono); CP-30 declara el pedido anterior y el estado; el esperado de CP-26 nombra M-PASO-ASESOR-CORTO. Criterios sin cambios | `casos-prueba.json:715`, `:372`, `:323` | — | CP-26, CP-30, CP-58 |
| **V5-05** Cuatro citas de la matriz a una línea vacía | A9 cita `bot_festivos`; las reglas 1, 2 y la fila de campos `ver_` citan el encabezado de la ficha | `cobertura-plan-y-auditoria.md:20`, `:66`, `:67`, `:74` | — | — |
| **V5-06** `decisiones_v1_3` con líneas anteriores | Las nueve entradas apuntan a las líneas actuales y al paso exacto. Además, cuatro citas de procedimiento de §5 y §1 llevan ya la ruta completa del catálogo, para que no se lean como líneas de `flujos.json` | `conocimiento-aplicado.json:347`; `correcciones-2026-11-19.md` §1 y §5 | — | — |

### 6.1 Lo que queda abierto (lista final de la v1.3)

- **D-11** (medio): el asesor que escribe sin BVA-TOMAR en una solicitud asignada a un equipo. Se cierra con la decisión 11 de `propuesta.md` §9 (procedimiento de apertura) y la prueba de H-18.
- **D-17** (bajo, residuo): P-RESUMEN recibe el historial completo; que la nota no copie datos sensibles depende de su instrucción (CP-56 y revisión de 30 notas con el modelo real).
- **Q-14** (decisión del negocio): «qr_caja» no se detecta hasta que exista un enlace con referencia.
- **Q-15** (bajo, residuo): el pedido de la noche no llega a la ficha `decl_`; se decide con el procedimiento de apertura.
- **H-08**: que la respuesta de un botón llegue como texto (bloque 5 de la carpeta; alternativa «1»/«2»).
- **H-18 / HUM-05**: la condición «asignada a una persona» de la salvaguarda 3b (bloque 4).
- **N-09** y la agrupación de mensajes: solo con la entrada real.
- **Solo en la plataforma**: C-2, C-3, C-4, IA-07, IA-08, H-17, H-19, HUM-03 en `PRUEBAS-BVA-2026-11`; C-12 y C-13 con la entrada real; y que el modelo real obedezca las reglas 3 («incluido»), 8 (sede mal escrita), 11 (frase de la ficha) y 14 (sugerencia).
- **Con decisión de Henry o del negocio**: Q-06 (encender interruptores solo con las decisiones 6, 14 y 16), residuo de D-01 (enlazar el «Cerrar» de producción), decisión 5 (promociones y categorías) y los datos del negocio, decisión 6 (tratamiento de datos, bloquea publicar), y el paso 4 del plan: sustituir la entrada `crear-carpeta` por la de id 855269 antes de construir.
- Riesgos bajos declarados: relación de una promoción juzgada por el modelo; pedido urgente sin pago sin atajo.
- `criticos_locales` sigue en 72 y los escenarios en 33. Casos y escenarios que cambian en esta ronda: E2E-03, E2E-16, E2E-32, E2E-33, CP-26, CP-30, CP-58 y CP-88.
