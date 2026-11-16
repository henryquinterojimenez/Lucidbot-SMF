# Traspaso automático · T-20261110-02 · comun

**Fecha**: 2026-11-14T17:36:28-05:00 · **Equipo**: coorsistemas · **Origen**: auto:pre_compact · **Estado**: en_revision

**Objetivo**: Completar el conocimiento de Lucid: Skool, centro de ayuda y videos del canal

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-11-14T164225-coorsistemas-T-20261110-02.md) y actualiza el estado de Git.

## Terminado
- Vigía semanal de Skool: agente vigia-skool, skill revisar-skool, lógica con 12 pruebas, aviso en el informe de inicio, índice base de 336 lecciones fuera de Git
- Dos videos nuevos del canal leídos enteros y con ficha (Wgl_0ZCR-jE y GD-xPeLwPso)
- Auditoría de las lecciones de Skool contra el registro: ninguna falta
- Auditoría del centro de ayuda: 195 artículos, ninguno sin registrar; 3 leídos por primera vez, 2 actualizados

## Propuesto
- Anexo de Skool corregido, pendiente de pasar a los catálogos comunes

## Pendiente
- Henry: quién escucha los 8 videos de Skool sin subtítulo
- Henry: aprobar la integración del anexo en los catálogos
- Henry: decidir si se avisa a LucidBot de la clave visible en un artículo público del centro de ayuda
- Henry: decidir si se relee con pista completa el resto de cursos de Skool
- Centro de ayuda: imágenes de 180 artículos sin leer; comparación de texto completo de 185 artículos vigentes; un video sin transcripción
- Retirar las citas al artículo de Dropi V2, que ya no existe
- Commit: no hecho

## Decisiones
- El vigía no se ejecuta desatendido: Skool exige la sesión de Henry en Chrome; se avisa al iniciar sesión cuando hay un domingo sin revisar

## Evidencias
- `herramientas/botops/vigia_skool.py`
- `pruebas/test_vigia_skool.py`
- `herramientas/skool/indice.js`
- `tareas/vigia-skool.json`
- `conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md`
- `conocimiento/lucidbot/videos/fichas/2026-11-14-Wgl_0ZCR-jE.md`

## Pruebas
- python herramientas/validar_config.py -> Configuración válida
- python -m unittest discover -s pruebas -> Ran 876 tests, OK (skipped=1)

## Bloqueos
- El agente no puede oír audio ni leer el texto de las capturas del centro de ayuda de forma masiva

## Siguiente acción
Primera revisión semanal de Skool cuando el informe de inicio lo avise; esperar las decisiones de Henry

## Estado de Git (local)
- Rama: main · HEAD: b6f7066
- Sincronización: 81 commit(s) sin subir, 0 sin bajar (según el último fetch); 76 archivo(s) con cambios sin commit
- Cambios sin commit: `.claude/agents/vigia-skool.md`, `.claude/skills/revisar-skool/SKILL.md`, `ANDOFF.md`, `clientes/mi-futuro/evaluaciones/2026-11-08-correcciones-24h/resultado.json`, `clientes/mi-futuro/propuestas/2026-11-08-construccion-p2p3-carpeta.md`, `clientes/neumocesar/politica.json`, `commands/auditar.md`, `conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md`, `conocimiento/lucidbot/ecosistema/lucidcalls.md`, `conocimiento/lucidbot/ecosistema/lucidvoice.md`, `conocimiento/lucidbot/fuentes.md`, `conocimiento/lucidbot/procedimientos/evaluacion-lucidbot-2026-11-10.json`, `conocimiento/lucidbot/procedimientos/evaluacion-sales-calls-voice-2026-11-10.json`, `conocimiento/lucidbot/procedimientos/lucidbot.md`, `conocimiento/lucidbot/procedimientos/lucidcalls.md`, `conocimiento/lucidbot/procedimientos/lucidsales.md`, `conocimiento/lucidbot/procedimientos/lucidvoice.md`, `conocimiento/lucidbot/sintesis-plataforma-api-crm.md`, `conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-bootcamp-1-shopify.json`, `conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-bootcamp-3-2.json`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261110-02",
 "objetivo": "Completar el conocimiento de Lucid: Skool, centro de ayuda y videos del canal",
 "cliente": "comun",
 "estado": "en_revision",
 "siguiente_accion": "Primera revisión semanal de Skool cuando el informe de inicio lo avise; esperar las decisiones de Henry",
 "terminado": [
  "Vigía semanal de Skool: agente vigia-skool, skill revisar-skool, lógica con 12 pruebas, aviso en el informe de inicio, índice base de 336 lecciones fuera de Git",
  "Dos videos nuevos del canal leídos enteros y con ficha (Wgl_0ZCR-jE y GD-xPeLwPso)",
  "Auditoría de las lecciones de Skool contra el registro: ninguna falta",
  "Auditoría del centro de ayuda: 195 artículos, ninguno sin registrar; 3 leídos por primera vez, 2 actualizados"
 ],
 "propuesto": [
  "Anexo de Skool corregido, pendiente de pasar a los catálogos comunes"
 ],
 "pendiente": [
  "Henry: quién escucha los 8 videos de Skool sin subtítulo",
  "Henry: aprobar la integración del anexo en los catálogos",
  "Henry: decidir si se avisa a LucidBot de la clave visible en un artículo público del centro de ayuda",
  "Henry: decidir si se relee con pista completa el resto de cursos de Skool",
  "Centro de ayuda: imágenes de 180 artículos sin leer; comparación de texto completo de 185 artículos vigentes; un video sin transcripción",
  "Retirar las citas al artículo de Dropi V2, que ya no existe",
  "Commit: no hecho"
 ],
 "decisiones": [
  "El vigía no se ejecuta desatendido: Skool exige la sesión de Henry en Chrome; se avisa al iniciar sesión cuando hay un domingo sin revisar"
 ],
 "evidencias": [
  "`herramientas/botops/vigia_skool.py`",
  "`pruebas/test_vigia_skool.py`",
  "`herramientas/skool/indice.js`",
  "`tareas/vigia-skool.json`",
  "`conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md`",
  "`conocimiento/lucidbot/videos/fichas/2026-11-14-Wgl_0ZCR-jE.md`"
 ],
 "pruebas": [
  "python herramientas/validar_config.py -> Configuración válida",
  "python -m unittest discover -s pruebas -> Ran 876 tests, OK (skipped=1)"
 ],
 "bloqueos": [
  "El agente no puede oír audio ni leer el texto de las capturas del centro de ayuda de forma masiva"
 ],
 "fecha": "2026-11-14T17:36:28-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:pre_compact",
 "git": {
  "rama": "main",
  "head": "b6f7066",
  "upstream": "origin/main",
  "cambios": [
   ".claude/agents/vigia-skool.md",
   ".claude/skills/revisar-skool/SKILL.md",
   "ANDOFF.md",
   "clientes/mi-futuro/evaluaciones/2026-11-08-correcciones-24h/resultado.json",
   "clientes/mi-futuro/propuestas/2026-11-08-construccion-p2p3-carpeta.md",
   "clientes/neumocesar/politica.json",
   "commands/auditar.md",
   "conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md",
   "conocimiento/lucidbot/ecosistema/lucidcalls.md",
   "conocimiento/lucidbot/ecosistema/lucidvoice.md",
   "conocimiento/lucidbot/fuentes.md",
   "conocimiento/lucidbot/procedimientos/evaluacion-lucidbot-2026-11-10.json",
   "conocimiento/lucidbot/procedimientos/evaluacion-sales-calls-voice-2026-11-10.json",
   "conocimiento/lucidbot/procedimientos/lucidbot.md",
   "conocimiento/lucidbot/procedimientos/lucidcalls.md",
   "conocimiento/lucidbot/procedimientos/lucidsales.md",
   "conocimiento/lucidbot/procedimientos/lucidvoice.md",
   "conocimiento/lucidbot/sintesis-plataforma-api-crm.md",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-bootcamp-1-shopify.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-bootcamp-3-2.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-bootcamp-5-4.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-lote-d-reevaluacion.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-lote-d.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-lote-e.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-lote-f.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10-reevaluacion-y-lote-c.json",
   "conocimiento/lucidbot/videos/evaluacion-fichas-2026-11-10.json",
   "conocimiento/lucidbot/videos/fichas/2026-11-10--FvIqGLXd8M.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10--i3l2Fac5E4.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-7H6eVHcNO1I.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-7_E1h-vyOD8.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-BkkoGfNWIHY.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-DCVDVzsXXec.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-EJWjxo93f3w.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-I1AEP64L69o.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-Kt_qjYcZ8Ss.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-NE_Z6v_3beE.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-RoFpP1FtWBk.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-X09zm4AF2Qg.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-Zijw0KKc-AI.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-a4ya3UbN9-A.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-k7GN87Z2drQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-nOaoUeunLTE.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-q627QELzPSQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-qvmm3JVWFbs.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-rdAIW-WUl5o.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-rryUW1rK8FU.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-sRAWZP8fjqw.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-toTIz8rp-Is.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-wacql88rWz4.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-wmwdrmZcr1s.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-10-x-yglYD1wGM.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-14-GD-xPeLwPso.md",
   "conocimiento/lucidbot/videos/fichas/2026-11-14-Wgl_0ZCR-jE.md",
   "conocimiento/lucidbot/videos/inventario.md",
   "docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md",
   "docs/estado.md",
   "docs/guia-auditoria-gerencial-chatbot.md",
   "docs/guia-replicar-n8n-en-otro-proyecto.md",
   "herramientas/botops/vigia_skool.py",
   "herramientas/hooks/traspaso_hook.py",
   "herramientas/skool/indice.js",
   "herramientas/skool/subtitulos.js",
   "motores/claude/README.md",
   "pruebas/test_vigia_skool.py",
   "skills/auditar/auditar.md",
   "tareas/borrador-solicitud-permiso-lucidbot-2026-10-28.md",
   "tareas/registro.md",
   "tareas/traspasos/2026-11-10T131158-coorsistemas-T-20261110-01.md",
   "tareas/traspasos/2026-11-11T093752-coorsistemas-T-20261110-02.md",
   "tareas/traspasos/2026-11-12T113406-coorsistemas-T-20261110-02.md",
   "tareas/traspasos/2026-11-14T061758-coorsistemas-T-20261110-02.md",
   "tareas/traspasos/2026-11-14T130512-coorsistemas-T-20261110-02.md",
   "tareas/traspasos/2026-11-14T164225-coorsistemas-T-20261110-02.md",
   "tareas/traspasos/auto/coorsistemas.md",
   "tareas/vigia-skool.json"
  ],
  "sincronizacion": "81 commit(s) sin subir, 0 sin bajar (según el último fetch); 76 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-11-14T164225-coorsistemas-T-20261110-02.md",
 "huella": "d4035bf54f80a041"
}
-->
