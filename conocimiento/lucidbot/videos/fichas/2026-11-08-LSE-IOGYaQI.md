# APERTURA de Sección “Un Cliente me Pidió…”🔥😍

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=LSE-IOGYaQI |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 0:50 (duración del informe de la caché; el inventario no la tiene) |
| Tarea | T-20261108-02, sin ronda |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 51 segmentos del subtítulo crudo, fusionados en 1 bloque; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Short que abre una sección sobre pedidos de clientes; caso contado de forma breve, sin pasos de configuración. Muchos errores de transcripción: la plataforma sale como «Luciipot», «scionamos» (interpretación: solucionamos), «marca de BX» y «gracias al open» (interpretación: OpenAI; el audio no dice más). El subtítulo termina en [00:43] con una frase completa; el video dura 0:50. El audio no nombra al cliente ni la fecha |

## Qué explica (según el audio)
- **[00:00-00:07] Nueva sección**: mostrar qué han pedido los clientes y cómo lo resolvieron (paráfrasis).
- **[00:07-00:21] Problema del cliente**: el cliente dice estar «con otra marca de BX» (interpretación: otro proveedor de chatbot) y que no podía enviar «ni testimonios, ni imágenes de producto, ni cómo se construye» y la conversación se volvía «pesada, sin sentido y cero cercano» (citas parciales).
- **[00:21-00:28] Solución**: «gracias a la inteligencia artificial, nosotros podemos crear disparadores» (cita parcial).
- **[00:28-00:37] Ejemplos**: cuando piden el catálogo, se envía; si quieren otra foto, se muestra; si quieren ver cómo se arma la estructura, se puede mostrar «en video» (paráfrasis y cita parcial).
- **[00:37-00:43] Cierre**: invitación a seguir la sección (paráfrasis).

## Pendiente de revisión visual
Cómo se crea cada disparador, qué descripción lleva y a qué flujo envía; en qué formato va el catálogo (archivo, imágenes o catálogo de WhatsApp). El audio no lo dice.

## Relación con la documentación
- R2-61 *Cómo crear un disparador o triggers que envíe imágenes, PDFs, vídeos con ChatGPT de OpenAI* (9632335, **Leída**; `sintesis-flujos-integraciones-ia.md` §3.8): los Disparadores AI se asocian a cada asistente y tienen nombre, descripción de hasta 200 caracteres y flujo destino. Es el mismo tema que el audio (disparadores con IA para enviar medios); el audio no da esos detalles. El artículo no figura en las tablas de cobertura de 2026-10-25 ni de 2026-10-27; su estado viene de la síntesis.
- **Distinto de** 8901240 *Disparadores y Acciones* (R1-14, Leída según la cobertura de 2026-10-27): son reglas por evento (etiquetas, pedidos, correo…), no la intención del usuario detectada por la IA. Que el audio se refiera a los Disparadores AI y no a esas reglas es una interpretación, apoyada en que dice «gracias a la inteligencia artificial».
- Medios en flujos: 9524820 (R2-18, imagen) y 9528238 (R2-32, video), Leída según la cobertura de 2026-10-27.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar los disparadores de IA de cada asistente: que la descripción distinga bien cuándo enviar catálogo, foto o video, y que cada flujo destino exista y tenga el medio actualizado.
- Probar con casos sintéticos que pedir el catálogo dispara el envío y que una frase parecida no lo dispara por error.
- Nada de esto está comprobado en una cuenta real.
