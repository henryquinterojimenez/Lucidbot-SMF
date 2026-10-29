# HANDOFF — estado para retomar

> Resumen corto que pidió Henry. La fuente completa son los traspasos de `tareas/traspasos/` (ADR 0011). Al iniciar: `python herramientas/botops/cli.py traspaso inicio`.
> Última actualización: 2026-10-29, cierre de la ronda R-20261029-04.

## Resultados verificados
- **Git**: `git ls-remote` confirma que `origin/main` = `72b10afdd22b4244fcb6b9d9658e9c3a116fce52`. La revisión independiente aprobó `5f5800da5851441c60fa8f54c707d99d72044fa5`, pero aún no está publicado. Para el commit de esta ronda, ver el último traspaso.
- **Duplicación de efectos** (`herramientas/botops/errores_integracion.py`): **probado en local y con simulaciones**; no es una integración real.
  - Coordinación entre procesos: 16 procesos sobre el mismo evento producen 1 solo efecto.
  - «Verificar» solo se resuelve con una conciliación con evidencia.
  - Aprobado por una evaluación independiente.
- **Ruta A de aprobación** (`docs/diseno-aprobacion-ruta-a.md`): diseño aprobado. A1 y la vigencia (1 h por defecto, 24 h como máximo) son decisiones de Henry. **P14 sigue abierto.**
- **YouTube**: `yt-dlp-ejs` 0.8.0 instalado y fijado; un video dio subtítulos válidos.

## Bloqueos
- **Push**: el hook impide que lo haga un agente. Lo publica Henry a mano, con el comando del último traspaso.
- **YouTube**: parado por un 429 (2026-10-29 11:28:27 -05:00; no se observó `Retry-After`). Hay 91 pendientes en `estudio-videos/scripts/pend_20261029b.txt`. No se hacen solicitudes hasta que Henry decida la reanudación.
- **Duplicación de efectos**: antes de usarlo en acciones reales, la carpeta del registro debe ser de otro usuario o servicio y hay que cerrar 5 hallazgos bajos (§13.6 de `docs/n8n-pruebas-local.md`).
- **Ruta A**: pasos de la §15 que ejecuta Henry (inventario de conectores, recuperación y 2FA, usuario `botops-agente`, cuenta de máquina y GitHub App) y contratación del servidor, pendiente de su confirmación.

## Pendientes humanos (abiertos)
- **H16**: comprobar si la lección de Skool tiene voz.
- **U20**: respuesta escrita del responsable de Mi Futuro. No se procesan conversaciones reales.
- **Aviso de R-20261029-01**: sigue sin enviar; su resumen local se conserva.
- Los avisos de las rondas posteriores constan como «aceptado por el servidor», **no** como entrega confirmada.

## Siguiente paso
Henry publica los commits aprobados y decide sobre la §15 de la ruta A y sobre YouTube. Después: cerrar los 5 hallazgos bajos de la duplicación de efectos y empezar el verificador (con revisión independiente antes de habilitarlo).
