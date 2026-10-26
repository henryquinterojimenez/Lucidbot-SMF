# Traspaso automático · T-20261025-09 · comun

**Fecha**: 2026-10-25T18:50:08-05:00 · **Equipo**: coorsistemas · **Origen**: auto:pre_compact · **Estado**: bloqueada

**Objetivo**: Verificar H8/H5-A aplicados y la carga en sesion; comprobacion de conexion y envio unico del aviso de R-[TEL…01]

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-10-25T125914-coorsistemas-T-20261025-09.md) y actualiza el estado de Git.

## Terminado
- settings.json identico a docs/propuestas/[SECRETO].json (sha256 igual, cmp)
- JSON valido, validar_config valida, comprobar_h8_h5a: completo y 4 OK
- Carga en sesion nueva: herramientas negadas de Gmail/Drive/Sheets ausentes de las disponibles; superpowers no cargado
- comprobar(): faltan [], direcciones y nombre autorizados, interruptor activo
- probar_conexion() real: conexion_tls True, autenticacion True, sin envio
- docs/estado.md y tareas/registro.md actualizados

## Propuesto
- Envio unico del aviso de R-[TEL…01]; huella actual del cuerpo empieza por 31e5493e702aa1fe; politica: permitido en nivel 2

## Pendiente
- Henry: confirmar que la huella aprobada es la actual (o volver a aprobar el cuerpo)
- Claude: tras la confirmacion, enviar_prueba_unica y despues registrar H8 en el supervisor
- Henry: comprobar /permissions en la sesion (el agente no puede ejecutarlo)

## Decisiones
- No enviar: la huella aprobada quedo redactada en el traspaso anterior y no se pudo cotejar
- No registrar H8 en el supervisor antes del envio, porque cambia el cuerpo y su huella

## Evidencias
- `docs/propuestas/[SECRETO].json`
- `herramientas/hooks/comprobar_h8_h5a.py`
- `herramientas/botops/aviso_correo.py`
- `docs/estado.md`

## Pruebas
- python -m unittest discover -s pruebas: 318 OK (skipped=1)
- python herramientas/validar_config.py: Configuracion valida (4 avisos de terceros)
- python herramientas/hooks/comprobar_h8_h5a.py: completo x3, OK x4

## Bloqueos
- Envio unico detenido hasta que Henry confirme la huella del cuerpo

## Siguiente acción
Henry confirma la huella del cuerpo; despues enviar_prueba_unica con esa huella

## Estado de Git (local)
- Rama: main · HEAD: 9e5ce8f
- Sincronización: sin remoto configurado: nada está sincronizado con GitHub; 49 archivo(s) con cambios sin commit
- Cambios sin commit: `clientes/medicina-nuclear/bots.json`, `clientes/medicina-nuclear/perfil.md`, `clientes/medicina-nuclear/reglas-comerciales.md`, `clientes/medicina-nuclear/variables-esperadas.json`, `clientes/tortas-negle/bots.json`, `clientes/tortas-negle/perfil.md`, `clientes/tortas-negle/reglas-comerciales.md`, `clientes/tortas-negle/variables-esperadas.json`, `conocimiento/lucidbot/videos/fichas/2026-10-25---iRjPdPFeg.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25--w4bDpMf_g8.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-1JHUf-EPP2c.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-2Gu7xnoocrE.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-3CQvb_6hQFk.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-5O_bnaAvLfU.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-6Y8_3ATBuMs.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-9MhYFoERYWc.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-CojTW62UBsQ.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-HApBrW04HbU.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-HOFSAhtW7g8.md`, `conocimiento/lucidbot/videos/fichas/2026-10-25-I-J38OAna8I.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261025-09",
 "objetivo": "Verificar H8/H5-A aplicados y la carga en sesion; comprobacion de conexion y envio unico del aviso de R-[TEL…01]",
 "cliente": "comun",
 "estado": "bloqueada",
 "siguiente_accion": "Henry confirma la huella del cuerpo; despues enviar_prueba_unica con esa huella",
 "terminado": [
  "settings.json identico a docs/propuestas/[SECRETO].json (sha256 igual, cmp)",
  "JSON valido, validar_config valida, comprobar_h8_h5a: completo y 4 OK",
  "Carga en sesion nueva: herramientas negadas de Gmail/Drive/Sheets ausentes de las disponibles; superpowers no cargado",
  "comprobar(): faltan [], direcciones y nombre autorizados, interruptor activo",
  "probar_conexion() real: conexion_tls True, autenticacion True, sin envio",
  "docs/estado.md y tareas/registro.md actualizados"
 ],
 "propuesto": [
  "Envio unico del aviso de R-[TEL…01]; huella actual del cuerpo empieza por 31e5493e702aa1fe; politica: permitido en nivel 2"
 ],
 "pendiente": [
  "Henry: confirmar que la huella aprobada es la actual (o volver a aprobar el cuerpo)",
  "Claude: tras la confirmacion, enviar_prueba_unica y despues registrar H8 en el supervisor",
  "Henry: comprobar /permissions en la sesion (el agente no puede ejecutarlo)"
 ],
 "decisiones": [
  "No enviar: la huella aprobada quedo redactada en el traspaso anterior y no se pudo cotejar",
  "No registrar H8 en el supervisor antes del envio, porque cambia el cuerpo y su huella"
 ],
 "evidencias": [
  "`docs/propuestas/[SECRETO].json`",
  "`herramientas/hooks/comprobar_h8_h5a.py`",
  "`herramientas/botops/aviso_correo.py`",
  "`docs/estado.md`"
 ],
 "pruebas": [
  "python -m unittest discover -s pruebas: 318 OK (skipped=1)",
  "python herramientas/validar_config.py: Configuracion valida (4 avisos de terceros)",
  "python herramientas/hooks/comprobar_h8_h5a.py: completo x3, OK x4"
 ],
 "bloqueos": [
  "Envio unico detenido hasta que Henry confirme la huella del cuerpo"
 ],
 "fecha": "2026-10-25T18:50:08-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:pre_compact",
 "git": {
  "rama": "main",
  "head": "9e5ce8f",
  "upstream": null,
  "cambios": [
   "clientes/medicina-nuclear/bots.json",
   "clientes/medicina-nuclear/perfil.md",
   "clientes/medicina-nuclear/reglas-comerciales.md",
   "clientes/medicina-nuclear/variables-esperadas.json",
   "clientes/tortas-negle/bots.json",
   "clientes/tortas-negle/perfil.md",
   "clientes/tortas-negle/reglas-comerciales.md",
   "clientes/tortas-negle/variables-esperadas.json",
   "conocimiento/lucidbot/videos/fichas/2026-10-25---iRjPdPFeg.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25--w4bDpMf_g8.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-1JHUf-EPP2c.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-2Gu7xnoocrE.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-3CQvb_6hQFk.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-5O_bnaAvLfU.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-6Y8_3ATBuMs.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-9MhYFoERYWc.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-CojTW62UBsQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-HApBrW04HbU.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-HOFSAhtW7g8.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-I-J38OAna8I.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-Jamvd_XXr0U.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-POJzC0SVTlg.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-VdJmZA0czRU.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-Vig-FN7SDVc.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-W8RWI1ZtMQY.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-aGDNjT_XSkk.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-fokvHg9BztY.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-k7ZbGGMpWuo.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-kS1p4cRcZgc.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-ku8gujrpGtY.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-kx9gLnAr4Ww.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-lo5k8i0eDuw.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-mjU2chMrjrM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-stHD9yO6cgA.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-tBZ6GZ0-i7A.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-u06Eu3wxAoM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-vV9pvIPpOU0.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-xzBXKSGKGK4.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-yA3w4uUGhVM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-zBs-KIrZQTE.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-25-zOEZBa9J3_s.md",
   "conocimiento/lucidbot/videos/inventario.md",
   "docs/aislamiento-clientes.md",
   "herramientas/botops/aislamiento.py",
   "herramientas/botops/supervisor.py",
   "onocimiento/lucidbot/videos/fichas/2026-10-25-2GXEkvGrmfY.md",
   "pruebas/test_separacion_clientes.py",
   "tareas/registro.md",
   "tareas/supervisor/estado.json"
  ],
  "sincronizacion": "sin remoto configurado: nada está sincronizado con GitHub; 49 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-10-25T125914-coorsistemas-T-20261025-09.md",
 "huella": "fedde40ddc7dc72d"
}
-->
