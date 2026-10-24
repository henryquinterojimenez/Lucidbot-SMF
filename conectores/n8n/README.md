# n8n — diseño (no conectado)

Rol previsto: servicio **persistente** de captura y alertas (`docs/monitoreo.md`).

Workflows previstos por cliente (se versionan como JSON en `clientes/<id>/propuestas/` hasta autorizarse):
1. `captura-eventos`: webhook ← LucidBot (solicitud externa en flujo) → dedupe → almacén.
2. `alerta-pedido`: pedido solicitado → vendedor/alistador.
3. `alerta-calidad`: conversación negativa o escalado sin atender → supervisor.
4. `salud`: conteo por ventana → laguna/fallo → alerta interna TICDS.

Instancia actual (E3-E4): TICDS, VPS, **producción** — no se modifica. Entorno de pruebas: `propuesta-entorno-pruebas.md`.

Pendiente: URL de la instancia, versión de n8n, quién la hospeda, credencial con permisos mínimos (API de n8n solo para leer/exportar workflows en nivel 1).
