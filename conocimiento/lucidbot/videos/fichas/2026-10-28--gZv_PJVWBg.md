# ¿Perdiendo ventas por carritos abandonados? Esto lo resuelve solo 👉 Comenta BOT 🔥

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=-gZv_PJVWBg |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2026-06-24 · 0:39 |
| Tarea | T-20261027-40 (ronda R-20261027-06) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 45 segmentos del subtítulo crudo, fusionados en 1 bloque; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos, sin puntuación fiable. El nombre de la plataforma sale como «Lucybot». Es un video promocional corto: describe el escenario, no la configuración; el audio no dice cómo se activa ni qué menú se usa. El título pide comentar «BOT», pero el audio dice «Escribe IA» |

## Qué explica (según el audio)
- **[00:00-00:10] Reto**: el presentador dice que se retira del e-commerce si no logra recuperar el carrito abandonado «en menos de 30 segundos» (cita parcial).
- **[00:10-00:22] Escenario**: una persona entra a la tienda virtual, revisa el producto, lo agrega al carrito y deja sus datos «como nombre y teléfono» (cita parcial); justo antes de pagar cierra la página (paráfrasis).
- **[00:22-00:32] Recuperación**: el bot «detecta automáticamente» (cita parcial) y envía un mensaje con una promoción personalizada. Desde ahí el cliente puede seguir la compra con el agente de inteligencia artificial, resolver dudas y completar el pedido (paráfrasis).
- **[00:32-00:39] Cierre**: invitación a escribir «IA» para recibir por DM acceso a la comunidad gratuita y «7 días de acceso gratis a nuestra plataforma» (cita parcial).

## Pendiente de revisión visual
Cómo se ve el flujo (tienda, mensaje, promoción), qué canal de mensajería se usa, qué tienda está conectada (el audio dice solo «tienda virtual») y si lo mostrado es una demostración real o una simulación. El audio no confirma el tiempo de 30 segundos como resultado medido.

## Relación con la documentación
- Artículo 8901240 «Disparadores y Acciones» (R1-14; Parcial → Leída según `cobertura-2026-10-27.md` §3.6): entre sus 23 disparadores figura «carrito abandonado», además de nuevo pedido y producto añadido al carrito. Es coherente con el escenario del audio, pero el video no nombra esa herramienta y no se puede afirmar que sea el mecanismo usado. La cobertura advierte que el artículo es de 2024 y orientado a Messenger.
- `cobertura-2026-10-27.md` §3.16 indica que, en Shopify, sin teléfono no hay sincronización; es coherente con que el audio mencione nombre y teléfono, pero el audio no nombra Shopify. Equivalencia no confirmada.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Comprobar si un bot de tienda tiene una regla de carrito abandonado, qué mensaje y qué promoción envía, cuánto tarda y con qué límite de repeticiones (el artículo 8901240 menciona la repetición «cualquier número de veces»).
- Verificar que se capturan nombre y teléfono antes de intentar recuperar el carrito.
- Nada de esto está comprobado en una cuenta real.
