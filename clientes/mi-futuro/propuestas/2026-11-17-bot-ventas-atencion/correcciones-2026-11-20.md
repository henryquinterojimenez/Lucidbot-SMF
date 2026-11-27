# Ajuste del BVA antes de construir (v1.3 → v1.3.1)

> Cliente: `mi-futuro` · Tarea T-20261120-01 · 2026-11-20 · Estado: **propuesto**. Diseño en local; nada construido, enviado ni simulado (la simulación y la evaluación las lanza el coordinador).
> Entradas: `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-6.json`, que aprobó la v1.3 **solo como diseño listo para construir** en `PRUEBAS-BVA-2026-11` (cuatro bajos, V6-01 a V6-04), y la **decisión 11 de Henry** (2026-11-20), literal: «El asesor debe tener un flujo que traiga sus datos de usuario y saludo para que el cliente sepa con quién está hablando».
> Rutas relativas a esta carpeta salvo `evaluaciones/`, `docs/` y `conocimiento/`. Estados de fuente según `.claude/skills/construir-bot/mapa-conocimiento.md:25-32`. Las citas de `cobertura-plan-y-auditoria.md`, `correcciones-2026-11-19.md` y `conocimiento-aplicado.json` se reasignaron por script a las líneas de hoy.

## 1. Bajos de la sexta evaluación

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| **V6-01** CP-26, CP-30 y CP-88 sin hora, turnos o ficha | CP-26 con hora (dentro de horario) y los textos de sus tres turnos; CP-30 con hora; CP-88 con la ficha (recoger en GALERIA, efectivo), hora y texto del pedido. Criterios sin cambios | `casos-prueba.json:323`, `:372`, `:1095` | — | CP-26, CP-30, CP-88 |
| **V6-02** La confirmación de la ficha al abrir dependía de la marca «(ficha)», que P-RESUMEN no ponía en el caso normal | Se resuelve de las dos formas: (a) el saludo M-TOMA de BVA-TOMAR confirma **siempre** la entrega con `bva_entrega_texto`, armado en el flujo con el pedido en curso y, si falta, con la ficha; (b) P-RESUMEN marca «(ficha)» también cuando el dato coincide con la ficha y el cliente no lo dijo. RG-APERTURA queda sustituida por M-TOMA | `diseno/flujos.json:217`; `diseno/mensajes.md:57`, `:109`; `diseno/prompts.md:176` | FLU-10 y DES-03 (establecer campo, documentadas) | CP-105; E2E-07, E2E-33 |
| **V6-03** Fuera de horario, la cantidad se decía de dos formas | La regla 11 dice que fuera de horario la cantidad de un producto claro no se pregunta: se anota «(cantidad por confirmar)» y va a falta; la regla 9 limita la pregunta de cantidad al modo «dentro» y remite a la 11; la nota de formato ya decía lo mismo | `diseno/prompts.md:111`, `:113`, `:147` | Diseño propio | CP-27; E2E-07, E2E-33 |
| **V6-04** Las lecciones no recogían la quinta ni la sexta evaluación | L-115 (quinta evaluación) y L-116 (sexta evaluación y decisión 11); nota en la cabecera de `mensajes.md` | `lecciones-aprendidas.md:169`, `:170`; `diseno/mensajes.md:3` | — | — |

## 2. Decisión 11 de Henry: el asesor se presenta al tomar la conversación

| Decisión | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| El asesor abre **siempre** una conversación (pendiente o traspaso) con un flujo que lo presenta | BVA-TOMAR, paso 0: el asesor se asigna la conversación en la bandeja y envía el flujo. Un flujo no puede saber qué administrador lo envía: «Asignar conversación a un administrador» pide elegir uno fijo, por eso la asignación la hace el asesor | `diseno/flujos.json:212`, `:215` | HUM-03 `conocimiento/lucidbot/procedimientos/lucidbot.md:560-568` (documentada); asignar desde la bandeja: `conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md:50` (documentada) | CP-62; E2E-07 |
| Pasa a modo humano y deja la conversación al asesor | BVA-TOMAR paso 1 (sin cambios de fondo): transferir a humano, quitar `pendiente-apertura`, estado `con_asesor`, conservar la asignación | `diseno/flujos.json:216` | HUM-01 `conocimiento/lucidbot/procedimientos/lucidbot.md:537-548` (documentada) | CP-62, CP-105 |
| UN saludo con el nombre del asesor, en el trato del cliente, que confirma lo anotado | Pasos 2-5 (tras la séptima evaluación: 2 entrega, 3 ventana, 4 nombre y variante, 5 regla): `bva_entrega_texto` y M-TOMA / M-TOMA-CORTO con `{{assigned_admin_name}}`; sin nombre, M-TOMA-SIN-NOMBRE / -CORTO y una nota interna para que el asesor se presente. Es el único mensaje del bot al tomar la conversación; **sustituye a RG-APERTURA** (el asesor ya no escribe un saludo propio) | `diseno/flujos.json:217-220`; `diseno/mensajes.md:51-62`, `:109`; `diseno/campos-etiquetas-embudo.md:35`, `:90`; `diseno/arquitectura.md:17`, `:63` | Ver §3 (nombre del asesor) | CP-105, CP-106; E2E-07, E2E-26, E2E-29 |
| Solo el nombre que el negocio decida mostrar | El mensaje solo usa el nombre del administrador; nunca teléfono, correo, documento ni otro dato. Supuesto S17: el nombre de la cuenta es el que se muestra (nombre de pila o el que decida el negocio) | `diseno/flujos.json:220`; `propuesta.md:172`, `:298` | Decisión 11; S17 | CP-105 |
| D-11: la parte de decisión queda cerrada | §9 fila 11 pasa a **tomada**; el riesgo D-11 queda **abierto (residual)**: el asesor que escribe sin ejecutar BVA-TOMAR, con la salvaguarda 3b (H-18) y CP-66 | `propuesta.md:267`, `:169`; `casos-prueba.json:813` | HUM-05 observada solo en audio (por comprobar, H-18) | CP-66 |
| Decisión principal del diseño | Decisión 21 en `propuesta.md` §4; versión 1.3.1 | `propuesta.md:140`, `:4` | — | — |

## 3. De dónde sale el nombre del asesor

- **Búsqueda** (`consultar_conocimiento.py`, 2026-11-20; registrada en `conocimiento-aplicado.json`, «busquedas»): «nombre del agente asignado variable», «administrador asignado nombre», «nombre del usuario que envia mensaje», «respuestas guardadas variables», «agente asignado».
- **Campo del sistema `assigned_admin_name`** (y `assigned_admin_id`): nombre del administrador asignado. **Documentado** en el artículo de campos del sistema (R1-11; `conocimiento/lucidbot/sintesis-plataforma-api-crm.md:110`; CAM-01 lo lista en `conocimiento/lucidbot/procedimientos/lucidbot.md:716`). **Observado** en video, usado en un mensaje de flujo («el administrador te atenderá…», `conocimiento/lucidbot/videos/fichas/2026-10-25-Eyov0r-NJdY.md:41`). **No visto en la cuenta.**
- **`admin_name`**: «quién envía el mensaje desde la bandeja» (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:111`). No hay evidencia de que lo rellene un flujo enviado a mano: no se usa.
- **Hueco H-20** (registrado en `conocimiento-aplicado.json:343`): que `{{assigned_admin_name}}` traiga, en un flujo enviado a mano, el nombre de la **persona** asignada, y qué trae con asignación a un equipo o sin asignación. Se cierra con **CP-107** (sandbox, bloque 4, `plan-pruebas-sandbox.md:178`, `:196`).
- **Alternativas** si H-20 sale en negativo: (1) M-TOMA-SIN-NOMBRE, y el asesor escribe su nombre en su primer mensaje (ya en el diseño, CP-106); (2) un BVA-TOMAR por asesor con el nombre fijo en el texto y la asignación a ese administrador en el flujo (HUM-03 con administrador fijo, documentada). Si con un equipo el campo trae el nombre del equipo, la condición del paso 3 pasa a «conversación asignada a una persona» (H-18) antes de publicar.

## 4. Recursos nuevos para la carpeta de pruebas

- `lucidbot:1207246:campo:PRUEBA-BVA-bva_entrega_texto` (fase S1), añadido a la lista de `plan-pruebas-sandbox.md:62`. **`intervencion-henry-2026-11-20.md` hay que regenerarlo** (no se editó).
- `{{assigned_admin_name}}` es un campo del sistema: no se crea ni se declara. El flujo `PRUEBA-BVA-TOMAR` ya estaba en la lista. Henry, como administrador de la cuenta, es el asesor de prueba.

## 5. Casos y escenarios que cambian o son nuevos

- Nuevos: **CP-105** y **CP-106** (críticos, locales), **CP-107** (crítico, sandbox) (`casos-prueba.json:1302`, `:1314`, `:1326`). `criticos_locales` pasa de 72 a 74.
- Cambiados: CP-26, CP-30, CP-88 (V6-01); CP-62 (espera M-TOMA = 1 al tomar y 0 mensajes después) y CP-66 (el asesor escribe sin ejecutar BVA-TOMAR) (`casos-prueba.json:764`, `:813`).
- Escenarios: E2E-07 (turno de la asesora: se asigna y ejecuta BVA-TOMAR; M-TOMA con nombre y «a domicilio en Centro»; criterio «exactamente 1 mensaje del bot al tomar y 0 después», más estricto que el anterior), E2E-26 (contexto: BVA-TOMAR ya ejecutado), E2E-29 (cada atención empieza con un M-TOMA) (`e2e/escenarios.json:281`, `:995`, `:1108`). Siguen siendo 33.

## 6. Lo que queda abierto

- **D-11** (residual): el asesor que no cumple el procedimiento de la decisión 11; salvaguarda 3b y su prueba (H-18, CP-66); formación del equipo.
- **H-20**: nombre del asesor en un flujo enviado a mano (CP-107); alternativas en §3.
- **S17**: el negocio fija qué nombre muestra cada asesor en la cuenta (lo ajusta Henry; Ajustes no es para agentes).
- **D-17** (residuo en P-RESUMEN), **Q-14** (qr_caja), **Q-15** (pedido de la noche y ficha), **H-08** (botón como texto), **H-18**, **N-09** y la agrupación: sin cambios.
- Solo en la plataforma: C-2, C-3, C-4, IA-07, IA-08, H-17, H-19, H-20, HUM-03 en `PRUEBAS-BVA-2026-11`; C-12 y C-13 con la entrada real; la obediencia del modelo real a las reglas 3, 8, 11 y 14.
- Con decisión de Henry o del negocio: el paso 4 del plan (sustituir la entrada `crear-carpeta` por la del id 855269 antes de construir), interruptores (decisiones 6, 14 y 16), decisión 5 y los datos del negocio, decisión 6 (tratamiento de datos, bloquea publicar), residuo de D-01.

## 7. Tras la séptima evaluación y datos del negocio

> Entradas: `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-7.json` (retira la aprobación por dos medios, V7-01 y V7-02, y tres bajos) y `auditorias/2026-11-20-lectura-horarios-inicial.md`, lectura del flujo «Inicial» indicada por Henry. Las citas de este archivo, de `correcciones-2026-11-19.md`, de la matriz y de `conocimiento-aplicado.json` se reasignaron por script a las líneas de hoy. Nada simulado ni evaluado.

### 7.1 Defectos

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| **V7-01** (medio) M-TOMA no estaba declarado como excepción a R-15 ni limitado a la ventana de 24 h | BVA-TOMAR paso 3: M-TOMA solo si el último mensaje del cliente tiene menos de 23 h (ventana con 1 h de margen, como las otras excepciones); si no, no sale nada y una nota interna pide usar PL-RETOMA desde la bandeja y volver a ejecutar BVA-TOMAR cuando el cliente responda. Paso 5: **tercera excepción declarada** a R-15 (una vez por toma, de servicio; también con `no-contactar`). Declarada en todos los sitios que enumeran las excepciones | `diseno/flujos.json:218`, `:220`, `:230`; `diseno/mensajes.md:53`; `propuesta.md:112`, `:129`, `:151`, `:166`; `diseno/arquitectura.md:14`, `:125`; `diseno/plantillas-whatsapp.md:10`; `diseno/integraciones.md:29` | WA-01 `conocimiento/lucidbot/procedimientos/lucidbot.md:770-781` y WA-04 `conocimiento/lucidbot/procedimientos/lucidbot.md:814-822` (documentadas); comparar fechas C-2 por comprobar | CP-48, CP-108; E2E-29 |
| **V7-02** (medio) C2 podía convertir una queja en pedido | Las continuaciones C1 a C4 no aplican si el mensaje trae molestia o reclamo: es queja (desempate) | `diseno/prompts.md:45` | Diseño propio | CP-103, CP-109; E2E-33 |
| **V7-03** (bajo) El plan daba por pendiente lo ya aplicado | Plan y propuesta: entrada por id 855269 y 84 entradas de S1 y S2 **aplicadas por Henry el 2026-11-20** (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:36-39`); queda pendiente que confirme las tres comprobaciones del equipo `PRUEBA-BVA-ASESORES` | `plan-pruebas-sandbox.md:5`, `:16`, `:153`, `:219`; `propuesta.md:264` | — | — |
| **V7-04** (bajo) Contexto de CP-27 y CP-66 | CP-27 declara la solicitud anterior completa y el aviso de hace menos de 6 h; CP-66, una respuesta del cliente que no es un cierre | `casos-prueba.json:335`, `:813` | — | CP-27, CP-66 |
| **V7-05** (bajo) M-TOMA sin modalidad cerraba con «¿Me confirma estos datos?» | Variantes M-TOMA-MODALIDAD y M-TOMA-SIN-NOMBRE-MODALIDAD, que preguntan «¿Me dice si es a domicilio o para recoger?»; `bva_entrega_texto` empieza por coma y añade «para {{bva_cuando}}» si el cliente lo dijo (sugerencia del ejecutor: el pedido de la noche dice para cuándo). Sin campo nuevo: la variante se elige con `bva_modalidad` y `decl_modalidad` vacíos | `diseno/flujos.json:217`, `:219`; `diseno/mensajes.md:58`, `:61` | FLU-10 (documentada) | CP-105 (d); E2E-07 |

### 7.2 Datos del negocio: horarios y sedes

Estado de todos: **observado en la configuración vigente, indicado por Henry como fuente; pendiente de confirmar vigencia con el negocio** (`auditorias/2026-11-20-lectura-horarios-inicial.md:10`, `:42`).

| Dato | Cómo entra en el diseño | Archivo:línea | Fuente | Caso |
|---|---|---|---|---|
| 11 sedes | Valor propuesto de `bot_sedes_lista` para producción; equivalencias ESPERANZA / «La Esperanza» y MERCADO / «Mi Futuro Mercado» por confirmar. S4 y §9 fila 2 pasan de «falta» a «leído en la configuración» | `diseno/campos-etiquetas-embudo.md:94`; `propuesta.md:258`, `:285` | `auditorias/2026-11-20-lectura-horarios-inicial.md:17-29`, `:42` | CP-13 (en pruebas, lista sintética) |
| Horario de tienda por sede | Valor propuesto de `bot_horarios_sedes`, una línea por sede en el formato fijo, con «vigente hasta [falta]»: mientras falte la fecha, P-HORARIO responde SIN_DATO y pasa a un asesor. No se copian los prompts de producción | `diseno/campos-etiquetas-embudo.md:94`; `propuesta.md:257`, `:293` | `auditorias/2026-11-20-lectura-horarios-inicial.md:17-29` | CP-12, CP-64; E2E-24 (sintéticos) |
| Horario de atención por chat (distinto del de tiendas) | `bot_horario_chat` lun-sáb 06:00-16:30, dom-fest 06:00-12:30; S1 cita las dos fuentes | `diseno/campos-etiquetas-embudo.md:94`; `propuesta.md:282` | `auditorias/2026-11-01-lectura-v1-v6.md:60`; `auditorias/2026-11-20-lectura-horarios-inicial.md:40` | — |
| Regla de corte (pedidos, domicilios y recogidas terminan 30-45 min antes del cierre físico) | El bot no calcula ni promete una hora: P-HORARIO repite la regla como texto y dice que un asesor confirma la hora (regla 4). Riesgo nuevo: no coincide con el cierre del chat a las 16:30; lo aclara el negocio | `diseno/prompts.md:219`; `propuesta.md:198` | `auditorias/2026-11-20-lectura-horarios-inicial.md:31` | CP-64 |
| Matriz | A4, C-6, C-7, H13 y el resumen de §7 citan la lectura y su estado | `cobertura-plan-y-auditoria.md:15`, `:119`, `:120`, `:155` | — | — |
| E2E-23 | Declara su lista sintética de sedes, porque en la configuración leída Mayales sí aparece | `e2e/escenarios.json:889` | — | E2E-23 |

En la carpeta de pruebas los campos del bot siguen llenándose con datos sintéticos (`plan-pruebas-sandbox.md` §4, paso 2). La lista de recursos del sandbox **no cambia** en esta sección.

### 7.3 Lo que queda abierto

- **D-11** (residual): el asesor que no ejecuta BVA-TOMAR (salvaguarda 3b, H-18, CP-66).
- **H-20**: nombre del asesor en un flujo enviado a mano (CP-107).
- **`fecha_ultimo_msg_cliente` atrasada** si en modo humano no corre ningún flujo (C-12): BVA-TOMAR podría no enviar M-TOMA dentro de la ventana; el error va hacia no enviar y dejar la nota (`propuesta.md:171`).
- **Horarios y sedes**: vigencia, fecha «vigente hasta», festivos, quién los mantiene, equivalencias de nombres y la diferencia entre el cierre del chat y la regla de corte (negocio; §9 filas 1 y 2).
- **Equipo de prueba**: que Henry confirme sus tres comprobaciones.
- Sin cambios: **D-17** (P-RESUMEN), **Q-14**, **Q-15**, **H-08**, **H-18**, **N-09** y la agrupación; lo que solo se cierra en la plataforma (C-2, C-3, C-4, IA-07, IA-08, H-17, H-19, H-20, HUM-03; C-12 y C-13 con la entrada real) y las decisiones pendientes (interruptores 6, 14 y 16; decisión 5; decisión 6; S17; residuo de D-01).
- `criticos_locales`: 76 (nuevos CP-108 y CP-109). Escenarios: 33.
