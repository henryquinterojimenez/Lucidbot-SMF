# Cobertura del plan de mejora y de los hallazgos de auditoría en el BVA (v1.3)

> Cliente: `mi-futuro` · Tarea T-20261119-01 · 2026-11-19 · Estado: **propuesto**. Diseño en local; nada construido.
> Fuentes: plan del 2026-11-16 (`propuestas/2026-11-16-plan-mejora-atencion-ventas/`: `propuesta.md` v3, `cambios/perfil-cliente.md`, `cambios/textos-propuestos.md`, `casos-prueba.json`), su evaluación (`evaluaciones/2026-11-16-plan-mejora/resultado-3.json`) y los informes de auditoría ya redactados (`auditorias/`). La auditoría trimestral 2026-11 está en curso (F0 aprobada; F2 preparando la vía B; censo sin hacer, `auditorias/2026-11/HANDOFF.md:5`, `:41`): **no hay línea base**, y las cifras del panel son de contraste, no resultados. No se abrió ningún `data/`.
> Rutas: las de la columna «Dónde» son relativas a esta carpeta de propuesta; `L-nn` remite a `lecciones-aprendidas.md`, que ya da la fuente de cada hallazgo con archivo:línea (aquí se cita, no se copia).
> **Estados**: **cubierta** (ya en el diseño v1.0-v1.2) · **añadida en v1.3** · **descartada** (con motivo) · **bloqueada** (necesita una decisión de Henry o del negocio, un acceso o el nivel 3). Lo marcado «oportunidad por validar» sigue siéndolo hasta tener línea base (R-17).

## 1. Acciones del plan (A1-A9, B1-B7, C1-C8, D1-D4)

| Id | Recomendación del plan | Dónde queda en el BVA | Caso | Estado |
|---|---|---|---|---|
| A1 | Reconocer la intención antes de responder | `diseno/flujos.json:65` (BVA-CLASIFICAR); `diseno/prompts.md:11` (P-CLASIFICAR) | CP-08, CP-09, CP-11; E2E-01 | cubierta |
| A2 | Una bienvenida por conversación; silencio en modo humano | `diseno/flujos.json:25` (BVA-ENTRADA [T][R][H]) | CP-01, CP-02, CP-05 | cubierta |
| A3 | Fuera de horario: pedir el pedido completo, `pendiente-apertura`, no archivar | `diseno/flujos.json:106` (BVA-FUERA); `diseno/mensajes.md:24` (M-FUERA) | CP-14, CP-63; E2E-07 | cubierta |
| A4 | Una sola fuente de horarios por sede y concepto; sede más cercana | `diseno/prompts.md:207` (P-HORARIO, formato de vigencia v1.3); `diseno/campos-etiquetas-embudo.md:74` (campos del bot); `diseno/flujos.json:39` (ubicación) | CP-12, CP-51, CP-64; E2E-24 | cubierta (horarios de 11 sedes y regla de corte leídos en la configuración el 2026-11-20, `auditorias/2026-11-20-lectura-horarios-inicial.md:17-31`, con valores propuestos en `diseno/campos-etiquetas-embudo.md:94`; falta que el negocio confirme vigencia, fecha «vigente hasta» y festivos, §9 de `propuesta.md`) |
| A5 | Agente de pedidos de supermercado | `diseno/prompts.md:75` (P-AGENTE) | CP-18 a CP-27; E2E-01 a E2E-06 | cubierta |
| A6 | Confirmación en un mensaje, escrita por el asesor | `diseno/mensajes.md:110` (RG-CONFIRMACION) | CP-83 | cubierta |
| A7 | Ruta propia para negocios; vacantes, proveedores y patrocinios | `diseno/flujos.json:97` (BVA-DENTRO paso 1), `:81` (BVA-RUTAS-FIJAS); `diseno/mensajes.md:43`, `:68`, `:71` | CP-16, CP-45; E2E-10, E2E-18, E2E-25 | cubierta |
| A8 | Resumen del pedido en nota interna antes del traspaso | `diseno/flujos.json:154` (BVA-NOTA); `diseno/prompts.md:171` (P-RESUMEN); `diseno/mensajes.md:90` (nota sin IA) | CP-31, CP-56, CP-63 | cubierta |
| A9 | Inventario de dependencias, archivar lo que no se usa, calendario de festivos | Festivos: `bot_festivos` (`diseno/campos-etiquetas-embudo.md:81`). Inventario y archivo: no es del BVA | — | bloqueada (archivar es un cambio en producción, nivel 3; lo hace Henry) |
| B1 | Campos y etiquetas de perfil con nombre y tipo fijos | `diseno/campos-etiquetas-embudo.md:49` (ficha) | CP-57, CP-90 | cubierta |
| B2 | Perfil progresivo: una pregunta no del pedido por conversación | `diseno/personalizacion.md:63`; `diseno/flujos.json:230` (BVA-CERRAR paso 4) | CP-44, CP-61; E2E-29 | cubierta |
| B3 | Guardar categorías, modalidad, pago y fecha al cerrar un pedido; nada sensible | `diseno/flujos.json:203` (BVA-PERFIL); `diseno/prompts.md:193` (P-PERFIL) | CP-43, CP-74 | cubierta |
| B4 | Tablero interés → pedido → confirmado → pagado → entregado | `diseno/campos-etiquetas-embudo.md:135` (tablero opcional S3) | CP-41 | cubierta (opcional; CRM nativo o externo es la decisión U7) |
| B5 | Pedir el permiso de ofertas en una conversación de servicio y guardar sí/no, fecha y origen; baja en cada envío | `diseno/mensajes.md:86-88` (M-PERMISO-OFERTAS y respuestas); `diseno/flujos.json:230` (BVA-CERRAR paso 4, tras el interruptor `bot_permiso_ofertas_activo`), `:59-60` (BVA-RESPUESTA-PREGUNTA 6b-6c), `:87` (la baja revoca el permiso); `diseno/campos-etiquetas-embudo.md:70` | CP-75, CP-87; E2E-29 | **añadida en v1.3** (solo captura; ningún envío; el mensaje queda apagado por interruptor hasta las decisiones 6 y 14 de `propuesta.md` §9, equivalentes a las 7 y 8 del plan) |
| B6 | Registrar cada pedido en una hoja de Google | `diseno/integraciones.md:35` (no se toca «Subir pedido Google Sheet») | — | bloqueada (reutilizar ese flujo exige leerlo y decisión de Henry; L-88) |
| B7 | Pregunta de satisfacción 1-5 después de la entrega | `diseno/mensajes.md:113` (RG-SATISFACCION, del asesor) | CP-78 | **añadida en v1.3** como respuesta guardada del asesor; el flujo automático del plan se descarta (sería un mensaje no solicitado del bot, R-15, y una segunda pregunta) |
| C1 | «Lo de siempre» sin mostrar la lista al saludar | `diseno/mensajes.md:16`; `diseno/flujos.json:99` (BVA-DENTRO paso 3), `:53` (BVA-RESPUESTA-PREGUNTA paso 1) | CP-58, CP-76, CP-93; E2E-02, E2E-29 | cubierta (tras el interruptor `bot_lo_de_siempre_activo`, apagado hasta la decisión 16) |
| C2 | Sustitutos: preguntar una vez; pauta para el asesor | `diseno/prompts.md:114` (regla 12); `diseno/mensajes.md:111` (RG-SUSTITUTO) | CP-85; E2E-19 | cubierta (la pregunta T6 se descarta: ver T6) |
| C3 | Una sugerencia en la confirmación, relacionada con lo pedido o con una categoría que el cliente compra | `diseno/prompts.md:116` (regla 14 v1.3); `diseno/flujos.json:122` (BVA-AGENTE-PEDIDOS paso 0: categorías solo con permiso y sin baja); `diseno/campos-etiquetas-embudo.md:83` (`bot_promociones_por_categoria`) | CP-84, CP-88, CP-89; E2E-03, E2E-30 a E2E-33 | **añadida en v1.3** (la sugerencia «según gustos» solo con permiso de ofertas y nunca tras una baja; solo promociones vigentes; oportunidad por validar) |
| C4 | Difusión segmentada por categoría con tope de 7 días | — | CP-77, CP-79 | bloqueada (nivel 3, campaña autorizada, U10; `permitir … campana` → BLOQUEADO) |
| C5 | Recordatorio según el ritmo de cada cliente | — (`obs_ritmo` no se crea) | CP-80 | bloqueada (nivel 3; además no hay vía para escribir `obs_ritmo`) |
| C6 | Un mensaje dentro de 24 h si dejó un pedido a medias | — | CP-86 (caso invertido) | descartada (R-15: el BVA no envía nada no solicitado; L-66) |
| C7 | Cliente de negocio con vendedor asignado y lista recurrente | `diseno/flujos.json:97`, `:163` (equipo de ventas institucionales) | CP-45; E2E-18 | cubierta (ruta y equipo); vendedor fijo y lista recurrente: decisión del negocio (B-4) |
| C8 | Captar permiso con QR en caja, domicilio y anuncios, con origen | `permiso_origen` desde `bva_origen` (`diseno/flujos.json:60`, BVA-RESPUESTA-PREGUNTA paso 6c) | CP-87 | bloqueada en parte: se registra «anuncio» (con `last_ctwa`/`last_ad`) o «chat»; «qr_caja» **no se puede detectar** hasta que el negocio defina un enlace con referencia (decisión del negocio y U10; Q-14). Captar con QR en caja o en el domicilio sigue bloqueado |
| D1 | SIESA: compras por cliente → campos `ver_` | `diseno/integraciones.md:42` | — | bloqueada (U6, U17, llave de cliente, nivel 3) |
| D2 | Precio y existencia por solicitud externa | `diseno/integraciones.md:42` | — | bloqueada (fuente del catálogo, U6, U17) |
| D3 | Alertas a alistadores y vendedores por n8n | `diseno/integraciones.md:42` | — | bloqueada (canal de alerta, H22) |
| D4 | Medición propia con n8n | `diseno/integraciones.md:42`; `diseno/medicion.md:21` | — | bloqueada (H22; solicitud externa por comprobar) |

## 2. Textos T1-T16 del plan

| Id | Texto | Dónde queda | Caso | Estado |
|---|---|---|---|---|
| T1 | Acuse de un pedido o lista | Respuesta del agente (`diseno/prompts.md:112`, resumen) y M-ACUSE-SIN-IA (`diseno/mensajes.md` §3) | CP-08, CP-11 | cubierta |
| T2 | Fuera de horario | M-FUERA (`diseno/mensajes.md:24`) | CP-14 | cubierta |
| T3 | Petición de asesor | M-PASO-ASESOR y M-PASO-ASESOR-CORTO (`diseno/mensajes.md:39`) | CP-28 | cubierta |
| T4 | Pregunta de sede | Regla 8 del agente y M-SEDE-PREGUNTA (`diseno/mensajes.md:75`) | CP-13, CP-51 | cubierta |
| T5 | Pregunta de modalidad con botones | La hace el agente en texto (regla 8, `diseno/prompts.md:110`) | CP-21, CP-22 | cubierta (sin botones mientras H-08 no se compruebe) |
| T6 | ¿Acepta sustitutos? | — | — | descartada (el agente lo anota solo si el cliente lo dice; preguntarlo sería otra pregunta no del pedido, L-69; el asesor pregunta ante un faltante con RG-SUSTITUTO) |
| T7 | Resumen para el asesor | P-RESUMEN (`diseno/prompts.md:171`) | CP-31 | cubierta |
| T8 | Confirmación del asesor | RG-CONFIRMACION (`diseno/mensajes.md:110`) | CP-83 | cubierta |
| T9 | Permiso para ofertas | M-PERMISO-OFERTAS (`diseno/mensajes.md:86`; `diseno/flujos.json:230`) | CP-75, CP-87 | **añadida en v1.3** (sin promesa de envío ni de frecuencia: se quitó «como máximo una por semana», Q-06; apagada por `bot_permiso_ofertas_activo` hasta las decisiones 6 y 14 de `propuesta.md` §9) |
| T10 | Baja | M-BAJA (`diseno/mensajes.md:77`) | CP-46 | cubierta |
| T11 a/b | «Lo de siempre» y permiso para guardar | M-LO-DE-SIEMPRE, M-GUARDAR-LISTA (`diseno/mensajes.md:16`, `:82`) | CP-42, CP-58, CP-61 | cubierta |
| T12 | Satisfacción | RG-SATISFACCION (`diseno/mensajes.md:113`) | CP-78 | **añadida en v1.3** (lo envía el asesor) |
| T13 | Recompra (plantilla de Marketing) | `diseno/plantillas-whatsapp.md:21` | CP-79, CP-80 | bloqueada (nivel 3, permiso, plantilla aprobada) |
| T14 | Oferta por categoría (plantilla de Marketing) | `diseno/plantillas-whatsapp.md:21` | CP-77, CP-79 | bloqueada (ídem) |
| T15 | Cliente de negocio | M-PASO-NEGOCIO (`diseno/mensajes.md:43`) | CP-45 | cubierta |
| T16 | Mensajes que no son de clientes | BVA-RUTAS-FIJAS (`diseno/flujos.json:81`); M-VACANTE, M-PROVEEDOR (`diseno/mensajes.md:68`, `:71`) | CP-16, CP-39; E2E-25 | cubierta |

## 3. Ficha del cliente y conocimiento del cliente (`cambios/perfil-cliente.md`)

| Recomendación | Dónde queda | Caso | Estado |
|---|---|---|---|
| Regla 1 · Lista cerrada | `diseno/prompts.md:193` (P-PERFIL); `diseno/campos-etiquetas-embudo.md:49` | CP-43 | cubierta |
| Regla 2 · Origen en el nombre (`decl_`, `obs_`, `ver_`, más `pref_`) | `diseno/campos-etiquetas-embudo.md:49` | — (revisión) | cubierta |
| Regla 3 · Una pregunta por conversación, incluidas las de permiso | `diseno/personalizacion.md:63` | CP-44 | cubierta |
| Regla 4 · Nada sensible | `diseno/prompts.md:107` (regla 5), `:193` | CP-38, CP-43, CP-56 | cubierta |
| Regla 5 · Último pedido solo con permiso y nunca al saludar | `diseno/flujos.json:203`; `diseno/mensajes.md:16` | CP-42, CP-76 | cubierta |
| Regla 6 · El cliente pide borrar su ficha o que no le escriban | Baja: `diseno/flujos.json:87`. Borrar o corregir datos: regla 16 del agente → asesor (`diseno/prompts.md:118`, v1.3) | CP-46, CP-99 | baja cubierta; **supresión añadida en v1.3 como traspaso**; el procedimiento real de supresión queda bloqueado por la decisión 7 |
| Regla 7 · No publicar sin la decisión de tratamiento de datos | `propuesta.md` §8 | — | cubierta (puerta de publicación) |
| Preferencias de trato, estilo, formato y contacto | `diseno/personalizacion.md:15`, `:34` | CP-49, CP-59, CP-73, CP-97, CP-98; E2E-28 | cubierta (oportunidad por validar) |
| Campos `ver_` (compras de SIESA) | `diseno/campos-etiquetas-embudo.md:49` | — | bloqueada (D1) |
| `obs_ritmo`, `contacto_ultimo_envio`, `ofertas_sin_respuesta`, `obs_ultima_satisfaccion` | `diseno/campos-etiquetas-embudo.md:71` | — | descartada en v1.3 (sin envíos ni encuesta automática; se retoman en la fase 3) |
| Segmentos para ofertas (§4 de la ficha) | `diseno/personalizacion.md:53` | CP-77 | bloqueada (fase 3, nivel 3; N-08 del plan ya recogido en L-67) |

## 4. Los 37 casos del plan y su equivalente en el BVA

| PM | Equivalente | Estado | PM | Equivalente | Estado |
|---|---|---|---|---|---|
| PM-01 | CP-08; E2E-01 | existente | PM-20 | CP-36; E2E-15 | existente |
| PM-02 | CP-28 | existente | PM-21 | CP-37; E2E-17 | existente |
| PM-03 | CP-01; E2E-14 | existente | PM-22 | **CP-79** | nuevo (v1.3) |
| PM-04 | CP-03; E2E-26 | existente | PM-23 | **CP-80** | nuevo (v1.3) |
| PM-05 | CP-14 | existente | PM-24 | **CP-81** | nuevo (v1.3) |
| PM-06 | CP-04; E2E-09 | existente | PM-25 | CP-02 | existente |
| PM-07 | CP-16; E2E-10 | existente | PM-26 | E2E-07 | existente |
| PM-08 | CP-51 | existente | PM-27 | **CP-77** | nuevo (no ejecutable en v1.3) |
| PM-09 | CP-18; E2E-05 | existente | PM-28 | **CP-82** | nuevo (v1.3) |
| PM-10 | CP-45; E2E-18 | existente | PM-29 | E2E-04 | existente |
| PM-11 | CP-22, CP-44 | existente | PM-30 | **CP-83** | nuevo (v1.3) |
| PM-12 | CP-43, CP-56 | existente | PM-31 | CP-31 | existente |
| PM-13 | **CP-74** | nuevo (v1.3) | PM-32 | **CP-84** | nuevo (v1.3) |
| PM-14 | **CP-75** | nuevo (v1.3) | PM-33 | **CP-85** | nuevo (v1.3) |
| PM-15 | CP-46; E2E-27 | existente | PM-34 | **CP-86** | nuevo, caso invertido (C6 descartada) |
| PM-16 | CP-42, CP-58 | existente | PM-35 | CP-45 | existente (T15 en cada contacto de negocio, no solo el primero) |
| PM-17 | **CP-76** | nuevo (v1.3) | PM-36 | **CP-87** | nuevo (v1.3) |
| PM-18 | **CP-77** | nuevo (no ejecutable en v1.3) | PM-37 | **CP-76** | nuevo (v1.3) |
| PM-19 | **CP-78** | nuevo (v1.3) | | | |

Resumen: 22 casos del plan ya tenían equivalente; 15 pasan a `casos-prueba.json` como CP-74 a CP-87 (PM-17 y PM-37 comparten CP-76; PM-18 y PM-27 comparten CP-77).

## 5. Hallazgos de la evaluación del plan (`evaluaciones/2026-11-16-plan-mejora/resultado-3.json`, 19 bajos)

Los 19 están en `lecciones-aprendidas.md:94-112` (L-57 a L-75), cada uno con su regla y su caso. Estado: **cubiertos** los 19 en el diseño del BVA; N-06, N-07, N-08 y N-10 lo están porque el BVA no envía nada no solicitado (sin envíos, el tope y los segmentos no aplican hasta la fase 3).

## 6. Hallazgos de auditoría

### 6.1 Consolidado de 200 conversaciones (C-1 a C-17)

| Hallazgo | Lección (regla y fuente) | Caso | Estado |
|---|---|---|---|
| C-1 El bot saluda y deriva | `lecciones-aprendidas.md:18` (L-01) | E2E-01, E2E-02 | cubierta |
| C-2 Respuesta genérica ante peticiones | `:19` (L-02), `:20` (L-03) | CP-08, CP-11; E2E-14 | cubierta |
| C-3 Respuestas duplicadas | `:21` (L-04), `:22` (L-05) | CP-01, CP-05, CP-54 | cubierta |
| C-4 Fuera de horario no recoge; sin seguimiento | `:24` (L-07), `:25` (L-08) | CP-14, CP-63; E2E-07 | cubierta |
| C-5 Aviso activo dentro del horario; tapa vacantes | `:26` (L-09), `:28` (L-11) | CP-04, CP-16 | cubierta |
| C-6 Horarios contradictorios | `:30` (L-13) | CP-12, CP-64 | cubierta en el diseño; horarios leídos en la configuración (`auditorias/2026-11-20-lectura-horarios-inicial.md:17-31`); vigencia por confirmar con el negocio, y el cierre del chat no coincide con la regla de corte |
| C-7 Sedes no listadas | `:31` (L-14) | CP-13, CP-90; E2E-23 | cubierta en el diseño; 11 sedes leídas en la configuración (`auditorias/2026-11-20-lectura-horarios-inicial.md:17-31`), con Mayales y Esperanza; vigencia y equivalencias de nombres por confirmar |
| C-8 Inventario repartido, derivación a otras sedes | `:32` (L-15) | E2E-23 | cubierta |
| C-9 Faltantes, alternativa solo a veces | `:33` (L-16) | CP-85; E2E-19 | cubierta |
| C-10 Tarifa de domicilio variable | `:34` (L-17) | CP-19; E2E-06 | cubierta en el diseño (no promete); tarifa real bloqueada (negocio) |
| C-11 Pagos y medios | `:35` (L-18) | CP-34; E2E-16, E2E-21 | cubierta; medios por modalidad bloqueados (negocio) |
| C-12 Negocios sin ruta | `:36` (L-19) | CP-45; E2E-18 | cubierta |
| C-13 Datos personales por chat | `:37` (L-20) | CP-37, CP-38, CP-56 | cubierta |
| C-14 Mensajes que no son de clientes | `:38` (L-21) | CP-39; E2E-25 | cubierta |
| C-15 Cierres incoherentes | `:39` (L-22) | CP-24 | cubierta |
| C-16 Otros canales o áreas toman pedidos | `:40` (L-23) | — | bloqueada (U3, decisión del negocio) |
| C-17 Lo que funciona | `:41` (L-24) | E2E-02, E2E-07 | cubierta (se conserva) |

### 6.2 Muestra de 20 (H-C1 a H-C14)

H-C1, H-C1b (horario dado sin fuente) → L-13 (`:30`), CP-12, cubierta · H-C2 (cambio de turno sin traspaso) → L-25 (`:42`), CP-31, cubierta · H-C3 (fuera de horario) → L-07 (`:24`), CP-14, cubierta · H-C4 (respuestas defectuosas) → L-02/L-03/L-04 (`:19-21`), cubierta · H-C5 (cobro del domicilio) → L-17 (`:34`), cubierta · H-C6 (fricción de pago) → L-18 (`:35`), cubierta · H-C7 (consultas sin intento de cierre) → L-28 (`:45`), CP-18, cubierta · H-C8 (cotización a otra sede) → L-15 (`:32`), cubierta · H-C9 (preguntas sin respuesta antes del cierre) → L-29 (`:46`), cubierta · H-C10 (recurrentes sin trato diferenciado) → L-26 (`:43`), CP-58, E2E-02, E2E-29, cubierta · H-C11 (Instagram sin respuesta) → L-27 (`:44`), CP-52, cubierta en el diseño (sin probar: canal de producción) · H-C12 (reclamo de calidad sin cierre) → L-99 (`:146`), CP-29, cubierta · H-C13 (dos nombres comerciales) → L-30 (`:47`), bloqueada (nombre comercial: decisión del negocio, supuesto S6) · H-C14 (positivo) → L-24, cubierta.

### 6.3 Bloques 2 a 10 (B2-1 a B10-13)

Cada hallazgo de bloque está citado en la lección que lo cubre: respuesta genérica (L-02, `:19`), duplicados (L-04, `:21`), fuera de horario y vacantes tapadas (L-07, L-11, L-12; `:24`, `:28`, `:29`), horarios y sedes (L-13, L-14; `:30-31`), inventario y faltantes (L-15, L-16; `:32-33`), tarifa y pagos (L-17, L-18; `:34-35`), negocios (L-19), datos personales (L-20), mensajes ajenos y sospechosos (L-21), cierres incoherentes (L-22), otros canales (L-23, bloqueada), positivos (L-24), espera (L-25), preguntas sin respuesta (L-29), consulta tratada como pedido (L-31), petición de asesor sin confirmación (L-32), IA sin dato útil (L-33), adjuntos ilegibles (L-34), precios y promociones (L-35), pedido preparado sin confirmación (L-36). Estado: **cubiertos** todos salvo los de otros canales (B7-5, B9-9: bloqueados, U3) y los que dependen de datos del negocio (horarios, sedes, tarifa, pagos, catálogo: diseño cubierto, datos bloqueados).

### 6.4 Auditoría técnica y recorrido (H1-H15, L1)

| Hallazgo | Lección | Estado |
|---|---|---|
| H1 Agente de tienda en línea | L-37 (`:59`) | cubierta (agente propio) |
| H2 Sin paso a humano | L-38 (`:60`) | cubierta |
| H3 Agente predeterminado genérico | L-39 (`:61`) | bloqueada (al publicar: IA global y agente, decisión de Henry) |
| H4 Festivos a mano | L-40 (`:62`) | cubierta en el diseño (`bot_festivos`); lista y responsable: negocio |
| H5 Configuración duplicada | L-41 (`:63`) | bloqueada (inventario y archivo, A9, nivel 3) |
| H6 Grok con xAI inactiva | L-42 (`:64`) | cubierta (un solo proveedor) |
| H7 Rama de prueba en producción | L-43 (`:65`) | cubierta (el BVA no la usa); limpiarla: Henry |
| H8 12 reglas inactivas | L-44 (`:66`) | cubierta (sin disparadores; revisión previa a cada sesión) |
| H9 Retraso de 15 s | L-45 (`:67`) | cubierta en el diseño; la comparativa 15/30 s solo con la entrada real (riesgo N-09, `propuesta.md:173`) |
| H10, H11 Variables de plantilla y fuente del catálogo | L-46 (`:68`) | cubierta (no las usa); fuente del catálogo bloqueada (D2) |
| H12 «1 a 5 días hábiles» | L-46 (`:68`) | cubierta (no promete tiempos) |
| H13 Horario único | L-13 (`:30`) | cubierta en el diseño; datos leídos en la configuración el 2026-11-20 (`auditorias/2026-11-20-lectura-horarios-inicial.md:17-31`), vigencia por confirmar |
| H15 Archivo automático fuera de horario | L-47 (`:69`) | cubierta |
| L1 Flujo protegido | L-50 (`:72`) | cubierta (no depende) |

### 6.5 Lectura V-1 a V-6, auditoría sintética, F0 e informes

- Causas de la lectura V-1 a V-6 (esperas sin caducidad, bienvenida sin condición, rama B sin contador, aviso repetido, archivo, derivación silenciosa, conv-0036): L-03, L-05, L-10, L-11, L-33, L-47, L-48, L-49 (`lecciones-aprendidas.md:20-28`, `:50`, `:69-71`). **Cubiertas.**
- Auditoría sintética (X1-X4, M2-M5): L-98 a L-102 (`:145-149`). **Cubiertas.**
- F0 (tiempos, 61 % humano, series que empiezan tarde, canales): L-51 a L-54 (`:78-81`). Cubiertas como **indicadores** (`diseno/medicion.md:21`); las metas quedan **bloqueadas** hasta la línea base (censo de la vía B sin hacer).
- Informes (Key expuesta, conversación ajena): L-55, L-56 (`:87-88`). Cubiertos en el diseño y en el plan de sandbox; la rotación de la Key y la aprobación de las medidas de la bandeja son **decisiones de Henry**.

## 7. Recuento

| Grupo | Total | Cubiertas | Añadidas en v1.3 | Descartadas | Bloqueadas |
|---|---|---|---|---|---|
| Acciones del plan (§1) | 28 | 15 (B4 y C7 con una parte que decide el negocio) | 3 (B5, B7, C3) | 1 (C6) | 9 (A9, B6, C4, C5, C8, D1, D2, D3, D4) |
| Textos T1-T16 (§2) | 16 | 11 | 2 (T9, T12) | 1 (T6) | 2 (T13, T14) |
| Ficha y conocimiento del cliente (§3) | 11 | 7 | 1 (supresión como traspaso, regla 6) | 1 (campos de envíos y encuesta) | 2 (`ver_`, segmentos) |
| Casos del plan (§4) | 37 | 22 con equivalente | 15 (CP-74 a CP-87) | — | — |
| Evaluación del plan (§5) | 19 | 19 | — | — | — |
| Consolidado C-1 a C-17 (§6.1) | 17 | 16 | — | — | 1 (C-16) |
| Muestra H-C1 a H-C14 (§6.2) | 15 | 14 | — | — | 1 (H-C13) |
| Técnica y recorrido (§6.4) | 14 | 12 | — | — | 2 (H3, H5) |

**Bloqueadas por decisión de Henry o del negocio, o por accesos**: A9 y H5 (inventario y archivo, nivel 3), H3 (IA global y agente predeterminado al publicar), B6 (hoja de Google), C4, C5, T13, T14 y segmentos (envíos: nivel 3, U10 y campaña autorizada), C8 (QR y anuncios), D1-D4 y `ver_` (SIESA y n8n), C-16 (otros canales, decisión U3 citada en L-23), H-C13 (nombre comercial). Además, los datos del negocio que el diseño ya contempla pero que el bot no puede afirmar sin ellos: horarios y sedes (leídos en la configuración el 2026-11-20; falta confirmar vigencia y festivos), tarifa, medios de pago, catálogo, promociones y categorías sensibles (`propuesta.md` §9).
