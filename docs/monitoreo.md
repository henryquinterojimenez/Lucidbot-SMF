# Monitoreo futuro — diseño

Estado: **NO operativo.** No hay monitoreos programados ni conexiones activas. Este documento es el diseño a implementar cuando haya accesos y autorización.

## Qué depende de qué

| Mecanismo | ¿Persistente? | Uso adecuado |
|---|---|---|
| Skills y subagentes de Claude Code | **No.** Solo existen mientras hay una sesión abierta | Auditorías bajo demanda, análisis, propuestas |
| `/loop`, tareas programadas locales | No: dependen del computador encendido y la sesión | Pruebas cortas, nunca producción |
| Tareas programadas en la nube (routines) | Sí, pero ejecutan un agente con costo por corrida | Informes periódicos, no ingesta en tiempo real |
| **n8n** (servidor del cliente o TICDS) | **Sí** | Recibir webhooks, deduplicar, alertar, almacenar eventos |
| Webhooks/solicitudes externas de LucidBot | Sí (lado LucidBot) | Emitir eventos hacia n8n — verificar disponibilidad |

**Conclusión**: la captura permanente debe vivir en un servicio (n8n u otro), no en Claude. Claude analiza lo capturado.

## Proceso

1. **Captura**: eventos de LucidBot (vía webhook/solicitud externa en flujos o sondeo de API, según la matriz de capacidades) → n8n → almacén del cliente.
2. **Deduplicación**: clave `cliente + fuente + id_evento`; si no hay id, `hash(contacto, timestamp, contenido)`. Registro de claves vistas con TTL.
3. **Registro de fallos**: cada error de captura o de API se guarda con hora, fuente, código y reintento (backoff exponencial, máximo N). Fallos persistentes → alerta interna (no al cliente final).
4. **Detección de lagunas**: comparar conteos por ventana (p. ej. por hora) contra la API de lectura o contra la línea base; marcar ventanas sin eventos en horario esperado; registrar `laguna` con intervalo.
5. **Auditoría** periódica (skill `auditar-conversaciones`) sobre lo capturado.
6. **Propuestas → pruebas → publicación autorizada** (`docs/politica-autonomia.md`).
7. **Medición** antes/después con la misma métrica y ventana; reportar tamaño de muestra.
8. **Reversión** si las métricas empeoran más allá del umbral acordado.

## Requisitos para declararlo operativo
- [ ] Prueba de extremo a extremo con evento real de prueba registrado.
- [ ] Prueba de duplicado (mismo evento dos veces → uno almacenado).
- [ ] Prueba de fallo (endpoint caído → fallo registrado y alerta).
- [ ] Prueba de laguna (ventana vacía detectada).
- [ ] Autorización del cliente para el alcance de datos.
