# Intervención de Henry para construir el BVA en `PRUEBAS-BVA-2026-11` (2026-11-20)

> **Estado al cierre del 2026-11-20: aplicada.** Henry pegó la opción A en `politica.json` (84 entradas, comprobadas una a una con `politica.permitir`: todas PERMITIDO); la ampliación de la decisión 0017 quedó registrada por Claude a petición suya; Henry creó el equipo `PRUEBA-BVA-ASESORES` y confirmó en el chat que no tiene miembros, notificaciones ni asignación automática. El texto de abajo se conserva como registro de lo que se pidió.

> Preparado por Claude Code a petición de Henry. **Nada de esto está aplicado**: `politica.json` y las decisiones las edita una persona. Fuente de la lista: `plan-pruebas-sandbox.md` §2 (fases S1 y S2). Las líneas de abajo se generaron por script desde ese plan y se comprobaron con `politica.permitir` sobre una copia en memoria: las 84 entradas dan PERMITIDO, y la cuenta entera, la entrada `crear-carpeta`, un campo sin declarar, `envio_mensaje`, `escritura_externa` y `publicacion` siguen BLOQUEADO.

## 0. Corregir primero: la clave está mal escrita

Hoy `clientes/mi-futuro/politica.json`, línea 5, dice `"ecursos_sandbox"` (falta la «r» inicial). Con esa clave la política no ve **ningún** recurso de prueba: `permitir` da BLOQUEADO también para la carpeta 20150 y para la 855269. Cualquiera de las líneas de §1 lo corrige, porque sustituyen la línea 5 entera.

## 1. `clientes/mi-futuro/politica.json`, línea 5

Sustituye la línea 5 completa por **una** de estas dos. Las dos conservan las carpetas 20150 y 855269.

### Opción A (recomendada) · fases S1 y S2: todo lo que el bot necesita, IA incluida (84 entradas)

```json
  "recursos_sandbox": ["lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11", "lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11", "lucidbot:1207246:campo:PRUEBA-BVA-actividad_24h", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultima_actividad", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_msg_cliente", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_aviso", "lucidbot:1207246:campo:PRUEBA-BVA-bva_aviso_toca", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion_anterior", "lucidbot:1207246:campo:PRUEBA-BVA-bva_tiene_pedido_anterior", "lucidbot:1207246:campo:PRUEBA-BVA-bva_estado_conv", "lucidbot:1207246:campo:PRUEBA-BVA-bva_modo", "lucidbot:1207246:campo:PRUEBA-BVA-bva_motivo_paso", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intentos_sin_avance", "lucidbot:1207246:campo:PRUEBA-BVA-bva_ya_dijo_de_nada", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_hecha", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_pendiente", "lucidbot:1207246:campo:PRUEBA-BVA-bva_hubo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-bva_productos", "lucidbot:1207246:campo:PRUEBA-BVA-bva_productos_ultimo", "lucidbot:1207246:campo:PRUEBA-BVA-bva_modalidad", "lucidbot:1207246:campo:PRUEBA-BVA-bva_barrio", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sede", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pago", "lucidbot:1207246:campo:PRUEBA-BVA-bva_cuando", "lucidbot:1207246:campo:PRUEBA-BVA-bva_falta", "lucidbot:1207246:campo:PRUEBA-BVA-bva_resumen_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-bva_origen", "lucidbot:1207246:campo:PRUEBA-BVA-bva_entrega_texto", "lucidbot:1207246:campo:PRUEBA-BVA-decl_sede_preferida", "lucidbot:1207246:campo:PRUEBA-BVA-decl_modalidad", "lucidbot:1207246:campo:PRUEBA-BVA-decl_zona", "lucidbot:1207246:campo:PRUEBA-BVA-decl_pago_habitual", "lucidbot:1207246:campo:PRUEBA-BVA-decl_tipo_cliente", "lucidbot:1207246:campo:PRUEBA-BVA-obs_pedidos_solicitados", "lucidbot:1207246:campo:PRUEBA-BVA-obs_fecha_ultimo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-obs_ultimo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_guardar_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_ofertas", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_fecha", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_origen", "lucidbot:1207246:campo:PRUEBA-BVA-pref_trato", "lucidbot:1207246:campo:PRUEBA-BVA-pref_contacto", "lucidbot:1207246:campo:PRUEBA-BVA-bva_dia_semana", "lucidbot:1207246:campo:PRUEBA-BVA-bva_fecha_hoy", "lucidbot:1207246:campo:PRUEBA-BVA-bva_es_festivo", "lucidbot:1207246:etiqueta:PRUEBA-BVA-atendido", "lucidbot:1207246:etiqueta:PRUEBA-BVA-entro-modo-humano", "lucidbot:1207246:etiqueta:PRUEBA-BVA-pendiente-apertura", "lucidbot:1207246:etiqueta:PRUEBA-BVA-pedido-solicitado", "lucidbot:1207246:etiqueta:PRUEBA-BVA-cliente-negocio", "lucidbot:1207246:etiqueta:PRUEBA-BVA-queja", "lucidbot:1207246:etiqueta:PRUEBA-BVA-revisar-mensaje", "lucidbot:1207246:etiqueta:PRUEBA-BVA-no-contactar", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_sedes_lista", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horarios_sedes", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horario_chat", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_festivos", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_usted", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_tu", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_lo_de_siempre_activo", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_permiso_ofertas_activo", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_contacto_proveedores", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_promocion_vigente", "lucidbot:1207246:equipo:PRUEBA-BVA-ASESORES", "lucidbot:1207246:campo:PRUEBA-BVA-bva_json", "lucidbot:1207246:campo:PRUEBA-BVA-bva_respuesta", "lucidbot:1207246:campo:PRUEBA-BVA-bva_accion", "lucidbot:1207246:campo:PRUEBA-BVA-bva_hubo_avance", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta", "lucidbot:1207246:campo:PRUEBA-BVA-bva_adjunto_texto", "lucidbot:1207246:campo:PRUEBA-BVA-bva_perfil_json", "lucidbot:1207246:campo:PRUEBA-BVA-bva_ultimo_pedido_ctx", "lucidbot:1207246:campo:PRUEBA-BVA-bva_categorias_ctx", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sede_por_confirmar", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sin_ofertas", "lucidbot:1207246:campo:PRUEBA-BVA-decl_acepta_sustitutos", "lucidbot:1207246:campo:PRUEBA-BVA-obs_categorias", "lucidbot:1207246:campo:PRUEBA-BVA-pref_estilo", "lucidbot:1207246:campo:PRUEBA-BVA-pref_formato_entrada", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_categorias", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_categorias_sensibles", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_promociones_por_categoria", "lucidbot:1207246:carpeta:855269:ia:gpt-5.4-mini:bva:max-250-llamadas"],
```

### Opción B · solo fase S1, sin IA (65 entradas)

Permite construir y probar los bloques 1, 3, 4 y 5 (entrada, horario, traspaso, cierre). Los bloques 2 y 6 (clasificador y agente) esperan a la opción A.

```json
  "recursos_sandbox": ["lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11", "lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11", "lucidbot:1207246:campo:PRUEBA-BVA-actividad_24h", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultima_actividad", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_msg_cliente", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_aviso", "lucidbot:1207246:campo:PRUEBA-BVA-bva_aviso_toca", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion_anterior", "lucidbot:1207246:campo:PRUEBA-BVA-bva_tiene_pedido_anterior", "lucidbot:1207246:campo:PRUEBA-BVA-bva_estado_conv", "lucidbot:1207246:campo:PRUEBA-BVA-bva_modo", "lucidbot:1207246:campo:PRUEBA-BVA-bva_motivo_paso", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intentos_sin_avance", "lucidbot:1207246:campo:PRUEBA-BVA-bva_ya_dijo_de_nada", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_hecha", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_pendiente", "lucidbot:1207246:campo:PRUEBA-BVA-bva_hubo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-bva_productos", "lucidbot:1207246:campo:PRUEBA-BVA-bva_productos_ultimo", "lucidbot:1207246:campo:PRUEBA-BVA-bva_modalidad", "lucidbot:1207246:campo:PRUEBA-BVA-bva_barrio", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sede", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pago", "lucidbot:1207246:campo:PRUEBA-BVA-bva_cuando", "lucidbot:1207246:campo:PRUEBA-BVA-bva_falta", "lucidbot:1207246:campo:PRUEBA-BVA-bva_resumen_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-bva_origen", "lucidbot:1207246:campo:PRUEBA-BVA-bva_entrega_texto", "lucidbot:1207246:campo:PRUEBA-BVA-decl_sede_preferida", "lucidbot:1207246:campo:PRUEBA-BVA-decl_modalidad", "lucidbot:1207246:campo:PRUEBA-BVA-decl_zona", "lucidbot:1207246:campo:PRUEBA-BVA-decl_pago_habitual", "lucidbot:1207246:campo:PRUEBA-BVA-decl_tipo_cliente", "lucidbot:1207246:campo:PRUEBA-BVA-obs_pedidos_solicitados", "lucidbot:1207246:campo:PRUEBA-BVA-obs_fecha_ultimo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-obs_ultimo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_guardar_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_ofertas", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_fecha", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_origen", "lucidbot:1207246:campo:PRUEBA-BVA-pref_trato", "lucidbot:1207246:campo:PRUEBA-BVA-pref_contacto", "lucidbot:1207246:campo:PRUEBA-BVA-bva_dia_semana", "lucidbot:1207246:campo:PRUEBA-BVA-bva_fecha_hoy", "lucidbot:1207246:campo:PRUEBA-BVA-bva_es_festivo", "lucidbot:1207246:etiqueta:PRUEBA-BVA-atendido", "lucidbot:1207246:etiqueta:PRUEBA-BVA-entro-modo-humano", "lucidbot:1207246:etiqueta:PRUEBA-BVA-pendiente-apertura", "lucidbot:1207246:etiqueta:PRUEBA-BVA-pedido-solicitado", "lucidbot:1207246:etiqueta:PRUEBA-BVA-cliente-negocio", "lucidbot:1207246:etiqueta:PRUEBA-BVA-queja", "lucidbot:1207246:etiqueta:PRUEBA-BVA-revisar-mensaje", "lucidbot:1207246:etiqueta:PRUEBA-BVA-no-contactar", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_sedes_lista", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horarios_sedes", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horario_chat", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_festivos", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_usted", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_tu", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_lo_de_siempre_activo", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_permiso_ofertas_activo", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_contacto_proveedores", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_promocion_vigente", "lucidbot:1207246:equipo:PRUEBA-BVA-ASESORES"],
```

Qué contiene cada fase:

| | Carpetas | Campos | Campos del bot | Etiquetas | Equipo | Registro de IA |
|---|---|---|---|---|---|---|
| S1 | 2 | 44 | 10 | 8 | 1 | 0 |
| S2 (añade) | 0 | 15 | 3 | 0 | 0 | 1 |

La entrada `…:ia:gpt-5.4-mini:bva:max-250-llamadas` solo **registra** la autorización de IA: la política no limita llamadas ni gasto. El tope lo aplica el procedimiento (`plan-pruebas-sandbox.md` §4).

## 2. Decisión registrada

Añade al final de `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md` (o di «regístrala tú»):

```markdown
## Ampliación (2026-11-20, Henry): recursos del BVA
Creada la carpeta `PRUEBAS-BVA-2026-11` (id observado 855269), su entrada pasa a `lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11`. Se autorizan, solo para construir y probar el bot nuevo de ventas y atención (BVA) en esa carpeta, los recursos de la cuenta con prefijo `PRUEBA-BVA-` listados en `clientes/mi-futuro/propuestas/2026-11-17-bot-ventas-atencion/plan-pruebas-sandbox.md` §2, fases S1 y S2, declarados uno a uno en `recursos_sandbox`: campos personalizados, campos del bot, etiquetas y el equipo `PRUEBA-BVA-ASESORES`, sin miembros ni notificaciones, que crea Henry. Son recursos compartidos de la cuenta aunque lleven prefijo. Se autoriza la acción de IA con «GPT-5.4 mini» en los flujos de la carpeta, sin la herramienta `connect_user_to_human` ni el agente de producción, con un máximo de 250 llamadas; el gasto es estimado (unos 1,2 USD; 2,5 USD en el caso desfavorable, `propuesta.md` §9 fila 7) porque LucidBot no limita los tokens de entrada, y la política solo registra esta autorización. Los interruptores `bot_lo_de_siempre_activo` y `bot_permiso_ofertas_activo` quedan en «no» salvo en los bloques de prueba que Henry autorice. Siguen excluidos: los recursos de producción, cualquier conexión a entradas, palabras clave, disparadores, secuencias o canales, los mensajes a contactos distintos del de prueba, Ajustes, y todo lo que exige nivel 3. Reversión: se quitan estas entradas; los recursos se dejan de usar y no se borran sin una decisión de Henry.
```

Si eliges la opción B, quita de ese texto la frase de la IA y cambia «fases S1 y S2» por «fase S1».

## 3. En Ajustes (solo Henry)

Crea el equipo `PRUEBA-BVA-ASESORES` **sin miembros ni notificaciones**. Si el panel exige al menos un miembro o activa avisos, no lo crees y dímelo.

## 4. Antes de las pruebas con IA (solo si aplicaste la opción A)

Revisa la alerta o el límite de consumo del proyecto en tu cuenta de OpenAI: es el único tope real de gasto. Claude no abre ni muestra esa clave.

## 5. Comprobación

```bash
python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox --recurso "lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11"
python herramientas/validar_config.py
```

La primera debe dar PERMITIDO. Al decir «aplicado», Claude comprueba las 84 entradas una por una antes de crear nada.

## 6. Respaldo y restauración

Antes de editar, guarda una copia de `politica.json` con fecha y hora. Para volver atrás, restaura la copia y compárala con `git diff --no-index`.
