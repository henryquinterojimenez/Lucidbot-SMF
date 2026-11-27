# Medición: línea base e indicadores del primer mes (BVA v2.0)

> **v2.0 (2026-11-20)**: se conservan los indicadores I-01 a I-17 de la v1.3.1. Se añaden los de §6, propios de los agentes.

> Estado: **propuesto**. Ninguna meta numérica: no hay línea base definitiva (la auditoría trimestral está en F2) ni fuente de compras verificadas (`propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:50`). Las metas se fijan después de la línea base.
> Trampas de los datos del panel: mes parcial, series que empiezan tarde, ceros por fallo, promedios en tiempo calendario, «archivada no es resuelta» (`docs/guia-auditoria-gerencial-chatbot.md:73-81`).

## 1. Línea base disponible hoy (de contraste, no resultados)

| Dato | Valor | Fuente y alcance |
|---|---|---|
| Resueltas solo por el bot | 6 de 200 (3 %), todas vacantes | Muestra de octubre, no representativa (`auditorias/2026-10-31-consolidado-200.md:33-38`, `:47`) |
| Respuesta genérica ante petición explícita | 45 de 200 (22,5 %) | Ídem `:48` |
| Solicitudes fuera de horario sin seguimiento observado | 21 de 40 | Ídem `:50`, `:58-60` |
| Posible oportunidad de venta perdida | 24 de 120 (bloques 5-10) | Ídem `:53`; no se extrapola |
| Tiempo de respuesta / primera respuesta | «6d 0h» / «4h 16m» en 7 días | Una lectura, sin confirmar (`auditorias/2026-11/HANDOFF.md:34`) |
| Mensajes humanos | 61,0 % del historial | `auditorias/2026-11/evidencia/F0-periodo-2026-11-15.md:33` |
| Movidas a humano | 704 (sep), 736 (oct) | Ídem `:25-26` |
| Contactos nuevos al mes | 205-209 (ago-oct) | Ídem `:24-26` |

La línea base definitiva sale del censo de la auditoría trimestral (vía B), con el mismo periodo agosto-octubre de 2026.

## 2. Indicadores del primer mes tras publicar (cada uno con su campo y su método)

| Id | Indicador | Cómo se calcula | Campo o fuente | Hipótesis (L-75) | Ventana |
|---|---|---|---|---|---|
| I-01 | Respuestas genéricas ante petición explícita | Muestra de 50 conversaciones con `bva-atendido` revisada con la misma rúbrica de la auditoría | Conversaciones (requiere la decisión de datos) | Baja frente a 22,5 % porque la frase genérica no existe en el diseño | Semanas 2 y 4 |
| I-02 | Pedidos que llegan al asesor con productos, modalidad y barrio o sede | Tarjetas o notas con `bva_falta` vacío o solo «pago» / total de `pedido-solicitado` | `bva_falta`, etiqueta | Sube: el agente pide los datos mínimos | Semanal |
| I-03 | Tiempo hasta la primera respuesta (bot) | Reportes del panel, primera respuesta | Panel (tiempo calendario) | Baja: el bot acusa en el mismo turno | Semanal |
| I-04 | Tiempo hasta la primera respuesta de un asesor tras el traspaso | `GET /inbox/admins/replies` (API-04, documentada, no usada) o muestra manual | API o muestra | Sin hipótesis de mejora: depende del equipo; se mide para no culpar al bot | Semanal |
| I-05 | Solicitudes fuera de horario retomadas al abrir | `pendiente-apertura` puestas en la noche y quitadas, con mensaje del asesor, antes de X h de la apertura | Etiqueta + muestra | Sube frente a 19 de 40 | Diario la primera semana |
| I-06 | Mensajes del asesor por pedido | Muestra de 30 pedidos | Conversaciones | Baja: el asesor solo confirma | Semana 4 |
| I-07 | Bienvenidas duplicadas y avisos fuera de horario dentro del horario | Muestra; búsqueda de M-BIENVENIDA y M-FUERA por conversación | Conversaciones | 0 en dentro de horario | Semanal |
| I-08 | Avisos fuera de horario por conversación y noche | Muestra | Conversaciones | ≤ 1 por 6 h por diseño | Semanal |
| I-09 | Conversión `interes` → `pedido_solicitado` | Contactos con intención consulta_producto que luego tienen `pedido-solicitado` | Campos y etiquetas | Se mide; no hay base anterior | Mensual |
| I-10 | Traspasos por motivo | Recuento de `bva_motivo_paso` | Campo | Se usa para ajustar el agente (riesgo R5 del borrador: demasiado cauteloso) | Semanal |
| I-11 | Errores de clasificación | 30 conversaciones revisadas a mano frente a `bva_intencion` | Campo + muestra | Se acepta un umbral que fije Henry | Semanas 1 y 4 |
| I-12 | Fallos de IA | Ramas «Fallo» ejecutadas (registro de errores, REP-04) | Panel | Cercano a 0 | Semanal |
| I-13 | Gasto de IA | Consumo en la cuenta de OpenAI (lo mira Henry) | Proveedor | Dentro del tope que fije Henry | Semanal |
| I-14 | Quejas y pasos por queja | Etiqueta `queja` | Etiqueta | Se mide | Semanal |
| I-15 | Datos en el campo equivocado | Revisión de 30 fichas | Campos | 0 datos sensibles | Semana 2 |
| I-16 | Conversaciones que se quedan en modo humano sin cierre (v1.1, D-01) | Contactos con `bva-entro-modo-humano` y `bva_estado_conv` ≠ cerrada cuyo último mensaje del cliente lleva más de 24 h sin respuesta de un asesor | Etiqueta + campos + muestra | Cercano a 0 si el equipo usa BVA-CERRAR; si no, se revisa el procedimiento o el enlace con «Cerrar» | Diario la primera semana |
| I-17 | Mensajes del bot por turno (v1.1, D-04) | Muestra; turnos con más de un mensaje del bot | Conversaciones | 0 | Semanal |

`bva-atendido` se pone después de descartar los mensajes sospechosos y no la reciben las conversaciones que entran en modo humano; estas se cuentan aparte con `bva-entro-modo-humano` (D-20).

**Ventas**: el indicador de ventas es `pedido_solicitado` (bot) y, por separado, lo que el asesor marque en el tablero. La compra verificada solo existirá con SIESA (D1). Las tres etapas se reportan por separado (`docs/modelo-comercial.md:32`).

## 3. Cómo se decide si v1 funciona

- **Antes de publicar**: todos los casos críticos de `../casos-prueba.json` y los escenarios de `../e2e/escenarios.json` aprobados por la evaluación independiente, con la ejecución en la carpeta de pruebas de lo que sea ejecutable y la entrada automática (C-13) probada o aceptada por escrito por Henry.
- **Tras publicar, regla de reversión**: cualquier afirmación de precio, pago o entrega no confirmada, un aviso fuera de horario dentro del horario, un cliente sin respuesta por fallo del flujo o un dato sensible guardado → volver el respaldo a «Inicial» y revisar (ver `../propuesta.md` §7).
- **Datos reales**: medir con conversaciones reales exige la decisión de tratamiento de datos (decisión 7 del plan; E9/U20). Mientras tanto solo se usan recuentos del panel.

## 6. Indicadores nuevos de la v2.0 (agentes)

| Id | Qué | Cómo | Fuente | Umbral de alarma (sin meta) |
|---|---|---|---|---|
| I-18 | Turnos en que el agente contestó sin función o la acción falló | `bva_motivo_paso` = ia_sin_funcion (salida «Éxito» de la acción) o fallo_ia (salida «Fallo»), BVA-AGENTE paso 3; esas salidas solo existen si el agente no invocó función (comprobado el 2026-11-22) | Nota del traspaso y registro de errores del contacto | Más de 1 de cada 50 turnos: revisar el prompt o volver al esquema v1.3.1 para ese agente |
| I-19 | Funciones mal invocadas | PEDIDO_LISTO sin resumen confirmado (BVA-PEDIDO-LISTO paso 2); datos en el campo equivocado en 30 fichas | Campos | Cualquier caso: revisar la descripción de la función |
| I-20 | Respuestas de agentes bloqueadas por precio o tiempo (AG-INFO, AG-POSTVENTA y AG-PEDIDOS) | `flujos.json` convenciones «salvaguarda_de_texto» (BVA-RESPONDER paso 2, BVA-CONTINUAR paso 4, BVA-PEDIDO-LISTO paso 4), etiqueta `revisar-mensaje` | Etiqueta | Cualquier caso: revisar el archivo y el prompt |
| I-21 | Respuestas de información que no coinciden con el archivo | 30 respuestas de AG-INFO revisadas a mano frente a `base-conocimiento.md` | Muestra | Cualquier dato inventado: parar AG-INFO y volver a los mensajes fijos |
| I-22 | Coste de IA por conversación atendida | Consumo de OpenAI (Henry) ÷ conversaciones con `bva-atendido` | Proveedor | Sin tope en la plataforma: Henry fija el umbral |
| I-23 | Tiempo entre etapas del pedido | `bva_etapa_fecha` por etapa | Campos | Solo seguimiento |
| I-24 | Preguntas de estado contestadas por AG-POSTVENTA sin pasar a asesor | Motivo `estado_pedido` frente a respuestas de AG-POSTVENTA | Campos | Solo seguimiento |
