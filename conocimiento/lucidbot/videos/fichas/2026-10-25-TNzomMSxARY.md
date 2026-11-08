# 6. Asistente OpenIA (asistente de ventas con IA en un flujo)

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=TNzomMSxARY |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-03-26 · 22:36 |
| Tarea | T-20261025-28 (ronda R-20261025-05) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 1073 segmentos, fusionados). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos. El *prompt* de ejemplo se ve en pantalla y el audio solo lo resume: su texto exacto **no se conoce**. Los nombres de las opciones del editor, como «Fallo», «Éxito» y «Herramientas», salen del audio. Recomienda un modelo concreto «a enero de 2025»: puede estar desactualizado |

## Qué explica (según el audio)
- **[00:05] Estructura del flujo**:
  - empieza con una acción de OpenAI que recibe como entrada el último mensaje del cliente;
  - modelo recomendado «a enero de 2025»: la versión mini de GPT-4, por coste;
  - la respuesta se guarda en un campo personalizado («respuesta») y luego hay que **enviarla en un mensaje**, porque guardarla no la envía ([07:40-09:10]).
- **[01:36-07:40] Estructura del *prompt* de ventas** (plantilla de LucidBot), según el audio:
  - nombre de la tienda y del asesor, y objetivo del asistente;
  - **reglas de respuesta**: concisas, de menos de 50 palabras, sin asteriscos ni numerales, y corrigiendo nombres de ciudades y departamentos de Colombia para que no fallen las automatizaciones. Si el cliente dice «este mismo» al pedirle el teléfono, se usa el del chat;
  - **datos requeridos para la compra**: nombre, producto y características, ciudad, departamento, dirección, teléfono y cantidad;
  - flujo conversacional y mensaje de confirmación del pedido;
  - **catálogo** con precio por 1, 2 o 3 unidades y descripción, y preguntas frecuentes por producto. Interpretación: el objetivo es que responda como se quiere y no improvise; el subtítulo automático dice literalmente «para que él lo invente y responda tal cual como nosotros queremos» [06:49];
  - políticas (envío, reembolsos), métodos de pago (contraentrega, transferencia), preguntas frecuentes generales y **manejo de objeciones** («lo veo muy caro»).
- **[09:10-12:11] Texto o audio según el tipo de mensaje**: con una condición sobre el tipo del último mensaje, si es audio o voz se convierte la respuesta en audio con OpenAI o ElevenLabs y se envía como URL; si es texto, se envía en texto.
- **[12:11-15:13] Ahorro de audio**:
  - un contador de caracteres manda en texto las respuestas largas (más de unos 200 caracteres);
  - una división de tráfico 50/50 manda la mitad en texto y la otra mitad en audio.
- **[15:13-21:17] Imágenes**:
  - la imagen se guarda en un campo; OpenAI la analiza («describe qué hay») y una segunda llamada responde con esa descripción y el catálogo;
  - si es un producto, comprueba la disponibilidad u ofrece uno similar; si es un **comprobante de pago**, resume el monto, el banco y la fecha.
  - A otros archivos (PDF) se responde que no se pueden leer.
- **[21:17] Fallos de OpenAI**: en la salida de fallo se espera 5 s y se reintenta hasta 2 veces; si sigue fallando, puede faltar saldo o haber una caída.

## Pendiente de revisión visual
El texto completo del *prompt*, los nombres exactos de los bloques y condiciones, las opciones de voz y la configuración del reintento por fallo.

## Aplicación a la auditoría de bots (hipótesis, no comprobadas)
Lista de comprobación para auditar un asistente de ventas en LucidBot:
1. ¿El *prompt* tiene catálogo con precios y preguntas frecuentes actualizados? Es una causa de respuestas incorrectas o inventadas.
2. ¿Pide los datos mínimos del pedido y los valida (ciudad o departamento)?
3. ¿Tiene manejo de objeciones y mensaje de confirmación?
4. ¿Qué hace con audios, imágenes y comprobantes de pago? Un comprobante leído por IA **no** es una compra verificada.
5. ¿Hay reintento ante un fallo de OpenAI? Sin él, un fallo deja al cliente sin respuesta.
6. ¿El límite de 50 palabras y el corte texto/audio afectan a la calidad o a la claridad de precios?

## Revisión visual (2026-11-08)
- **Método:** Chrome de Henry (autorizado el 2026-11-08), video pausado y fotograma capturado. Duración: **22:35**. **Instantes vistos (4):** 02:31, 05:34, 10:03 y 11:44. Son fotogramas sueltos; el resto no se ha visto.
- **02:31:** acción OpenAI recién creada: «Información de la empresa (Prompt)» con «Eres un asistente útil», «Mensaje de Usuario» `{{last_input}}` y **«Disparadores de AI» con `connect_user_to_human` por defecto**.
- **05:34, prompt de ventas (fragmento):** modelo «GPT-4o mini»; el prompt incluye una sección «Flujo de conversación» con turnos numerados del tipo «1- Usuario: [Elige producto]» / «1- Bot: [Envía una pregunta breve y personalizada sobre el producto específico]», «2 -Usuario: [Quiere mas información]», «3-Usuario: [Quiero hacer un pedido]», «4- Usuario: [Proporciona los detalles del pedido]». Solo se vio esta parte: **el texto completo del prompt no se ha visto**.
- **10:03, condición:** el selector de reglas permite elegir variables como «Idioma», grupos «Ecommerce» («Se compraron los artículos», «El Carrito de Compra Contiene Artículos») y «Campos Personalizados»; operador «Es».
- **11:44, bloques:** «Condición #1» con «Tipo de último mensaje Es Texto» → «Enviar mensaje #1» con `{{Respuesta}}`, y «Tipo de último mensaje Es Audio / Voice» → acción OpenAI **«Convertir texto a voz»** con salidas Éxito y Fallo. Abajo a la izquierda aparece un aviso «No fue posible guardar».
- **Sigue sin verse:** las opciones de voz y la configuración del reintento por fallo.
