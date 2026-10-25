# Traspaso automático · T-20261024-69 · comun

**Fecha**: 2026-10-25T10:43:34-05:00 · **Equipo**: coorsistemas · **Origen**: auto:registro · **Estado**: hecha

**Objetivo**: Ronda R-[TEL…08]: terminar T-59 y T-61, H11 B en politica.py, incidencia del hook, version unica de n8n-mcp

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-10-24T224056-coorsistemas-T-20261024-69.md) y actualiza el estado de Git.

## Terminado
- T-59: workflow sintetico y casos en conectores/n8n/workflows/ con generador reproducible; revisado estaticamente, NO ejecutado en n8n
- T-66: operacion aviso_cierre_ronda en politica.py contrastada con el registro del supervisor; hook de Gmail pasa por ella y queda rechazado
- T-61: conector SMTP por la politica; fallo confirmado frente a resultado incierto (verificar sin reintento); nada enviado
- T-67: incidencia del hook revisada; trabajo conservado; FP-1 registrado
- T-68: propuesta con version unica n8n-mcp 2.99.0 y Node portable [TEL…21]
- T-70: H8 vigente con send_message en deny; comprobacion simulada 4/4 OK
- T-69: estado, registro, Instagram opcional P21-b

## Propuesto
- Instalacion de n8n-mcp 2.99.0 y Node [TEL…21] portable (docs/propuestas/n8n-mcp-runtime.md)
- Resolucion de FP-1 con cambio del hook y pruebas
- P29: via autorizada para conciliar avisos en verificar y mejoras de clasificacion

## Pendiente
- H8 y H5-A: aplicacion manual de la guia (Henry)
- H5-B (Henry)
- Proveedor SMTP, 4 variables y aprobacion de la prueba concreta (Henry)
- Aprobar n8n-mcp 2.99.0 (Henry)
- FP-1 y P29 (Henry aprueba, Claude implementa)
- H9 envio manual (Henry)
- P21-b opcional

## Decisiones
- H11: opcion B registrada; operacion especifica en politica.py
- Sin aprobacion general para cambiar de herramienta tras un bloqueo del hook

## Evidencias
- `tareas/supervisor/rondas/R-[TEL…08].md`
- `docs/propuestas/aviso-correo.md`
- `docs/propuestas/incidencia-hook-r07.md`
- `docs/propuestas/n8n-mcp-runtime.md`
- `docs/propuestas/guia-manual-h8-h5a.md`
- `conectores/n8n/workflows/README.md`

## Pruebas
- python -m unittest discover -s pruebas: Ran 275 tests OK
- python herramientas/hooks/comprobar_h8_h5a.py: hook simulado 4/4 OK; configuracion pendiente de aplicar

## Bloqueos
- H8 y H5-A pendientes de aplicacion manual
- Proveedor SMTP sin confirmar
- U1-U4 y U20 para datos reales

## Siguiente acción
Esperar a Henry: H8/H5-A aplicados, H5-B, aprobacion de n8n-mcp 2.99.0, proveedor SMTP, FP-1/P29, o «continúa»

## Estado de Git (local)
- Rama: main · HEAD: dc9a6f6
- Sincronización: sin remoto configurado: nada está sincronizado con GitHub; 19 archivo(s) con cambios sin commit
- Cambios sin commit: `docs/decisiones/0015-supervisor-de-ejecucion.md`, `docs/propuestas/aviso-correo.md`, `docs/propuestas/incidencia-hook-r07.md`, `docs/propuestas/n8n-conexion-futura.md`, `docs/propuestas/n8n-mcp-runtime.md`, `herramientas/botops/aviso_correo.py`, `herramientas/botops/cli.py`, `herramientas/botops/politica.py`, `herramientas/botops/supervisor.py`, `herramientas/hooks/proteger.py`, `onocimiento/herramientas-externas/n8n-mcp/ficha-2026-10-24.md`, `pruebas/test_aviso_correo.py`, `pruebas/test_conciliacion_aviso.py`, `pruebas/test_politica.py`, `pruebas/test_proteger_fp1.py`, `pruebas/test_supervisor.py`, `tareas/registro.md`, `tareas/supervisor/estado.json`, `tareas/traspasos/auto/coorsistemas.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261024-69",
 "objetivo": "Ronda R-[TEL…08]: terminar T-59 y T-61, H11 B en politica.py, incidencia del hook, version unica de n8n-mcp",
 "cliente": "comun",
 "estado": "hecha",
 "siguiente_accion": "Esperar a Henry: H8/H5-A aplicados, H5-B, aprobacion de n8n-mcp 2.99.0, proveedor SMTP, FP-1/P29, o «continúa»",
 "terminado": [
  "T-59: workflow sintetico y casos en conectores/n8n/workflows/ con generador reproducible; revisado estaticamente, NO ejecutado en n8n",
  "T-66: operacion aviso_cierre_ronda en politica.py contrastada con el registro del supervisor; hook de Gmail pasa por ella y queda rechazado",
  "T-61: conector SMTP por la politica; fallo confirmado frente a resultado incierto (verificar sin reintento); nada enviado",
  "T-67: incidencia del hook revisada; trabajo conservado; FP-1 registrado",
  "T-68: propuesta con version unica n8n-mcp 2.99.0 y Node portable [TEL…21]",
  "T-70: H8 vigente con send_message en deny; comprobacion simulada 4/4 OK",
  "T-69: estado, registro, Instagram opcional P21-b"
 ],
 "propuesto": [
  "Instalacion de n8n-mcp 2.99.0 y Node [TEL…21] portable (docs/propuestas/n8n-mcp-runtime.md)",
  "Resolucion de FP-1 con cambio del hook y pruebas",
  "P29: via autorizada para conciliar avisos en verificar y mejoras de clasificacion"
 ],
 "pendiente": [
  "H8 y H5-A: aplicacion manual de la guia (Henry)",
  "H5-B (Henry)",
  "Proveedor SMTP, 4 variables y aprobacion de la prueba concreta (Henry)",
  "Aprobar n8n-mcp 2.99.0 (Henry)",
  "FP-1 y P29 (Henry aprueba, Claude implementa)",
  "H9 envio manual (Henry)",
  "P21-b opcional"
 ],
 "decisiones": [
  "H11: opcion B registrada; operacion especifica en politica.py",
  "Sin aprobacion general para cambiar de herramienta tras un bloqueo del hook"
 ],
 "evidencias": [
  "`tareas/supervisor/rondas/R-[TEL…08].md`",
  "`docs/propuestas/aviso-correo.md`",
  "`docs/propuestas/incidencia-hook-r07.md`",
  "`docs/propuestas/n8n-mcp-runtime.md`",
  "`docs/propuestas/guia-manual-h8-h5a.md`",
  "`conectores/n8n/workflows/README.md`"
 ],
 "pruebas": [
  "python -m unittest discover -s pruebas: Ran 275 tests OK",
  "python herramientas/hooks/comprobar_h8_h5a.py: hook simulado 4/4 OK; configuracion pendiente de aplicar"
 ],
 "bloqueos": [
  "H8 y H5-A pendientes de aplicacion manual",
  "Proveedor SMTP sin confirmar",
  "U1-U4 y U20 para datos reales"
 ],
 "fecha": "2026-10-25T10:43:34-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:registro",
 "git": {
  "rama": "main",
  "head": "dc9a6f6",
  "upstream": null,
  "cambios": [
   "docs/decisiones/0015-supervisor-de-ejecucion.md",
   "docs/propuestas/aviso-correo.md",
   "docs/propuestas/incidencia-hook-r07.md",
   "docs/propuestas/n8n-conexion-futura.md",
   "docs/propuestas/n8n-mcp-runtime.md",
   "herramientas/botops/aviso_correo.py",
   "herramientas/botops/cli.py",
   "herramientas/botops/politica.py",
   "herramientas/botops/supervisor.py",
   "herramientas/hooks/proteger.py",
   "onocimiento/herramientas-externas/n8n-mcp/ficha-2026-10-24.md",
   "pruebas/test_aviso_correo.py",
   "pruebas/test_conciliacion_aviso.py",
   "pruebas/test_politica.py",
   "pruebas/test_proteger_fp1.py",
   "pruebas/test_supervisor.py",
   "tareas/registro.md",
   "tareas/supervisor/estado.json",
   "tareas/traspasos/auto/coorsistemas.md"
  ],
  "sincronizacion": "sin remoto configurado: nada está sincronizado con GitHub; 19 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-10-24T224056-coorsistemas-T-20261024-69.md",
 "huella": "73a991e14e469230"
}
-->
