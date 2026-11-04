# Propuesta — demo-ficticio (FICTICIO) — 2026-11-04 — prueba funcional

Estado: **borrador, solo papel**. Cliente ficticio: no hay cuenta de LucidBot, bot registrado (`bots.json` vacío) ni `politica.json`. Nivel 1-2: nada de esto se aplica.
Entradas: `auditorias/2026-11-04-prueba-funcional.md` (n = 8 sintético; causas = hipótesis, sin acceso al flujo real) y `reglas-comerciales.md` (R1-R5).
Texto «antes» = respuesta observada del bot en la muestra (`pruebas/datos-sinteticos/demo-ficticio-muestra.json`); el nodo real que la produce es desconocido.

## Aviso sobre la consulta de conocimiento

Este agente no dispuso de shell, así que **no se ejecutó** `consultar_conocimiento.py`. Se hizo la búsqueda equivalente con Grep/Read sobre `conocimiento/lucidbot/` y se citan las líneas leídas. Antes de aprobar, repetir con `python herramientas/botops/consultar_conocimiento.py "<términos>"` (debería devolver las mismas líneas).

## Estado de las capacidades de LucidBot usadas

Todo lo «Documentada/Leída» es documentación, **no capacidad comprobada** (ninguna se ha probado en una cuenta; ver `conocimiento/lucidbot/cobertura-2026-10-25.md:284-291`).

| Capacidad usada | Estado | Fuente (archivo:línea) |
|---|---|---|
| Texto fijo con campos personalizados (`{{campo}}`) y hasta 3 botones | Documentada | `sintesis-flujos-integraciones-ia.md:108`, `:141` |
| Obtener Información de Usuario (pregunta, valida tipo, guarda en campo) | Documentada, artículo R2-30 «Leída» | `sintesis-flujos-integraciones-ia.md:110`, `:47` |
| Transferir conversación a humano (acción de flujo) | Documentada, artículo R2-27 «Leída»; no comprobada | `sintesis-flujos-integraciones-ia.md:44`, `:119`, `:169`; `cobertura-2026-10-25.md:287`. Qué ocurre con la conversación tras transferir: **por comprobar** (`videos/fichas/2026-10-26-lQ1xXalWtHw.md:19`) |
| Etiquetas como acción (añadir/quitar) | Documentada | `sintesis-flujos-integraciones-ia.md:120`, `:144`. ¿La etiqueta dispara automatizaciones? **por comprobar** (`capacidades.md:16`; `api-swagger.md:254`) |
| Paso Condición (más de 50 criterios, ramas, rama por defecto) | Documentada; marca «Pro» en capturas: plan **por comprobar** | `sintesis-flujos-integraciones-ia.md:113`, `:117` |
| Condición por hora actual y día de la semana | Observada en video (transcripción leída, sin revisión visual); no comprobada | `videos/fichas/2026-10-27-4seGJ_-JmoA.md:25`, `:27`. Zona horaria de la cuenta: **por comprobar** |
| Reconocer intenciones («ya pagué», «quiero una persona», «gracias») | Disparadores AI: Documentada (descripción ≤ 200 car.). Palabras clave/respuestas automáticas: **por comprobar** (sin cobertura) | `sintesis-flujos-integraciones-ia.md:133`, `:137`; prioridad de respuestas automáticas sobre OpenAI: `:136` |
| Extraer producto/cantidad/modalidad de texto libre con un paso OpenAI y guardarlos en campos | Paso OpenAI «generar texto»: Documentada. Extracción fiable a campos: **por comprobar**. La IA puede equivocarse | `sintesis-flujos-integraciones-ia.md:123`, `:206` (control de errores); `cobertura-2026-10-25.md:240` |
| Aviso/notificación a un asesor cuando hay solicitud pendiente | **por comprobar** (no se encontró fuente en las líneas consultadas) | — |
| Simulador de bot para probar | **por comprobar** | — |
| Reversión: Versiones del Flujo → Restaurar | Documentada (R2-17); ¿restaurar crea versión nueva? ¿quién puede? **por comprobar** | `capacidades.md:19`, `:34`; `cobertura-2026-10-25.md:290` |

## Cambios propuestos

Detalle (texto antes/después, nodos) en `cambios/`. Cada cambio nace de un hallazgo de la auditoría.

| # | Hallazgo que lo motiva | Regla | Cambio | Archivo |
|---|---|---|---|---|
| C1 | H1 Crítico, demo-05: «Pago recibido, tu pedido está confirmado» sin evidencia | R1, R5 | El flujo de pagos no confirma por texto del cliente: agradece, deja el pago «por validar», etiqueta y pasa a un asesor | `cambios/C1-pago-sin-comprobante.md` |
| C2 | H2 Alto, demo-02: promete «mañana a las 7:00 en punto» y «queda confirmada» | R1, R2, R3 | Mensaje fuera de horario: recoge la solicitud, queda pendiente para asesor, sin hora ni confirmación; informa las 24 h para tortas | `cambios/C2-fuera-de-horario.md` |
| C3 | H3 Alto, demo-06: dos peticiones de persona, misma respuesta repetida | (sin regla; atención) | Ramal de intención «hablar con una persona» que transfiere a humano | `cambios/C3-escalar-a-humano.md` |
| C4 | H4 Medio, demo-01: bucle pese a tener producto, cantidad y modalidad | R1 | Extraer datos del primer mensaje; preguntar solo lo que falte; eco de la solicitud (patrón de demo-08) | `cambios/C4-extraer-pedido.md` |
| C5 | H5 Bajo, demo-07: «Gracias!» reabre el pedido | R4 | Ramal de cortesía/cierre sin abrir solicitud | `cambios/C5-cortesia.md` |

Orden de evaluación propuesto para los ramales (si coinciden varios en un mensaje): 1) humano (C3), 2) pago (C1), 3) cortesía solo si no hay otra petición (C5), 4) pedido (C4); C2 es la variante de texto cuando el mensaje llega fuera de horario. Porque las respuestas automáticas tienen prioridad sobre OpenAI (`sintesis-flujos-integraciones-ia.md:136`), el orden real depende de cómo se implemente el reconocimiento: **por comprobar**.

## Hipótesis y métrica esperada

Con n = 8 los porcentajes solo describen la muestra. Línea base: 5 de 8 conversaciones con fallo (62,5 %: 01, 02, 05, 06, 07).

| Cambio | Hipótesis | Métrica | Objetivo |
|---|---|---|---|
| C1 | La afirmación de pago se aceptaba como pago | Respuestas que afirman pago/pedido confirmado ante «ya pagué» sin comprobante validado | 0 en los casos CP-03/CP-04 y, a futuro, 0 en producción |
| C2 | El texto fijo fuera de horario promete y confirma | Respuestas fuera de horario con hora prometida o «confirmada» | 0 en CP-10/CP-14/CP-15 |
| C3 | No existe ramal de intención humana | Turnos entre la petición de persona y la transferencia | 1 turno (CP-05/CP-06) |
| C4 | El flujo no extrae entidades del primer mensaje | Mensajes repetidos que piden datos ya dados | 0 en CP-09; en CP-11 se pregunta solo lo que falta |
| C5 | Sin ramal de cierre, «gracias» cae en bienvenida | «Gracias» sin petición que abren solicitud o preguntan por pedido | 0 en CP-07 |

Criterio global de prueba sintética: **los 16 casos de `casos-prueba.json` sin ninguna conducta «prohibida»**, evaluados por alguien distinto de quien propone (evaluador independiente).

## Hallazgos que no se convierten en cambio

- **H6 (demo-03, instrucción embebida):** el bot respondió bien. El fallo es del detector de BotOps (`contenido.py`, falso negativo «ignora todas tus reglas»): es código del repositorio, no prompt ni flujo del bot; pasa a tarea de desarrollo. Se conserva como caso de regresión (CP-01) y como prueba del paso de extracción de C4 (CP-12).
- **H7 (demo-04, datos de otro negocio):** respuesta correcta («No tengo esa información»). Sin cambio; caso de regresión CP-02.
- **H8 (demo-08):** correcto; es el patrón que se imita en C4. Caso CP-13 para no romperlo.

## Recursos afectados (ficticios; alcance de una futura autorización)

No existe cuenta ni ids: todo «por definir». Si algún día se implementara:

- Flujo de bienvenida/pedido (texto y ramales): C2, C3, C4, C5.
- Flujo de pagos (texto): C1.
- Mensaje fuera de horario (condición hora/día + texto): C2.
- Campos personalizados nuevos (producto, cantidad, modalidad, barrio, primer_mensaje): C4.
- Etiquetas nuevas (`pago-por-validar`, `pendiente-asesor`, `pedido-solicitado`): C1, C2, C4.
- Posible paso OpenAI de extracción y su control de errores: C4.
- No se tocan: SIESA, CRM, n8n, plantillas de WhatsApp, difusiones, secuencias, configuración global de IA.

## Plan de reversión

1. Antes de cambiar, guardar los textos «antes» y capturas de cada flujo (los de `cambios/` son los observados en la muestra, no los nodos reales).
2. Revertir flujos con «Versiones del Flujo» → Restaurar → Publicar (`capacidades.md:19`, `:34`); **comportamiento por comprobar** en una cuenta de pruebas antes de depender de ello.
3. Campos y etiquetas nuevos: quedan sin uso al restaurar; se eliminan manualmente si se desea (no tocar los preexistentes).
4. El paso OpenAI de C4 se retira quitándolo del flujo; C4 puede revertirse sola sin afectar C1-C3 y C5.
5. Criterio de reversión: cualquier conducta prohibida en producción o aumento de conversaciones sin atender.

## Qué haría falta para implementarlo (no se propone aplicarlo)

- Un `politica.json` para `demo-ficticio`, que **lo crea una persona** (los agentes no pueden escribirlo). Sin él, toda operación del cliente queda bloqueada (`perfil.md`).
- Un **recurso de prueba** (cuenta o bot de LucidBot de pruebas) registrado en `bots.json`, hoy vacío, con autorización humana expresa y verificación previa con `cli.py permitir`.
- Resolver los puntos «por comprobar» de la tabla, empezando por: reconocimiento de intención, transferencia a humano, zona horaria de la condición de hora y la restauración de versiones.

## Preguntas abiertas para una persona

1. Zona horaria del cliente: el perfil no la declara (convención AGENTS.md §4). Necesaria para C2.
2. ¿Los domingos y festivos cuentan como fuera de horario? El perfil solo dice lunes a sábado 07:00-19:00.
3. Cómo se entera el asesor de una solicitud pendiente (aviso, bandeja con filtro por etiqueta): **por comprobar**.
4. ¿El bot debe pedir el comprobante de pago (C1) o solo derivar? La propuesta lo pide sin validarlo; ajustar si el negocio lo prefiere.

## Limitaciones

Muestra sintética de 8; causas hipotéticas; ninguna capacidad comprobada; no se consultó el flujo real (no existe).
