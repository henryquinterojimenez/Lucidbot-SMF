---
name: informar
description: Genera un informe para un cliente o un estado interno del proyecto (hallazgos, métricas, cambios, pendientes) con datos redactados y separando lo comprobado de lo supuesto.
argument-hint: <id-cliente|interno> [periodo o tema]
---
# Informar

Destino: `$0` (`interno` = estado del proyecto).

1. Interno: actualiza `docs/estado.md` y `tareas/registro.md` con lo hecho, lo comprobado, lo bloqueado y el siguiente paso.
2. Cliente: `clientes/$0/informes/AAAA-MM-DD-<tema>.md` con:
   - Resumen ejecutivo (3-5 líneas, lenguaje comercial).
   - Métricas con fuente, ventana y n. Embudo separado: interés / pedido solicitado / compra verificada.
   - Cambios aplicados o propuestos y su estado.
   - Lo **no comprobado** marcado como tal.
   - Pendientes del cliente.
3. Pasa el texto por `python herramientas/botops/cli.py redactar`. Sin credenciales, teléfonos ni correos completos.
4. No envíes el informe a nadie ni lo publiques: entrégaselo al usuario.
