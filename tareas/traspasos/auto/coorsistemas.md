# Traspaso automático · T-20261025-09 · comun

**Fecha**: 2026-10-26T01:03:52-05:00 · **Equipo**: coorsistemas · **Origen**: auto:registro · **Estado**: bloqueada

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
- Rama: main · HEAD: 10df198
- Sincronización: sin remoto configurado: nada está sincronizado con GitHub; 50 archivo(s) con cambios sin commit
- Cambios sin commit: `conocimiento/lucidbot/videos/fichas/2026-10-26--JRZu0PNzMg.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-3avde7ias00.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-3si5I4M17BY.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-40WH6JKuxc4.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-475B93bxkx0.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-54T-CniBZ-M.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-6nKussbz4GM.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-8y2ojl_h_aQ.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-CRG298jn4ks.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-E2xUiR8njzQ.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-EhosRR2ZQfc.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-F6D42Ymd4iw.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-FZsMKPhc3ho.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-GNQMt1CragQ.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-Gpuff5iKUIA.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-HY_Ogvm6u8I.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-KLIK6D2V6U4.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-KUQJzo0rRd0.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-LQ2bK0AIEPs.md`, `conocimiento/lucidbot/videos/fichas/2026-10-26-LYLk4eeyn2k.md`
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
 "fecha": "2026-10-26T01:03:52-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:registro",
 "git": {
  "rama": "main",
  "head": "10df198",
  "upstream": null,
  "cambios": [
   "conocimiento/lucidbot/videos/fichas/2026-10-26--JRZu0PNzMg.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-3avde7ias00.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-3si5I4M17BY.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-40WH6JKuxc4.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-475B93bxkx0.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-54T-CniBZ-M.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-6nKussbz4GM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-8y2ojl_h_aQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-CRG298jn4ks.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-E2xUiR8njzQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-EhosRR2ZQfc.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-F6D42Ymd4iw.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-FZsMKPhc3ho.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-GNQMt1CragQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-Gpuff5iKUIA.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-HY_Ogvm6u8I.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-KLIK6D2V6U4.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-KUQJzo0rRd0.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-LQ2bK0AIEPs.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-LYLk4eeyn2k.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-OdyRYlbxyTI.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-RcSwddDqnI8.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-SLceZEFrW6c.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-V-IocGrWJ2k.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-VHBscfHqMp0.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-Xi9kl-ZDATw.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-_Mut_tqF4eY.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-aRUcTrHuYu4.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-azPMrHjjTOc.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-hNFjnVzIRfQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-ixR5kMLH0BY.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-jqKdQLHKlhI.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-kUHgMVDa758.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-khyNbEj3pRE.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-lQ1xXalWtHw.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-pfp6YxNsSyk.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-qMLiY6-F3g8.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-rvd99W0Z4SM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-uiQ9RCdRKeM.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-vfxWBsv_Od0.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-x1e5VeJ2cpo.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-xFDL2KQ7oGs.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-yDn-F8DjhSQ.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-ywwEC__H_kg.md",
   "conocimiento/lucidbot/videos/fichas/2026-10-26-zlOTHI_sBQo.md",
   "conocimiento/lucidbot/videos/inventario.md",
   "onocimiento/lucidbot/videos/fichas/2026-10-25-CojTW62UBsQ.md",
   "tareas/registro.md",
   "tareas/supervisor/estado.json",
   "tareas/traspasos/auto/coorsistemas.md"
  ],
  "sincronizacion": "sin remoto configurado: nada está sincronizado con GitHub; 50 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-10-25T125914-coorsistemas-T-20261025-09.md",
 "huella": "353ad0a4f60bc859"
}
-->
