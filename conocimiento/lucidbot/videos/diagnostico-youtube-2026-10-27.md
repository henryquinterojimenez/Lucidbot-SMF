# YouTube: diagnóstico manual asistido y propuesta para reanudar

**Fecha**: 2026-10-27 · **Tarea**: T-20261027-30 · **Cliente**: comun. Sin descargas con yt-dlp en esta intervención (instrucción de Henry).

## 1. Prueba con Claude in Chrome (un solo video)
- Video: Yjm29k_AnUg (4:03), el que dio 429 con yt-dlp cuatro veces (P42, P43, P45).
- Resultado: la página abrió **sin verificación ni inicio de sesión pedidos**, el video se reprodujo (se pausó a los pocos segundos) y el botón «Show transcript» ofreció la pista **«English (auto-generated)»** con 93 segmentos.
- Se leyó solo esa transcripción, como prueba autorizada. Ficha: `fichas/2026-10-27-Yjm29k_AnUg.md`; copia local en `estudio-videos/cache/`. La pestaña se cerró.
- El navegador tenía una sesión de Google iniciada. No se exportaron cookies ni se usaron proxies; la sesión del navegador sí forma parte de la petición, a diferencia de yt-dlp.
- Conclusión: el 429 de yt-dlp no impide ver el video en el navegador. **No demuestra** por qué yt-dlp recibe 429, ni que leer transcripciones en el navegador a escala no tenga sus propios límites. Probable causa del 429 en este video: no tiene pista original en español y la que pedía Watch era una traducción automática (hipótesis, sin comprobar).

## 2. Configuración real del descargador
- Script `bajar_lote.sh` (temporal de la sesión) → Watch v0.3.2 (`watch.py --engine local --detail transcript --no-whisper --sub-lang es`) → yt-dlp 2026.10.21 del entorno de `estudio-videos/`.
- Por video, Watch lanza **dos procesos de yt-dlp**: uno de metadatos (`--skip-download --write-info-json`) y otro de subtítulos (`--load-info-json … --write-auto-subs --sub-langs -all,^es$`). Ante un fallo de subtítulos, yt-dlp prueba **otra URL por su cuenta** («trying with URL …»), así que un 429 ya incluye un reintento interno.
- Concurrencia 1 (en serie); pausa fija de 8 s entre videos y ninguna dentro de un video; sin `--sleep-requests` ni `--sleep-subtitles`; reintentos de yt-dlp por defecto.
- Caché: si existe `cache/<id>.es.md` con segmentos se salta el video; `bajar_lote.sh` sobrescribe `cache/<id>.es.err` en cada intento (los `.429-*.err` anteriores se conservaron porque se renombraron a mano); la marca `cache/PARAR-YOUTUBE` impide nuevas peticiones hasta que una persona la levante.
- Historial de hoy (corregido tras la evaluación independiente, según las fechas de la caché): entre las 11:06 y las 11:57, 61 ejecuciones de Watch, 60 correctas y una con 429 (ycYLwQCq6E4, P49): unas 1,2 por minuto (≈70 por hora). El 2026-10-26: 56 descargas en ~27 min hasta el 429 (P42).

## 3. Propuesta para la futura reanudación (no aplicada)
Ninguna configuración evita con seguridad un 429: YouTube decide sus límites y no los publica. Lo que sigue solo reduce el ritmo y el impacto.

| Aspecto | Hoy | Propuesta |
|---|---|---|
| Concurrencia | 1 | 1 (sin cambios) |
| Pausa entre videos | 8 s fija (ya se usaron 30-45 s en T-20261027-32, P50) | 30-45 s con variación aleatoria (ver §3.1) |
| Pausa dentro del video | ninguna | `--sleep-requests 2` y `--sleep-subtitles 5` en yt-dlp |
| Tope por hora | ninguno (≈70 videos/h el 2026-10-27) | techo de 40 intentos en cualquier ventana de 60 min y pausa de 10 min cada 20 (ver §3.1) |
| Reintentos | internos de yt-dlp | `--retries 1 --extractor-retries 1`; ninguno ante 429 (parada) |
| Idioma | Watch ya consulta los metadatos y no pide subtítulos si no hay ninguna clave `es`; pero en un video en otro idioma YouTube ofrece una pista `es` **traducida automáticamente**, y esa fue la petición que dio 429 en Yjm29k_AnUg | no pedir la pista `es` cuando solo existe como traducción automática; registrar «sin español original» y decidir aparte si se usa la pista del idioma original |
| Caché | por archivo `.es.md` | igual, más un registro por video con fecha, intento y resultado para no repetir intentos entre bloques |
| Parada | primer 429 o verificación (la detección buscaba «429» en todo el `.err` y dio un falso positivo con el nombre de una carpeta temporal, P50) | primer 429 o verificación detectados **solo en los mensajes de error HTTP de yt-dlp**; además, parar ante un fallo local (yt-dlp no se ejecuta, FileNotFoundError) en vez de registrarlo como «sin subtítulos»; reanudar solo con instrucción de Henry |

Cómo aplicarlo, a decidir: Watch no expone esas opciones de yt-dlp; habría que pasar un archivo de configuración de yt-dlp propio del entorno de `estudio-videos` o llamar a yt-dlp directamente. Ambas cosas cambian la herramienta instalada (ADR 0014) y requieren aprobación.

### 3.1 Cómo se combinan las pausas y el tope (aclaración pedida por Henry, 2026-10-27, T-20261027-36)
La tabla mezclaba tres controles sin decir cuál manda. Regla única propuesta, en este orden:
1. **Pausa aleatoria de 30-45 s** después de cada video, se haya descargado o haya fallado. Es la que fija el ritmo normal.
2. **Pausa de 10 min** después de cada 20 intentos seguidos.
3. **Tope de 40 intentos en cualquier ventana de 60 min** (ventana móvil, contando también los fallidos y los «sin subtítulos»). Es un techo de seguridad: antes de cada intento se cuenta cuántos hubo en los últimos 60 min y, si ya son 40, se espera hasta que el más antiguo salga de la ventana. No es una cuota que haya que alcanzar.

Ritmo esperado (estimación, no medición): el 2026-10-27 hubo ≈70 videos/h con pausa fija de 8 s, es decir, ≈51 s por ciclo, de los que ≈43 s serían de procesamiento. Con una pausa media de 37,5 s, el ciclo sería de ≈80 s (≈45 por hora). Si se añade la pausa de 10 min cada 20, cada bloque de 20 tarda ≈37 min, unos **32 por hora**. Por tanto, con las pausas el tope de 40 normalmente **no llega a actuar**; solo frena si el procesamiento se vuelve más rápido de lo estimado. `--sleep-requests` y `--sleep-subtitles` alargan aún más cada ciclo. Con ≈32 por hora, los 146 pendientes llevarían **unas 4,5 a 5 horas** (corrige la cifra de «unas 4 horas» que figuraba aquí).

Ninguna de estas cifras evita un 429 ni otras respuestas limitadas: YouTube no publica sus límites. Parada: ante el primer 429 o verificación (detectados según la tabla de la §3) o un fallo local de yt-dlp, se detiene y se espera la instrucción de Henry. Sobre los metadatos sin pistas: en P50 solo se observó en **un** video (kmiTBXhYt3k); los demás «sin subtítulos» de esa tarde fueron un fallo local (yt-dlp no se ejecutó), así que no está demostrado que YouTube devolviera respuestas degradadas. Si al reanudar el primer video llega sin pistas ni idioma, conviene parar y comprobarlo en la interfaz antes de seguir. La propuesta en su conjunto **sigue sin aplicarse**; solo la pausa de 30-45 s se usó ya, en T-20261027-32.

Alternativa ya observada: la transcripción de la interfaz de YouTube en el navegador. Solo se autorizó para un video; usarla para más exige una autorización expresa y no debe usarse para eludir un bloqueo.

## 4. Parada del descargador (T-20261028-01, autorización de Henry del 2026-10-28)
**Incidente que la motiva (P52)**: el 2026-10-28 a las ~00:06 se pidió detener las descargas con TaskStop; se detuvo el proceso que había lanzado el script, pero el script siguió vivo, bajó 4 videos más y paró por sí solo a las 00:09:31. Que terminara solo no resolvía el fallo.

**Corrección** (script temporal de la sesión `bajar_todo.sh` y nuevo `parar_bajar.sh`; no cambia Watch ni yt-dlp):
- Watch se lanza en segundo plano y el script lo vigila cada segundo; si hay que parar, mata el **árbol completo** (Watch y su yt-dlp) con `taskkill /T` sobre el PID de Windows.
- Motivos de parada revisados cada segundo, también durante las pausas: muerte del proceso que lanzó el script (el caso de TaskStop), marca `cache/DETENER-DESCARGAS` (la crea `parar_bajar.sh`), marca de bloqueo `cache/PARAR-YOUTUBE` y señales TERM, INT o HUP.
- `parar_bajar.sh`: crea la marca, envía TERM al script (PID guardado en el candado) y, si a los 5 s sigue vivo, mata su árbol.
- Cada parada queda en `registro-descargas.tsv` con su motivo.
- De paso: los intentos se anotan en `cache/intentos.tsv` y se aplica el techo de 40 en cualquier ventana de 60 min con los intentos acumulados de ejecuciones anteriores; la clasificación usa solo las líneas de error de yt-dlp/Watch (el código de salida se registra).

**Prueba con procesos simulados** (sin peticiones a YouTube; un falso Watch, python nativo, lanza un falso yt-dlp y ambos escriben un latido cada 0,5 s): caso A, `parar_bajar.sh` durante una descarga; caso B, se mata solo el `bash` que lanzó el script; caso C, parada durante la pausa entre videos. Resultado: en los tres casos, 1 inicio (no empezó otra descarga), 0 latidos vivos a los 4 s y a los 7 s, script terminado y candado liberado; el registro anota el motivo («señal de parada recibida», «murió el proceso que lanzó el script», «orden de detener»). Pendiente de evaluación independiente.

**Primera evaluación independiente: NO APROBADA** (2026-10-28). Los casos A, B y C pasaban, pero:
- (alta) si la señal de parada llegaba justo después de lanzar Watch y antes de guardar su PID, el script registraba la parada y salía, y Watch con su yt-dlp seguían vivos hasta terminar el video (reproducido 4 de 44 veces); `parar_bajar.sh` decía «detenido»;
- (media) si el script moría por SIGKILL, Watch quedaba huérfano y el candado también;
- (bajas) un candado vacío si se cruzaban la marca y la señal; `DETENER-DESCARGAS` no documentada; el texto decía que se clasificaba por el código de salida, que en realidad solo se registra; la prueba no detectaba la carrera ni el SIGKILL.
- Además, al rehacer la prueba se vio que la función que contaba latidos le pasaba a Python una ruta de MSYS que no entendía, así que **siempre daba 0**: los «0 latidos» de la primera prueba no demostraban nada. Ahora la prueba exige ver latidos antes de parar.

**Segunda corrección**:
- la parada mata `${hijo:-$!}` (si la señal llega justo tras lanzar Watch, `$!` ya tiene su PID) y además el árbol cuyo PID de Windows queda guardado en el candado; una segunda señal ya no corta la limpieza;
- `parar_bajar.sh` mata ese árbol guardado aunque el script haya muerto, y limpia el candado huérfano; antes de matar un PID guardado comprueba que sigue siendo un `python.exe`;
- `DETENER-DESCARGAS` y `PARAR-YOUTUBE` no se borran solas: para reanudar, una persona las aparta;
- la clasificación usa solo las líneas de error de yt-dlp/Watch; el código de salida de Watch se registra, no clasifica.

**Prueba simulada ampliada** (sin red; latidos cada 0,2 s, vivos si tienen menos de 0,8 s): A, B y C como antes (ahora con latidos comprobados antes de parar); D, señales TERM en torno al instante de lanzar Watch; E, SIGKILL directo al script y después `parar_bajar.sh`. Resultado: A, B, C y E correctos (1 inicio, 0 latidos a los 2 y 4 s, script terminado, candado liberado; en E, Watch huérfano visto antes y eliminado por `parar_bajar.sh`). D con 40 señales: **6 huérfanos con la versión anterior** (la prueba detecta el fallo) y **0 con la corregida**. Número de `python.exe` igual al inicial al terminar. Límites (segunda evaluación independiente: **APROBADA**, 2026-10-28): un SIGKILL al script no se puede interceptar. Si llega después de guardar el PID de Windows de Watch, `parar_bajar.sh` mata el árbol huérfano; si llega en la ventana de unos 50-70 ms entre lanzar Watch y guardar su PID, **Watch sigue hasta terminar ese video** y `parar_bajar.sh` no lo encuentra (15 de 100 en la prueba del evaluador); no empieza otra descarga. Una señal TERM antes de instalar las trampas deja un candado vacío (lo limpia `parar_bajar.sh`). La salvaguarda contra PID reutilizado solo comprueba que sea un `python.exe`. Si el script se lanza con `bash -c "sh …"`, bash hace `exec` y matar al lanzador equivale a un SIGKILL del script. **La forma correcta de parar es siempre `parar_bajar.sh`, también después de un TaskStop.**

**Actualización 2026-10-28 (T-20261028-07)**:
- **Ubicación durable.** Los scripts revisados (`bajar_todo.sh`, `parar_bajar.sh`, `limpiar_subs.py` y la prueba `simparada/`) se movieron del scratchpad de la sesión a `DESARROLLOS_IA/estudio-videos/scripts/`, fuera de Git y sin secretos. Se ejecutan desde `estudio-videos/` con `sh scripts/bajar_todo.sh ID…`. La prueba simulada se repitió en la nueva ubicación: `fallos=0`.
- **Alcance real de la parada.** La parada **no es inmediata**:
  - El script revisa la orden cada segundo y `parar_bajar.sh` espera hasta 5 s antes de forzarla, así que tarda entre ~1 y 6 s.
  - En el caso normal mata el video en curso y no empieza otro.
  - Caso documentado: si el script muere por SIGKILL en la ventana de ~50-70 ms entre lanzar Watch y guardar su PID, **ese video puede terminar por su cuenta**, aunque no empieza otro.
- **Procesos.** Solo se terminan procesos cuya pertenencia a la tarea esté comprobada, es decir, el árbol con el PID guardado y verificado como `python.exe` propio. Nunca se termina un proceso por su nombre genérico.
- **«This video is not available».** pLRhzY_WRuc, abierto en Chrome, es un video público de 1:10 con subtítulos automáticos en español, publicado el 2025-10-22. El error de yt-dlp **no era propiedad del video**. La causa sigue sin determinar; es posible que influya la falta de un runtime de JavaScript (yt-dlp lo advierte). Los videos sin fecha quedan en cola aparte con «disponibilidad no determinada». La prueba única con un pendiente fechado, QzKHJEoPip0, funcionó (37 segmentos).
