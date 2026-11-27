# HANDOFF – Auditoría MF (cuenta 1207246)
Última actualización: 2026-11-16 12:15 (America/Bogota)

## Estado general
Fase activa: **F0 aprobada; F2 preparando la vía B** · Modo: solo lectura · Vía de acceso: B (aprobada por Henry el 2026-11-15)
Periodo real auditado: **2026-08-01 a 2026-10-31, aprobado por Henry el 2026-11-16**, con actividad comprobada en los tres meses. Eventos de conversación solo desde el 2026-08-23/24.

## Completado
- F0 (parcial) · 2026-11-15 · carpeta `auditorias/2026-11/` con `config/`, `evidencia/` y `data/` (ignorada por `**/data/` del `.gitignore`); `VARIABLES.md`; prueba de higiene `pruebas/test_higiene_auditoria.py` en verde (6 pruebas).
- Comprobado sin conexiones: `permitir mi-futuro lectura_datos` → PERMITIDO; token de la API presente y con formato correcto (`cli.py credenciales mi-futuro`).

- Autorización de Henry del 2026-11-15: leer Reportes y la vía B (`autorizaciones/2026-11-15-auditoria-trimestral-f0.md`).
- Lectura de Reportes, 2026-11-15 ~00:55, **parcial**: URL `/en/dashboard?acc=1207246` y selector «Supermercado…» comprobados; una sola captura útil, con el rango «Hace 7 días». Se eligió después «Todo el tiempo», pero no se pudo leer nada con ese rango. No se abrió la bandeja ni Ajustes; no se exportó ni descargó nada; pestaña cerrada.
- Reintento de Reportes, 2026-11-15 ~01:15, **sin datos nuevos**: la captura funciona con la página recién cargada («Hace 7 días», mismas cifras) y agota el tiempo después de cualquier cambio de rango («Todo el tiempo» y «El Último Mes»), también tras esperar 30 s. El cambio de rango por referencia de elemento sí responde. Nada exportado ni descargado; pestaña cerrada.
- Exportación de Reportes, 2026-11-15 01:40-01:43, autorizada por Henry (opción 1): 11 CSV de recuentos con «Todo el tiempo» en `data/raw/panel-2026-11-15/`; sin gráficas por administrador. Meses con actividad y conciliación en `evidencia/F0-periodo-2026-11-15.md`.

## En curso
- F0 · periodo determinado y pendiente de aprobación · siguiente paso: respuesta de Henry; después, prueba con un contacto (vía B).

## Bloqueos
- Capturas del navegador: agotan el tiempo después de cualquier cambio de rango en Reportes. Resuelto para F0 con las exportaciones; sigue sin poder verse ninguna gráfica · sin responsable · desde 2026-11-15.
- Sal de seudonimización en el archivo de variables local · Henry · desde 2026-11-15.
- Scripts de la vía B sin probar contra la plataforma según su README · prueba con un contacto, la ejecuta Henry · desde 2026-11-15.
- El supervisor rechaza la entrega de tareas mientras haya cambios de código sin tarea declarada (vigía de Skool y hook de traspaso, de otro trabajo) · Henry decide cómo regularizarlos · desde 2026-11-15.

## Decisiones
- 2026-11-15 · la carpeta es `auditorias/2026-11/` y no `auditoria/` · ya existe `clientes/mi-futuro/auditorias/` (§4: adaptarse a los nombres existentes).
- 2026-11-15 · censo y no muestra en F2 · 6.693 contactos, menos de 20.000 (§7 F2).
- 2026-11-15 · las 200 conversaciones de octubre no se usan como muestra de F3 · no son estratificadas; quedan como contraste.
- 2026-11-16 · Henry aprueba el periodo y autoriza el censo de metadatos (`autorizaciones/2026-11-15-auditoria-trimestral-f0.md`, ampliación).
- 2026-11-15 · periodo propuesto agosto-octubre de 2026 y no septiembre-octubre · los tres meses tienen actividad; lo que empieza el 23-24 de agosto son solo los eventos, y se declara · alternativa descartada: recortar el periodo a los meses con eventos completos.

## Cifras verificadas
- Cifras del panel, de contraste y no resultados (§3.4), rango «Hace 7 días», leídas el 2026-11-15 ~00:55 en una captura a media resolución: Contactos 6.742 · Nuevos contactos 49 · Contactos activos 122 · Tiempo de respuesta «6d 0h» · Primera respuesta «4h 16m». Sin segunda lectura que las confirme.
- Canales con tarjeta en Reportes: Messenger, WhatsApp, Instagram y Webchat («Probar ahora»); no indica cuáles están conectados.
- Del panel, por exportación (contraste; detalle y cálculo en `evidencia/F0-periodo-2026-11-15.md`): historial desde 2025-11-20 · contactos nuevos ago 205, sep 209, oct 208 · movidas a humano ago 188 (desde el 24), sep 704, oct 736 · mensajes de todo el historial: bot 35.397, humano 55.272 · contactos por canal: WhatsApp 6.331, Messenger 239, Instagram 171, Webchat 1.

## Próximos pasos
1. Henry crea la sal de seudonimización en el archivo de variables local. (Parametrización de la vía B: hecha el 2026-11-16 por cuadros de diálogo, T-20261116-02, aprobada en la segunda evaluación independiente, `tareas/evaluaciones/2026-11-16-via-b-parametros-2.json`.)
   Valores para esta auditoría: Account ID `1207246` · cliente `mi-futuro` · inicio `2026-07-31` · fin `2026-11-01` (un día a cada lado del periodo, por la regla de sesión de 24 h).
2. Henry ejecuta la prueba con un contacto (escribe la cuenta y el contacto en los cuadros de diálogo) y, si da «sin cambios», el censo con los valores de arriba. Los scripts ya no tienen constantes de cliente que revisar.
3. F1: inventario en `config/INVENTARIO.md` a partir de lo ya leído y de lo que Henry copie del panel.
