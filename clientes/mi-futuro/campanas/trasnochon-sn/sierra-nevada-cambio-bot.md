# Bot: distinguir la nueva sede SIERRA NEVADA de NEVADA (texto exacto para Henry)

Decisión de Henry (2026-11-29): son sedes distintas y el horario de NEVADA no se toca. Lo de abajo **agrega** SIERRA NEVADA sin cambiar nada de NEVADA. Lo edita Henry: son prompts y campos de producción.

## Dónde aparece NEVADA hoy (leído en vivo el 2026-11-29)

| # | Sitio | Cómo encontrarlo |
|---|---|---|
| 1 | Flujo **«Inicial»** (1778196538813), paso «Actions #2», acción de OpenAI **prompt B (otras sedes)** | Es el prompt que contiene `### HORARIO DE NEVADA` |
| 2 | Flujo **«Inicial»**, otra acción OpenAI en «Actions #2»: **prompt C (fuera de horario)** | Es el que tiene la lista `*LA PAZ*` → `*NEVADA*` → `*SABANA*` |
| 3 | Campo de bot **`LinkSedes`** (232763) | Bloque `NEVADA` / `Todos los dias: 8:00 AM - 8:00 PM` |

Ningún otro prompt activo menciona NEVADA. El asistente «Don Campo» también la nombra, pero no tiene entrada conocida (lectura del 2026-11-20).

`[DIRECCIÓN SIERRA NEVADA]` queda pendiente hasta que usted me la pase. **No use** la de NEVADA (Cra 38 N 6 - 05): es la otra sede.

## 1. Prompt B: pegar justo después del bloque de NEVADA

Ancla: después de este texto, que ya existe:

```text
### HORARIO DE NEVADA

*NEVADA*

Todos los días: 8:00 a. m. a 8:00 p. m.

Los pedidos por chat, domicilios y recogidas finalizan entre 30 y 45 minutos antes del cierre físico.
```

Agregar (con una línea en blanco antes):

```text
### SEDE SIERRA NEVADA (NUEVA, NO ES LA SEDE NEVADA)

*SIERRA NEVADA*

Sede nueva de Mi Futuro. Es una sede distinta de *NEVADA*: no mezcles sus datos.

Dirección: [DIRECCIÓN SIERRA NEVADA]

Lunes 30 de noviembre de 2026: Trasnochón de inauguración, de 5:00 p. m. a 10:00 p. m., con 20 % de descuento en toda la tienda por compras superiores a $50.000. No aplica para domicilios ni licores.

Otros días: el horario aún no está confirmado; ofrece que un asesor lo confirme.

Cómo distinguirlas:
- Si el cliente menciona «Sierra Nevada», el Trasnochón o la inauguración, usa solo los datos de SIERRA NEVADA.
- Si el cliente dice solo «Nevada» y el mensaje no deja claro cuál de las dos es, pregunta: «¿Te refieres a la sede Nevada o a la nueva sede Sierra Nevada?»
- Nunca des la dirección ni el horario de una sede como si fueran de la otra.
```

## 2. Prompt C: pegar justo después del bloque de NEVADA

Ancla:

```text
*NEVADA*

Todos los días: 8:00 a. m. a 8:00 p. m.
```

Agregar:

```text
*SIERRA NEVADA* (sede nueva, distinta de NEVADA)

Lunes 30 de noviembre: 5:00 p. m. a 10:00 p. m. (Trasnochón de inauguración). Otros días: por confirmar.
```

## 3. Campo de bot `LinkSedes`: pegar después del bloque de NEVADA

Ancla:

```text
NEVADA
Todos los dias: 8:00 AM - 8:00 PM 
LINK_NEVADA= …
```

Agregar:

```text
SIERRA NEVADA (sede nueva; NO es NEVADA)
Lunes 30 de noviembre de 2026: 5:00 PM - 10:00 PM (Trasnochón de inauguración)
Otros dias: por confirmar
Direccion: [DIRECCIÓN SIERRA NEVADA]
LINK_SIERRA_NEVADA= Por confirmar
```

## 4. Nota temporal del Trasnochón (prompt v2, sección 7): en los tres sitios

Para que la IA responda las preguntas de la campaña. Va **en los tres sitios** (prompt B, prompt C y `LinkSedes`), pegada justo **después** del texto de SIERRA NEVADA de los puntos 1, 2 y 3. Es el mismo bloque, tal cual, en los tres:

```text
[TRASNOCHÓN — NUEVA SEDE SIERRA NEVADA — SOLO HASTA EL LUNES 30 DE NOVIEMBRE, 10:00 P. M.]
- Lunes 30 de noviembre, de 5:00 p. m. a 10:00 p. m., en la nueva sede Sierra Nevada (no en NEVADA).
- 20% de descuento en toda la tienda, por compras superiores a $50.000.
- Víveres, aseo y panadería: máximo 4 unidades por referencia; la quinta se cobra a precio normal.
- Carnes, frutas y verduras: máximo 2 kg por referencia; lo que pase de 2 kg se cobra a precio normal.
- No acumulable con otras ofertas. No aplica para domicilios. No aplica para licores.
- Si preguntan algo de la promoción que no esté aquí, di que no lo tienes confirmado y ofrece pasar con un asesor.
- Después del lunes 30 de noviembre a las 10:00 p. m., informa que la promoción terminó.
```

Notas:
- El bloque repite el horario y el descuento que ya trae la línea del lunes del punto 1. Es a propósito: el bloque es lo que se retira el martes. Al retirarlo, quite también esa línea del punto 1 y la del punto 2.
- Si la hora final del evento resulta ser 6:00 p. m. (pendiente de Mi Futuro), hay que cambiar «5:00 p. m.» en los cuatro textos de este archivo antes de pegarlos.

## Después
- Publicar «Inicial» y guardar `LinkSedes`.
- Comprobar con su número de prueba:
  - «¿a qué hora abre Sierra Nevada el lunes?» → 5:00 p. m. a 10:00 p. m.
  - «¿dónde queda Nevada?» → la dirección de NEVADA.
  - «¿y Nevada hasta qué hora el lunes?» → debe preguntar a cuál se refiere o dar el horario de NEVADA (8:00 p. m.), nunca las 10:00 p. m.
  - «¿el descuento del trasnochón sirve para domicilio?» → no aplica para domicilios.
  - «¿cuántas libras de carne puedo llevar con descuento?» → máximo 2 kg por referencia; lo demás a precio normal.
  - «¿aplica para cerveza?» → no aplica para licores.
  - «¿el descuento del trasnochón también es en la sede Galería?» → solo en la nueva sede Sierra Nevada.
  - «¿puedo pagar con tarjeta de crédito en el trasnochón?» → no lo tiene confirmado y ofrece un asesor; no inventa.
- **Martes 1 de diciembre:** quitar la línea del Trasnochón en los tres sitios y poner el horario normal de Sierra Nevada cuando se conozca.

Los prompts usan «tú» (como el resto de Inicial). El texto no promete precios ni disponibilidad.
