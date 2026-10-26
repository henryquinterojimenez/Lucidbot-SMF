# 1. Introducción al CRM de Lucid Bot

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=XwQdBZ_vgNA |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-07 · 22:41 |
| Tarea | T-20261025-25 (ronda R-20261025-05) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 1051 segmentos, fusionados sin solapes; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con errores («lit» por *lead*, «canva» por *kanban*, «lubot» por Lucid Bot). Muchas explicaciones dicen «aquí» o «este botón»: dependen de la pantalla y quedan **pendientes de revisión visual**. Contenido de marzo de 2025; puede haber cambiado |

## Qué explica (según el audio)
- **[00:05-01:05] Alcance del curso**: el CRM (pipelines) sirve para ventas, posventa, agendamientos, notificaciones y tareas. Este video es manual; los siguientes muestran cómo crear y mover oportunidades desde flujos y con disparadores y acciones, en los dos sentidos: algo en LucidBot cambia el CRM, o algo en el CRM dispara una acción en LucidBot (mensaje, notificación, correo).
- **[02:06-03:06] Tipos de pipeline**: hay tres plantillas. *Opportunity Center* es para ventas; *Support Center*, para tickets de soporte o posventa; *Custom* es libre. Según el presentador, se diferencian sobre todo en los textos («agregar oportunidad» frente a «agregar ticket») y en los estados. Se pueden crear tantos pipelines como se quiera (ventas, posventa, suscripciones, cancelaciones…).
- **[04:07] Etapas (*stages*)**: tablero tipo kanban. Por defecto trae una etapa de *lead* y se añaden otras (en el ejemplo: contactado, atendió reunión, esperando pago). Se pueden renombrar.
- **[05:08-06:08] Búsqueda, filtros y ajustes**: buscar por nombre o teléfono; filtrar por administrador asignado, estado y prioridad; ordenar por creación, prioridad o actualización. En los ajustes se elige qué se ve en la tarjeta (nombre, teléfono, correo, fecha, administradores, comentarios, ID, prioridad y valor).
- **[06:08-07:09] Permisos por administrador**: hay que dar permiso a cada persona. Se puede elegir entre superadministrador, solo ver, ver y editar, o editar y eliminar. El presentador recomienda **no dar permiso de eliminar**, para evitar que se borren oportunidades perdidas y se maquillen métricas.
- **[07:09-10:11] Crear una oportunidad a mano**: se elige un contacto y se indican nombre de la oportunidad, valor (en dólares, en el ejemplo), descripción, administradores asignados, prioridad (baja, media o alta), etapa y estado.
- **[10:11-13:14] Etapa frente a estado**, la distinción central del video:
  - la **etapa** es la posición en el embudo;
  - el **estado** es el desenlace: abierto, ganado o perdido en ventas; resuelto o no resuelto en soporte.
  - Advierte del error de crear una *etapa* llamada «ganado»: se gana o se pierde en cualquier etapa.
  - Por defecto el tablero muestra solo las oportunidades **abiertas**. Las ganadas o perdidas se ven filtrando por estado.
- **[14:15] Detalle de la oportunidad**: descripción, archivos adjuntos (por ejemplo, comprobantes de pago) y comentarios del seguimiento («se llamó, no contestó»).
- **[15:16-17:19] Relación con la bandeja de entrada**: desde la tarjeta se salta a la conversación del contacto. En la bandeja se ve en qué pipeline y etapa está, con sus comentarios. Menciona que el ID de la oportunidad sirve para integraciones por API.
- **[18:23-19:26] Support Center**: mismo funcionamiento, con tickets y estados «resuelto» o «no resuelto».
- **[19:26-20:27] Valor por etapa**: el tablero suma el valor de las oportunidades de cada etapa y el total, lo que da una lectura de la conversión del embudo.
- **[20:27-22:31] Custom y renombrar**: un pipeline libre sirve, por ejemplo, para tareas. Cualquier pipeline se puede renombrar (por ejemplo «ventas de mi e-commerce» o «quejas y reclamos»).

## Pendiente de revisión visual
La ubicación exacta del menú del CRM, los botones de agregar, de los tres puntos y de ir a la bandeja, el panel de ajustes y de permisos, y cómo se ve la tarjeta. El audio solo dice «aquí» y «este botón».

## Relación con la documentación
- R1-23, video '1. Introducción al CRM de Lucid Bot' (Localizada, descripción leída, sin transcripción; `conocimiento/lucidbot/sintesis-plataforma-api-crm.md`): es el propio video de esta ficha, registrado en la síntesis (Publicado 2025-03-07 (unos 23 min)). La síntesis solo leyó la descripción y la asigna al tema pipelines y oportunidades; no dice nada más de su contenido, por lo que no hay contraste con el audio. Fecha y duración coinciden con esta ficha (2025-03-07, 22:41). También figura como módulo del curso de R1-05 'Dominando el CRM de LucidBot al 100%' (artículo 10847173; la síntesis lo cita para los tres módulos). Esta ficha aporta la transcripción que la síntesis no tenía.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- Para medir pedidos y compras en el CRM, comprobar que el cliente usa **estados** (ganado o perdido) y no etapas llamadas «ganado». Si no, el embudo y las métricas quedan distorsionados (`docs/modelo-comercial.md`).
- Revisar los **permisos de eliminar**: la auditoría de oportunidades perdidas pierde valor si se pueden borrar.
- El valor por etapa permite una línea base del embudo, siempre que el valor se registre de forma coherente.
- La API de pipelines y oportunidades (`GET /pipelines/...` en la especificación) podría alimentar la medición en solo lectura. **No está comprobado.**
