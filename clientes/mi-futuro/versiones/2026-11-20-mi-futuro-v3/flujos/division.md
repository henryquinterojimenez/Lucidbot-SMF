# Flujo «Division» (carpeta Mi Futuro v3)

- **Id**: 1778200043494 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-22 · **Nodos**: 8
- **Lo inicia**: «Sedes» (1778199663089), en dos puntos.
- **Inicia**: ningún flujo directamente. Por herramientas de IA (159312, 149643, 155866, 145645): ver `../recursos.md`.
- **Lectura**: 2026-11-20, objeto de datos del editor. Texto y ruta observados en la configuración.

## Nodos

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #2 (177820005848) — paso inicial | Acciones | **OpenAI clasificador**: gpt-5.4-mini, entrada `{{ai.queued.messages}}`, salida al campo `Tipo_Pedido`, recordar sí, temperatura 0,4, 250 tokens, sin herramientas. Prompt abajo (texto 1) | Éxito → Actions #1 |
| Actions #1 (1778200041211) | Acciones | **OpenAI asistente**: gpt-5.4-mini, `{{ai.queued.messages}}`, salida `Respuesta2`, recordar sí, 0,4, 250 tokens, herramientas 159312, 149643, 155866, 145645. Prompt en `../prompts/division-openai-asistente.md` | Éxito → Send Message #1 |
| Send Message #1 (1778200062047) | Pregunta (espera) | Envía `{{Respuesta2}}`; guarda la respuesta en `Mensaje`; **continuación automática activada** (`autoContinue` 1, valor 3, unidad «1»: el panel lo guarda así; la unidad no se comprobó en pantalla) | Al responder → Actions #2 (inicio) · al caducar → Condition #2 |
| Condition #2 (1779249815003) | Condición | Conversación transferida a humano **es** No | Sí → Condition #1 |
| Condition #1 (1779249730836) | Condición, 2 ramas | (a) etiquetas `CEDI` o `CEDI.SIMPLE` **y** `Sede` es «CEDI» · (b) etiqueta `MERCADO.SIMPLE` **o** `Sede` es «Mercado» | (a) → …786146 · (b) → …803496 · ninguna → …832115 |
| Actions #2 (1779249786146) | Acciones | Transferir a humano (notifica) · Asignar a «1A. PENDIENTE CEDI» | — |
| Actions #2 (1779249803496) | Acciones | Transferir a humano · Asignar a «1B. PENDIENTE MERCADO» | — |
| Actions #2 (1779249832115) | Acciones | Transferir a humano · Asignar a «1. PENDIENTE GENERAL» | — |

## Texto 1: prompt del clasificador (literal, 1.013 caracteres aprox.)

> Tu tarea como agente es intentar detectar la intencion del usuario con solo el primer mensaje. Esto se divide en 3 categorias:
>
> 1. Compradores: personas que inician la conversacion pidiendo ciertos productos, solicitando productos, enviando una lista de productos para compra, indicando que quieren comprar o necesitan realizar un pedido.
>
> 2. Cotizadores: personas que inician la conversacion preguntando por el precio de un producto, pidiendo cotizacion de ciertos productos.
>
> 3. Vacantes: personas que estan interesadas en trabajar en los puntos de venta del supermercado, estos general mencionan las vacantes en las tiendas ya sea por venir por anuncios o algo.
>
> 4. Preguntas comunes de la empresa: personas que simplemente escriben para preguntar por ejemplo la direccion de un punto de venta.
>
> 5. Otro: personas que no caen en ninguna de las categorias anteriores.
>
> Debes responder unicamente con el codigo correspondiente:
> [1] > "Compra"
> [2] > "Cotizacion"
> [3] > "Vacante"
> [4] > "Consulta"
> [5] > "Otro"

## Observaciones (interpretación)
- El clasificador dice «3 categorías» y enumera 5.
- Su resultado (`Tipo_Pedido`) **no se usa** en ninguna condición de este flujo: el segundo asistente vuelve a decidir por su cuenta con herramientas.
- El prompt del asistente conserva una plantilla sin rellenar («[Pregunta]: [Respuesta]») y ordena saludar con «¿Cómo puedo ayudarte hoy?», frase que los prompts de «Inicial» prohíben.
- Es el único punto de la carpeta con espera que caduca y pasa a un equipo.
