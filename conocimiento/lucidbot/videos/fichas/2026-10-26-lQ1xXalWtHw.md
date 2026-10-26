# Cómo transferir la conversación a un humano o un bot en flujo

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=lQ1xXalWtHw |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-06-24 · 0:32 |
| Tarea | T-20261026-02 (ronda R-20261026-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 27 segmentos del subtítulo crudo, fusionados en 1 bloque; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; el nombre de la plataforma sale como «lucid Bot» y aparece «human» en vez de la forma plural correcta. Sin puntuación. Contenido de junio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:04] Objetivo**: transferir una conversación entre humano y bot.
- **[00:04-00:16] Ruta en el flujo**: clic en el cuadro del paso del flujo, «Añadir contenido», luego «acciones» y acceder a la bandeja de entrada (paráfrasis del orden).
- **[00:16-00:20] A humano**: seleccionar «transferir conversación a un humano».
- **[00:20-00:26] A bot**: para pasar al bot se repite el mismo proceso y se elige la opción de transferir la conversación a bot (paráfrasis).
- **[00:26-00:32] Cierre**: resumen de la guía.

## Pendiente de revisión visual
Nombre exacto de las dos opciones, si la acción pide elegir a quién se asigna o un equipo, si hay opciones adicionales (mensaje previo, horario) y qué ocurre con la conversación tras la transferencia. El audio no lo dice.

## Relación con la documentación
- R2-27, artículo 9528098 'Cómo transferir la conversación a un humano o un bot en flujo' (Leída; `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md`): mismo título que el video; según la síntesis, desde un flujo se puede transferir la conversación a humano o a bot. Coincide con el audio.
- Artículo 8900800 (Cómo transferir una conversación a un humano; Inbox, Leída): transferir a humano o a bot desde la bandeja, desde Contactos y desde el constructor de flujos. Coincide con la vía del flujo descrita en el audio.
- Artículo 8897705 (Cómo asignar una conversación a un administrador o equipo; Tips y trucos, Leída) y hallazgo 3 de `conocimiento/lucidbot/cobertura-2026-10-25.md`: relacionados con la atención humana; el audio no los menciona.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar en los flujos de un bot dónde se transfiere a humano y si existe la acción inversa para devolver la conversación al bot, para no dejar contactos atrapados en atención humana.
- Comprobar que los escalados del bot ocurren en los casos esperados.
- Nada de esto está comprobado en una cuenta real.
