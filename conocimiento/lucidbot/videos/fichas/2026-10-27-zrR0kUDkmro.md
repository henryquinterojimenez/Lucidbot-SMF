# Cómo integrar Google Calendar

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=zrR0kUDkmro |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-08-23 · 3:14 |
| Tarea | T-20261027-05 (ronda R-20261027-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 150 segmentos del subtítulo crudo, fusionados en 5 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; el nombre de la plataforma sale como «lucid Bot». Sin puntuación y con errores («sou citas contigo», cita parcial). La narración alterna tú y usted y es una guía de clics («haga clic en el enlace designado», cita parcial), así que varios pasos solo se entienden con la imagen. Contenido de agosto de 2024 |

## Qué explica (según el audio)
- **[00:00-00:31] Conexión**: en ajustes, pestaña de integraciones, se elige Google Calendar, se pulsa conectar, se elige la cuenta y se finaliza «haciendo clic en el botón de permitir» (paráfrasis con cita parcial).
- **[00:31-00:46] Calendario**: en herramientas, «accede al gestor de reservas», pulsa Añadir y nombra el calendario, por ejemplo «citas» (paráfrasis con citas parciales).
- **[00:46-01:04] Horarios**: se definen los horarios de reserva; «aquí podrás editar día a día tu disponibilidad» (cita parcial).
- **[01:04-01:21] Ubicación**: en «ubicación del evento» se elige «reunión en línea» y se pega el enlace de la reunión (paráfrasis con citas parciales).
- **[01:21-01:44] Notificaciones y restricciones**: se eligen recordatorios; en restricciones, la duración («ejemplo 45 minutos», cita parcial) y «la cantidad de veces que puedes agendar» (cita parcial); se guarda.
- **[01:44-02:12] Flujo**: en flujos de trabajo se crea un flujo con paso inicial «Send message», se añade contenido y se elige el calendario desde la sección «gestor de reservas» (paráfrasis con citas parciales).
- **[02:12-02:44] Desde la conversación**: en la conversación con la persona se elige «crear cita»; «aquí se abrirán dos opciones elija enviar enlace de calendario y así la persona podrá por medio de un enlace agendar su cita» (cita parcial).
- **[02:44-03:03] Reserva de prueba**: el calendario abierto por el enlace permite elegir día y hora («ejemplo 28 y la hora 3 de la tarde», cita parcial), se pulsa concluir y la cita aparece agendada en el calendario.
- **[03:03-03:14] Cierre**: resumen.

## Pendiente de revisión visual
Qué ofrece la pantalla de permisos de Google; qué campos tiene el gestor de reservas (horarios, ubicación, notificaciones, restricciones) y qué otras opciones de ubicación hay además de reunión en línea; cómo se ve el contenido de calendario dentro del flujo (interpretación: un botón con enlace, no confirmado); dónde está en la conversación el control de «crear cita» y cuál es la segunda de las «dos opciones» que el audio no nombra; en qué calendario se ve la cita final (el audio dice «dirijas al calendario», sin precisar si es Google Calendar o el de la plataforma).

## Relación con la documentación
- No hay artículo con el mismo título en las coberturas ni en las síntesis. El título se parece al de R2-52 / 9534417 «Integrar Google Gemini» (Leída), pero no es el mismo tema: según la síntesis, ese artículo trata la conexión del modelo de IA Gemini con una clave de AI Studio, no el calendario.
- 8893035 «Gestor de programación de citas» (Leída, T-30): calendarios de disponibilidad con enlace; se conecta Google u Outlook en Configuración > Integraciones para evitar sobre-reserva; el enlace va en un botón o como texto y se puede enviar desde el icono de calendario de la bandeja. **Coincide** con la conexión, el gestor y el envío desde la conversación. El artículo dice además que se crean solos un flujo de confirmación y otro de recordatorio y que hay que recoger el correo del usuario antes de agendar: **el audio no menciona ninguna de las dos cosas**.
- 9524745 «Cómo crear un calendario» (Parcial → Leída en `cobertura-2026-10-27.md`, pasos visuales pendientes): calendario en Herramientas, definición de cuándo puede reservar la gente, enlace en un botón de un flujo; desde la bandeja se puede crear una cita o enviar el enlace; las reservas se ven en Herramientas > Gestor de reservas > Reservas. Coincide con el audio.
- 10570871 «Crear una aplicación Marcablanca para Google Login, Google Sheets y Google Calendar» (Parcial → Leída en `cobertura-2026-10-27.md`): alcances de eventos del calendario para marca blanca. El video no habla de marca blanca.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar en cada calendario la disponibilidad, la duración, el límite de reservas y los recordatorios, y comparar con los horarios reales del negocio.
- Comprobar si el flujo pide el correo antes de enviar el enlace (lo exige el artículo 8893035, no el video) y si existen y son correctos los flujos automáticos de confirmación y recordatorio.
- Nada de esto está comprobado en una cuenta real.
