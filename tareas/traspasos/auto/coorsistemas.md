# Traspaso automático · T-20261025-09 · comun

**Fecha**: 2026-10-25T14:13:11-05:00 · **Equipo**: coorsistemas · **Origen**: auto:session_end · **Estado**: bloqueada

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
- Rama: main · HEAD: de7ba9d
- Sincronización: sin remoto configurado: nada está sincronizado con GitHub; 22 archivo(s) con cambios sin commit
- Cambios sin commit: `claude/skills/traspaso/SKILL.md`, `clientes/mi-futuro/propuestas/2026-10-25-credenciales-y-plan-lectura.md`, `docs/decisiones/0015-supervisor-de-ejecucion.md`, `docs/estado.md`, `docs/propuestas/aviso-correo.md`, `herramientas/botops/aviso_correo.py`, `herramientas/botops/cli.py`, `herramientas/botops/secretos.py`, `herramientas/botops/supervisor.py`, `herramientas/botops/traspaso.py`, `herramientas/hooks/proteger.py`, `pruebas/test_aviso_continuo.py`, `pruebas/test_aviso_correo.py`, `pruebas/test_comprobar_h8_h5a.py`, `pruebas/test_conciliacion_aviso.py`, `pruebas/test_credenciales_cliente.py`, `pruebas/test_proteger_p32.py`, `pruebas/test_supervisor.py`, `pruebas/test_transporte_contrato.py`, `pruebas/test_traspaso.py`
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
 "fecha": "2026-10-25T14:13:11-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:session_end",
 "git": {
  "rama": "main",
  "head": "de7ba9d",
  "upstream": null,
  "cambios": [
   "claude/skills/traspaso/SKILL.md",
   "clientes/mi-futuro/propuestas/2026-10-25-credenciales-y-plan-lectura.md",
   "docs/decisiones/0015-supervisor-de-ejecucion.md",
   "docs/estado.md",
   "docs/propuestas/aviso-correo.md",
   "herramientas/botops/aviso_correo.py",
   "herramientas/botops/cli.py",
   "herramientas/botops/secretos.py",
   "herramientas/botops/supervisor.py",
   "herramientas/botops/traspaso.py",
   "herramientas/hooks/proteger.py",
   "pruebas/test_aviso_continuo.py",
   "pruebas/test_aviso_correo.py",
   "pruebas/test_comprobar_h8_h5a.py",
   "pruebas/test_conciliacion_aviso.py",
   "pruebas/test_credenciales_cliente.py",
   "pruebas/test_proteger_p32.py",
   "pruebas/test_supervisor.py",
   "pruebas/test_transporte_contrato.py",
   "pruebas/test_traspaso.py",
   "tareas/registro.md",
   "tareas/supervisor/estado.json"
  ],
  "sincronizacion": "sin remoto configurado: nada está sincronizado con GitHub; 22 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-10-25T125914-coorsistemas-T-20261025-09.md",
 "huella": "aa5a4affa407a32c"
}
-->
