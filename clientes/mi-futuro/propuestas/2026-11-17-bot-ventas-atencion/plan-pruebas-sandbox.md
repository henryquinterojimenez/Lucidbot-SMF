# Plan de pruebas del bot BVA en su carpeta de pruebas (solo plan)

> Cliente: `mi-futuro` · 2026-11-17; v1.1 y v1.2 del 2026-11-18; **v1.3 del 2026-11-19** (T-20261119-01). Estado: **plan**. No se ha construido, creado, enviado ni leído nada en la cuenta para escribirlo.
> **Cambio de Henry del 2026-11-19**: el BVA se arma en una carpeta propia de LucidBot, **`PRUEBAS-BVA-2026-11`** (cuenta 1207246), y no en la 20150, para facilitar la salida a producción.
> **Estado al 2026-11-20 (V7-03)**: **aplicado por Henry el 2026-11-20** (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:36-39`, «Ampliación (2026-11-20, Henry): recursos del BVA»): la entrada de la carpeta ya es `lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11` y `politica.json` lleva las 84 entradas de S1 y S2 (opción A de `intervencion-henry-2026-11-20.md`). La carpeta existe, vacía, con id observado `855269` (según el coordinador; no vuelto a ver en el panel para este documento). Henry dice que creó el equipo `PRUEBA-BVA-ASESORES`; **pendiente** que confirme sus tres comprobaciones (sin miembros, sin notificaciones, sin asignación automática). Antes de ese paso no se construye nada que use el equipo.
> Recursos declarados hoy en `politica.json` (Henry, 2026-11-20): la carpeta 20150 de P-2/P-3, la carpeta 855269 del BVA y los recursos de S1 y S2 de §2. `envio_mensaje`, `escritura_externa` y `publicacion` → BLOQUEADO (nivel 3).
> Marco: decisión 0017 (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md`) y su **ampliación del 2026-11-19** para el BVA (`:31-34`): mismas condiciones, prefijo `PRUEBA-BVA-`, flujos sin conectar a entradas, solo al contacto de prueba; campos, etiquetas, equipos y uso de IA se piden aparte, recurso por recurso (`:32`). Procedimiento y lecciones de `propuestas/2026-11-08-construccion-p2p3-carpeta.md` y `propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md`. La construcción la invoca una persona con la skill `construir-en-sandbox`; este documento no la ejecuta.

## 0. Carpeta del BVA: los dos pasos de la 0017 aplicados a la carpeta nueva

| Paso | Qué | Estado (2026-11-19) |
|---|---|---|
| 1 | Decisión que cubre el BVA: ampliaciones de la 0017 del 2026-11-19 (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:31-34`) y del 2026-11-20 (`:36-39`) | Registradas |
| 2 | Entrada `lucidbot:1207246:crear-carpeta:PRUEBAS-BVA-2026-11` en `recursos_sandbox` (`politica.json:5`). **Solo autoriza crear la carpeta** (`0017:32`; mismo patrón que `0017:10`) | Aplicada por Henry |
| 3 | Crear la carpeta en Flujos > «Nueva Carpeta» y anotar el id de la URL, sin inventarlo | Hecho según el coordinador: id observado **855269**, carpeta vacía. Estado: observado |
| 4 | Henry sustituye la entrada por `lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11` | **Aplicado por Henry el 2026-11-20** (`0017:36-39`) |
| 5 | Antes de cada acción: `permitir mi-futuro prueba_sandbox --recurso <cadena>` → PERMITIDO, y la URL contiene `acc=1207246` y `folder=855269` | Se aplica desde ya |

La ampliación del 2026-11-19 no declaraba campos, etiquetas, equipos ni IA; la del 2026-11-20 los autoriza uno a uno, tal como figuran en §2 (`0017:36-39`).

**Antecedentes en la carpeta 20150** (no se repiten, se citan): la sonda de aislamiento (bot apagado solo para el contacto, «Enviar flujo» funciona con el bot apagado y no corre ningún flujo de producción, `propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md:237-252`), las opciones observadas de la acción OpenAI (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:8-14`) y las condiciones nativas de modo humano y 24 h (`:152-162`). Son evidencia previa, no pruebas del BVA.

## 1. Nombres

- **Flujos** (13): `PRUEBA-BVA-ENTRADA`, `PRUEBA-BVA-MULTIMEDIA`, `PRUEBA-BVA-RESPUESTA-PREGUNTA`, `PRUEBA-BVA-CLASIFICAR`, `PRUEBA-BVA-RUTAS-FIJAS`, `PRUEBA-BVA-DENTRO`, `PRUEBA-BVA-FUERA`, `PRUEBA-BVA-AGENTE-PEDIDOS`, `PRUEBA-BVA-NOTA`, `PRUEBA-BVA-PASO-ASESOR`, `PRUEBA-BVA-PERFIL`, `PRUEBA-BVA-TOMAR`, `PRUEBA-BVA-CERRAR`, dentro de `PRUEBAS-BVA-2026-11`. Conservan el prefijo `PRUEBA-BVA-`: no chocan con los flujos de la 20150 (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:79-87`). Al publicar se renombran a `BVA-*` (propuesta §6, etapa C).
- **Campos, etiquetas, campos del bot, equipo y tablero**: `PRUEBA-BVA-<nombre>`. **Son recursos de toda la cuenta**, aunque lleven prefijo y se ordenen en una carpeta (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:24`; L-89): se declaran **uno por uno**; la carpeta de flujos no los cubre.

## 2. Recursos que habría que declarar (los añade Henry, con la decisión del §0)

Lista completa en v1.3 (incluida la corrección tras la cuarta evaluación: vacantes por trato, interruptores de decisión, `bva_sin_ofertas`, y la fecha de hoy calculada en BVA-ENTRADA): todos los campos que leen o escriben los flujos y los prompts (comprobado por script contra `diseno/flujos.json`, `diseno/prompts.md` y `diseno/mensajes.md`).

**Fase S1 · sin IA** (bloques 1, 3, 4 y 5 de §6):

```
lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11        (aplicada por Henry el 2026-11-20)
lucidbot:1207246:campo:PRUEBA-BVA-actividad_24h
lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultima_actividad
lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_msg_cliente
lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_aviso
lucidbot:1207246:campo:PRUEBA-BVA-bva_aviso_toca
lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion
lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion_anterior
lucidbot:1207246:campo:PRUEBA-BVA-bva_tiene_pedido_anterior
lucidbot:1207246:campo:PRUEBA-BVA-bva_estado_conv
lucidbot:1207246:campo:PRUEBA-BVA-bva_modo
lucidbot:1207246:campo:PRUEBA-BVA-bva_motivo_paso
lucidbot:1207246:campo:PRUEBA-BVA-bva_intentos_sin_avance
lucidbot:1207246:campo:PRUEBA-BVA-bva_ya_dijo_de_nada
lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_hecha
lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_pendiente
lucidbot:1207246:campo:PRUEBA-BVA-bva_hubo_pedido
lucidbot:1207246:campo:PRUEBA-BVA-bva_productos
lucidbot:1207246:campo:PRUEBA-BVA-bva_productos_ultimo
lucidbot:1207246:campo:PRUEBA-BVA-bva_modalidad
lucidbot:1207246:campo:PRUEBA-BVA-bva_barrio
lucidbot:1207246:campo:PRUEBA-BVA-bva_sede
lucidbot:1207246:campo:PRUEBA-BVA-bva_pago
lucidbot:1207246:campo:PRUEBA-BVA-bva_cuando
lucidbot:1207246:campo:PRUEBA-BVA-bva_falta
lucidbot:1207246:campo:PRUEBA-BVA-bva_resumen_pedido
lucidbot:1207246:campo:PRUEBA-BVA-bva_origen
lucidbot:1207246:campo:PRUEBA-BVA-bva_entrega_texto
lucidbot:1207246:campo:PRUEBA-BVA-decl_sede_preferida
lucidbot:1207246:campo:PRUEBA-BVA-decl_modalidad
lucidbot:1207246:campo:PRUEBA-BVA-decl_zona
lucidbot:1207246:campo:PRUEBA-BVA-decl_pago_habitual
lucidbot:1207246:campo:PRUEBA-BVA-decl_tipo_cliente
lucidbot:1207246:campo:PRUEBA-BVA-obs_pedidos_solicitados
lucidbot:1207246:campo:PRUEBA-BVA-obs_fecha_ultimo_pedido
lucidbot:1207246:campo:PRUEBA-BVA-obs_ultimo_pedido
lucidbot:1207246:campo:PRUEBA-BVA-permiso_guardar_pedido
lucidbot:1207246:campo:PRUEBA-BVA-permiso_ofertas
lucidbot:1207246:campo:PRUEBA-BVA-permiso_fecha
lucidbot:1207246:campo:PRUEBA-BVA-permiso_origen
lucidbot:1207246:campo:PRUEBA-BVA-pref_trato
lucidbot:1207246:campo:PRUEBA-BVA-pref_contacto
lucidbot:1207246:campo:PRUEBA-BVA-bva_dia_semana
lucidbot:1207246:campo:PRUEBA-BVA-bva_fecha_hoy
lucidbot:1207246:campo:PRUEBA-BVA-bva_es_festivo
lucidbot:1207246:etiqueta:PRUEBA-BVA-atendido
lucidbot:1207246:etiqueta:PRUEBA-BVA-entro-modo-humano
lucidbot:1207246:etiqueta:PRUEBA-BVA-pendiente-apertura
lucidbot:1207246:etiqueta:PRUEBA-BVA-pedido-solicitado
lucidbot:1207246:etiqueta:PRUEBA-BVA-cliente-negocio
lucidbot:1207246:etiqueta:PRUEBA-BVA-queja
lucidbot:1207246:etiqueta:PRUEBA-BVA-revisar-mensaje
lucidbot:1207246:etiqueta:PRUEBA-BVA-no-contactar
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_sedes_lista
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horarios_sedes
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horario_chat
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_festivos
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_usted
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_tu
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_lo_de_siempre_activo
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_permiso_ofertas_activo
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_contacto_proveedores
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_promocion_vigente
lucidbot:1207246:equipo:PRUEBA-BVA-ASESORES
```

**Fase S2 · con IA** (bloques 2 y 6):

```
lucidbot:1207246:campo:PRUEBA-BVA-bva_json
lucidbot:1207246:campo:PRUEBA-BVA-bva_respuesta
lucidbot:1207246:campo:PRUEBA-BVA-bva_accion
lucidbot:1207246:campo:PRUEBA-BVA-bva_hubo_avance
lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta
lucidbot:1207246:campo:PRUEBA-BVA-bva_adjunto_texto
lucidbot:1207246:campo:PRUEBA-BVA-bva_perfil_json
lucidbot:1207246:campo:PRUEBA-BVA-bva_ultimo_pedido_ctx
lucidbot:1207246:campo:PRUEBA-BVA-bva_categorias_ctx
lucidbot:1207246:campo:PRUEBA-BVA-bva_sede_por_confirmar
lucidbot:1207246:campo:PRUEBA-BVA-bva_sin_ofertas
lucidbot:1207246:campo:PRUEBA-BVA-decl_acepta_sustitutos
lucidbot:1207246:campo:PRUEBA-BVA-obs_categorias
lucidbot:1207246:campo:PRUEBA-BVA-pref_estilo
lucidbot:1207246:campo:PRUEBA-BVA-pref_formato_entrada
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_categorias
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_categorias_sensibles
lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_promociones_por_categoria
lucidbot:1207246:carpeta:855269:ia:gpt-5.4-mini:bva:max-250-llamadas
```

La última entrada solo **registra** la autorización de IA: la política no limita llamadas ni gasto (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:103`).

**Fase S3 · opcional**:

```
lucidbot:1207246:tablero:PRUEBA-BVA-PEDIDOS          (CAM-03; si se crea en Ajustes, lo crea Henry)
lucidbot:1207246:lugares:PRUEBA-BVA-SEDES            (Herramientas > Lugares cerca de mí, 2 sedes sintéticas; H-8894986)
lucidbot:1207246:etiqueta:PRUEBA-BVA-sede-<nombre>   (solo si HUM-03 a equipo falla; alternativa de L-62)
```

**No se declaran ni se crean**: respuestas guardadas (las ven los asesores reales, L-59: se prueban como texto local); plantillas de WhatsApp (L-58); disparadores, secuencias, palabras clave, respuestas automatizadas y difusiones; agentes del Centro de IA (Ajustes); ningún envío de ofertas (nivel 3).

**Comprobación tras la intervención**: `permitir … --recurso <cada entrada>` → PERMITIDO y `python herramientas/validar_config.py`. La cuenta entera, las etiquetas y equipos de producción, la carpeta 20150 para el BVA y `escritura_externa` siguen BLOQUEADO.

## 3. Reglas de cada sesión (sin excepciones)

1. **Zona prohibida para agentes**: toda la sección Ajustes, perfil y Whitelabel; URL comprobada antes de cada captura, zoom, `find` o `read_page`; nada de volcados de texto ni objetos globales (`informes/2026-11-01-incidente-key-panel.md:235-252`). Lo que haga falta de Ajustes (crear el equipo, el horario laboral de prueba si se usa, ver el retraso de respuesta) lo hace Henry.
2. **Bandeja**: al contacto de prueba se llega por búsqueda o URL directa; **nunca** por clic en la lista ni en el panel derecho por referencia; si se abre otra conversación, se para, se anota la hora y se avisa a Henry en el mismo turno (`informes/2026-11-15-incidencia-conversacion-ajena.md:37-39`, **pendiente de aprobación**: sin ella no hay sesión en la bandeja).
3. **Contacto**: solo el número de prueba de Henry (no se escribe en ningún archivo). Bot apagado solo para esa conversación y comprobado tras recargar, antes de que Henry escriba (antecedente: sonda del 2026-11-08 en la 20150, `propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md:242-245`).
4. **Antes de cada acción**: `permitir … --recurso <cadena>`; URL con `acc=1207246` y `folder=855269` (`PRUEBAS-BVA-2026-11`) para flujos; si falla, no se hace.
5. **Disparadores**: antes de la sesión se comprueba, solo leyendo, que las 12 reglas siguen inactivas.
6. **Parada**: cualquier mensaje de un flujo de producción, asignación a un asesor real, efecto en otro contacto, URL fuera de alcance, un disparador o secuencia que se active, o un valor con aspecto de secreto en pantalla → se para, se restaura y se informa.
7. **Restauración** al final de cada bloque: solo lo que cambió la prueba.

## 4. Construcción (orden y código de procedimiento)

| Paso | Qué | Proc. | Notas |
|---|---|---|---|
| 0 | Hecho por Henry el 2026-11-20: entrada por id 855269 y recursos de S1 y S2 (`0017:36-39`); equipo `PRUEBA-BVA-ASESORES` creado según Henry. **Pendiente**: que confirme las tres comprobaciones de `propuestas/2026-11-08-construccion-p2p3-carpeta.md:213-216` | — | Sin esto no se crea nada |
| 1 | Crear campos y etiquetas de S1 con el tipo exacto | CAM-01, CAM-02 | Recargar para verlos (PROC:717); nunca borrar y recrear |
| 2 | Llenar los campos del bot con datos **sintéticos**; `bot_horarios_sedes` y las promociones con el formato fijo y «vigente hasta AAAA-MM-DD» (P-06, Q-04); los dos interruptores de decisión en «no», y en «si» solo durante los casos que lo declaran (Q-06) | CAM-01 | No se copian valores reales del bot; los interruptores de prueba no deciden nada de producción |
| 3 | Crear los 13 flujos en `PRUEBAS-BVA-2026-11` y **apagar «Estado» y «Bandeja de Entrada» al crearlos** | FLU-01 | Nacen activados (L-91) |
| 4 | `PRUEBA-BVA-ENTRADA`: [T], [R], [H], 3b, etiqueta, tipo de mensaje | FLU-05, FLU-10, DES-03 | — |
| 5 | Rutas fijas, dentro y fuera, con la ruta **sin IA** del clasificador | FLU-05, HOR-03 | Horario con una condición de hora del propio flujo (franja sintética) |
| 6 | `PRUEBA-BVA-PASO-ASESOR`, `PRUEBA-BVA-NOTA` (nota sin IA), asignación al equipo de prueba y transferencia; `PRUEBA-BVA-TOMAR` | HUM-09, HUM-03, HUM-01 | Sin «Notificar a Administradores»; un aviso por traspaso |
| 7 | `PRUEBA-BVA-CERRAR` y `PRUEBA-BVA-RESPUESTA-PREGUNTA` (guardar lista, permiso de ofertas, lo de siempre, oferta de asesor) | DES-03, HUM-04, HUM-01, FLU-05 | Tras cada BVA-CERRAR: recargar, comprobar modo bot y asignación vacía y **volver a apagar el bot para el contacto** antes de que Henry escriba (N-05; regla 3.3; `0017:16`) |
| 8 | (S2, tras la decisión de IA) acciones de IA; **quitar `connect_user_to_human`** de cada una; salida máxima 300 / 1000 / 400 / 300 / 200 | IA-03, IA-06, IA-07, IA-08 | Revisar CP-32 tras crear |
| 9 | (S3) tablero y lugares, si se declararon | CAM-03 | — |
| 10 | Publicar cada flujo; «Bandeja de Entrada» encendida **solo** durante el envío | FLU-01 | L-94 |

**Presupuesto de IA (decisión de Henry)**: `gpt-5.4-mini`, 0,75 USD por millón de tokens de entrada y 4,50 de salida (precio leído el 2026-11-08, `propuestas/2026-11-08-construccion-p2p3-carpeta.md:49`). Estimación para 33 escenarios y los casos con IA (≈ 120 turnos): **≈ 1,2 USD; caso desfavorable ≈ 2,5 USD**. Es una estimación: LucidBot no limita tokens de entrada ni gasto (`:14`); parada a las 250 llamadas o si un caso se repite más de 2 veces; Henry revisa el consumo en OpenAI tras cada bloque.

## 5. Cómo entra un mensaje (límite del método)

Los flujos de prueba **no se conectan** a la entrada. Cada turno: Henry escribe desde su número de prueba (bot apagado para él) → se envía `PRUEBA-BVA-ENTRADA` con «Enviar flujo» → el flujo lee el último mensaje. Que el flujo enviado a mano procese el último mensaje como recién llegado está documentado en video y **por comprobar** (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:43`); es lo primero del bloque 1.

## 6. Bloques y qué cubre cada uno

| Bloque | Contenido | Casos y escenarios | Requiere |
|---|---|---|---|
| 1 · Capacidades sin IA | Lectura del último mensaje al enviar a mano; C-2, C-3; quitar etiqueta (C-13b); tipo de mensaje | CP-05 (fechas fijadas a mano), CP-96 | S1 |
| 2 · Capacidades con IA | C-4; IA-08 con «vacío no sobrescribe»; C-7; IA-07; P-HORARIO; si `{{chat_history_details}}` trae audios y fotos (H-19) | CP-08, CP-09, CP-10, CP-32, CP-33, CP-34, CP-57, CP-60, CP-64, CP-70, CP-71, CP-73, CP-90, CP-91, CP-99, CP-101, CP-102, CP-103 | S2 y decisión de IA |
| 3 · Fuera de horario (horario sintético) | Aviso, supresión de 6 h, pendiente, nota, vacantes | CP-03, CP-04, CP-14, CP-15, CP-16, CP-63, CP-94; E2E-07 (parcial), E2E-08, E2E-09, E2E-10 | S1 (+ S2) |
| 4 · Traspaso y vuelta al bot | Un aviso, nota, equipo vacío, transferencia, silencio en modo humano, 3b (H-18), BVA-TOMAR con el saludo M-TOMA y el nombre del asesor (H-20), BVA-CERRAR (H-17) | CP-02, CP-28, CP-29, CP-31, CP-53 (parte observable), CP-54, CP-62, CP-66, CP-68, CP-95, CP-105, CP-106, CP-107; E2E-07 (turno de la asesora), E2E-11, E2E-12, E2E-18, E2E-26 | S1; equipo creado |
| 5 · Bienvenida, cierre y preguntas fijas | Bienvenida única, «con gusto» una vez, lo de siempre (H-08), M-GUARDAR-LISTA y M-PERMISO-OFERTAS con sus condiciones, trato | CP-05 a CP-07, CP-44, CP-58, CP-59, CP-61, CP-67, CP-69, CP-72, CP-75, CP-76, CP-87, CP-100, CP-104; E2E-02, E2E-22, E2E-29 | S1; Henry como asesor |
| 6 · Agente y escenarios | Escenarios de varios turnos con IA | E2E-01 a E2E-06, E2E-13, E2E-15 a E2E-21, E2E-23 a E2E-25, E2E-27, E2E-28, E2E-30 a E2E-33 | S2 |
| 7 · Embudo (opcional) | Tarjeta en el tablero de prueba | CP-41 | S3 |

Registro por caso: hora (Bogotá), mensaje sintético, flujo enviado, «Flujos/Pasos Ejecutados», «Ver acciones ejecutadas», registro de errores, mensajes del bot y estado final (PRU-06); qué demuestra (texto, ruta o ejecución, L-85) y si el envío fue entregado o no (L-77).

## 7. Capacidades que solo se cierran en la carpeta de pruebas (v1.3)

| Id | Capacidad | Estado hoy | Fuente | Bloque | Casos | Si falla |
|---|---|---|---|---|---|---|
| C-2 | Comparar la fecha de un campo con la hora actual (24 h, 6 h, 23 h) | Por comprobar | `propuestas/2026-11-04-alternativa-sencilla-p2-p3.md:145` | 1 | CP-05, CP-15, CP-61 | Condición nativa «Interactuado en las últimas 24h» solo tras las tres pruebas de `propuestas/2026-11-08-construccion-p2p3-carpeta.md:239-244` |
| C-3 | Guardar la fecha y hora actuales en un campo | Por comprobar | `:146` | 1 | CP-05 | Ídem |
| C-4 | Salida de la acción de IA a un campo propio | Documentada (R2-60), no vista en la cuenta | `:143` | 2 | CP-08, CP-09 | Clasificador por palabras (`diseno/flujos.json`, BVA-CLASIFICAR paso 4) |
| IA-08 | «Obtener datos de JSON» y «tiene algún valor» antes de establecer (vacío no sobrescribe) | Observada en video | PROC:434-445 | 2 | CP-57, CP-90 | Agente en modo texto + P-CLASIFICAR-ACCION |
| H-08 | La respuesta de un botón llega como texto al flujo de respaldo | Por comprobar | FLU-03 (PROC:243-256) | 5 | CP-58, CP-67, CP-75 | Responder «1» o «2» (ya en los mensajes) |
| H-17 | «Transferir conversación a bot» y «Quitar Tarea» desde un flujo enviado a mano | HUM-01 documentada; HUM-04 observada | PROC:537-548, :570-578 | 4 | CP-53 (parte observable) | El asesor usa el icono del robot (HUM-02) |
| H-18 | Condición «conversación asignada» (a una persona y no a un equipo), base de la salvaguarda 3b | Observada solo en audio | HUM-05, PROC:580-593 | 4 | CP-66 (a) | Solo el procedimiento BVA-TOMAR (decisión 11 tomada; el residuo de D-11 sigue abierto) |
| H-20 | `{{assigned_admin_name}}` trae, en un flujo enviado a mano, el nombre de la persona asignada (y qué trae con asignación a un equipo o sin asignación) | Documentada (R1-11) y observada en video; no vista en la cuenta | `conocimiento/lucidbot/sintesis-plataforma-api-crm.md:110`; `conocimiento/lucidbot/videos/fichas/2026-10-25-Eyov0r-NJdY.md:41` | 4 | CP-107 | M-TOMA-SIN-NOMBRE y presentación del asesor en su primer mensaje, o un BVA-TOMAR por asesor con el nombre fijo |
| HUM-03 | Asignar a un equipo desde un flujo | Documentada solo en el artículo | PROC:560-568 (salvedad :564) | 4 | CP-28 | Etiqueta `sede-<nombre>` y filtro de bandeja |
| IA-07 | Voz a texto y análisis de imagen con el proveedor de la cuenta | Documentada; multimodal por comprobar | PROC:418-432; `conocimiento/lucidbot/ecosistema/afirmaciones-a-verificar.md:36-45` | 2 | CP-33, CP-34 | M-AUDIO-NO / M-ADJUNTO-NO-LEGIBLE |
| C-12 | Que un mensaje del cliente en modo humano ejecute algún flujo | Por comprobar. **Antecedente en contra**: en la sonda, con el bot apagado para el contacto, el mensaje entrante no ejecutó ningún flujo (`propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md:244`) | `propuestas/2026-11-04-alternativa-sencilla-p2-p3.md:151` | 4 (solo como observación; la prueba completa es con la entrada real) | CP-02, CP-65 | Si no corren: [R] y `bva-entro-modo-humano` no se escriben en modo humano (limitación L1 de P-2/P-3) e I-16 se mide con la fecha del último mensaje del cliente de los reportes |

## 8. Lo que no se puede ejecutar con este método

| Qué | Por qué | Consecuencia |
|---|---|---|
| Entrada automática por el respaldo (C-13) | Los flujos de prueba no están conectados a la entrada | El bot **no se declara terminado** sin C-13; vía acotada del flujo maestro (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:293-316`) con autorización expresa de Henry |
| «El bot responde tras el cierre» (parte de CP-53, E2E-26 T3) | Con el bot encendido respondería la entrada de producción | Solo local; en la cuenta necesita C-13 o el flujo maestro |
| Agrupación de mensajes (E2E-14, CP-01) | Solo ocurre en la entrada automática | Solo local |
| Instagram y Messenger (CP-52) | Canales de producción | Sin probar |
| Plantillas y ventana de 24 h (CP-47) | Plantilla aprobada por Meta con el número de producción | Sin probar |
| Envío de ofertas, recordatorios y difusiones (CP-77, CP-79) | Nivel 3, campaña autorizada | No se prueban; el BVA no los tiene |
| Webchat, QR, Modo Desarrollo, Simulador (PRU-01 a PRU-04) | Producción o excluidos | No se usan |
| 24 h reales, noches y festivos reales | El método no espera días | Campos y franjas sintéticas |
| Equipo con miembros y notificaciones | El equipo de prueba no tiene miembros | Solo se observa la asignación |
| Horario laboral nativo | Ajustes; observado solo en cursos | Condición de hora |
| Doble check azul al abrir la conversación | No documentado | Observación opcional de Henry (`informes/2026-11-15-incidencia-conversacion-ajena.md:45`) |

## 9. Lo que necesita de Henry

1. ~~Sustituir la entrada de la carpeta y declarar S1 y S2~~: **aplicado el 2026-11-20** (`0017:36-39`).
2. Confirmar las tres comprobaciones del equipo `PRUEBA-BVA-ASESORES` (sin miembros, sin notificaciones, sin asignación automática) y, si quiere, declarar S3.
3. Presupuesto de IA (S2) y vigilancia del consumo.
4. Aprobar las medidas de la incidencia de la conversación ajena antes de cualquier sesión en la bandeja.
5. Escribir los mensajes sintéticos desde el número de prueba de Henry (también un audio y una foto inventados) y actuar como asesor en los bloques 4 y 5.
6. Decidir sobre C-13 (ventana del flujo maestro o aceptar por escrito que queda sin probar, y entonces no se publica).

## 10. Reversión

Se apagan «Estado» y «Bandeja de Entrada» de los flujos `PRUEBA-BVA-*` (no hay «Despublicar», `propuestas/2026-11-08-construccion-p2p3-carpeta.md:7`); campos, etiquetas, campos del bot, equipo y tablero se dejan de usar y **no se borran** sin decisión de Henry; se quitan las entradas de `recursos_sandbox`; el contacto de prueba vuelve a su estado previo. La carpeta `PRUEBAS-BVA-2026-11` se conserva para la salida a producción o se archiva, según decida Henry. La evaluación independiente revisa las ejecuciones registradas, no los documentos.
