# Traspaso automático · T-20261028-07 · comun

**Fecha**: 2026-10-28T10:31:04-05:00 · **Equipo**: coorsistemas · **Origen**: auto:registro · **Estado**: en_revision

**Objetivo**: Decisiones de Henry 2026-10-28: YouTube (pLRhzY en Chrome, prueba fechada y pendientes fechados), Lucid Academy 17-20, notebook y Skool, material del curso fuera de Git, scripts duraderos

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-10-28T094834-coorsistemas-T-20261028-07.md) y actualiza el estado de Git.

## Terminado
- pLRhzY_WRuc disponible en Chrome (publico, 1:10, es-asr, 2025-10-22); prueba unica QzKHJEoPip0 correcta; 33 fechados descargados sin 429
- 33 fichas (lotes 50-56) e inventario aprobados: 198 analizados, 14 parciales, 104 pendientes
- Lucid Academy: 20/20 transcripciones; duraciones comprobadas; 11, 15 y 19 parciales; notas 17-20 aprobadas fuera de Git
- Notebook: 5 textos de sesion y portada web leidos (36/134); notas aprobadas fuera de Git
- Skool: sesion de Henry comprobada; 12 cursos, 338 lecciones, texto de 281 leido; 12 notas aprobadas fuera de Git
- Scripts del descargador en estudio-videos/scripts/ con alcance de parada documentado; IDs con CR corregidos y script endurecido (prueba de parada 0 fallos)

## Propuesto
- tareas/propuesta-material-curso-2026-10-28.md: sacar el material del curso de los 3 commits locales sin subir (requiere autorizacion de Henry; no ejecutado)

## Pendiente
- Henry: autorizar o no la reescritura de d763eac/622a64a/edbe915 y no hacer push hasta decidir
- Henry: decidir sobre copias locales y analisis con IA frente al reglamento del curso; terminos de Skool sin revisar
- Henry: relanzar el descargador para los 13 fechados restantes (detenido por Claude Code por memoria baja)
- Cola aparte de 91 sin fecha (90 no determinados + pLRhzY disponible pero ilegible para yt-dlp)
- Henry: push cuando decida; U20 sigue pendiente

## Decisiones
- Notas del curso y de Skool fuera de Git hasta que Henry decida
- No se terminan procesos por nombre generico

## Evidencias
- `tareas/registro.md`
- `conocimiento/lucidbot/videos/inventario.md`
- `conocimiento/lucidbot/lucid-academy/inventario-c2.md`
- `conocimiento/lucidbot/notebook-c2/inventario.md`
- `conocimiento/lucidbot/skool/inventario-classroom.md`
- `tareas/propuesta-material-curso-2026-10-28.md`
- `conocimiento/lucidbot/videos/diagnostico-youtube-2026-10-27.md`

## Pruebas
- sh simparada/probar_parada.sh (estudio-videos/scripts): fallos=0
- bajar_todo.sh con IDs CRLF y Watch simulado: nombres sin retorno de carro
- python -m unittest discover -s pruebas (ejecutado por un evaluador): 415 OK, 1 omitida

## Bloqueos
- Descargador detenido por Claude Code (memoria baja); no se relanza sin Henry

## Siguiente acción
Presentar el resumen a Henry y esperar sus decisiones sobre la propuesta del curso y el relanzamiento del descargador

## Estado de Git (local)
- Rama: main · HEAD: edbe915
- Sincronización: 3 commit(s) sin subir, 0 sin bajar (según el último fetch); 48 archivo(s) con cambios sin commit
- Cambios sin commit: `conocimiento/lucidbot/lucid-academy/sesiones/c2-sesion-11.md`, `conocimiento/lucidbot/lucid-academy/sesiones/c2-sesion-15.md`, `conocimiento/lucidbot/notebook-c2/inventario.md`, `conocimiento/lucidbot/skool/inventario-classroom.md`, `conocimiento/lucidbot/videos/diagnostico-youtube-2026-10-27.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-1k5UK3fZdPM.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-2nD96EKYkCI.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-4c3xajW0ghA.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-5MSjo1fT0bE.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-6F_54qxKZlM.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-7clMwdZYLpY.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-BOrQPP00mNs.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-CO7n_cFPh_s.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-CjIAUtZ5K5Y.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-DGruAkeLxcc.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-G-A-X4WgnDE.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-IgPa4SsbFAQ.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-K5W8n9ZfA58.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-Kk_2XplqB6k.md`, `conocimiento/lucidbot/videos/fichas/2026-10-28-OEC7_Xgw1fk.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261028-07",
 "objetivo": "Decisiones de Henry 2026-10-28: YouTube (pLRhzY en Chrome, prueba fechada y pendientes fechados), Lucid Academy 17-20, notebook y Skool, material del curso fuera de Git, scripts duraderos",
 "cliente": "comun",
 "estado": "en_revision",
 "siguiente_accion": "Presentar el resumen a Henry y esperar sus decisiones sobre la propuesta del curso y el relanzamiento del descargador",
 "terminado": [
  "pLRhzY_WRuc disponible en Chrome (publico, 1:10, es-asr, 2025-10-22); prueba unica QzKHJEoPip0 correcta; 33 fechados descargados sin 429",
  "33 fichas (lotes 50-56) e inventario aprobados: 198 analizados, 14 parciales, 104 pendientes",
  "Lucid Academy: 20/20 transcripciones; duraciones comprobadas; 11, 15 y 19 parciales; notas 17-20 aprobadas fuera de Git",
  "Notebook: 5 textos de sesion y portada web leidos (36/134); notas aprobadas fuera de Git",
  "Skool: sesion de Henry comprobada; 12 cursos, 338 lecciones, texto de 281 leido; 12 notas aprobadas fuera de Git",
  "Scripts del descargador en estudio-videos/scripts/ con alcance de parada documentado; IDs con CR corregidos y script endurecido (prueba de parada 0 fallos)"
 ],
 "propuesto": [
  "tareas/propuesta-material-curso-2026-10-28.md: sacar el material del curso de los 3 commits locales sin subir (requiere autorizacion de Henry; no ejecutado)"
 ],
 "pendiente": [
  "Henry: autorizar o no la reescritura de d763eac/622a64a/edbe915 y no hacer push hasta decidir",
  "Henry: decidir sobre copias locales y analisis con IA frente al reglamento del curso; terminos de Skool sin revisar",
  "Henry: relanzar el descargador para los 13 fechados restantes (detenido por Claude Code por memoria baja)",
  "Cola aparte de 91 sin fecha (90 no determinados + pLRhzY disponible pero ilegible para yt-dlp)",
  "Henry: push cuando decida; U20 sigue pendiente"
 ],
 "decisiones": [
  "Notas del curso y de Skool fuera de Git hasta que Henry decida",
  "No se terminan procesos por nombre generico"
 ],
 "evidencias": [
  "`tareas/registro.md`",
  "`conocimiento/lucidbot/videos/inventario.md`",
  "`conocimiento/lucidbot/lucid-academy/inventario-c2.md`",
  "`conocimiento/lucidbot/notebook-c2/inventario.md`",
  "`conocimiento/lucidbot/skool/inventario-classroom.md`",
  "`tareas/propuesta-material-curso-2026-10-28.md`",
  "`conocimiento/lucidbot/videos/diagnostico-youtube-2026-10-27.md`"
 ],
 "pruebas": [
  "sh simparada/probar_parada.sh (estudio-videos/scripts): fallos=0",
  "bajar_todo.sh con IDs CRLF y Watch simulado: nombres sin retorno de carro",
  "python -m unittest discover -s pruebas (ejecutado por un evaluador): 415 OK, 1 omitida"
 ],
 "bloqueos": [
  "Descargador detenido por Claude Code (memoria baja); no se relanza sin Henry"
 ],
 "fecha": "2026-10-28T10:31:04-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:registro",
 "git": {
  "rama": "main",
  "head": "edbe915",
  "upstream": "origin/main",
  "cambios": [
   "conocimiento/lucidbot/lucid-academy/sesiones/c2-sesion-11.md",
   "conocimiento/lucidbot/lucid-academy/sesiones/c2-sesion-15.md",
   "conocimiento/lucidbot/notebook-c2/inventario.md",
   "conocimiento/lucidbot/skool/inventario-classroom.md",
   "conocimiento/lucidbot/videos/diagnostico-youtube-2026-10-27.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-1k5UK3fZdPM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-2nD96EKYkCI.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-4c3xajW0ghA.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-5MSjo1fT0bE.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-6F_54qxKZlM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-7clMwdZYLpY.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-BOrQPP00mNs.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-CO7n_cFPh_s.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-CjIAUtZ5K5Y.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-DGruAkeLxcc.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-G-A-X4WgnDE.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-IgPa4SsbFAQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-K5W8n9ZfA58.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-Kk_2XplqB6k.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-OEC7_Xgw1fk.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-QXz6ZG4VcVo.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-Qxypo_8Ke8c.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-QzKHJEoPip0.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-TRoJnaUJUXo.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-VazubKwtCj8.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-WYrw2xWOoY0.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-XhDnB5GquxA.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-bsTJmeiqz3M.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-caizwd57Eag.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-cy_X0UzIbzk.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-i6TvI6M40RU.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-jAoDVFwzrRo.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-usgqwuH5cFc.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-wzw7vl8pnzI.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-xMCGMKXM84w.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-xbqQiT3coI4.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-z7myI12aOg8.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-28-zoM35bDFv4U.md",
   "conocimiento/lucidbot/videos/inventario.md",
   "docs/estado-maestro.md",
   "docs/estado.md",
   "onocimiento/lucidbot/lucid-academy/inventario-c2.md",
   "tareas/propuesta-material-curso-2026-10-28.md",
   "tareas/registro.md",
   "tareas/supervisor/estado.json",
   "tareas/supervisor/rondas/R-20261028-04.md",
   "tareas/traspasos/2026-10-28T094834-coorsistemas-T-20261028-07.md",
   "tareas/traspasos/auto/coorsistemas.md"
  ],
  "sincronizacion": "3 commit(s) sin subir, 0 sin bajar (según el último fetch); 48 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-10-28T094834-coorsistemas-T-20261028-07.md",
 "huella": "bff81f3bc209b22c"
}
-->
