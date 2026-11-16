# Integración Aveonline

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=qvmm3JVWFbs |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato (el audio dice que un código de registro «va a estar activo por todo el mes de septiembre», sin año) · 33:30 |
| Tarea | T-20261110-02, sin ronda |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 861 segmentos del subtítulo crudo, fusionados en 44 bloques; 4741 palabras; en `estudio-videos/cache/`). El último subtítulo está en [33:24] («Hasta luego.»), frente a una duración de 33:30: llega al final. **Revisión visual: ninguna.** |
| Limitaciones | Directo con el presentador de LucidBot ([nombre omitido]) y un invitado de Aveonline ([nombre omitido], responsable de cuentas clave). Subtítulo automático: la empresa sale como «Aweber», «AB online», «ABE Online», «Ave» y «Avero Online»; LucidBot como «Lucibot», «Lucybot» y «Lucy»; LucidSales como «Lucid Sales». La pantalla se comparte con fallos y gran parte de la demostración es visual. Hay una incoherencia en el audio sobre dónde se pega el token (ver procedimiento). Cifras y beneficios son declaraciones de Aveonline, sin verificar |

## Qué explica (según el audio)
**Producto**: el audio abre con «rápidamente» y «en Lucid Sales» [02:19-02:22]; la ruta de integración que se dicta es Ajustes → Integraciones → Tienda, Integraciones → AveOnline (paráfrasis) [06:05]; luego el presentador y el invitado hablan de «Lucid», «Lucibot» y «Lucybot» como el lado que recibe pedidos de WhatsApp y los sube. No queda claro si la pantalla mostrada es de LucidSales o de LucidBot (el audio mezcla ambos nombres). No habla de LucidCalls ni LucidVoice.

- **[00:00-03:46] Apertura**: lanzamiento en vivo de la integración con Aveonline; dura unos 30 minutos [01:31]; problemas técnicos al compartir pantalla [02:16-05:17] (paráfrasis).
- **[03:46-08:21] Quién es Aveonline** (invitado, paráfrasis): integrador logístico que conecta comercios con cinco transportadoras, «más de 1200 destinos» (cita parcial), más de 9 años en el mercado.
- **[06:05-06:51] Dónde está la integración**: ruta Ajustes → Integraciones → Tienda, Integraciones → AveOnline (paráfrasis; la ruta la dicta el presentador sobre su pantalla).
- **[08:21-12:54] Qué ofrece Aveonline**: envío de guías manual o masivo; cotizar con los operadores (Servientrega, Coordinadora, Envía, TCC, Inter Rapidísimo; otros en integración) [09:51]; solicitar recogidas; relación de envíos y trazabilidad; módulo de novedades; módulo de devoluciones con motivos y reingreso a inventario; billetera con disponibilidad del dinero tras la entrega (paráfrasis) [12:09-12:54].
- **[13:39-18:15] Estrategia**: centralizar la operación en lugar de repartirla entre varias transportadoras y Excel; incluir IA en el algoritmo de cotización para identificar la transportadora más eficiente para un destino (paráfrasis; afirmación comercial) [17:28-18:15].
- **[18:15-19:46] Pagos y retiros**: el dinero queda disponible cuando la transportadora marca «entregado» (paráfrasis); el retiro es «de forma inmediata»: depende de la hora, «de domingo a domingo» (cita parcial) [19:46]; clientes de un banco dicen recibirlo en media hora (sin verificar).
- **[20:31-21:17] Procedimiento de integración (versión del presentador, paráfrasis)**:
  - Objetivo: que los pedidos entren por WhatsApp, se suban solos a Aveonline y se genere la guía.
  - Requisitos dichos: cuenta en Aveonline (gratis, [28:15-29:01]) y sus credenciales: usuario, contraseña y canal de ventas.
  - Pasos: agregar usuario y contraseña, seleccionar canal de ventas, y activar o desactivar dos automatizaciones: «subir el pedido automáticamente» y «generar guía de envío» (cita parcial), «que son las automatizaciones que tenemos ya integradas por la API» [20:31].
  - Después, en Pedidos aparece la opción de subir por ABE Online (paráfrasis [21:17]).
  - Límites: el audio no dice qué pasa si falla la subida.
- **[22:02-22:48] Procedimiento de integración (versión del invitado, paráfrasis)**: elegir en Lucid la integración con Aveonline, digitar las credenciales y, una vez digitadas, se genera un token para pegar en la plataforma de Aveonline.
- **[24:23-25:09] Procedimiento de pegado del token (paráfrasis)**: en Aveonline, poner nombre de tienda (el ejemplo es «prueba»), escoger la opción «Lucibot», pegar el token y pulsar guardar; «ahí ya tenemos una tienda activa» [24:23]. Se dice que toda la integración tarda «30 segundos entre ambos» y «menos de un minuto» [25:09].
  - Incoherencia (interpretación): el presentador describe pegar usuario y contraseña en LucidSales/LucidBot [20:31], mientras el invitado habla de un token que se genera con las credenciales y se pega en Aveonline [22:02, 24:23]. El audio no aclara si son dos mitades del mismo procedimiento o dos versiones; los términos «token» y «credenciales» se usan de forma suelta.
- **[25:09-27:30] Flujo de uso (paráfrasis)**: la venta entra por WhatsApp, el cliente confirma, y según la configuración se genera la guía automática (recomendada en venta anticipada; se puede apagar en contraentrega para confirmar antes); la guía le llega al cliente por WhatsApp, y los estados (guía, novedades, entregado) se comparten con LucidBot para remarketing y fidelización [25:09-26:43].
- **[28:15-29:01] Costos**: la integración no tiene costo y Aveonline no cobra mensualidades ni inscripción, según el invitado (sin verificar).
- **[27:30-28:15] Seguro de devoluciones**: existe un producto de seguro de devoluciones con condiciones; no se explican y se remite a un asesor (paráfrasis).
- **[29:01-31:31] Beneficio y contacto**: «hasta cinco envíos gratis» al registrarse mediante un código QR, «activo por todo el mes de septiembre» (citas parciales); sitio web y redes de Aveonline (el nombre del sitio se dice en el audio; no se copia el código QR).
- **[32:16-33:24] Cierre**: el presentador anuncia nuevas funcionalidades próximamente (paráfrasis); el invitado agradece.

## Pendiente de revisión visual
- La pantalla de integraciones en LucidSales/LucidBot y los campos exactos (usuario, contraseña, canal de ventas, las dos opciones) [06:05-06:51; 20:31-21:17; 24:23-25:09].
- La pantalla de Aveonline donde se pega el token: nombre de tienda, selector de canal, guardar [24:23-25:09].
- La opción subir por ABE Online en la lista de pedidos y su aspecto [21:17-22:02].
- Los paneles de Aveonline: novedades, devoluciones, billetera, cotizador [08:21-12:54].
- Aclarar de qué producto es cada pantalla y dónde se genera el token [20:31-25:09].
- El código QR del beneficio [30:46-31:31] (no se reproduce).

## Relación con la documentación
- **LucidSales**: `conocimiento/lucidbot/ecosistema/lucidsales.md:30` lista Aveonline entre los operadores de logística [Comercial]; la línea 47 dice que dónde se genera el token de LucidSales o de otros productos «no está documentado en una fuente pública»; este audio dice que se genera con las credenciales de Aveonline y se pega ahí, pero es ambiguo (ver incoherencia).
- **Ruta de menú**: `ecosistema/lucidsales.md:47` y la ficha `2026-10-24-82yhOAu6eNQ` citan Ajustes, Integraciones para el token de LucidVoice en LucidSales. La ruta dictada aquí (Ajustes, Integraciones, Tienda) coincide en el comienzo.
- **Comparable**: `cobertura-2026-10-27.md` §3.8 (línea 140) describe una conexión con Shopify con clave de API de LucidBot pegada en el otro sistema; aquí el sentido del token parece inverso (ver incoherencia). Sin prueba.
- **Notificaciones de estado**: el audio dice que los estados se comparten con LucidBot y el cliente recibe la guía; no hay artículo de ayuda de LucidBot sobre Aveonline (`sintesis-plataforma-api-crm.md:92` solo cita el título del video).

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Si el cliente usa Aveonline, comprobar dónde están almacenados el usuario, la contraseña o el token (es un secreto; no copiarlo a informes) y quién tiene acceso.
- Revisar si «subir el pedido automáticamente» y «generar guía» están activos y qué confirma antes el bot (contraentrega frente a anticipado); una guía generada sin confirmación puede tener costo y efecto físico.
- Revisar que los estados de la guía lleguen al cliente y a los flujos de novedad.
- Los beneficios y costos son declaraciones de un tercero y de fecha incierta.
- Nada de esto está comprobado en una cuenta real.
