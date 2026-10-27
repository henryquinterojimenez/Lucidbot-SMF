# 3. Cómo recargar créditos

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=Q7XefgFQWIg |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-07-11 · 1:46 |
| Tarea | T-20261027-21 (ronda R-20261027-03) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 81 segmentos del subtítulo crudo, fusionados en 3 bloques; en `estudio-videos/cache/`). El último segmento es [01:43]; el video dura 1:46. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con errores. El producto sale como «los boys», «losbot» y «luitbot»; se entiende que habla de Lucid Voice (interpretación: es el 3.º de la serie numerada de Lucid Voice, está incrustado en el artículo 11828347 y habla de clonaciones y audios). El último segmento solo dice «No, no, no, no, no, no, no, no.», sin relación con lo anterior (interpretación: probablemente ruido o música mal transcritos). No da precios. Contenido de julio de 2025 |

## Qué explica (según el audio)
- **[00:04-00:49] Recarga**: muestra cómo se recarga y cómo se ven los consumos. Se entra en «recargar créditos». Advierte que la recarga «actualmente no se encuentra en automático», así que hay que estar pendiente del saldo (paráfrasis). Se elige pagar en «divisas colombiana o estadounidense», se ponen los datos de la tarjeta de crédito, se paga y se pulsa finalizar tras el mensaje de pago exitoso (paráfrasis).
- **[00:49-01:36] Pagos y consumos**: en pagos se ven los créditos aplicados y el valor. En consumos aparecen los de la plataforma y los del producto de voz: qué textos se convirtieron en audio y cuántos créditos gastó cada uno (paráfrasis). Resume que así se ven los pagos y el uso de «todas las eh clonaciones» (cita parcial).
- **[01:36-01:46] Límite del historial**: en el uso «aparecerán hasta 300 las 300 últimas» (cita parcial) solicitudes.

## Pendiente de revisión visual
Dónde está «recargar créditos» (si es en el panel de Lucid Voice o en el de LucidBot), los montos o paquetes disponibles, y las columnas de las tablas de pagos y consumos. Si existe ya una recarga automática (el audio dice que en julio de 2025 no).

## Relación con la documentación
- 11828347 "Integración - Lucid Voice" (R2-38; Parcialmente revisada según `cobertura-2026-10-27.md`): entre sus encabezados está "Recarga" y este video es uno de sus 6 videos incrustados. El artículo no tiene texto con el que contrastar el audio. La cobertura señala que el artículo dice que no hay prueba gratuita y que el costo es de 44 dólares, sin aclarar a qué se refiere; el video no menciona precios.
- No es el mismo tema que la recarga de créditos de OpenAI descrita en `sintesis-plataforma-api-crm.md` (catálogo de errores R1-13: la integración con OpenAI usa el saldo de OpenAI del propio cliente). El video habla de créditos del producto de voz (interpretación por el contexto del audio).

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Si el bot usa Lucid Voice, preguntar quién vigila el saldo, porque según el audio la recarga no era automática.
- El historial de consumos solo guarda las últimas 300 solicitudes; para medir consumo en el tiempo habría que exportarlo o anotarlo con frecuencia.
- Junto con el video 6 de la serie (dnEGRKfAzCg), un saldo agotado haría que el bot respondiera en texto en lugar de audio; revisar ese cambio en conversaciones como señal.
- Nada de esto está comprobado en una cuenta real.
