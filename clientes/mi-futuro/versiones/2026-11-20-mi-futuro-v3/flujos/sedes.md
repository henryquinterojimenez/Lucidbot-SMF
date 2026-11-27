# Flujo «Sedes» (carpeta Mi Futuro v3)

- **Id**: 1778199663089 · **Estado**: activo, con punto naranja en el listado (el panel lo marca; interpretación: cambios sin publicar) · **Bandeja**: no · **Modificado**: 2026-06-04 · **Nodos**: 23
- **Lo inicia**: ningún flujo de la carpeta. Ver en `../recursos.md` si alguna función de IA o palabra clave apunta a él.
- **Inicia**: «Division» (1778200043494), «Cerrar» (1778199416107) y «Fin Silencioso» (1750826118649, **fuera de la carpeta**; no se leyó por dentro).
- **Lectura**: 2026-11-20, objeto de datos del editor. Texto y ruta observados en la configuración.

## Nodos

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| FESTIVOS (177819966309) | Condición con `global_oprt` 0 (**todas** las reglas; en los demás flujos 0 = «todas» y 1 = «cualquiera») | 8 reglas «fecha actual en el intervalo», cada una de un día, en tiempo Unix: 1752987600, 1754542800, 1755493200, 1760331600, 1762146000, 1763355600, 1765170000, 1766638800 (inicio de cada día). Convertidos a hora de Bogotá: 20-jul, 7-ago, 18-ago, 13-oct, 3-nov, 17-nov, 8-dic y 25-dic **de 2025**. Interpretación: al exigir las 8 a la vez, la condición no puede cumplirse nunca | Sí → Actions #1 (…324) · No → CEDI (…323) |
| Actions #1 (177819966324) | Acciones | Añadir etiqueta `Festivo` | → CEDI |
| CEDI (177819966323) | Condición, 4 ramas | (a) hora 180–660 min (03:00–11:00) **y** lunes a sábado · (b) hora 240–660 (04:00–11:00) **y** domingo · (c) hora 240–660 **y** etiqueta `Festivo` · (d) etiqueta `Desarrollador` | Cualquiera → …325 · ninguna → …326 |
| Actions #2 (177819966325) | Acciones | Campo `CEDI` = «🥦CEDI Don Campo» | → Mercado |
| Actions #2 (177819966326) | Acciones | Campo `CEDI` = «❌CEDI (Cerrado)» | → Mercado |
| Mercado (177819966328) | Condición, 4 ramas | (a) hora 390–990 (06:30–16:30) **y** lunes a sábado · (b) hora 420–780 (07:00–13:00) **y** domingo · (c) 420–780 **y** etiqueta `Festivo` · (d) etiqueta `Desarrollador` | Cualquiera → …329 · ninguna → …327 |
| Actions #2 (177819966329) | Acciones | Campo `Mercado` = «🛒 Mercado» | → Condition #3 (…322) |
| Actions #2 (177819966327) | Acciones | Campo `Mercado` = «❌ Mercado (Cerrado)» | → Condition #3 (…322) |
| Condition #3 (177819966322) | Condición (todas) | `CEDI` contiene «❌» **y** `Mercado` contiene «❌» | Sí → Actions #5 (IA) · No → Condition #3 (…311) |
| Actions #5 (1780557564451) | Acciones | Campo `Now` = ahora · **OpenAI** gpt-5.4-mini, entrada `{{ai.queued.messages}}`, salida `Respuesta2`, recordar sí, temperatura 0,4, 250 tokens, sin herramientas. Prompt en `../prompts/sedes-openai-ambas-cerradas.md` | Éxito → Send Message #2 |
| Send Message #2 (1780557586745) | Mensaje | `{{Respuesta2}}` | → Start Flow #3 |
| Start Flow #3 (1778199718623) | Iniciar flujo | «Cerrar» | — |
| Condition #3 (177819966311) | Condición | `Sede` tiene algún valor | Sí → Condition #2 · No → lista de sedes |
| Condition #2 (177819966312) | Condición, 2 ramas | `Sede` es «Mercado» **y** `Mercado` no contiene «❌» · `Sede` es «CEDI» **y** `CEDI` no contiene «❌» | Cualquiera → Start Flow #2 (Division) · ninguna → lista de sedes |
| Send Message #4 (177819966313) | Lista de WhatsApp | Texto: «📍 Elige la sede para tu pedido:⏎⏎🛒Así podremos ayudarte mejor. 👇» · botón «Sedes» · filas: `{{CEDI}}` «- Sede Mercabastos - Por Mayor Frutas y Verduras» → …315 · `{{Mercado}}` «Al Detal, Por Mayor  y Domicilios» → …316 · «❌ Finalizar» «Cerrar conversacion» → …317 | — |
| Actions #3 (177819966315) | Acciones | `Sede` = «CEDI» · `Mensaje 3` = «⚠️ CEDI se encuentra cerrada en estos momentos.  ⏎🕘 Horario de atención:⏎- Lunes a Sábado: 3:00am - 11:00am⏎- Domingos y Festivos: 4:00am - 11:00am» · `Direccion Origen` = «Centro distribucion Don Campo, Carrera 33 # 20F-06» · Añadir etiqueta (sin etiqueta elegida) | → Actions #4 |
| Actions #3 (177819966316) | Acciones | `Sede` = «Mercado» · `Mensaje 3` = «⚠️ Nuestra sede Mercado se encuentra cerrada en estos momentos.  ⏎🕘 Horario de atención:⏎- Lunes a Sábado: 6:30am - 4:30pm⏎- Domingos y Festivos: 7:00am - 1:00pm» · `Direccion Origen` = «Mi Futuro Mercado - CR 15 No. 20B - 08» | → Actions #4 |
| Send Message #1 (177819966317) | Mensaje | «✅ ¡Entendido! Esta conversación se cerrará en breve.⏎⏎Muchas gracias por tu tiempo 🙏⏎⏎✨ Te deseamos un excelente día y esperamos volver a atenderte pronto.» | → Start Flow #1 |
| Start Flow #1 (177819966318) | Iniciar flujo | «Fin Silencioso» (1750826118649) | — |
| Actions #4 (177819966319) | Acciones | Hojas de Google «Actualizar fila» (hoja «Clientes», por `{{user_id}}`; escribe el campo `Sede` en la columna 12) | → Condition #1 |
| Condition #1 (177819966320) | Condición | Última entrada del usuario no contiene «❌» | Sí → Start Flow #2 · No → Send Message #4 (…321) |
| Send Message #4 (177819966321) | Lista de WhatsApp | «{{Mensaje 3}}⏎⏎📍 Por favor, elige nuevamente la sede en la que deseas hacer tu pedido 🛒» · mismas tres filas (la del CEDI con «Por Mayor Frutas y Verduras») | — |
| Start Flow #2 (1778199919475) | Iniciar flujo | «Division» (1778200043494) | — |

## Ruta
```
FESTIVOS ─► (etiqueta Festivo) ─► ¿CEDI abierto? ─► campo CEDI ─► ¿Mercado abierto? ─► campo Mercado
  ─► ¿los dos cerrados? ─ sí ─► OpenAI (enlaces de otras sedes) ─► mensaje ─► Cerrar
                          └ no ─► ¿Sede ya elegida y abierta? ─ sí ─► Division
                                   └ no ─► lista «Elige la sede» ─► fija Sede, Mensaje 3 y Direccion Origen
                                           ─► Hojas de Google ─► ¿eligió una cerrada (❌)? ─ no ─► Division
                                                                                           └ sí ─► lista otra vez
```

## Observaciones (interpretación)
- Los festivos de este flujo son de **2025** y además están unidos con «todas»: la etiqueta `Festivo` no se pone nunca por esta vía.
- Horarios que usa este flujo: CEDI 03:00–11:00 (lun–sáb) y 04:00–11:00 (dom/festivo); Mercado 06:30–16:30 y 07:00–13:00. **No coinciden** con los de «Inicial» ni con los de los prompts (ver la síntesis).
- El CEDI aparece con tres nombres: «CEDI», «🥦CEDI Don Campo» y «Sede Mercabastos»; y con dirección «Centro distribucion Don Campo, Carrera 33 # 20F-06».
- La etiqueta `Desarrollador` salta los horarios (puerta de pruebas en producción).
- El prompt de la IA usa `{{LinksSedes}}`, `{{LINK_GALERIA}}` y `{{LINK_NEVADA}}`; ver su valor en `../recursos.md`.
