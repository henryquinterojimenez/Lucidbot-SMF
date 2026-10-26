# Estudio de videos de LucidBot

Reglas: `docs/decisiones/0012-estudio-videos-almacenamiento.md`. Aquí solo va material revisado. Los videos, audios y fotogramas completos se quedan en la caché local, fuera de Git.

- `inventario.md`: una fila por video. 316 elementos del canal localizados (221 videos, 63 shorts, 32 directos). Los recuentos por estado (transcripción completa, parcial, revisión visual, bloqueados, pendientes) están en la tabla de recuentos del inventario, que es la fuente única. Las descargas están detenidas desde el 429 de YouTube del 2026-10-26 (P42).
- `sintesis-2026-10-24.md` y `sintesis-videos-2026-10-26.md`: síntesis del conocimiento obtenido y sus limitaciones.
- `fichas/<AAAA-MM-DD>-<id-video>.md`: una ficha por video. Las fichas de 2026-10-25 y 2026-10-26 usan la plantilla breve de `fichas/2026-10-25-CojTW62UBsQ.md` (cobertura, qué explica el audio, pendiente de revisión visual, relación con la documentación y aplicación a la auditoría); la plantilla de abajo es la original.
- `capturas/<id-video>-<mmss>.<png|jpg|webp>`: reducidas y revisadas; cada una citada en su ficha.

## Plantilla de ficha
```markdown
# <título del video>

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=<id> |
| Canal | @lucidbotco |
| Publicado | AAAA-MM-DD |
| Consultado | AAAA-MM-DD |
| Duración | hh:mm:ss |
| Estado | Localizado · Procesado parcialmente · Analizado · Comprobado en LucidBot |
| Disponibilidad | disponible (AAAA-MM-DD) · no disponible desde AAAA-MM-DD · cambió |
| Procedencia | Watch <commit>, transcripción <modelo/local>, fotogramas cada N s |
| Revisión de datos sensibles | AAAA-MM-DD: sin hallazgos · o qué se excluyó y por qué |

## Explicado por la fuente
- [mm:ss] Lo que dice o muestra el video, sin interpretar.

## Nuestra interpretación
- Aplicación práctica, hipótesis o relación con otros temas (citar la marca de tiempo).

## Comprobado en LucidBot
- Qué se verificó, cuándo y dónde, con enlace a `conocimiento/lucidbot/comprobaciones/…`. Vacío si no hay nada.

## Procedimientos
1. Pasos extraídos, cada uno con su marca de tiempo.

## Capturas
- `capturas/<id>-<mmss>.png` · [mm:ss] · qué muestra · revisada AAAA-MM-DD

## Transcripción revisada
<texto, o «pendiente»>
```
