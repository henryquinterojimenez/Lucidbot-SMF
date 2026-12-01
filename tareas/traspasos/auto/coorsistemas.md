# Traspaso automático · T-20261130-01 · mi-futuro

**Fecha**: 2026-11-30T15:17:25-05:00 · **Equipo**: coorsistemas · **Origen**: auto:pre_compact · **Estado**: hecha

**Objetivo**: Mi Futuro: inventario por GET de la cuenta y ampliación de la autorización de nivel 3 con los recursos de la campaña Trasnochón

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-11-30T125024-coorsistemas-T-20261130-01.md) y actualiza el estado de Git.

## Terminado
- Inventarios por GET del 2026-[TEL…84] recursos cubiertos) y del 2026-[TEL…17] recursos nuevos de Trasnochón: 6 flujos, 3 campos, 8 etiquetas)
- Henry aplicó la ampliación: politica.json y autorización idénticas a la propuesta (comprobado por huella)
- permitir() con la autorización: 17/17 escritura_externa y prueba_sandbox permitidas; recurso no listado y cuenta [TEL…99] fuera de alcance; difusion_masiva bloqueada; 838 recursos
- Prueba de higiene corregida con excepciones revisadas para cédulas y teléfonos sintéticos de Mi Futuro
- docs/estado.md y tareas/registro.md actualizados; commit 41ce948
- Remoto Git: origin apunta a henryquinterojimenez/Lucidbot-SMF; el remoto anterior se conserva como 'anterior'

## Propuesto
- (ninguno)

## Pendiente
- Claude: push de main a origin (Lucidbot-SMF) y enlazar main a origin/main
- Claude: retomar las correcciones del BVA v2 (T-20261120-01) y T-20261101-05
- Henry: entradas deny de H8 en .claude/settings.json (prueba test_comprobar_h8_h5a falla)
- Henry: cambio de AGENTS.md §2.3 (ADR 0030)
- Henry: decisión H16 (voz en la lección de prueba de Skool)
- Henry: crear politica.json de neumocesar
- Claude con Henry: revisión semanal de Skool (última 2026-11-14)
- Henry: decidir si se traen los 57 commits que solo están en el remoto 'anterior'

## Decisiones
- Henry 2026-11-30: cambiar el remoto de GitHub a henryquinterojimenez/Lucidbot-SMF; el anterior queda como 'anterior' sin borrar

## Evidencias
- `clientes/mi-futuro/auditorias/2026-11-29-inventario-recursos.md`
- `clientes/mi-futuro/auditorias/2026-11-30-inventario-recursos.md`
- `clientes/mi-futuro/propuestas/2026-11-30-ampliacion-inventario/LEEME.md`
- `clientes/mi-futuro/politica.json`
- `clientes/mi-futuro/autorizaciones/2026-11-29-acceso-completo.json`

## Pruebas
- python -m unittest discover -s pruebas: 903 pruebas, 2 fallos (higiene mi-futuro y H8) antes del arreglo
- python -m unittest test_higiene_auditoria (en pruebas/): 6 pruebas OK tras el arreglo
- script de comprobación de permitir(): escritura_externa 17/17 permitidos; difusion_masiva bloqueada

## Bloqueos
- (ninguno)

## Siguiente acción
Push de main a origin (Lucidbot-SMF) y luego retomar las correcciones del BVA (T-20261120-01)

## Estado de Git (local)
- Rama: main · HEAD: f37e692
- Sincronización: 2 commit(s) sin subir, 0 sin bajar (según el último fetch); 15 archivo(s) con cambios sin commit
- Cambios sin commit: `clientes/mi-futuro/auditorias/2026-11-30-autoauditoria-bva/diseno.md`, `clientes/mi-futuro/auditorias/2026-11-30-autoauditoria-bva/panel.md`, `clientes/mi-futuro/evaluaciones/2026-11-30-optimizacion-prompts-bva/resultado.json`, `clientes/mi-futuro/monitoreo/2026-11-30-72h/PROCEDIMIENTO.md`, `clientes/mi-futuro/monitoreo/2026-11-30-72h/estado.json`, `clientes/mi-futuro/monitoreo/2026-11-30-72h/registro.md`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-info.txt`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-pedidos.txt`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-postventa.txt`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-recepcion.txt`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ejemplos-agentes.md`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/p-resumen-con-fecha-cierre.txt`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/p-resumen.txt`, `clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/propuesta.md`, `lientes/mi-futuro/propuestas/2026-11-20-bot-ventas-atencion-v2/correcciones-2026-11-30.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261130-01",
 "objetivo": "Mi Futuro: inventario por GET de la cuenta y ampliación de la autorización de nivel 3 con los recursos de la campaña Trasnochón",
 "cliente": "mi-futuro",
 "estado": "hecha",
 "siguiente_accion": "Push de main a origin (Lucidbot-SMF) y luego retomar las correcciones del BVA (T-20261120-01)",
 "terminado": [
  "Inventarios por GET del 2026-[TEL…84] recursos cubiertos) y del 2026-[TEL…17] recursos nuevos de Trasnochón: 6 flujos, 3 campos, 8 etiquetas)",
  "Henry aplicó la ampliación: politica.json y autorización idénticas a la propuesta (comprobado por huella)",
  "permitir() con la autorización: 17/17 escritura_externa y prueba_sandbox permitidas; recurso no listado y cuenta [TEL…99] fuera de alcance; difusion_masiva bloqueada; 838 recursos",
  "Prueba de higiene corregida con excepciones revisadas para cédulas y teléfonos sintéticos de Mi Futuro",
  "docs/estado.md y tareas/registro.md actualizados; commit 41ce948",
  "Remoto Git: origin apunta a henryquinterojimenez/Lucidbot-SMF; el remoto anterior se conserva como 'anterior'"
 ],
 "propuesto": [],
 "pendiente": [
  "Claude: push de main a origin (Lucidbot-SMF) y enlazar main a origin/main",
  "Claude: retomar las correcciones del BVA v2 (T-20261120-01) y T-20261101-05",
  "Henry: entradas deny de H8 en .claude/settings.json (prueba test_comprobar_h8_h5a falla)",
  "Henry: cambio de AGENTS.md §2.3 (ADR 0030)",
  "Henry: decisión H16 (voz en la lección de prueba de Skool)",
  "Henry: crear politica.json de neumocesar",
  "Claude con Henry: revisión semanal de Skool (última 2026-11-14)",
  "Henry: decidir si se traen los 57 commits que solo están en el remoto 'anterior'"
 ],
 "decisiones": [
  "Henry 2026-11-30: cambiar el remoto de GitHub a henryquinterojimenez/Lucidbot-SMF; el anterior queda como 'anterior' sin borrar"
 ],
 "evidencias": [
  "`clientes/mi-futuro/auditorias/2026-11-29-inventario-recursos.md`",
  "`clientes/mi-futuro/auditorias/2026-11-30-inventario-recursos.md`",
  "`clientes/mi-futuro/propuestas/2026-11-30-ampliacion-inventario/LEEME.md`",
  "`clientes/mi-futuro/politica.json`",
  "`clientes/mi-futuro/autorizaciones/2026-11-29-acceso-completo.json`"
 ],
 "pruebas": [
  "python -m unittest discover -s pruebas: 903 pruebas, 2 fallos (higiene mi-futuro y H8) antes del arreglo",
  "python -m unittest test_higiene_auditoria (en pruebas/): 6 pruebas OK tras el arreglo",
  "script de comprobación de permitir(): escritura_externa 17/17 permitidos; difusion_masiva bloqueada"
 ],
 "bloqueos": [],
 "fecha": "2026-11-30T15:17:25-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:pre_compact",
 "git": {
  "rama": "main",
  "head": "f37e692",
  "upstream": "origin/main",
  "cambios": [
   "clientes/mi-futuro/auditorias/2026-11-30-autoauditoria-bva/diseno.md",
   "clientes/mi-futuro/auditorias/2026-11-30-autoauditoria-bva/panel.md",
   "clientes/mi-futuro/evaluaciones/2026-11-30-optimizacion-prompts-bva/resultado.json",
   "clientes/mi-futuro/monitoreo/2026-11-30-72h/PROCEDIMIENTO.md",
   "clientes/mi-futuro/monitoreo/2026-11-30-72h/estado.json",
   "clientes/mi-futuro/monitoreo/2026-11-30-72h/registro.md",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-info.txt",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-pedidos.txt",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-postventa.txt",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ag-recepcion.txt",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/ejemplos-agentes.md",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/p-resumen-con-fecha-cierre.txt",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/prompts/p-resumen.txt",
   "clientes/mi-futuro/propuestas/2026-11-30-optimizacion-prompts-bva/propuesta.md",
   "lientes/mi-futuro/propuestas/2026-11-20-bot-ventas-atencion-v2/correcciones-2026-11-30.md"
  ],
  "sincronizacion": "2 commit(s) sin subir, 0 sin bajar (según el último fetch); 15 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-11-30T125024-coorsistemas-T-20261130-01.md",
 "huella": "1cf76ead6815f1fe"
}
-->
