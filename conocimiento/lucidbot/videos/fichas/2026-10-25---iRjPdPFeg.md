# Integracion con MAKE

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=--iRjPdPFeg |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-06-17 · 0:41 |
| Tarea | T-20261025-34 (ronda R-20261025-06) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 29 segmentos del subtítulo crudo, 2 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Video muy corto. El subtítulo termina en «finaliza» y repite «instalar», por lo que el orden de los últimos pasos es incierto. No muestra ningún escenario ni módulo de Make. Contenido de junio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:10] Objetivo**: integrar LucidBot con Make, «antes conocido como integromat» (literal del subtítulo).
- **[00:10-00:20] Ruta**: se entra a la sección de ajustes, luego a integraciones, y se elige Make (paráfrasis).
- **[00:20-00:30] Redirección**: el audio dice que LucidBot «te va a redireccionar a la página de make»; ahí se pulsa instalar y se accede a una organización de Make (paráfrasis).
- **[00:30-00:41] Cierre**: se rellena una casilla, se pulsa instalar y el subtítulo termina con «finaliza».

## Pendiente de revisión visual
Qué es la casilla que se rellena (nombre de la organización, clave u otro dato), qué permisos pide la instalación, qué módulos o disparadores de LucidBot aparecen en Make y si hace falta algún token de LucidBot. El audio no lo aclara.

## Relación con la documentación
- No se identificó en `conocimiento/lucidbot/cobertura-2026-10-25.md` un artículo de ayuda específico sobre Make (búsqueda por «Make» e «Integromat» sin coincidencias). Cualquier contenido sobre integraciones queda por contrastar con la sección de integraciones de ese inventario.
- La indicación «Ajustes > Integraciones» no se ha contrastado con la interfaz actual.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Si un cliente usa Make, preguntar qué organización de Make está instalada y quién la administra: una integración instalada puede enviar datos fuera de LucidBot.
- Ver qué escenarios de Make leen o escriben datos de contactos antes de proponer cambios; cualquier prueba debe ser solo lectura y con autorización.
- Nada de esto está comprobado.
