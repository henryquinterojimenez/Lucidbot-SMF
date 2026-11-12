# Mensajes fijos propuestos — Neumocesar

Estado: `propuesto`. Textos para aprobar con el cliente. Los que ya existen en los flujos se conservan y no se repiten aquí. `[…]` marca contenido que entrega el cliente; el bot no lo inventa.

## M1 · Menú (reemplaza el saludo que hoy redacta la IA)

Conserva el saludo oficial actual. Va como mensaje de lista, porque WhatsApp admite como máximo tres botones.

> ¡Hola! 👋 Bienvenido(a) a *IPS NEUMOCESAR*.
>
> Este canal está habilitado para la gestión de citas. ¿En qué podemos ayudarte?

Lista «Ver opciones»:

| Opción | Fija `Seleccion` |
|---|---|
| Agendar cita por EPS o aseguradora | AGENDAR |
| Reprogramar o cancelar una cita | REPROGRAMAR-CANCELAR |
| Agendar cita particular o prepagada | AGENDARPARTICULAR |
| Consultar resultados | RESULTADOS |
| Otra consulta | (va a M5) |
| Hablar con un asesor | (flujo ASESOR) |

Cambio frente al saludo actual: «exclusivamente» se retira, porque el bot deja de rechazar las demás consultas, y resultados y asesor pasan a estar a la vista. Si el cliente quiere el texto idéntico al de hoy, se deja igual y solo cambia quién lo envía.

## M2 · No te entendí

> No logré entender tu mensaje. Por favor elige una opción:

Seguido de la lista de M1.

## M3 · Formulario con alternativas (REGISTRO y «Solicitar Cita»)

Se conserva el texto actual de cada uno y se añaden dos botones:

- **[botón del formulario actual]**
- **No puedo abrirlo**
- **Hablar con un asesor**

Recordatorio (una sola vez):

> ¿Sigues ahí? Para continuar necesitamos tus datos. Puedes llenar el formulario o, si no te abre, responder aquí mismo.

## M4 · Captura por chat

> Sin problema, lo hacemos por aquí. Son pocas preguntas.

1. Tipo de documento (botones: Cédula · Tarjeta de identidad · Otro)
2. «Escribe el número de documento, sin puntos ni espacios.»
3. «Escribe tu nombre completo, como aparece en el documento.»
4. ¿Cómo será tu atención? (botones: EPS o aseguradora · Particular · Prepagada)
5. Si es EPS: «Escribe el nombre de tu EPS.»
6. Solo para cita: lista de categorías (las cinco de hoy) y servicio.

Respuesta inválida:

> Ese dato no parece correcto. [Qué formato se espera]. Inténtalo de nuevo.

Al tercer intento fallido o sin respuesta: flujo ASESOR con la nota de lo que falta.

## M5 · Otra consulta (reemplaza el mensaje de cierre)

> Con gusto. Esta es la información de *IPS NEUMOCESAR*:
>
> 📍 Sedes: […]
> 🕒 Horario de atención: […]
> 📞 Línea telefónica: […]
> 📄 Copia de historia clínica: […]
> ✉️ Peticiones, quejas y reclamos: […]
>
> ¿Necesitas algo más?

Botones: **Ver opciones** · **Hablar con un asesor**. La conversación no se cierra.

## M6 · Límite clínico

> Por este medio no podemos darte orientación médica ni interpretar resultados. Si tienes una urgencia, acude al servicio de urgencias más cercano o llama a la línea de emergencias.
>
> Te comunico con un asesor.

Texto por aprobar con la dirección médica de la IPS.

## M7 · Documentos

Se conserva el mensaje actual que pide orden médica e historia clínica. Se añade un botón **No los tengo a la mano** y, al recibir un archivo:

> Recibimos tu documento ✅. Un asesor lo revisará.

Archivo enviado fuera de esa etapa (se conserva el texto actual de «Inicial»).

## M8 · Fuera de horario

Se conserva el mensaje actual. Botones: **Resultados** · **Dejar mi solicitud**. Tras dejar la solicitud:

> Listo, tu solicitud quedó registrada. Un asesor te escribirá en nuestro próximo horario de atención: […].

Sujeto a la decisión del cliente (ver `../rediseno.md` §7).

## M9 · Paso a un asesor

Se conservan los textos actuales. Cuando exista un tiempo de atención acordado, se añade: «El tiempo de espera aproximado es de […].»
