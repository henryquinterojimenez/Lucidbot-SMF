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

## Ampliación del 2026-11-16 (Henry, mensaje en la sesión)

**Sus palabras:** «apruebo el periodo y autorizo el censo».

- **Periodo aprobado:** 2026-08-01 a 2026-10-31 (America/Bogota), el propuesto en `auditorias/2026-11/evidencia/F0-periodo-2026-11-15.md`. Los eventos de conversación existen solo desde el 23-24 de agosto; se declara en el informe.
- **Censo autorizado:** el censo de metadatos de la vía B sobre los contactos de la cuenta 1207246, en los términos con que se propuso: solo canal, dirección, emisor y fecha y hora de cada mensaje; contacto y asesor seudonimizados con HMAC-SHA256 antes de salir del navegador; sin texto de los mensajes; archivos en `auditorias/2026-11/data/`, fuera de Git.
- **Lo ejecuta Henry** en la consola de su sesión del panel, después de la prueba con un contacto y solo si esa prueba da «sin cambios».
- **No cubre:** leer el contenido de los mensajes (F3, con su propia puerta), escribir nada en la cuenta ni usar los datos para otro fin que esta auditoría.
