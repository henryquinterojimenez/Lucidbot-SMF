# Instalación de Watch (H3) — 2026-10-24

**Autorización**: decisión H3 de Henry (2026-10-24), opción A. Versión v0.3.2, en una carpeta aparte, solo subtítulos de YouTube, sin claves de terceros, prueba con 3 videos. **Tarea**: T-20261024-24. **Política**: ADR 0014.

## Qué se instaló y dónde
| Elemento | Valor |
|---|---|
| Carpeta (fuera del repositorio y sin carpetas sincronizadas) | `C:\Users\h.quintero\Documents\DESARROLLOS_IA\estudio-videos\` |
| Código de Watch | `watch-03ceb42/` copiado con `git archive` del commit `03ceb42f7fa2c4439aca01752118044baabffb8f` (v0.3.2): solo `skills/watch/` y `LICENSE` (MIT). El commit queda en el archivo `COMMIT` |
| Dependencia | `yt-dlp==2026.10.21` en un entorno virtual propio (`.venv`). La rueda se conserva en `wheel/`, sha256 `94a3a3e2c423129d0bbd2f1be000c4171fa1226c29e251c84aff868f2851c247`. Versiones fijadas en `requirements-fijadas.txt` |
| No se instaló | el plugin de Claude Code ni su hook `check-setup.sh`; ningún marketplace; `~/.config/watch`; ffmpeg; WhisperX; el instalador `irm … \| iex`; claves de Gemini, Groq u OpenAI |

Como Watch no se registró como plugin, ninguna sesión de Claude Code lo carga, tampoco la de este proyecto. Se ejecuta a mano con el script.

## Modo de uso autorizado (solo subtítulos)
```
.venv\Scripts\python watch-03ceb42\skills\watch\scripts\watch.py <URL> --engine local --detail transcript --no-whisper [--sub-lang es] --out-dir cache
```
(con `.venv\Scripts` al principio del PATH para que encuentre `yt-dlp`).
- `--engine local`: no usa Gemini aunque exista una clave.
- `--detail transcript`: no extrae fotogramas.
- `--no-whisper`: sin transcripción local ni en la nube.
- Con subtítulos disponibles, el script **no descarga el video ni el audio** (`watch.py`, cálculo de `need_media`). El único tráfico es yt-dlp contra YouTube para metadatos y subtítulos.
- **Resultado: análisis de transcripción, no análisis visual del video.** Lo que se muestra en pantalla no se conoce.
- Hallazgo: sin `--sub-lang`, el autodetector eligió una pista automática en **árabe** para 82yhOAu6eNQ. Usar siempre `--sub-lang es`.

## Prueba con 3 videos (2026-10-24)
| Video | Resultado | Ficha |
|---|---|---|
| ss3yKhsmuqM (05:12) | subtítulos es automáticos, 373 segmentos | `conocimiento/lucidbot/videos/fichas/2026-10-24-ss3yKhsmuqM.md` |
| 82yhOAu6eNQ (13:42) | primero pista árabe (descartada); con `--sub-lang es`, 777 segmentos | `…/2026-10-24-82yhOAu6eNQ.md` |
| PuAodKZy2Vk (1:02:10) | subtítulos es automáticos, 3294 segmentos; ficha leída hasta ~38:00 | `…/2026-10-24-PuAodKZy2Vk.md` |

Las transcripciones completas (crudas y sin duplicados) quedan solo en `estudio-videos/cache/` (ADR 0012).

## Reversión (escrita y ensayada)
1. Borrar la carpeta `estudio-videos/` completa: código, entorno virtual, rueda y caché.
2. No hay nada más que deshacer: no se registró el plugin, no se creó `~/.config/watch` ni `~/.cache/watch` y no se tocó ninguna configuración de Claude Code.

**Ensayo, 2026-10-24**: se hizo una copia de la carpeta, se comprobó que su `yt-dlp` respondía (`2026.10.21`) y se borró. Límite del ensayo, según el evaluador: el lanzador del entorno virtual lleva escrita la ruta del intérprete original, así que la copia usaba el entorno original. El ensayo prueba el borrado, no que la copia fuera independiente. La reversión real sigue siendo borrar la carpeta, sin nada fuera de ella. Después se verificó que `~/.config/watch` y `~/.cache/watch` no existen y que `claude plugin list` no muestra Watch.

**Versión anterior**: ninguna. Revertir equivale a no tener Watch.

## Actualizaciones
Ninguna es automática. Para cambiar de commit de Watch o de versión de yt-dlp hay que revisar los cambios, hacer pruebas y tener la aprobación de Henry (ADR 0014, punto 2).

Aviso del propio Watch: yt-dlp suele dejar de funcionar con YouTube cuando envejece. Si un día falla, se registra como bloqueo técnico y se pide la actualización. No se actualiza solo.

## Estado en el catálogo
La sección 10 (Aprobación) de la ficha la escribe la persona (ADR 0014). Cambio propuesto para Henry: «2026-10-24 · v0.3.2, `03ceb42f…` · estudio de videos públicos de @lucidbotco, solo subtítulos, carpeta `estudio-videos/` · Henry (H3)».
