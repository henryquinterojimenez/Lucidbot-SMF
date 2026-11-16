# [nombre omitido] nos cuenta su experiencia utilizando LucidBot

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=DGruAkeLxcc |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-10-28 · 7:01 |
| Tarea | T-20261028-07 (ronda R-20261028-04) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 330 segmentos del subtítulo crudo, fusionados en 10 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; la plataforma sale como «Lucy», «Lucit», «lucit», «Lucitbot», «Lucit Bot» y «Lucid». Es una entrevista de testimonio a un cliente (calzado y textil); las cifras son declaraciones del entrevistado, sin verificar, y una se perdió en el subtítulo («es como de ,000 pequeño»). Se omiten los nombres de persona del título y del audio. El último segmento empieza en 06:58 y termina con «pauso esto. Listo.» |

## Qué explica (según el audio)
- **[00:01-00:47] Negocio**: la empresa vende calzado y prueba textil; con textil llegaron a «casi 100 a 200 pedidos por WhatsApp» (cita parcial).
- **[00:47-01:32] Antes y después**: hicieron una prueba con cuatro personas en campañas de WhatsApp que sacaban pocos pedidos; con el bot instalado, los pedidos llegaban solos «sin necesidad que nadie esté contestando» (cita parcial) y dice que se redujo «cero de personas humanas en atención» (cita parcial).
- **[01:32-03:03] Resultados**: hubo adaptación al principio; en los últimos tres meses usan WhatsApp a fondo y «pones uno, sacas 100 en el tema de conversaciones por WhatsApp» (cita parcial). El dato de facturación no se entiende en el subtítulo (paráfrasis).
- **[03:03-03:49] Ventas diarias**: dice que se llegó a 200 ventas en un día por WhatsApp con 150 dólares de publicidad (paráfrasis).
- **[03:49-04:36] Personal equivalente**: estima entre 10 y 20 personas para atender ese volumen (paráfrasis). Dice que todo depende de cómo se programe el bot para atender (paráfrasis).
- **[04:36-05:24] Calidad**: «Lucit puede recibir 1000 mensajes en un minuto y esos 1000 mensajes son muy amables» (cita parcial); compara con una persona que se satura y contesta mal (paráfrasis). Lo recomienda por ahorrar personal, mejorar la atención y vender a bajo costo (paráfrasis).
- **[05:24-06:12] Costo por venta**: estima entre 0,50 y 1 dólar por venta cerrada; menciona que Meta le reporta un costo por conversación de alrededor de 0,35 (paráfrasis; el subtítulo dice «0.35 135»).
- **[06:12-07:01] Inversión en publicidad**: llegó a un máximo de 300 a 350 dólares cuando el sistema no estaba completo; tras optimizarlo gasta menos de 200 (paráfrasis).

## Pendiente de revisión visual
El audio no describe ninguna pantalla, flujo ni plantilla. No se sabe qué configuración usa la tienda (plantilla, CRM, anuncios a WhatsApp) ni cómo se agendan los pedidos.

## Relación con la documentación
- R1-07 «Canal de YouTube "Lucid Bot"» (Parcialmente revisada): según `sintesis-plataforma-api-crm.md`, el canal publica casos de éxito; este video es uno de ellos.
- R1-01 (sitio principal, Leída): presenta la plataforma para ventas y soporte por WhatsApp con API oficial. Coincide en lo general con el uso que describe el entrevistado.
- Pedidos agendados en automático: `cobertura-2026-10-25.md` (hallazgo 10) recoge plantillas de MasterShop y Dropi con subida automática de pedidos (H-9811152, H-9834337, H-10136038, H-10908328 [retirado del centro de ayuda el 2026-11-14; solo lectura de archivo]). El audio no nombra ninguna integración, así que la relación no está contrastada.
- Las cifras (pedidos, costo por conversación, inversión) no se pueden contrastar con la documentación.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- El entrevistado dice que todo depende de cómo se programe el bot: revisar las instrucciones de la IA y el tono, además de los flujos.
- Con atención sin personas, verificar que exista una vía de escalado a humano y que se revisen los pedidos creados en automático.
- Medir el costo por conversación y por pedido del cliente con sus propios datos, sin usar las cifras de este testimonio como referencia.
- Nada de esto está comprobado en una cuenta real.
