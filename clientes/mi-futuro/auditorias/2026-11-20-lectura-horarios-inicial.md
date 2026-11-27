# Mi Futuro: horarios por sede leídos en el flujo «Inicial» (solo lectura, 2026-11-20)

**Tarea**: T-20261120-01 · **Autorización**: Henry, en la sesión del 2026-11-20 («Revisa este flujo que te dice el horario de atención… revisa allí el prompt IA para extraer información») · **Política**: `permitir mi-futuro lectura_datos` → PERMITIDO (nivel 2).

## Método y límites
- Panel de LucidBot en Chrome, pestaña nueva cerrada al terminar. URL comprobada antes de cada captura: `https://panel.lucidbot.co/en/flow?acc=1207246&id=1778196538813` (flujo «Inicial», carpeta «Mi Futuro v3», el respaldo que atiende hoy; `2026-11-01-lectura-v1-v6.md:35`).
- Se abrieron dos nodos de acciones y, en cada uno, la acción OpenAI («Generar texto»). Se leyó el campo «Información de la empresa (Prompt)» por capturas de pantalla, desplazando el cuadro. Sin volcados de texto ni objetos de la página. No se abrió Ajustes.
- Se salió con «Cancelar» o con la X. **No se pulsó «Continuar», «Guardar» ni «Publicar».** Una vez se arrastró la esquina del cuadro de texto para intentar agrandarlo (no cambió de tamaño) y el cuadro quedó enfocado; no se escribió nada y se canceló a continuación.
- No se leyó ninguna conversación ni contacto. El contenido son datos de configuración del negocio, no datos personales.
- **Nivel de evidencia: Texto.** Es lo que dice hoy la configuración del bot; no es una confirmación del negocio ni prueba de que las sedes cumplan ese horario.
- **Lectura parcial.** Solo se transcriben los horarios. No se leyó entero ninguno de los dos prompts, ni el tercer nodo de acciones («C», sin conexión).

## Horarios (texto de los prompts)

Prompt A (nodo para las sedes Mercado y CEDI; herramientas `Conectar_Asesor`, `VACANTE`, `ASESOR`) y prompt B (cuando el cliente no ha elegido sede; herramientas `ASESOR`, `COTIZAR`, `VENTA`, `VACANTE`, `Finalizar`). Mercado y CEDI coinciden en los dos.

| Sede | Lunes a sábado | Domingos y festivos |
|---|---|---|
| MERCADO | 6:00 a. m. a 7:00 p. m. | 6:00 a. m. a 2:00 p. m. |
| CEDI | 6:00 a. m. a 5:00 p. m. | 6:00 a. m. a 1:00 p. m. |
| GALERÍA | 7:00 a. m. a 8:00 p. m. | 8:00 a. m. a 4:00 p. m. |
| NOVALITO | 7:00 a. m. a 9:00 p. m. | 7:00 a. m. a 8:00 p. m. |
| MAYALES | todos los días, 7:00 a. m. a 9:00 p. m. | ídem |
| LA PAZ | todos los días, 7:00 a. m. a 8:00 p. m. | ídem |
| NEVADA | todos los días, 8:00 a. m. a 8:00 p. m. | ídem |
| SABANA | todos los días, 8:00 a. m. a 8:00 p. m. | ídem |
| POPULANDIA | todos los días, 8:00 a. m. a 8:00 p. m. | ídem |
| ESPERANZA | todos los días, 8:00 a. m. a 8:00 p. m. | ídem |
| DON ALBERTO | todos los días, 8:00 a. m. a 8:00 p. m. | ídem |

Regla que acompaña a cada sede: «Los pedidos por chat, domicilios y recogidas finalizan entre 30 y 45 minutos antes del cierre físico.» (En DON ALBERTO la frase quedó fuera de la última captura; se supone igual, sin haberla visto.)

Otras reglas de horario del prompt B:
- Si el cliente no menciona sede, el bot pregunta «¿De cuál sede deseas conocer el horario?».
- Solo afirma que una sede está abierta o cerrada si cuenta con sede, fecha, hora, día de la semana y condición de festivo; si no, informa el horario habitual.
- Horario junto con otra intención (compra, producto, queja, empleo): se procesa la solicitud concreta, no el horario.

## Lo que esto aporta y lo que no
- **Aporta**: lista de 11 sedes con nombre y su horario físico según la configuración vigente; la regla de corte de pedidos (30 a 45 min antes del cierre).
- **Diferencia con lo ya leído**: el horario de **atención por chat** que usa la condición del flujo es lun-sáb 06:00-16:30 y dom-festivos 06:00-12:30 (`2026-11-01-lectura-v1-v6.md:60`). Es otro dato: el de arriba es el horario de las tiendas.
- **No aporta**: festivos concretos, tarifa de domicilio, pedido mínimo, cobertura, medios de pago, catálogo ni precios.
- **Por confirmar con el negocio**: que estos horarios sigan vigentes y hasta qué fecha (el BVA exige «vigente hasta»); si «ESPERANZA» y «La Esperanza», y «MERCADO» y «Mi Futuro Mercado», son la misma sede.
