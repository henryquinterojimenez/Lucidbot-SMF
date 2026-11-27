# Centro de IA de LucidBot — cuenta 1207246 (Mi Futuro) — lectura del 2026-11-20

Tarea T-20261120-02 (ampliación pedida por Henry el 2026-11-20) · solo lectura · **observado en el panel, sin probar**. No se pulsó «Guardar», «Añadir Nuevo», «Crear Nuevo», «Probar Ahora», «Subir Archivo», «Agregar regla» ni ningún interruptor. No se vio ninguna clave de API: la página guarda un objeto de configuración de OpenAI y un enlace «obtener clave» que **no se leyeron**.

## 1. Secciones que existen

| Dónde | Qué es y qué permite configurar (tal como se ve) | Qué hay hoy |
|---|---|---|
| Centro de IA > **Agentes de IA** | Lista de agentes (Nombre, Modificado). Menú de cada fila: «Establecer como agente predeterminado» (o «Quitar agente predeterminado»), «Probar Ahora» (solo en el predeterminado), «Renombrar», «Duplicar», «Eliminar». Botón «Añadir Nuevo» | 8 agentes; «Default Agent» es el predeterminado |
| Ficha de un agente | «Mensaje del sistema (Prompt)» · icono de ajustes con: «Tipo de respuesta de IA», «Modelo (OpenAI)», «Reasoning effort», «Verbosity» (los dos últimos solo aparecen con algunos modelos) · «Agregar mensajes al prompt» (pares Usuario/Asistente de ejemplo) · «Acciones de IA» («Permite que la IA realice acciones automáticamente mientras habla con los clientes», con «+ Agregar regla») · «Herramientas de IA» (selector múltiple) · «Cancelar» / «Guardar» | ver §2 |
| Centro de IA > **Herramientas de IA > Archivos** | «Respuestas de IA desde tus archivos: Sube documentos (PDFs, hojas de cálculo, etc.) y la IA los buscará para ofrecer respuestas inteligentes y con contexto.» Botón «Subir Archivo» | **Ningún archivo** |
| Centro de IA > **Herramientas de IA > Funciones de IA** | Lista de funciones. Cada una: «Nombre» (64), «¿Qué hace este disparador?» (500), «¿Qué datos recopilar?» (pares nombre → campo personalizado, con opción de calendario), «¿Qué flujo se desencadena?», «¿Qué mensaje se emite? (Opcional)». Menú: «Duplicar», «Eliminar» | 37 funciones, todas activas (§3) |
| Centro de IA > **Herramientas de IA > Servidores MCP** | «Conecta la IA a Sistemas Externos mediante MCP: Los Servidores MCP permiten que tus agentes de IA realicen tareas avanzadas conectándose a sistemas y servicios externos.» Botón «Añadir Nuevo». El formulario (no abierto; nombres de sus campos vistos en los datos de la página) pide URL, nombre, autenticación y selección de herramientas | **Ningún servidor** |
| Centro de IA > enlace **Palabras Clave** | Lista «Mensaje de Usuario → Respuesta Bot → Estado», con carpetas | 2 en la raíz: «MifuturoV2» → «Flow: Inicial» (activa) y «NuevoMiFuturo» → «Flow: Inicial» (inactiva); carpetas «Lucid Sales (V3 Pro)» y «LucidCalls - LucidSales» sin abrir |
| Menú lateral **Disparadores IA** | Abre «Funciones de IA» (ruta Ajustes / Integraciones): **es la misma lista de 37 funciones**, con cada fila desplegable («¿Qué hace este disparador?», «¿Qué mensaje se emite?»). No hay reglas con interruptor ni destino a agentes | las mismas 37 |
| Calendarios (Herramientas > Gestor de reservas) | Las funciones pueden «conectar calendario» a un dato | **Ningún calendario** |

## 2. Agentes

Ninguno de los 8 es usado por los flujos de «Mi Futuro v3» (que usan acciones «OpenAI > Generar texto»). El panel no muestra en la ficha en qué canales o flujos se usa cada agente ni si está «activo»; tampoco muestra temperatura, tokens máximos ni memoria (esos ajustes existen en la acción OpenAI de los flujos, no en la ficha del agente). Ninguno tiene «Acciones de IA» (reglas) ni base de conocimiento (no hay archivos). Fecha «Modificado»: «---» en todos.

| Agente (id) | Predeterminado | Modelo | Tipo de respuesta | Reasoning / Verbosity | Prompt | Mensajes de ejemplo | Herramientas conectadas |
|---|---|---|---|---|---|---|---|
| Default Agent (795720) | **Sí** | GPT-6 Luna | Texto | Baja / Media | 28 caracteres: «You are a helpful assistant.» | 0 | connect_user_to_human, Image Reader, Document Reader |
| Agente de comentarios (602321) | no | GPT-4.1 mini | Texto | — | 6.995 | 0 | ninguna |
| Agente Postventa GPT - LucidSales (442208) | no | GPT-4.1 mini | Texto | — | 11.159 | 15 | Asesor_garantias_LucidSales, Cancelar_pedido_LucidSales, Modificar_datos_LucidSales, Otra_compra_LucidSales, Fotos_LucidSales, Comprobante_pagos_LucidSales |
| Agente Postventa XAI- LucidSales (561120) | no | GPT-4.1 mini (así lo muestra el selector «Modelo (OpenAI)») | Texto | — | 14.408 | 21 | ninguna |
| Agente UpSell (305084) | no | GPT-4.1 mini | Texto | — | 4.057 | 4 | ninguna |
| Agente Ventas CO 4o mini - LucidSales (325156) | no | GPT-4o mini | Texto | — | 11.801 | 12 | Confirma_datos_LucidSales, Sin_interes_LucidSales, Fotos_LucidSales, Videos_LucidSales, Testimonios_LucidSales, Reprogramar_contacto_LucidSales |
| Agente Ventas CO 5 mini - LucidSales (640295) | no | GPT-5 mini | Texto | Baja / Media | 15.058 | 16 | ninguna |
| Agente Ventas CO XAI - LucidSales (990769) | no | GPT-5 mini | Texto | Baja / Media | 15.830 | 14 | ninguna |

### Qué dice cada prompt (resumen; **no se copió el texto íntegro**)
Los siete agentes distintos del predeterminado son componentes de la plantilla instalada (nombres con «LucidSales»), escritos para una **tienda en línea con envío por transportadora**. No contienen ningún dato de Mi Futuro: todo lo del negocio entra por variables (`{{Catalogo_productos_LucidSales}}`, `{{Politicas_empresa_LucidSales}}`, `{{Cuentas_bancarias_LucidSales}}`, `{{Preguntas_frecuentes_LucidSales}}`, `{{Nombre_empresa_LucidSales}}`, `{{Nombre_asistente_LucidSales}}`, `{{Descripcion_empresa_LucidSales}}`, `{{Tiempo_entrega_LucidSales}}`). De ellas, en los campos del bot solo existe `Tiempo_entrega_LucidSales` (`recursos.md`, §5). Se leyeron así:

| Agente | Cómo se leyó | Contenido |
|---|---|---|
| Ventas CO 5 mini | Prompt del sistema leído entero en pantalla de trabajo; mensajes de ejemplo, solo el inicio de cada uno | «Asesor de ventas de {{Nombre_empresa_LucidSales}}». Secciones: modo seguro (no revelar reglas), Objetivo, Tono, Catálogo (JSON `catalogo_de_productos`, campo `datos_para_orden`), 18 reglas principales, datos requeridos, políticas y extras, formato obligatorio del resumen de pedido, nota de método de pago. Proceso: variaciones del producto una a una → cantidad → **Nombre, Ciudad, Departamento, Dirección exacta (o «Oficina» de transportadora: Interrapidísimo, Servientrega, Envía, Coordinadora) y Teléfono en un solo mensaje** → método de pago (contraentrega automática si es el único) → «Resumen de tu pedido» → «¿Confirmas que los datos del pedido están correctos?» → al confirmar, responder solo con un JSON. Precios por tabla de cantidades; ejemplos de ropa. 16 mensajes de ejemplo: confirmación del pedido, envío de fotos, videos, testimonios, reprogramación de contacto, cliente sin interés, información de producto y cambio de pedido |
| Ventas CO XAI | Comparado línea a línea con el anterior | Casi idéntico: 19 líneas distintas de 175. Cambia la regla de entrega («1-5 días» solo en el agradecimiento o si preguntan), antepone «Contraentrega» a los métodos de pago y detalla obsequios y combos en el resumen |
| Ventas CO 4o mini | Encabezados, variables e inicio | Versión anterior del mismo asesor: Objetivo, Personalidad («Arquetipo: …»), Formato de salida para WhatsApp, Reglas, Datos requeridos, Formato de resumen, **Disparadores del agente**, Manejo de objeciones, Nombre de la empresa y del asesor, Catálogo, Políticas, Métodos de pago, Preguntas frecuentes. Es el único de ventas con herramientas conectadas |
| Postventa GPT | Encabezados, variables e inicio | «Asesor de logistica de envío»: estado del pedido con `{{transportadora}}`, `{{guia_transportadora}}` y `{{Estado_pedido}}`; pagos; resumen; reglas de faltantes y de postentrega; disparadores con confirmación previa (garantías, cancelar, modificar datos, otra compra, fotos, comprobante de pago); respuestas de 50 palabras o menos |
| Postventa XAI | Encabezados, variables e inicio | El mismo asesor de logística con más restricciones («Principio de intervención mínima», «Restricciones por Estado_pedido») y salida «JSON» en vez de disparadores |
| UpSell | Encabezados, variables e inicio | «Especialista en ventas de upsells»: ofrece un producto adicional (`{{producto_upsell}}`, `{{producto_json_upsell}}`) tras el pedido, con un mensaje único de oferta y manejo de sí / no / duda |
| Agente de comentarios | Inicio y variables | «Asesora de comentarios para redes sociales»: responde comentarios de publicaciones publicitarias (`{{last_commented_post_text}}`) y solo busca llevar a la persona al mensaje directo; nunca da precios en público |

Dos de los prompts usan una variable de nombre largo que el filtro de lectura enmascaró como `{{[TOKEN]}}` (es un nombre de variable de 24 o más caracteres, no un secreto).

**Riesgo observado**: el agente predeterminado solo dice «You are a helpful assistant.» y tiene la herramienta `connect_user_to_human`. Si la capa de IA de la cuenta responde antes que el flujo de respaldo (hipótesis ya anotada en `../../auditorias/2026-10-30-recorrido-y-confirmacion.md:67`), contesta sin saber nada del negocio.

## 3. Funciones de IA (las 37)

Todas `activa`, tipo `function`. «—» = vacío. Flujos con «(v3)» pertenecen a la carpeta leída.

| Función (id) | ¿Qué hace este disparador? | Datos que recoge → campo | Flujo que desencadena | Mensaje | Conectada a |
|---|---|---|---|---|---|
| ASESOR (159312) | — | — | FLUJO ASESOR (v3) | `{{Respuesta2}}` | Inicial A/B/C, Division |
| Asesor_garantias_LucidSales (888255) | — | — | Garantias - LucidSales | — | agente Postventa GPT |
| Cancelar_Pedido (1027958) | «Este disparador se activa cuando el cliente confirma desear cancelar el proceso de pedido» | — | ninguno | — | — |
| Cancelar_pedido_LucidSales (132631) | — | — | Cancelar GPT - LucidSales | — | agente Postventa GPT |
| Comprar (1010872) | «Este trigger se activa cuando el cliente desea pedir o comprar algo despues de ver las promociones» | — | 0X2_Bienvenido [Version antigua] | — | — |
| Comprobante_pagos_LucidSales (154040) | «Se activa al recibir un resumen de comprobante de pago» | — | Comprobante de pago - LucidSales | — | agente Postventa GPT |
| Conectar_Asesor (137685) | «Conecta el usuario al asesor» | — | Espera (v3) | `{{Mensaje}}` | Inicial A, FLUJO INFORMACION |
| Confirma_datos_LucidSales (177679) | «Este disparador se activa cuando el cliente responde  afirmativamente a la siguiente pregunta  o similar: ¿Confirmas que los datos del pedido están correctos?» | Metodo_de_pago, Productos_formato_de_resumen, Total_a_pagar, Nombre_y_apellido, Ciudad_con_zona_y_barrio | CB-GPT - LucidSales | — | agente Ventas CO 4o mini |
| Confirma_los_datos_del_pedido_ms (489928) | «…cuando el cliente responde  afirmativamente a la siguiente pregunta:  ¿puedes confirmarme si este es el pedido que deseas hacer?» | — | ROBOT - 005_Confirmacion Pedido | — | — |
| COTIZAR (149643) | — | — | FLUJO COTIZAR (v3) | — | Inicial B/C, Division |
| DATAFONO (179160) | — | — | **ninguno** | — | #4. METODO DE PAGO |
| Direccion (363251) | «…cuando el usuario da una direccion o desea cambiar su direccion registrada» | Direccion_dada_por_el_usuario → `Direccion_1` | ninguno | — | — |
| DOMI (113845) | «Este flujo se activa cuando el usuario elige domicilio» | — | Main (v3, ADDRESS) | — | #3. DOMI O RECOGER |
| Domicilio (428176) | «…cuando el usuario responde que prefiere su pedido a domicilio o similar» | — | Domicilio - Seleccion Alistador | — | — |
| EFECTIVO (171053) | — | — | **ninguno** | — | #4. METODO DE PAGO |
| Empaquetado_Domicilio (194699) | «…responde con "empacado por el domiciliario" o similar ¿Deseas que empaquetemos tu pedido o prefieres que el domiciliario se encargue de ello?» | — | Alistador - Empacado domicilio | — | — |
| Empaquetado_Mifuturo (984729) | «…responde con "empacado por el supermercado" o similar…» | — | Alistador - Empacado mi futuro | — | — |
| Finalizar (999039) | «Este trigger se activa cuando la compra ya ha sido confirmada y el usuario ya no va a interactuar» | — | 0010 --- Finalizacion --- | — | Inicial B/C |
| Fotos_LucidSales (199569) | «Se activa cuando el usuario pide fotos o imagenes.» | — | Imagenes GPT - LucidSales | — | agentes Postventa GPT y Ventas CO 4o mini |
| Guardar_datos_de_persona (213628) | «…responde afirmativamente a la pregunta o similar: "son correctos estos datos?"» | Nombre_completo → `Nombres`; Documento | Registro | — | — |
| Guardar_reprogramacion_LucidSales (109550) | «Se activa al recibir una fecha» | Fecha_recibida | ninguno | — | — |
| GuardarDATOSv3_A (151630) | «Este disparador guarda los datos del usuario.» | CreatedADDRESS, CreatedID, CreatedUser | CreateUserB (v3) | — | CreateUserA |
| GuardarDATOSv3_B (143481) | «Este disparador guarda los datos del usuario.» | CreatedADDRESS, CreatedID | CreateUserB (v3) | — | CreateUserA |
| Modificar_datos_LucidSales (193780) | — | — | Modificar pedido-GPT - LucidSales | — | agente Postventa GPT |
| Nuevo_Pedido (335513) | «…cuando el usuario desea realizar un nuevo pedido.» | — | Vendedor Don Campo CEDI | — | — |
| Otra_compra_LucidSales (133779) | — | — | Otra compra-GPT - LucidSales | — | agente Postventa GPT |
| Promociones (860208) | «Este trigger se activa cuando el usuario pregunta por una promocion o pregunta que promociones hay disponibles» | — | ninguno | — | — |
| RECOGER (164131) | — | — | Recoger Pedido (v3) | — | #3. DOMI O RECOGER |
| Reprogramar_contacto_LucidSales (113817) | «Se activa cuando el cliente solicita ser contactado en otro momento» | Ultimo_producto_mencionado_por_el_client | Reprogramacion-GPT - LucidSales | — | agente Ventas CO 4o mini |
| SedesActivas (523531) | «Guardar los campos de las sedes activas» | Sede_CEDI → `CEDI`; Sede_Mercado → `Mercado` | ninguno | — | — |
| Sin_interes_LucidSales (155773) | — | — | Sin interes - LucidSales | — | agente Ventas CO 4o mini |
| Suscribir_Lista_Precios (1008730) | «…responde  afirmativamente a la siguiente pregunta  o similar: ¿Quieres que te envie la lista de precios de hoy en adelante? » | Correo_Electronico → `Correo`; Numero_Telefono | 011_Suscripcion Lista | — | — |
| Testimonios_LucidSales (135230) | «Se activa cuando el usuario pide testimonios.» | — | Testimonios GPT - LucidSales | — | agente Ventas CO 4o mini |
| TRANSFERENCIA (179898) | — | — | **ninguno** | — | #4. METODO DE PAGO |
| VACANTE (155866) | — | — | FLUJO VACANTES (v3) | — | Inicial A/B/C, Division |
| VENTA (145645) | — | — | FLUJO VENTAS (v3) | — | Inicial B/C, Division |
| Videos_LucidSales (105907) | «Se activa cuando el usuario pide videos.» | — | Videos GPT - LucidSales | — | agente Ventas CO 4o mini |

«Conectada a» cubre los 8 agentes y los 30 flujos de v3; los otros 169 flujos de la cuenta no se revisaron, así que una función con «—» puede estar conectada en otro flujo.

Además de las funciones, el selector «Herramientas de IA» ofrece cuatro herramientas de la plataforma: `connect_user_to_human`, `Document Reader`, `Image Reader` y `Web Search`.

Rastros de negocio en funciones antiguas (interpretación): hubo una **lista de precios por suscripción** (`Suscribir_Lista_Precios`), una pregunta de **quién empaca el pedido** (supermercado o domiciliario), un flujo «Vendedor Don Campo CEDI», y una función `Promociones` hoy sin flujo.

## 4. Bases de conocimiento
No hay ninguna: 0 archivos, 0 servidores MCP, 0 calendarios. Todo el conocimiento del negocio está escrito dentro de los prompts de los flujos (sobre todo `prompts/flujo-informacion-openai-don-campo.md`) y en el campo del bot `LinkSedes`.

## 5. Capacidades que el panel ofrece y hoy no se usan (observadas en el panel, **sin probar**)

1. **Agentes con herramientas propias** en lugar de acciones OpenAI sueltas: prompt, mensajes de ejemplo, funciones y herramientas en un solo sitio, con «Probar Ahora».
2. **Mensajes de ejemplo** («Agregar mensajes al prompt», pares Usuario/Asistente): los usa la plantilla; los prompts de Mi Futuro meten los ejemplos dentro del texto.
3. **Acciones de IA** (reglas «que la IA realice acciones automáticamente mientras habla»): ninguna regla en ningún agente. No se abrió el formulario, así que no consta qué acciones ofrece.
4. **Archivos como base de conocimiento** (PDF, hojas de cálculo): sedes, horarios, preguntas frecuentes o lista de precios podrían vivir ahí en vez de en un prompt de 29.838 caracteres.
5. **Servidores MCP**: conexión a sistemas externos con autenticación y selección de herramientas.
6. **Herramientas de plataforma**: `Web Search`, `Image Reader`, `Document Reader` (solo las tiene el agente predeterminado) y `connect_user_to_human`.
7. **Funciones con datos**: cada función puede recoger datos con nombre y guardarlos en campos (lo usa la libreta de direcciones; las funciones de clasificación no recogen nada: ni producto, ni cantidad, ni sede, ni motivo).
8. **Descripción de la función** (500 caracteres): vacía en las que más pesan.
9. **Funciones con calendario** («conectar calendario») y gestor de reservas.
10. **Tipos de respuesta de IA**: «Texto», «Imagen | Video | Audio | Archivo», «Texto + Botones», «Carrusel», «Esperar». Hoy todo es «Texto».
11. **Selección de modelo** por agente: de GPT-4o y GPT-4.1 (mini, nano) a GPT-5.x y GPT-6.x, más un modelo de imagen; con «Reasoning effort» (Ninguno, Baja, Media, Alta) y «Verbosity» (Baja, Media, Alta) en los modelos que lo admiten.
12. **En la acción OpenAI de los flujos** (visto en los datos de los nodos): varias operaciones además de «Generar texto», modelos de imagen (`gpt-image-1`), voz (`alloy`), «recordar conversación», temperatura, tokens máximos, mapeo de la salida a uno o varios campos y entrada `{{ai.queued.messages}}` o `{{chat_history_large}}`.
13. **Agente predeterminado**: cualquier agente puede serlo; hoy lo es uno vacío.
14. **Duplicar** agentes y funciones (útil para versiones de prueba).
15. **No se vio** en el panel: salidas estructuradas con esquema, traspaso entre agentes, ni límites de gasto por agente. No constan como capacidad.
