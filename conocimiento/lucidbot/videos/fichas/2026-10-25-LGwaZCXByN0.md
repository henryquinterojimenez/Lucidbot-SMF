# 3. Utilizas disparadores y acciones en el CRM

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=LGwaZCXByN0 |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-04 · 8:43 |
| Tarea | T-20261025-27 (ronda R-20261025-05) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 367 segmentos, fusionados). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos. La ruta del menú y los formularios de los disparadores se muestran en pantalla: **pendientes de revisión visual** |

## Qué explica (según el audio)
- **[00:03] Desencadenadores y acciones de la plataforma**, distintos de los disparadores de IA. Están en *Herramientas > Desencadenadores y acciones*, según el audio. Funcionan en dos sentidos:
  - **algo pasa en el pipeline y se hace algo en LucidBot** ([03:07-05:08]). Los eventos que se mencionan son: nueva oportunidad, cambio de etapa, cambio de valor y cambio de estado. Las acciones mencionadas: iniciar un flujo, iniciar un paso externo, añadir o quitar etiqueta, fijar o quitar campo personalizado, notificar a los administradores y transferir la conversación a una persona;
  - **algo pasa en LucidBot y se hace algo en el pipeline** ([05:08-07:11]). Eventos mencionados: etiqueta añadida, cambio de campo personalizado, disparadores por fecha y hora, nuevo contacto, «y muchas más». Acciones: crear la oportunidad, cambiar prioridad, etapa o estado.
- **Ejemplos del audio**:
  - [00:03-01:06]: cuando se pone la etiqueta «compra realizada», la oportunidad pasa a estado **ganado**;
  - [02:07-03:07]: cuando el estado cambia a **perdido**, se lanza un flujo que pone la etiqueta «perdido»;
  - [04:08-06:10]: al moverla a la etapa «contactado», se fija un campo personalizado;
  - [05:08]: crear una oportunidad por cada contacto nuevo. Según el presentador, es más fácil que hacerlo con un flujo (como en el video 2).
- **[07:11] Caso logístico**: pedido confirmado; después, el estado de la guía de la transportadora («en camino», «entregado») cambia la etapa. Al entregarse, el estado pasa a ganado; una devolución, a perdido. Así se mide lo entregado frente a lo devuelto. Lo extiende a tickets, clínicas y ventas de alto valor.
- **[08:11] Conclusión del curso**: la creación manual es básica, usarlo en flujos es esencial, y la combinación de flujos y disparadores da «todo el potencial».

## Pendiente de revisión visual
Menú exacto, lista completa de eventos y acciones (el audio la resume con «etcétera») y la forma de activar cada disparador.

## Relación con la documentación
- R1-25, video '3. Utilizas disparadores y acciones en el CRM' (Localizada, descripción leída, sin transcripción; `conocimiento/lucidbot/sintesis-plataforma-api-crm.md`): es el propio video de esta ficha, registrado en la síntesis (Publicado 2025-03-04 (unos 9 min)). De la descripción la síntesis recoge como eventos la creación de un contacto, el cambio de etapa en un pipeline y la apertura de un correo. En el audio se oyen nuevo contacto y cambio de etapa (además de nueva oportunidad, cambio de valor o estado, etiqueta añadida, campo personalizado y disparadores por fecha y hora); la apertura de un correo no aparece en la transcripción. Fecha y duración coinciden con esta ficha (2025-03-04, 8:43). También figura como módulo del curso de R1-05 'Dominando el CRM de LucidBot al 100%' (artículo 10847173; la síntesis lo cita para los tres módulos). Esta ficha aporta la transcripción que la síntesis no tenía.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
- Si el estado «ganado» depende de una etiqueta («compra realizada») o del estado de la guía, la auditoría tiene que saber **quién o qué pone esa etiqueta**: un asesor, el bot o una integración. Sin eso, «ganado» no es una compra verificada (`docs/modelo-comercial.md`).
- Los disparadores que transfieren a una persona o notifican a los administradores son puntos a revisar en la atención (escalados).
- Lo ideal sería contrastar con SIESA las ventas marcadas como «ganado» por etiqueta.

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. **Instantes vistos (13):** 0:20, 0:50, 1:20, 1:50, 2:05, 2:10, 2:15, 2:20, 2:30, 2:50, 4:00, 5:30, 7:00 y 8:20. Son fotogramas sueltos, no un visionado continuo. No se transcriben nombres de personas.
- **0:20, Herramientas:** tarjetas «Automatización de Anuncios de Leads», «Desencadenadores y acciones», «Secuencias de Mensajes», «Enlaces de punto de entrada», «Magic Links» y «Generador de Códigos QR».
- **1:50-2:10:** lista de disparadores con carpetas y columna **«Activo»** (interruptor por disparador); «Añadir» abre el diálogo «Añadir Nuevo» con el nombre.
- **2:15-2:20, lista de eventos («+ Disparadores»), completa en dos fotogramas:**
  - Etiqueta Aplicada · Etiqueta Eliminada;
  - Campos Personalizados: Valor del campo personalizado cambiado · Activación basada en fecha/hora;
  - Chat en vivo habilitado · Conversación transferida al bot;
  - Nuevo Contacto · Contacto desuscrito del bot · Archivado · Seguimiento;
  - Pipelines: Nueva oportunidad/ticket creado · Oportunidad/ticket movido a la etapa · Valor de la oportunidad/ticket cambiado · Estado de la oportunidad/ticket cambiado · Prioridad de la oportunidad/ticket cambiada;
  - Secuencias: … · Desuscrito de la secuencia (el primer elemento de este grupo quedó tapado).
  - **No aparece ningún evento de «mensaje recibido».** [Visto en el video del 2025-03-04; no comprobado en la cuenta de Mi Futuro.]
- **0:50:** el evento «Etiqueta Aplicada» pide elegir la etiqueta en un desplegable.
- **2:30-4:00:** «Cuando esto sucede» → evento con sus parámetros (p. ej. «Estado de la oportunidad/ticket cambiado», pipeline y estado) y, a la derecha, «+ Acciones» (p. ej. «Iniciar Otro Flujo»).
- **5:30, lista de acciones («+ Acciones»):** Iniciar Otro Flujo · Iniciar Paso Externo · Añadir Etiqueta · Quitar Etiqueta · Establecer Campo Personalizado · Limpiar Campo Personalizado · Notificar a Administradores · Transferir conversación a humano · Pipelines (la lista podría seguir por debajo).
- **7:00-8:20:** bandeja con «El bot está activo» y los campos del contacto actualizados por el disparador.
- **Para Mi Futuro (P-2/P-3 §9.2):** según este video, los disparadores no se activan por un mensaje entrante, así que no sirven para probar la entrada automática.
