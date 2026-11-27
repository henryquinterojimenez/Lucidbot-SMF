# Flujo «Inicial» (carpeta Mi Futuro v3)

- **Id**: 1778196538813 · **Estado**: activo · **Bandeja de entrada**: no · **Modificado**: 2026-08-09 · **Nodos**: 27
- **Lo inicia**: es el flujo de respaldo de la cuenta (`../../../auditorias/2026-10-30-recorrido-y-confirmacion.md:49`; no se volvió a comprobar en Ajustes en esta lectura). Ningún flujo de la carpeta lo inicia.
- **Inicia**: «Flujo Principal - LucidSales» (1755735819495, fuera de la carpeta), «Espera» (1778579967931), «Cerrar» (1778199416107), «FLUJO FUERA DE HORARIO» (1786314177338). Por herramientas de IA: ver `../recursos.md`.
- **Lectura**: 2026-11-20, objeto de datos del editor (`steps`) más el rótulo de cada nodo en el lienzo. Evidencia: **texto y ruta observados en la configuración**; nada probado en ejecución.
- **Cambios frente a `2026-11-01-lectura-v1-v6.md`**: ninguno en ruta, textos ni ajustes de las tres acciones OpenAI. Esta ficha añade los festivos nodo a nodo, los ids y los prompts completos.

## Nodos (en el orden del objeto de datos)

| # | Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|---|
| 1 | Condition #3 (1778593605115) — paso inicial | Condición | Etiquetas **es** `PruebaLucidSales` | Sí → 15 · No → 2 |
| 2 | Actions #1 (177819658122) | Acciones | Quitar tarea (asignación) · Desarchivar · Transferir conversación a bot · Añadir etiqueta `DesactivarMenu` · Campo `Intentos` = 0 · Hojas de Google «Obtener fila» (hoja «Clientes», busca por `{{user_id}}`; vuelca en los campos `Nombres`, `TelefonoFix`, `Documento`, `Correo`, `Politicas Vencimiento`, `Fecha_Nacimiento`, `Tipo_Compra`, `Direccion_1`, `Coordenadas`) | Éxito y Fallo → 3 |
| 3 | Send Message BIENEVENIDA #5 (177819658124) | Mensaje | «👋 Bienvenido al chat de *Supermercado Mi Futuro*. ⏎⏎Estamos revisando tus mensajes para ayudarte.» | → 17 |
| 4 | Condition #2 (177819658125) | Condición | Etiquetas **es** `CEDI.SIMPLE` **o** `MERCADO.SIMPLE` | Sí → 5 · No → 6 |
| 5 | Actions #2 (1778270366657) | Acciones | Campo `Now` = ahora · **OpenAI A** (prompt en `../prompts/inicial-openai-a-cedi-mercado.md`): modelo gpt-5.4-mini, entrada `{{ai.queued.messages}}`, salida al campo `Respuesta`, recordar conversación sí, temperatura 0,1, 100 tokens, herramientas 137685, 155866, 159312 | Éxito → 8 (Fallo sin conexión) |
| 6 | Actions #2 (1781108304370) | Acciones | Campo `Now` = ahora · **OpenAI B** (`../prompts/inicial-openai-b-otras-sedes.md`): gpt-5.4-mini, `{{ai.queued.messages}}`, salida `Respuesta`, recordar sí, temperatura 0,1, 150 tokens, herramientas 159312, 149643, 145645, 155866, 999039 | Éxito → 9 |
| 7 | Actions #2 (1785478053295) | Acciones | Campo `Now` = ahora · **OpenAI C** (`../prompts/inicial-openai-c-fuera-de-horario-sin-conexion.md`): gpt-5.4-mini, temperatura 0,4, 250 tokens, mismas 5 herramientas que B | Éxito → paso 1786313836042, **que no existe**. **Ningún nodo llega a este paso** |
| 8 | Send Message CEDI MERCADO #1 (1778579156152) | Pregunta (espera respuesta) | Envía `{{Respuesta}}` y espera; guarda la respuesta en el campo `Mensaje`; `autoContinue` 0 (sin caducidad); después incrementa `Intentos` en 1 | Al responder → 10 |
| 9 | Send Message OTRAS SEDES #1 (1781108344886) | Pregunta (espera respuesta) | Envía `{{Respuesta}}` y espera; guarda en `Mensaje`; `autoContinue` 0 | Al responder → 6 |
| 10 | Condition #1 (1778579269615) | Condición | `Intentos` mayor que 1 | Sí → 11 · No → 5 |
| 11 | Start Flow #1 (1778580113699) | Iniciar flujo | «Espera» (1778579967931) | — |
| 12 | Start Flow #3 (1778595506189) | Iniciar flujo | «Flujo Principal - LucidSales» (1755735819495) | — |
| 13 | Condition #3 (1785452670951) | Condición (todas) | Día de la semana **es** lunes a sábado **y** hora actual en el intervalo 360–990 min (06:00–16:30) | Sí → 4 · No → 23 |
| 14 | Condition #3 (1785477773966) | Condición | Hora actual en 360–750 min (06:00–12:30) | Sí → 4 · No → 23 |
| 15 | (ver 12) | | | |
| 16 | — | | | |
| 17 | Condition #4 (1785453027640) | Condición con 5 ramas | Mes actual: agosto → 19 · octubre **y** día 12 → 14 · noviembre → 20 · diciembre → 22 · enero → 21 · ninguna → 18 | |
| 18 | Condition #4 (1785690355554) | Condición | Día de la semana **es** domingo | Sí → 14 · No → 13 |
| 19 | Condition #4 (1785453492441) | Condición (cualquiera) | Día del mes 7 **o** 17 | Sí → 14 · No → 18 |
| 20 | Condition #4 (1785477621977) | Condición (cualquiera) | Día del mes 2 **o** 16 | Sí → 14 · No → 18 |
| 21 | Condition #4 (1786289640409) | Condición con 2 ramas | Día 1 → 24 · Día 11 → 14 · ninguna → 18 | |
| 22 | Condition #4 (1785477663107) | Condición (cualquiera) | Día del mes 8 **o** 25 | Sí → 14 · No → 18 |
| 23 | Enviar Fuera Horario #3 (1786312107160) | Mensaje | «🌙 En este momento estamos *fuera del horario de atención humana* por chat. Un asesor continuará tu atención cuando el equipo retome el servicio.⏎⏎*Horario de atención para domicilios:*⏎⏎*Lunes a sábado:* 6:00 a. m. a 4:30 p. m.⏎*Domingos y festivos:* 6:00 a. m. a 12:30 p. m.⏎⏎Por favor, vuelve a escribirnos dentro de nuestro horario de atención. ⏎⏎Con gusto te atenderemos. 😊» | → 27 |
| 24 | Enviar mensaje #1 (1786289827580) | Mensaje | «🎉 *¡FELIZ AÑO NUEVO!*⏎⏎Te informamos que *HOY, 1 DE ENERO, NO TENDREMOS SERVICIO EN NINGUNA DE NUESTRAS TIENDAS.*⏎⏎Agradecemos tu comprensión. 💚» | → 25 |
| 25 | Enviar mensaje #2 (1786290766098) | Iniciar flujo | «Cerrar» (1778199416107) | — |
| 26 | Enviar Fuera Horario #3 (1786314798735) | Mensaje | «Gracias por tu mensaje. ⏎⏎En este momento seguimos fuera del horario de atención. Por favor, vuelve a escribirnos dentro del horario indicado. ⏎⏎Con gusto te atenderemos. 😊» | → 28 |
| 27 | Enviar mensaje #4 (1786314733459) | Pregunta (espera respuesta) | Envía `{{Respuesta Texto}}` y espera; guarda en `Mensaje`; `autoContinue` 0 | Al responder → 26 · «Continuar» del nodo → 29 |
| 28 | Enviar mensaje #3 (1786314131867) | Iniciar flujo | «FLUJO FUERA DE HORARIO» (1786314177338) | — |
| 29 | Esperar #1 (1786315083528) | Espera | 10 minutos, todos los días, sin ventana horaria | → 28 |

Las filas 15 y 16 no son nodos: se dejaron para no renumerar las referencias (el flujo tiene 27 nodos: filas 1 a 14 y 17 a 29).

## Ruta

```
1 ¿PruebaLucidSales? ─ sí ─► 12 Flujo Principal - LucidSales
        └ no ─► 2 Acciones ─► 3 BIENVENIDA ─► 17 festivos (mes/día)
                                               ├ 1 de enero ─► 24 mensaje ─► 25 Cerrar
                                               ├ festivo o domingo ─► 14 ¿06:00–12:30?
                                               └ resto ─► 13 ¿lun–sáb 06:00–16:30?
   dentro ─► 4 ¿CEDI.SIMPLE o MERCADO.SIMPLE?
               ├ sí ─► 5 OpenAI A ─► 8 envía y espera ─► Intentos+1 ─► 10 ¿Intentos>1? sí ─► 11 Espera / no ─► 5
               └ no ─► 6 OpenAI B ─► 9 envía y espera ─► 6   (sin contador)
   fuera  ─► 23 aviso 🌙 ─► 27 espera respuesta ─ responde ─► 26 «seguimos fuera» ─► 28 FLUJO FUERA DE HORARIO
                                   └ «Continuar» ─► 29 esperar 10 min ─► 28
```

## Festivos codificados (texto leído)
Agosto 7 y 17 · octubre 12 · noviembre 2 y 16 · diciembre 8 y 25 · enero 1 (cierre total) y 11. Coinciden con los festivos de Colombia de agosto de 2026 a enero de 2027. No hay ramas para febrero a julio: desde el 12 de enero de 2027 ningún festivo está contemplado.

## Observaciones (interpretación)
- El horario que decide «dentro/fuera» es uno solo (06:00–16:30 y 06:00–12:30); el aviso lo llama «horario de atención para domicilios».
- La rama B no cuenta intentos: un cliente sin etiqueta de sede puede quedar indefinidamente con la IA.
- La acción OpenAI C y su prompt de fuera de horario están huérfanos: hoy, fuera de horario, **ninguna IA clasifica** el mensaje; solo salen los dos textos fijos.
- Las tres esperas no caducan (`autoContinue` 0).
