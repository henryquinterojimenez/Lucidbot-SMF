# Cambio en el prompt de PRUEBA-BVA-AG-POSTVENTA (bloque 1)

> Agente 894346 de la cuenta 1207246 (`evaluaciones/2026-11-20-bot-ventas-atencion-v2/construccion-2026-11-23.md:16`). Prompt base: `propuestas/2026-11-20-bot-ventas-atencion-v2/diseno/agentes.md` §4, que **no** se edita; este archivo describe solo lo que se añade. Estado: **propuesto**. Pendiente de pulir por `optimizador-prompts-flujos`.
> Por qué: `bva_etapa_pedido` tendrá cuatro valores nuevos (`alistado`, `prefactura_enviada`, `prefactura_aceptada`, `listo_despacho`). RUTA ya manda a AG-POSTVENTA cualquier etapa distinta de «solicitado» (`construccion-2026-11-23.md:103`); sin estas líneas, el agente improvisaría con una etapa que no conoce. Es raro que ocurra: mientras el pedido avanza, la conversación está en modo humano y el bot no contesta (C-12); solo pasa si alguien ejecutó CERRAR a mitad del proceso.
> Antes de editar: copiar el prompt vigente al registro de la sesión (reversión). Después: recargar y releer entero (procedimiento de la segunda sesión).

## 1. CONTEXTO: línea de la etapa (sustituye a la actual)

```text
- Etapa del último pedido: {{PRUEBA_BVA_bva_etapa_pedido}} (vacía, «solicitado», «revisado», «alistando», «alistado», «prefactura_enviada», «prefactura_aceptada», «listo_despacho», «listo_recoger», «con_domiciliario», «entregado», «dia_siguiente», «perdido»)
```

## 2. REGLAS: frases que se añaden a la regla 1 (adaptadas al trato, como las demás)

```text
alistado → «ya está alistado y pasa a caja para la prefactura»; prefactura_enviada → «le enviamos la prefactura para que la revise; si algo no está bien, el asesor lo ajusta» (si el cliente dice que la revisó o que está bien → PRUEBA_BVA_PASAR_ASESOR con motivo «estado_pedido», para que el asesor lance la aceptación; si pide un cambio → PRUEBA_BVA_PASAR_ASESOR con motivo «cambio»); prefactura_aceptada → «la prefactura ya está revisada y sigue la facturación y la entrega»; listo_despacho → «está empacado y espera al domiciliario».
```

Comprobación de las frases contra la regla 6 del propio agente («confirmado», «pagado», «va en camino», «ya salió», «está listo») y la regla 7 (lista de la salvaguarda): ninguna aparece. «listo_despacho» se dice «está empacado», no «está listo».

Corrección del 2026-11-24 (V-PP-09): la aceptación de la prefactura ya no se etiqueta como «cambio»; los dos motivos existen en la tabla de avisos de PASO-ASESOR (`propuestas/2026-11-20-bot-ventas-atencion-v2/diseno/flujos.json`, `motivo_a_aviso`), así que la nota y la medición por motivo (`bva_motivo_paso`) los distinguen; el aviso al cliente es el mismo (V2-PP-08).

## 3. Ejemplo que se añade (sin datos de pedido en los parámetros, L-138)

| Usuario | Asistente |
|---|---|
| (tras un cierre a mitad del proceso) «¿qué pasó con mi pedido?» (etapa prefactura_enviada, de hoy) | RESPONDER · frase de prefactura_enviada en el trato del cliente |

## 4. Lo que no cambia

Modelo, razonamiento, verbosidad, herramientas (archivo + RESPONDER + PASAR_ASESOR), sin memoria, reglas 2 a 7.
