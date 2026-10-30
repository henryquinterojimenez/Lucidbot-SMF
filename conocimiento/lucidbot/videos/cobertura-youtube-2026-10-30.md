# Cobertura de subtítulos de YouTube con evidencia local — 2026-10-30

Tarea T-20261030-04 (cliente: comun). Solo lectura de archivos locales: no se hizo ninguna solicitud a YouTube ni a la web, no se modificaron fichas ni el inventario y no se repitió el análisis de ninguna ficha. Este documento **no cambia estados del inventario**; solo aporta evidencia sobre el final de la fuente.

## 1. Cómo encajan 210 + 92 con los 316 del inventario

Conteo de filas de la tabla completa de `inventario.md` por la columna «Estado» (316 filas):

| Estado en la fila | Filas | Recuento de la tabla de recuentos |
|---|---|---|
| Analizado (transcripción) | 210 | «Transcripción analizada»: 210 |
| Procesado parcialmente | 14 | «Procesado parcialmente»: 14 |
| Localizado | 92 | «Pendientes»: 92 |
| **Total** | **316** | «Localizados (total del canal)»: 316 |

Los 14 que faltan para llegar de 210 + 92 = 302 a 316 son exactamente los 14 «Procesado parcialmente» (transcripción leída en parte). Ninguno está en otra categoría (no hay filas Bloqueado, No aplicable ni «obtenida y sin leer»). Su clase de cobertura es la de la sección 3:

| ID | Título | Clase |
|---|---|---|
| F6D42Ymd4iw | Cómo ver las acciones ejecutadas por el Bot a un contacto | cobertura por verificar |
| azPMrHjjTOc | Cómo ver las analíticas de un mensaje masivo enviado | cortado (evidencia local) |
| khyNbEj3pRE | Cómo bloquear un usuario en un flujo | cobertura por verificar |
| Gpuff5iKUIA | Cómo Crear ubicaciones | cobertura por verificar |
| EhosRR2ZQfc | Crear enlace de punto de entrada | cobertura por verificar |
| VHBscfHqMp0 | Integracion Claude | cobertura por verificar |
| hNFjnVzIRfQ | Generador de códigos QR | cobertura por verificar |
| rHRS4SIt38o | Como conectar canal de correo electrónico | cobertura por verificar |
| zz6CnuL47Zs | Integración de Facebook ADS | cobertura por verificar |
| hASg7Ps_Xjw | Cómo enviar una plantilla en un flujo | cobertura por verificar |
| IyiwmqE98uc | Funcionalidades y demo de Ecommerce | cobertura por verificar |
| Jn3mlRbHwQs | 4. Clonar voz y recomendaciones | cortado (evidencia local) |
| PuAodKZy2Vk | 🎓 Curso Básico de LucidBot con Luis Molina / Capitulo 1🤖 | cubierto (evidencia local) |
| CjIAUtZ5K5Y | Rankeamos 3 plataformas de IA y una arrasó: 🔥👀 Manychat, n8n y Lucidbot ¿adivinas cuál? 🏆 #IA | cobertura por verificar |

## 2. Criterio

Para cada video con subtítulo crudo local (`estudio-videos/cache/<id>.es.md`, informe de *watch* con la línea «Duration» y segmentos `[mm:ss]`):

- **Duración**: la del campo «Duration» del archivo (puede diferir 1 s de la del inventario).
- **Último segmento**: inicio del último segmento con marca de tiempo, incluidos los que solo dicen `[música]`.
- **Diferencia**: duración − inicio del último segmento. Incluye el tiempo que dura hablando ese último segmento; no es un hueco.
- **Fin de frase**: se mira solo el **último segmento con habla** (sin las marcas `[música]` finales). Las comprobaciones se aplican en este orden:
  1. *termina a mitad de frase*: no tiene puntuación final y su última palabra es funcional (artículo, preposición, conjunción, «que», posesivo…) o termina en guion, por ejemplo «…te envío toda la»;
  2. *cierre explícito*: el último segmento contiene una fórmula de despedida: «nos vemos», «hasta luego / pronto / la próxima / el próximo / el martes», «adiós», «chao», «ciao», «bye», «saludos», «bendiciones», «un abrazo», «excelente / feliz / buen(a)(s) día / tarde / noche», «éxito(s)» al final (no «con éxito») o «gracias», «gracias a todos», «gracias por todo» o «gracias por ver» al final del segmento;
  3. *punto final sin cierre explícito* o *sin puntuación ni cierre*: el resto.
- **Clase** (revisada tras la evaluación independiente):
  - «cubierto (evidencia local)»: solo con cierre explícito en el último segmento. Un punto final **no** basta, porque la transcripción automática añade puntos aunque la frase no esté acabada (por ejemplo, mgAYA5xG8no termina en «Una pregunta. Es posible.»). Los resúmenes de tutorial («esta guía cubrió…», «esperamos que te sea de ayuda») tampoco cuentan;
  - «cortado (evidencia local)»: **la transcripción** termina a mitad de frase y la diferencia es mayor de 5 s, lo que hace plausible que falte subtítulo para audio que sigue. Esto no prueba que falte contenido del video;
  - «cobertura por verificar»: todo lo demás. Incluye los finales a mitad de frase con una diferencia de 5 s o menos (puede que el propio video termine así, como nkRN_MPBXHE, que se despide justo antes) y todos los finales con punto pero sin cierre explícito.

Según el criterio de Henry, que el último subtítulo empiece antes del final del video **no** se toma como prueba de corte (puede haber silencio, música o créditos). En ningún video la diferencia supera 15 s: el máximo es 10 s.

Si falta `<id>.es.md`, se usa `<id>.md` (mismo formato, primeras sesiones) y se indica en la fila. Yjm29k_AnUg tiene un `.es.md` sin segmentos («unavailable evidence»). Su fila se completó a mano con la copia local del navegador en inglés (`Yjm29k_AnUg.en.navegador.md`, mencionada en su ficha), donde solo se miraron las últimas líneas. Con la misma regla queda «por verificar»: «thank you for your time» está en el penúltimo segmento, no en el último.

## 3. Resultado

| Clase | Analizados (210) | Procesado parcialmente (14) | Total (224) |
|---|---|---|---|
| cubierto (evidencia local) | 23 | 1 | 24 |
| cortado (evidencia local) | 0 | 2 | 2 |
| cobertura por verificar | 187 | 11 | 198 |
| Total | 210 | 14 | 224 |

### Una fila por video

| ID | Estado en inventario | Duración | Último segmento | Diferencia | Fin de frase (final del texto) | Clase |
|---|---|---|---|---|---|---|
| W8RWI1ZtMQY | Analizado (transcripción) | 1:35 | 1:33 | 2 s | sin puntuación ni cierre: «…Esperamos que esta herramienta te sea de gran ayuda» | cobertura por verificar |
| POJzC0SVTlg | Analizado (transcripción) | 1:27 | 1:23 | 4 s | sin puntuación ni cierre: «…os pasos necesarios para enlazar lucid Bot Google y Facebook» | cobertura por verificar |
| 6Y8_3ATBuMs | Analizado (transcripción) | 0:32 | 0:28 | 4 s | sin puntuación ni cierre: «…y con eso quedaría el contacto creado an» | cobertura por verificar |
| lUqvigZpq78 | Analizado (transcripción) | 1:03 | 0:59 | 4 s | sin puntuación ni cierre: «…a lo largo de la conversación con el usuario an» | cobertura por verificar |
| --iRjPdPFeg | Analizado (transcripción) | 0:41 | 0:35 | 6 s | sin puntuación ni cierre: «…casilla Haz clic en instalar finaliza» | cobertura por verificar |
| p1NkqWFaBCE | Analizado (transcripción) | 0:35 | 0:31 | 4 s | sin puntuación ni cierre: «…a ayuda lucid bot.co diagonal en el artículo errores comunes» | cobertura por verificar |
| kS1p4cRcZgc | Analizado (transcripción) | 1:35 | 1:33 | 2 s | punto final sin cierre explícito: «…Sigue los pasos para comunicarte de manera eficiente.» | cobertura por verificar |
| HApBrW04HbU | Analizado (transcripción) | 1:17 | 1:14 | 3 s | punto final sin cierre explícito: «…asos para otorgar roles y administradores de forma efectiva.» | cobertura por verificar |
| zOEZBa9J3_s | Analizado (transcripción) | 1:14 | 1:09 | 5 s | sin puntuación ni cierre: «…n activados haciendo click dejándolo activado de esta manera» | cobertura por verificar |
| tBZ6GZ0-i7A | Analizado (transcripción) | 1:03 | 1:00 | 3 s | sin puntuación ni cierre: «…tada con lucid Bot Esperamos que esta guía te haya sido útil» | cobertura por verificar |
| Vig-FN7SDVc | Analizado (transcripción) | 1:06 | 1:02 | 4 s | sin puntuación ni cierre: «…horarios específicos en los que el proceso avanzará» | cobertura por verificar |
| lo5k8i0eDuw | Analizado (transcripción) | 1:07 | 1:03 | 4 s | sin puntuación ni cierre: «…seleccionadas finaliza haciendo clic en continuar» | cobertura por verificar |
| 1JHUf-EPP2c | Analizado (transcripción) | 0:49 | 0:45 | 4 s | sin puntuación ni cierre: «…campos personalizados que tiene el contacto» | cobertura por verificar |
| kx9gLnAr4Ww | Analizado (transcripción) | 0:23 | 0:18 | 5 s | sin puntuación ni cierre: «…bir puedes eliminar en cualquier momento dándole clic a la x» | cobertura por verificar |
| HOFSAhtW7g8 | Analizado (transcripción) | 0:28 | 0:24 | 4 s | sin puntuación ni cierre: «…etiquetas agregadas haciendo clic en la x de la etiqueta» | cobertura por verificar |
| zBs-KIrZQTE | Analizado (transcripción) | 0:31 | 0:28 | 3 s | sin puntuación ni cierre: «…eliminarla an» | cobertura por verificar |
| I-J38OAna8I | Analizado (transcripción) | 0:25 | 0:19 | 6 s | sin puntuación ni cierre: «…automáticamente se cargará el archivo haga clic para enviar» | cobertura por verificar |
| u06Eu3wxAoM | Analizado (transcripción) | 0:36 | 0:31 | 5 s | sin puntuación ni cierre: «…así se cargará el mensaje automáticamente» | cobertura por verificar |
| Jamvd_XXr0U | Analizado (transcripción) | 0:57 | 0:52 | 5 s | sin puntuación ni cierre: «…responda el mensaje se te va a habilitar nuevamente el chat» | cobertura por verificar |
| OkB0a9NJOdg | Analizado (transcripción) | 1:25 | 1:20 | 5 s | sin puntuación ni cierre: «…filtros avanzados que desees y solo finalizas con continuar» | cobertura por verificar |
| JyBCaqv4gS4 | Analizado (transcripción) | 0:51 | 0:47 | 4 s | sin puntuación ni cierre: «…consultar de las muchas que lucid Bot tiene para ti» | cobertura por verificar |
| 5O_bnaAvLfU | Analizado (transcripción) | 0:29 | 0:26 | 3 s | sin puntuación ni cierre: «…ada hasta confirmar la asignación al destinatario específico» | cobertura por verificar |
| aGDNjT_XSkk | Analizado (transcripción) | 0:53 | 0:51 | 2 s | sin puntuación ni cierre: «…aprovechar esta herramienta de manera efectiva» | cobertura por verificar |
| ku8gujrpGtY | Analizado (transcripción) | 0:35 | 0:32 | 3 s | sin puntuación ni cierre: «…onfirmar la eliminación estos pasos te guiarán en el proceso» | cobertura por verificar |
| yA3w4uUGhVM | Analizado (transcripción) | 0:24 | 0:21 | 3 s | sin puntuación ni cierre: «…por el proceso de bloquear un contacto dentro de lucid Bot» | cobertura por verificar |
| 3CQvb_6hQFk | Analizado (transcripción) | 0:27 | 0:25 | 2 s | sin puntuación ni cierre: «…proporcionados para completar la tarea con éxito» | cobertura por verificar |
| 2Gu7xnoocrE | Analizado (transcripción) | 0:22 | 0:18 | 4 s | sin puntuación ni cierre: «…darle renombrar para modificar el nombre del flujo» | cobertura por verificar |
| mjU2chMrjrM | Analizado (transcripción) | 0:40 | 0:36 | 4 s | sin puntuación ni cierre: «…quieres guardar finaliza haciendo clic en continuar» | cobertura por verificar |
| vV9pvIPpOU0 | Analizado (transcripción) | 1:24 | 1:20 | 4 s | sin puntuación ni cierre: «…carpeta completa el proceso haciendo clic en continuar» | cobertura por verificar |
| VdJmZA0czRU | Analizado (transcripción) | 2:19 | 2:14 | 5 s | sin puntuación ni cierre: «…cambios No olvides activar tu nueva automatización» | cobertura por verificar |
| CojTW62UBsQ | Analizado (transcripción) | 0:57 | 0:54 | 3 s | sin puntuación ni cierre: «…momento en que llegue un mensaje que hayas configurado» | cobertura por verificar |
| fokvHg9BztY | Analizado (transcripción) | 0:26 | 0:24 | 2 s | sin puntuación ni cierre: «…a un código QR dentro de lucid Bot para el canal de WhatsApp» | cobertura por verificar |
| k7ZbGGMpWuo | Analizado (transcripción) | 0:24 | 0:17 | 7 s | sin puntuación ni cierre: «…analítica en cada sección del flujo en independiente» | cobertura por verificar |
| -w4bDpMf_g8 | Analizado (transcripción) | 0:31 | 0:28 | 3 s | sin puntuación ni cierre: «…R dentro de lucid Bot para el canal de Facebook Messenger an» | cobertura por verificar |
| F6D42Ymd4iw | Procesado parcialmente | 0:57 | 0:55 | 2 s | sin puntuación ni cierre: «…una gestión efectiva siguiendo estos pasos» | cobertura por verificar |
| ywwEC__H_kg | Analizado (transcripción) | 0:26 | 0:22 | 4 s | sin puntuación ni cierre: «…és del proceso para activar o desactivar el Bot en lucid Bot» | cobertura por verificar |
| x1e5VeJ2cpo | Analizado (transcripción) | 0:25 | 0:19 | 6 s | sin puntuación ni cierre: «…la hora y quién fue el administrador que envió el mensaje» | cobertura por verificar |
| jqKdQLHKlhI | Analizado (transcripción) | 0:35 | 0:32 | 3 s | sin puntuación ni cierre: «…rucciones proporcionadas para completar con éxito esta tarea» | cobertura por verificar |
| Xi9kl-ZDATw | Analizado (transcripción) | 0:44 | 0:40 | 4 s | sin puntuación ni cierre: «…de ayuda Navegar y Buscar información relevante en lucid Bot» | cobertura por verificar |
| azPMrHjjTOc | Procesado parcialmente | 0:34 | 0:28 | 6 s | termina a mitad de frase: «…porcentaje de mensajes recibidos abiertos o cados y» | cortado (evidencia local) |
| lQ1xXalWtHw | Analizado (transcripción) | 0:32 | 0:30 | 2 s | sin puntuación ni cierre: «…conversaciones entre human y Bots en lucid Bot» | cobertura por verificar |
| pfp6YxNsSyk | Analizado (transcripción) | 0:26 | 0:23 | 3 s | sin puntuación ni cierre: «…odos los datos de un usuario en flujos a través de lucid Bot» | cobertura por verificar |
| FZsMKPhc3ho | Analizado (transcripción) | 0:46 | 0:44 | 2 s | sin puntuación ni cierre: «…de baja de una secuencia de manera eficiente» | cobertura por verificar |
| HY_Ogvm6u8I | Analizado (transcripción) | 1:15 | 1:11 | 4 s | sin puntuación ni cierre: «…a configurar y eliminar Campos personalizados en lucid Bot» | cobertura por verificar |
| 3avde7ias00 | Analizado (transcripción) | 0:39 | 0:36 | 3 s | sin puntuación ni cierre: «…añadir o quitar etiquetas en un flujo usando lucid Bot» | cobertura por verificar |
| yDn-F8DjhSQ | Analizado (transcripción) | 0:28 | 0:26 | 2 s | sin puntuación ni cierre: «…agregar una pausa y simular escritura en lucid Bot» | cobertura por verificar |
| KUQJzo0rRd0 | Analizado (transcripción) | 0:32 | 0:29 | 3 s | sin puntuación ni cierre: «…ar notas de voz o archivos de audio en el flujo de lucid Bot» | cobertura por verificar |
| OdyRYlbxyTI | Analizado (transcripción) | 0:30 | 0:26 | 4 s | sin puntuación ni cierre: «…gregar un archivo en cualquier formato al flujo de lucid Bot» | cobertura por verificar |
| CRG298jn4ks | Analizado (transcripción) | 0:42 | 0:40 | 2 s | sin puntuación ni cierre: «…incorporación de vídeos a tus flujos en lucid Bot» | cobertura por verificar |
| _Mut_tqF4eY | Analizado (transcripción) | 0:42 | 0:38 | 4 s | sin puntuación ni cierre: «…so de obtener y guardar información del usuario en lucid Bot» | cobertura por verificar |
| 40WH6JKuxc4 | Analizado (transcripción) | 0:44 | 0:40 | 4 s | sin puntuación ni cierre: «…torial cubrió Cómo añadir una imagen a un flujo en lucid Bot» | cobertura por verificar |
| 8y2ojl_h_aQ | Analizado (transcripción) | 1:01 | 0:58 | 3 s | sin puntuación ni cierre: «…botones interactivos y opciones de respuesta en lucid Bot an» | cobertura por verificar |
| KLIK6D2V6U4 | Analizado (transcripción) | 2:29 | 2:24 | 5 s | sin puntuación ni cierre: «…lujo de cierre de venta para que no se le envíe este mensaje» | cobertura por verificar |
| 54T-CniBZ-M | Analizado (transcripción) | 2:17 | 2:12 | 5 s | sin puntuación ni cierre: «…r a los comentarios de Facebook usando chat gpt en lucid Bot» | cobertura por verificar |
| V-IocGrWJ2k | Analizado (transcripción) | 2:51 | 2:47 | 4 s | punto final sin cierre explícito: «…roceso de analizar imágenes utilizando Open AI con Lucidbot.» | cobertura por verificar |
| LQ2bK0AIEPs | Analizado (transcripción) | 2:45 | 2:43 | 2 s | sin puntuación ni cierre: «…herramienta de cuestionarios en lucid Bot» | cobertura por verificar |
| -JRZu0PNzMg | Analizado (transcripción) | 2:36 | 2:34 | 2 s | sin puntuación ni cierre: «…reservas sigue las instrucciones paso a paso» | cobertura por verificar |
| LYLk4eeyn2k | Analizado (transcripción) | 1:09 | 1:07 | 2 s | sin puntuación ni cierre: «…en tu flujo o si realizas cambios incorrectos» | cobertura por verificar |
| 475B93bxkx0 | Analizado (transcripción) | 0:45 | 0:42 | 3 s | sin puntuación ni cierre: «…operaciones y la eficiencia en los flujos de trabajo» | cobertura por verificar |
| vfxWBsv_Od0 | Analizado (transcripción) | 0:56 | 0:53 | 3 s | sin puntuación ni cierre: «…aprendiste Cómo dividir el tráfico en un flujo en lucid Bot» | cobertura por verificar |
| E2xUiR8njzQ | Analizado (transcripción) | 1:12 | 1:09 | 3 s | sin puntuación ni cierre: «…t desde configurar pausas hasta asignar intervalos de tiempo» | cobertura por verificar |
| ixR5kMLH0BY | Analizado (transcripción) | 1:37 | 1:34 | 3 s | sin puntuación ni cierre: «…tus flujos de trabajo según tus requisitos con facilidad» | cobertura por verificar |
| khyNbEj3pRE | Procesado parcialmente | 0:31 | 0:29 | 2 s | sin puntuación ni cierre: «…bloquear un usuario en un flujo de trabajo an» | cobertura por verificar |
| SLceZEFrW6c | Analizado (transcripción) | 0:41 | 0:39 | 2 s | sin puntuación ni cierre: «…archivar y desarchivar conversaciones en lucid Bot» | cobertura por verificar |
| GNQMt1CragQ | Analizado (transcripción) | 0:46 | 0:42 | 4 s | sin puntuación ni cierre: «…gestionar el seguimiento de conversaciones en lucid Bot» | cobertura por verificar |
| RcSwddDqnI8 | Analizado (transcripción) | 0:47 | 0:44 | 3 s | sin puntuación ni cierre: «…e Añadir notas a un usuario en un flujo utilizando lucid Bot» | cobertura por verificar |
| xFDL2KQ7oGs | Analizado (transcripción) | 0:38 | 0:36 | 2 s | sin puntuación ni cierre: «…administrador de manera eficiente en lucid Bot» | cobertura por verificar |
| Gpuff5iKUIA | Procesado parcialmente | 0:45 | 0:39 | 6 s | sin puntuación ni cierre: «…r para verificar puedes hacer clic aquí clic en vista previa» | cobertura por verificar |
| uiQ9RCdRKeM | Analizado (transcripción) | 1:12 | 1:08 | 4 s | sin puntuación ni cierre: «…eación de una respuesta de mención de historia con lucid Bot» | cobertura por verificar |
| 6nKussbz4GM | Analizado (transcripción) | 3:43 | 3:40 | 3 s | sin puntuación ni cierre: «…integrar el ev laabs y lubot esperamos te sea de gran ayuda» | cobertura por verificar |
| 3si5I4M17BY | Analizado (transcripción) | 1:03 | 1:00 | 3 s | sin puntuación ni cierre: «…omatización de comentarios en Instagram utilizando lucid Bot» | cobertura por verificar |
| qMLiY6-F3g8 | Analizado (transcripción) | 0:38 | 0:35 | 3 s | sin puntuación ni cierre: «…as respuestas de historias en instagram utilizando lucid Bot» | cobertura por verificar |
| EhosRR2ZQfc | Procesado parcialmente | 0:48 | 0:43 | 5 s | sin puntuación ni cierre: «…e le preguntará al usuario por cuál canal quiere comunicarse» | cobertura por verificar |
| VHBscfHqMp0 | Procesado parcialmente | 0:50 | 0:44 | 6 s | sin puntuación ni cierre: «…generada ingresa la clave De Api finaliza la configuración» | cobertura por verificar |
| rvd99W0Z4SM | Analizado (transcripción) | 0:51 | 0:47 | 4 s | sin puntuación ni cierre: «…proporcionada finaliza el proceso haciendo clic en continuar» | cobertura por verificar |
| zlOTHI_sBQo | Analizado (transcripción) | 3:38 | 3:35 | 3 s | sin puntuación ni cierre: «…falta cuanta más información y reglas tenga mejor responderá» | cobertura por verificar |
| kUHgMVDa758 | Analizado (transcripción) | 3:05 | 3:02 | 3 s | sin puntuación ni cierre: «…desde la selección de fechas hasta guardar la información» | cobertura por verificar |
| hNFjnVzIRfQ | Procesado parcialmente | 0:31 | 0:28 | 3 s | sin puntuación ni cierre: «…generar descarga el código QR generado an» | cobertura por verificar |
| aRUcTrHuYu4 | Analizado (transcripción) | 0:33 | 0:30 | 3 s | sin puntuación ni cierre: «…de manera rápida sencilla entre conversaciones en lucid Bot» | cobertura por verificar |
| rHRS4SIt38o | Procesado parcialmente | 1:05 | 1:00 | 5 s | sin puntuación ni cierre: «…copiaste ingresa el correo selecciona la opción de continuar» | cobertura por verificar |
| 0ht3tKT_DD0 | Analizado (transcripción) | 0:47 | 0:41 | 6 s | sin puntuación ni cierre: «…donde se guardará el número generado finaliza en guardar» | cobertura por verificar |
| zz6CnuL47Zs | Procesado parcialmente | 0:28 | 0:23 | 5 s | sin puntuación ni cierre: «…a continuar como el perfil de tu cuenta que quieres vincular» | cobertura por verificar |
| ZzR16uGg_fo | Analizado (transcripción) | 0:42 | 0:36 | 6 s | sin puntuación ni cierre: «…exportar selecciona exportar finaliza en descargar» | cobertura por verificar |
| aHsvcXCijJA | Analizado (transcripción) | 1:02 | 0:59 | 3 s | sin puntuación ni cierre: «…enviar una ubicación desde un flujo de trabajo en Bot» | cobertura por verificar |
| Gkzvibg0ysE | Analizado (transcripción) | 6:14 | 6:11 | 3 s | sin puntuación ni cierre: «…pront con la información de tu negocio en tiempo récord» | cobertura por verificar |
| NEDeh3kQeHw | Analizado (transcripción) | 4:19 | 4:16 | 3 s | sin puntuación ni cierre: «…listo para crear flujos de manera eficiente en la plataforma» | cobertura por verificar |
| rIXp8WLx-RU | Analizado (transcripción) | 2:41 | 2:37 | 4 s | sin puntuación ni cierre: «…variables finaliza dando clic en publicar» | cobertura por verificar |
| HWSEnLoCcMQ | Analizado (transcripción) | 0:35 | 0:30 | 5 s | sin puntuación ni cierre: «…interacción confirma para programar el envío» | cobertura por verificar |
| kYPePE6V6HE | Analizado (transcripción) | 2:18 | 2:12 | 6 s | sin puntuación ni cierre: «…las fotos y verifica que si se esté activando el disparador» | cobertura por verificar |
| rbDQo7rspc0 | Analizado (transcripción) | 4:00 | 3:57 | 3 s | sin puntuación ni cierre: «…esperamos que esto funcione perfectamente para ti eee» | cobertura por verificar |
| Yjm29k_AnUg | Analizado (transcripción) | 4:03 | 3:59 | 4 s | sin cierre explícito en el último segmento («and we hope this works perfectly for you»; «thank you for your time» está en el segmento anterior), fuente `Yjm29k_AnUg.en.navegador.md` | cobertura por verificar |
| -lFwRCoODRU | Analizado (transcripción) | 2:00 | 1:59 | 1 s | termina a mitad de frase: «…eficientemente y» | cobertura por verificar |
| oiFbF3N98Nw | Analizado (transcripción) | 0:51 | 0:48 | 3 s | sin puntuación ni cierre: «…de la configuración de la función de chat web de lucid Bot» | cobertura por verificar |
| zrR0kUDkmro | Analizado (transcripción) | 3:14 | 3:11 | 3 s | sin puntuación ni cierre: «…agendar citas en el mismo dentro de lucid Bot» | cobertura por verificar |
| jL4cOE1xHiU | Analizado (transcripción) | 9:08 | 9:05 | 3 s | sin puntuación ni cierre: «…los datos no se recolectaron automáticamente» | cobertura por verificar |
| MlVeEWL7L6U | Analizado (transcripción) | 2:22 | 2:20 | 2 s | sin puntuación ni cierre: «…esta tarea de manera ágil y efectiva en tus aplicaciones» | cobertura por verificar |
| X-TgtwCBA6k | Analizado (transcripción) | 2:46 | 2:42 | 4 s | sin puntuación ni cierre: «…y Cómo recuperar los datos si no se guardaron correctamente» | cobertura por verificar |
| y2atHT9EpgY | Analizado (transcripción) | 1:15 | 1:11 | 4 s | sin puntuación ni cierre: «…a guía cubrió los pasos para conectar lucid Bot y mastershop» | cobertura por verificar |
| 570f_L_RekU | Analizado (transcripción) | 4:19 | 4:15 | 4 s | sin puntuación ni cierre: «…nalizar y sincronizar tus comunicaciones de manera eficiente» | cobertura por verificar |
| GDQYe9TzOmg | Analizado (transcripción) | 1:41 | 1:39 | 2 s | sin puntuación ni cierre: «…la plantilla mastershop utilizando lucid Bot» | cobertura por verificar |
| Qc5MtiwvpN0 | Analizado (transcripción) | 8:24 | 8:22 | 2 s | sin puntuación ni cierre: «…múltiples productos utilizando los post ID» | cobertura por verificar |
| hASg7Ps_Xjw | Procesado parcialmente | 4:20 | 4:17 | 3 s | sin puntuación ni cierre: «…spondiente Así podrás gestionar tus plantillas con facilidad» | cobertura por verificar |
| HXnsU-s3Bgs | Analizado (transcripción) | 2:54 | 2:51 | 3 s | sin puntuación ni cierre: «…rear nuevos y activarlos o desactivarlos cuando lo necesites» | cobertura por verificar |
| ajXKTUOsKhQ | Analizado (transcripción) | 5:27 | 5:24 | 3 s | sin puntuación ni cierre: «…Cómo configurar el mensaje inicial para un solo producto» | cobertura por verificar |
| dH7VF4D6vA8 | Analizado (transcripción) | 1:27 | 1:24 | 3 s | sin puntuación ni cierre: «…gica para garantizar un proceso de ventas eficiente y fluido» | cobertura por verificar |
| 7JBgzlC3nJ8 | Analizado (transcripción) | 3:32 | 3:29 | 3 s | sin puntuación ni cierre: «…gestionar conversaciones según los productos ofrecidos» | cobertura por verificar |
| 2MNajfGrQ9w | Analizado (transcripción) | 2:40 | 2:37 | 3 s | sin puntuación ni cierre: «…configuración de proms para optimizar las interacciones» | cobertura por verificar |
| IyiwmqE98uc | Procesado parcialmente | 12:12 | 12:07 | 5 s | termina a mitad de frase: «…an ustedes eh configurar Pues todo el sistema eh desde estas» | cobertura por verificar |
| LGwaZCXByN0 | Analizado (transcripción) | 8:43 | 8:39 | 4 s | cierre explícito: «…ice de la manera más espectacular posible nos vemos entonces» | cubierto (evidencia local) |
| druHoS6jJaY | Analizado (transcripción) | 17:14 | 17:09 | 5 s | sin puntuación ni cierre: «…nces así aprendimos cómo poder utilizar el crm en los flujos» | cobertura por verificar |
| xcUd6HAyz28 | Analizado (transcripción) | 24:49 | 24:46 | 3 s | sin puntuación ni cierre: «…vés de flujos y para eso Los invito a dar el curso de flujos» | cobertura por verificar |
| XwQdBZ_vgNA | Analizado (transcripción) | 22:41 | 22:37 | 4 s | cierre explícito: «…ue ustedes puedan hacer esto automático nos vos en ese video» | cubierto (evidencia local) |
| Y-Szwy19Xt0 | Analizado (transcripción) | 1:07:31 | 1:07:28 | 3 s | cierre explícito: «…resueltas listo est muy bien feliz noche para todos» | cubierto (evidencia local) |
| nkRN_MPBXHE | Analizado (transcripción) | 1:27:35 | 1:27:32 | 3 s | termina a mitad de frase: «…finalizar esta reunión para que ya quede guardada para» | cobertura por verificar |
| enudtAyao6I | Analizado (transcripción) | 2:17:59 | 2:17:49 | 10 s | sin puntuación ni cierre: «…Dale an» | cobertura por verificar |
| pnNIr8s834o | Analizado (transcripción) | 2:07:37 | 2:07:32 | 5 s | cierre explícito: «…e tengan una excelente noche nos vemos el martes hasta luego» | cubierto (evidencia local) |
| AelKBfGrrfw | Analizado (transcripción) | 1:20:02 | 1:19:58 | 4 s | cierre explícito: «…Y nos vemos entonces el día jueves eh con algo nuevo.» | cubierto (evidencia local) |
| J9KE6FLc748 | Analizado (transcripción) | 7:50 | 7:45 | 5 s | sin puntuación ni cierre: «…stedes pues ahorren tiempo a la hora de construir sus flujos» | cobertura por verificar |
| SV-xnXA6qNU | Analizado (transcripción) | 1:31 | 1:27 | 4 s | punto final sin cierre explícito: «…funcionalidades como ver analíticas o obtener el enlace. M.» | cobertura por verificar |
| QAyXTqn9gDA | Analizado (transcripción) | 0:17 | 0:13 | 4 s | sin puntuación ni cierre: «…todo el ecosistema de flujos en lucid Bot empecemos» | cobertura por verificar |
| yNe8EAIjXIA | Analizado (transcripción) | 2:37 | 2:34 | 3 s | punto final sin cierre explícito: «…ningún problema al hacer la integración con estos pasos. M.» | cobertura por verificar |
| KMytcFEVA50 | Analizado (transcripción) | 1:55 | 1:52 | 3 s | punto final sin cierre explícito: «…para que lo puedas integrar e nuevamente. ¿Listo? M.» | cobertura por verificar |
| 7vSrtVb0x5A | Analizado (transcripción) | 3:45 | 3:42 | 3 s | punto final sin cierre explícito: «…sas cuentas. Entonces, por favor, no elimines nada. y listo.» | cobertura por verificar |
| DChR_Ps9r-Q | Analizado (transcripción) | 1:46 | 1:44 | 2 s | sin puntuación ni cierre: «…cambios que quieras hacer en tu eh perfil de número» | cobertura por verificar |
| 65GHsZ-5Vlo | Analizado (transcripción) | 6:12 | 6:08 | 4 s | punto final sin cierre explícito: «…ctamente integrado chat GPT open a la cuenta de Lucit. Yeah.» | cobertura por verificar |
| ZLNKLbRxpvM | Analizado (transcripción) | 1:09 | 1:06 | 3 s | punto final sin cierre explícito: «…todos los mensajes siempre los vas a encontrar en inbox. M.» | cobertura por verificar |
| HjkgIgktscQ | Analizado (transcripción) | 1:12 | 1:09 | 3 s | punto final sin cierre explícito: «…entrando de forma correcta a la plataforma de Lu. Sí.» | cobertura por verificar |
| 7Ht9qVmOOmM | Analizado (transcripción) | 2:14 | 2:11 | 3 s | punto final sin cierre explícito: «…. Y ya de esta forma te queda configurado tu método de pago.» | cobertura por verificar |
| o60GGDWhQH8 | Analizado (transcripción) | 3:55 | 3:54 | 1 s | punto final sin cierre explícito: «…para que empieces a gestionar tu bot de forma correcta.» | cobertura por verificar |
| gy8sWbq5N4E | Analizado (transcripción) | 4:49 | 4:43 | 6 s | sin puntuación ni cierre: «…tanto en Aplicación como en Api Eh pues Bajo el mismo número» | cobertura por verificar |
| CV2LBACl60I | Analizado (transcripción) | 4:28 | 4:26 | 2 s | sin puntuación ni cierre: «…mal funcionamiento de el futuro número en Luci» | cobertura por verificar |
| dNUkNTZ0UVw | Analizado (transcripción) | 1:33:59 | 1:33:56 | 3 s | punto final sin cierre explícito: «…er esta semana, no esta semana que viene, sino la siguiente.» | cobertura por verificar |
| TNzomMSxARY | Analizado (transcripción) | 22:36 | 22:30 | 6 s | sin puntuación ni cierre: «…ones que pueden hacer cuando se presente algún fallo de open» | cobertura por verificar |
| rokW3Vds9Xc | Analizado (transcripción) | 5:20 | 5:16 | 4 s | punto final sin cierre explícito: «…la cual se crean campos personalizados y etiquetas.» | cobertura por verificar |
| I5yEgCuYJiU | Analizado (transcripción) | 59:44 | 59:41 | 3 s | sin puntuación ni cierre: «…a crear para Eh Pues digamos que manejar la conversación» | cobertura por verificar |
| iFmqf66Qtqs | Analizado (transcripción) | 7:11 | 7:07 | 4 s | punto final sin cierre explícito: «…as cosas que construyen pues como un buen flujo del proceso.» | cobertura por verificar |
| iO5wT1RbH3I | Analizado (transcripción) | 5:30 | 5:28 | 2 s | punto final sin cierre explícito: «…escalar tu negocio a otro nivel realmente.» | cobertura por verificar |
| wli0McR6f5Y | Analizado (transcripción) | 3:54 | 3:50 | 4 s | punto final sin cierre explícito: «…del cliente. Yo sí lo he recomendado ya y lo seguí haciendo.» | cobertura por verificar |
| NQJsWlB6T7c | Analizado (transcripción) | 2:16:02 | 2:15:59 | 3 s | punto final sin cierre explícito: «…a quedar grabada en YouTube. ¿Listo?» | cobertura por verificar |
| ib1k6wTMk58 | Analizado (transcripción) | 3:23 | 3:22 | 1 s | punto final sin cierre explícito: «…Yeah.» | cobertura por verificar |
| N0cxumxNuP4 | Analizado (transcripción) | 13:06 | 13:02 | 4 s | punto final sin cierre explícito: «…conectar Dropy y cómo subir el pedido. Co?» | cobertura por verificar |
| SiP9tw_9abg | Analizado (transcripción) | 0:59 | 0:55 | 4 s | punto final sin cierre explícito: «…ntonces, quédense en ese tutorial y espero que lo disfruten.» | cobertura por verificar |
| jMzwbzo2lZc | Analizado (transcripción) | 21:47 | 21:46 | 1 s | punto final sin cierre explícito: «…rapidísimo. Listo. Entonces, bueno, no cuenta.» | cobertura por verificar |
| bWDa9oYqL3Y | Analizado (transcripción) | 14:08 | 14:06 | 2 s | punto final sin cierre explícito: «…sé, algo ahí ya pueden trabajar como algo más fuerte. Yeah.» | cobertura por verificar |
| mgAYA5xG8no | Analizado (transcripción) | 1:33:57 | 1:33:55 | 2 s | punto final sin cierre explícito: «…¿cómo estás? Juan. Una pregunta. Es posible.» | cobertura por verificar |
| xnuIKcjbWAc | Analizado (transcripción) | 1:51:54 | 1:51:53 | 1 s | sin puntuación ni cierre: «…nto, pues, me da pena. No, no te preocupes. Pero lo que pasa» | cobertura por verificar |
| IW6SmiNBWrE | Analizado (transcripción) | 2:42 | 2:33 | 9 s | punto final sin cierre explícito: «…r el link de referidos para ganar eh comisiones con los bot.» | cobertura por verificar |
| a9Q5pXLMdOA | Analizado (transcripción) | 1:46:24 | 1:46:15 | 9 s | cierre explícito: «…Gracias. Hasta luego. Hasta luego.» | cubierto (evidencia local) |
| 4seGJ_-JmoA | Analizado (transcripción) | 2:16:54 | 2:16:52 | 2 s | cierre explícito: «…todos. Ciao. Ciao.» | cubierto (evidencia local) |
| m9M2D299q1s | Analizado (transcripción) | 2:00:53 | 2:00:52 | 1 s | punto final sin cierre explícito: «…yo, que aquí pues van a poder eh ver un negocio interesante.» | cobertura por verificar |
| B7blUrdFRXI | Analizado (transcripción) | 1:49:50 | 1:49:45 | 5 s | punto final sin cierre explícito: «…lleguen pues que que quieran hacer integración con nosotros.» | cobertura por verificar |
| dnEGRKfAzCg | Analizado (transcripción) | 4:53 | 4:51 | 2 s | punto final sin cierre explícito: «…ya quedaría funcional el sistema. No, no, no, no.» | cobertura por verificar |
| Q7XefgFQWIg | Analizado (transcripción) | 1:46 | 1:43 | 3 s | punto final sin cierre explícito: «…No, no, no, no, no, no, no, no.» | cobertura por verificar |
| D6C1d91NX5s | Analizado (transcripción) | 1:29 | 1:19 | 10 s | punto final sin cierre explícito: «…abrimos y lo vamos a pegar. Le damos guardar.» | cobertura por verificar |
| Jn3mlRbHwQs | Procesado parcialmente | 5:50 | 5:40 | 10 s | termina a mitad de frase: «…los audios desde la plataforma de Sí, por» | cortado (evidencia local) |
| A04AjMkTUkw | Analizado (transcripción) | 2:06 | 2:01 | 5 s | punto final sin cierre explícito: «…videos vamos a entrar en detalles en cada uno de ellos.» | cobertura por verificar |
| 3OKc0acnlkY | Analizado (transcripción) | 2:42 | 2:36 | 6 s | punto final sin cierre explícito: «…minutos de audio para tener excelentes resultados.» | cobertura por verificar |
| -a_J2TvNM2k | Analizado (transcripción) | 1:40 | 1:33 | 7 s | punto final sin cierre explícito: «…Listo, muchísimas gracias por tu información.» | cobertura por verificar |
| mxK6cAhSBxc | Analizado (transcripción) | 1:11 | 1:03 | 8 s | punto final sin cierre explícito: «…Me encanta la solución a todos los problemas.» | cobertura por verificar |
| ZzLIsZI80Rs | Analizado (transcripción) | 0:53 | 0:47 | 6 s | punto final sin cierre explícito: «…lo primordial para el comercio electrónico.» | cobertura por verificar |
| TJZ6EUPlqUI | Analizado (transcripción) | 0:33 | 0:29 | 4 s | punto final sin cierre explícito: «…Oh.» | cobertura por verificar |
| llHCvWHtDRc | Analizado (transcripción) | 0:38 | 0:31 | 7 s | punto final sin cierre explícito: «…tiempo mientras la IA atiende y da soporte por ti.» | cobertura por verificar |
| z72C5__v9NA | Analizado (transcripción) | 0:42 | 0:36 | 6 s | punto final sin cierre explícito: «…haz que tus asistentes respondan por ti.» | cobertura por verificar |
| pdwZs5--C68 | Analizado (transcripción) | 0:50 | 0:44 | 6 s | punto final sin cierre explícito: «…que tener todo tipo de negocios porque es el futuro. No.» | cobertura por verificar |
| D-5LgWM8j1U | Analizado (transcripción) | 0:42 | 0:33 | 9 s | punto final sin cierre explícito: «…rvicio que realmente te libra y no te limita el crecimiento.» | cobertura por verificar |
| xgABcleRerc | Analizado (transcripción) | 0:51 | 0:47 | 4 s | punto final sin cierre explícito: «…reacción fue muy muy gratificante.» | cobertura por verificar |
| HF5ARxQqifo | Analizado (transcripción) | 3:51 | 3:47 | 4 s | punto final sin cierre explícito: «…no vayan a afectar todos los flujos que tenemos.» | cobertura por verificar |
| xbqQiT3coI4 | Analizado (transcripción) | 3:40 | 3:32 | 8 s | punto final sin cierre explícito: «…esto ya tenemos un mensaje de inactividad creado.» | cobertura por verificar |
| z7myI12aOg8 | Analizado (transcripción) | 6:16 | 6:08 | 8 s | cierre explícito: «…video. Y no sería más. Éxito.» | cubierto (evidencia local) |
| rfykFPvtCMw | Analizado (transcripción) | 3:16 | 3:14 | 2 s | punto final sin cierre explícito: «…tenemos la segunda parte de la configuración finalizada.» | cobertura por verificar |
| gR2h2eciMQU | Analizado (transcripción) | 0:58 | 0:56 | 2 s | punto final sin cierre explícito: «…de respaldo colocar siempre el flujo principal estándar. M.» | cobertura por verificar |
| RYHd5_mD89M | Analizado (transcripción) | 1:18 | 1:17 | 1 s | punto final sin cierre explícito: «…tendríamos todas las precauciones tomadas.» | cobertura por verificar |
| 5admn2a_-UU | Analizado (transcripción) | 0:54 | 0:51 | 3 s | punto final sin cierre explícito: «…nstalada? Porque vemos la carpeta del asistente estándar. M.» | cobertura por verificar |
| 4c3xajW0ghA | Analizado (transcripción) | 43:43 | 43:40 | 3 s | cierre explícito: «…Gracias, Juan. Muchas gracias. M.» | cubierto (evidencia local) |
| QXz6ZG4VcVo | Analizado (transcripción) | 7:38 | 7:36 | 2 s | cierre explícito: «…las al sistema. ¿Listo? Nos vemos en una próxima. Yeah.» | cubierto (evidencia local) |
| DGruAkeLxcc | Analizado (transcripción) | 7:01 | 6:58 | 3 s | punto final sin cierre explícito: «…tamos entonces ahora en contacto. Me está pauso esto. Listo.» | cobertura por verificar |
| bsTJmeiqz3M | Analizado (transcripción) | 7:59 | 7:54 | 5 s | punto final sin cierre explícito: «…Dale, con gusto. Listo. Acá.» | cobertura por verificar |
| cy_X0UzIbzk | Analizado (transcripción) | 12:51 | 12:48 | 3 s | punto final sin cierre explícito: «…demás. Listo.» | cobertura por verificar |
| PuAodKZy2Vk | Procesado parcialmente | 1:02:10 | 1:02:05 | 5 s | cierre explícito: «…que hay mucho por aprender. Que tengan excelente tarde.» (fuente `PuAodKZy2Vk.md`) | cubierto (evidencia local) |
| wzw7vl8pnzI | Analizado (transcripción) | 1:35 | 1:34 | 1 s | punto final sin cierre explícito: «…emente escríbeme al DM y un agente de Lucid Bot te atenderá.» | cobertura por verificar |
| Qxypo_8Ke8c | Analizado (transcripción) | 0:37 | 0:37 | 0 s | punto final sin cierre explícito: «…¿ya conocías esta gran herramienta? Yeah.» | cobertura por verificar |
| CO7n_cFPh_s | Analizado (transcripción) | 1:47 | 1:46 | 1 s | punto final sin cierre explícito: «…crear contenido de inteligencia artificial. Ha.» | cobertura por verificar |
| 5MSjo1fT0bE | Analizado (transcripción) | 0:26 | 0:25 | 1 s | punto final sin cierre explícito: «…a regalar 7 días gratis de uso de la plataforma. M.» | cobertura por verificar |
| CjIAUtZ5K5Y | Procesado parcialmente | 0:41 | 0:40 | 1 s | termina a mitad de frase: «…utilizando actualmente y cómo te estás yendo con» | cobertura por verificar |
| 2nD96EKYkCI | Analizado (transcripción) | 1:06 | 1:05 | 1 s | punto final sin cierre explícito: «…lo pueden comprobar ustedes mismos. Yeah.» | cobertura por verificar |
| ss3yKhsmuqM | Analizado (transcripción) | 5:12 | 5:10 | 2 s | punto final sin cierre explícito: «…que les ayuden a montarlo o a personalizarlo.» (fuente `ss3yKhsmuqM.md`) | cobertura por verificar |
| TRoJnaUJUXo | Analizado (transcripción) | 41:43 | 41:39 | 4 s | punto final sin cierre explícito: «…de Luc. Tremendo, tremenda exposición acerca de la IA.» | cobertura por verificar |
| 6F_54qxKZlM | Analizado (transcripción) | 0:38 | 0:31 | 7 s | punto final sin cierre explícito: «…ndiendo comentarios ni contratando a nadie para comentarios.» | cobertura por verificar |
| i6TvI6M40RU | Analizado (transcripción) | 1:17 | 1:15 | 2 s | punto final sin cierre explícito: «…obtener una clonación gratuita y una hora y media de audio.» | cobertura por verificar |
| jAoDVFwzrRo | Analizado (transcripción) | 0:39 | 0:37 | 2 s | punto final sin cierre explícito: «…botar más ventas.» | cobertura por verificar |
| K5W8n9ZfA58 | Analizado (transcripción) | 0:36 | 0:32 | 4 s | punto final sin cierre explícito: «…oficial, te estás arriesgando con tu negocio.» | cobertura por verificar |
| xMCGMKXM84w | Analizado (transcripción) | 0:24 | 0:22 | 2 s | punto final sin cierre explícito: «…si te ayudo con una prueba gratuita de este programa. Yeah.» | cobertura por verificar |
| Kk_2XplqB6k | Analizado (transcripción) | 0:24 | 0:22 | 2 s | termina a mitad de frase: «…solo comenta la palabra IA y te envío toda la» | cobertura por verificar |
| WYrw2xWOoY0 | Analizado (transcripción) | 0:41 | 0:39 | 2 s | punto final sin cierre explícito: «…alguna de estas herramientas de inteligencia artificial. No.» | cobertura por verificar |
| BOrQPP00mNs | Analizado (transcripción) | 0:56 | 0:48 | 8 s | punto final sin cierre explícito: «…onfianza es uno de los activos más valiosos en este negocio.» | cobertura por verificar |
| 7clMwdZYLpY | Analizado (transcripción) | 1:04 | 1:00 | 4 s | punto final sin cierre explícito: «…onalmente a eso puede atender muchas llamadas en simultáneo.» | cobertura por verificar |
| usgqwuH5cFc | Analizado (transcripción) | 1:06 | 1:03 | 3 s | punto final sin cierre explícito: «…tacular. Los veo ahí 28 de abril a las 6 pm en YouTube Live.» | cobertura por verificar |
| VazubKwtCj8 | Analizado (transcripción) | 0:34 | 0:27 | 7 s | punto final sin cierre explícito: «…as hacer eh a la ligera. debes evaluarlos con mucho cuidado.» | cobertura por verificar |
| 1k5UK3fZdPM | Analizado (transcripción) | 1:16 | 1:10 | 6 s | cierre explícito: «…School entrando a school/lucidbot. Nos vemos adentro.» | cubierto (evidencia local) |
| OEC7_Xgw1fk | Analizado (transcripción) | 0:45 | 0:43 | 2 s | punto final sin cierre explícito: «…al DM una prueba gratuita de 7 días sin tarjeta.» | cobertura por verificar |
| caizwd57Eag | Analizado (transcripción) | 25:49 | 25:44 | 5 s | cierre explícito: «…próximo capítulo. Chao, chao. Chao, chao.» | cubierto (evidencia local) |
| G-A-X4WgnDE | Analizado (transcripción) | 0:33 | 0:26 | 7 s | punto final sin cierre explícito: «…imos 20, 30 estudiantes y nos ganamos el programa educativo.» | cobertura por verificar |
| zoM35bDFv4U | Analizado (transcripción) | 1:14 | 1:07 | 7 s | cierre explícito: «…chool entrando a School {slash} Lucidbot. Nos vemos adentro.» | cubierto (evidencia local) |
| IgPa4SsbFAQ | Analizado (transcripción) | 0:57 | 0:53 | 4 s | punto final sin cierre explícito: «…arla a nivel propio o a nivel pues para para otras empresas.» | cobertura por verificar |
| QzKHJEoPip0 | Analizado (transcripción) | 0:40 | 0:32 | 8 s | punto final sin cierre explícito: «…on una herramienta que lo está haciendo increíble como Lucy.» | cobertura por verificar |
| XhDnB5GquxA | Analizado (transcripción) | 1:04 | 0:56 | 8 s | cierre explícito: «…school/lucidbot. [música] Nos vemos adentro.» | cubierto (evidencia local) |
| TBunRmox270 | Analizado (transcripción) | 0:49 | 0:48 | 1 s | punto final sin cierre explícito: «…comentario y te envío una prueba gratuita.» | cobertura por verificar |
| kzbQg2Uf_oM | Analizado (transcripción) | 1:09 | 1:07 | 2 s | punto final sin cierre explícito: «…de Lucid Sales y empieza a utilizar todo nuestro ecosistema.» | cobertura por verificar |
| GTWFtOWrvgo | Analizado (transcripción) | 51:23 | 51:16 | 7 s | cierre explícito: «…Chao, chao. Chao, adiós.» | cubierto (evidencia local) |
| MJ1WthvNt44 | Analizado (transcripción) | 0:33 | 0:26 | 7 s | punto final sin cierre explícito: «…. Habían pasado 3 meses y yo ya estaba en más de 500 ventas.» | cobertura por verificar |
| 8v0euvWehUI | Analizado (transcripción) | 1:08 | 1:01 | 7 s | cierre explícito: «…tzi than school entrando school/lucidbot. Nos vemos adentro.» | cubierto (evidencia local) |
| MAxhJWCjALM | Analizado (transcripción) | 0:44 | 0:42 | 2 s | punto final sin cierre explícito: «…únete a nuestro school, que es totalmente gratis.» | cobertura por verificar |
| OrSGgt89t7o | Analizado (transcripción) | 1:18 | 1:11 | 7 s | punto final sin cierre explícito: «…tro empleo." Entonces, dije, "Tengo que hacer que funcione."» | cobertura por verificar |
| -gZv_PJVWBg | Analizado (transcripción) | 0:39 | 0:36 | 3 s | punto final sin cierre explícito: «…plataforma para que empieces a implementar IA en tu negocio.» | cobertura por verificar |
| SJU98I6zKys | Analizado (transcripción) | 0:25 | 0:23 | 2 s | punto final sin cierre explícito: «…DM para que te unas a nuestra school gratis y empieces hoy.» | cobertura por verificar |
| 82yhOAu6eNQ | Analizado (transcripción) | 13:42 | 13:40 | 2 s | cierre explícito: «…nuestro ecosistema. Estén bien, chao, chao.» | cubierto (evidencia local) |
| pLRhzY_WRuc | Analizado (transcripción) | 1:10 | 1:01 | 9 s | punto final sin cierre explícito: «…tutorial. Ah.» | cobertura por verificar |
| EMP9L_6Ygs4 | Analizado (transcripción) | 1:04:20 | 1:04:18 | 2 s | punto final sin cierre explícito: «…Ok.» | cobertura por verificar |
| Eyov0r-NJdY | Analizado (transcripción) | 1:00:50 | 1:00:49 | 1 s | cierre explícito: «…sería el día miércoles. Muchas gracias a todos.» | cubierto (evidencia local) |
| uU8OKmZTniY | Analizado (transcripción) | 1:01:50 | 1:01:46 | 4 s | cierre explícito: «…que tengan excelente tarde y nos vemos en el próximo stream.» | cubierto (evidencia local) |
| stHD9yO6cgA | Analizado (transcripción) | 1:04:45 | 1:04:40 | 5 s | cierre explícito: «…iempo y ya nos vemos el viernes. Que tengan excelente tarde.» | cubierto (evidencia local) |
| xzBXKSGKGK4 | Analizado (transcripción) | 1:04:40 | 1:04:38 | 2 s | cierre explícito: «…espero entonces el miércoles. Que tengan excelente tarde.» | cubierto (evidencia local) |
| 2GXEkvGrmfY | Analizado (transcripción) | 1:07:20 | 1:07:14 | 6 s | cierre explícito: «…dejar a continuación y que tengan una excelente tarde. Ciao.» | cubierto (evidencia local) |
| 9MhYFoERYWc | Analizado (transcripción) | 1:06:20 | 1:06:13 | 7 s | cierre explícito: «…ras redes sociales y nos vemos el viernes. Gracias por todo.» | cubierto (evidencia local) |

## 4. Método

Se usaron dos scripts en el scratchpad de la sesión, solo con la biblioteca estándar y ejecutados con `python -I`. `cobertura.py` recorre las filas «Analizado (transcripción)» y «Procesado parcialmente» del inventario, lee el informe local de cada video y aplica el criterio de la sección 2. `armar.py` cuenta y escribe este documento. Núcleo de la clasificación:

```python
punto = re.search(r'[.!?…]["»)]?$', final)          # final = último segmento con habla
if not punto and (final.endswith('-') or ultima_palabra in FUNCIONALES):
    clase = 'cortado' if dif > 5 else 'por verificar'
elif CIERRE.search(final):                           # solo despedidas explícitas
    clase = 'cubierto'
else:
    clase = 'por verificar'                          # incluye «termina en punto» sin cierre
```

Primera versión (anterior a la evaluación): aceptaba el punto final y los resúmenes de tutorial como cierre, y marcaba «cortado» sin mirar la diferencia. Daba 127 / 7 / 90 y fue rechazada; este documento la sustituye.

## 5. Limitaciones

- Esto describe solo el **final** del subtítulo. No detecta huecos intermedios, que son el motivo de varios «Procesado parcialmente» (ver sus fichas), y no verifica el audio ni la imagen.
- «Cubierto» significa que el subtítulo llega a un cierre plausible. No significa que la ficha lo leyera entero. Por ejemplo, PuAodKZy2Vk: el crudo `PuAodKZy2Vk.md` termina en «Que tengan excelente tarde.» (60:39) y luego `[música]` hasta 62:05. Su estado parcial del inventario se refiere a la lectura, hasta 60:47.
- **Un punto final no prueba que la frase termine**: la transcripción automática puntúa por su cuenta. Por eso los 80 finales con punto y sin despedida, y los 112 sin puntuación, quedan «por verificar». Muchos probablemente están completos (por ejemplo, los tutoriales cortos que terminan con un resumen o con «…finaliza haciendo clic en continuar»), pero la evidencia local no lo demuestra.
- «Cortado» describe la transcripción, no el video. Con una diferencia de 5 s o menos no se distingue entre un subtítulo que falta y un video que acaba a mitad de frase; esos casos van a «por verificar».
- La heurística es léxica y solo mira el último segmento. Una despedida en el penúltimo segmento no cuenta (enudtAyao6I, Yjm29k_AnUg). La terminación «an», frecuente en los subtítulos automáticos, no se trata como corte, aunque alguna ficha la describa como corte (6Y8_3ATBuMs).
- En los subtítulos automáticos con segmentos que se repiten, el texto final sale de la última línea del archivo crudo.
- La nota de la tabla de recuentos del inventario («en todas, el final de la fuente sigue por verificar») no se ha tocado. Actualizarla con este resultado queda a decisión de Henry.
