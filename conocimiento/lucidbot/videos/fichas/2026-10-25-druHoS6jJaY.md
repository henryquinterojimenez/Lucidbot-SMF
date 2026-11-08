# 2. Funcionalidades del CRM en flujos de trabajo

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=druHoS6jJaY |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-04 · 17:14 |
| Tarea | T-20261025-26 (ronda R-20261025-05) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 621 segmentos, fusionados). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con errores. La configuración de los flujos se hace en pantalla («aquí», «esto»): nombres exactos de campos y menús **pendientes de revisión visual**. Una prueba en el video falla primero; la causa no se entiende en el audio ([06:13-07:21]) |

## Qué explica (según el audio)
- **[00:03] Acciones de pipeline en un flujo**: en *Añadir contenido > Acciones > Pipelines* el audio enumera:
  - agregar el contacto al pipeline y moverlo a una etapa;
  - cambiar el valor de la oportunidad;
  - asignar administradores;
  - cambiar el estado (abierto, ganado o perdido) y la prioridad;
  - eliminar el contacto del pipeline.
- **[01:03] Campos de «agregar al pipeline»**: nombre de la oportunidad (texto fijo más variables, por ejemplo el nombre del contacto), valor, descripción, administrador, prioridad, estado («lo normal es abierto») y etapa inicial.
- **[02:06] Ejecución manual**: enviar ese flujo a un contacto desde la bandeja crea la oportunidad. La tarjeta indica que se creó por una automatización.
- **[03:09-08:21] Con disparador y datos capturados**:
  - un disparador («el cliente confirma su pedido») ejecuta un flujo de CRM que recoge datos (nombre, productos, ciudad, total) y crea la oportunidad con valor y descripción dinámicos;
  - el presentador advierte que el valor hay que **formatearlo** (sin comas) para que se guarde completo.
  - Su primera prueba no funcionó. El presentador dice que cometió un error con el disparador, pero el subtítulo no deja claro cuál ([06:13-07:21]).
- **[08:21-11:32] Crear un *lead* por cada contacto nuevo**:
  - el flujo por defecto comprueba una etiqueta («en CRM»); si no la tiene, agrega el contacto al pipeline y le pone la etiqueta, y si la tiene sigue el flujo normal;
  - aviso del presentador: si el *prompt* de OpenAI está activado, **tiene prioridad sobre la respuesta por defecto**, así que lo desactivó para la demostración.
- **[11:32-15:34] Actualizar la oportunidad**: otro flujo, activado al confirmar el pedido, la mueve a la etapa «confirmó pedido» y le pone el total como valor. Ideas que menciona:
  - mover a una etapa cuando el cliente pide una cotización;
  - escribir en la descripción un resumen de la conversación generado con un disparador de OpenAI;
  - marcar «ganado» cuando paga o cuando se entrega, según cómo se defina la venta.
- **[15:34-16:34] Limitación declarada**: si un contacto tiene varias oportunidades en el mismo pipeline, las acciones del flujo se aplican a **la última creada**. Según el presentador, estaban incorporando la selección por ID de oportunidad (en marzo de 2025). En otro pipeline se trata como otra oportunidad.

## Pendiente de revisión visual
Pantallas del editor de flujos (bloques, condiciones y conexión del disparador), formulario de la acción de pipeline y el aspecto del disparador «confirma su pedido».

## Relación con la documentación
- R1-24, video '2. Funcionalidades del CRM en flujos de trabajo' (Localizada, descripción leída, sin transcripción; `conocimiento/lucidbot/sintesis-plataforma-api-crm.md`): es el propio video de esta ficha, registrado en la síntesis (Publicado 2025-03-04 (unos 17 min)). De su descripción la síntesis recoge que el CRM permite automatizar el movimiento de contactos y el seguimiento de oportunidades; no se contrastó con el audio. Fecha y duración coinciden con esta ficha (2025-03-04, 17:14). También figura como módulo del curso de R1-05 'Dominando el CRM de LucidBot al 100%' (artículo 10847173; la síntesis lo cita para los tres módulos). Esta ficha aporta la transcripción que la síntesis no tenía.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- Para atribuir pedidos al bot, comprobar si el cliente crea o mueve oportunidades desde los flujos y con qué disparador. Si solo lo hace a mano, el CRM no mide lo que hace el bot.
- **Riesgo de datos**: con varias oportunidades por contacto en el mismo pipeline, la acción modifica la última. Se pueden sobrescribir valores o estados de un pedido anterior (recompra). Hay que verificar si ya existe la selección por ID.
- Revisar el formato del valor (sin separadores) en los flujos que capturan el total del pedido. Si no, el valor del embudo puede quedar mal.
- Si el *prompt* de IA está activo, puede saltarse el flujo por defecto que crea el *lead*. Conviene revisarlo al auditar por qué faltan oportunidades.

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. Son fotogramas sueltos; el resto no se ha visto. No se transcriben nombres de personas. Duración: **17:14**. **Instantes vistos (3):** 01:18, 06:28 y 07:08. El reproductor ofrecía audio doblado al inglés.
- **01:18, acción «Pipelines» > «Agregar contacto al pipeline»:** Pipeline · Nombre de la Oportunidad (texto con variables) · Valor · Descripción (opcional) · Administradores asignados (opcional) · Prioridad.
- **06:28, Ajustes > Canales > Webchats:** lista de webchats con columna **«Activo»** y botón «Añadir».
- **07:08, prueba en el webchat:** el bot pide nombre, ciudad y valor, los resume y termina con «He enviado tu pedido a un agente humano…»; el ponente dice que no le pidió responder así. Es coherente con la herramienta por defecto `connect_user_to_human` (interpretación, no comprobada).
- **Para Mi Futuro:** existe un canal Webchat con su propio interruptor «Activo» (ver P-2/P-3 §9.2). No comprobado en la cuenta 1207246.
