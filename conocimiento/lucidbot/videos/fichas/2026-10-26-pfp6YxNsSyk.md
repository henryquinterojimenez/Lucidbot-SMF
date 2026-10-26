# Cómo borrar todos los datos de un usuario en flujos

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=pfp6YxNsSyk |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-06-24 · 0:26 |
| Tarea | T-20261026-02 (ronda R-20261026-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 21 segmentos del subtítulo crudo, fusionados en 1 bloque; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; el nombre de la plataforma sale como «lucid Bot». Sin puntuación. Contenido de junio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:06] Objetivo**: borrar todos los datos de un usuario en un flujo.
- **[00:06-00:15] Ruta**: seleccionar «Añadir contenido», clic en «acciones» y elegir la opción «borrar información del usuario».
- **[00:15-00:19] Resultado**: la configuración se ve automáticamente en el flujo (paráfrasis).
- **[00:19-00:26] Cierre**: resumen de la guía.

## Pendiente de revisión visual
Qué datos se borran exactamente (campos personalizados, etiquetas, historial, suscripciones), si pide confirmación, si el contacto sigue existiendo después y si la acción es reversible. El audio solo habla de «todos los datos» y no detalla el alcance.

## Relación con la documentación
- R2-28, artículo 9528154 'Cómo borrar todos los datos de un usuario en flujos' (Leída; `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md`): mismo título que el video; la síntesis recoge la acción 'Borrar Información del Usuario' dentro de un flujo. Coincide con el audio.
- El artículo 8897308 (Cómo eliminar un contacto; Inbox, Leída) trata la acción Eliminar contacto, que puede ser distinta de borrar la información del usuario; no se puede afirmar que sean lo mismo.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Buscar flujos que usen una acción de borrado de datos del usuario y comprobar que no se ejecute por error en un camino normal, porque podría perder campos, etiquetas o estado del embudo.
- Considerar su uso para pruebas y para solicitudes de eliminación de datos, si se confirma su alcance.
- Nada de esto está comprobado en una cuenta real.
