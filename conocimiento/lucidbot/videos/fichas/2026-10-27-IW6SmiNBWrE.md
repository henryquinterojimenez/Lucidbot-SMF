# Afiliados Lucid Bot

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=IW6SmiNBWrE |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-05-27 · 2:42 |
| Tarea | T-20261027-21 (ronda R-20261027-03) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 135 segmentos del subtítulo crudo, fusionados en 4 bloques; en `estudio-videos/cache/`). El último segmento es [02:33] y termina en frase completa; el video dura 2:42. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con errores: la plataforma sale como «Lucitbot» y la dirección del portal como «afiliados.luslitbot.co» (probablemente un subdominio de lucidbot.co; interpretación, no comprobada). Trata del programa de afiliados (comercial), no de la configuración de bots. Las condiciones (20 %, pagos mensuales) son las del audio de mayo de 2025 y pueden haber cambiado |

## Qué explica (según el audio)
- **[00:03-00:48] Registro de afiliado**: presenta una plataforma de afiliados para ganar comisión por referenciar LucidBot. Se entra en «afiliados.luslitbot.co», se pulsa registrarse y se llenan nombre, apellido, correo, teléfono, «nombre de la comunidad» y contraseña (paráfrasis). En el panel hay un enlace para copiar y compartir, para que los usuarios se registren y «queden como referidos de ustedes».
- **[00:48-01:33] Cuentas referidas y comisión**: el referido crea la cuenta con nombre, apellido, correo y nombre de la empresa o del bot, y queda asociado a la comunidad del afiliado (paráfrasis). El panel muestra el estado de cada cuenta: «si canceló, si está activo o si está pendiente». En comisiones aparecen quienes ya pagaron. El audio dice: «La comisión es del 20% sobre el valor que la persona paguen mes a mes de manera vitalicia».
- **[01:33-02:19] Pagos**: por cada pago se ve fecha, estado, comisión y valor pagado; si el referido paga anual, aparece el valor anual; si usó un cupón de descuento, la comisión es el 20 % de lo efectivamente pagado (paráfrasis). Los pagos al afiliado se reflejan una vez al mes, con un registro de pagos. En ajustes se completa el perfil, incluido el «Swift Code».
- **[02:19-02:42] Cierre**: se agrega el número de la cuenta bancaria y con eso se puede empezar a usar el enlace de referidos (paráfrasis).

## Pendiente de revisión visual
La dirección exacta del portal, los nombres reales de las secciones (el audio dice comisiones, pagos y ajustes) y las columnas de cada tabla. Si el registro del referido es en el panel de LucidBot o en una página propia del programa. Si la «comunidad» aparece de algún modo dentro de la cuenta del referido.

## Relación con la documentación
No contrastado. Se buscaron "afiliad", "referid", "comisión" y "partner" en `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md` y `sintesis-*.md`: no hay artículo de ayuda sobre el programa de afiliados. El único cruce de palabra es el disparador "Referidos" del artículo 8901240 "Disparadores y Acciones" (R1-14, Leída según `cobertura-2026-10-27.md`), que según la síntesis es un evento de las reglas de automatización de un bot (lista de disparadores orientada a Messenger). No es el mismo tema: el video trata de referir cuentas nuevas de LucidBot a cambio de comisión, no de un evento dentro de un bot (interpretación basada en las síntesis, sin ver la interfaz).

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Al registrar un cliente, preguntar si su cuenta de LucidBot se abrió con un enlace de afiliado de un tercero (agencia o comunidad), porque ese tercero puede tener una relación comercial con la cuenta.
- El programa no afecta al funcionamiento del bot; su utilidad para BotOps es solo de contexto comercial.
- Nada de esto está comprobado en una cuenta real.
