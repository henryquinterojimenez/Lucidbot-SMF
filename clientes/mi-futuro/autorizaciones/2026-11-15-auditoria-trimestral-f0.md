# Autorización de Henry: auditoría trimestral 2026-11, puerta de F0

**Fecha**: 2026-11-15 · **Tarea**: T-20261115-02 · **Quién autoriza**: Henry, en la sesión de Claude Code del equipo coorsistemas.
**Dónde consta**: su mensaje escrito en la sesión. No hay otro documento.

## Sus palabras
«autorizo leer Reportes y la vía B, continúa»

## Qué cubre (interpretación del agente, ceñida al texto)
- **Leer Reportes** del panel de la cuenta 1207246 (`/en/dashboard?acc=1207246`), en observación, para fijar el periodo real y los volúmenes: tarjetas, gráficas por día y sus exportaciones. Son recuentos; las tablas con nombres de asesores no se copian a informes.
- **La vía B** como vía de acceso para F2: los scripts de `conectores/lucidbot/via-b/`, que ejecuta Henry en la consola de su sesión. Orden: primero `prueba_un_contacto.js`; el censo solo si esa prueba da «sin cambios».

## Qué no dice el mensaje (sigue abierto)
- **El censo de metadatos de todos los contactos**: se pidió una autorización expresa del tratamiento, aparte de la vía. El mensaje aprueba la vía, no nombra el censo. Como el censo lo lanza Henry en persona, su ejecución es su decisión; antes de calcular con esos datos se le pide confirmarlo.
- **El periodo**: se fija cuando Reportes muestre qué meses tienen datos, y se le presenta.
- **La sal de seudonimización**: la crea Henry en el archivo de variables local.
- **F3** (leer contenido de mensajes): tiene su propia puerta.

## Condiciones que se mantienen
- Solo lectura. Procedimiento §7.3 de `informes/2026-11-01-incidente-key-panel.md`: sin Ajustes, perfil ni Whitelabel; URL explícita; comprobar la URL antes de cada captura; sin volcados de texto de la página.
- No se abre la bandeja ni ninguna conversación.
- Datos exportados fuera de Git.
