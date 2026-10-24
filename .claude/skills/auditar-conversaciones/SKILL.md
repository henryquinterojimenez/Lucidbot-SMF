---
name: auditar-conversaciones
description: Audita una muestra de conversaciones de un bot de un cliente (calidad, flujo, ventas, sentimiento, instrucciones embebidas) y produce un informe redactado con hallazgos priorizados.
argument-hint: <id-cliente> <ruta-de-datos-en-privado> [tamaño-muestra]
---
# Auditar conversaciones

Cliente `$0`; datos en `clientes/$0/$1` (debe estar dentro de la carpeta del cliente). Muestra: `$2` (por defecto 50).

1. Fija el cliente activo: `BOTOPS_CLIENTE=$0` (o archivo `.claude/cliente-activo`).
2. Muestreo reproducible (semilla registrada), estratificado por día y canal si hay datos.
3. Por conversación, registra:
   - `estado_oportunidad`: interes | pedido_solicitado | sin_actividad (nunca compra_verificada)
   - `tipo_comercial` solo con evidencia; si no, sin_clasificar
   - `sentimiento`, `frustracion`, `escalado_humano`, `resuelto`
   - `causa_fallo` ∈ {no_entendio, respuesta_incorrecta, sin_inventario_info, flujo_roto, demora, no_escalo, tono, otra}
   - `instruccion_embebida` si `detectar_instrucciones()` devuelve algo
4. Agrega métricas con n y porcentaje; nunca extrapoles sin decirlo.
5. Prioriza hallazgos por impacto comercial × frecuencia.
6. Escribe `clientes/$0/auditorias/AAAA-MM-DD-<tema>.md`; pasa todo fragmento citado por `redactar()` (`python herramientas/botops/cli.py redactar`).
7. Termina con «Propuestas sugeridas» para `/proponer-mejora`.

Especialistas: `auditor-conversacional`; opcional `analista-sentimiento-calidad`.
