# Trasnochón: plan de oleadas (ruta C, difusión nativa de LucidBot)

Decisión de Henry (2026-11-29): audiencia ≤ 365 días sin «Retransmisiones falló» = **2.468**; los > 365 días quedan fuera. Todas las oleadas excluyen `no_promociones` y cualquier otra etiqueta de baja. La única que existe hoy es «Cliente no interesado», con 0 contactos (contador, 2026-11-29 ~02:10).

Cada oleada la lanza Henry. Antes de liberar la siguiente se leen los resultados de la anterior.

## Filtros comunes a todas las oleadas

En «Mensajes masivos → WhatsApp → Plantilla de Mensaje», mensaje = flujo `[CAMPAÑA] Trasnochón SN · Envío`, condición «Todas las condiciones siguientes»:

1. «Retransmisiones falló» **No Es** → marcar las 16 difusiones anteriores (Encuesta_Universitaria ×8, ruteo_sedes_compra ×4, gran_50tazo_fruver ×4).
2. «Etiquetas» **No Es** `no_promociones`. Hay que crearla antes de la O1.
3. «Etiquetas» **No Es** `Cliente no interesado`.
4. «Blocked» **Es** «No».
4b. «Etiquetas» **No Es** `trasnochon_sn_enviado` (la pone el flujo Envío y ya la tiene Jaime, [TEL…2501]).
5. Desde la O2: «Retransmisiones enviada» **No Es** → todas las oleadas anteriores del Trasnochón. Esto evita repetir contactos.

**No usar «En el Intervalo»** (en el contador no filtra). Los tramos se arman con dos condiciones:
- «Última interacción (hace unos minutos)» **Mayor que** A;
- **Menor o Igual A** B.

| Días | Minutos |
|---|---|
| 30 | 43.200 |
| 90 | 129.600 |
| 140 | 201.600 |
| 365 | 525.600 |

Antes de «Enviar», el contador «Receptores» debe dar más o menos el tamaño de la tabla. Si no, no envíe y avíseme.

## Disyuntor manual (lectura 2 h después de cada oleada)

Se lee en «Mensajes masivos» (fila de la oleada) y en el WhatsApp Manager.

| Señal | Acción |
|---|---|
| Calidad del número en amarillo | No liberar la siguiente; revisar juntos |
| Calidad en rojo o plantilla en pausa | Parar la campaña |
| «Fallo» > 10 % de la oleada | No liberar; revisar el registro de errores |
| Contactos nuevos con `no_promociones` > 2 % de los entregados | No liberar; revisar juntos |

El panel no separa los fallos por código (131049, 131026…). Por eso el umbral de fallos es global.

## Versión A: límite de 2.000 destinatarios cada 24 h

Tope de trabajo: **1.800 en cualquier ventana de 24 h** (10 % de margen). El límite cuenta destinatarios únicos en 24 h móviles: lo enviado el domingo vuelve a estar libre a la misma hora del lunes.

| Oleada | Cuándo | Segmento (última interacción) | Tamaño | Suma en las 24 h anteriores al envío |
|---|---|---|---|---|
| O0 | Dom 29, 10:00 | Números de prueba («Número de Teléfono» Es …) | 2-3 | 3 |
| O1 | Dom 29, 10:30 | ≤ 30 días (S1) | **280** | 283 |
| O2 | Dom 29, 12:30 | 30-140 días | **~700** | ~983 |
| O3 | Dom 29, 15:00 | 140-365 días, hasta completar el tope | **~817** | 1.800 |
| O4 | Lun 30, 10:45 | Resto de 140-365 días | **~280** | 1.800 (O0 y O1 ya salieron de la ventana) |
| O5 | Lun 30, 12:45 | Resto | **~391** | ~1.488 (O2 ya salió) |

- Alcance: las **2.468 antes del lunes a las 13:00**, si ninguna lectura obliga a parar.
- Los tamaños de O2 a O5 se ajustan con el contador. Lo que manda es la suma de la última columna (≤ 1.800).
- La operación normal del número también inicia conversaciones con plantillas (prefacturas, avisos) y cuenta para el límite. Por eso está el margen del 10 %.

## Versión B: límite de 10.000 o más

Todo cabe en la ventana del domingo. El crecimiento entre oleadas es de ×2,5 como máximo.

| Oleada | Cuándo | Segmento | Tamaño |
|---|---|---|---|
| O0 | Dom 29, 10:00 | Números de prueba | 2-3 |
| O1 | Dom 29, 10:30 | ≤ 30 días | **280** |
| O2 | Dom 29, 12:30 | 30-140 días | **~700** |
| O3 | Dom 29, 14:30 | 140-260 días (ajustar a ~750) | **~750** |
| O4 | Dom 29, 16:30 | Resto hasta 365 días | **~738** |

- Alcance: las 2.468 el domingo antes de las 18:00. El lunes no se envía nada: un solo mensaje por contacto.
- Si una lectura obliga a pausar, lo que falte sale el lunes de 08:00 a 13:00 con los mismos filtros.

## Antes de la O1 (las dos versiones)
- Plantilla APPROVED y en MARKETING.
- Flujos A, B, C y Envío en producción, probados en la O0.
- Etiqueta `no_promociones` creada.
- Decisión sobre la consulta legal de la política de datos (`politica-datos-revision-2026-11-29.md`).
- Texto de Sierra Nevada en el bot (`sierra-nevada-cambio-bot.md`).
