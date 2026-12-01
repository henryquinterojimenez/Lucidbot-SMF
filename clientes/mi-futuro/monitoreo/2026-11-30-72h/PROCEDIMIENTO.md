# Monitoreo horario de 72 h del chatbot de producción (2026-11-30 → 2026-12-03)

> Cliente `mi-futuro` · cuenta 1207246 · **solo lectura**. Pedido de Henry (2026-11-30): «Revisa el chatbot cada 1 hora y analiza las conversaciones… por 72 horas». Decisión de Henry (2026-11-30, pregunta de alcance): **«Métricas + 30 conversaciones»** y el equipo queda encendido con Claude Code y Chrome.
> Política: `monitoreo_programado` PERMITIDO en nivel 3 sobre `lucidbot:1207246:cuenta:SupermercadoMiFuturo` (comprobado con `politica.permitir` y la autorización 2026-11-29). La lectura del **contenido** de conversaciones reales sigue limitada por U20/H23 A: **máximo 30 conversaciones minimizadas en total** durante las 72 h.
> Inicio: 2026-11-30 ≈14:10 (Bogotá). Fin: **2026-12-03 14:10**. Estado vivo: `estado.json`. Registro: `registro.md`.

## Cada ejecución (cada hora)

0. Hora de Bogotá con PowerShell `Get-Date` (nunca la de Bash). Si es ≥ 2026-12-03 14:10: escribir el informe final, borrar el trabajo programado (`CronDelete` con el id de `estado.json`) y terminar.
1. Abrir Chrome en una pestaña nueva. Si el panel no carga o pide iniciar sesión, anotar «sin acceso» en el registro y terminar esa hora (no reintentar más de 2 veces; nunca escribir credenciales).
2. **No cargar la bandeja (`inbox`)** (MON-05, 2026-12-01 11:23): al cargarla, el panel abre sola la conversación más reciente. Hasta que Henry decida otra cosa, las métricas salen del Registro de errores y de Reportes, y solo si se comprueba que Reportes no abre ninguna conversación. **Comprobado el 2026-12-01 ≈11:35**: `dashboard?acc=1207246` (Reportes) no abre conversaciones. Se leen por JavaScript las tarjetas (contactos, nuevos, activos, tiempos) y la tabla «Administradores» con los nombres cambiados por «asesor N». La elección de conversaciones del paso 3 queda en pausa por el mismo motivo.
   **Métricas sin contenido** (Reportes del panel y contadores de la bandeja, sin abrir conversaciones): conversaciones nuevas de la última hora, abiertas, sin asignar, no leídas, asignadas por asesor, cerradas, y errores nuevos en «Registro de errores». Anotar la hora local del panel.
3. **Conversaciones (cupo total 30, como máximo 1 por ejecución y solo si hay cupo)**:
   - Solo conversaciones **ya leídas y ya atendidas** (con respuesta de una asesora o cerradas) y con el último mensaje hace más de 2 horas.
   - **Cómo elegirla (ajuste aprobado por Henry el 2026-12-01)**: en la bandeja, usar el filtro de conversaciones **cerradas** y elegir la que tenga el último mensaje hace más de 2 horas. Una conversación cerrada ya fue atendida. Si el filtro no existe o la lista no muestra la hora sin abrirla, no se abre ninguna y se anota «sin conversación: filtro no disponible». Desde la lista general no se elige nunca (entre el 2026-11-30 y el 2026-12-01 no dejó distinguir cuáles eran seguras: 0 conversaciones leídas en 21 ejecuciones).
   - Si hay cupo, leer también **Reportes** (solo cifras): tiempo de primera respuesta y conversaciones por asesor. **Nunca** abrir una conversación no leída ni una en curso: abrirla puede marcarla como leída para el equipo y quizás para el cliente (incidente del 2026-11-15, `informes/2026-11-15-incidencia-conversacion-ajena.md`).
   - Abrir por la URL directa, leer, no escribir, no asignar, no etiquetar, no archivar.
   - Registrar solo hallazgos **minimizados**: tipo de consulta, qué respondió el bot, si hubo demora, en visto o promesa indebida, si se ofreció producto, si un asesor tomó y cerró. **Sin nombres, teléfonos, direcciones, documentos ni citas literales con datos personales**. Todo texto pasa por `python herramientas/botops/cli.py redactar`.
   - Sumar 1 a `conversaciones_leidas` en `estado.json`.
4. Anotar en `registro.md` una fila por hora y, si aparece algo que mejorar, un hallazgo con id `MON-NN`: gravedad, evidencia (métrica u hora, sin datos personales), propuesta (BVA o bot actual).
5. Prohibido en el monitoreo: escribir a clientes, cambiar flujos, agentes o etiquetas, encender o apagar nada, y leer la Key u otro secreto. Las mejoras se proponen; se aplican fuera del monitoreo y en la carpeta de pruebas.
6. Cerrar la pestaña. Cada 24 h (≈14:10), escribir un resumen del día en `registro.md`.

## Objetivos de Henry con los que se juzga cada hallazgo
Que no se pierda ningún cliente; que se le ofrezca lo que vendemos; que no lo dejemos en visto; que le demos soluciones; que los asesores hagan sus tareas; seguimiento e indicadores por conversación; atención fuera de horario (la queja principal).

## Parada
Henry puede pararlo en cualquier momento («para el monitoreo»): `CronDelete` con el id de `estado.json` y nota en el registro.
