# Objetivos

## Del sistema (TICDS BotOps)

Base común y reutilizable para:

1. **Conocimiento** de LucidBot con fuentes, fechas y estado de verificación (`conocimiento/lucidbot/`).
2. **Integración**: conectores con límites aplicados en código (`herramientas/botops/`, `conectores/`).
3. **Auditoría conversacional**: calidad, ventas, sentimiento, fallos de flujo.
4. **Evaluación**: pruebas reproducibles antes de cualquier cambio.
5. **Mejora continua**: proponer → probar → publicar con autorización → medir → revertir.

Cada cliente tiene configuración, reglas comerciales, credenciales, datos, métricas y permisos **independientes** (`clientes/<id>/`).

## Del primer cliente: Supermercado Mi Futuro

Ver alcance detallado, prioridades y métricas en `clientes/mi-futuro/perfil.md`. Resumen de los 12 frentes:

| # | Frente | Depende de |
|---|---|---|
| 1 | Optimizar instrucciones y flujos de LucidBot | Acceso al panel/API (observación) |
| 2 | Integrar y optimizar n8n | Acceso a la instancia n8n |
| 3 | Conectar canales y redes sociales | Decisión comercial + cuentas Meta |
| 4 | Ventas y recepción de pedidos 24/7 | 1, 2, catálogo |
| 5 | Clasificar clientes por conversaciones y compras | Modelo comercial + 6 |
| 6 | Integración SIESA con permisos mínimos | Usuario de solo lectura, consultas permitidas |
| 7 | Crear u optimizar CRM | Decisión: CRM LucidBot vs externo |
| 8 | Alertas a supervisores, vendedores y alistadores | 2, canal de alerta |
| 9 | Recompra y avisos de disponibilidad | 5, 6, permisos de contacto |
| 10 | Sentimiento y calidad de atención | Historial de conversaciones |
| 11 | Campañas por comportamiento y permisos de contacto | 5, 9, consentimiento |
| 12 | Medir resultados y mejoras verificables | Línea base |
