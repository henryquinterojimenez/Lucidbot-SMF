# Módulo 6 - (PASO 1) Integración de Dropi con Lucid Sales

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=a1mXRlcLqGo |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 4:11 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 198 segmentos del subtítulo crudo, fusionados en 6 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos: Dropi sale como «Dropy», «AROPY» o «Dropicy»; LucidBot como «Lucit Bot» o «usitbot»; Lucid Sales como «Luit Sale» o «It sales». Hay una frase cortada o mal transcrita en [00:45-01:31] («faltó algopy en estado pendiente»). El audio no dice la fecha del contenido |

## Qué explica (según el audio)
- **[00:00-00:45] Dónde se configura**: en Ajustes > integraciones se pulsa «gestionar Dropy» (cita parcial). La integración permite enviar pedidos a Dropi, simples y variables, y notificar los estados de pedido (paráfrasis).
- **[00:00-01:31] Token**: en Dropi, módulo de integraciones, se agrega una integración de tipo bot; en nombre de la tienda «es muy importante que pongan el account ID» (cita parcial) de la cuenta de LucidBot, que está en ajustes > integraciones, pegado sin espacios. Luego se copia el token de Dropi y se pega en otra pantalla que el audio solo señala con «acá»; por el contexto, probablemente de Lucid Sales (interpretación, no comprobada).
- **[00:45-01:31] Subida automática o manual**: si la opción está activa, el pedido sube directo a Dropi; si está desactivada, se sube a mano. «Les recomiendo tenerlo desactivado» para que Lucid Sales sea el filtro donde revisar dirección, producto o precio (paráfrasis con cita parcial).
- **[00:45-02:16] Producto simple**: en editar producto se selecciona Dropi y «relacionar tu producto Dropy» (cita parcial); prueba con un pedido: «subir pedido» y se ve el detalle de Dropi (estado, valor de flete, transportadora) (paráfrasis).
- **[02:16-03:47] Producto variable**: se relaciona el producto, se pulsa administrar variantes y se mapea cada variante (talla con talla; también combinaciones). Hay que poner el precio unitario porque «ese es el precio que se va a tomar para subir el pedido» (cita parcial).
- **[03:47-04:08] Estados y requisitos**: al subir por LucidBot o Lucid Sales se tiene la notificación de estados al cliente, que requiere las plantillas de Meta de un módulo anterior; los productos deben estar en favoritos en Dropi (paráfrasis).

## Pendiente de revisión visual
El nombre exacto del interruptor de subida automática, el campo donde está el account ID, el formulario de integración en Dropi, la pantalla de administrar variantes y el detalle del pedido subido.

## Relación con la documentación
- 10908328 «Integración - Dropi V2» [retirado del centro de ayuda el 2026-11-14; solo lectura de archivo] (Leída): carga automática de ventas y seguimiento de estados de pedido. Coincide en el fondo con el audio (subida de pedidos y estados).
- 10136038 «Instalar plantillas Dropi» (Leída): instalar desde la tienda las plantillas Asistente de ventas IA y Automatización de subida de pedidos. El audio no habla de plantillas de tienda, sino de una pantalla que parece de Lucid Sales («gestionar Dropy»; interpretación); puede ser otro método de integración. Sin ver la interfaz no se puede afirmar.
- Hallazgo 10 de la cobertura del 2026-10-25: subida automática con disparador desactivable en plantillas de MasterShop y Dropi; el audio también recomienda desactivar la subida automática.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar si la subida automática a Dropi está activa: el audio recomienda tenerla desactivada para revisar cada pedido antes.
- Revisar el mapeo de variantes y el precio unitario de cada producto relacionado, porque ese precio es el que sube a Dropi.
- Tratar el token de Dropi como secreto del cliente.
- Nada de esto está comprobado en una cuenta real.
