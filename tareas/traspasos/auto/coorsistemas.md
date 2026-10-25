# Traspaso automático · T-20261025-05 · comun

**Fecha**: 2026-10-25T12:04:45-05:00 · **Equipo**: coorsistemas · **Origen**: auto:pre_compact · **Estado**: hecha

**Objetivo**: Ronda R-[TEL…01]: FP-1, P29, correo con configuracion confirmada, MCP sin afirmaciones absolutas, settings.json propuesto

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-10-25T110310-coorsistemas-T-20261025-05.md) y actualiza el estado de Git.

## Terminado
- FP-1 corregido en el hook con pruebas de regresion (T-01, 2 evaluaciones)
- Conciliacion manual de avisos y reenvio solo con decision explicita (T-02, T-06)
- Correo: errores que exigen correccion sin reintento; TLS implicito verificado; comprobacion de conexion y prueba unica preparadas (T-03, 2 evaluaciones)
- Nombre visible autorizado en la politica, intento unico, historial en reanudar (T-08)
- Propuesta n8n-mcp 2.99.0 sin afirmaciones absolutas (T-04)
- Documentacion (T-05)
- Commit local [TEL…72], sin push

## Propuesto
- settings.json completo para H8/H5-A en docs/propuestas/[SECRETO].json
- Aviso de prueba de R-[TEL…01] con huella de cuerpo [SECRETO]

## Pendiente
- Henry: aplicar settings.json; despues Claude ejecuta la comprobacion simulada y la de carga en sesion nueva
- Henry: anadir variables BOTOPS_MAIL_SMTP_HOST, _PUERTO, _USUARIO, _CLAVE, _NOMBRE y BOTOPS_MAIL_ENVIO=activo al autorizar
- Henry: autorizar probar_conexion y el envio unico con la huella aprobada
- Henry: valorar el cambio a Edit tras el bloqueo del hook y P30
- H5-B, aprobacion n8n-mcp 2.99.0 y Node [TEL…21], H9

## Decisiones
- T-07 cancelada y sustituida por T-08
- Un solo interruptor BOTOPS_MAIL_ENVIO autoriza conectar y enviar; el envio exige ademas la huella aprobada

## Evidencias
- `tareas/supervisor/rondas/R-[TEL…01].md`
- `docs/propuestas/incidencia-hook-r07.md`
- `docs/propuestas/aviso-correo.md`
- `docs/propuestas/[SECRETO].json`

## Pruebas
- python -m unittest discover -s pruebas: 318 OK
- python herramientas/validar_config.py: Configuracion valida

## Bloqueos
- Nada se conecta ni envia sin las variables y la autorizacion de Henry
- settings.json sin aplicar

## Siguiente acción
Esperar a Henry: confirmacion de settings.json aplicado, variables de correo y autorizacion de la conexion y del envio con la huella

## Estado de Git (local)
- Rama: main · HEAD: 5887972
- Sincronización: sin remoto configurado: nada está sincronizado con GitHub; 1 archivo(s) con cambios sin commit
- Cambios sin commit: `tareas/traspasos/2026-10-25T110310-coorsistemas-T-20261025-05.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261025-05",
 "objetivo": "Ronda R-[TEL…01]: FP-1, P29, correo con configuracion confirmada, MCP sin afirmaciones absolutas, settings.json propuesto",
 "cliente": "comun",
 "estado": "hecha",
 "siguiente_accion": "Esperar a Henry: confirmacion de settings.json aplicado, variables de correo y autorizacion de la conexion y del envio con la huella",
 "terminado": [
  "FP-1 corregido en el hook con pruebas de regresion (T-01, 2 evaluaciones)",
  "Conciliacion manual de avisos y reenvio solo con decision explicita (T-02, T-06)",
  "Correo: errores que exigen correccion sin reintento; TLS implicito verificado; comprobacion de conexion y prueba unica preparadas (T-03, 2 evaluaciones)",
  "Nombre visible autorizado en la politica, intento unico, historial en reanudar (T-08)",
  "Propuesta n8n-mcp 2.99.0 sin afirmaciones absolutas (T-04)",
  "Documentacion (T-05)",
  "Commit local [TEL…72], sin push"
 ],
 "propuesto": [
  "settings.json completo para H8/H5-A en docs/propuestas/[SECRETO].json",
  "Aviso de prueba de R-[TEL…01] con huella de cuerpo [SECRETO]"
 ],
 "pendiente": [
  "Henry: aplicar settings.json; despues Claude ejecuta la comprobacion simulada y la de carga en sesion nueva",
  "Henry: anadir variables BOTOPS_MAIL_SMTP_HOST, _PUERTO, _USUARIO, _CLAVE, _NOMBRE y BOTOPS_MAIL_ENVIO=activo al autorizar",
  "Henry: autorizar probar_conexion y el envio unico con la huella aprobada",
  "Henry: valorar el cambio a Edit tras el bloqueo del hook y P30",
  "H5-B, aprobacion n8n-mcp 2.99.0 y Node [TEL…21], H9"
 ],
 "decisiones": [
  "T-07 cancelada y sustituida por T-08",
  "Un solo interruptor BOTOPS_MAIL_ENVIO autoriza conectar y enviar; el envio exige ademas la huella aprobada"
 ],
 "evidencias": [
  "`tareas/supervisor/rondas/R-[TEL…01].md`",
  "`docs/propuestas/incidencia-hook-r07.md`",
  "`docs/propuestas/aviso-correo.md`",
  "`docs/propuestas/[SECRETO].json`"
 ],
 "pruebas": [
  "python -m unittest discover -s pruebas: 318 OK",
  "python herramientas/validar_config.py: Configuracion valida"
 ],
 "bloqueos": [
  "Nada se conecta ni envia sin las variables y la autorizacion de Henry",
  "settings.json sin aplicar"
 ],
 "fecha": "2026-10-25T12:04:45-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:pre_compact",
 "git": {
  "rama": "main",
  "head": "5887972",
  "upstream": null,
  "cambios": [
   "tareas/traspasos/2026-10-25T110310-coorsistemas-T-20261025-05.md"
  ],
  "sincronizacion": "sin remoto configurado: nada está sincronizado con GitHub; 1 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-10-25T110310-coorsistemas-T-20261025-05.md",
 "huella": "d0508867adce6142"
}
-->
