# Estudio de videos de LucidBot

Reglas: `docs/decisiones/0012-estudio-videos-almacenamiento.md`. Aquí solo va material revisado. Los videos, audios y fotogramas completos se quedan en la caché local, fuera de Git.

- `inventario.md`: una fila por video.
- `fichas/<AAAA-MM-DD>-<id-video>.md`: una ficha por video, con la plantilla de abajo.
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
