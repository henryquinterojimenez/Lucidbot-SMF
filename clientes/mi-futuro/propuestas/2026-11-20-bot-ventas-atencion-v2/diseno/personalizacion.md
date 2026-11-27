# Personalización: atender a cada cliente «como a él le gusta» (BVA v2.0)

> **v2.0 (2026-11-20)**: las reglas de personalización de la v1.3.1 siguen valiendo sin cambios de fondo. Cambia quién las aplica: el trato, el estilo, la ficha, «lo de siempre» y la única sugerencia las aplica AG-PEDIDOS con sus reglas (`agentes.md` §2) y las guarda la función `PRUEBA_BVA_CONTINUAR` (`funciones.md`); las preguntas fijas (guardar la lista, permiso de ofertas) siguen en flujos y tras interruptores. Nuevo: el tipo de cliente (hogar, negocio, mayorista) se anota cuando el cliente lo dice (en la ficha, negocio y mayorista quedan `negocio`; V3-B2) y por ahora los dos van al equipo del chat, sede Mercado (decisión 26; `base-conocimiento.md` §6).

> Estado: **propuesto**. Vocabulario: `docs/modelo-comercial.md`; valores de este cliente: `reglas-comerciales.md` (todos **por confirmar**). Ficha: `campos-etiquetas-embudo.md` §1.2. Conserva y amplía la ficha del plan del 2026-11-16 (`propuestas/2026-11-16-plan-mejora-atencion-ventas/cambios/perfil-cliente.md`). **v1.3 (2026-11-19; corregida tras la cuarta evaluación: interruptores de decisión, baja que revoca el permiso, promociones solo vigentes)**: captura del permiso de ofertas y sugerencia «según gustos» solo con ese permiso, dentro de una conversación que inicia el cliente (§4, §5).
> Origen de la necesidad: recurrentes con pedidos casi diarios tratados como desconocidos (L-26); el bot repregunta lo que el cliente ya dijo (L-79, regla 1 de Henry); asesores que sí tratan bien a quien conocen (L-24). Lo que no tiene hallazgo propio va marcado «oportunidad por validar» y no se publica sin la línea base (R-17).

## 1. Principios

1. **Primero no molestar, después recordar.** Lo que más mejora la experiencia en el supermercado es no repreguntar y no repetir; las ofertas vienen después y con permiso.
2. **Tres orígenes, nunca mezclados.** `decl_` (lo dijo), `obs_` (se dedujo de sus pedidos en el chat), `pref_` (cómo le gusta que lo atiendan). `ver_` (SIESA) no existe en v1. Ninguno es una compra.
3. **Lista cerrada.** Solo se guarda lo de la ficha. Nada de salud, familia, terceros, documento ni categorías sensibles (regla 4 de la ficha, `…/perfil-cliente.md:10`).
4. **Una pregunta que no sea del pedido por conversación**, y nunca la misma dos veces (L-69). La de perfil se pregunta solo si sirve al pedido en curso; la de permiso, al cerrar.
5. **El cliente manda**: puede pedir que no se guarde nada, que se borre su ficha o que no le escriban; se cumple en la misma conversación (regla 6 de la ficha). El enlace del sistema `{{me}}` permite ver o eliminar los datos (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:148`, documentado; su uso lo decide Henry con la decisión de datos).
6. **Número compartido**: un mismo WhatsApp puede usarlo más de una persona; por eso «lo de siempre» nunca muestra la lista al saludar (L-61).

## 2. Señales que lee el bot y dónde las guarda

| Señal | Cómo se detecta | Dónde se guarda | Origen | Estado de la capacidad |
|---|---|---|---|---|
| **Tipo de cliente declarado** (hogar, negocio, institución) | El cliente dice que compra para un restaurante, tienda o institución, o pide volumen para revender (intención `negocio`) | `decl_tipo_cliente`, etiqueta `cliente-negocio` | L-19 | Clasificador (IA-03, documentada) |
| **Tipo comercial** (minorista, mayorista) | **No lo detecta el bot.** Regla del cliente («lista mayorista o NIT», `reglas-comerciales.md:7`, por confirmar) y SIESA cuando exista | Fuera de v1 | L-63 | — |
| **Relación en el chat** (nuevo / recurrente en el chat) | `obs_pedidos_solicitados` = 0 / ≥ 2 | Campo contador | L-26, L-67 | FLU-10 («incrementar», solo audio) |
| **Relación comercial** (nuevo, recurrente, inactivo) | Exige compras verificadas (2 en 90 días; inactivo 60 días: `reglas-comerciales.md:8-10`, por confirmar) | Fuera de v1 (D1) | — | — |
| **Historial** | Último pedido (solo con permiso), categorías, fecha del último pedido | `obs_ultimo_pedido`, `obs_categorias`, `obs_fecha_ultimo_pedido` | L-26 | IA-08 observada |
| **Sede, modalidad, barrio, pago** | Lo dice al pedir; o comparte ubicación | `decl_*` | Reglas de Henry | Agente + «Lugares cerca de mí» (documentada, por comprobar) |
| **Sustitutos** | Lo dice espontáneamente («si no hay, otra marca») | `decl_acepta_sustitutos` | L-16 | Agente |
| **Trato** (usted / tú) | Espejo: «usted» por defecto (supuesto S11) hasta que el cliente tutee; el agente devuelve siempre «usted» o «tu» | `pref_trato` (vacío = usted en todos los mensajes fijos) | Oportunidad por validar | Agente |
| **Estilo** (breve / detallado) | Longitud de sus mensajes; pide explicaciones | `pref_estilo` | Oportunidad por validar | Agente |
| **Formato de entrada** (texto, audio, foto de la lista) | Tipo de último mensaje | `pref_formato_entrada` | L-27 (adjuntos sin respuesta) | FLU-05, IA-07 |
| **Contacto preferido** (chat o llamada) | Pide que lo llamen | `pref_contacto` (lo escribe el flujo en la ruta `pide_llamada`) | Oportunidad por validar | Clasificador + flujo |
| **Canal** | Canal actual (WhatsApp, Instagram, Messenger) | `bva_origen` | L-27, L-54 | Campo del sistema |
| **Horario en que escribe** | Hora de sus pedidos; si suele escribir de noche | No se guarda en v1 (se mide con `obs_fecha_ultimo_pedido` y la etiqueta `pendiente-apertura`) | L-07 | — |
| **Tono del momento** (tranquilo, con prisa, molesto) | Clasificador (`queja`) y el agente | Nota interna (TONO) y etiqueta `queja` | L-99 | IA-03 |

## 3. Cómo cambia el trato

| Situación | Lo que hace el bot | Lo que no hace |
|---|---|---|
| **Cliente nuevo** | Bienvenida corta con una pregunta concreta (M-BIENVENIDA-NUEVO); pide los datos mínimos de uno en uno | No pide nombre, documento ni correo; no ofrece nada |
| **Recurrente en el chat** (≥ 1 pedido) | Bienvenida de regreso (M-BIENVENIDA-REGRESO); usa sede, modalidad, barrio y pago guardados y solo confirma si cambia («¿al barrio de siempre?») | No recita sus datos; no repregunta |
| **Recurrente con permiso de guardar la lista** | Ofrece repetir el último pedido con un toque (M-LO-DE-SIEMPRE, que deja la pregunta pendiente); si elige «Ver», muestra la lista y la carga como pedido en curso para que el agente solo pregunte qué cambia; si escribe «lo de siempre» sin botón, el agente usa la lista guardada (v1.1, D-05) | No muestra la lista al saludar; no afirma que esté disponible al mismo precio |
| **Cliente de negocio** | Ruta propia: lo pasa al asesor del chat (por ahora, sede Mercado: decisión 26) con lo que pidió (M-PASO-NEGOCIO, un solo aviso); fuera de horario, pendiente con nota | No cotiza, no da precios de volumen, no lo marca como mayorista |
| **Prefiere «usted»** (o aún no se sabe) | Todo en «usted»: el agente y cada mensaje fijo, que tiene las dos variantes y se elige con `pref_trato` (v1.1, D-06) | No cambia a «tú» mientras el cliente no tutee |
| **Tutea** | `pref_trato = tu` y todos los mensajes en «tú» | No vuelve a «usted» |
| **Escribe corto y con prisa** | Respuestas de una frase; una pregunta a la vez | No explica de más |
| **Pide explicaciones o escribe largo** | Explica paso a paso qué pasa con su pedido (quién confirma, cuándo) sin prometer tiempos | No promete horas |
| **Manda audios** | Usa la transcripción; si falla, pide que lo escriba **una vez** y ofrece asesor | No responde con audio (v1 solo texto, IA-10 «solo texto») |
| **Manda foto de la lista** | La lee (P-IMAGEN) y confirma lo entendido en el resumen | No inventa lo ilegible: lo marca en «falta» |
| **Prefiere que lo llamen** | M-LLAMADA (o M-LLAMADA-FUERA) como único aviso, `pref_contacto = llamada` escrito por el flujo y en la nota (v1.1, D-08) | No promete la llamada (no hay LucidCalls; `perfil.md:8`) |
| **Está molesto** | Una frase de disculpa y asesor en el mismo turno (M-PASO-QUEJA); TONO: molesto en la nota | No usa «¡Con gusto!», no repite la plantilla, no intenta vender |
| **Escribe de noche** | Recoge la solicitud y la deja pendiente (M-FUERA y reglas de Henry) | No promete hora de respuesta |
| **Vuelve tras más de 24 h** | Bienvenida de regreso solo si no hay pendiente ni asesor; si había un pedido a medias, saluda breve y retoma lo anotado | No vuelve a preguntar lo ya dicho |

## 4. Cómo cambia la oferta (con límites)

- **v1.3, dentro de una conversación que inicia el cliente** (nada saliente):
  1. «Lo de siempre» con permiso de guardar la lista (hallazgo H-C10, L-26), tras el interruptor `bot_lo_de_siempre_activo`, apagado hasta la decisión 16 de `../propuesta.md` §9 (Q-06).
  2. Venta sugerida: **una** sugerencia por conversación, solo dentro del resumen y en horario de atención, nunca con queja (regla 14 de P-AGENTE). Primero una promoción **relacionada con lo pedido** (mismo producto o categoría) de `bot_promocion_vigente` o `bot_promociones_por_categoria`; esta no usa el perfil y no necesita permiso, pero nunca se hace a quien pidió la baja (`bva_sin_ofertas`, Q-02). Solo cuentan las promociones con «vigente hasta» igual o posterior a hoy (Q-04).
  3. Oferta **según gustos**: solo si `permiso_ofertas = si` (el flujo pasa `obs_categorias` al agente en `bva_categorias_ctx`); sin permiso, el agente no ve las categorías del cliente. Usa el texto que escribió el negocio, sin precios, existencias ni plazos propios.
  4. Todo es **oportunidad por validar** (plan C3; L-100): se diseña y se prueba en local; no se publica sin la línea base de la auditoría trimestral (R-17), que aún no existe (F0 aprobada y F2 preparando la vía B; el censo no se ha hecho, `auditorias/2026-11/HANDOFF.md:5`, `:23`, `:41`).
- **No en v1.3**: enviar ofertas por categoría, recordatorios de recompra según el ritmo de cada cliente o mensajes a quien lleva tiempo sin pedir, **aunque haya permiso**: son difusiones o secuencias, exigen nivel 3, campaña autorizada por Henry, plantilla de Marketing aprobada y la lista de comprobación del plan (`propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:123-129`); hoy `permitir mi-futuro campana` → BLOQUEADO (CP-79). Siguen diseñados en el plan del 2026-11-16 (C1-C8).
- **Segmentos de la fase 3** (se arman con filtros, no se guardan): se usan los del plan (`…/perfil-cliente.md:56-68`) con la corrección de N-08: «a punto de recomprar» exige `obs_pedidos_solicitados` ≥ 2 y un ritmo fijo del negocio mientras no exista `obs_ritmo` (L-67).

## 5. Qué se pregunta y cuándo (perfil progresivo)

| Pregunta | Cuándo | Cuenta como «no del pedido» | Si dice que no |
|---|---|---|---|
| Modalidad, barrio o sede, pago | Durante el pedido, solo si faltan | No (sirven al pedido) | — |
| ¿Acepta sustitutos? | **No se pregunta** en v1: se anota si lo dice; el asesor pregunta ante un faltante (RG-SUSTITUTO) | — | — |
| ¿Guardo esta lista? (M-GUARDAR-LISTA) | Al cerrar (BVA-CERRAR) una atención con pedido, **solo si** no hay `no-contactar`, el último mensaje del cliente es de hace menos de 23 h (ventana de WhatsApp) y no se hizo otra pregunta en esta conversación. Excepción declarada a R-15 (v1.1, D-10) | Sí | `permiso_guardar_pedido = no`; sin respuesta queda `sin_respuesta`. En ningún caso se vuelve a preguntar |
| ¿Quiere recibir ofertas? (M-PERMISO-OFERTAS, T9 del plan) | **v1.3**: al cerrar (BVA-CERRAR) una atención con pedido, en una conversación **posterior** a la de M-GUARDAR-LISTA, con las mismas condiciones (sin `no-contactar`, menos de 23 h desde el último mensaje del cliente, ninguna otra pregunta en la conversación). Solo con `bot_permiso_ofertas_activo` = si, apagado hasta las decisiones 6 y 14 de `../propuesta.md` §9 (las 7 y 8 del plan; Q-06); el texto no fija frecuencia | Sí | `permiso_ofertas = no` con fecha; no se vuelve a preguntar. Un «no quiero ofertas» posterior es baja (`no-contactar`) |

Orden fijo entre permisos (N-11): primero guardar la lista, después ofertas, nunca las dos en la misma conversación.

## 6. Riesgos de la personalización

| Riesgo | Control | Estado |
|---|---|---|
| Una sugerencia «según gustos» sin permiso o que suene a oferta personalizada sin base | El agente solo ve las categorías si `permiso_ofertas = si`; texto del negocio tal cual; una por conversación (CP-88, CP-89; E2E-30, E2E-31) | Por comprobar en simulación |
| Registrar el permiso se lee como autorización para enviar | M-PERMISO-SI no promete envíos; ningún flujo envía ofertas; envíos solo con nivel 3 (CP-79, CP-48) | Mitigado en el diseño |
| Quien se da de baja sigue con permiso o recibiendo sugerencias | La baja y `datos_personales` escriben `permiso_ofertas = no`; `bva_sin_ofertas` apaga toda sugerencia (CP-101; Q-02) | Mitigado en el diseño |
| La IA guarda un dato en el campo equivocado o un dato sensible | Lista cerrada en P-PERFIL; categorías sensibles excluidas; revisión de 30 fichas (I-15) antes de publicar | Abierto hasta la prueba |
| «Lo de siempre» visible para otra persona del mismo número | Nunca al saludar; solo con permiso; sin sensibles. **Reducido, no eliminado**: decide el negocio (`../propuesta.md` §9) | Abierto (decisión) |
| Confundir «recurrente en el chat» con recurrente comercial | Nombres `obs_`; los informes lo declaran | Mitigado |
| Tratar a todos de «tú» o de «usted» y molestar | Espejo del cliente; `pref_trato` | Por comprobar en simulación (E2E-28) |
| Leer mensajes reales con IA para personalizar | Decisión de tratamiento de datos (decisión 7 del plan; E9/U20) antes de publicar | Abierto (decisión) |
