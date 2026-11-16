# Catálogo de procedimientos de LucidBot (conocimiento público)

| Campo | Valor |
|---|---|
| Fecha | 2026-11-10 · Tarea T-20261110-04 · Cliente: común |
| Plataforma | LucidBot (lucidbot.co, panel `panel.lucidbot.co`). No es Lucidchart, Lucidspark ni Lucide.ai |
| Alcance | Procedimientos de configuración, operación y auditoría de un bot, recopilados **solo de lo ya analizado en este repositorio**. No hubo solicitudes web, ni sesión en el panel, ni llamadas a la API |
| Excluido | Skool, Lucid Academy, Notebook y todo `clientes/`. No se usan datos ni identificadores de cuentas de clientes; IA-03 e IA-10 recogen observaciones anonimizadas hechas en cuentas de clientes que ya estaban en fuentes comunes (sin datos ni identificadores) |
| Fuentes usadas | `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md` (artículos `H-<id>`), `sintesis-plataforma-api-crm.md` (`R1-xx`), `sintesis-flujos-integraciones-ia.md` (`R2-xx`), `capacidades.md`, `videos/sintesis-videos-2026-10-26.md`, `ecosistema/lucidbot.md`, `ecosistema/afirmaciones-a-verificar.md`, `api-panel-2026-10-27.md`, `api-swagger.md`, `comprobaciones/` y las fichas de `videos/fichas/` anteriores al 2026-11-10 (las del 2026-11-10 se ignoran) |
| Advertencia de vigencia | El centro de ayuda no respondió en vivo (fallo TLS desde el 2026-10-23): **todos los artículos son copias de Wayback Machine de 2025 a 2026** y casi todos son de 2024. Los videos son de 2024 y 2025. La interfaz puede haber cambiado (Configuración/Ajustes, Flujos/Flujos de trabajo, «Respuesta predeterminada»/«Flujo de respaldo») |

## Leyenda de estados

- **Documentado**: lo describe un artículo del centro de ayuda (`H-`, `R1-`, `R2-`) o la especificación Swagger. «Leído» significa que se leyó el texto; las capturas de los artículos no se vieron, así que los pasos que dependen de ellas quedan como pendientes visuales.
- **Observado en video**: lo dice un video del canal oficial y **no hay artículo que lo respalde**. Se indica «solo audio» cuando la ficha se hizo con la transcripción automática de YouTube sin ver imágenes. Se indica «con fotogramas» únicamente cuando la ficha registra una «Revisión visual (2026-11-08)»: son fotogramas sueltos de unos pocos instantes (se citan), no un visionado completo.
- **Probado en una cuenta**: solo si una fuente del repositorio registra la prueba. Hoy solo existe `GET /accounts/me` (`comprobaciones/2026-10-25-identificar-cuenta.md`). **Estudiar un tutorial no demuestra funcionamiento**; ningún otro procedimiento de este catálogo está probado.

Cada procedimiento lleva un único estado: el más alto disponible. Si además hay un video que lo corrobora, se anota en «Fuentes».

## Cómo se citan las fuentes

- Artículos: `H-<id>` (cobertura), `R1-xx`, `R2-xx` (síntesis). Ejemplo: `H-9816613`.
- Fichas de video: `F:<id>` es `videos/fichas/<fecha>-<id>.md` seguido del tramo `[mm:ss]` o, si es un fotograma, `fotograma mm:ss`. Fechas de las fichas usadas:
  - 2026-10-24: `PuAodKZy2Vk`
  - 2026-10-25: `9MhYFoERYWc`, `I5yEgCuYJiU`, `Eyov0r-NJdY`, `2GXEkvGrmfY`, `EMP9L_6Ygs4`, `stHD9yO6cgA`, `uU8OKmZTniY`, `xcUd6HAyz28`, `LGwaZCXByN0`, `druHoS6jJaY`, `bWDa9oYqL3Y`, `CojTW62UBsQ`, `Vig-FN7SDVc`, `TNzomMSxARY`, `xzBXKSGKGK4`
  - 2026-10-26: `F6D42Ymd4iw`, `lQ1xXalWtHw`, `kYPePE6V6HE`, `Gkzvibg0ysE`, `3si5I4M17BY`, `uiQ9RCdRKeM`, `E2xUiR8njzQ`
  - 2026-10-27: `4seGJ_-JmoA`, `65GHsZ-5Vlo`, `570f_L_RekU`, `hASg7Ps_Xjw`, `zrR0kUDkmro`, `-lFwRCoODRU` (archivo `2026-10-27--lFwRCoODRU.md`), `o60GGDWhQH8`, `gy8sWbq5N4E`, `7Ht9qVmOOmM`, `CV2LBACl60I`, `7vSrtVb0x5A`, `KMytcFEVA50`, `HjkgIgktscQ`, `oiFbF3N98Nw`, `MlVeEWL7L6U`, `HXnsU-s3Bgs`, `rokW3Vds9Xc`
  - 2026-10-28: `gR2h2eciMQU`, `RYHd5_mD89M`, `5admn2a_-UU`, `rfykFPvtCMw`, `xbqQiT3coI4`, `z7myI12aOg8`
  - 2026-10-30: `pLRhzY_WRuc`
  - 2026-11-08: `iZdd6K_kjSA`, `tuCGJVZYz_g`, `5tOVSeR2cXw`, `fhrcXXl7FTo`, `m9QFMis9tFs`, `5STAOen_Bp8`
- Las marcas de tiempo de los directos (cursos de finales de octubre de 2025, `9MhYFoERYWc`, `2GXEkvGrmfY`, `Eyov0r-NJdY`, `stHD9yO6cgA`, `xzBXKSGKGK4`) y de `I5yEgCuYJiU` son aproximadas (bloques de unos 2 minutos).
- Los nombres de menús salen del audio salvo cuando se indica fotograma. Los subtítulos automáticos deforman términos («prom» = prompt, «Jason» = JSON, «Cloud» = Claude).

## Índice por área

| Área | Código | Procedimientos |
|---|---|---|
| 1. Canales y conexión | CAN | CAN-01 a CAN-11 |
| 2. Flujos y pasos | FLU | FLU-01 a FLU-10 |
| 3. IA, agentes y funciones | IA | IA-01 a IA-11 |
| 4. Desencadenadores y acciones | DES | DES-01 a DES-04 |
| 5. Bandeja, equipos, asignación y humano | HUM | HUM-01 a HUM-10 |
| 6. Horario y respaldo | HOR | HOR-01 a HOR-05 |
| 7. Campos, etiquetas, CRM y pipelines | CAM | CAM-01 a CAM-05 |
| 8. Plantillas, masivos y ventana de 24 h | WA | WA-01 a WA-09 |
| 9. Integraciones | INT | INT-01 a INT-06 |
| 10. API | API | API-01 a API-06 |
| 11. Reportes y trazabilidad | REP | REP-01 a REP-07 |
| 12. Pruebas del bot | PRU | PRU-01 a PRU-07 |

---

# 1. Canales y conexión

### CAN-01 · Vincular un número de WhatsApp manualmente con una app de Meta
- **Objetivo**: conectar el canal de WhatsApp (API oficial) creando la app en Meta.
- **Requisitos**: cuenta de desarrollador de Meta y portafolio comercial; número que no esté ya en otra cuenta de WhatsApp; método de pago en Meta (sin él no hay conversaciones).
- **Pasos** (artículo en dos partes, 71 pasos; resumen):
  1. Crear la cuenta de desarrollador y una app de tipo «Negocios».
  2. Añadir el producto WhatsApp.
  3. Configurar el webhook con la dirección que indica el artículo.
  4. Suscribirse a los campos del webhook (el artículo dice que algunos pueden dar error sin importar).
  5. Registrar el número: nombre para mostrar, categoría, zona horaria y verificación por SMS.
  6. Agregar un método de pago en Meta.
  7. En LucidBot: Ajustes > Canales > WhatsApp > Conectar.
- **Límites**: si se elimina la cuenta de WhatsApp previa se pierden sus contactos. El artículo fija un token de verificación del webhook de valor trivial (no se reproduce aquí).
- **Errores frecuentes**: número ya vinculado a otra cuenta; no tener método de pago.
- **Fuentes**: `H-9528981`, `H-9529015` (`cobertura-2026-10-27.md` §3.3).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: el artículo figura como «Leída (pasos visuales pendientes)»; no se vieron las capturas.

### CAN-02 · Conectar WhatsApp con el usuario del sistema de Meta
- **Objetivo**: conectar el canal con un token de usuario del sistema en lugar de la app manual.
- **Requisitos**: usuario del sistema de Meta con permisos `whatsapp_business_messaging` y `whatsapp_business_management`; ID de la cuenta de WhatsApp Business (WABA).
- **Pasos**: el artículo solo resume que se usan el token con esos dos permisos y el ID de WABA; no hay más pasos en el repositorio.
- **Límites**: sin detalle del formulario en LucidBot.
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `H-14061235` (`cobertura-2026-10-25.md` §2.3).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se registra revisión visual.

### CAN-03 · Conectar un número nuevo desde Ajustes (asistente guiado)
- **Objetivo**: registrar un número nuevo para la API desde el panel.
- **Requisitos**: portafolio comercial de Meta (se puede crear desde ese mismo asistente); número sin WhatsApp activo.
- **Pasos**:
  1. Ajustes (abajo a la izquierda) > Canales > WhatsApp > Conectar.
  2. Continuar sin marcar las dos opciones que el audio descarta para un número nuevo (reconectar uno ya en otro bot de LucidBot; o conectar una API de otro proveedor).
  3. Continuar, Empezar, elegir el portafolio.
  4. Nombre para mostrar: debe ser igual o similar al del portafolio, o Meta no lo aprueba. Elegir categoría.
  5. Indicativo y número; verificación por texto o llamada; introducir el código y finalizar.
  6. Probar con el enlace o QR y comprobar en la bandeja que entra y sale un mensaje.
  7. Foto de perfil: Ajustes > Canales > WhatsApp > Gestionar > perfil.
- **Límites**: para plantillas masivas hace falta método de pago (ver CAN-05).
- **Errores frecuentes**: nombre que no coincide con el portafolio.
- **Fuentes**: `F:o60GGDWhQH8` [00:00-03:55].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: cuáles son las dos opciones señaladas con «esta opción de acá», si el asistente es una ventana de Meta, y dónde queda la foto de perfil.

### CAN-04 · Conectar la app WhatsApp Business existente (mismo número en app y API)
- **Objetivo**: usar el número de la app WhatsApp Business también por API.
- **Requisitos**: última versión de WhatsApp en el teléfono y el teléfono a mano.
- **Pasos**:
  1. Reportes o Ajustes > Canales > WhatsApp > Conectar; no marcar las casillas, solo continuar.
  2. Elegir el portafolio comercial; seleccionar la primera opción (conectar cuenta existente).
  3. Código de país y número; si el número está ligado a la fanpage no llega código.
  4. Zona horaria; escanear el código desde el celular.
  5. Decidir si se comparten los chats; finalizar.
  6. Probar el envío y comprobar en la bandeja.
- **Límites**: sin detalle de las consecuencias de compartir chats (el audio no lo explica).
- **Errores frecuentes**: marcar las casillas del primer paso (el audio lo desaconseja).
- **Fuentes**: `F:gy8sWbq5N4E` [00:00-04:49].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: cuáles son las casillas y la primera opción exacta.

### CAN-05 · Agregar el método de pago de WhatsApp en Meta
- **Objetivo**: habilitar el cobro de plantillas por Meta.
- **Requisitos**: acceso al administrador comercial de Meta.
- **Pasos**:
  1. Ajustes > Canales > WhatsApp > Gestionar > Métodos de pago (lleva al administrador comercial).
  2. Agregar método de pago y elegir moneda; el ponente usa dólar estadounidense.
  3. En los tres puntos de la tarjeta, «establecer como predeterminada».
- **Límites**: es un cobro distinto al de la cuenta publicitaria de Meta, aunque pueda ser la misma tarjeta. Según el audio, la categoría de servicio es gratuita y las otras tres se cobran. En Colombia solo aparece dólar.
- **Errores frecuentes**: sin método de pago no se envían plantillas masivas ni hay conversaciones (`H-9528981`).
- **Fuentes**: `F:7Ht9qVmOOmM` [00:00-02:14]; `F:o60GGDWhQH8` [03:10-03:55]; `H-9528981`.
- **Estado**: Documentado. Los pasos y las cifras del cobro solo los respalda el audio de los videos citados; el requisito de método de pago lo documenta `H-9528981`.
- **Pasos visuales pendientes**: ubicación exacta de «Métodos de pago» y monedas del formulario.

### CAN-06 · Prevenir o resolver una cuenta de WhatsApp inhabilitada
- **Objetivo**: evitar que Meta restrinja el número al integrarlo, o pedir revisión.
- **Requisitos**: acceso al administrador comercial del portafolio.
- **Pasos** (prevención):
  1. Completar nombre, teléfono, correo y sitio web en la información del portafolio; el nombre del portafolio debe coincidir con el del negocio.
  2. Si no hay sitio web, usar la fanpage o el Instagram del negocio completos con el mismo nombre.
  3. Activar la autenticación en dos pasos de Facebook y tener correo verificado.
  4. Mantener fanpage, Instagram y WhatsApp en el mismo portafolio.
- **Pasos** (si ya está inhabilitada):
  1. Administrador comercial > configuración > inicio de ayuda para empresas > resumen del portafolio > cuentas de WhatsApp > cuenta inhabilitada, para ver la razón.
  2. «Actualiza tu perfil» y corregir datos.
  3. «Solicitar revisión».
- **Pasos** (desactivar verificación en dos pasos del número para reintegrarlo): administrador de WhatsApp > verificación en dos pasos > desactivar; hace falta correo verificado y seguir el enlace del correo.
- **Límites**: el negocio no tiene que estar verificado para usar la API, según el audio. Si el negocio está verificado no se pueden editar los datos del portafolio.
- **Errores frecuentes**: eliminar la cuenta de WhatsApp o el número (no se recupera, según el audio). El aviso de Meta habla de unas 24 horas de revisión; el ponente dice que en la práctica son una o dos horas.
- **Fuentes**: `F:CV2LBACl60I` [00:00-04:28]; `F:7vSrtVb0x5A` [00:01-03:45]; `F:KMytcFEVA50` [00:00-01:55]. Una guía equivalente figura en el índice de `H-10908252` (sin leer).
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: rutas del administrador comercial; son pantallas de Meta, pueden haber cambiado.

### CAN-07 · Conectar Facebook Messenger
- **Objetivo**: conectar la página de Facebook al bot.
- **Requisitos**: permisos sobre la fanpage en el portafolio comercial; iniciar sesión con la cuenta que la administra.
- **Pasos**:
  1. Ajustes > Canales > Facebook Messenger > Conectar (también al crear el bot nuevo).
  2. Seleccionar el perfil y la página.
  3. Verificar con el «Enlace al Bot» (QR) o enviando un mensaje de prueba y mirando la bandeja.
- **Límites**: el centro de ayuda trata Messenger con reglas de 2024 (OTN, notificación recurrente) cuya vigencia es dudosa (ver «Contradicciones»).
- **Errores frecuentes**: sin evidencia local más allá de falta de permisos.
- **Fuentes**: `H-9508851` (`cobertura-2026-10-27.md` §3.3); `F:HjkgIgktscQ` [00:01-01:12].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: artículo «Leída (pasos visuales pendientes)».

### CAN-08 · Conectar Instagram y automatizar historias y menciones
- **Objetivo**: conectar Instagram y responder a respuestas y menciones de historias.
- **Requisitos**: cuenta profesional de Instagram ligada a una página de Facebook.
- **Pasos**:
  1. Conectar Instagram (cuenta profesional ligada a la página).
  2. Para menciones de historia: Flujos de trabajo > añadir flujo > paso inicial con canal Instagram > texto > publicar.
  3. Ajustes > Canales > Instagram > asignar el flujo > guardar.
- **Límites**: sin hilos de grupo; la automatización de comentarios no funciona en anuncios de Instagram (`H-8895779`).
- **Errores frecuentes**: sin evidencia local.
- **Fuentes**: `H-8895779`, `H-9508974`, `H-9530047`, `H-8900482`; `F:uiQ9RCdRKeM` [00:00-01:12].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se vieron capturas de los artículos.

### CAN-09 · Crear un webchat, probarlo e instalarlo en una web
- **Objetivo**: tener un canal web (también el medio de prueba más simple, ver PRU-01).
- **Requisitos**: ninguno externo.
- **Pasos**:
  1. Ajustes > Canales > Chatbot Web (Webchats) > Añadir; la lista tiene una columna «Activo» (`F:druHoS6jJaY` fotograma 06:28).
  2. Probar con el Simulador de Bot (ver PRU-04).
  3. Para instalarlo: Gestionar > obtener código de integración > pegarlo en el HTML justo antes del cierre de `body` > publicar la web > comprobar que se ve y responde.
- **Límites**: el Simulador no funciona con todos los sitios (`H-8893234`).
- **Errores frecuentes**: dejar el webchat inactivo.
- **Fuentes**: `H-9508895`, `H-9736501`, `H-8893234`; `F:oiFbF3N98Nw` [00:08-00:47].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se vieron capturas de los artículos; el fotograma solo muestra la lista de webchats.

### CAN-10 · Conectar el canal de correo (Gmail)
- **Objetivo**: usar el paso «Enviar correo» y el canal de email.
- **Requisitos**: cuenta de Gmail con contraseña de aplicación (verificación en dos pasos de Google).
- **Pasos**:
  1. Ajustes > Canales > Email.
  2. Introducir el correo y la contraseña de aplicación.
  3. En un flujo, usar el paso «Enviar correo»: asunto, remitente y cuerpo; el destinatario por defecto es el correo del contacto y puede cambiarse.
- **Límites**: sin lista de errores ni cuota en las fuentes.
- **Errores frecuentes**: SMTP y SendGrid (autenticación y destinatario sin correo) figuran en el catálogo de errores (`R1-13`).
- **Fuentes**: `R2-54` (artículo 9540866); `F:2GXEkvGrmfY` [02:12-04:12]; `R1-13`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: la pantalla Ajustes > Canales > Email no se vio (ficha `2GXEkvGrmfY`, «sigue sin verse»).

### CAN-11 · Automatizar comentarios de Facebook e Instagram
- **Objetivo**: responder en público y por privado y ocultar comentarios con palabras prohibidas.
- **Requisitos**: Facebook o Instagram conectados; un flujo para la respuesta privada (y uno para la pública si es con IA).
- **Pasos**:
  1. Herramientas > Comentarios de Facebook o de Instagram > Añadir; poner nombre.
  2. Elegir dónde actúa (todas las publicaciones o una concreta) y a qué comentarios responde («todos», «iguales a», «que contienen»).
  3. Respuesta privada: elegir el flujo; respuesta pública: escribir varias variantes (cinco, para evitar bloqueos de Facebook).
  4. Opciones: excluir palabras, ocultar por lista de palabras, responder solo una vez por usuario, «Me gusta», demora de respuesta.
  5. Activar la automatización (sin eso no responde).
  6. Con IA: acción OpenAI (responder y remitir al inbox) + condición «tiene algún valor» + texto con la respuesta.
- **Límites**: no funciona en anuncios de Instagram. Respuestas públicas con IA sin revisión humana son un punto de auditoría.
- **Errores frecuentes**: automatización creada pero inactiva; flujo asignado sin publicar.
- **Fuentes**: `H-8900454`, `H-8896331`, `H-9524102`, `H-9508991`, `H-9529874`, `H-9524673`; `F:tuCGJVZYz_g` [00:00-02:51]; `F:3si5I4M17BY` [00:00-01:03].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos; los videos son solo audio.

---

# 2. Flujos y pasos

### FLU-01 · Crear un flujo, fijar el paso inicial y publicar
- **Objetivo**: construir un flujo que se ejecute en producción.
- **Requisitos**: ninguno.
- **Pasos**:
  1. Flujos de trabajo > añadir flujo; nombrarlo.
  2. El flujo arranca en el «Paso Inicial»; los pasos sin conexión nunca se ejecutan.
  3. Doble clic en el mapa para añadir tipos de paso (mensaje, acciones, condición, esperar, dividir tráfico, otro flujo…).
  4. Un indicador amarillo junto al nombre marca un borrador; los cambios no se aplican hasta pulsar «Publicar».
- **Límites**: según un ponente, si se quiere empezar con una acción hay que elegir el elemento «acciones» y no un mensaje.
- **Errores frecuentes**: cambios «que no funcionan» porque no se publicaron; acciones sueltas sin conexión.
- **Fuentes**: `F:I5yEgCuYJiU` [00:05-02:06] y [12:08-14:09], fotogramas 0:40 (icono amarillo y columnas «Estado», «Bandeja de Entrada», «Modificado») y 1:30; `F:9MhYFoERYWc` [13:44-15:46]; `R2-07` (casi solo imágenes), `R2-21`.
- **Estado**: Observado en video (con fotogramas).
- **Pasos visuales pendientes**: el botón «play» del paso inicial no se vio en el fotograma 14:30 de `9MhYFoERYWc`.

### FLU-02 · Restaurar una versión anterior de un flujo
- **Objetivo**: revertir un flujo publicado.
- **Requisitos**: acceso al editor del flujo.
- **Pasos**: abrir «Versiones del Flujo» (menú superior derecho); elegir la versión por fecha y hora; «Restaurar»; «Publicar».
- **Límites**: sin autor, comparación ni exportación (`capacidades.md` fila 7). No se sabe cuántas versiones se conservan ni si restaurar crea una versión nueva.
- **Errores frecuentes**: instalar una plantilla sobre un flujo existente puede sobrescribirlo; en ese caso se busca la última versión y se restaura (`F:I5yEgCuYJiU` [00:05-02:06]).
- **Fuentes**: `R2-17` (artículo 9524805); fotograma 1:30 de `F:I5yEgCuYJiU` (diálogo con fecha y hora y botón «Restaurar»).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ninguno propio; sigue sin comprobar en cuenta (`sintesis-flujos-integraciones-ia.md` §5).

### FLU-03 · Contenido de un mensaje: texto, botones y medios
- **Objetivo**: componer mensajes de un paso.
- **Requisitos**: canal conectado para ver las funciones propias (WhatsApp, Messenger).
- **Pasos**:
  1. «Añadir contenido» > Texto: emojis, campos personalizados `{{campo}}` y hasta 3 botones.
  2. Un botón puede enviar otro mensaje, abrir un enlace, llamar, realizar una acción, iniciar otro flujo, otro paso o un paso externo (fotograma 08:50 de `F:9MhYFoERYWc`).
  3. Imagen, video, audio y archivo: subida o URL; recomendado vertical y comprimido; las URL deben terminar en `.mp4`, `.png` o `.jpg`.
  4. «Escribiendo»: elegir los segundos de pausa que simula escritura.
  5. Ubicación (WhatsApp): nombre, dirección, latitud y longitud.
- **Límites**: tamaño máximo sin resolver entre fuentes (ver «Contradicciones»). Tarjetas y carrusel funcionan en Facebook e Instagram; en WhatsApp equivalen a imagen con texto. Un WebP no sirve con las apps de Meta (según el audio).
- **Errores frecuentes**: imagen que llega después del texto en WhatsApp (poner espera de unos 2 s tras imagen, 5-8 s tras video, según ponentes); «Escribiendo» que a veces no se muestra (según un ponente).
- **Fuentes**: `R2-16`, `H-9524820`, `H-9528238`, `H-9528271`, `H-9528253`, `H-9528255`, `H-9554734`, `H-8899505`; `F:I5yEgCuYJiU` [02:06-14:09]; `F:9MhYFoERYWc` [05:43-07:43]; `F:bWDa9oYqL3Y` [10:33-12:04].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos; `H-9528255` y `H-9524969` son listas de 5 y 6 pasos con capturas sin ver.

### FLU-04 · «Obtener información del usuario» (preguntar y guardar un dato)
- **Objetivo**: capturar un dato en un campo personalizado.
- **Requisitos**: campo personalizado de destino (se puede crear desde el paso).
- **Pasos**: añadir contenido > Obtener información de usuario; escribir la pregunta; elegir el tipo de respuesta; elegir el campo; configurar el mensaje de respuesta no válida y, si se desea, el botón «saltar».
- **Límites**: tipos vistos: Número, Texto, Dirección Email, Número de Teléfono, Imagen, Archivo, Enlace, Ubicación, Fecha, Fecha y Hora, Opciones Múltiples y QR Code Reader (Viber) (fotograma 8:50 de `F:I5yEgCuYJiU`). Con tipo número extrae la cifra de un texto mezclado. El flujo solo continúa cuando se guardó el dato.
- **Errores frecuentes**: dejar un «obtener información» esperando para siempre (usar «cancelar entrada de usuario pendiente», según `F:9MhYFoERYWc` [46:08-48:09]).
- **Fuentes**: `R2-30`, `R2-06` (opciones dinámicas desde API o Google Sheets); `F:9MhYFoERYWc` [11:44-13:44].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de `R2-30`.

### FLU-05 · Condición (ramificar el flujo)
- **Objetivo**: enviar al contacto por una u otra rama según datos.
- **Requisitos**: ninguno.
- **Pasos**: doble clic > Condición; elegir criterio; operador y valor; modo «todas» o «cualquiera»; «comprobar nueva condición» para otra rama; usar la salida «el usuario no cumple ninguna de estas condiciones» como rama por defecto.
- **Límites**: más de 50 criterios. Ejemplos vistos en pantalla: Idioma, Continente, Suscrito al bot, Origen, **Conversación transferida a humano**, **Interactuado en las últimas 24h**, Contacto existente, Zona horaria, Tiene oportunidad, Etiquetas, Tipo del último mensaje. Los primeros nueve y «Tiene oportunidad» se ven en el fotograma 25:03 de `F:stHD9yO6cgA`; «Etiquetas» en los fotogramas 49:20 de `F:I5yEgCuYJiU` y 11:03 de `F:bWDa9oYqL3Y`; «Tipo de último mensaje» en 11:44 de `F:TNzomMSxARY` y 06:22 de `F:Eyov0r-NJdY`; la lista vista no es completa. Las condiciones se evalúan de arriba abajo y gana la primera que se cumple (`F:I5yEgCuYJiU` [42:22-48:22]).
- **Errores frecuentes**: una condición de entrada que no es el paso inicial no hace nada; el campo muestra «and» pero según un ponente actúa como «o» (no comprobado).
- **Fuentes**: `R2-21`; fotograma 49:20 de `F:I5yEgCuYJiU`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: la condición con «y/o» de etiquetas sigue sin verse (`F:2GXEkvGrmfY`).

### FLU-06 · Esperar
- **Objetivo**: retrasar el siguiente paso.
- **Requisitos**: ninguno.
- **Pasos**: doble clic > Esperar; elegir duración (segundos, minutos, horas o días) o fecha y hora; opcionalmente continuar solo en ciertos horarios (ver HOR-01).
- **Límites**: marca «Pro» en el editor, sin confirmar si depende del plan.
- **Errores frecuentes**: esperas largas sin considerar la ventana de 24 h (WA-01). `R2-11` (duplicado antiguo) devuelve 404.
- **Fuentes**: `R2-20` (artículo 9524910); `F:E2xUiR8njzQ` [00:45-01:09].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se registra revisión visual.

### FLU-07 · Dividir tráfico (A/B o reparto)
- **Objetivo**: repartir contactos entre ramas por porcentaje.
- **Requisitos**: ninguno.
- **Pasos**: doble clic > Dividir Tráfico; el reparto por defecto es 50/50; «+Nueva Variación» agrega ramas; los porcentajes deben sumar 100 %. Usos citados: probar mensajes iniciales, comparar dos modelos de IA con una etiqueta para que el cliente se quede en su rama.
- **Límites**: sin confirmar si es lo mismo que «mensajes aleatorios» (`H-8903164`).
- **Errores frecuentes**: reparto que no suma 100 %; no registrar la rama con etiqueta.
- **Fuentes**: `R2-19`, `H-8903164`; `F:2GXEkvGrmfY` [04:12-10:15].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: la configuración del bloque no se vio.

### FLU-08 · Duplicar, ordenar y copiar flujos
- **Objetivo**: crear copias de seguridad o ramas de prueba y reorganizar.
- **Requisitos**: ninguno.
- **Pasos**: menú del flujo (Renombrar, Duplicar, Copiar en otra cuenta, Vista Previa, Obtener Enlace, Ver Analíticas, Mover a Carpeta, Eliminar; fotograma 08:03 de `F:bWDa9oYqL3Y`). «Duplicar» crea una copia con el mismo nombre; conviene renombrarla. Carpetas para organizar.
- **Límites**: «Copiar en otra cuenta» no figura en el texto de ayuda leído; `H-8899594` trata copiar a otra página de la misma cuenta.
- **Errores frecuentes**: dejar copias activas junto al original.
- **Fuentes**: `R2-13`, `R2-12`, `H-8899594`; `F:bWDa9oYqL3Y` fotograma 08:03.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ninguno propio.

### FLU-09 · Instalar una plantilla de flujos de la tienda y compartir plantillas
- **Objetivo**: instalar un asistente prediseñado o empaquetar flujos para otra cuenta.
- **Requisitos**: bot de destino; no sobrescribir un flujo operativo.
- **Pasos** (instalar, según el video de la plantilla estándar V3):
  1. Abrir el enlace de la tienda de plantillas y pulsar «install».
  2. Buscar y escribir el nombre del bot de destino; instalar.
  3. Comprobar que aparece la carpeta «asistente estándar».
  4. Antes de continuar, revisar el flujo de respaldo (HOR-04).
- **Pasos** (compartir): en la sección de plantillas, «Añadir Plantilla»; se empaquetan flujos, configuraciones, campos, frases de entrenamiento y URL de referencia, disparadores y acciones, y productos; distribución por enlace o mercado.
- **Límites**: el audio no dice qué contiene la plantilla ni si sobrescribe. Un ponente recomienda instalar solo la actualización, no la plantilla completa, para no perder plantillas de WhatsApp de estado de pedido.
- **Errores frecuentes**: una plantilla instalada reescribe el flujo (restaurar versión, FLU-02); error de condiciones de inactividad tras actualizar la plantilla B3.
- **Fuentes**: `R2-63` (artículo 8901370); `F:5admn2a_-UU` [00:00-00:54]; `F:I5yEgCuYJiU` [00:05-02:06]; `F:2GXEkvGrmfY` [32:21]; `F:RYHd5_mD89M` [00:00-00:27].
- **Estado**: Documentado. La instalación paso a paso solo la respalda el audio de los videos citados.
- **Pasos visuales pendientes**: página de la plantilla, botón «install» y lista de bots de destino.

### FLU-10 · Cálculos y formato de fecha en campos
- **Objetivo**: operar con campos numéricos y de fecha.
- **Requisitos**: campos del tipo adecuado.
- **Pasos**: acción «Establecer campo personalizado» con fórmula en «Valor» usando campos numéricos entre llaves (ejemplo (a-b)*(a+b)); acción «Formato de Fecha/Fecha y Hora» con patrón tipo PHP y zona horaria de la página o del usuario, resultado en otro campo. El video añade «incrementar por uno» en un campo numérico (contador).
- **Límites**: la lista de funciones admitidas no se anota; `H-9528184` no cubre «incrementar».
- **Errores frecuentes**: eliminar y recrear un campo cambia su código interno y rompe las condiciones que lo usaban (`F:4seGJ_-JmoA` [10:46-19:27]).
- **Fuentes**: `H-8902967`, `H-8903089`, `H-9541465`, `H-9528184`; `F:4seGJ_-JmoA` [06:12-08:29].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: dónde se configura «incrementar» (solo audio).

---

# 3. IA, agentes y funciones

### IA-01 · Conectar un proveedor de IA y verificar el saldo
- **Objetivo**: habilitar OpenAI, Gemini o Claude en la cuenta.
- **Requisitos**: clave de API del proveedor con saldo.
- **Pasos**:
  1. Crear la clave en el proveedor (OpenAI: plataforma, claves de API, nueva clave secreta; se muestra una sola vez; Gemini: AI Studio; Claude: console.anthropic.com).
  2. Añadir fondos y, si se desea, recarga automática en el proveedor.
  3. En LucidBot: Ajustes > Integraciones > OpenAI > Conectar; pegar la clave.
  4. Elegir el modelo.
- **Límites**: usa la cuenta y el saldo del cliente; sin saldo el bot no responde. Los modelos nombrados en 2024 están desactualizados; xAI y DeepSeek se nombran sin artículo de ayuda. Algunos modelos recientes exigen cuenta verificada del proveedor (dicho por un ponente).
- **Errores frecuentes**: error de cuota o límite de tasa de OpenAI (`R1-13`); no guardar la clave.
- **Fuentes**: `R2-57`, `R2-52`, `R2-53`, `R1-13`; `F:Gkzvibg0ysE` [00:00-06:11]; `F:65GHsZ-5Vlo` [00:00-06:12]; `F:xcUd6HAyz28` [01:35-03:05]. La clave de ejemplo mostrada en el artículo de Gemini (`R2-52`) puede ser real y no se reproduce.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: la pestaña Integraciones no se vio (`F:9MhYFoERYWc` fotograma 04:30 no la mostró).

### IA-02 · Respuesta automática con IA frente a flujos (interruptor y prioridad)
- **Objetivo**: decidir si la IA global responde a todo o solo los flujos.
- **Requisitos**: integración de IA conectada.
- **Pasos**:
  1. Ajustes > Integraciones > OpenAI: dejar el interruptor de respuesta automática **encendido** solo si todo el comportamiento va en el prompt global.
  2. Si el bot trabaja con flujos o asistentes dentro de flujos, **apagarlo**.
  3. Comprobarlo antes de probar un flujo.
- **Límites**: según `R2-57`, las respuestas automáticas y Dialogflow tienen prioridad sobre OpenAI. Según `F:druHoS6jJaY` [08:21-11:32], el prompt de OpenAI activo tiene prioridad sobre el flujo por defecto.
- **Errores frecuentes**: el prompt global responde en lugar del flujo (`H-9816548` pide desactivar «respuestas automatizadas»; sin confirmar que sea el mismo ajuste que el de IA).
- **Fuentes**: `R2-57`, `H-9816548`; `F:65GHsZ-5Vlo` [02:19-03:04]; `F:RYHd5_mD89M` [00:52-01:18]; `F:9MhYFoERYWc` [03:42-05:43].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: nombre exacto del interruptor (el audio no lo nombra).

### IA-03 · Acción de IA en un flujo (generar texto) y salida «Éxito»
- **Objetivo**: responder con un modelo desde un flujo.
- **Requisitos**: IA-01.
- **Pasos**:
  1. En un paso, Añadir contenido > Acciones > OpenAI (o Claude, Gemini, xAI) > «Generar texto» o «Generar texto - Agentes».
  2. Elegir modelo; escribir el prompt; «Mensaje de Usuario» = `{{last_input}}`.
  3. Elegir el campo donde se guarda la respuesta.
  4. Ajustar «Recordar conversación», «Temperatura» y máximo de tokens de salida.
  5. Conectar la salida **«Éxito»** a un «Enviar mensaje» con la variable de la respuesta; la acción no envía nada por sí sola.
  6. Conectar «Fallo» a una rama de aviso (o usar el patrón de la condición «tiene algún valor» y mensaje de fallo).
- **Límites**: valores dichos por ponentes: temperatura 0,3-0,5; tokens 200-250 (500 si se corta). La acción también ofrece analizar imagen, generar o editar imagen, voz a texto, texto a voz y **eliminar historial de mensajes** (fotograma 16:50 de `F:9MhYFoERYWc`). La ficha anota que otra cuenta observada el 2026-11-08 no mostró «Temperatura»; la interfaz cambia o depende del modelo.
- **Errores frecuentes**: conectar desde «continuar» y repetir la respuesta anterior guardada si la IA falla; campo de salida equivocado o vacío.
- **Fuentes**: `R2-57`, `R2-58`, `R2-59`, `R2-60`; `F:9MhYFoERYWc` [15:46-21:49] y fotogramas 16:50, 18:30, 19:20, 20:40; `F:I5yEgCuYJiU` [14:09-20:11], fotograma 16:40; `F:xzBXKSGKGK4` fotograma 10:03-10:44.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: la barra de código de variables no se vio.

### IA-04 · Escribir el prompt (estructura y generador)
- **Objetivo**: dar al asistente su información de negocio, reglas y flujo de conversación.
- **Requisitos**: IA-01.
- **Pasos**:
  1. Reunir antes: empresa, objetivo, catálogo (nombre, precio, descripción), preguntas frecuentes, políticas, métodos de pago, datos a pedir y flujo de conversación.
  2. Usar el «generador de prompts» de Herramientas de ayuda (un GPT de ChatGPT, fuera de LucidBot) que pregunta esos datos.
  3. Completar a mano (nombre del asesor) y pegar el prompt en Ajustes > Integraciones > OpenAI > «Información de la empresa (Prompt)» o en el asistente principal; el «flujo de conversación» va en una sección aparte con turnos Usuario/Asistente.
  4. Probar (PRU-07) y corregir añadiendo preguntas frecuentes.
- **Límites**: contador de caracteres visto 3838/375000 en la pantalla de Integraciones (fotograma 19:13 de `F:xcUd6HAyz28`). Estructura sugerida (capítulo 5): rol, objetivo, personalidad, reglas, datos, flujo, catálogo, políticas y preguntas frecuentes, en Markdown.
- **Errores frecuentes**: el asistente inventa respuestas fuera del prompt; incluir cuentas bancarias (hipótesis de auditoría de la ficha `F:xcUd6HAyz28`, no dicha en el audio); dejar texto propio del generador.
- **Fuentes**: `F:xcUd6HAyz28` [03:05-19:49], fotograma 19:13; `F:stHD9yO6cgA` [39:15-41:16] y fotograma 15:03; `F:fhrcXXl7FTo` [00:00-02:33]; `F:TNzomMSxARY` fotograma 05:34 (solo un fragmento del prompt).
- **Estado**: Observado en video (con fotogramas parciales).
- **Pasos visuales pendientes**: el texto completo del prompt y la pantalla del asistente principal (la ficha de `F:stHD9yO6cgA` anota que la estructura completa no se ha visto).

### IA-05 · Herramientas de IA (disparadores AI) para enviar fotos, catálogo o guardar datos
- **Objetivo**: que el asistente active un flujo según la intención del cliente.
- **Requisitos**: un flujo publicado que haga el envío.
- **Pasos**:
  1. Ajustes > Integraciones > OpenAI ChatGPT > Gestionar > Disparadores de AI > Añadir.
  2. Nombre sin tildes ni signos; descripción de cuándo se activa (máximo 200 caracteres); «¿Qué datos recopilar?» (dato a la izquierda para la IA, campo personalizado a la derecha); flujo que se desencadena; mensaje (opcional, el envío lo hace el flujo).
  3. **Añadir el disparador al asistente** (Herramientas de IA de la acción o del asistente) y publicar.
  4. Probar con una frase que no use la palabra exacta.
- **Límites**: la IA decide por intención (la palabra clave repite siempre lo mismo). Cifras de directo sin verificar: unos 45 disparadores con un modelo y 50-60 con otro (ver «Contradicciones»).
- **Errores frecuentes**: disparador creado pero no añadido al agente; datos guardados en el campo equivocado (ciudad en barrio, solo el primer nombre).
- **Fuentes**: `R2-61`, `R2-57`; `F:kYPePE6V6HE` [00:46-02:12]; `F:2GXEkvGrmfY` [14:15-18:15], [50:39-56:45], fotograma 15:30; `F:xcUd6HAyz28` [19:49-24:20], fotograma 21:43.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: cómo distinguir un asistente de flujo del global y si hay registro de disparos.

### IA-06 · Herramienta por defecto `connect_user_to_human`
- **Objetivo**: decidir si el asistente puede pasar a un humano por sí solo.
- **Requisitos**: acceso al editor de la acción de IA o del asistente.
- **Pasos**: abrir «Herramientas de IA» / «Disparadores de AI» de la acción; localizar `connect_user_to_human`; dejarla o quitarla; si se quita, definir otra vía de escalado (disparador a medida).
- **Límites**: viene por defecto en prompts nuevos (fotogramas 16:40 de `F:I5yEgCuYJiU`, 02:31 de `F:TNzomMSxARY`, 34:38 de `F:PuAodKZy2Vk`). Según los capítulos 1 y 2, pasa a humano sin avisar y el chat «queda congelado»; según `I5yEgCuYJiU` [14:09-20:11], sin ella la IA no podrá pasar a una persona.
- **Errores frecuentes**: chat congelado sin aviso al cliente; en una demo el bot dijo haber enviado el pedido «a un agente humano» sin que se lo pidieran (`F:druHoS6jJaY` fotograma 07:08, interpretación de la ficha).
- **Fuentes**: `F:9MhYFoERYWc` [17:46-19:46]; `F:I5yEgCuYJiU` [14:09-20:11]; `F:PuAodKZy2Vk` fotograma 34:38.
- **Estado**: Observado en video (con fotogramas).
- **Pasos visuales pendientes**: dónde se quita exactamente en el agente (solo se vio la lista).

### IA-07 · Analizar imágenes y responder con voz
- **Objetivo**: que el bot lea imágenes y conteste en audio.
- **Requisitos**: OpenAI (otros modelos no transcriben audio ni analizan imágenes, según ponentes).
- **Pasos** (imagen):
  1. Condición «Tipo de último mensaje es Imagen».
  2. «Establecer campo personalizado» `IMAGEN = {{last_input}}`.
  3. Acción OpenAI «Analizar imagen» con prompt específico.
  4. Guardar el resultado en un campo y pasarlo al asistente principal como si fuera el mensaje del cliente.
  5. Rama «Fallo» o condición «tiene algún valor» con mensaje de aviso.
- **Pasos** (voz): condición «Tipo de último mensaje es Audio»; acción OpenAI «Convertir texto a voz» con `{respuesta}`; guardar en campo; enviar un mensaje de archivo de audio con «insertar URL». Respuestas largas (más de unos 200 caracteres) se envían en texto usando «contar caracteres».
- **Límites**: videos entrantes: responder que no se pueden ver; PDF: que no se pueden leer.
- **Errores frecuentes**: campo vacío o equivocado (se corrigió con «acciones ejecutadas», `F:9MhYFoERYWc` [52:10-58:17]).
- **Fuentes**: `R2-59`, `R2-60`, `R2-58`; `F:9MhYFoERYWc` [50:09-58:17]; `F:2GXEkvGrmfY` fotograma 05:00; `F:TNzomMSxARY` fotograma 11:44; `F:uU8OKmZTniY` [04:23-14:28].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: opciones de voz y reintento por fallo (`F:TNzomMSxARY`).

### IA-08 · Guardar los datos del pedido (confirmación de datos y JSON)
- **Objetivo**: extraer nombre, productos, dirección y total a campos.
- **Requisitos**: disparador de «confirmación de datos» o flujo de guardado con IA.
- **Pasos**:
  1. Opción básica: disparador «confirmación de datos» que se activa cuando el usuario responde afirmativamente a la pregunta exacta; a la izquierda el dato tal como se pide, a la derecha el campo.
  2. Opción robusta: un flujo con IA que lee `chat history details` y devuelve JSON; «obtener datos de JSON» lo reparte en campos sin gastar más IA.
  3. Dar formato al valor (sin comas) antes de usarlo en el CRM.
- **Límites**: el disparador solo ve los ~5 mensajes más recientes.
- **Errores frecuentes**: coma de más que rompe el JSON; el total debe ser el que indicó el agente; prompt que no guarda el monto.
- **Fuentes**: `F:2GXEkvGrmfY` [50:39-60:45]; `F:stHD9yO6cgA` [39:15-41:16]; `F:Eyov0r-NJdY` [20:09-22:09]; `F:druHoS6jJaY` [03:09-08:21].
- **Estado**: Observado en video (con fotogramas parciales: `F:stHD9yO6cgA` 08:03, `F:2GXEkvGrmfY` 15:30).
- **Pasos visuales pendientes**: la pantalla del disparador y «obtener datos de JSON».

### IA-09 · Memoria de la IA: borrar historial tras cambiar el prompt
- **Objetivo**: evitar que la IA conserve comportamientos anteriores.
- **Requisitos**: acceso al flujo del asistente.
- **Pasos**: crear un flujo «borrar memoria» con la acción OpenAI «Eliminar historial de mensajes»; ejecutarlo después de cambios drásticos de prompt. En pruebas, ejecutar primero ese paso y luego eliminar el contacto.
- **Límites**: borra la memoria de la IA, no el chat. Distinto de «Borrar información del usuario», que borra el contacto y su chat. Un ponente estima la memoria en 6-8 h (sin verificar). «Recordar conversación» no se necesita en extractores o resúmenes.
- **Errores frecuentes**: eliminar un contacto no siempre borra toda la memoria (dicho por un ponente).
- **Fuentes**: `F:9MhYFoERYWc` [60:18-62:19]; `F:4seGJ_-JmoA` [12:18-13:05]; `F:2GXEkvGrmfY` [20:18-24:18].
- **Estado**: Observado en video (con fotograma 16:50 de `F:9MhYFoERYWc` que muestra la opción «Eliminar historial de mensajes»).
- **Pasos visuales pendientes**: el flujo «borrar memoria» no se vio.

### IA-10 · Agrupar mensajes y dividir la respuesta (plantilla estándar V3)
- **Objetivo**: reducir costo y sonar más humano.
- **Requisitos**: plantilla V3 instalada (campos del bot) o ajuste general de la cuenta.
- **Pasos**:
  1. Campos del bot de la plantilla: «mensajes por grupo» (verdadero/falso) y «tiempo de recepción» (óptimo de 10 a 20 s según el audio); para desactivarlo cambiar «verdadero» por «falso».
  2. «Multimensaje» y «Dividir texto» para responder en varios párrafos cortos (la plantilla habla de hasta cinco mensajes; la división encarece la IA).
  3. «Solo texto» evita responder con voz.
- **Límites**: `ecosistema/lucidbot.md` registra que la espera y la agrupación existen también como ajuste general de la cuenta (Ajustes > General, «Retraso de respuesta del bot»), observado en el panel de una cuenta de cliente el 2026-10-30; no comprobado con mensajes reales. Las cifras varían entre videos (10, 15, 20 s).
- **Errores frecuentes**: un audio de la plantilla anterior dejaba de responder en audio si el `last input` no se asignaba al campo «preguntas» (`F:4seGJ_-JmoA` [39:16-42:20]); el JSON de párrafos llegaba como mensaje de inactividad.
- **Fuentes**: `F:pLRhzY_WRuc` [00:20-00:58]; `F:5tOVSeR2cXw` [03:50-06:10]; `F:m9QFMis9tFs` [00:01-00:50]; `F:5STAOen_Bp8` [00:00-00:31]; `afirmaciones-a-verificar.md` tema 5.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: dónde está cada ajuste y qué menú de «campos del bot» lo contiene (`F:5tOVSeR2cXw`).

### IA-11 · Respuestas automatizadas por frase
- **Objetivo**: responder con un mensaje o flujo cuando llega una frase.
- **Requisitos**: ninguno.
- **Pasos**: sección «respuestas automatizadas» > Añadir; escribir la frase activadora; en «Añadir respuestas» escribir un mensaje o elegir un flujo; guardar.
- **Límites**: sin confirmar si la coincidencia es exacta, ni la prioridad frente al flujo por defecto o a la IA.
- **Errores frecuentes**: pisar el flujo por defecto o a la IA.
- **Fuentes**: `H-9524095`; `F:CojTW62UBsQ` [00:11-00:57].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ubicación de la sección en el menú.

---

# 4. Desencadenadores y acciones

### DES-01 · Crear y activar una regla en «Disparadores y Acciones»
- **Objetivo**: ejecutar acciones cuando ocurre un evento.
- **Requisitos**: ninguno.
- **Pasos**:
  1. Herramientas > Disparadores y Acciones > Añadir regla (nombre; carpetas).
  2. «+ Disparadores» (evento) y sus parámetros (por ejemplo, elegir la etiqueta).
  3. «+ Acciones» (lo que se hace).
  4. Elegir la frecuencia: «una vez por usuario» o «cualquier número de veces».
  5. **Encender el interruptor** de la columna «Activo».
- **Límites**: el artículo (2024, orientado a Messenger) enumera 23 disparadores: etiqueta, secuencia, campo, comercio (carrito, pedido), correo, chat en vivo, referidos, nuevo suscriptor y baja. Los fotogramas de un video de 2025-03-04 muestran además: activación por fecha y hora, conversación transferida al bot, archivado, seguimiento, y los de Pipelines (oportunidad creada, movida de etapa, valor, estado y prioridad). **No hay evento de «mensaje recibido»**. Acciones vistas: Iniciar Otro Flujo, Iniciar Paso Externo, Añadir o Quitar Etiqueta, Establecer o Limpiar Campo Personalizado, Notificar a Administradores, Transferir conversación a humano, Pipelines (la lista puede seguir).
- **Errores frecuentes**: según los videos las reglas se crean apagadas y no funcionan hasta encenderlas; repetición «cualquier número de veces» con una acción de envío puede generar spam.
- **Fuentes**: `H-8901240`, `H-8895667`; `F:LGwaZCXByN0` [03:07-07:11] y fotogramas 1:50-2:20, 5:30; `F:Eyov0r-NJdY` [22:09-24:18], fotograma 23:03; `F:uU8OKmZTniY` [30:32-40:50].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: lista completa de eventos y acciones; el artículo no lista las acciones.

### DES-02 · Desencadenadores de CRM y de campo cambiado
- **Objetivo**: reaccionar a cambios de etapa o de valor de un campo.
- **Requisitos**: pipeline creado (CAM-03) o un campo personalizado.
- **Pasos**: crear regla; evento «Oportunidad/ticket movido a la etapa» (pipeline y etapa) o «Valor del campo personalizado cambiado»; para el campo elegir la condición (ha cambiado a cualquier valor, exactamente a, contiene, no contiene, comienza con); elegir acción (iniciar flujo, añadir etiqueta, etc.); encender el interruptor. Ejemplos citados: «compra realizada» marca la oportunidad como ganada; «estado del pedido» cambia y arranca un flujo.
- **Límites**: probar mueve la tarjeta dos veces según el ponente.
- **Errores frecuentes**: desencadenador apagado; en una demo no funcionó hasta encenderlo.
- **Fuentes**: `F:LGwaZCXByN0` [00:03-07:11]; `F:Eyov0r-NJdY` [22:09-24:18], fotograma 23:03; `F:EMP9L_6Ygs4` fotograma 40:34.
- **Estado**: Observado en video (con fotogramas).
- **Pasos visuales pendientes**: interruptor de activación no visto en `F:Eyov0r-NJdY`.

### DES-03 · Acciones de flujo más usadas (etiquetas, campos, notificar, suscribir)
- **Objetivo**: ejecutar acciones desde un paso del flujo.
- **Requisitos**: el paso debe estar conectado al paso inicial.
- **Pasos**: Añadir contenido > Acciones; elegir. Lista vista (fotograma 15:00 de `F:I5yEgCuYJiU`): Añadir/Quitar Etiqueta, Notificar a Administradores, Establecer/Limpiar Campo Personalizado, Pipelines, Hojas de Google, Suscribir o Darse de baja de Secuencia, Registro de Eventos Personalizados, Email, SMS, Ecommerce, Messenger, Instagram.
- **Límites**: «Establecer campo» admite fecha de ejecución, valor fijo, reemplazar, anexar al inicio o final, y limpiar. El audio nombra además «solicitud de API externa», webhook, gestor de reservas, cuestionarios y disparadores a Make y Zapier.
- **Errores frecuentes**: poner una etiqueta e iniciar un flujo sin una espera de 1 s (según ponentes); recargar la página para ver etiquetas o campos nuevos.
- **Fuentes**: `R2-31`, `H-9528184`, `H-9524628`; `F:9MhYFoERYWc` [30:02-46:08]; `F:I5yEgCuYJiU` [20:11-42:22].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: acciones de las integraciones y su nombre real.

### DES-04 · Solicitud de API externa y contenido dinámico
- **Objetivo**: integrar el bot con un servicio propio.
- **Requisitos**: API con JSON; para contenido dinámico, ser dueño de la API.
- **Pasos**:
  1. Acciones > Solicitud de API Externa (URL, método, cabecera y cuerpo; detalle en capturas sin leer).
  2. Mapeo de respuesta: ruta JSONPath a campo personalizado (por ejemplo `rates.USD`); claves especiales `http_status_code`, `http_response_body`, `http_download_<ext>`.
  3. Ramificar con una condición sobre `http_status_code`.
  4. Contenido dinámico: el servidor devuelve JSON con mensajes y acciones (etiquetas, campos, enviar flujo por ID, transferir a humano o bot).
- **Límites**: hasta 3 botones por texto o tarjeta, título de botón de 20 caracteres, 11 respuestas rápidas, título y subtítulo de tarjeta de 80, 10 tarjetas por galería. LucidBot envía `X-USER-ID`. No hay timeout, reintentos ni firma documentados. La respuesta puede reescribir teléfono, correo y nombre del contacto.
- **Errores frecuentes**: «External Request - Fail to execute the request» (`R1-13`): revisar cabecera y cuerpo. La URL en botones no se admite en flujos regulares de WhatsApp salvo plantillas.
- **Fuentes**: `R1-04` (artículo 9882328), `R1-13`; `cobertura-2026-10-27.md` §3.11.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: los ejemplos de solicitud y respuesta son imágenes (24 en la página) y no se vieron.

---

# 5. Bandeja, equipos, asignación y paso a humano

### HUM-01 · Transferir la conversación a humano o a bot
- **Objetivo**: pasar la atención entre bot y persona.
- **Requisitos**: ninguno; para el aviso a administradores, ver HUM-06.
- **Pasos**:
  1. En un flujo: paso > Añadir contenido > Acciones > Bandeja de entrada > «Transferir conversación a humano» o «a bot».
  2. Desde la bandeja: el icono de robot del encabezado (con el bot apagado su ayuda dice «Transferir conversación a bot»).
  3. Desde Contactos: selección múltiple y acción masiva.
- **Límites**: transferir a humano apaga el bot. La acción de flujo tiene una casilla «Notificar a Administradores» (fotograma 34:02 de `F:uU8OKmZTniY`). Genera eventos hacia Make y Zapier.
- **Errores frecuentes**: contactos atrapados en atención humana si no hay acción inversa; chats congelados por IA-06.
- **Fuentes**: `H-8900800`, `R2-27`; `F:lQ1xXalWtHw` [00:04-00:32]; `F:PuAodKZy2Vk` fotograma 11:45-11:56; `F:I5yEgCuYJiU` fotograma 43:20.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: nombre exacto de las dos opciones y qué ocurre después (`F:lQ1xXalWtHw`).

### HUM-02 · Activar o desactivar el bot en una conversación
- **Objetivo**: pausar o reanudar el bot por contacto.
- **Requisitos**: acceso a la bandeja.
- **Pasos**: en el chat, usar el indicador/icono de estado; «El bot está activo» (franja lila) indica que está encendido.
- **Límites**: el efecto es por conversación. Una conversación archivada se desarchiva sola si el contacto escribe (`H-8896371`); según un capítulo, archivar deja el bot apagado.
- **Errores frecuentes**: conversaciones con el bot desactivado sin atender.
- **Fuentes**: `R1-19` (artículo 9524503); `F:PuAodKZy2Vk` fotograma 11:45-11:56; `F:EMP9L_6Ygs4` [54:00-60:04] (archivar deja el bot apagado).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: si queda registrado quién lo activó o pausó (sin evidencia).

### HUM-03 · Asignar una conversación a un administrador o equipo
- **Objetivo**: que una persona gestione un caso.
- **Requisitos**: administradores creados (HUM-08).
- **Pasos**: bandeja > asignar; o en un flujo, Acciones > Bandeja de entrada > «Asignar conversación a un administrador» (selector de administrador, salidas Éxito y Fallo). Proteger con la condición «conversación asignada = sin asignar» para no entrar en bucle.
- **Límites**: el artículo `H-8897705` habla de administrador o equipo; los videos solo de administrador y no se vio cómo se crean equipos.
- **Errores frecuentes**: bucle por una condición mal hecha (aviso explícito del ponente).
- **Fuentes**: `R2-26`, `H-8897705`; `F:Eyov0r-NJdY` [04:05-06:05]; `F:9MhYFoERYWc` fotograma 30:50.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: la condición de asignación en pantalla (texto pequeño en fotograma 06:22 de `F:Eyov0r-NJdY`).

### HUM-04 · Asignación automática equitativa
- **Objetivo**: repartir conversaciones entre varios administradores.
- **Requisitos**: dos o más administradores.
- **Pasos**: Acciones > Bandeja de entrada > «Asignación automática de conversación a un administrador»; elegir administradores y la ventana de reparto: Distribución equitativa (todo el tiempo), última hora, últimas 8 horas o un cuarto valor tapado; Éxito/Fallo. «Quitar Tarea» elimina la asignación.
- **Límites**: «desde el inicio» mantiene el mismo asesor para el cliente (recomendado en ventas); una ventana corta reparte carga pero cambia de asesor. En una prueba las conversaciones se repartieron una a una.
- **Errores frecuentes**: ventana corta que rompe la continuidad del caso; no desasignar nunca (ver HUM-05).
- **Fuentes**: `F:9MhYFoERYWc` [30:02-32:03], fotograma 31:40; `F:Eyov0r-NJdY` [06:05-12:05], fotograma 07:44; `F:I5yEgCuYJiU` fotograma 43:20.
- **Estado**: Observado en video (con fotogramas).
- **Pasos visuales pendientes**: el cuarto valor de la ventana.

### HUM-05 · Reparto por turnos o días y desasignación automática
- **Objetivo**: asignar según día de la semana u hora y liberar el chat después.
- **Requisitos**: HUM-04.
- **Pasos** (según el ponente):
  1. En el flujo principal: condición «conversación asignada» = sin asignar.
  2. Condición por «día actual de la semana» o por «hora actual» en un intervalo (ejemplo 6:00-13:00 y 13:00-21:00).
  3. Asignación equitativa entre las personas del turno; fuera de horario el bot puede atender sin asignar.
  4. Después de asignar, el chat debe seguir hacia el bot.
  5. Quitar la asignación con una secuencia (como la de inactividad) a las 3, 6 o 24 horas, o con una IA que califique si se resolvió.
- **Límites**: sin confirmar los nombres de las condiciones en pantalla.
- **Errores frecuentes**: sin quitar la asignación el chat «siempre va a quedar asignado».
- **Fuentes**: `F:4seGJ_-JmoA` [20:58-30:52], [33:56-38:29].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: «conversación asignada», «día actual», «hora actual» y opciones de reparto.

### HUM-06 · Notificar a administradores (correo, Messenger o plantilla de WhatsApp)
- **Objetivo**: avisar a una persona cuando hay un caso.
- **Requisitos**: administradores con notificaciones activas; para WhatsApp, plantilla aprobada y número con prefijo de país.
- **Pasos**:
  1. Acción «Notificar a Administradores» (llega al correo o a Messenger según la cuenta de acceso).
  2. Por WhatsApp (plantilla «notificación WhatsApp» de la tienda): tres acciones «establecer campo personalizado» (nombre, número de notificación y resumen con el enlace de la bandeja) y el **disparador de notificación de WhatsApp**, que es el que envía.
  3. En la plantilla de WhatsApp del mensaje al administrador: botón de tipo «enviar flujo» para generar interacción; cambiarla en el flujo «mensaje de administrador» y publicar.
- **Límites**: si pasan más de 24 h del último contacto del administrador con el bot hace falta plantilla (WA-01). En V3, los administradores a notificar y los tipos de notificación se definen en campos del bot (número, nombre, tipos o «todas»); tras cuatro errores consecutivos de OpenAI hay un aviso.
- **Errores frecuentes**: número sin prefijo de país; faltaba el paso del disparador; usar el mismo número para varios contactos de prueba; envíos repetidos sin respuesta bajan la calidad de la cuenta (explicación del ponente, no cita de Meta).
- **Fuentes**: `F:Eyov0r-NJdY` [38:37-53:21]; `F:iZdd6K_kjSA` [00:00-04:55]; `F:5tOVSeR2cXw` [00:00-03:04]; `F:uU8OKmZTniY` fotograma 56:43 (columna «Notificaciones» en la tabla de administradores); `F:9MhYFoERYWc` [34:04-36:04] y `F:uU8OKmZTniY` [24:31-30:32] (el aviso llega al correo o a Messenger).
- **Estado**: Observado en video (con fotograma parcial).
- **Pasos visuales pendientes**: estructura del campo de administradores y del disparador de notificación (el ponente no la muestra).

### HUM-07 · Resumen de la conversación antes de pasar a un asesor
- **Objetivo**: que el asesor reciba el contexto.
- **Requisitos**: IA-03.
- **Pasos**: flujo con acción OpenAI (sin «recordar conversación») que lee `chat history details` y devuelve el resumen en un campo; conectar desde «Éxito» a un mensaje con el campo, a la asignación y, si se desea, a una acción de pipeline (la oportunidad se llama como el resumen).
- **Límites**: el primer resumen resultó de la compra y hubo que afinar el prompt.
- **Errores frecuentes**: resumen sin los datos clave.
- **Fuentes**: `F:Eyov0r-NJdY` [24:18-30:30].
- **Estado**: Observado en video (solo audio; el fotograma 16:03 solo muestra el tablero).
- **Pasos visuales pendientes**: el prompt de resumen.

### HUM-08 · Permisos de administradores y enlace de invitación
- **Objetivo**: dar acceso limitado a asesores.
- **Requisitos**: ser superadministrador.
- **Pasos**: Ajustes > Administradores > Gestionar > Añadir (Añadir Nuevo); marcar o desmarcar permisos; copiar el enlace de invitación y pasarlo; la persona entra con Facebook o Google y acepta.
- **Límites**: permisos vistos: Super Administrador, Analíticas, Flujos, Contactos / Bandeja de Entrada, Ver email y teléfono de contactos, Retransmisiones, Ecommerce (fotograma 56:43 de `F:uU8OKmZTniY`). «Solo asignados» limita a los chats asignados.
- **Errores frecuentes**: el enlace no sirve si no se pulsa «copiar» (según el ponente).
- **Fuentes**: `H-9000099`, `H-9509010`; `F:Eyov0r-NJdY` [08:05-16:06]; `F:uU8OKmZTniY` fotograma 56:43.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se vio cómo se crean equipos.

### HUM-09 · Acciones de la bandeja: notas, seguimiento, archivar, bloquear, filtros y respuestas guardadas
- **Objetivo**: operar y auditar la atención.
- **Requisitos**: acceso a la bandeja.
- **Pasos**: añadir nota (máx. 2000 caracteres); marcar o quitar seguimiento (en el menú de acciones de flujo la etiqueta es «Marcar Conversación como Continuación»); archivar o desarchivar; bloquear; eliminar con confirmación; respuestas guardadas con «/»; filtros (bot/humano, canal, asignadas, seguimiento, no leídos, archivados, bloqueados, avanzados con más de 60 condiciones); programar mensaje; cambiar de canal.
- **Límites**: los artículos de acciones de flujo no mencionan confirmación (inferencia).
- **Errores frecuentes**: caminos automáticos que bloqueen, archiven o dejen sin atender a clientes legítimos.
- **Fuentes**: `H-8900499`, `H-9518760` (notas), `H-9523952` (eliminar con confirmación), `H-9592523` (programar mensaje), `H-9540925` (cambiar de canal), `H-8900413`, `H-8896371`, `H-8895964`, `H-8895806`, `H-9518691`, `H-9525000`, `H-9524969`, `H-9524993`, `H-9525024`; `F:I5yEgCuYJiU` fotograma 43:20.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos de acciones de flujo.

### HUM-10 · Escalar comprobantes de pago a una persona
- **Objetivo**: no aprobar pagos solo por lectura de IA.
- **Requisitos**: IA-07, pipeline (CAM-03).
- **Pasos** (según el ponente): un disparador avisa al cliente; acción «Transferir conversación a humano» con «Notificar a Administradores»; «Asignar conversación a un administrador»; acción de pipeline para agregar el contacto, con nombre, valor y prioridad; etapas «Comprobante Recibido», «Comprobante Revisado», «Pedido enviado».
- **Límites**: la IA resume monto, banco y fecha; no puede asegurar que el comprobante sea real.
- **Errores frecuentes**: aprobación automática del pago.
- **Fuentes**: `F:uU8OKmZTniY` [30:32-36:49], fotogramas 34:02, 47:33 y 52:13.
- **Estado**: Observado en video (con fotogramas).
- **Pasos visuales pendientes**: la acción de análisis de imagen no se vio.

---

# 6. Horario y respaldo

> No hay en el repositorio evidencia de un ajuste dedicado de «horario de atención» de la cuenta. Sí hay: franja horaria en Esperar y en secuencias, condiciones por hora o día, y la especificación de API devuelve los booleanos `contact_message_within_working_hours` y `agent_reply_within_working_hours` (`api-panel-2026-10-27.md` §3), lo que sugiere un horario laboral definido en algún sitio de la cuenta. Dónde se configura: sin evidencia local.

### HOR-01 · Continuar solo en ciertos horarios en un paso «Esperar»
- **Objetivo**: evitar mensajes fuera de horario en seguimientos.
- **Requisitos**: FLU-06.
- **Pasos**: en el paso Esperar, además de la duración o fecha y hora, activar la opción de continuar solo en horarios específicos e indicar la jornada en que puede pasar al siguiente paso.
- **Límites**: el audio no detalla campos ni zona horaria.
- **Errores frecuentes**: intervalo que no coincide con el horario del cliente y su zona horaria (hipótesis de auditoría).
- **Fuentes**: `R2-20`; `F:E2xUiR8njzQ` [00:45-01:09]; `F:Vig-FN7SDVc` [00:40-01:05].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se registra revisión visual.

### HOR-02 · «Intervalo para proseguir» en secuencias de mensajes
- **Objetivo**: enviar mensajes de inactividad solo en una franja y días permitidos.
- **Requisitos**: WA-07.
- **Pasos**: en la secuencia, definir franja horaria y días (ejemplo del ponente: de 8:00 a 23:00, o sin domingos); si el envío cae fuera, espera al inicio de la franja siguiente.
- **Límites**: un video de 2025 dice que el sistema nuevo cuenta desde el último mensaje del cliente. La pantalla de la secuencia vista (fotograma 01:02) solo mostró «Enviar [flujo] Después [n] [Minutos/Horas]»; el intervalo no se vio.
- **Errores frecuentes**: envíos nocturnos con riesgo de reporte como spam (advertencia del ponente, no regla de Meta).
- **Fuentes**: `F:bWDa9oYqL3Y` [01:31-03:02], fotograma 01:02.
- **Estado**: Observado en video (con fotogramas, el intervalo no se vio).
- **Pasos visuales pendientes**: dónde se configura el intervalo.

### HOR-03 · Condición por hora o día actual (turnos y fuera de horario)
- **Objetivo**: cambiar el comportamiento según turno u horario.
- **Requisitos**: ninguno.
- **Pasos**: en el flujo principal, condición sobre «hora actual» en un intervalo o sobre «día actual de la semana»; ramas por turno; rama por defecto para fuera de horario.
- **Límites**: solo la nombra un ponente; no aparece en la lista parcial de condiciones vista (fotograma 25:03 de `F:stHD9yO6cgA`, lista no completa).
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `F:4seGJ_-JmoA` [23:15-25:31], [27:49-30:52].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: nombre real de las condiciones.

### HOR-04 · Flujo de respaldo (respuesta por defecto)
- **Objetivo**: definir qué flujo responde cuando nada coincide.
- **Requisitos**: acceso a Ajustes > General.
- **Pasos**:
  1. Ajustes > General > «Flujo de respaldo».
  2. Elegir el flujo (en plantillas V3, el «flujo principal estándar»).
  3. Si ya hay una plantilla funcionando, mantener su flujo como respaldo hasta terminar la instalación de la nueva.
  4. Guardar y probar (PRU-01).
- **Límites**: el texto visto en pantalla dice que se activa cuando el mensaje no coincide con ninguna palabra clave y además la IA falla. Los audios lo llaman «respuesta por defecto» y dicen que todo contacto pasa por él (ver «Contradicciones»).
- **Errores frecuentes**: dejar sin flujo útil; respuestas de IA que lo pisan (IA-02).
- **Fuentes**: `F:9MhYFoERYWc` [09:43-11:44], fotograma 04:30; `F:RYHd5_mD89M` [00:00-00:52]; `F:gR2h2eciMQU` [00:46-00:58]; `F:I5yEgCuYJiU` [42:22-48:22].
- **Estado**: Observado en video (con fotograma 04:30 de `F:9MhYFoERYWc`).
- **Pasos visuales pendientes**: la pantalla de «respuesta por defecto» sigue sin verse (`F:I5yEgCuYJiU`).

### HOR-05 · Respaldo y reversión de la configuración
- **Objetivo**: poder volver atrás antes de un cambio.
- **Requisitos**: acceso al panel.
- **Pasos**: duplicar el flujo o el agente antes de cambiar el prompt (FLU-08); si falla, restaurar versión y publicar (FLU-02); como instantánea portable, una plantilla privada (FLU-09); guardar el prompt como texto fuera del panel.
- **Límites**: no hay exportación de configuración a archivo documentada; la API no devuelve el prompt en `GET /agents/{id}` según el esquema (`capacidades.md` fila 12).
- **Errores frecuentes**: plantilla que sobrescribe; cambios de prompt sin copia.
- **Fuentes**: `R2-17`, `R2-13`, `R2-63`; `F:2GXEkvGrmfY` [10:15-12:15], [16:15-20:18]; `capacidades.md` filas 7, 12 y 14.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ninguno propio.

---

# 7. Campos, etiquetas, CRM y pipelines

### CAM-01 · Campos personalizados, campos del bot y campos del sistema
- **Objetivo**: almacenar datos del contacto y datos globales.
- **Requisitos**: ninguno.
- **Pasos**: Flujos > Campos Personalizados > Nuevo (nombre, tipo, descripción opcional, carpeta); sección «Campos de Bot» debajo (Nombre, Tipo, Valor) para datos iguales en todos los contactos; usar `{{campo}}` en textos (al escribir `{{` aparece la lista).
- **Límites**: tipos: Texto, Número, Fecha, Fecha y Hora, Verdadero/Falso y Texto largo; los normales admiten hasta 6.000 caracteres (según un video). Campos del sistema útiles: `last_input`, `chat_history` (50 mensajes), `chat_history_large` (200), variantes `_details`, `consecutive_failed_reply`, `last_step`, `current_step`, `assigned_admin_*`, `user_tags`. `{{api_key}}` expone la clave de la API.
- **Errores frecuentes**: no recargar la página para ver campos nuevos; tilde en una clave JSON; borrar y recrear un campo rompe condiciones.
- **Fuentes**: `R1-11`, `R1-15`, `R2-08`; `F:rokW3Vds9Xc` [01:32-05:20]; `F:9MhYFoERYWc` [58:17-60:18], fotograma 59:00.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos.

### CAM-02 · Etiquetas
- **Objetivo**: segmentar y evitar repeticiones.
- **Requisitos**: ninguno.
- **Pasos**: Flujos > Etiquetas (carpetas); añadir o quitar desde un flujo, manualmente en la bandeja o por regla; filtrar en la bandeja o en masivos con «Etiquetas Es …».
- **Límites**: poner una etiqueta puede disparar eventos o reglas (R2-47, R2-48, DES-01).
- **Errores frecuentes**: etiqueta de prueba que bloquea un envío.
- **Fuentes**: `R1-16`, `R2-31`, `H-9518828`; `F:rokW3Vds9Xc` [00:30-01:37]; `F:I5yEgCuYJiU` [20:11-22:13].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ninguno propio.

### CAM-03 · Crear un pipeline y mover oportunidades desde flujos
- **Objetivo**: llevar un embudo en el CRM nativo.
- **Requisitos**: ninguno; tipos: Opportunity Center, Support Center y Custom.
- **Pasos**:
  1. Crear el pipeline y sus etapas; ordenar en tablero.
  2. En un flujo: Acciones > Pipelines > «Agregar contacto al pipeline» (pipeline, nombre con variables, valor, descripción, administradores, prioridad); otras opciones: mover de etapa, cambiar valor, asignar, cambiar estado, prioridad o vencimiento, eliminar del pipeline.
  3. Dar formato al valor sin comas.
  4. Permisos: restringir la eliminación.
- **Límites**: si un contacto tiene varias oportunidades en el mismo pipeline, las acciones afectan a la última creada (marzo de 2025). Etapa = posición; estado = abierto, ganado o perdido.
- **Errores frecuentes**: crear una etapa llamada «ganado»; sobrescribir datos de una recompra.
- **Fuentes**: `R1-05` (curso en video, parcial); `F:druHoS6jJaY` [00:00-16:34], fotograma 01:18; `F:uU8OKmZTniY` fotograma 47:33; `F:Eyov0r-NJdY` [14:06-18:08].
- **Estado**: Observado en video (con fotogramas).
- **Pasos visuales pendientes**: la pantalla de creación del pipeline; el artículo `H-10847173` es solo un índice de videos.

### CAM-04 · Importar y exportar contactos
- **Objetivo**: mover contactos entre sistemas.
- **Requisitos**: archivo CSV o XLSX.
- **Pasos** (importar WhatsApp): poner comilla simple y «+» antes del código de país; en Contactos > Importar, elegir la categoría de teléfonos de WhatsApp y comprobar la correspondencia de campos; si el código se fija en LucidBot, un archivo por país. Exportar: elegir los campos (incluye personalizados).
- **Límites**: importar puede generar una factura automática si se supera el plan (el básico llega a 20.000 contactos).
- **Errores frecuentes**: importar sin considerar el cobro.
- **Fuentes**: `H-8892915`, `H-9508935`, `H-9554741`; `F:MlVeEWL7L6U` [00:14-02:08].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos.

### CAM-05 · Campos para auditoría de atribución de ventas
- **Objetivo**: saber qué marca una venta como ganada.
- **Requisitos**: CAM-01 y CAM-03.
- **Pasos** (hipótesis de auditoría tomadas de la ficha, no comprobadas): identificar qué etiqueta, estado o integración marca «ganado»; revisar quién la pone (asesor, bot o integración); revisar la regla DES-02 que cambia el estado.
- **Límites**: «ganado» por etiqueta no es una compra verificada.
- **Errores frecuentes**: confundir etapa y estado.
- **Fuentes**: `F:LGwaZCXByN0` [00:03-01:06], [07:11]; `F:druHoS6jJaY` [11:32-15:34].
- **Estado**: Observado en video (solo audio); los fotogramas registrados no muestran qué marca una oportunidad como «ganado».
- **Pasos visuales pendientes**: qué marca «ganado» en pantalla y la lista completa de acciones de DES-02.

---

# 8. Plantillas de WhatsApp, masivos y ventana de 24 h

### WA-01 · Regla de la ventana de 24 h
- **Objetivo**: saber cuándo se puede escribir sin plantilla.
- **Requisitos**: ninguno.
- **Pasos** (cómo se aplica):
  1. Dentro de las 24 h desde el último mensaje del cliente se envía un flujo normal.
  2. Fuera de las 24 h solo una plantilla aprobada por Meta.
  3. Al responder el cliente, el chat se reabre.
- **Límites**: aplica a difusiones, bandeja, mensajes programados, secuencias y seguimientos. La categoría de la plantilla la decide Meta. En Messenger existen vías aparte (OTN, notificación recurrente) con reglas de 2024 de vigencia dudosa.
- **Errores frecuentes**: error 470 «fuera de la ventana» en el registro de errores (`R1-13`); inactividad a las 23 h, muy cerca del límite (inferencia de la ficha `F:bWDa9oYqL3Y`, no dicho por el ponente); un ejemplo de inactividad fuera de ventana aparece en el registro de errores.
- **Fuentes**: `H-8903349`, `H-9509022`, `H-9518727`, `H-9592523`, `H-9524576`, `H-9834337`, `R1-13`, `H-8909493`; `F:I5yEgCuYJiU` [02:06-04:07]; `F:2GXEkvGrmfY` [34:23-36:24]; `F:4seGJ_-JmoA` [57:43-63:02].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ninguno propio. No comprobado en cuenta.

### WA-02 · Crear una plantilla de WhatsApp desde LucidBot
- **Objetivo**: tener una plantilla aprobada para usar fuera de las 24 h.
- **Requisitos**: WhatsApp conectado; método de pago (CAN-05).
- **Pasos**:
  1. Ajustes > Canales > WhatsApp > Gestionar > Plantillas de mensajes > Añadir.
  2. Nombre (sin tildes, sin espacios ni números según un ponente), idioma, categoría.
  3. Encabezado (texto, imagen, video o archivo), cuerpo con variables `{{1}}…` y pie.
  4. Botones: sitio web o inicio de flujo.
  5. Ejemplo obligatorio de cada variable; enviar a revisión de Meta.
  6. En la lista, sincronizar el estado; la aprobación suele ser instantánea.
- **Límites**: categoría Utilidad (pedido activo, más barata) o Marketing (más cara); Meta puede reclasificar. Imagen de muestra de menos de 5 MB. Con la app WhatsApp Business la aprobación puede tardar 24-48 h (ponente).
- **Errores frecuentes**: parámetro de plantilla faltante (#131008), cabecera con formato inválido (2012), botón de más de 20 caracteres (#131009).
- **Fuentes**: `H-9816613`, `H-9566054`, `R1-13`; `F:570f_L_RekU` [00:00-04:19]; `F:2GXEkvGrmfY` [36:24-40:26], fotograma 38:00.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos; el fotograma 38:00 no mostró todo el formulario.

### WA-03 · Usar una plantilla dentro de un flujo
- **Objetivo**: enviar una plantilla con variables y botones.
- **Requisitos**: plantilla aprobada.
- **Pasos**:
  1. Flujo > paso Enviar mensaje > Añadir contenido > WhatsApp > «Plantilla de Mensaje Pro».
  2. Si no aparece: Ajustes > WhatsApp > Gestionar > Plantillas > Sincronizar.
  3. Asignar cada variable a un campo personalizado.
  4. Botones que inician flujo: arrastrar desde el punto gris del botón y crear el paso (mensaje, video, otro flujo, flujo de IA, etiqueta).
  5. Publicar.
- **Límites**: sin botones o con botón a sitio web no hace falta más.
- **Errores frecuentes**: campo vacío que da un mensaje incompleto; botón sin rama.
- **Fuentes**: `H-9834930`; `F:hASg7Ps_Xjw` [00:00-04:20].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: el tramo sin audio 01:38-02:28 de `F:hASg7Ps_Xjw`.

### WA-04 · Enviar una plantilla desde la bandeja
- **Objetivo**: reabrir una conversación fuera de las 24 h.
- **Requisitos**: plantilla aprobada.
- **Pasos**: en el chat, icono «Enviar flujo» > «Mensaje de plantilla» (o el flujo con plantilla); completar todas las variables; enviar.
- **Límites**: las variables usan campos personalizados.
- **Errores frecuentes**: variables sin rellenar.
- **Fuentes**: `H-8895718`, `H-9518727`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos.

### WA-05 · Mensaje masivo (difusión) de WhatsApp
- **Objetivo**: enviar una plantilla a un segmento.
- **Requisitos**: plantilla aprobada; método de pago.
- **Pasos**: menú de plantillas de mensajes (o «Retransmisiones», según `H-8903349`); elegir canal y plantilla; envío inmediato o programado; filtros avanzados (por ejemplo etiquetas); revisar cuántos contactos lo recibirán; confirmar.
- **Límites**: sin plantilla solo llega a quien interactuó en las últimas 24 h. Un permiso de administrador gobierna «Retransmisiones».
- **Errores frecuentes**: segmentos mal filtrados.
- **Fuentes**: `H-8903349`, `H-9509022`; `F:hASg7Ps_Xjw` [04:00-04:20].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: la ruta de menú varía entre fuentes.

### WA-06 · Programar un mensaje desde la bandeja
- **Objetivo**: enviar un mensaje a una hora fijada.
- **Requisitos**: bandeja.
- **Pasos**: redactar el mensaje; elegir fecha y hora; programar.
- **Límites**: en WhatsApp debe respetar las 24 h desde la última interacción.
- **Errores frecuentes**: programar fuera de la ventana sin plantilla.
- **Fuentes**: `H-9592523`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se vieron capturas.

### WA-07 · Secuencias de mensajes e inactividad
- **Objetivo**: reenganchar a quien no responde.
- **Requisitos**: flujos de inactividad creados.
- **Pasos**:
  1. Herramientas > Secuencias de mensajes > Añadir; nombre.
  2. Añadir mensajes: «Enviar [flujo] Después [n] [Minutos/Horas]» (fotograma 01:02 de `F:bWDa9oYqL3Y`); los tiempos se suman.
  3. En el flujo del asistente, al final de cada respuesta: **primero darse de baja y luego suscribirse** para reiniciar el reloj.
  4. En cada flujo de inactividad: condición de entrada como paso inicial (última interacción mayor de unos minutos y sin compra), etiqueta propia de «ya enviado» y exclusión de «compra realizada» y «no interesado».
  5. Dar una salida: botón o disparador «sin interés» que pone la etiqueta.
- **Límites**: recomendación de ponentes de 2 o 3 mensajes como máximo; fuera de las 24 h el flujo debe empezar con plantilla. Las secuencias no tienen columna de activación (fotograma 04:03). Alternativa de MasterShop: tres disparadores a 20 min, 2 h y 23 h. El seguimiento («Follow Up») envía solo si el usuario no responde, máximo 3 y hasta 30 días (`R2-05`).
- **Errores frecuentes**: reenvío repetido si el cliente interactúa varias veces; solo llega un mensaje por error de condiciones en la plantilla B3 tras actualizar; condición detrás del paso inicial que no actúa.
- **Fuentes**: `H-9524576`, `H-9834337`, `R2-29`, `R2-05`; `F:bWDa9oYqL3Y` [01:31-13:34]; `F:xbqQiT3coI4` [00:20-03:40]; `F:HXnsU-s3Bgs` [00:32-02:54]; `F:2GXEkvGrmfY` [20:18-34:23]; `F:Eyov0r-NJdY` [28:30-34:32]; `F:9MhYFoERYWc` [40:08-44:08].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: condiciones exactas del flujo de inactividad.

### WA-08 · Dar contexto a la IA tras enviar una plantilla o mensaje fijo
- **Objetivo**: que el asistente sepa qué se envió.
- **Requisitos**: IA-03.
- **Pasos**: después de la plantilla o del mensaje inicial, añadir una acción OpenAI «de contexto» con un mensaje de usuario simulado («estoy interesado en…») y una respuesta literal guardada en el campo de respuesta; no enviar mensaje si se está fuera de las 24 h; los botones de la plantilla llevan a esa acción y luego al flujo con IA.
- **Límites**: un mensaje que no pasa por la IA «no existe» para ella (resumen del ponente). Para descuentos usar un código controlado y la regla de no revelarlo.
- **Errores frecuentes**: la IA concede descuentos por su cuenta o revela el código.
- **Fuentes**: `F:2GXEkvGrmfY` [40:26-50:39]; `F:I5yEgCuYJiU` [52:22-58:24].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: no se vio la pantalla.

### WA-09 · Costos y categorías de plantillas
- **Objetivo**: entender el cobro de Meta por categoría.
- **Requisitos**: CAN-05.
- **Pasos**: crear la plantilla con la categoría adecuada (WA-02); comprobar la categoría final asignada por Meta.
- **Límites**: según un audio, Meta cobra marketing, utilidad y autenticación, y servicio es gratis; importes dichos por un ponente (en Colombia, utilidad ~1 peso y marketing ~52 pesos) sin verificar.
- **Errores frecuentes**: usar utilidad con fines promocionales (interpretación de este catálogo a partir de la diferencia de precio; ninguna fuente citada lo dice).
- **Fuentes**: `F:7Ht9qVmOOmM` [01:30-02:14]; `F:iZdd6K_kjSA` [00:45-01:30]; `H-9816613`.
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: no se vio ninguna pantalla de facturación.

---

# 9. Integraciones

### INT-01 · Conectar Google Sheets y enviar o leer datos
- **Objetivo**: registrar pedidos o leer catálogos.
- **Requisitos**: cuenta de Google dueña de la hoja; nombre de hoja sin espacio final.
- **Pasos**:
  1. Ajustes > Integraciones > Google Sheets > Conectar > Permitir.
  2. Gestionar > Añadir; nombre y enlace de la hoja.
  3. En un flujo: Acciones > Hojas de Google; elegir la hoja y la pestaña; asignar campos a columnas.
  4. Guardar, publicar, enviar el flujo y comprobar la fila.
- **Límites**: acciones: enviar datos, obtener fila, varias filas (JSON), actualizar fila, vaciar fila, fila aleatoria y galería dinámica. Actualizar por un ID único de pedido y no por teléfono; condición con etiqueta «subido» para no duplicar filas; esperar 2 s entre guardar y enviar.
- **Errores frecuentes**: `invalid_grant` (reconectar la integración, `R1-13`).
- **Fuentes**: `R2-06`, `H-8908472`, `R1-13`; `F:EMP9L_6Ygs4` [09:17-11:18] (nombre de hoja sin espacio final) y [17:22-23:24] (espera de 2 s); `F:-lFwRCoODRU` [00:00-02:00]; `F:I5yEgCuYJiU` [26:16-32:18]; `F:4seGJ_-JmoA` [105:52-110:30].
- **Estado**: Documentado. La conexión paso a paso y los detalles de operación proceden solo del audio de los videos citados.
- **Pasos visuales pendientes**: campos de las acciones de la hoja (`F:EMP9L_6Ygs4`: «sigue sin verse»).

### INT-02 · Google Calendar y gestor de reservas
- **Objetivo**: que el bot ofrezca citas.
- **Requisitos**: cuenta de Google u Outlook; correo del usuario antes de agendar.
- **Pasos**:
  1. Ajustes > Integraciones > Google Calendar > Conectar > Permitir.
  2. Herramientas > Gestor de reservas > Añadir calendario; definir disponibilidad día a día, ubicación (por ejemplo reunión en línea), recordatorios y restricciones (duración y cantidad de reservas).
  3. En un flujo, incluir el enlace del calendario (botón o texto), o desde el chat «crear cita» > enviar enlace de calendario.
  4. Ver las reservas en Herramientas > Gestor de reservas > Reservas.
- **Límites**: se crean solos un flujo de confirmación y uno de recordatorio.
- **Errores frecuentes**: no recoger el correo antes de agendar.
- **Fuentes**: `H-8893035`, `H-9524745`; `F:zrR0kUDkmro` [00:00-03:14].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos.

### INT-03 · Shopify (app Lucid Bot)
- **Objetivo**: sincronizar productos y pedidos.
- **Requisitos**: token de API de LucidBot generado en el panel (tarea humana, ver API-01).
- **Pasos**: instalar la app en Shopify; «Sincronizar productos»; pegar la clave; elegir el flujo que se envía tras un pedido; activar «Sincronizar pedidos con Lucid Bot»; revisar la pestaña Orders.
- **Límites**: sin teléfono del cliente el pedido no se sincroniza; para reintentar se corrige y se pulsa «Sincronizar con Lucid Bot».
- **Errores frecuentes**: pedidos sin teléfono.
- **Fuentes**: `H-9722085`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas del artículo.

### INT-04 · Webhooks, solicitudes externas y n8n
- **Objetivo**: conectar LucidBot con n8n u otro sistema.
- **Requisitos**: ninguno comprobado.
- **Pasos**: **no hay procedimiento documentado.** Solo hay menciones: el sitio anuncia «Webhooks» (`R1-01`); no existe conector nativo de n8n; un ponente dice que se usa un webhook o una solicitud de API con JSON (`F:2GXEkvGrmfY` [40:26]). El patrón inferido (interpretación de este catálogo) es un disparador de solicitud de API externa (DES-04).
- **Límites**: la especificación no describe webhooks salientes; sin firma, reintentos ni lista de eventos documentados.
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `R1-01`, `capacidades.md` filas 10 y 11, `api-panel-2026-10-27.md` §6; `F:2GXEkvGrmfY` [40:26].
- **Estado**: Observado en video (solo audio; es una mención).
- **Pasos visuales pendientes**: todos.

### INT-05 · Make y Zapier
- **Objetivo**: enviar eventos de LucidBot o disparar flujos desde afuera.
- **Requisitos**: cuenta en Make o Zapier.
- **Pasos**:
  1. Ajustes > Integraciones > Make (instala la app por invitación) o Zapier (app «Appcontx»).
  2. En Zapier se inicia sesión con una clave de API generada en Ajustes > Integraciones.
  3. Disparadores hacia Make o Zapier: etiqueta aplicada, campo cambiado, paso a humano o a bot; acción «Acción de Disparador Make/Zapier» en un flujo.
  4. Acciones de Zapier: crear contacto, «Set custom field» y «Enviar flujo al usuario».
- **Límites**: Zapier muestra los campos por ID. Funnelish se integra con Zapier y una plantilla preaprobada.
- **Errores frecuentes**: no mapear todas las variables de la plantilla.
- **Fuentes**: `R2-47`, `R2-48`, `R2-49`, `R2-50`, `R2-51`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se registra revisión visual.

### INT-06 · MasterShop y Dropi (plantillas de la tienda)
- **Objetivo**: subir pedidos confirmados a la logística.
- **Requisitos**: plantilla de la tienda y clave de la plataforma.
- **Pasos**: instalar la plantilla; pegar la clave; exportar productos sin cambiar los ID; verificar el disparador «Subir pedido a Mastershop» (estado «Por confirmar»); disparador de recuperación si falla la confirmación.
- **Límites**: el artículo advierte que la IA puede equivocarse; con Dropi no se actualiza un pedido (se cancela y se vuelve a subir, según un ponente).
- **Errores frecuentes**: tiempos de inactividad inconsistentes entre plantilla y texto.
- **Fuentes**: `H-9811152`, `H-9811156`, `H-9811159`, `H-9816548`, `H-10136038`, `H-10908328` (retirado del centro de ayuda el 2026-11-14; solo lectura de archivo).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas de los artículos.

---

# 10. API

### API-01 · Obtener el token de la API
- **Objetivo**: autenticar las llamadas.
- **Requisitos**: tarea humana con sesión en el panel.
- **Pasos**: Ajustes > Integraciones > «Lucid Bot Token de acceso a la API» > Generar.
- **Límites**: se desconoce si es por cuenta, por bot o por usuario, si caduca o se rota. El token no debe salir en informes (`AGENTS.md` regla 6).
- **Errores frecuentes**: pegarlo en terceros sin inventariarlo.
- **Fuentes**: `H-9816559`, `H-9722085` (`cobertura-2026-10-25.md` §3.2); `R1-21`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se vio la pantalla.

### API-02 · Identificar la cuenta (`GET /accounts/me`)
- **Objetivo**: comprobar que el token funciona y a qué cuenta pertenece.
- **Requisitos**: token de cuenta; autorización de TICDS (`AGENTS.md`, reglas 2 y 3).
- **Pasos**: `GET https://panel.lucidbot.co/api/accounts/me` con la cabecera `X-ACCESS-TOKEN`; esperar HTTP 200 con `active`, `created`, `name`, `page_id`, `total_users`; contrastar `page_id` con el `acc` de la URL del panel.
- **Límites**: la coincidencia `page_id` y `acc` se observó solo en esa cuenta; una sola llamada sin reintentos.
- **Errores frecuentes**: sin evidencia (no se documentó ningún error).
- **Fuentes**: `comprobaciones/2026-10-25-identificar-cuenta.md`; `api-panel-2026-10-27.md`.
- **Estado**: Probado en una cuenta (2026-10-25, una llamada).
- **Pasos visuales pendientes**: no aplica.

### API-03 · Lecturas de inventario de la cuenta
- **Objetivo**: listar etiquetas, campos, flujos, agentes e integraciones.
- **Requisitos**: token; política que permita lectura (nivel 1-2).
- **Pasos**: `GET /accounts/tags`, `/accounts/custom_fields`, `/accounts/flows` (solo id y nombre), `/accounts/integrations`, `/accounts/admins`, `/accounts/teams`, `/agents/`, `/agents/functions`, `/agents/mcp`, `/agents/files`, `/calendars`, `/broadcasts`, `/pipelines`; contacto por ID o por campo personalizado (máximo 100, sin paginación).
- **Límites**: 70 operaciones en la copia del 2026-10-27 (37 de lectura); sin lectura de mensajes; `GET /agents/{id}` no declara el prompt en el esquema; sin rate limit ni 429 documentados; paginación inconsistente.
- **Errores frecuentes**: la especificación cambió dos veces sin subir la versión; comparar contenido.
- **Fuentes**: `api-panel-2026-10-27.md` §§3-9; `capacidades.md`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica; no se ejecutó nada salvo API-02.

### API-04 · Tiempos de respuesta de agentes humanos (`GET /inbox/admins/replies`)
- **Objetivo**: medir la atención humana.
- **Requisitos**: `admin_id`, `start_time`, `end_time` en segundos Unix.
- **Pasos**: llamar con parámetros opcionales `filter_time_by` (`contact_message_at` o `agent_reply_at`), `limit` (1-500) y `offset`; la respuesta trae `response_time` y los booleanos `*_within_working_hours`.
- **Límites**: dato laboral sensible; zona horaria no documentada; el conector de TICDS aún no la incluye en `ESPECS`.
- **Errores frecuentes**: 400 si faltan `start_time` o `end_time`.
- **Fuentes**: `api-panel-2026-10-27.md` §3 y §8.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### API-05 · Operaciones con efectos (envío, escritura, publicación)
- **Objetivo**: conocer qué existe para no ejecutarlo sin autorización.
- **Requisitos**: nivel 3 y aprobación humana.
- **Pasos**: sin pasos de uso. Existen 33 operaciones con efectos: envío de flujos, texto, archivo, productos y contenido (`send/{flow_id}`, `send/text`, `send/file`, `send_content`, `send/products`); escrituras de contactos, etiquetas, campos, oportunidades, carrito y pedidos (`pay`); `POST /agents/{id}` (prompt, modelo, tokens); `install` de plantillas; `resend` y `cancel` de difusiones.
- **Límites**: bloqueadas en la etapa actual (nivel 1-2).
- **Errores frecuentes**: poner una etiqueta o un campo puede disparar automatizaciones (no documentado).
- **Fuentes**: `api-panel-2026-10-27.md` §7-§8; `capacidades.md`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### API-06 · Clave maestra de marca blanca (WMAK)
- **Objetivo**: llamar a la API en nombre de una cuenta de la marca blanca.
- **Requisitos**: ser propietario de la marca blanca.
- **Pasos**: colocar la clave maestra en `X-ACCESS-TOKEN` y añadir `account_id` a la URL.
- **Límites**: mismos endpoints que un «page token»; una cuenta puede estar gestionada por la clave maestra de un tercero.
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `R1-21` (artículo 10571147, parcial; ejemplos en imagen).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: los ejemplos de solicitud son imágenes.

---

# 11. Reportes y trazabilidad

### REP-01 · Analíticas generales
- **Objetivo**: línea base de actividad.
- **Requisitos**: permiso de «Analíticas».
- **Pasos**: abrir Analíticas; elegir rango de fechas; leer contactos totales, nuevos frente al periodo anterior, mensajes del bot y de humanos, contactos por canal y por país.
- **Límites**: sin exportación documentada.
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `R1-20` (artículo 9509626); `F:PuAodKZy2Vk` [05:11-06:46].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: nombres exactos de los reportes (el video es audio).

### REP-02 · Analíticas de un flujo
- **Objetivo**: ver dónde se cae la conversación.
- **Requisitos**: ninguno.
- **Pasos**: menú del flujo > Ver Analíticas; leer porcentajes por sección o paso (enviados, entregados, vistos y clics por paso según un video).
- **Límites**: sin exportación ni métricas de éxito o fallo de pasos de IA documentadas.
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `R2-14`; `F:I5yEgCuYJiU` [00:05-02:06].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se registró captura.

### REP-03 · Analíticas de un mensaje masivo
- **Objetivo**: medir una difusión.
- **Requisitos**: WA-05 ejecutada.
- **Pasos**: abrir las analíticas del mensaje masivo; leer porcentaje recibido, abierto y clicado.
- **Límites**: sin exportación documentada.
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `H-9524111`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: capturas sin ver.

### REP-04 · Registro de errores y catálogo de errores
- **Objetivo**: diagnosticar fallos del bot.
- **Requisitos**: acceso a Flujos.
- **Pasos**: Flujos > Registro de errores; leer tipo, descripción, fecha, canal y contacto; buscar el código en el artículo «Errores comunes».
- **Límites**: no se sabe si es exportable ni su retención. Catálogo: token de WhatsApp expirado (Reconectar en Ajustes > Canales > WhatsApp), error 470 fuera de ventana, parámetro de plantilla, método de pago en Meta, cuota de OpenAI, solicitud externa, Google Sheets `invalid_grant`.
- **Errores frecuentes**: referencias de OpenAI antiguas en el catálogo (`gpt-3.5-turbo-1106`).
- **Fuentes**: `R1-12`, `R1-13`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: video y capturas sin ver.

### REP-05 · Ver las acciones que el bot ejecutó en un contacto
- **Objetivo**: reconstruir qué hizo el bot.
- **Requisitos**: acceso a la bandeja.
- **Pasos**: Reportes > Inbox; elegir la conversación; en el panel derecho del contacto, al final (debajo de Notas, Etiquetas y Secuencias suscritas), marcar la casilla «Ver acciones ejecutadas»; la conversación intercala líneas como «Chat en vivo habilitado» y «Valor del campo personalizado cambiado».
- **Límites**: no se vio fecha y hora propia por línea; solo dos tipos de acción en el muestreo.
- **Errores frecuentes**: sin evidencia; se usa para depurar (`F:9MhYFoERYWc` [52:10-58:17]).
- **Fuentes**: `R1-17`, `R1-18`; `F:F6D42Ymd4iw` [00:15-00:57], fotogramas 0:16-0:41; `F:9MhYFoERYWc` [19:46-21:49].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: si hay más tipos de acción y la hora de cada una.

### REP-06 · Variables para detectar fallos y escalar
- **Objetivo**: usar datos del propio flujo como alerta.
- **Requisitos**: flujo de prueba.
- **Pasos**: leer `consecutive_failed_reply` para escalar a humano, `last_step` y `current_step`, y `chat_history_details` para analizar; guardarlas en campos o notas.
- **Límites**: no se probaron en una cuenta.
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `R1-11` (artículo 9800935).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: ninguno propio.

### REP-07 · Rendimiento de la IA (mensajes sin respuesta)
- **Objetivo**: ver mensajes reconocidos o no.
- **Requisitos**: ninguno.
- **Pasos**: informe «Mensajes de usuario» (reconocidos y no reconocidos, con y sin respuesta, frases más entrenadas).
- **Límites**: orientado a Messenger y al NLP antiguo; puede no aplicar a la IA actual.
- **Errores frecuentes**: sin evidencia.
- **Fuentes**: `H-8899712`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

---

# 12. Pruebas del bot

### PRU-01 · Probar en el webchat de Reportes (sin canales conectados)
- **Objetivo**: ver cómo responde el bot sin usar WhatsApp.
- **Requisitos**: integración de IA conectada; flujo de respaldo definido (HOR-04); canales no necesarios.
- **Pasos**:
  1. Reportes > webchat (campo web de pruebas); pulsar probar.
  2. Aparece el mensaje de bienvenida del flujo; seguir la conversación.
  3. Antes, apagar la respuesta automática con IA si se prueba un flujo (IA-02).
  4. Revisar la bandeja y «Ver acciones ejecutadas».
- **Límites**: el audio no dice si consume saldo de OpenAI ni si queda como contacto.
- **Errores frecuentes**: no tener flujo de respaldo o dejar la IA global encendida.
- **Fuentes**: `F:gR2h2eciMQU` [00:00-00:58]; `F:9MhYFoERYWc` [09:43-11:44], fotograma 10:30 (pantalla en negro); `F:xcUd6HAyz28` [15:16-19:49]; `H-9508895`.
- **Estado**: Observado en video (con fotograma parcial).
- **Pasos visuales pendientes**: nombre exacto de la sección y del botón.

### PRU-02 · Probar un canal con el QR o enlace de Reportes
- **Objetivo**: comprobar que los mensajes entran y salen.
- **Requisitos**: canal conectado.
- **Pasos**: Reportes > enlace al bot (WhatsApp o Facebook); escanear el QR o abrir el enlace; enviar un mensaje; ver en la bandeja que entra y sale.
- **Límites**: sin detalle.
- **Errores frecuentes**: contactos de prueba con números reales.
- **Fuentes**: `H-9524034`, `H-9524023`; `F:o60GGDWhQH8` [02:17-02:45]; `F:gy8sWbq5N4E` [03:58-04:49].
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se vio.

### PRU-03 · Modo Desarrollo (el bot solo responde a administradores)
- **Objetivo**: probar sin afectar a clientes.
- **Requisitos**: permiso de ajustes.
- **Pasos**: Ajustes > General > Desarrollo («Modo Desarrollo»); activarlo; probar con una cuenta administradora; desactivarlo al terminar.
- **Límites**: también sirve para pausar un bot; sin registro de quién lo activó (sin evidencia).
- **Errores frecuentes**: dejarlo activado y que los clientes no reciban respuesta.
- **Fuentes**: `H-8899646`; fotograma 04:30 de `F:9MhYFoERYWc` (texto «Tu bot funcionará sólo para los administradores de bots…»).
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no se vio el interruptor.

### PRU-04 · Simulador de Bot
- **Objetivo**: ver el bot sobre una página web.
- **Requisitos**: webchat creado.
- **Pasos**: Herramientas > Simulador de Bot; introducir el sitio; probar.
- **Límites**: no funciona con todos los sitios.
- **Errores frecuentes**: sitio incompatible.
- **Fuentes**: `H-8893234`.
- **Estado**: Documentado.
- **Pasos visuales pendientes**: no aplica.

### PRU-05 · Probar un prompt nuevo con un teléfono de prueba
- **Objetivo**: cambiar el prompt sin afectar ventas.
- **Requisitos**: dos acciones de IA (una copia).
- **Pasos**:
  1. Duplicar el asistente o la acción OpenAI como copia de seguridad.
  2. Al inicio del flujo, añadir una condición por número de teléfono de prueba (si el contacto contiene ese número, va a la copia con reglas nuevas).
  3. Probar en el webchat o por WhatsApp con ese número.
  4. Cuando funcione, pasar el cambio a la acción principal.
- **Límites**: el prompt de las plantillas oficiales es delicado (hacer copia).
- **Errores frecuentes**: pruebas con números reales (`F:Eyov0r-NJdY`); contactos de prueba que quedan asociados.
- **Fuentes**: `F:2GXEkvGrmfY` [10:15-12:15], [16:15-20:18].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: la condición con el número no se vio.

### PRU-06 · Depurar con acciones ejecutadas y registro de errores
- **Objetivo**: encontrar por qué falló un flujo o un disparador.
- **Requisitos**: REP-04 y REP-05.
- **Pasos**: abrir «Ver acciones ejecutadas» de la conversación de prueba; revisar el registro de errores; comprobar que el contacto de prueba entra por la rama esperada y que el flujo está habilitado y publicado; revisar campos y condiciones guardadas.
- **Límites**: para pedir soporte, grabar la pantalla con acciones ejecutadas, errores y flujos ejecutados (recomendación de un ponente).
- **Errores frecuentes**: campo recreado con otro código interno, condición sin guardar, número de prueba por otra rama.
- **Fuentes**: `F:4seGJ_-JmoA` [10:46-19:27], [57:43-63:02]; `F:9MhYFoERYWc` [19:46-21:49]; `F:Eyov0r-NJdY` [36:37].
- **Estado**: Observado en video (solo audio).
- **Pasos visuales pendientes**: «más información» y «flujos ejecutados».

### PRU-07 · Probar con preguntas fuera de catálogo
- **Objetivo**: detectar respuestas inventadas.
- **Requisitos**: asistente con prompt cargado; datos sintéticos.
- **Pasos**: en el webchat hacer una pregunta no prevista; si inventa, añadir una pregunta frecuente al prompt y repetir; probar también el cierre del pedido y la confirmación.
- **Límites**: demostrado en un caso.
- **Errores frecuentes**: dar por bueno el prompt tras una prueba feliz.
- **Fuentes**: `F:xcUd6HAyz28` [15:16-19:49], fotograma 19:13; `F:stHD9yO6cgA` fotograma 44:14.
- **Estado**: Observado en video (con fotograma parcial).
- **Pasos visuales pendientes**: el resto del video.

---

# Contradicciones y dudas abiertas

1. **Tamaño máximo de archivo.** 15 MB para imágenes, videos y archivos (`F:I5yEgCuYJiU` [06:07-08:07]); 25 MB (`H-8899505`); menos de 14 MB para videos de inactividad de MasterShop (`H-9834337`); unos 16 MB para video y 8 MB para imagen en WhatsApp según el capítulo 1 (`videos/sintesis-videos-2026-10-26.md` §3.4). Pueden ser límites por canal. Sin resolver.
2. **Tiempos de inactividad.** 20 min, 2 h y 23 h (`H-9834337`, `F:HXnsU-s3Bgs` [01:32-02:17]); 30 min, 4 h y 23 h (capítulo 3, `F:2GXEkvGrmfY` [28:20-30:21]); 30 min, 4 h 30 min y 23 h 30 min (capítulo 4); 30 min, 3 h y 23 h (`F:4seGJ_-JmoA` [31:39-33:56]). La condición de última interacción: más de 5 minutos (`F:HXnsU-s3Bgs` [00:32-00:46]), más de 3 minutos «la plantilla usa 3, el ejemplo dice 19» (`H-9834337`), más de 20 minutos (`H-9524576`). `H-9834337` habla también de 24 h y de 23 h en el mismo artículo.
3. **«Respuesta por defecto» frente a «Flujo de respaldo».** Los audios dicen que el flujo por defecto es el que recibe a todo contacto y al que se vuelve al terminar otro flujo (`F:I5yEgCuYJiU` [42:22-48:22]; `F:9MhYFoERYWc` [09:43-11:44]). El texto visto en Ajustes > General dice que el «Flujo de respaldo» se activa cuando el mensaje no coincide con ninguna palabra clave y la IA falla (`F:9MhYFoERYWc` fotograma 04:30). No está claro si es el mismo ajuste ni cuál es su alcance real.
4. **Prioridad entre respuestas automáticas, IA y flujo.** `R2-57` (2024): respuestas automáticas y Dialogflow van antes que OpenAI. `F:druHoS6jJaY` [08:21-11:32]: el prompt de OpenAI activo tiene prioridad sobre el flujo por defecto. `H-9816548` pide desactivar «respuestas automatizadas» y no se sabe si es el interruptor de IA o la herramienta de frases (`F:CojTW62UBsQ`). El orden completo es desconocido.
5. **`connect_user_to_human`.** Los capítulos 1 y 2 recomiendan quitarla porque pasa a humano sin avisar (`F:9MhYFoERYWc` [17:46-19:46]); otro video dice que, sin ella, la IA no podrá pasar a una persona (`F:I5yEgCuYJiU` [14:09-20:11]); `R2-57` documenta que la IA transfiere a humano cuando el usuario lo pide.
6. **«Seguimiento» frente a «Continuación».** Los artículos hablan de «seguimiento» (`H-9523989`, `R2-24`); el texto de `H-9525000` y el menú visto en el fotograma 43:20 de `F:I5yEgCuYJiU` dicen «Marcar Conversación como Continuación». La interfaz parece usar ambos nombres (`cobertura-2026-10-27.md` §4.1).
7. **Lista de disparadores.** `H-8901240` y `H-8895667` (2024): 23 disparadores de Messenger, correo y comercio, y no incluyen los del CRM. Los fotogramas de un video del 2025-03-04 muestran además fecha y hora, nuevo contacto, archivado, seguimiento, conversación transferida al bot y los cinco eventos de Pipelines (`F:LGwaZCXByN0`). Nombre del menú: «Disparadores y Acciones» (artículos) frente a «Desencadenadores y acciones» (videos). «Se crean apagados» solo lo dicen los videos; el fotograma muestra la columna «Activo».
8. **Ventana de 24 h.** `sintesis-flujos-integraciones-ia.md` §3.4 la corrige como documentada, pero `capacidades.md` (implicación 6) aún dice que no se encontró documentación; su propia fila 6 sí la documenta. Dentro de `H-9834337`, los seguimientos van a 23 h y a 24 h.
9. **Webhooks.** El sitio anuncia «Webhooks» (`R1-01`) y un video nombra una acción «webhook» (`F:9MhYFoERYWc` [44:08-46:08]); la especificación no los documenta y la lista de acciones vista en el fotograma 15:00 de `F:I5yEgCuYJiU` no la incluye (puede estar tapada). Sin confirmar firma, reintentos ni eventos.
10. **Mensajes «ilimitados».** `R1-01` frente a un límite de ejecución («ya lo tenemos creo que en 50 solicitudes», `F:4seGJ_-JmoA` [80:39-83:45]) y a las restricciones de Meta (ventana, calidad del número).
11. **Messenger.** `H-8908292`: notificaciones recurrentes de hasta 6 meses y límites de solicitudes; `F:2GXEkvGrmfY` [56:45-58:45]: por la API de Facebook solo se permiten 7 días. No se explican entre sí; la vigencia de ambos es dudosa (`H-8909493` cita «cambios del 4 de marzo» sin año).
12. **Categorías de plantillas.** `H-9816613` y `F:570f_L_RekU`: Utilidad y Marketing; `F:7Ht9qVmOOmM` [01:30-02:14]: cuatro categorías de cobro de Meta (marketing, utilidad, autenticación y servicio, esta última gratuita). El audio no dice si LucidBot ofrece autenticación.
13. **Número de disparadores por modelo.** Unos 45 con un modelo (`F:PuAodKZy2Vk`), 50-60 con otro (capítulo 5), 60-80 productos y 800 con un tercero (`F:2GXEkvGrmfY` [60:45-62:45]). Cifras dichas en directo, sin verificar.
14. **Modelos por defecto y opciones de IA.** «4 mini» (`F:65GHsZ-5Vlo`), «GPT-4o mini» (fotogramas de `9MhYFoERYWc`, `stHD9yO6cgA`) y «GPT-5 mini» (fotograma de `xzBXKSGKGK4`). La ficha de `9MhYFoERYWc` anota que otra cuenta observada el 2026-11-08 no mostró «Temperatura» y tenía otro máximo de tokens: la interfaz cambia o depende del modelo.
15. **Dividir tráfico y «mensajes aleatorios» (`H-8903164`).** No confirmado que sean lo mismo.
16. **Asignar a equipo.** `H-8897705` habla de administrador o equipo; los videos solo de administrador y no se vio cómo se crean equipos.
17. **Terminología de IA.** «Respuesta predeterminada» y devolución de un ID de flujo (`R2-57`, 2024) frente a «Disparadores AI» (`R2-61`) y «Agente de IA» (`R2-05`, 2026): no se sabe qué sigue vigente.
18. **Campos predefinidos de Facebook.** `R2-08` dice que se extraen de Facebook; `R1-11` lista campos para otros canales y un ponente dice que `phone` solo llega por WhatsApp. Sin confirmar para cada canal.
19. **Marca «Pro».** En Esperar, Condición, «Plantilla de Mensaje Pro», «OpenAIPro» y «Desencadenadores y acciones Pro»: etiqueta de versión de interfaz o límite de plan; sin resolver.
20. **Acceso al centro de ayuda.** Todo lo documentado viene de copias archivadas; ninguna instrucción se pudo contrastar con la página viva.
21. **Seguridad en la documentación.** `R2-52` (Gemini) muestra una cadena con formato de clave de API (no se reproduce); los artículos de vinculación de WhatsApp fijan un token de verificación trivial y el de marca blanca usa la clave maestra como token del webhook (`cobertura-2026-10-27.md` §5.4).
22. **Horario de atención.** No hay evidencia local de dónde se configura un horario laboral de la cuenta, aunque la API devuelve `*_within_working_hours` (`api-panel-2026-10-27.md` §3).
23. **Videos sin imagen.** Solo 15 fichas tienen fotogramas sueltos (`Revisión visual (2026-11-08)`); el resto es solo audio. Un ponente dijo en directo que las clases no se suben a Skool y otro que sí (`F:9MhYFoERYWc` [28:00-30:02]): irrelevante para los procedimientos, pero ilustra la fragilidad de lo dicho en directo.
