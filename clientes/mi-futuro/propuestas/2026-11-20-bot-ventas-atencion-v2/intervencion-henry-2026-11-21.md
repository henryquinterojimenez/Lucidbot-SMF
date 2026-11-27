# Intervención de Henry para los recursos del BVA v2.0 en el Centro de IA (2026-11-21)

> Preparado por Claude Code. **Nada de esto está aplicado**: `politica.json` solo lo edita una persona. Fuente de la lista: `plan-pruebas-sandbox.md` §3 de esta carpeta. La línea se generó por script desde ese plan y se comprobó con `politica.permitir` sobre una copia en memoria: las 106 entradas dan PERMITIDO; la cuenta entera, un agente sin declarar (el predeterminado), `envio_mensaje`, `escritura_externa`, `publicacion` y `campana` siguen BLOQUEADO. Hoy las 22 entradas nuevas dan BLOQUEADO.

## 1. `clientes/mi-futuro/politica.json`, línea 5

Sustituye la línea 5 completa por esta (84 entradas actuales + 22 nuevas = 106):

```json
  "recursos_sandbox": ["lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11", "lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11", "lucidbot:1207246:campo:PRUEBA-BVA-actividad_24h", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultima_actividad", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_msg_cliente", "lucidbot:1207246:campo:PRUEBA-BVA-fecha_ultimo_aviso", "lucidbot:1207246:campo:PRUEBA-BVA-bva_aviso_toca", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intencion_anterior", "lucidbot:1207246:campo:PRUEBA-BVA-bva_tiene_pedido_anterior", "lucidbot:1207246:campo:PRUEBA-BVA-bva_estado_conv", "lucidbot:1207246:campo:PRUEBA-BVA-bva_modo", "lucidbot:1207246:campo:PRUEBA-BVA-bva_motivo_paso", "lucidbot:1207246:campo:PRUEBA-BVA-bva_intentos_sin_avance", "lucidbot:1207246:campo:PRUEBA-BVA-bva_ya_dijo_de_nada", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_hecha", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta_pendiente", "lucidbot:1207246:campo:PRUEBA-BVA-bva_hubo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-bva_productos", "lucidbot:1207246:campo:PRUEBA-BVA-bva_productos_ultimo", "lucidbot:1207246:campo:PRUEBA-BVA-bva_modalidad", "lucidbot:1207246:campo:PRUEBA-BVA-bva_barrio", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sede", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pago", "lucidbot:1207246:campo:PRUEBA-BVA-bva_cuando", "lucidbot:1207246:campo:PRUEBA-BVA-bva_falta", "lucidbot:1207246:campo:PRUEBA-BVA-bva_resumen_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-bva_origen", "lucidbot:1207246:campo:PRUEBA-BVA-bva_entrega_texto", "lucidbot:1207246:campo:PRUEBA-BVA-decl_sede_preferida", "lucidbot:1207246:campo:PRUEBA-BVA-decl_modalidad", "lucidbot:1207246:campo:PRUEBA-BVA-decl_zona", "lucidbot:1207246:campo:PRUEBA-BVA-decl_pago_habitual", "lucidbot:1207246:campo:PRUEBA-BVA-decl_tipo_cliente", "lucidbot:1207246:campo:PRUEBA-BVA-obs_pedidos_solicitados", "lucidbot:1207246:campo:PRUEBA-BVA-obs_fecha_ultimo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-obs_ultimo_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_guardar_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_ofertas", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_fecha", "lucidbot:1207246:campo:PRUEBA-BVA-permiso_origen", "lucidbot:1207246:campo:PRUEBA-BVA-pref_trato", "lucidbot:1207246:campo:PRUEBA-BVA-pref_contacto", "lucidbot:1207246:campo:PRUEBA-BVA-bva_dia_semana", "lucidbot:1207246:campo:PRUEBA-BVA-bva_fecha_hoy", "lucidbot:1207246:campo:PRUEBA-BVA-bva_es_festivo", "lucidbot:1207246:etiqueta:PRUEBA-BVA-atendido", "lucidbot:1207246:etiqueta:PRUEBA-BVA-entro-modo-humano", "lucidbot:1207246:etiqueta:PRUEBA-BVA-pendiente-apertura", "lucidbot:1207246:etiqueta:PRUEBA-BVA-pedido-solicitado", "lucidbot:1207246:etiqueta:PRUEBA-BVA-cliente-negocio", "lucidbot:1207246:etiqueta:PRUEBA-BVA-queja", "lucidbot:1207246:etiqueta:PRUEBA-BVA-revisar-mensaje", "lucidbot:1207246:etiqueta:PRUEBA-BVA-no-contactar", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_sedes_lista", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horarios_sedes", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_horario_chat", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_festivos", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_usted", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_texto_vacantes_tu", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_lo_de_siempre_activo", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_permiso_ofertas_activo", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_contacto_proveedores", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_promocion_vigente", "lucidbot:1207246:equipo:PRUEBA-BVA-ASESORES", "lucidbot:1207246:campo:PRUEBA-BVA-bva_json", "lucidbot:1207246:campo:PRUEBA-BVA-bva_respuesta", "lucidbot:1207246:campo:PRUEBA-BVA-bva_accion", "lucidbot:1207246:campo:PRUEBA-BVA-bva_hubo_avance", "lucidbot:1207246:campo:PRUEBA-BVA-bva_pregunta", "lucidbot:1207246:campo:PRUEBA-BVA-bva_adjunto_texto", "lucidbot:1207246:campo:PRUEBA-BVA-bva_perfil_json", "lucidbot:1207246:campo:PRUEBA-BVA-bva_ultimo_pedido_ctx", "lucidbot:1207246:campo:PRUEBA-BVA-bva_categorias_ctx", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sede_por_confirmar", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sin_ofertas", "lucidbot:1207246:campo:PRUEBA-BVA-decl_acepta_sustitutos", "lucidbot:1207246:campo:PRUEBA-BVA-obs_categorias", "lucidbot:1207246:campo:PRUEBA-BVA-pref_estilo", "lucidbot:1207246:campo:PRUEBA-BVA-pref_formato_entrada", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_categorias", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_categorias_sensibles", "lucidbot:1207246:campo-bot:PRUEBA-BVA-bot_promociones_por_categoria", "lucidbot:1207246:carpeta:855269:ia:gpt-5.4-mini:bva:max-250-llamadas", "lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-RECEPCION", "lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-PEDIDOS", "lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-INFO", "lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-POSTVENTA", "lucidbot:1207246:funcion-ia:PRUEBA_BVA_CLASIFICAR", "lucidbot:1207246:funcion-ia:PRUEBA_BVA_CONTINUAR", "lucidbot:1207246:funcion-ia:PRUEBA_BVA_PEDIDO_LISTO", "lucidbot:1207246:funcion-ia:PRUEBA_BVA_PASAR_ASESOR", "lucidbot:1207246:funcion-ia:PRUEBA_BVA_RESPONDER", "lucidbot:1207246:archivo-ia:PRUEBA-BVA-BASE-CONOCIMIENTO", "lucidbot:1207246:campo:PRUEBA-BVA-bva_funcion_ok", "lucidbot:1207246:campo:PRUEBA-BVA-bva_respuesta_libre", "lucidbot:1207246:campo:PRUEBA-BVA-bva_tipo_cliente_dicho", "lucidbot:1207246:campo:PRUEBA-BVA-bva_sede_mencionada", "lucidbot:1207246:campo:PRUEBA-BVA-bva_tema", "lucidbot:1207246:campo:PRUEBA-BVA-bva_etapa_pedido", "lucidbot:1207246:campo:PRUEBA-BVA-bva_etapa_fecha", "lucidbot:1207246:campo:PRUEBA-BVA-bva_in_sede", "lucidbot:1207246:campo:PRUEBA-BVA-bva_in_sede_por_confirmar", "lucidbot:1207246:campo:PRUEBA-BVA-bva_in_estilo", "lucidbot:1207246:campo:PRUEBA-BVA-bva_acepta_sustitutos", "lucidbot:1207246:etiqueta:PRUEBA-BVA-pedido-revisado"],
```

Las 22 entradas nuevas (4 de tipo agente-ia, 1 de tipo archivo-ia, 11 de tipo campo, 1 de tipo etiqueta, 5 de tipo funcion-ia):

- `lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-RECEPCION`
- `lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-PEDIDOS`
- `lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-INFO`
- `lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-POSTVENTA`
- `lucidbot:1207246:funcion-ia:PRUEBA_BVA_CLASIFICAR`
- `lucidbot:1207246:funcion-ia:PRUEBA_BVA_CONTINUAR`
- `lucidbot:1207246:funcion-ia:PRUEBA_BVA_PEDIDO_LISTO`
- `lucidbot:1207246:funcion-ia:PRUEBA_BVA_PASAR_ASESOR`
- `lucidbot:1207246:funcion-ia:PRUEBA_BVA_RESPONDER`
- `lucidbot:1207246:archivo-ia:PRUEBA-BVA-BASE-CONOCIMIENTO`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_funcion_ok`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_respuesta_libre`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_tipo_cliente_dicho`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_sede_mencionada`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_tema`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_etapa_pedido`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_etapa_fecha`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_in_sede`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_in_sede_por_confirmar`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_in_estilo`
- `lucidbot:1207246:campo:PRUEBA-BVA-bva_acepta_sustitutos`
- `lucidbot:1207246:etiqueta:PRUEBA-BVA-pedido-revisado`

Los agentes, las funciones y el archivo del Centro de IA son recursos de toda la cuenta, igual que campos y etiquetas: llevan prefijo de prueba (`PRUEBA-BVA-` o, en las funciones, `PRUEBA_BVA_`, porque su nombre no admite guiones) y se declaran uno a uno.

## 2. Decisión registrada

Añade al final de `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md` (o di «regístrala tú»):

```markdown
## Ampliación (2026-11-21, Henry): Centro de IA para el BVA v2.0
Se autoriza, solo para construir y probar el bot nuevo de ventas y atención (BVA v2.0) con la carpeta `PRUEBAS-BVA-2026-11` (id 855269), crear en el Centro de IA de la cuenta 1207246 los recursos de prueba listados en `clientes/mi-futuro/propuestas/2026-11-20-bot-ventas-atencion-v2/plan-pruebas-sandbox.md` §3 y declarados uno a uno en `recursos_sandbox`: cuatro agentes `PRUEBA-BVA-AG-*`, cinco funciones de IA `PRUEBA_BVA_*`, un archivo de base de conocimiento `PRUEBA-BVA-BASE-CONOCIMIENTO` con datos sintéticos, y los campos y la etiqueta nuevos con prefijo `PRUEBA-BVA-`. Son recursos compartidos de la cuenta aunque lleven prefijo. Condiciones: ningún agente de prueba se marca como predeterminado; no se modifica, renombra ni elimina ningún agente, función o archivo existente; la respuesta automática con IA de la cuenta no se toca; los agentes usan «GPT-5.4 mini», sin la herramienta `connect_user_to_human` ni búsqueda web, dentro del máximo de 250 llamadas ya autorizado; el archivo no lleva teléfonos, correos ni datos reales; las funciones solo desencadenan flujos de la carpeta 855269. Siguen excluidos los recursos de producción, cualquier conexión a entradas, palabras clave, disparadores, secuencias o canales, los mensajes a contactos distintos del de prueba y todo lo que exige nivel 3. Reversión: se quitan estas entradas; los recursos se dejan de usar y no se borran sin una decisión de Henry.
```

## 3. Comprobación

```bash
python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox --recurso "lucidbot:1207246:agente-ia:PRUEBA-BVA-AG-PEDIDOS"
python herramientas/validar_config.py
```

La primera debe dar PERMITIDO. Al decir «aplicado», Claude comprueba las 106 entradas una por una antes de crear nada.

## 4. Si la prueba de las funciones lo exige (más adelante)

Si al comprobar que una función escribe sus datos en campos (CAP-02) resulta que hacen falta campos de entrada propios, el plan prevé 12 campos `bva_in_*` más (`plan-pruebas-sandbox.md` §3). No se piden ahora.
