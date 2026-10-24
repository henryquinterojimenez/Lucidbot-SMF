# Modelo comercial y de segmentación

Vocabulario común para todos los clientes. Los valores concretos (umbrales, días) se configuran por cliente en `clientes/<id>/reglas-comerciales.md`.

## Tres dimensiones independientes

Un contacto se describe con **tres ejes que no se mezclan**:

### 1. Tipo comercial (qué clase de comprador es)
| Valor | Definición | Fuente de verdad |
|---|---|---|
| `minorista` | Compra para consumo propio/hogar | Regla del cliente (monto, volumen, NIT, lista de precios) |
| `mayorista` | Compra para reventa o negocio | Ídem; idealmente confirmado en ERP (SIESA) |
| `sin_clasificar` | Sin evidencia suficiente | — |

### 2. Relación (en qué momento está con la empresa)
| Valor | Definición |
|---|---|
| `nuevo` | Sin compra verificada previa |
| `recurrente` | ≥ N compras verificadas dentro de la ventana del cliente |
| `inactivo` | Tuvo compra verificada, pero ninguna en los últimos D días |

> Un mayorista puede ser nuevo, recurrente o inactivo; son ejes ortogonales.

### 3. Estado de la oportunidad (embudo, por conversación/pedido)
| Estado | Significa | Evidencia mínima |
|---|---|---|
| `interes` | Preguntó por producto, precio o disponibilidad | Conversación |
| `pedido_solicitado` | Expresó un pedido concreto (productos + cantidades + datos de entrega) | Conversación / registro en CRM |
| `compra_verificada` | El pedido fue facturado o pagado | **Solo** sistema transaccional (SIESA o confirmación de pago) |

**Regla**: un bot o un análisis de conversación **nunca** marca `compra_verificada`. Solo se infiere de una fuente transaccional. Las métricas de ventas reportan las tres etapas por separado.

## Permisos de contacto
Independientes de la segmentación. Por canal: `opt_in` (fecha, origen), `opt_out`, `desconocido`. Sin `opt_in` vigente no se incluye a nadie en campañas (frente 11) ni avisos de disponibilidad (frente 9). En WhatsApp, además, aplican plantillas aprobadas y la ventana de 24 h (verificar en la cuenta).

## Sentimiento y calidad
Etiquetas sugeridas por conversación: `sentimiento ∈ {positivo, neutro, negativo}`, `frustracion` (sí/no), `escalado_humano` (sí/no), `resuelto` (sí/no/parcial), `causa_fallo` (catálogo en la skill de auditoría). Son **estimaciones** y se reportan con la muestra y el método.
