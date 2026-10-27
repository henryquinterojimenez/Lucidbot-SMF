# Revisión visual de videos de LucidBot: plan del siguiente paso

**Fecha**: 2026-10-27 · **Tarea**: T-20261027-02 · **Cliente**: comun · **Estado**: preparado, **no ejecutado**. Ningún video tiene revisión visual (0 de 109 con ficha).

## 1. Subtítulos frente a imagen
- **Analizado (transcripción)** significa que se leyó el texto de los subtítulos automáticos. No dice nada de lo que se ve en pantalla.
- **Revisión visual** significa ver fotogramas o el video en los tramos indicados y anotar en la ficha lo que se ve (menús, formularios, listas, textos de prompts). Hasta hacerlo, ningún video se declara comprendido en su parte visual.
- Lo visto en un video sigue siendo «Documentado»: solo una prueba en una cuenta pasa algo a «Capacidad comprobada».

## 2. Lista priorizada (15 videos)
Orden y motivo tomados de `sintesis-videos-2026-10-26.md` §6. Los tramos exactos y las preguntas están en la sección «Pendiente de revisión visual» o «Limitaciones» de cada ficha (`fichas/`); en la ficha de PuAodKZy2Vk (n.º 14) están en «Alcance» y «Procedimientos». No se repiten aquí.

| # | Video | Ficha | Qué hay que ver (resumen) |
|---|---|---|---|
| 1 | 9MhYFoERYWc (curso, cap. 2) | `2026-10-25-9MhYFoERYWc.md` | Menú de acciones, «éxito» frente a «continuar», ID de paso, asignación automática |
| 2 | 2GXEkvGrmfY (cap. 3) | `2026-10-25-2GXEkvGrmfY.md` | Formulario de plantilla de WhatsApp, columnas del disparador de datos, condición «and»/«o» |
| 3 | stHD9yO6cgA (cap. 5) | `2026-10-25-stHD9yO6cgA.md` | Prompt estructurado, generador de prompts (14:35-17:00 casi sin audio), «obtener datos de JSON» |
| 4 | TNzomMSxARY | `2026-10-25-TNzomMSxARY.md` | Texto del prompt de ventas de la plantilla, nombres de bloques y del reintento |
| 5 | uU8OKmZTniY (cap. 6) | `2026-10-25-uU8OKmZTniY.md` | Análisis de imagen, permisos, filtros y analíticas del CRM, interruptor del desencadenador |
| 6 | Eyov0r-NJdY (cap. 7) | `2026-10-25-Eyov0r-NJdY.md` | Ventana de asignación automática, permisos, disparador de notificación de WhatsApp |
| 7 | EMP9L_6Ygs4 (cap. 8) | `2026-10-25-EMP9L_6Ygs4.md` | Campos de Google Sheets, desencadenador «campo cambiado», error del disparador |
| 8 | I5yEgCuYJiU | `2026-10-25-I5yEgCuYJiU.md` | Punto amarillo, «Publicar», versiones, acciones por integración, límite de 15 MB |
| 9 | xzBXKSGKGK4 (cap. 4) | `2026-10-25-xzBXKSGKGK4.md` | Parámetros de la acción de IA (temperatura, tokens, memoria), operación «incrementar» |
| 10 | xcUd6HAyz28 | `2026-10-25-xcUd6HAyz28.md` | Integraciones > OpenAI, disparadores del asistente, Reportes > Gestionar |
| 11 | LGwaZCXByN0 | `2026-10-25-LGwaZCXByN0.md` | Lista completa de eventos y acciones de desencadenadores |
| 12 | druHoS6jJaY | `2026-10-25-druHoS6jJaY.md` | Formulario de la acción de pipeline, causa de la prueba fallida [06:13-07:21] |
| 13 | bWDa9oYqL3Y | `2026-10-25-bWDa9oYqL3Y.md` | Pantalla de secuencias y condiciones exactas |
| 14 | PuAodKZy2Vk (cap. 1) | `2026-10-24-PuAodKZy2Vk.md` | Tramo final sin texto, interruptor de IA, dónde se quita «connect user to human» |
| 15 | F6D42Ymd4iw | `2026-10-26-F6D42Ymd4iw.md` | Hueco 00:33-00:42 del registro de acciones por contacto |

Prioridad para auditar bots: 15, 1, 8, 11 y 14 primero (trazabilidad de lo que hizo el bot, publicación y versiones, desencadenadores, traspaso a humano); después los de IA (3, 4, 9, 10) y los de CRM (5, 6, 7, 12, 13, 2).

Otras demostraciones que necesitan imagen: casi todas las fichas tienen su sección «Pendiente de revisión visual» (no la tienen las tres del 2026-10-24: 82yhOAu6eNQ, ss3yKhsmuqM y PuAodKZy2Vk); las 10 transcripciones parciales (inventario) y los artículos de ayuda cuyos pasos dependen de capturas («pendientes de revisión visual» en la cobertura).

## 3. Cómo se haría y qué falta
Las vías A y B exigen peticiones a YouTube; mientras siga el 429 (P42, P43 y la prueba del 2026-10-27, P45) y la marca `estudio-videos/cache/PARAR-YOUTUBE`, **no se ejecutan**. La C la hace Henry por su cuenta y la D usa copias de Wayback; ninguna debe usarse para eludir el bloqueo.

| Vía | Herramienta disponible | Qué falta exactamente |
|---|---|---|
| A. Fotogramas con Watch | Watch está instalado (H3) | **Autorización**: H3 cubre solo subtítulos; los fotogramas exigen descargar el video (yt-dlp), algo no autorizado. **Capacidad sin comprobar**: si el entorno de `estudio-videos` puede extraer fotogramas (ffmpeg); no se comprobó ni se instala nada. Y que YouTube vuelva a atender sin 429 |
| B. Navegador (Claude in Chrome) | Extensión disponible en esta sesión | **Autorización** de Henry para abrir los 15 videos en su Chrome y capturar pantallas en los tramos de cada ficha. Usa la sesión del navegador de Henry, que cuenta como petición a YouTube con su sesión: hoy no está autorizado (sin cookies ni sesión) y choca con el bloqueo |
| C. Henry captura las pantallas | Ninguna nueva: el agente lee imágenes locales | Tiempo de Henry: abrir cada video en los tramos de la ficha, guardar capturas en `estudio-videos/capturas/<id>/` (fuera del repositorio) y avisar. El agente las anota en las fichas como «revisión visual» con la marca de tiempo |
| D. Capturas de los artículos de ayuda | WebFetch devuelve texto, no imágenes | **Autorización** para descargar las imágenes de los artículos (copias de Wayback) a una carpeta local. Cubre pasos de la plataforma, no los videos |

Recomendación: C para los 5 primeros si Henry quiere avanzar ya sin tocar el bloqueo; A o B solo cuando YouTube vuelva a atender y con la autorización correspondiente.

## 4. Criterio de terminado por video
La ficha añade una sección «Revisión visual» con cada tramo visto (marca de tiempo), lo que se ve, lo que corrige del audio y lo que sigue sin verse; el inventario cambia «Cobertura revisada» y el recuento «Con revisión visual»; un evaluador independiente compara las anotaciones con las capturas.
