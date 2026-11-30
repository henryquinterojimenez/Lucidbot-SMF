# Traspaso automático · T-20261129-01 · mi-futuro

**Fecha**: 2026-11-29T04:18:02-05:00 · **Equipo**: coorsistemas · **Origen**: auto:pre_compact · **Estado**: hecha

**Objetivo**: Mi Futuro: acceso completo en nivel 3 sobre la cuenta LucidBot [TEL…46] (ADR 0030)

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-11-29T020823-coorsistemas-T-20261129-01.md) y actualiza el estado de Git.

## Terminado
- Henry aplicó clientes/mi-futuro/politica.json (nivel 3, aprobador henry, 821 recursos); contenido idéntico a la propuesta, comprobado
- Henry copió la autorización 2026-11-29-acceso-completo.json; hash idéntico a la propuesta
- Henry cambió ETAPA_NIVEL_MAXIMO de 2 a 3 en politica.py (única línea en el diff)
- La propuesta recuperó los 109 recursos de pruebas (carpeta 855269, PRUEBA_BVA_*) y recursos_hojas, que se iban a perder; la reversión exacta está en politica-anterior.json
- El conector bloquea toda escritura en /broadcasts en cualquier nivel (difusión masiva)
- ADR 0030 escrito y añadido al índice; estado.md y registro.md actualizados; commit local 55cb6b4 sin push

## Propuesto
- Texto nuevo de AGENTS.md §2.3 (hoy dice «Nivel 1-2 para todos los clientes»): debe reflejar el ADR 0030

## Pendiente
- Claude: inventario por GET en clientes/mi-futuro/auditorias/2026-11-29-inventario-recursos.md (citado por politica.json; aún no existe)
- Henry: aplicar el cambio de AGENTS.md §2.3
- Revisar los 3 fallos de la suite ajenos al cambio: higiene x2 (3 archivos de mi-futuro) y H8 (deny de settings)
- Retomar T-20261120-01 (correcciones del BVA v2)

## Decisiones
- Henry eligió acceso a todos los recursos de la cuenta [TEL…46], incluida producción (se le recomendó solo pruebas)
- ADR numerado 0030 para coincidir con politica.json; entre 0018 y 0030 no hay ADR

## Evidencias
- `docs/decisiones/0030-nivel-3-mi-futuro.md`
- `clientes/mi-futuro/politica.json`
- `clientes/mi-futuro/autorizaciones/2026-11-29-acceso-completo.json`
- `clientes/mi-futuro/propuestas/2026-11-29-acceso-completo/politica-anterior.json`
- `herramientas/botops/conector_lucidbot.py`

## Pruebas
- politica.permitir() con la autorización: PERMITIDO en escritura_externa, envio_mensaje, publicacion, campana y monitoreo_programado (flujo [TEL…20], campo PRUEBA_BVA_bva_pago, /contacts/{contact_id}/send/text); BLOQUEADO en otra cuenta, difusion_masiva, cruce_clientes, cambiar_politica y con autorización de otro cliente
- cli.py permitir sin autorización: BLOQUEADO «requiere autorización previa» (el CLI no carga autorizaciones)
- python -m unittest discover -s pruebas: 903 pruebas, 3 fallos ajenos (test_configuracion_actual, test_puerta_por_cliente_auditado[mi-futuro], test_sin_telefonos_ni_documentos_en_archivos_versionados), 1 omitida
- python herramientas/validar_config.py: Configuración válida (4 avisos de longitud en skills de terceros)

## Bloqueos
- (ninguno)

## Siguiente acción
Generar el inventario por GET de la cuenta [TEL…46] y luego retomar las correcciones del BVA (T-20261120-01)

## Estado de Git (local)
- Rama: main · HEAD: 3ac3a6c
- Sincronización: 10 commit(s) sin subir, 57 sin bajar (según el último fetch); 8 archivo(s) con cambios sin commit
- Cambios sin commit: `clientes/mi-futuro/campanas/trasnochon-sn/plan-oleadas.md`, `clientes/mi-futuro/versiones/2026-11-29-trasnochon/cambios-produccion.md`, `clientes/mi-futuro/versiones/2026-11-29-trasnochon/linea-base.json`, `lientes/mi-futuro/campanas/trasnochon-sn/PROMPT_CAMPANA_TRASNOCHON.md`, `motores/claude/prompts/acceso-completo-cliente.md`, `pruebas/datos-sinteticos/bva-multimedia/audio-sintetico.mp3`, `tareas/traspasos/2026-11-29T020823-coorsistemas-T-20261129-01.md`, `tareas/traspasos/auto/coorsistemas.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261129-01",
 "objetivo": "Mi Futuro: acceso completo en nivel 3 sobre la cuenta LucidBot [TEL…46] (ADR 0030)",
 "cliente": "mi-futuro",
 "estado": "hecha",
 "siguiente_accion": "Generar el inventario por GET de la cuenta [TEL…46] y luego retomar las correcciones del BVA (T-20261120-01)",
 "terminado": [
  "Henry aplicó clientes/mi-futuro/politica.json (nivel 3, aprobador henry, 821 recursos); contenido idéntico a la propuesta, comprobado",
  "Henry copió la autorización 2026-11-29-acceso-completo.json; hash idéntico a la propuesta",
  "Henry cambió ETAPA_NIVEL_MAXIMO de 2 a 3 en politica.py (única línea en el diff)",
  "La propuesta recuperó los 109 recursos de pruebas (carpeta 855269, PRUEBA_BVA_*) y recursos_hojas, que se iban a perder; la reversión exacta está en politica-anterior.json",
  "El conector bloquea toda escritura en /broadcasts en cualquier nivel (difusión masiva)",
  "ADR 0030 escrito y añadido al índice; estado.md y registro.md actualizados; commit local 55cb6b4 sin push"
 ],
 "propuesto": [
  "Texto nuevo de AGENTS.md §2.3 (hoy dice «Nivel 1-2 para todos los clientes»): debe reflejar el ADR 0030"
 ],
 "pendiente": [
  "Claude: inventario por GET en clientes/mi-futuro/auditorias/2026-11-29-inventario-recursos.md (citado por politica.json; aún no existe)",
  "Henry: aplicar el cambio de AGENTS.md §2.3",
  "Revisar los 3 fallos de la suite ajenos al cambio: higiene x2 (3 archivos de mi-futuro) y H8 (deny de settings)",
  "Retomar T-20261120-01 (correcciones del BVA v2)"
 ],
 "decisiones": [
  "Henry eligió acceso a todos los recursos de la cuenta [TEL…46], incluida producción (se le recomendó solo pruebas)",
  "ADR numerado 0030 para coincidir con politica.json; entre 0018 y 0030 no hay ADR"
 ],
 "evidencias": [
  "`docs/decisiones/0030-nivel-3-mi-futuro.md`",
  "`clientes/mi-futuro/politica.json`",
  "`clientes/mi-futuro/autorizaciones/2026-11-29-acceso-completo.json`",
  "`clientes/mi-futuro/propuestas/2026-11-29-acceso-completo/politica-anterior.json`",
  "`herramientas/botops/conector_lucidbot.py`"
 ],
 "pruebas": [
  "politica.permitir() con la autorización: PERMITIDO en escritura_externa, envio_mensaje, publicacion, campana y monitoreo_programado (flujo [TEL…20], campo PRUEBA_BVA_bva_pago, /contacts/{contact_id}/send/text); BLOQUEADO en otra cuenta, difusion_masiva, cruce_clientes, cambiar_politica y con autorización de otro cliente",
  "cli.py permitir sin autorización: BLOQUEADO «requiere autorización previa» (el CLI no carga autorizaciones)",
  "python -m unittest discover -s pruebas: 903 pruebas, 3 fallos ajenos (test_configuracion_actual, test_puerta_por_cliente_auditado[mi-futuro], test_sin_telefonos_ni_documentos_en_archivos_versionados), 1 omitida",
  "python herramientas/validar_config.py: Configuración válida (4 avisos de longitud en skills de terceros)"
 ],
 "bloqueos": [],
 "fecha": "2026-11-29T04:18:02-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:pre_compact",
 "git": {
  "rama": "main",
  "head": "3ac3a6c",
  "upstream": "origin/main",
  "cambios": [
   "clientes/mi-futuro/campanas/trasnochon-sn/plan-oleadas.md",
   "clientes/mi-futuro/versiones/2026-11-29-trasnochon/cambios-produccion.md",
   "clientes/mi-futuro/versiones/2026-11-29-trasnochon/linea-base.json",
   "lientes/mi-futuro/campanas/trasnochon-sn/PROMPT_CAMPANA_TRASNOCHON.md",
   "motores/claude/prompts/acceso-completo-cliente.md",
   "pruebas/datos-sinteticos/bva-multimedia/audio-sintetico.mp3",
   "tareas/traspasos/2026-11-29T020823-coorsistemas-T-20261129-01.md",
   "tareas/traspasos/auto/coorsistemas.md"
  ],
  "sincronizacion": "10 commit(s) sin subir, 57 sin bajar (según el último fetch); 8 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-11-29T020823-coorsistemas-T-20261129-01.md",
 "huella": "837106d117b8aa62"
}
-->
