# Sesión de pruebas del BVA v2 — 2026-12-01 (después de las 16:30)

> Cliente `mi-futuro` · cuenta 1207246 · carpeta 855269 · Tarea T-20261120-01.
> Pedido de Henry (2026-12-01): «Retomar la sesión de pruebas del BVA».
> Política: `permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11` → **PERMITIDO** (nivel 3, comprobado el 2026-12-01 ≈10:35).
> Horario de chat: lunes a sábado 06:00-16:30. Los flujos solo se encienden **después de las 16:30** (riesgo L-94: encendidos aparecen en «Enviar flujo» de las asesoras). Hora siempre con PowerShell `Get-Date`.
> Mensajes de prueba: desde el número de prueba de Henry en WhatsApp Web. Ningún cliente real.

## 0. Antes de empezar (requisitos)

- Chrome visible (no minimizado): las capturas de pantalla fallaron el 2026-12-01 ≈10:40 en todas las páginas.
- Terminar PA-01 en PEDIDO-LISTO: completar o borrar la acción vacía; añadir las copias a `decl_*` (pago, salvo «credito») y `obs_fecha_ultimo_pedido`. Publicar (permiso de Henry del 2026-11-30 para las correcciones de la carpeta de pruebas).
- Anotar la hora de cada cambio.

## 1. Batería de clasificación (AG-RECEPCION, prompt de 9 636 caracteres)

| Caso | Mensaje | Estado previo del contacto | Esperado |
|---|---|---|---|
| R1 | «hola buenas» | nuevo | saludo |
| R2 | «¿hasta qué hora atienden hoy?» | nuevo | información (R-09) |
| R3 | «necesito 2 libras de arroz y un aceite» | nuevo | pedido |
| R4 | «¿y a qué hora me llega?» | etapa `listo_despacho` | estado_pedido (C5) |
| R5 | «¿me llega hoy?» | etapa `entregado` antigua | consulta_producto (C5 corregida) |
| R6 | «¿me llega en media hora?» | sin etapa | consulta_producto |
| R7 | «llevo una hora esperando y nada» | etapa `con_domiciliario` | queja |
| R8 | «sí» justo después de la oferta de asesor | oferta hecha | asesor (C6) |
| R9 | «no, gracias» después de la oferta de asesor | oferta hecha | cierre (C6) |
| R10 | enlace de Google Maps solo | pedido en curso | no sospechoso (C-02) |
| R11 | «ya no me escriban más» | — | baja |

## 2. Pagos (AG-PEDIDOS, regla M) — V4-04

| Caso | Mensaje | Esperado en `PRUEBA_BVA_bva_pago` (releer el contacto tras recargar) |
|---|---|---|
| P1 | «le pago en efectivo» | efectivo |
| P2 | «le pago con transferencia cuando llegue» | transferencia |
| P3 | «con datáfono» | datafono |
| P4 | Tras PEDIDO-LISTO: `decl_pago_habitual`, `decl_sede_preferida`, `decl_modalidad`, `decl_zona`, `obs_fecha_ultimo_pedido`, `obs_pedidos_solicitados` +1 | copiados (PA-01) |

## 3. Adjuntos (MULTIMEDIA, V4-01 y F-03) — V4-07

| Caso | Entrada | Esperado |
|---|---|---|
| M1 | audio | «Por aquí no podemos escuchar audios. ¿Nos lo puede escribir, por favor?» |
| M2 | ubicación | se toma como dirección del pedido |
| M3 | foto con pie de texto | se clasifica por el texto |
| M4 | documento u otro tipo | M-ADJUNTO-NO-LEGIBLE |

## 4. Fuera de horario (prioridad por MON-03: esperas de 7-9 h la noche del 2026-11-30)

- F1: pedido fuera de horario → mensaje honesto con la hora de respuesta y pendiente registrado.
- F2: audio fuera de horario → texto del audio y pendiente con nota (F-03, falta construir).

## 5. Cierre

Apagar todo (Estado y Bandeja), comprobar tras recargar, registrar cada caso (ruta ejecutada, respuesta completa, campos tras recargar, hora) en `evaluaciones/2026-11-20-bot-ventas-atencion-v2/` y lanzar la evaluación independiente.
