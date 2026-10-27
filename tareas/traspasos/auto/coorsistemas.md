# Traspaso automático · T-20261025-36 · comun

**Fecha**: 2026-10-27T10:17:20-05:00 · **Equipo**: coorsistemas · **Origen**: auto:registro · **Estado**: bloqueada

**Objetivo**: Cerrar la decision sobre T-36, documentar los controles activos, corregir H14 y dejar lista la publicacion en GitHub

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-10-26T105331-coorsistemas-T-20261025-36.md) y actualiza el estado de Git.

## Terminado
- Codigo de T-36 conservado como referencia: stash y respaldo local en DESARROLLOS_IA/respaldos-ticds-botops/t36-codigo-apartado con recuperacion comprobada
- Prueba sintetica aislada: el supervisor activo acepta carpetas de otro cliente y su huella sigue junctions y enlaces duros; ruta_cliente acepta enlace duro y carpeta junction
- docs/aislamiento-clientes.md describe solo controles activos y hallazgos abiertos; P44
- H14 y U1/U2 corregidos
- Revision de secretos incremental de 525cb5e..main sin secretos

## Propuesto
- (ninguno)

## Pendiente
- Henry: pasos manuales de GitHub (docs/propuestas/github-publicacion.md seccion 3)
- Henry: H13, H14 (U20, U4, U2, U3, P24, permisos del token)
- Henry: cuando volver a probar YouTube
- Hallazgos altos de separacion abiertos sin tarea autorizada

## Decisiones
- T-36: conservar el codigo como referencia sin activarlo; sin nueva correccion
- P44

## Evidencias
- `docs/aislamiento-clientes.md`
- `docs/propuestas/github-publicacion.md`
- `tareas/registro.md`

## Pruebas
- python -m unittest discover -s pruebas: 381 OK, 1 omitida
- prueba_recorrido.py (sintetica, raiz temporal): huella cambia al modificar el archivo del otro cliente

## Bloqueos
- YouTube 429 sin plazo
- Publicacion en GitHub la hace Henry

## Siguiente acción
Henry ejecuta los pasos de GitHub y avisa; despues comprobar remoto y commit con lecturas

## Estado de Git (local)
- Rama: main · HEAD: 84a3700
- Sincronización: 0 commit(s) sin subir, 0 sin bajar (según el último fetch); 5 archivo(s) con cambios sin commit
- Cambios sin commit: `docs/guia-otro-equipo.md`, `docs/propuestas/github-publicacion.md`, `ocs/estado.md`, `tareas/registro.md`, `tareas/traspasos/auto/coorsistemas.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261025-36",
 "objetivo": "Cerrar la decision sobre T-36, documentar los controles activos, corregir H14 y dejar lista la publicacion en GitHub",
 "cliente": "comun",
 "estado": "bloqueada",
 "siguiente_accion": "Henry ejecuta los pasos de GitHub y avisa; despues comprobar remoto y commit con lecturas",
 "terminado": [
  "Codigo de T-36 conservado como referencia: stash y respaldo local en DESARROLLOS_IA/respaldos-ticds-botops/t36-codigo-apartado con recuperacion comprobada",
  "Prueba sintetica aislada: el supervisor activo acepta carpetas de otro cliente y su huella sigue junctions y enlaces duros; ruta_cliente acepta enlace duro y carpeta junction",
  "docs/aislamiento-clientes.md describe solo controles activos y hallazgos abiertos; P44",
  "H14 y U1/U2 corregidos",
  "Revision de secretos incremental de 525cb5e..main sin secretos"
 ],
 "propuesto": [],
 "pendiente": [
  "Henry: pasos manuales de GitHub (docs/propuestas/github-publicacion.md seccion 3)",
  "Henry: H13, H14 (U20, U4, U2, U3, P24, permisos del token)",
  "Henry: cuando volver a probar YouTube",
  "Hallazgos altos de separacion abiertos sin tarea autorizada"
 ],
 "decisiones": [
  "T-36: conservar el codigo como referencia sin activarlo; sin nueva correccion",
  "P44"
 ],
 "evidencias": [
  "`docs/aislamiento-clientes.md`",
  "`docs/propuestas/github-publicacion.md`",
  "`tareas/registro.md`"
 ],
 "pruebas": [
  "python -m unittest discover -s pruebas: 381 OK, 1 omitida",
  "prueba_recorrido.py (sintetica, raiz temporal): huella cambia al modificar el archivo del otro cliente"
 ],
 "bloqueos": [
  "YouTube 429 sin plazo",
  "Publicacion en GitHub la hace Henry"
 ],
 "fecha": "2026-10-27T10:17:20-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:registro",
 "git": {
  "rama": "main",
  "head": "84a3700",
  "upstream": "origin/main",
  "cambios": [
   "docs/guia-otro-equipo.md",
   "docs/propuestas/github-publicacion.md",
   "ocs/estado.md",
   "tareas/registro.md",
   "tareas/traspasos/auto/coorsistemas.md"
  ],
  "sincronizacion": "0 commit(s) sin subir, 0 sin bajar (según el último fetch); 5 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-10-26T105331-coorsistemas-T-20261025-36.md",
 "huella": "1d18f372910be923"
}
-->
