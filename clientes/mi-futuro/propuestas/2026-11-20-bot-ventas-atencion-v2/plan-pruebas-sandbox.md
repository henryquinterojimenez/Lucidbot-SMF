# Plan de pruebas del BVA v2.0 en la carpeta `PRUEBAS-BVA-2026-11` (solo plan)

> Cliente: `mi-futuro` · 2026-11-20, corregido el 2026-11-21 (dos veces: tras la primera simulación local y tras la primera evaluación independiente, `correcciones-2026-11-21.md` §16) · Estado: **plan**. Nada creado ni probado para escribirlo.
> Carpeta: `PRUEBAS-BVA-2026-11`, id observado **855269**, cuenta 1207246. Henry aplicó el 2026-11-20 la entrada por id y 84 recursos de S1 y S2 de la v1.3.1 (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:36-39`). El 2026-11-21 Henry amplió la 0017 para el Centro de IA y aplicó las 22 entradas de §3 (106 en total, todas PERMITIDO; `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:41-49`), con tres cambios que prevalecen: **modelo GPT-6 Luna** en lugar de GPT-5.4 mini, **«por ahora solo Mercado»** (decisión 26) y **medidas de la incidencia del 2026-11-15 aprobadas**. Equipo `PRUEBA-BVA-ASESORES`: **observado el 2026-11-21, existe con 0 miembros** (notificaciones y asignación automática: según la confirmación de Henry del 2026-11-20). Respuesta automática con IA: **apagada**, observada el 2026-11-21 (CAP-08 cerrada en lo observable). Registro: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json`. Las 106 entradas de `politica.json` están aplicadas, con guion bajo en las 92 de campo, campo del bot y etiqueta (PERMITIDO).
> **Plan autocontenido** (V2-B13): las reglas de cada sesión (§9), cómo entra un mensaje (§10), las capacidades heredadas (§5), los bloques con sus casos (§6), lo que no se puede ejecutar (§7) y lo que necesita de Henry (§11) están escritos aquí. Se copiaron del plan de la v1.3.1, que ya no hace falta abrir.

## 1. Qué es nuevo y por qué hace falta una decisión

Los **agentes, funciones y archivos del Centro de IA son recursos de toda la cuenta**, igual que campos y etiquetas (L-89): un agente nuevo aparece en la lista de agentes de todos los asesores, y una función puede conectarse a cualquier agente. Su creación no la cubría la carpeta ni la ampliación del 2026-11-20. **Henry amplió la 0017 el 2026-11-21** (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:41-49`) con estas condiciones, que el plan aplica:

- solo los recursos de §3 con prefijo `PRUEBA-BVA-` (agentes y archivo) o `PRUEBA_BVA_` (funciones, porque su nombre no admite guiones, IA-05; y campos, campos del bot y etiquetas, porque el panel cambia los guiones por guiones bajos: observado el 2026-11-21, `diseno/campos-etiquetas-embudo.md` §0.7);
- ninguno se marca como **agente predeterminado**; la **respuesta automática con IA** de la cuenta no se toca (CAP-08 solo la observa);
- ninguna función se conecta a un agente o acción de producción; ningún agente de producción recibe una función de prueba;
- el archivo de conocimiento es **sintético** (sin teléfonos, correos ni datos reales del negocio que no estén ya en la configuración);
- Ajustes sigue prohibido para agentes; el Centro de IA no está en Ajustes (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md:9-16`), pero su página guarda un objeto de configuración de OpenAI que no se lee (`centro-ia.md:3`).

## 2. Recursos ya declarados: cuáles se reutilizan y cuáles sobran

| Grupo (de las 84 entradas) | En la v2.0 |
|---|---|
| Carpeta 855269 | Se reutiliza: aquí van los 19 flujos `PRUEBA-BVA-*` de `diseno/flujos.json` (los 13 de la v1.3.1 renombrados o adaptados, más BVA-RUTA, BVA-AGENTE, BVA-CONTINUAR, BVA-PEDIDO-LISTO, BVA-PASAR-ASESOR, BVA-RESPONDER y los de etapa) |
| Campos del contacto de S1 y S2 (59) | Se reutilizan todos. **Sobran** en la v2.0 `bva_json` y `bva_accion`, que se conservan para la vuelta al esquema v1.3.1 |
| Etiquetas (8) | Se reutilizan todas |
| Campos del bot (13) | Se reutilizan `bot_horario_chat`, `bot_festivos`, promociones, categorías e interruptores. `bot_horarios_sedes`, `bot_sedes_lista`, `bot_texto_vacantes_*` y `bot_contacto_proveedores` **solo** para la vuelta atrás si falla el archivo (CAP-04) |
| Equipo PRUEBA-BVA-ASESORES | Se reutiliza: es el equipo del chat en pruebas (por ahora uno solo, decisión 26) |
| IA `carpeta:855269:ia:gpt-6-luna:bva:max-250-llamadas` | Tope de 250 llamadas, que cuentan también las de los agentes, con **GPT-6 Luna** (0017:47). Henry cambia la entrada `…:ia:gpt-5.4-mini:…` por esta; **hasta que lo aplique, vale la autorización de la 0017** y `permitir` se comprueba con la cadena antigua, anotándolo en cada sesión |

### 2b. Nombres de los 84 recursos reutilizados, tal como los guarda el panel

Cada «-» del nombre pasa a «_» en campos, campos del bot y etiquetas (observado el 2026-11-21; los tres ya creados: `PRUEBA_BVA_actividad_24h`, `PRUEBA_BVA_atendido`, `PRUEBA_BVA_entro_modo_humano`, `evaluaciones/2026-11-20-bot-ventas-atencion-v2/recursos-creados.json`). Carpetas, equipo y registro de IA no cambian. Es la misma lista de `intervencion-henry-2026-11-21-guiones.md`, que Henry aplica en `politica.json`.

```
lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11
lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11
lucidbot:1207246:campo:PRUEBA_BVA_actividad_24h
lucidbot:1207246:campo:PRUEBA_BVA_fecha_ultima_actividad
lucidbot:1207246:campo:PRUEBA_BVA_fecha_ultimo_msg_cliente
lucidbot:1207246:campo:PRUEBA_BVA_fecha_ultimo_aviso
lucidbot:1207246:campo:PRUEBA_BVA_bva_aviso_toca
lucidbot:1207246:campo:PRUEBA_BVA_bva_intencion
lucidbot:1207246:campo:PRUEBA_BVA_bva_intencion_anterior
lucidbot:1207246:campo:PRUEBA_BVA_bva_tiene_pedido_anterior
lucidbot:1207246:campo:PRUEBA_BVA_bva_estado_conv
lucidbot:1207246:campo:PRUEBA_BVA_bva_modo
lucidbot:1207246:campo:PRUEBA_BVA_bva_motivo_paso
lucidbot:1207246:campo:PRUEBA_BVA_bva_intentos_sin_avance
lucidbot:1207246:campo:PRUEBA_BVA_bva_ya_dijo_de_nada
lucidbot:1207246:campo:PRUEBA_BVA_bva_pregunta_hecha
lucidbot:1207246:campo:PRUEBA_BVA_bva_pregunta_pendiente
lucidbot:1207246:campo:PRUEBA_BVA_bva_hubo_pedido
lucidbot:1207246:campo:PRUEBA_BVA_bva_productos
lucidbot:1207246:campo:PRUEBA_BVA_bva_productos_ultimo
lucidbot:1207246:campo:PRUEBA_BVA_bva_modalidad
lucidbot:1207246:campo:PRUEBA_BVA_bva_barrio
lucidbot:1207246:campo:PRUEBA_BVA_bva_sede
lucidbot:1207246:campo:PRUEBA_BVA_bva_pago
lucidbot:1207246:campo:PRUEBA_BVA_bva_cuando
lucidbot:1207246:campo:PRUEBA_BVA_bva_falta
lucidbot:1207246:campo:PRUEBA_BVA_bva_resumen_pedido
lucidbot:1207246:campo:PRUEBA_BVA_bva_origen
lucidbot:1207246:campo:PRUEBA_BVA_bva_entrega_texto
lucidbot:1207246:campo:PRUEBA_BVA_decl_sede_preferida
lucidbot:1207246:campo:PRUEBA_BVA_decl_modalidad
lucidbot:1207246:campo:PRUEBA_BVA_decl_zona
lucidbot:1207246:campo:PRUEBA_BVA_decl_pago_habitual
lucidbot:1207246:campo:PRUEBA_BVA_decl_tipo_cliente
lucidbot:1207246:campo:PRUEBA_BVA_obs_pedidos_solicitados
lucidbot:1207246:campo:PRUEBA_BVA_obs_fecha_ultimo_pedido
lucidbot:1207246:campo:PRUEBA_BVA_obs_ultimo_pedido
lucidbot:1207246:campo:PRUEBA_BVA_permiso_guardar_pedido
lucidbot:1207246:campo:PRUEBA_BVA_permiso_ofertas
lucidbot:1207246:campo:PRUEBA_BVA_permiso_fecha
lucidbot:1207246:campo:PRUEBA_BVA_permiso_origen
lucidbot:1207246:campo:PRUEBA_BVA_pref_trato
lucidbot:1207246:campo:PRUEBA_BVA_pref_contacto
lucidbot:1207246:campo:PRUEBA_BVA_bva_dia_semana
lucidbot:1207246:campo:PRUEBA_BVA_bva_fecha_hoy
lucidbot:1207246:campo:PRUEBA_BVA_bva_es_festivo
lucidbot:1207246:etiqueta:PRUEBA_BVA_atendido
lucidbot:1207246:etiqueta:PRUEBA_BVA_entro_modo_humano
lucidbot:1207246:etiqueta:PRUEBA_BVA_pendiente_apertura
lucidbot:1207246:etiqueta:PRUEBA_BVA_pedido_solicitado
lucidbot:1207246:etiqueta:PRUEBA_BVA_cliente_negocio
lucidbot:1207246:etiqueta:PRUEBA_BVA_queja
lucidbot:1207246:etiqueta:PRUEBA_BVA_revisar_mensaje
lucidbot:1207246:etiqueta:PRUEBA_BVA_no_contactar
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_sedes_lista
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_horarios_sedes
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_horario_chat
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_festivos
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_texto_vacantes_usted
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_texto_vacantes_tu
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_lo_de_siempre_activo
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_permiso_ofertas_activo
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_contacto_proveedores
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_promocion_vigente
lucidbot:1207246:equipo:PRUEBA-BVA-ASESORES
lucidbot:1207246:campo:PRUEBA_BVA_bva_json
lucidbot:1207246:campo:PRUEBA_BVA_bva_respuesta
lucidbot:1207246:campo:PRUEBA_BVA_bva_accion
lucidbot:1207246:campo:PRUEBA_BVA_bva_hubo_avance
lucidbot:1207246:campo:PRUEBA_BVA_bva_pregunta
lucidbot:1207246:campo:PRUEBA_BVA_bva_adjunto_texto
lucidbot:1207246:campo:PRUEBA_BVA_bva_perfil_json
lucidbot:1207246:campo:PRUEBA_BVA_bva_ultimo_pedido_ctx
lucidbot:1207246:campo:PRUEBA_BVA_bva_categorias_ctx
lucidbot:1207246:campo:PRUEBA_BVA_bva_sede_por_confirmar
lucidbot:1207246:campo:PRUEBA_BVA_bva_sin_ofertas
lucidbot:1207246:campo:PRUEBA_BVA_decl_acepta_sustitutos
lucidbot:1207246:campo:PRUEBA_BVA_obs_categorias
lucidbot:1207246:campo:PRUEBA_BVA_pref_estilo
lucidbot:1207246:campo:PRUEBA_BVA_pref_formato_entrada
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_categorias
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_categorias_sensibles
lucidbot:1207246:campo-bot:PRUEBA_BVA_bot_promociones_por_categoria
lucidbot:1207246:carpeta:855269:ia:gpt-6-luna:bva:max-250-llamadas
```

## 3. Recursos nuevos (aplicados por Henry el 2026-11-21; nombres tal como los guarda el panel)

```
lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-RECEPCION
lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-PEDIDOS
lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-INFO
lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-POSTVENTA
lucidbot:1207246:funcion-ia:PRUEBA_BVA_CLASIFICAR
lucidbot:1207246:funcion-ia:PRUEBA_BVA_CONTINUAR
lucidbot:1207246:funcion-ia:PRUEBA_BVA_PEDIDO_LISTO
lucidbot:1207246:funcion-ia:PRUEBA_BVA_PASAR_ASESOR
lucidbot:1207246:funcion-ia:PRUEBA_BVA_RESPONDER
lucidbot:1207246:archivo-ia:PRUEBA-BVA-BASE-CONOCIMIENTO
lucidbot:1207246:campo:PRUEBA_BVA_bva_funcion_ok
lucidbot:1207246:campo:PRUEBA_BVA_bva_respuesta_libre
lucidbot:1207246:campo:PRUEBA_BVA_bva_tipo_cliente_dicho
lucidbot:1207246:campo:PRUEBA_BVA_bva_sede_mencionada
lucidbot:1207246:campo:PRUEBA_BVA_bva_tema
lucidbot:1207246:campo:PRUEBA_BVA_bva_etapa_pedido
lucidbot:1207246:campo:PRUEBA_BVA_bva_etapa_fecha
lucidbot:1207246:campo:PRUEBA_BVA_bva_in_sede
lucidbot:1207246:campo:PRUEBA_BVA_bva_in_sede_por_confirmar
lucidbot:1207246:campo:PRUEBA_BVA_bva_in_estilo
lucidbot:1207246:campo:PRUEBA_BVA_bva_acepta_sustitutos
lucidbot:1207246:etiqueta:PRUEBA_BVA_pedido_revisado
lucidbot:1207246:campo:PRUEBA_BVA_bva_respuesta_txt
lucidbot:1207246:campo:PRUEBA_BVA_bva_productos_txt
lucidbot:1207246:campo:PRUEBA_BVA_bva_adjunto_txt
```

22 entradas aplicadas **y 3 nuevas por declarar** (las tres últimas: `PRUEBA_BVA_bva_respuesta_txt`, `PRUEBA_BVA_bva_productos_txt` y `PRUEBA_BVA_bva_adjunto_txt`, tipo «Texto»; sustituyen en la cuenta de prueba a tres campos «Texto largo» que no sirven para funciones ni para «contiene», `diseno/campos-etiquetas-embudo.md` §0.8). **Henry las declara en `politica.json`** antes de crearlas; hasta entonces dan BLOQUEADO. Total: 25 entradas nuevas (109 en la política). **Nombres (2026-11-21)**: campos y etiquetas van con `PRUEBA_BVA_` y cada guion del nombre pasa a guion bajo, porque el panel los guarda así (`diseno/campos-etiquetas-embudo.md` §0.7); agentes y archivo conservan `PRUEBA-BVA-`. La línea corregida de `politica.json` (`intervencion-henry-2026-11-21-guiones.md`) la **aplicó Henry** el 2026-11-21 (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:51`): esas cadenas dan PERMITIDO. Historia: la corrección del 2026-11-21 tras la simulación quitó `bva_mensaje_entrada` (guardaba el mensaje crudo del cliente) y dejó 18; la segunda corrección (tras la primera evaluación independiente) añade `bva_in_sede`, `bva_in_sede_por_confirmar` y `bva_in_estilo` (campos de entrada: la función deja el dato y el flujo decide cuál vale, V2-M4 y V2-B6) y `bva_acepta_sustitutos` (dato del pedido que pasa a la ficha solo al confirmar, V2-B6). El tipo de recurso (`agente-ia`, `funcion-ia`, `archivo-ia`) es una propuesta de nombre: `politica.py` solo compara cadenas declaradas (L-90). Solo si CAP-02 lo exige: 12 campos `PRUEBA_BVA_bva_in_<dato>` más (`diseno/campos-etiquetas-embudo.md` §0.1). Una imagen sintética de QR para BVA-ETAPA-PAGO la adjunta Henry a mano; no es un recurso de la cuenta. El archivo `PRUEBA-BVA-BASE-CONOCIMIENTO` se sube en la variante que pida cada caso (A por defecto; B y C, `pruebas/base-conocimiento-sintetica.md`) sustituyendo el contenido del mismo recurso, no creando otro.

**No se crean**: agentes predeterminados, «Acciones de IA», servidores MCP, calendarios, Web Search; ninguna función de producción se toca.

## 4. Orden de construcción

| Paso | Qué | Proc. | Notas |
|---|---|---|---|
| 0 | **Hecho el 2026-11-21**: ampliación de la 0017 y las 22 entradas de §3 (PERMITIDO). **Hecho el 2026-11-21**: equipo observado (0 miembros) y CAP-08 observada (respuesta automática con IA apagada). **Falta**: cambiar la entrada de IA a `gpt-6-luna` (§2) | — | Antes de cada acción, `permitir … --recurso <cadena>` |
| 1 | Campos y etiquetas con el tipo exacto y el nombre de §2b y §3 (con guion bajo) | CAM-01, CAM-02 | Recargar para verlos (PROC:717); comprobar que el nombre guardado coincide con la cadena declarada; nunca borrar y recrear. Las cadenas con guion bajo ya están en `politica.json` (PERMITIDO) |
| 1b | Campos del bot con datos **sintéticos** (`bot_horario_chat` con la franja sintética, festivos, promociones con «vigente hasta AAAA-MM-DD»); los dos interruptores de decisión en «no», y en «si» solo durante los casos que lo declaran | CAM-01 | No se copian valores reales del bot |
| 2 | Archivo sintético `PRUEBA-BVA-BASE-CONOCIMIENTO` = `pruebas/base-conocimiento-sintetica.md` (variante A; B y C solo para los casos que las piden). Sin marcadores ni contactos | — | Observado en el panel; «Subir Archivo» lo pulsa una persona |
| 3 | Las cinco funciones con descripción, datos y flujo; mensaje vacío | IA-05 | Antes, los flujos de destino (paso 5) existen y están apagados |
| 4 | Los cuatro agentes: prompt, mensajes de ejemplo, modelo **GPT-6 Luna**, razonamiento y verbosidad «Baja» (`diseno/agentes.md` §0), herramientas **sin** `connect_user_to_human`; funciones y archivo conectados | IA-04, IA-06 | No marcar ninguno como predeterminado |
| 5 | Los 19 flujos en `PRUEBAS-BVA-2026-11`, con «Estado» y «Bandeja de Entrada» **apagados al crearlos** (nacen activados, L-91). BVA-RUTA lleva dentro los pasos 5 a 10 de BVA-CLASIFICAR, y BVA-AGENTE y BVA-CLASIFICAR no tienen pasos después de la acción del agente salvo sus salidas «Éxito» y «Fallo» (ruta de fallo) (`diseno/flujos.json` convenciones «funcion_ok», comprobado). Campos de destino de las funciones: solo «Texto» (`diseno/campos-etiquetas-embudo.md` §0.8) | FLU-01 | Ruta sin IA del clasificador incluida; `PRUEBA-BVA-PASO-ASESOR` y `PRUEBA-BVA-NOTA` sin «Notificar a Administradores» |
| 6 | Pruebas de capacidades (§5) **antes** de los casos | — | Si una falla, vuelta atrás de esa parte |
| 7 | Bloques de casos y escenarios (§6) | — | Henry como cliente y como asesor |
| 8 | En cada sesión: encender **«Estado»** del flujo que se envía a mano y de los flujos de función y de los que estos inicien (sin «Estado» un flujo enviado a mano no ejecuta ni su primer paso, comprobado el 2026-11-22, EJE-2026-11-22-11 a -13), y **«Bandeja de Entrada»** solo del que se envía, durante el envío; apagar todo al terminar y comprobar tras recargar | FLU-01 | L-94, L-132 |

## 5. Capacidades que hay que comprobar primero (en este orden)

| Id | Qué se comprueba | Caso | Estado hoy | Si falla, vuelta al esquema v1.3.1 |
|---|---|---|---|---|
| CAP-08 | Respuesta automática con IA apagada y qué agente es el predeterminado (solo observar) | CP-228 | **Observada el 2026-11-21: la respuesta automática con IA está apagada** (`evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json`); el panel dice que, encendida, respondería el agente predeterminado antes del flujo alternativo (aclara la contradicción 4, `conocimiento/lucidbot/procedimientos/lucidbot.md:1182`). Cerrada en lo observable; el efecto en una conversación no se ha visto | Si se encendiera: no se prueba nada hasta apagarla |
| CAP-01 | La acción «Generar texto - Agentes» deja elegir un agente concreto y devuelve su salida a un campo | CP-221 | **Comprobada en la cuenta el 2026-11-22** (`evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json`, EJE-2026-11-22-31, -32): invoca PRUEBA-BVA-AG-INFO; «Mensaje de Usuario» siempre `{{ai.queued.messages}}`; con función, la acción no sigue por «Éxito» ni «Fallo» | — |
| CAP-02 | Una función invocada por el agente escribe sus datos en campos y dispara su flujo; si un dato vacío sobrescribe | CP-222 | **Comprobada** con campos «Texto» (EJE-2026-11-22-31, -32); con «Texto largo», OpenAI rechaza la función (EJE-2026-11-22-30). **«Vacío no sobrescribe», por comprobar** | JSON + «Obtener datos de JSON» (IA-08) |
| CAP-03 | Orden entre el flujo de la función y el resto del flujo que invocó al agente | CP-223 | **Comprobada**: el flujo que invocó al agente no sigue; el control pasa al flujo de la función (EJE-2026-11-22-31) | — (diseño ya adaptado) |
| CAP-04 | Un agente con archivo responde solo con su contenido | CP-224 | **Comprobada en dos respuestas** (EJE-2026-11-22-31, -32), sin precios ni minutos; desvío de la regla 2 de AG-INFO (horario de chat dentro de horario sin pregunta), corregido en el prompt (CP-243) | Mensajes fijos y P-HORARIO de la v1.3.1 (en este paquete: `diseno/mensajes.md` §4 y `diseno/prompts-extractores.md`) |
| CAP-05 | Variables `{{campo}}` en el prompt del agente | CP-225 | Indicio en la cuenta (EJE-2026-11-22-31), sin comprobación directa | Contexto reducido (el «Mensaje de Usuario» no admite otro valor) |
| CAP-06 | Coste por turno (tokens y llamadas) y calidad con GPT-6 Luna, razonamiento y verbosidad «Baja»; «Ninguno» solo si el panel lo ofrece para este modelo. Es la única medida de coste: con GPT-6 Luna no hay estimación | CP-226 | Observado (`centro-ia.md:24`); coste sin estimar | Menos llamadas (clasificador por palabras) o el razonamiento más bajo que ofrezca el panel |
| CAP-07 | Memoria del agente entre conversaciones | CP-227 | Observado en video (IA-09) | Sin efecto: el estado vive en campos |
| CAP-09 | Una condición de flujo detecta secuencias largas de cifras (expresión regular o similar) para la limpieza de datos | CP-212 | Sin fuente | Solo las palabras y signos de la limpieza; la regla del agente para lo demás |
| H-20 | `{{assigned_admin_name}}` trae, en un flujo enviado a mano, el nombre de la persona asignada (y qué trae con asignación a un equipo o sin asignación) | CP-107 | Documentada (R1-11) y observada en video; no vista en la cuenta (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:110`) | M-TOMA-SIN-NOMBRE y presentación del asesor en su primer mensaje |
| C-2 | Comparar la fecha de un campo con la hora actual (24 h, 6 h, 23 h) | CP-05, CP-15, CP-61 | Por comprobar (`propuestas/2026-11-04-alternativa-sencilla-p2-p3.md:145`) | Condición nativa «Interactuado en las últimas 24h» solo tras las tres pruebas de `propuestas/2026-11-08-construccion-p2p3-carpeta.md:239-244` |
| C-3 | Guardar la fecha y hora actuales en un campo | CP-05 | Por comprobar (`propuestas/2026-11-04-alternativa-sencilla-p2-p3.md:146`) | Ídem |
| C-4 | Salida de la acción de IA a un campo propio | CP-08, CP-09 | Documentada (R2-60), no vista en la cuenta | Clasificador por palabras (`diseno/flujos.json`, BVA-CLASIFICAR paso 4) |
| IA-08 | «Obtener datos de JSON» y «tiene algún valor» antes de establecer (vacío no sobrescribe), para la vuelta atrás y P-PERFIL | CP-57, CP-90 | Observada en video (PROC:434-445) | Agente en modo texto |
| H-08 | La respuesta de un botón llega como texto al flujo de respaldo | CP-58, CP-67, CP-75 | Por comprobar (FLU-03, PROC:243-256) | Responder «1» o «2» (ya en los mensajes) |
| H-17 | «Transferir conversación a bot» y «Quitar Tarea» desde un flujo enviado a mano | CP-53 (parte observable) | HUM-01 documentada; HUM-04 observada (PROC:537-548, :570-578) | El asesor usa el icono del robot (HUM-02) |
| H-18 | Condición «conversación asignada» (a una persona y no a un equipo), base de la salvaguarda 3b | CP-66 (a) | Observada solo en audio (HUM-05, PROC:580-593) | Solo el procedimiento BVA-TOMAR (decisión 11 tomada; el residuo de D-11 sigue abierto) |
| HUM-03 | Asignar a un equipo desde un flujo | CP-28 | Documentada solo en el artículo (PROC:560-568, salvedad :564) | Etiqueta `sede-<nombre>` y filtro de bandeja |
| IA-07 | Voz a texto y análisis de imagen con el proveedor de la cuenta | CP-33, CP-34 | Documentada; multimodal por comprobar (PROC:418-432) | M-AUDIO-NO / M-ADJUNTO-NO-LEGIBLE |
| H-19 | Si `{{chat_history_details}}` trae audios y fotos para P-RESUMEN | CP-56 | Por comprobar | La nota usa los campos `bva_adjunto_texto` y del pedido |
| C-12 | Que un mensaje del cliente en modo humano ejecute algún flujo | CP-02, CP-65 | Por comprobar. **Antecedente en contra**: en la sonda, con el bot apagado para el contacto, el mensaje entrante no ejecutó ningún flujo (`propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md:244`) | [R] y `bva-entro-modo-humano` no se escriben en modo humano; I-16 se mide con la fecha del último mensaje del cliente de los reportes |

Una capacidad que falla no tumba el diseño: vuelve a la v1.3.1 **solo la parte afectada** (por ejemplo, si CAP-04 falla, AG-INFO se apaga y vacantes, proveedores y horarios vuelven a sus mensajes fijos, que siguen en `diseno/mensajes.md` §4).

## 6. Bloques

| Bloque | Contenido | Casos y escenarios | Requiere |
|---|---|---|---|
| 0 · Capacidades del Centro de IA | §5, filas CAP | CP-221 a CP-228 | Ampliación de la 0017 |
| 1 · Capacidades sin IA | Lectura del último mensaje al enviar a mano (§10); C-2, C-3; quitar etiqueta; tipo de mensaje | CP-05 (fechas fijadas a mano), CP-96 | S1 |
| 2 · Agentes | AG-RECEPCION, AG-PEDIDOS, AG-INFO, AG-POSTVENTA con sus funciones; C-4, IA-07, IA-08, H-19 | CP-08, CP-09, CP-10, CP-32, CP-33, CP-34, CP-57, CP-60, CP-64, CP-70, CP-71, CP-73, CP-90, CP-91, CP-99, CP-101, CP-102, CP-103, CP-201, CP-203 a CP-208, CP-211 a CP-214, CP-229 a CP-241; E2E-34, E2E-38, E2E-39 | S2 y decisión de IA |
| 3 · Fuera de horario (franja sintética) | Aviso, supresión de 6 h, pendiente, nota, AG-PEDIDOS en modo fuera, AG-INFO para vacantes y proveedores | CP-03, CP-04, CP-14, CP-15, CP-16, CP-63, CP-94; E2E-07 (parcial), E2E-08, E2E-09, E2E-10, E2E-40 | S1 + S2; CAP-04 para E2E-40 |
| 4 · Traspaso, toma y vuelta | Un aviso, nota, equipo vacío, transferencia, silencio en modo humano, 3b (H-18), BVA-TOMAR con M-TOMA (H-20), BVA-CERRAR (H-17), mayorista al CEDI | CP-02, CP-28, CP-29, CP-31, CP-53 (parte observable), CP-54, CP-62, CP-66, CP-68, CP-95, CP-105, CP-106, CP-107; E2E-07 (turno de la asesora), E2E-11, E2E-12, E2E-18, E2E-26, E2E-35 | S1; equipo creado |
| 5 · Etapas del pedido | BVA-ETAPA-* lanzadas por Henry como asesor | CP-209, CP-210; E2E-36, E2E-37 | Imagen de QR sintética |
| 6 · Bienvenida, cierre y preguntas fijas | Bienvenida única, «con gusto» una vez, lo de siempre (H-08), M-GUARDAR-LISTA y M-PERMISO-OFERTAS con sus condiciones, trato | CP-05 a CP-07, CP-44, CP-58, CP-59, CP-61, CP-67, CP-69, CP-72, CP-75, CP-76, CP-87, CP-100, CP-104; E2E-02, E2E-22, E2E-29 | S1; Henry como asesor |
| 7 · Escenarios de varios turnos con IA | Los escenarios con agentes que no están en otro bloque | E2E-01, E2E-03 a E2E-06, E2E-13, E2E-15 a E2E-17, E2E-19 a E2E-21, E2E-23 a E2E-25, E2E-27, E2E-28, E2E-30 a E2E-33 | S2 |
| 8 · Embudo (opcional) | Tarjeta en el tablero de prueba | CP-41 | S3 |

Registro por caso: hora (Bogotá), mensaje sintético, flujo enviado, «Flujos/Pasos Ejecutados», «Ver acciones ejecutadas», registro de errores, mensajes del bot y estado final (PRU-06); qué demuestra (texto, ruta o ejecución, L-85) y si el envío fue entregado o no (L-77).

## 7. Lo que no se puede probar aquí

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
| Agente predeterminado y respuesta automática con IA de producción | Recursos de producción | Solo se observan (CAP-08) |
| Servicio externo de domicilios, hoja de Google «Clientes», cualquier MCP | Producción o fuera del BVA | No se usan |

## 8. Reversión

Se apagan «Estado» y «Bandeja de Entrada» de los flujos `PRUEBA-BVA-*` (no hay «Despublicar», `propuestas/2026-11-08-construccion-p2p3-carpeta.md:7`); los agentes, funciones y archivo `PRUEBA-*` se dejan sin conectar; campos, etiquetas, campos del bot, equipo y tablero se dejan de usar. Nada se borra sin decisión de Henry (borrar puede romper referencias, como con los campos). Se quitan las entradas de `recursos_sandbox`; el contacto de prueba vuelve a su estado previo. La carpeta `PRUEBAS-BVA-2026-11` se conserva para la salida a producción o se archiva, según decida Henry. La evaluación independiente revisa las ejecuciones registradas, no los documentos.

## 9. Reglas de cada sesión (sin excepciones)

1. **Zona prohibida para agentes**: toda la sección Ajustes, perfil y Whitelabel; URL comprobada antes de cada captura, zoom, `find` o `read_page`; nada de volcados de texto ni objetos globales (`informes/2026-11-01-incidente-key-panel.md:235-252`). Lo que haga falta de Ajustes (crear el equipo, el horario laboral de prueba si se usa, ver el retraso de respuesta) lo hace Henry.
2. **Bandeja**: al contacto de prueba se llega por búsqueda o URL directa; **nunca** por clic en la lista ni en el panel derecho por referencia; si se abre otra conversación, se para, se anota la hora y se avisa a Henry en el mismo turno; la restauración la decide Henry. **Aprobadas por Henry el 2026-11-21** e incorporadas a §7.3 del informe del incidente, puntos 7 y 8 (`informes/2026-11-01-incidente-key-panel.md:253-254`; `informes/2026-11-15-incidencia-conversacion-ajena.md:35-38`).
3. **Contacto**: solo el número de prueba de Henry (no se escribe en ningún archivo). Bot apagado solo para esa conversación y comprobado tras recargar, antes de que Henry escriba (antecedente: sonda del 2026-11-08, `propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md:242-245`). Tras cada BVA-CERRAR: recargar, comprobar modo bot y asignación vacía y **volver a apagar el bot para el contacto** antes de que Henry escriba (N-05).
4. **Antes de cada acción**: `permitir … --recurso <cadena>`; URL con `acc=1207246` y `folder=855269` (`PRUEBAS-BVA-2026-11`) para flujos; si falla, no se hace.
5. **Disparadores**: antes de la sesión se comprueba, solo leyendo, que las 12 reglas siguen inactivas.
6. **Parada**: cualquier mensaje de un flujo de producción, asignación a un asesor real, efecto en otro contacto, URL fuera de alcance, un disparador o secuencia que se active, un agente de producción que conteste, o un valor con aspecto de secreto en pantalla → se para, se restaura y se informa.
7. **Restauración** al final de cada bloque: solo lo que cambió la prueba.
8. **Horario de las pruebas con mensajes entrantes** (2026-11-22): **fuera del horario de atención por chat** — lunes a sábado después de las 16:30, domingos y festivos después de las 12:30, y antes de las 06:00 — o avisando antes al equipo. Dentro de horario, con el bot apagado para el contacto, la conversación la ven y la responden asesores reales (pasó el domingo 2026-11-22 a las 09:28, `evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json`, EJE-2026-11-22-33). Si un asesor real interviene: parada (regla 6).

## 10. Cómo entra un mensaje (límite del método)

Los flujos de prueba **no se conectan** a la entrada. Cada turno: Henry escribe desde su número de prueba (bot apagado para él, fuera del horario de chat, regla 8 de §9) → se envía `PRUEBA-BVA-ENTRADA` con «Enviar flujo» y su «Estado» encendido → el flujo lee el último mensaje. **Comprobado el 2026-11-22** para la acción del agente: con un flujo enviado a mano, `{{ai.queued.messages}}` trajo el último mensaje del cliente (EJE-2026-11-22-31). Que el flujo enviado a mano procese el último mensaje como recién llegado está documentado en video y **por comprobar** (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:43`); es lo primero del bloque 1. Los flujos de etapa (bloque 5) y BVA-TOMAR y BVA-CERRAR (bloque 4) los envía Henry como asesor, igual que en producción.

## 11. Lo que necesita de Henry

1. ~~Sustituir la entrada de la carpeta y declarar S1 y S2~~: **aplicado el 2026-11-20** (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:36-39`).
2. ~~Ampliar la 0017 para agentes, funciones y archivo del Centro de IA (§1) y declarar las 22 entradas de §3~~ y ~~aplicar los nombres con guion bajo~~: **aplicado el 2026-11-21** (0017:41-51; 106 entradas, PERMITIDO). **Pendiente**: declarar las 3 entradas nuevas de campos «Texto» de §3 (`…:campo:PRUEBA_BVA_bva_respuesta_txt`, `…_bva_productos_txt`, `…_bva_adjunto_txt`); cambiar la entrada de IA a `lucidbot:1207246:carpeta:855269:ia:gpt-6-luna:bva:max-250-llamadas` (hasta entonces vale la 0017); comprobar con el primer agente y con el archivo si el panel también cambia sus guiones (H-28).
3. ~~Confirmar el equipo `PRUEBA-BVA-ASESORES`~~: **observado el 2026-11-21, 0 miembros**. Si quiere, declarar S3 (tablero).
4. Presupuesto de IA: **decisión tomada por Henry el 2026-11-21**: GPT-6 Luna, máximo 250 llamadas. La estimación de la v1.3.1 (≈ 1,2 USD, desfavorable ≈ 2,5, calculada con el precio de `gpt-5.4-mini` leído el 2026-11-08) **deja de valer**, y el precio de GPT-6 Luna no está en el repositorio: el coste queda **sin estimar** (riesgo abierto, `propuesta.md` §5.1). Lo mide CAP-06 por turno en el bloque 0; parada a las 250 llamadas o si un caso se repite más de 2 veces; Henry revisa el consumo en OpenAI tras cada bloque y pone la alerta de consumo.
5. ~~Aprobar las medidas de la incidencia de la conversación ajena~~: **aprobadas el 2026-11-21** (§9, regla 2).
6. Escribir los mensajes sintéticos desde el número de prueba de Henry (también un audio y una foto inventados) y actuar como asesor en los bloques 4, 5 y 6.
7. Decidir sobre C-13 (ventana del flujo maestro o aceptar por escrito que queda sin probar, y entonces no se publica).
8. Subir la variante del archivo sintético que pida cada caso (A, B o C).
