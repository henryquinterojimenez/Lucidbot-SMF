# Mi Futuro: acciones humanas para completar la auditoría (2026-10-30)

> **Corrección del 2026-10-30, confirmada por Henry**: Mi Futuro usa **únicamente LucidBot**; **no** tiene LucidSales, LucidCalls ni LucidVoice. Los nombres con «LucidSales» («Flujo Principal - LucidSales», «Agente Ventas CO 5 mini - LucidSales», variables `*_LucidSales`, carpeta «Lucid Sales (V3 Pro)»…) son **nombres observados de componentes de una plantilla instalada en LucidBot**, no un producto contratado ni una integración activa. Se conservan los IDs, referencias y observaciones; solo se corrigen las interpretaciones. No se ha encontrado ninguna llamada demostrada a un servicio de LucidSales.

Nada de esto se ha enviado ni ejecutado. Una falta de respuesta **no** equivale a aprobación: cada dato queda «sin confirmar» hasta que Henry o Mi Futuro lo confirmen.

## 1. Datos del negocio (reorganización de la §5.1 de `2026-10-30-recorrido-y-confirmacion.md`)
«Configurado» es lo que hay hoy en el bot, observado en el panel el 2026-10-30. **No** es una regla comercial validada.

### A. Entregas, cobertura, tarifas y horarios
| Dato | Valor configurado hoy | Pregunta |
|---|---|---|
| Modalidades de entrega | Funciones `DOMI`, `RECOGER` y `Domicilio`; LinkSedes: POPULANDIA «no tiene atención por domicilio». El agente de IA de la plantilla (640295) pide departamento y transportadora (envío nacional) | ¿Se vende con domicilio local, con recogida en sede, con envío nacional o con una combinación? |
| Sedes activas | LinkSedes: MERCADO y CEDI (principales), GALERIA, NEVADA, NOVALITO, SABANA y POPULANDIA | ¿La lista está vigente? ¿Falta o sobra alguna sede? |
| Horarios por sede | (Campo LinkSedes, leído en el panel el 2026-10-30) MERCADO: lun-sáb 6:00-16:30, dom y festivos 6:00-12:30. CEDI: lun-sáb 6:00-17:00, dom y festivos 6:00-13:00. GALERIA: lun-sáb 7:00-20:00, dom y festivos 8:00-16:00. NEVADA: todos los días 8:00-20:00. NOVALITO: lun-sáb 7:00-21:00, dom y festivos 8:00-21:00. SABANA: todos los días 8:00-20:00. POPULANDIA: lun-sáb 8:00-21:00, dom y festivos 8:00-20:00 | ¿Son correctos? |
| Horario que usa el bot | El flujo «Inicial» usa el horario de MERCADO para todos | ¿El bot debe usar el horario de cada sede o uno general? |
| Festivos | Fijados a mano en «Inicial»: de agosto de 2026 a enero de 2027 | ¿Quién los actualizará en 2027? ¿Los días festivos se atiende con el horario de domingo? |
| Tiempo de entrega | «El tiempo estimado de entrega es de 1 a 5 días hábiles» | ¿Cuál es el tiempo real del domicilio y, si existe, del envío nacional? |
| Cobertura del domicilio | — | ¿Qué barrios o zonas cubre cada sede? |
| Tarifa y pedido mínimo | Hay un campo `PrecioDomicilio` (valor no leído) | ¿Cuál es la tarifa y el mínimo? ¿Varían por sede o por zona? |
| Pedidos fuera de horario | «Fuera de horario» asigna a un grupo humano, espera 11 o 12 h y después archiva con «Cerrar» | ¿Se reciben pedidos fuera de horario? ¿Se atienden al abrir? ¿Es correcto archivar tras 11-12 h sin atender? |

### B. Pagos, catálogo, mayoristas y confirmación de pedidos
| Dato | Valor configurado hoy | Pregunta |
|---|---|---|
| Medios de pago | Funciones `DATAFONO`, `EFECTIVO` y `TRANSFERENCIA`. El agente de IA de la plantilla (640295) asigna «contraentrega» si es el único método | ¿Qué medios se aceptan en domicilio y cuáles en recogida? |
| Verificación de la transferencia | Flujo «0007 --- PAGO VERIFICADO TRANSFERENCIA ---» (contenido no revisado) | ¿Quién verifica el comprobante y en cuánto tiempo? |
| Catálogo, precios y existencias | El agente de IA de la plantilla (640295) lee `catalogo_de_productos` (valor no accesible). Hay campos `Precio_1` a `Precio_4` | ¿Cuál es la fuente autorizada (SIESA, una hoja u otra)? ¿Cada cuánto se actualiza? ¿El bot puede consultar existencias? |
| Promociones | Función `Promociones` y flujo `gran_50tazo_fruver` (contenido no revisado) | ¿Dónde están las promociones vigentes y quién las aprueba? |
| Criterio mayorista | `Tipo_Compra = Mayorista`, que deriva a un flujo de vendedor del CEDI (en el «Inicial» de Mi Futuro Nuevo, sin conexión confirmada). Propuesta previa: lista mayorista o NIT en SIESA | ¿Qué convierte a un cliente en mayorista? ¿Lo atiende siempre un vendedor del CEDI? |
| Pedido confirmado | Flujos «#1. CONFIRMAR PEDIDO» y «0002 --- PEDIDO TOMADO VENDEDOR ---» | ¿En qué momento se considera confirmado un pedido y quién lo confirma? |
| Pedido pagado y compra verificada | Propuesta previa: factura en SIESA | ¿Cuándo pasa un pedido a pagado? ¿La factura en SIESA es la prueba de compra? |
| Atención humana | Grupos «1A. PENDIENTE CEDI», «1B. PENDIENTE MERCADO», «1. PENDIENTE GENERAL» y «4. FUERA DE HORARIO» | ¿En qué horario atiende cada grupo y quién lo atiende? |

## 2. n8n: cómo identificar los workflows del recorrido (sin ejecutar ni exportar todavía)
1. Entra en n8n con tu usuario, en **Overview / Workflows**. **No** abras «Executions» ni pulses «Execute» o «Test». Tampoco actives ni desactives nada.
2. En la lista, filtra o busca por: `lucid`, `bot`, `whatsapp`, `pedido`, `orden`, `sheet`, `siesa`, `alist`, `vendedor`, `webhook`.
3. Para cada candidato, mira en la lista si está **activo** (interruptor) y abre solo el lienzo. El primer nodo indica cómo se dispara: **Webhook** (lo llama alguien de fuera, posiblemente LucidBot), **Schedule** (por horario) u otro.
4. Anota solo **el nombre del workflow, si está activo y el tipo de su primer nodo**. Esa lista, o una captura de la lista **revisada por ti** y sin datos de clientes, es lo que necesito. **No** exportes toda la instancia.
5. Con esa lista te diré cuáles exportar. Después: «Download» de cada uno, el extractor en tu terminal con `--sin-nombres`, tu revisión y el depósito en `evidencia-mi-futuro\n8n-exportaciones-saneadas\`.

**Lo que se podrá auditar con la estructura**: qué nodos hay y cómo se conectan; qué dispara cada workflow; con qué servicios habla (solo el dominio); qué tipos de credencial usa; si hay ramas de error, reintentos o nodos de espera; si hay nodos de código y de qué tamaño; qué campos se configuran (solo los nombres).
**Lo que se pierde al quitar valores y código**: las condiciones de los IF y Switch; qué datos se envían o se guardan; los mensajes; las URL completas y los parámetros; la lógica del código; los tiempos de espera; los valores por defecto. **No será una auditoría completa del workflow**, sino de su estructura.
**Precisión**: el extractor produce estructura **minimizada**, no anonimización garantizada. Por eso tu revisión es obligatoria antes de que yo lea la salida.

## 3. Mensaje para quien administra la plantilla de LucidBot (borrador; no se envía)
**Actualización 2026-10-30**: Henry indicó que él administra la plantilla y autorizó la lectura en modo observación de los dos flujos. El mensaje queda **sin uso**. Primer intento: la extensión del navegador no estaba conectada, así que no se leyó nada. La lectura API no sirve: `GET /accounts/flows` solo devuelve el id y el nombre.

> Hola. En TIC Digital Services estamos auditando, en modo de solo lectura y con autorización de Supermercado Mi Futuro, la configuración de su bot en **LucidBot**. Dentro de la cuenta de LucidBot de Mi Futuro hay dos flujos de la plantilla instalada que, con la cuenta que usamos, muestran «No tienes suficientes permisos»:
> - «Flujo Principal - LucidSales» (ID 1755735819495)
> - «Agentes CO - LucidSales» (ID 1759811661114)
>
> Necesitamos **leer esos flujos de la plantilla de LucidBot**, no acceder a ninguna cuenta de LucidSales. ¿Pueden dar acceso de **solo lectura** a esos flujos para nuestra cuenta? Como alternativa, nos sirve una **exportación o documentación saneada**, sin claves, tokens ni datos de clientes, que permita identificar qué agentes de IA usan, sus instrucciones, sus herramientas y los subflujos o servicios externos que llaman. No necesitamos editar nada.
> Gracias.

## 4. Mensaje U20 ya preparado (sin cambios; ver `clientes/mi-futuro/u20-mensaje-responsable-2026-10-27.md`)
> **Superado el 2026-10-30 (H24)**: Henry autorizó la auditoría por escrito en la sesión (`autorizaciones/2026-10-30-u20-henry.md`) y pidió no redactar, enviar ni volver a solicitar cartas. El párrafo siguiente se conserva como historial y ya no se aplica.

Se copia tal cual en la respuesta a Henry. Sigue **sin enviar**. U20 queda pendiente hasta tener una respuesta escrita con nombre, cargo y fecha, registrada en la fila U20 de `tareas/registro.md`.
