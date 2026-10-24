# 0012 · Estudio de videos: qué va a Git y qué queda solo en local

**Fecha**: 2026-10-24 · **Estado**: aceptada · **Origen**: entrevista E11 · Instalación de Watch: **hecha el 2026-10-24** por H3, solo subtítulos, en `estudio-videos/` fuera del repositorio (`conocimiento/herramientas-externas/claude-video/instalacion-2026-10-24.md`)

## Decisión (opción a)
| En el repositorio privado (Git) | Solo en almacenamiento local, excluido de Git |
|---|---|
| Inventario de videos: URL, título, fecha, estado de procesamiento y disponibilidad | Videos y audios descargados |
| Transcripciones de videos públicos, **revisadas** para excluir secretos y datos personales | Fotogramas completos y archivos temporales |
| Notas con marcas de tiempo, procedimientos y conclusiones | Material privado de Skool, hasta revisar qué se puede conservar y compartir según sus condiciones de acceso |
| Pocas capturas relevantes, **reducidas y revisadas** antes de incorporarlas | |

## Reglas
1. **Un video público no se presume limpio.** Las transcripciones y las capturas se revisan antes de pasar a Git para detectar claves, tokens, teléfonos, correos y datos de clientes que aparezcan en pantalla o en el audio. Lo que se encuentre se recorta, se difumina o se excluye, y se anota en la ficha.
2. **Cada ficha separa tres capas**:
   - lo **explicado por la fuente**, con marca de tiempo;
   - **nuestra interpretación**;
   - lo **comprobado en LucidBot**, con enlace a la evidencia en `conocimiento/lucidbot/comprobaciones/`.
   Nada pasa de una capa a otra sin evidencia.
3. **Procedencia**: cada ficha registra la URL, el canal, la fecha de publicación, la fecha de consulta, la herramienta y versión usadas (commit de Watch, modelo de transcripción) y las marcas de tiempo. Así cualquier hallazgo se puede verificar.
4. **Estados del video**: Localizado · Procesado parcialmente · Analizado · Comprobado en LucidBot.
5. **La caché local es desechable y su limpieza es configurable** (antigüedad y tamaño máximos). No se promete que el material se pueda volver a descargar. Si una fuente desaparece o cambia, la ficha registra la fecha y la limitación (`disponibilidad`).
6. **Capturas en Git**: una por idea relevante, reducidas (≤ 1280 px de ancho, ≤ 300 KB), en `conocimiento/lucidbot/videos/capturas/`. Cada una debe aparecer en una ficha con su marca de tiempo y la marca `revisada AAAA-MM-DD`. La prueba `pruebas/test_videos.py` lo comprueba.
7. **Skool**: el material privado queda en `conocimiento/**/privado/`, que Git ignora, hasta revisar las condiciones de acceso. No se publica ni se resume en Git sin esa revisión.

## Ubicaciones
- Fichas e inventario: `conocimiento/lucidbot/videos/` (plantilla y reglas en su `README.md`).
- Caché local: `cache/videos/` en la raíz, ignorada por Git. Se puede cambiar con `BOTOPS_CACHE_VIDEOS`. Desde H3 (2026-10-24), la caché de Watch está en `estudio-videos/cache/`, fuera del repositorio, porque Watch se usa en esa carpeta aparte. La limpieza configurable de la regla 5 sigue pendiente.
  - No debe estar en una carpeta sincronizada (OneDrive u otra). Si `Documents` se sincroniza, conviene moverla fuera.

## Pendiente
- P18: revisión hecha y Watch instalado por H3 el 2026-10-24 (solo subtítulos) → `conocimiento/herramientas-externas/claude-video/`.
- Procesamiento por lotes (P19): hay 3 videos de prueba; el resto del canal, pendiente.
- Limpieza configurable de la caché (regla 5): pendiente.
