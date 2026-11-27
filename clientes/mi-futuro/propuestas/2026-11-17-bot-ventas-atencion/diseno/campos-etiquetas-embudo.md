# Campos, etiquetas, embudo y atribución (BVA v1.3.1)

> Estado: **propuesto**. Ningún campo, etiqueta ni tablero está creado. **Corrección tras la cuarta evaluación** (v1.3, `resultado-4.json`): interruptores `bot_lo_de_siempre_activo` y `bot_permiso_ofertas_activo` (Q-06), `bva_sin_ofertas` (Q-02), vacantes en dos campos por trato (Q-10), intención y motivo `datos_personales` (Q-07), `bva_fecha_hoy` fijado en BVA-ENTRADA (Q-04), pregunta `confirmar_lista`. **Versión 1.3** (2026-11-19): `bva_sede_por_confirmar` (P-01), `bva_categorias_ctx`, `bva_fecha_hoy`, captura de `permiso_ofertas`/`permiso_fecha`/`permiso_origen` (plan B5, sin envíos), `bot_promociones_por_categoria` y formato de `bot_horarios_sedes` (P-06); `pref_estilo` lo fija BVA-PERFIL (P-10). Versión 1.1 (2026-11-18): campos del pedido en curso separados de la ficha (D-12), campos que faltaban (D-04, D-07, D-10, D-19), sin `bva_aviso_enviado` ni `permiso_ofertas`, y `bva-atendido` bien medido (D-20).
> Tipos de campo: Texto, Número, Fecha, Fecha y Hora, Verdadero/Falso, Texto largo (CAM-01, PROC:712-720, documentada). Campos y etiquetas se crean en Flujos > Campos personalizados / Etiquetas y pueden ir en carpetas (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:159-163`), pero **son recursos de toda la cuenta** (L-89).
> Se **conservan** los nombres de la ficha del plan del 2026-11-16 (`propuestas/2026-11-16-plan-mejora-atencion-ventas/cambios/perfil-cliente.md:17-39`) y los campos operativos de P-2/P-3 (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:27-34`). En la carpeta de pruebas todos llevan el prefijo `PRUEBA-BVA-`.
> Regla de oro: borrar y volver a crear un campo cambia su código interno y rompe las condiciones (FLU-10, PROC:328). Los campos no se borran: se dejan de usar.
> **Regla de escritura** (D-12): ninguna clave vacía del JSON del agente sobrescribe un campo con valor; la ficha `decl_` solo se escribe al confirmar un pedido (tabla `clave_a_campo` de `flujos.json`). Única excepción: `decl_tipo_cliente = negocio`, que escribe la ruta de negocio dentro y fuera de horario (v1.2, N-14).

## 1. Campos del contacto

### 1.1 Operativos (los escribe el flujo)

| Campo | Tipo | Valores | Lo escribe | Para qué | Lección / defecto |
|---|---|---|---|---|---|
| `fecha_ultima_actividad` | Fecha y Hora | — | BVA-ENTRADA [R] y BVA-CERRAR | Regla de bienvenida de 24 h | L-05 |
| `fecha_ultimo_msg_cliente` | Fecha y Hora | — | BVA-ENTRADA [R] (solo mensajes del cliente) | Saber si la ventana de 24 h de WhatsApp está abierta antes de M-GUARDAR-LISTA | D-10 |
| `actividad_24h` | Número | 0 / 1 | BVA-ENTRADA [T] | Bienvenida y nueva conversación | L-81 |
| `fecha_ultimo_aviso` | Fecha y Hora | — | BVA-FUERA, BVA-AGENTE-PEDIDOS | Aviso como máximo cada 6 h | L-83 |
| `bva_aviso_toca` | Número | 0 / 1 | BVA-FUERA | Si el aviso va como prefijo en este turno | D-19 |
| `bva_intencion` / `bva_intencion_anterior` | Texto | etiquetas de P-CLASIFICAR (con `datos_personales`, Q-07), más `comprobante` y `respuesta_pregunta` (v1.2); las dos se vacían al empezar conversación; BVA-RESPUESTA-PREGUNTA vacía `bva_intencion` antes de clasificar (Q-01) | BVA-CLASIFICAR / BVA-ENTRADA | Ruta y continuaciones | L-02, D-07 |
| `bva_tiene_pedido_anterior` | Texto | si · no | BVA-CLASIFICAR (antes de la IA) | Distinguir estado_pedido de consulta | D-15 |
| `bva_estado_conv` | Texto | nuevo · interes · tomando_pedido · pedido_listo · pendiente_apertura · con_asesor · cerrada | Flujos | Sustituye a las esperas abiertas | L-10, D-16 |
| `bva_modo` | Texto | dentro · fuera | BVA-CLASIFICAR | Contexto del agente | — |
| `bva_json` / `bva_respuesta` / `bva_accion` | Texto largo / Texto largo / Texto | — / — / seguir · pedido_listo · pasar_asesor | BVA-AGENTE-PEDIDOS (y P-HORARIO para `bva_respuesta`) | Repartir y responder | L-38 |
| `bva_motivo_paso` | Texto | pide_persona · queja · pide_llamada · negocio · datos_personales · estado_pedido · pago · comprobante · sin_avance · fuera_alcance · consulta · pedido_listo · pendiente · fallo_ia | Flujos (tabla `intencion_a_motivo`) y agente | Aviso y nota | D-09 |
| `bva_productos` | Texto largo | «cantidad unidad producto; …» | Agente (acumula); BVA-RESPUESTA-PREGUNTA («lo de siempre»); BVA-CERRAR lo vacía | Pedido en curso | L-25 |
| `bva_productos_ultimo` | Texto largo | — | Pedido confirmado; se vacía tras responder M-GUARDAR-LISTA, en BVA-CERRAR si no se preguntó y al empezar conversación (Q-16) | Lista para guardar con permiso | D-10 |
| `bva_modalidad`, `bva_barrio`, `bva_sede`, `bva_pago`, `bva_cuando` | Texto | — | Agente (vacío no sobrescribe); BVA-CERRAR los vacía | Pedido en curso; `bva_cuando` («para mañana temprano») va a la nota | D-03, D-12 |
| `bva_falta` | Texto | lista | Agente | Nota al asesor | — |
| `bva_sede_por_confirmar` | Texto | nombre de una sede no oficial o «no sabe» | Agente (clave `sede_por_confirmar`; vacío no sobrescribe); BVA-CERRAR lo vacía | Aviso M-PASO-PEDIDO-SEDE-POR-CONFIRMAR y nota | P-01 (v1.3) |
| `bva_pregunta` / `bva_pregunta_pendiente` | Texto | productos · modalidad · barrio · sede · pago · confirmar_resumen · confirmar_lista (tras M-LO-DE-SIEMPRE-LISTA) · aclarar_producto · anotar · abierta / `agente:<dato>` · lo_de_siempre · guardar_lista · permiso_ofertas (v1.3) · pasar_asesor (v1.2) | Agente / flujos | Entender el siguiente «sí», «1», «2» | D-05, D-07 |
| `bva_hubo_avance` | Texto | si · no · neutro | Agente | Contador único | D-02 |
| `bva_intentos_sin_avance` | Número | contador | BVA-AGENTE-PEDIDOS (si → 0, no → +1, neutro → igual); se pone a 0 al confirmar, al traspasar, al cerrar y al empezar conversación | A la 2.ª vez, asesor | L-49, D-02 |
| `bva_ultimo_pedido_ctx` | Texto largo | copia de `obs_ultimo_pedido` solo con permiso y con `bot_lo_de_siempre_activo` = si (Q-06) | BVA-AGENTE-PEDIDOS paso 0 | Que el agente entienda «lo de siempre» | D-05 |
| `bva_entrega_texto` | Texto | «a domicilio en <barrio>» · «para recoger en <sede>» · «… por confirmar» | BVA-TOMAR paso 2 (con el pedido en curso y, si falta, la ficha) | Confirmar la entrega en el saludo M-TOMA (decisión 11; V6-02) | v1.3.1 |
| `bva_sin_ofertas` | Texto | si · no | BVA-AGENTE-PEDIDOS paso 0 (si = etiqueta `no-contactar`) | La regla 14 no sugiere nada a quien pidió la baja | Q-02 |
| `bva_categorias_ctx` | Texto | copia de `obs_categorias` solo si `permiso_ofertas` = si y `bva_sin_ofertas` = no | BVA-AGENTE-PEDIDOS paso 0; BVA-CERRAR lo vacía | Sugerencia «según gustos» (regla 14 b) solo con permiso | v1.3 |
| `bva_resumen_pedido` | Texto largo | — | BVA-NOTA | Nota interna | L-25 |
| `bva_adjunto_texto` | Texto largo | transcripción o descripción | BVA-MULTIMEDIA; BVA-ENTRADA lo vacía en cada turno | Clasificar audios e imágenes | L-27, D-17 |
| `bva_dia_semana` / `bva_fecha_hoy` / `bva_es_festivo` | Texto / Fecha / Texto | lunes… / AAAA-MM-DD / si · no | BVA-ENTRADA paso 2, en cada turno (FLU-10) | Franja de hoy y vigencia de horarios (P-06) y de promociones (Q-04); pedido de hoy (regla 18) | D-14, P-06, Q-04 |
| `bva_ya_dijo_de_nada` | Número | 0 / 1 | BVA-DENTRO; BVA-ENTRADA y BVA-CERRAR lo ponen a 0 | «Con gusto» una vez por conversación | L-03 |
| `bva_pregunta_hecha` | Número | 0 / 1 | BVA-CERRAR (a 1); BVA-ENTRADA (a 0 al empezar conversación) | Una pregunta no del pedido por conversación | L-69, D-10 |
| `bva_hubo_pedido` | Número | 0 / 1 | Pedido confirmado (1); BVA-CERRAR (0) | Condición de M-GUARDAR-LISTA | D-10 |
| `bva_perfil_json` | Texto largo | JSON | BVA-PERFIL | Repartir en la ficha | — |
| `bva_origen` | Texto | canal + anuncio de entrada | BVA-ENTRADA (una vez) | Atribución (CAM-05) | — |

Eliminado en v1.1: `bva_aviso_enviado` (nadie lo escribía; el aviso único sale de la tabla de traspaso, D-04).

### 1.2 Ficha del cliente

Origen en el nombre: `decl_` lo dijo el cliente; `obs_` se dedujo de sus pedidos en el chat; `pref_` cómo le gusta que lo atiendan; `ver_` vendrá de SIESA (no se crea en v1). Un `obs_` nunca es una compra (`docs/modelo-comercial.md:32`).

| Campo | Tipo | Valores | Lo escribe | En v1 |
|---|---|---|---|---|
| `decl_sede_preferida` | Texto | sede de `bot_sedes_lista` | Copia de `bva_sede` al confirmar un pedido | Sí |
| `decl_modalidad` | Texto | domicilio · recoger | Copia de `bva_modalidad` al confirmar | Sí |
| `decl_zona` | Texto | barrio o sector, nunca dirección exacta | Copia de `bva_barrio` al confirmar | Sí (decisión de Henry: barrio, `propuestas/2026-11-04-alternativa-sencilla-p2-p3.md:106`) |
| `decl_pago_habitual` | Texto | efectivo · transferencia · datafono | Copia de `bva_pago` al confirmar, **salvo crédito** (lo gestiona un asesor) | Sí |
| `decl_tipo_cliente` | Texto | hogar · negocio · institucion | Ruta negocio (dentro y fuera de horario) | Sí. **No** es el tipo comercial minorista/mayorista (L-63) |
| `decl_acepta_sustitutos` | Texto | si · no · (vacío) | Agente, solo si el cliente lo dice; vacío no sobrescribe | Sí |
| `obs_pedidos_solicitados` | Número | contador | Pedido confirmado | Sí |
| `obs_fecha_ultimo_pedido` | Fecha | — | Ídem | Sí |
| `obs_categorias` | Texto | hasta 5 de `bot_categorias` | BVA-PERFIL | Solo si el negocio entrega las categorías |
| `obs_ultimo_pedido` | Texto | productos y cantidades sin sensibles | BVA-PERFIL | Solo con `permiso_guardar_pedido` = si |
| `permiso_guardar_pedido` | Texto | si · no · sin_respuesta | BVA-CERRAR (sin_respuesta al preguntar) y BVA-RESPUESTA-PREGUNTA | Sí |
| `pref_trato` | Texto | usted · tu | Agente / perfil; vacío no sobrescribe | Sí; vacío se trata como «usted» |
| `pref_estilo` | Texto | breve · detallado | El agente solo si está vacío (primer turno); después BVA-PERFIL con toda la conversación (v1.3, P-10) | Sí |
| `pref_formato_entrada` | Texto | texto · audio · foto_lista | BVA-PERFIL | Sí |
| `pref_contacto` | Texto | chat · llamada | BVA-DENTRO paso 1 y BVA-FUERA paso 4 con `pide_llamada` | Sí (D-08) |
| `permiso_ofertas` / `permiso_fecha` / `permiso_origen` | Texto / Fecha y Hora / Texto | si · no · sin_respuesta / — / chat · anuncio (qr_caja no se puede detectar todavía, Q-14) | BVA-CERRAR (sin_respuesta al preguntar), BVA-RESPUESTA-PREGUNTA, y la baja y `datos_personales` (no, Q-02, Q-07) | **v1.3: solo captura** (plan B5, C8). Registrar el permiso no autoriza enviar nada: los envíos exigen nivel 3 y campaña autorizada (`docs/modelo-comercial.md:34-35`); hasta entonces el permiso solo habilita la sugerencia «según gustos» dentro de una conversación que el cliente inició |
| `contacto_ultimo_envio`, `ofertas_sin_respuesta`, `obs_ritmo`, `obs_ultima_satisfaccion` | — | — | — | **No en v1.3** (sin envíos ni encuesta automática; fase 3) |
| `ver_ultima_compra`, `ver_compras_90d`, `ver_categorias` | — | — | — | **No** (D1, SIESA) |

### 1.3 Campos del bot (globales; los mantiene el negocio)

| Campo | Contenido | Si está vacío |
|---|---|---|
| `bot_sedes_lista` | Sedes oficiales que atienden por chat | El agente deja «sede por confirmar» |
| `bot_horarios_sedes` | Una línea por sede: «SEDE \| tienda lun-sáb HH:MM-HH:MM, dom-fest HH:MM-HH:MM \| chat … \| domicilios … \| vigente hasta AAAA-MM-DD» (formato fijo, v1.3, P-06) | P-HORARIO responde SIN_DATO (sin línea, sin vigencia o vencida) → M-HORARIO-SIN-DATO |
| `bot_horario_chat` | Franjas de atención por chat por día | En pruebas: horario sintético (supuesto S1) |
| `bot_festivos` | Lista de festivos del año, con responsable | Los festivos se tratan como día normal (riesgo L-40) |
| `bot_promocion_vigente` | «texto de la promoción (vigente hasta AAAA-MM-DD)», escrito por el negocio sin «usted» ni «tú» | No se menciona ninguna; tampoco si no trae fecha o está vencida (Q-04) |
| `bot_promociones_por_categoria` | Una línea por categoría: «categoría: texto de la promoción (vigente hasta AAAA-MM-DD)», escrita por el negocio sin «usted» ni «tú» (v1.3; plan C3) | No hay sugerencia por categoría; una línea sin fecha o vencida no se usa (Q-04) |
| `bot_texto_vacantes_usted` / `bot_texto_vacantes_tu` | El mismo texto de vacantes vigente, escrito una vez en «usted» y otra en «tú» (Q-10) | M-VACANTE-SIN-DATO (nunca se envía la variante del otro trato) |
| `bot_lo_de_siempre_activo` | Interruptor: «si» solo con la decisión 16 de `../propuesta.md` §9 (Q-06) | Vacío o «no»: ni M-LO-DE-SIEMPRE ni M-GUARDAR-LISTA, y el agente no ve la lista guardada |
| `bot_permiso_ofertas_activo` | Interruptor: «si» solo con las decisiones 6 y 14 de `../propuesta.md` §9 (Q-06) | Vacío o «no»: no sale M-PERMISO-OFERTAS |
| `bot_contacto_proveedores` | Correo o área para proveedores | M-PROVEEDOR-SIN-DATO + `revisar-mensaje` |
| `bot_categorias` / `bot_categorias_sensibles` | Categorías del negocio y las que no se guardan | No se escribe `obs_categorias`; nada sensible se guarda |

Campo del sistema que usa BVA-TOMAR: `{{assigned_admin_name}}`, nombre del administrador asignado (documentado, R1-11, `conocimiento/lucidbot/sintesis-plataforma-api-crm.md:110`; en un flujo enviado a mano, por comprobar: H-20). No se crea ni se copia en ningún campo del contacto.

Los campos del bot son visibles y editables en toda la cuenta (N-02); en pruebas, `PRUEBA-BVA-bot_*` con valores sintéticos.

### 1.4 Valores propuestos para producción (datos del negocio leídos el 2026-11-20)

> Fuente: `auditorias/2026-11-20-lectura-horarios-inicial.md:17-31` (horario de tienda de 11 sedes y regla de corte, leídos en los prompts del flujo «Inicial» que atiende hoy) y `auditorias/2026-11-01-lectura-v1-v6.md:60` (horario de atención por chat de la condición del flujo). **Estado: observado en la configuración vigente, indicado por Henry como fuente; pendiente de confirmar vigencia con el negocio.** No se copian los prompts de producción: solo los horarios y los nombres de sede. En la carpeta de pruebas estos campos siguen con datos **sintéticos** (`../plan-pruebas-sandbox.md` §4, paso 2).

- `bot_sedes_lista`: MERCADO, CEDI, GALERIA, NOVALITO, MAYALES, LA PAZ, NEVADA, SABANA, POPULANDIA, ESPERANZA, DON ALBERTO. Por confirmar: si ESPERANZA es «La Esperanza» y MERCADO es «Mi Futuro Mercado» (`auditorias/2026-11-20-lectura-horarios-inicial.md:42`).
- `bot_horario_chat`: lun-sáb 06:00-16:30; dom y festivos 06:00-12:30 (es el horario de **atención por chat**, distinto del de las tiendas).
- `bot_horarios_sedes` (una línea por sede, formato fijo de §1.3; la fecha «vigente hasta» **falta** y no se inventa: mientras falte, P-HORARIO responde SIN_DATO):

```
MERCADO | tienda lun-sáb 06:00-19:00, dom-fest 06:00-14:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
CEDI | tienda lun-sáb 06:00-17:00, dom-fest 06:00-13:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
GALERIA | tienda lun-sáb 07:00-20:00, dom-fest 08:00-16:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
NOVALITO | tienda lun-sáb 07:00-21:00, dom-fest 07:00-20:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
MAYALES | tienda lun-sáb 07:00-21:00, dom-fest 07:00-21:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
LA PAZ | tienda lun-sáb 07:00-20:00, dom-fest 07:00-20:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
NEVADA | tienda lun-sáb 08:00-20:00, dom-fest 08:00-20:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
SABANA | tienda lun-sáb 08:00-20:00, dom-fest 08:00-20:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
POPULANDIA | tienda lun-sáb 08:00-20:00, dom-fest 08:00-20:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
ESPERANZA | tienda lun-sáb 08:00-20:00, dom-fest 08:00-20:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
DON ALBERTO | tienda lun-sáb 08:00-20:00, dom-fest 08:00-20:00 | chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 | domicilios y recogidas hasta 30-45 min antes del cierre de la tienda (un asesor confirma la hora) | vigente hasta [falta: lo confirma el negocio]
```

- **Regla de corte** («los pedidos por chat, domicilios y recogidas finalizan entre 30 y 45 minutos antes del cierre físico», `auditorias/2026-11-20-lectura-horarios-inicial.md:31`; en DON ALBERTO no se vio, se supone igual): el bot **no calcula ni promete** una hora. Solo la repite como texto en P-HORARIO, con «un asesor le confirma la hora» (regla 4 de P-HORARIO). No coincide con el cierre del chat a las 16:30: lo aclara el negocio (`../propuesta.md` §9, fila 1).
- `bot_festivos`: no hay dato (`auditorias/2026-11-20-lectura-horarios-inicial.md:41`).

## 2. Etiquetas

| Etiqueta | Se pone | Se quita | Lección / defecto |
|---|---|---|---|
| `bva-atendido` | Toda conversación clasificada que no es sospechosa (BVA-CLASIFICAR paso 6) | Nunca (medición) | L-53, D-20 |
| `bva-entro-modo-humano` | Mensaje recibido con el modo humano activo (BVA-ENTRADA paso 3) | Nunca (medición, I-16) | D-20 |
| `pendiente-apertura` | Petición fuera de horario (pedido, consulta o dato; u «otro» cuando el agente anota algo o pasa a asesor); fallo de IA fuera | BVA-CERRAR o el asesor a mano | L-07, D-13 |
| `pedido-solicitado` | Pedido confirmado | BVA-CERRAR | L-87 |
| `cliente-negocio` | Intención negocio | Si el cliente lo corrige | L-19 |
| `queja` | Intención queja | El asesor al resolver | L-99 |
| `revisar-mensaje` | Enlace sospechoso, adjunto ilegible, proveedor sin contacto | El asesor | L-21 |
| `no-contactar` | Baja; petición de borrar sus datos (Q-07) | Solo si el cliente vuelve a dar permiso | L-60, Q-02 |
| `sede-<nombre>` | Alternativa a la asignación por equipo (si HUM-03 a equipo no funciona) | Al cerrar | L-62 |

Las etiquetas de producción (`PruebaLucidSales`, `DesactivarMenu`, `CEDI.SIMPLE`, `MERCADO.SIMPLE`…) no se usan ni se modifican (L-43). Poner una etiqueta puede disparar reglas (CAM-02, PROC:726): hoy las 12 reglas de la cuenta están inactivas (`propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md:198`), y se vuelven a mirar antes de cada sesión.

## 3. Embudo (modelo comercial)

Ejes separados (`docs/modelo-comercial.md:7-32`): tipo comercial, relación y estado de la oportunidad. El bot **solo** llega a `pedido_solicitado`.

| Estado del embudo | Evidencia | Quién lo marca | Dónde |
|---|---|---|---|
| `interes` | Pregunta por producto, precio o disponibilidad sin pedir | Bot | `bva_estado_conv` = interes (D-16) |
| `pedido_solicitado` | Productos + cantidades + modalidad + barrio o sede, y confirmación del resumen (dentro) o datos mínimos (fuera) | Bot | Etiqueta `pedido-solicitado`; tarjeta en «Pedido solicitado» si existe el tablero |
| confirmado por el asesor | El asesor envía RG-CONFIRMACION y el cliente acepta | Asesor, a mano | Mueve la tarjeta |
| pago confirmado por el asesor | El asesor verifica el pago | Asesor | **No es compra verificada** («PAGO CONFIRMADO» es palabra del asesor, `auditorias/2026-10-31-consolidado-200.md:54`) |
| entregado | El asesor confirma la entrega | Asesor | RG-ENTREGADO |
| `compra_verificada` | Factura en SIESA (por confirmar, `reglas-comerciales.md:11`) | **Solo** sistema transaccional | Fuera de LucidBot (D1); el bot nunca la marca |

**Tablero «Pedidos chat»** (CAM-03, PROC:732-744, observada en video): etapas Interés → Pedido solicitado → Confirmado por asesor → Pago confirmado por asesor → Entregado. El flujo solo crea la tarjeta en «Pedido solicitado», **y solo si el tablero existe** (recurso opcional S3; D-19). **Límite**: con varias oportunidades del mismo contacto en un pipeline, las acciones afectan a la última (PROC:740), por eso el flujo nunca mueve tarjetas viejas. Sin tablero, la etiqueta `pedido-solicitado` y la nota bastan. CRM nativo o externo: decisión U7 de Henry.

## 4. Atribución (CAM-05)

- `bva_origen` = canal actual + `{{last_ctwa}}` o `{{last_ad}}`, campos del sistema documentados (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:147`; R1-11). Se escribe una vez por contacto.
- «Ganado» por etiqueta o estado no es una compra verificada (CAM-05, PROC:760).

## 5. Relación y tipo comercial

- **Tipo comercial**: no lo pone el bot. Lo fija la regla del cliente (`reglas-comerciales.md:7`, por confirmar) y, cuando exista, SIESA (L-63).
- **Relación**: exige compras verificadas; en v1 no se calcula. El bot usa `obs_pedidos_solicitados` («recurrente en el chat» = 2 o más pedidos solicitados, L-67), y se declara así en cada informe.
