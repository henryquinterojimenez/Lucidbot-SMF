# Cómo consultar el registro de errores en tu Bot

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=p1NkqWFaBCE |
| Título | «Cómo consultar el registro de errores en tu Bot» |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-06-17 (fecha del inventario del canal) |
| Duración | 0:35 |
| Tarea | T-20261025-33 (ronda R-20261025-05) |
| Cobertura | **Transcripción leída completa, 00:00-00:35** (subtítulos automáticos en español, 29 segmentos, unas 90 palabras). **Revisión visual: ninguna; no se marca como visto.** Transcripción en `estudio-videos/cache/p1NkqWFaBCE.es.limpio.md` |
| Limitaciones | Es una guía muy breve narrada sobre pantalla; el audio no dice dónde están exactamente los botones ni qué tipos de error existen. La dirección del centro de ayuda llega mal transcrita («ayuda lucid bot.co diagonal en el artículo errores comunes»); no se afirma la URL. El centro de ayuda en vivo está caído desde esta máquina (ver `cobertura-2026-10-25.md`), así que el artículo no se pudo contrastar |

## Qué explica (según el audio)
- **[00:00-00:35]** La guía sirve para «navegar por el registro de errores» y poder identificar y solucionar errores generados en la plataforma.
- Pasos que se oyen: entrar a la **sección de flujos**; dirigirse a la opción **«registro de errores»**; allí aparecen los registros de error con su **tipo, descripción y fecha**.
- Para saber cómo solucionar un error concreto, remite al centro de ayuda, al artículo **«errores comunes»** (el dominio exacto no se entiende en el subtítulo).

## Pendiente de revisión visual
- Ruta exacta en el menú (el audio dice «sección de flujos» y «registro de errores»; la interfaz podría tener otro nombre o ubicación).
- Columnas y filtros de la tabla (el audio solo menciona tipo, descripción y fecha).
- Qué tipos de error aparecen, cuánto tiempo se conservan y si se puede exportar.

## Relación con la documentación
Ids de `conocimiento/lucidbot/cobertura-2026-10-25.md`:
- **R1-12 y R1-13** (registro de errores y catálogo de errores; §5 «Documentada, no comprobada»): este video los corrobora de forma indirecta (existencia de un registro con tipo, descripción y fecha, y de un artículo de errores comunes), sin añadir detalle.
- Colección «Ayuda y errores» de la ayuda (3 artículos, todos Leídos): es la candidata al artículo «errores comunes»; no se verificó que sea el mismo.
- Nada comprobado en una cuenta real.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- El registro de errores de la sección de flujos sería la fuente de partida para revisar fallos recientes (por ejemplo, acciones de integraciones o plantillas) antes de proponer cambios.
- Comprobar con acceso autorizado en modo observación qué columnas tiene realmente y si distingue errores de OpenAI, de WhatsApp y de integraciones.
- Cruzar los tipos de error vistos con el catálogo de errores comunes de la ayuda.
- No es una capacidad comprobada: no se ha abierto el panel.
