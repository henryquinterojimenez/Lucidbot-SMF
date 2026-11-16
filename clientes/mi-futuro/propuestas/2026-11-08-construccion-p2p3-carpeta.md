# P-2/P-3 en la carpeta 20150: recursos, presupuesto de IA y plan de bloques (2026-11-08)

> Estado: **preparado**. Nada de esto está construido ni ejecutado salvo lo que se indica en §1, §10 y §13.2 d (flujos creados: §6). Corregido el 2026-11-15 según `evaluaciones/2026-11-08-correcciones-24h/resultado.json`. Ficha de la prueba y antecedentes: `2026-11-04-pruebas-carpeta-cuenta-real.md` (§8.1-§8.3). Diseño: `2026-11-04-alternativa-sencilla-p2-p3.md`.

## 1. Hecho el 2026-11-08 (después de la sonda)

- `PRUEBA-SONDA-01` (id 1794150558452) **retirada sin borrarla**: el panel no tiene la opción «Despublicar»; se apagaron sus interruptores «Estado» y «Bandeja de Entrada» en la lista de la carpeta 20150. Comprobado en «Enviar flujo» (conversación de prueba): ya no aparece y la búsqueda «PRUEBA» no devuelve nada. Se canceló el selector sin enviar.
- **Opciones de la acción OpenAI, observadas** (2026-11-08, borrador `PRUEBA-LECTURA-OPCIONES-IA`, id 1794153050976, en la carpeta 20150; nunca publicado ni enviado; la acción se abrió, se canceló sin guardar y se quitó; el borrador quedó con «Estado» y «Bandeja de Entrada» apagados, comprobado tras recargar):
  - tipo «Generar texto»; **Modelo** con nombres de LucidBot (GPT-6.1 Terra/Sol, GPT-6 Luna/Astra/Sol, GPT-5.6…) y también `GPT-5.4`, `GPT-5.4 mini`, `GPT-5.4 nano`, `GPT-5 nano`, `GPT-4.1`, `GPT-4o`…; **por defecto «GPT-6 Luna»**;
  - «Información de la empresa (Prompt)», «Mensaje de Usuario» **`{{last_input}}` por defecto**, «Guardar respuesta en un campo personalizado»;
  - **«Herramientas de IA» trae `connect_user_to_human` por defecto**: hay que quitarla en todos los flujos de prueba, porque asigna la conversación a asesores;
  - «Recordar conversación» Sí/No (Sí por defecto); **«Maximum number of output tokens»** (8000 por defecto);
  - salidas **«Éxito» y «Fallo»** visibles en el nodo (parte visible de C-7);
  - **no hay** límite de tokens de entrada ni límite de gasto en la acción.
- Al crearse, un flujo nuevo queda con «Estado» y «Bandeja de Entrada» **activados** por defecto: se apagan al crearlo.
- Comprobación de existencia, solo leyendo:
  - **Campos** (`/en/user-custom-fields`): la búsqueda abarca subcarpetas (muestra la ruta de cada coincidencia). «PRUEBA» → sin resultados. Tipos disponibles: Texto, Número, Fecha y Hora. Hay campos de producción con nombres parecidos (`INACTIVIDAD`, `Tipo_Compra`, `Fecha datos guardados`…) que no se tocan.
  - **Etiquetas** (`/en/tags`): no existe `PRUEBA-pendiente-apertura`. Existen las de producción `Prueba001` (512 contactos) y `PruebaLucidSales` (la que consulta «Inicial»); **no se usan ni se modifican**.
  - **Grupos (equipos)**: la bandeja solo lista los 9 equipos de producción («1. PENDIENTE GENERAL» … «4. FUERA DE HORARIO»), sin opción de crear. La creación de equipos no aparece fuera de Ajustes, que está prohibido para agentes (incidente §7.3). **Lo crea Henry.**

## 2. Recursos nuevos (previstos; **todavía no declarados** en la política ni en la 0017)

Según el registro del 2026-11-08, Henry aceptó estos recursos para las pruebas. Esa aceptación **no tiene efecto** hasta que aplique §12: hoy `recursos_sandbox` solo declara la carpeta 20150 y la 0017 no tiene la ampliación, así que `permitir` los bloquea y no se crea ninguno.

Son **recursos de la cuenta**, compartidos con producción aunque lleven prefijo: cualquier flujo puede leerlos o cambiarlos y aparecen en los selectores de los asesores. Se crean dentro de la carpeta 20150 de cada sección solo para ordenarlos.

| Recurso | Tipo en LucidBot | Uso | Lo crea |
|---|---|---|---|
| `PRUEBA-actividad_24h` | campo Número (0/1) | [T]: ≥ 24 h sin actividad | Claude |
| `PRUEBA-fecha_ultima_actividad` | campo Fecha y Hora | [R], «Cerrar» | Claude |
| `PRUEBA-fecha_ultimo_aviso` | campo Fecha y Hora | supresión del aviso M6 durante 6 h | Claude |
| `PRUEBA-tipo_mensaje` | campo Texto | salida de Clasificar (saludo/cierre/peticion) | Claude |
| `PRUEBA-pendiente-apertura` | etiqueta | solicitud pendiente | Claude |
| `PRUEBA-FUERA-DE-HORARIO` | equipo, **sin miembros** | sustituye al grupo 4 | **Henry** (Ajustes) |

Los identificadores se registran en §6 al crearlos. Un equipo sin miembros no demuestra atención humana: solo permite observar la asignación.

## 3. Cómo entra un mensaje en los flujos de prueba (límite del método)

Los flujos de prueba **no se conectan** a la entrada de mensajes. Cada caso se ejecuta así: bot apagado solo para el contacto → Henry envía el mensaje sintético → Claude envía `PRUEBA-P2P3-INICIAL` con «Enviar flujo» → el flujo lee el último mensaje (`{{ai.queued.messages}}` o el campo del sistema del último mensaje).

- Comprobado en la sonda: con el bot apagado no corre ningún flujo de producción, y «Enviar flujo» funciona.
- [Documentado, ficha `4seGJ_-JmoA` 110:30] al enviar a mano un flujo con IA, el bot procesa el último mensaje como si acabara de llegar. **Por comprobar** en el bloque 1.
- **No se puede probar así**: la entrada automática en «Inicial» (C-13) ni los tiempos de agrupación entre mensajes (parte de G3). Quedan **no ejecutados**: necesitarían conectar un flujo a la entrada, que no está autorizado.
- El «horario sintético» se fija con la condición de horario del propio flujo de prueba (franja que incluya o excluya la hora del bloque); no hace falta otro recurso.

## 4. Presupuesto de IA (pendiente de una decisión de Henry)

- **Modelo:** `GPT-5.4 mini`, disponible en el selector y el mismo de producción (`auditorias/2026-11-01-lectura-v1-v6.md:96`). Precio oficial (developers.openai.com/api/docs/pricing, 2026-11-08): 0,75 USD por millón de tokens de entrada y 4,50 USD por millón de salida.
- **Qué permite limitar LucidBot** (observado, §1):
  - **salida**: «Maximum number of output tokens» por acción. Se fija en **300 en Clasificar** y **1 000 en D**. Es un límite duro por llamada; en los modelos con razonamiento el razonamiento cuenta dentro de ese máximo, así que un valor muy bajo puede cortar la respuesta (eso se vería como fallo y se registraría);
  - **entrada**: **no hay límite**. Se acota de forma indirecta: Clasificar con «Recordar conversación = No» (solo instrucción y último mensaje, unos 700 tokens); D necesita memoria, así que su entrada crece con el historial de la conversación de prueba;
  - **llamadas**: no hay límite en la plataforma. Claude las cuenta en «Flujos/Pasos Ejecutados» y para en 100.
- **Conclusión: el gasto es estimado, no garantizado.**
  - Estimación: Clasificar ≈ 700 de entrada y 300 de salida, 0,0019 USD; D ≈ 4 000 y 1 000, 0,0075 USD. Con 50 + 50 llamadas ≈ **0,47 USD**.
  - Caso desfavorable, con un historial de D de 8 000 tokens: 0,0105 USD por llamada de D, ≈ **0,62 USD** en total.
  - El único tope duro de gasto posible está fuera de LucidBot: el límite o la alerta de uso del proyecto en la cuenta de OpenAI, que solo puede configurar Henry. Claude no lo ha visto y no afirma que exista con esa forma.
- **Controles disponibles:** límite de salida por acción; memoria apagada en Clasificar; parada en 100 llamadas o si un caso se repite más de 2 veces; Henry consulta el consumo real en OpenAI al terminar cada bloque.
- Se consume con la misma clave de OpenAI que producción; Claude no la abre ni la muestra. No se usa el agente de producción ni sus funciones, y `connect_user_to_human` se quita de cada acción.

## 5. Bloques

Antes de cada bloque: estado del contacto (bot, archivo, asignación, etiquetas, secuencias, seguimiento) y bot apagado solo para él, comprobado tras recargar (salvo en el bloque B de §11, donde antes de la observación previa no se cambia nada: excepción en §11). Al terminar: restaurar solo lo cambiado, comprobarlo, retirar de «Enviar flujo» los flujos que ya no se usen y registrar. Ante cualquier efecto inesperado, se para y se registra.

| Bloque | Contenido | Requiere | Ejecutable sin asesor |
|---|---|---|---|
| 1. Capacidades sin IA | C-2, C-3, C-13b, lectura del último mensaje al enviar a mano | campos y etiqueta | sí |
| 2. Capacidades con IA | C-4 (salida a `PRUEBA-tipo_mensaje`), C-7 (salida «Fallo» visible y conectable) | presupuesto | sí |
| 3. Casos fuera de horario | G1, G2, G7 (P2-11), G8 | todo lo anterior y el equipo | sí |
| 4. Casos con transferencia | G4 (M4 + transferir a humano + `PRUEBA-FUERA-DE-HORARIO`), C-12 (cliente escribe en modo humano) | equipo | sí (se observa el modo y la asignación, no la atención) |
| 5. Bienvenida | G3 (parcial), G9: P3-14, P3-15, P3-16; G7: P3-09, P3-11 | campos | sí |
| — | **Pendientes de un participante de prueba autorizado:** C-1 (asignada a un asesor), C-5, C-14, G5, G6, G9 P3-20 | asesor de prueba | **no** |
| — | **No ejecutables con este método:** C-13 y el reparto temporal de G3 | entrada conectada | **no** |

## 6. Identificadores creados

Estado según el último registro (2026-11-08; **no se ha vuelto a leer el panel desde entonces**). Todos están en la carpeta de flujos 20150 (`PRUEBAS-P2P3-2026-11`) de la cuenta 1207246.

| Flujo | Id | Publicado | «Estado» / «Bandeja de Entrada» | Uso | Fuente |
|---|---|---|---|---|---|
| `PRUEBA-SONDA-01` | 1794150558452 | sí (no hay «Despublicar») | apagados | sonda de aislamiento; retirado sin borrar | §1 |
| `PRUEBA-LECTURA-OPCIONES-IA` | 1794153050976 | **no** (borrador; nunca enviado) | apagados | lectura de las opciones de la acción OpenAI; sin acción guardada | §1 |
| `PRUEBA-CONDICIONES-01` | 1794156069924 | sí | apagados | condiciones nativas (dos envíos el 2026-11-08) | §10 |
| `PRUEBA-CONDICIONES-01 - copy` | 1794197885407 | **sí** | apagados | medio de observación del bloque B (B-1, B-1′, B-2 a); **nunca enviado** | §13.2 d |

- Un flujo publicado con «Bandeja de Entrada» apagada no aparece en «Enviar flujo», pero sigue existiendo en la cuenta. Ninguno está conectado a entradas, palabras clave, disparadores ni secuencias.
- **No creados:** los campos, la etiqueta y el equipo de §2 (la política solo declara la carpeta; §12 sin aplicar), `PRUEBA-CONDICIONES-02` (variante para B-2 b), `PRUEBA-C2`, `PRUEBA-C3`, `PRUEBA-C13B`, `PRUEBA-P2P3-INICIAL` y `PRUEBA-ENTRADA-MAESTRO`.
- Antes de la próxima sesión se comprueba esta tabla en la lista de la carpeta, solo leyendo.

## 7. Evaluación

Al terminar los bloques, el agente `evaluador-independiente` revisa los resultados observados (`evaluaciones/2026-11-04-alternativa-sencilla/ejecuciones.json` y las capturas), y clasifica cada capacidad y caso como **aprobado**, **fallido** o **no ejecutado**. Las simulaciones locales y la revisión documental no cuentan como prueba del bot.

## 8. Intervención de Henry (una sola vez)

**a) `clientes/mi-futuro/politica.json`, línea 5.** Conserva la entrada actual de la carpeta y añade las demás:

```diff
-  "recursos_sandbox": ["lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11"],
+  "recursos_sandbox": ["lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11", "lucidbot:1207246:campo:PRUEBA-actividad_24h", "lucidbot:1207246:campo:PRUEBA-fecha_ultima_actividad", "lucidbot:1207246:campo:PRUEBA-fecha_ultimo_aviso", "lucidbot:1207246:campo:PRUEBA-tipo_mensaje", "lucidbot:1207246:etiqueta:PRUEBA-pendiente-apertura", "lucidbot:1207246:equipo:PRUEBA-FUERA-DE-HORARIO", "lucidbot:1207246:carpeta:20150:ia:gpt-5.4-mini:max-100-llamadas"],
```

Comprobado sin tocar el archivo, con una copia en memoria y `politica.permitir`: las 8 entradas dan PERMITIDO; la cuenta entera, `PruebaLucidSales`, el equipo «4. FUERA DE HORARIO» y `escritura_externa` siguen BLOQUEADO. La entrada de IA solo registra la autorización: la política **no puede** limitar llamadas ni coste; el tope lo aplica el procedimiento (§4).

**b) Ampliación de la decisión 0017.** Añade al final de `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md`:

```markdown
## Ampliación (2026-11-08, Henry)
Se autorizan, solo para las pruebas de P-2/P-3 en la carpeta 20150, estos recursos nuevos de la cuenta, con prefijo `PRUEBA-` y declarados uno a uno en `recursos_sandbox`: los campos `PRUEBA-actividad_24h` (Número), `PRUEBA-fecha_ultima_actividad` y `PRUEBA-fecha_ultimo_aviso` (Fecha y Hora) y `PRUEBA-tipo_mensaje` (Texto); la etiqueta `PRUEBA-pendiente-apertura`; y el equipo `PRUEBA-FUERA-DE-HORARIO`, sin miembros ni notificaciones a personas, que crea Henry. Son recursos compartidos de la cuenta aunque lleven prefijo. Se autoriza la acción OpenAI con «GPT-5.4 mini» en los flujos de la carpeta, sin la herramienta `connect_user_to_human`, con un máximo de 100 llamadas y de 300 tokens de salida en Clasificar y 1 000 en D. El gasto es estimado (unos 0,47 USD; 0,62 USD en el caso desfavorable) porque LucidBot no limita los tokens de entrada; la política solo registra esta autorización. Siguen excluidos los recursos de producción, el equipo «4. FUERA DE HORARIO», el agente de producción y sus funciones, y cualquier conexión a entradas, palabras clave, disparadores, secuencias o canales. Los casos que necesitan un asesor quedan pendientes hasta disponer de un participante de prueba autorizado. Reversión: se quitan estas entradas; los recursos se dejan de usar y no se borran sin una decisión de Henry.
```

**c) En Ajustes (solo Henry):** crea el equipo `PRUEBA-FUERA-DE-HORARIO` sin miembros. Si el panel pide al menos un miembro o activa avisos, no lo crees y dímelo.

**Respaldo y restauración:** como en `docs/propuestas/2026-11-04-intervencion-henry.md` (respaldo con fecha y hora; comparar con `git diff --no-index` antes de restaurar).

**Comprobar:** `python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox --recurso <cada entrada>`, que debe dar PERMITIDO, y `python herramientas/validar_config.py`.

## 9. Casos pendientes: propuesta (nada conectado)

### 9.1 Intervención de un asesor (C-1, C-5, C-14, G5, G6, P3-20)
- **Participante:** Henry, como asesor, desde su sesión del panel (otro navegador o la app de LucidBot), mientras su WhatsApp hace de cliente. No hace falta crear otro usuario ni hay coste.
- **Qué haría Henry en cada caso** (Claude avisa antes de cada paso y comprueba el estado después):
  - G5: con una espera abierta, «Asignar a mí» y escribir una respuesta corta marcada «[PRUEBA]»;
  - G6 y P3-20: escribir «[PRUEBA] Gracias por su compra» y cerrar la conversación a mano;
  - C-14: escribir como asesor y luego devolver la conversación al bot;
  - C-1: asignarse la conversación para que la condición la distinga del equipo de prueba.
- Claude no hace de asesor: así la intervención humana es real y no la simula el mismo agente que observa.
- Alternativa, si Henry prefiere separar identidades: otro administrador de prueba creado por Henry en Ajustes, solo en `PRUEBA-FUERA-DE-HORARIO`. Debe confirmar en Ajustes si añadir un usuario tiene coste.

### 9.2 Entrada automática y tiempos (C-13, reparto de G3)
- **No existe un mecanismo verificado que limite la entrada automática exclusivamente a tu contacto** sin tocar la entrada de producción:
  - la respuesta por defecto («Inicial») es de toda la cuenta y es producción;
  - las palabras clave y los disparadores son de toda la cuenta; con el bot encendido, el mensaje de Henry también recorrería la entrada de producción;
  - el filtro por etiqueta que ya existe (`PruebaLucidSales` en «Inicial») está dentro de un flujo de producción, que no se puede modificar.
- **Alternativa sin afectar a clientes. Estado: NO autorizada** (la 0017 excluye cualquier conexión a palabras clave; necesita una autorización nueva y concreta de Henry; no se crea ni se conecta nada sin ella):
  - una **palabra clave con un texto que ningún cliente escribiría** (por ejemplo `PRUEBAP2P3-7Q4Z`) conectada a un flujo de la carpeta 20150 cuyo primer paso compruebe que el contacto es el de prueba y, si no, termine sin hacer nada;
  - antes habría que comprobar, solo leyendo, si una palabra clave tiene prioridad sobre la respuesta por defecto. Si no la tiene, el mensaje recorrería también producción y la alternativa se descarta;
  - incluso así prueba la entrada por palabra clave, **no** la de «Inicial». C-13 seguiría sin demostrarse para «Inicial».
- **Si no se autoriza:** C-13 y el reparto temporal de G3 quedan **no ejecutados**, y P-2/P-3 **no se declara terminado**. Solo podrá activarse para clientes tras una decisión expresa de Henry que acepte ese riesgo, o tras probarlo en una entrada real.

**Estudio de solo lectura de la prioridad de las palabras clave (2026-11-08; no se creó ni se conectó nada):**
- [Visto en video] En Ajustes > General, el «Flujo de respaldo» se describe así: «Si el mensaje del usuario no coincide con ninguna palabra clave y la IA falla, se activará este flujo» (`conocimiento/lucidbot/videos/fichas/2026-10-25-9MhYFoERYWc.md`, revisión visual 04:30). Según ese texto, el orden es **palabra clave → IA → respaldo**.
- [Leído en la cuenta, 2026-11-01] El respaldo de Mi Futuro es «Inicial» (Mi Futuro v3) y ya existe una palabra clave de producción («MifuturoV2») que apunta a otro flujo (`auditorias/2026-11-01-lectura-v1-v6.md:35`, `:81`).
- [Visto en video] Los disparadores no tienen un evento de «mensaje recibido» (`fichas/2026-10-25-LGwaZCXByN0.md`, revisión visual 2:15-2:20): no sirven para la entrada automática.
- **Consecuencia:** es plausible que una palabra clave de prueba tenga prioridad sobre «Inicial», pero **no está comprobado en esta cuenta**. No sustituye la prueba de «Inicial», que es la entrada real de los clientes. Esta alternativa queda como propuesta: no se crea ni se conecta nada.
- Otra vía vista en un video, también sin comprobar: un **Webchat** propio con su interruptor «Activo» (Ajustes > Canales; `fichas/2026-10-25-druHoS6jJaY.md`, 06:28). Ajustes es zona de Henry, y no se sabe si el respaldo de la cuenta se aplicaría también a ese canal.
- Las condiciones «Conversación transferida a humano» e «Interactuado en las últimas 24h», vistas en `fichas/2026-10-25-stHD9yO6cgA.md` (25:03), se comprobaron en la carpeta 20150 el 2026-11-08, sin consumir IA (§10). Lo que cubren y lo que no (media C-1; no sustituyen al campo `actividad_24h`), en §10 y §13.

### 9.3 Criterio de cierre
El envío manual prueba partes del flujo (lógica, IA, campos, etiqueta, equipo), **no** la entrada automática ni el comportamiento completo del chatbot. P-2/P-3 no se declara terminado mientras C-13, los tiempos y los casos con asesor estén pendientes.

## 10. Condiciones nativas probadas en la cuenta (2026-11-08) y simplificación

**Ejecutado** (sin IA ni recursos nuevos; `evaluaciones/2026-11-04-alternativa-sencilla/ejecuciones.json`, `condiciones_nativas`):
- `PRUEBA-CONDICIONES-01` (id 1794156069924) en la carpeta 20150, enviado con «Enviar flujo» al contacto de prueba en dos escenarios:
  - bot activo: «humano = NO», «24h = SÍ»;
  - bot apagado solo para el contacto: «humano = SÍ», «24h = SÍ».
- Restaurado y comprobado: bot activo, archivada, sin asignar. Sin ejecuciones de producción. El flujo quedó apagado y fuera de «Enviar flujo».

**Qué demuestra y qué no:**
- «Conversación transferida a humano» **existe y refleja el modo humano** de la conversación. **Cubre la primera mitad de C-1.** No distingue si la conversación está asignada a un asesor o a un grupo: esa mitad, y el caso de un asesor que toma la conversación sin cambiar el modo, siguen pendientes (§9.1).
- «Interactuado en las últimas 24h» **existe** y dio SÍ con un mensaje del cliente de hace 1 h 30 min. **No equivale** todavía a nuestra regla de bienvenida:
  - nuestra regla (`actividad_24h`, [T] en §2.1 del diseño) mide 24 h desde la última actividad **del cliente o del asesor** (mensaje del cliente; mensaje o cierre del asesor, que en el diseño solo se registraría al cerrar: S9, L1 y L2; nada de esto está construido), **sin contar** los envíos automáticos del bot, de flujos o de secuencias (§13.2 a), y se evalúa **antes** de registrar el mensaje que acaba de entrar;
  - no sabemos si la condición nativa cuenta solo los mensajes del cliente, también los salientes o los del asesor, ni si cuenta el mensaje que acaba de llegar. Si lo cuenta, al entrar un mensaje siempre daría SÍ y no serviría para decidir la bienvenida.
  - **Prueba que lo decide:** corregida el 2026-11-08 (§13.2). El diseño anterior, en el que Henry escribía antes de consultar la condición, **se elimina**, porque ese mensaje altera el estado que se quiere medir. Aunque la condición nativa resulte coincidir, solo podría sustituir al campo propio con las tres pruebas de §13.2 b), una de ellas en la entrada automática (C-13), que no está autorizada.

**Simplificación del diseño (conserva los requisitos):**
- **Etiqueta `atencion-humana` de L3: decisión aplazada** (corregido el 2026-11-08, §13.1). La condición nativa detecta el **modo humano** (bot apagado), pero [H] pregunta por la **atención humana en curso**, que no es lo mismo. La etiqueta solo se elimina si se demuestra que basta el modo humano para [H], o si [H] se redefine con aprobación de Henry. Sigue sin detectarse que un asesor escriba sin cambiar el modo (L3, sin cambios).
- **Se mantienen** `PRUEBA-actividad_24h` y `fecha_ultima_actividad`, que son los previstos para implementar la regla aprobada (aproximación para el asesor y sin probar; §13.2 a). Solo se sustituirían por la condición nativa con las tres pruebas de §13.2 b).
- Se mantienen `fecha_ultimo_aviso` (supresión de 6 h, que la condición nativa no cubre), `tipo_mensaje` (necesita IA) y `pendiente-apertura`.

**C-2, C-3 y C-13b:** necesitan un campo de fecha y la etiqueta de prueba, que la política todavía no permite (solo está declarada la carpeta). Los flujos están diseñados (§11, bloque C); se construyen y ejecutan cuando Henry aplique la intervención única (§12).

## 11. Guion de sesión con Henry (un solo encuentro; nada se envía en su nombre)

Reglas para todos los bloques: antes de cada bloque, estado del contacto y bot apagado solo para él, comprobado tras recargar. Henry escribe **solo texto** por WhatsApp; ninguna llamada. Al terminar cada bloque se restaura solo lo cambiado y se registra. Si aparece cualquier efecto inesperado, se para.

**Excepción para el bloque B:** antes de la observación del estado previo (B-1 o B-1′) **no se cambia nada** en el contacto: ni se apaga el bot, ni se archiva, asigna o etiqueta. El estado solo se lee. No se sabe si un cambio hecho desde el panel cuenta como interacción; hecho después de E, contaminaría la observación. El envío de B-1 se hace con el bot como esté (el 2026-11-08, con el bot activo, «Enviar flujo» no produjo ejecuciones de producción, §10). El bot se apaga después, en el paso B-2 a (§13.2 d).

**Bloque A: asesor de prueba** (sin recursos nuevos; Henry desde su sesión del panel en otro navegador o en la app, y su WhatsApp como cliente):
1. Henry (cliente) escribe «PRUEBA A1 hola». Claude envía `PRUEBA-CONDICIONES-01` (bot apagado): se espera «humano = SÍ».
2. Henry (asesor) usa «Asignar a mí» en la conversación. Claude envía otra vez el flujo: se observa si «humano» cambia; con eso se ve si la asignación altera el modo (parte de C-1).
3. Henry (asesor) escribe «[PRUEBA] respuesta del asesor» y cierra la conversación a mano. Claude registra qué cambia en el panel (modo, archivo, asignación, ejecuciones). Prepara C-5 y P3-20: los completa el bloque D, con los campos.
4. Henry (asesor) devuelve la conversación al bot (C-14, parte visible).
5. Restauración: desasignar si no lo estaba, bot como estaba, archivar.

**Bloque B: qué actividad cuenta en «Interactuado en las últimas 24h»** (corregido el 2026-11-08 por Henry: **no** se escribe «PRUEBA B1» antes de consultar la condición). Diseño completo, horas y limitaciones en §13.2; resumen: B-1 o B-1′, el estado previo, sin mensaje nuevo y con una sola observación de un estado limpio por ciclo (única excepción: B-1′ seguido de B-1, que hoy es el único camino); B-2, el estado posterior, solo tras un B-1 con «NO», con un control del apagado del bot (B-2 a) antes del mensaje de Henry y con una variante del flujo que evalúa la condición antes de enviar nada (B-2 b); B-3, el mensaje del asesor (no el cierre ni la devolución). Antes de la observación previa no se cambia nada en el contacto. Los momentos válidos se calculan en hora de Bogotá desde la actividad observada; no hay fecha fija. La regla de bienvenida **no se aprueba** con el bloque B.

**Bloque C: C-2, C-3 y C-13b** (cuando la política declare los recursos; no necesita mensajes de Henry si la ventana de 24 h está abierta; si está cerrada, Henry escribe una vez):
- C-3: flujo `PRUEBA-C3`: «Establecer campo» `PRUEBA-fecha_ultima_actividad` = fecha y hora actuales → mensaje con el valor.
- C-2: flujo `PRUEBA-C2`: condición sobre `PRUEBA-fecha_ultima_actividad` (hace más de 24 h / menos de 6 h) con valores fijados a mano en el contacto de prueba, uno por envío → mensaje con el resultado.
- C-13b: flujo `PRUEBA-C13B`: añadir `PRUEBA-pendiente-apertura` → mensaje → quitarla → mensaje; se comprueba la etiqueta en el panel después de cada paso.
- Restauración: vaciar los campos de prueba del contacto y quitar la etiqueta de prueba.

**Bloque D: casos con asesor que dependen de campos o IA** (G5, G6, P3-20 completos, G4 y G1-G9): pendientes de los recursos (§12) y, los que usan Clasificar o D, de la decisión de Henry sobre la IA.

**Fuera del guion:** C-13 (entrada automática por «Inicial») y los tiempos de G3 no se pueden probar con envío manual (§9.2).

## 12. Intervención única de Henry, versión sin IA (sustituye a §8 para esta fase)

**a) `clientes/mi-futuro/politica.json`, línea 5** (conserva la carpeta; no incluye IA):
```
  "recursos_sandbox": ["lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11", "lucidbot:1207246:campo:PRUEBA-actividad_24h", "lucidbot:1207246:campo:PRUEBA-fecha_ultima_actividad", "lucidbot:1207246:campo:PRUEBA-fecha_ultimo_aviso", "lucidbot:1207246:campo:PRUEBA-tipo_mensaje", "lucidbot:1207246:etiqueta:PRUEBA-pendiente-apertura", "lucidbot:1207246:equipo:PRUEBA-FUERA-DE-HORARIO"],
```

**b) Al final de `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md`:**
```markdown

## Ampliación (2026-11-08, Henry)
Se autorizan, solo para las pruebas de P-2/P-3 en la carpeta 20150, estos recursos nuevos de la cuenta, con prefijo `PRUEBA-` y declarados uno a uno en `recursos_sandbox`: los campos `PRUEBA-actividad_24h` (Número), `PRUEBA-fecha_ultima_actividad` y `PRUEBA-fecha_ultimo_aviso` (Fecha y Hora) y `PRUEBA-tipo_mensaje` (Texto); la etiqueta `PRUEBA-pendiente-apertura`; y el equipo `PRUEBA-FUERA-DE-HORARIO`, sin miembros ni notificaciones a personas, que crea Henry. Son recursos compartidos de la cuenta aunque lleven prefijo. Esta ampliación no autoriza acciones de IA: el consumo de IA queda pendiente de una decisión aparte de Henry sobre el presupuesto. Siguen excluidos los recursos de producción, el equipo «4. FUERA DE HORARIO», el agente de producción y sus funciones, y cualquier conexión a entradas, palabras clave, disparadores, secuencias o canales. Los casos que necesitan un asesor se ejecutan con Henry como asesor de prueba desde su sesión del panel. Reversión: se quitan estas entradas; los recursos se dejan de usar y no se borran sin una decisión de Henry.
```

**c) Equipo vacío (Ajustes, solo Henry):** Ajustes > Administradores > «Equipos de bandeja de entrada» > «Gestionar» > «Crear Nuevo». Esta ruta está en el texto de la lección del Toolbox de Skool «Cómo crear un Equipo de bandeja de entrada». Según los fotogramas del video revisados el 2026-11-08 (de 0:09 a 0:33), la ventana solo pide «Nombre» y «Miembros del equipo». Nombre `PRUEBA-FUERA-DE-HORARIO`; **ningún miembro**; sin asignación automática ni notificaciones. Si exige un miembro, o si aparecen avisos que no se pueden desactivar, no se crea y Henry avisa. **Comprobación (corregida el 2026-11-08): tener 0 conversaciones no demuestra que no haya miembros ni notificaciones.** La verificación se hace en la configuración del equipo y la **confirma Henry**, porque Ajustes está fuera del alcance de Claude:
  1. con la flecha desplegable del equipo, la lista de miembros aparece vacía;
  2. ni el equipo ni la cuenta tienen notificaciones configuradas para él;
  3. el equipo no se usa en ninguna asignación automática (Round Robin) de producción.
  - Henry registra su confirmación en el chat. Hasta entonces, el equipo no se usa.
  - Claude **no abre** el selector «Asignar conversación» del contacto de prueba para buscar el equipo (corregido el 2026-11-15): no es prueba de nada de lo anterior, un clic equivocado asignaría la conversación y cualquier cambio añadiría actividad al contacto en medio de un ciclo del bloque B. Basta la confirmación de Henry.

## 13. Precisiones del 2026-11-08 (tarde): modo humano, 24 h, entrada automática y Webchat

### 13.1 Modo humano no es «un asesor atiende»
- «Conversación transferida a humano» = SÍ demuestra solo que el **bot está apagado** en esa conversación (comprobado, §10). **No** demuestra que un asesor la tenga asignada, la haya leído ni esté respondiendo.
- En el diseño, «modo humano» y «asesor atendiendo» son estados distintos:
  - modo humano: se lee con la condición nativa;
  - asesor atendiendo: solo se acepta con evidencia de asignación a una persona o de un mensaje saliente del asesor. Todavía no hay una condición comprobada para eso (bloque A, §11).
- Mientras no se compruebe, ninguna regla del diseño puede suponer que «humano = SÍ» implica atención real. Si el bot está apagado y nadie atiende, el caso es «pendiente sin atender» y sigue las reglas de pendientes (P3), no las de atención humana.

### 13.2 Regla de bienvenida frente a la condición nativa de 24 h (corregido el 2026-11-08)
**Zona horaria:** `America/Bogota` (UTC-5), la del perfil del cliente. Todas las horas de este documento y del registro de pruebas están en esa zona.

**a) Requisito aprobado (no cambia):** la bienvenida depende de la **actividad del cliente o del asesor**, medida antes del mensaje que acaba de entrar (diseño de 2026-11-04, §2.1, [T] antes de [R]; S9; L1 y L2).
- Reinician el plazo: un mensaje del cliente y la actividad del asesor (su mensaje o el cierre, registrado en S9; L1 y L2 recogen la aproximación).
- **No** lo reinician los envíos automáticos del bot, de flujos, de secuencias ni los envíos de prueba `[PRUEBA]`.
- El requisito **se implementa** con el campo propio `fecha_ultima_actividad`: lo escribe [R] solo en esas actividades, y [T] lo lee antes. **No se adapta el requisito a lo que mida la condición nativa.** Dos reservas (corregido el 2026-11-15):
  - es una **aproximación** para la actividad del asesor: sus mensajes no pasan por ningún flujo y solo se registra el cierre (L1, L2), así que un cierre tardío retrasa la bienvenida y una conversación sin cerrar no registra nada;
  - **no está probado**: escribir y comparar el campo son las capacidades C-3 y C-2, sin ejecutar. Hasta entonces el requisito está diseñado, no cumplido.

**b) Condición nativa «Interactuado en las últimas 24h»:** es una herramienta que se estudia, no el requisito. Solo podría sustituir al campo propio si se demuestran las tres cosas siguientes:
1. que cuenta los mensajes del cliente;
2. que cuenta la actividad del asesor y no los envíos automáticos del bot (respuestas de flujos que entran solos y secuencias; el bloque B solo puede observar envíos **manuales** de flujo, así que esto necesita además una observación en la entrada automática);
3. que, **en la entrada automática**, se evalúa sin contar el mensaje que acaba de llegar.

Si falta cualquiera de las tres, se sigue con el campo propio. **La bienvenida no se aprueba con el resultado de esta prueba**: se aprueba con los casos C-2/C-3 (bloque C) y con la entrada automática (C-13).

**c) Actividad observada en el contacto de prueba** (panel, 2026-11-08 23:20; la intención era solo leer, pero en esa sesión se abrió por error la conversación de otro contacto: `informes/2026-11-15-incidencia-conversacion-ajena.md`):
- Último mensaje del cliente: **2026-11-08 10:16** («PRUEBA sonda 1»).
- Envíos de flujos de prueba: 10:18:09, 11:45:13 y 11:46:17. Constan en «Flujos/Pasos Ejecutados», tres entradas por envío, con nombre «-».
- Actividad de asesor: ninguna.
- Para el requisito (a), la última actividad relevante es la de las 10:16. Para la condición nativa, cuyo alcance se desconoce, la última actividad de cualquier tipo es la de las 11:46:17.

**d) Comprobación corregida** (Henry no escribe antes de la consulta del estado previo):
- **Medio de observación sin mensajes entregados:** con la ventana de 24 h cerrada, WhatsApp no entrega mensajes libres, así que la lectura no puede depender de recibir el texto. Se usa `PRUEBA-CONDICIONES-01 - copy` (id 1794197885407, carpeta 20150, publicado, Estado y Bandeja apagados), creado el 2026-11-08: igual que `-01`, pero la rama «NO» de la condición de 24 h ejecuta **dos** pasos (#4 y #5) y la rama «SÍ» uno (#3).
  - Lectura: en «Flujos/Pasos Ejecutados» del contacto, un envío **debería dejar** 3 entradas si «SÍ» y 4 si «NO». Es lo previsto por el número de pasos (los envíos de `-01` dejaron 3); **la copia nunca se ha enviado**, así que el recuento se confirma en su primer uso, y si no es 3 ni 4 la observación se anota como no interpretable. Además se mira el «Registro de errores».
  - **Entregado o no entregado:** con la ventana de 24 h de WhatsApp cerrada, los mensajes del flujo no llegan al cliente; con la ventana abierta, sí. Son dos clases de envío distintas y cada observación anota a cuál pertenece.
  - Antes de cada envío se enciende «Bandeja de Entrada» del flujo, para que aparezca en «Enviar flujo», y se apaga al terminar.
  - **No está comprobado** que el panel registre los pasos de un envío hecho con la ventana cerrada.
- **El propio envío de observación es actividad del bot.** Si la condición nativa cuenta los envíos del bot, cada observación reinicia su contador. Por eso:
  - un **ciclo** empieza con una actividad del cliente o del asesor (A) y termina con la siguiente. En cada ciclo se hace **una sola** observación de un estado previo **limpio** (B-1′, o B-1 directo). **Única excepción:** la secuencia B-1′ → B-1 descrita abajo, porque ese B-1 no observa un estado limpio: mide a propósito el efecto del envío de B-1′;
  - después de cualquier envío de observación, la siguiente observación del estado previo **sin envíos recientes** (B-1′) espera 24 h desde ese envío, salvo que B-1 haya demostrado que los envíos manuales de flujo no cuentan (las observaciones son envíos de ese tipo);
  - lo mismo vale para la alternativa con campo, porque no se sabe si un flujo sin mensajes cuenta como interacción.
- **Momento válido (siempre en hora de Bogotá):** justo antes de cada paso, Claude lee en el panel, solo de esta conversación, la hora del último mensaje del cliente, la de la última actividad de asesor y la del último envío del bot o de un flujo (en «Flujos/Pasos Ejecutados»). Llamamos:
  - **A** = la más reciente entre la última actividad del cliente y la del asesor;
  - **E** = el último envío del bot o de un flujo.
  - Las horas se calculan con lo que se lee; no hay ninguna fecha fija. Cualquier actividad nueva obliga a recalcularlas.
- **B-1, estado previo y envíos del bot:** solo es válido si A + 24 h < ahora < E + 24 h, y no hay nada después de E.
  - Claude envía la copia sin que nadie escriba.
  - «NO» → la condición no cuenta los envíos **manuales** de flujo («Enviar flujo»), que es lo único que hay en E. Es el estado previo esperado para un cliente que vuelve. **No se generaliza** a los envíos automáticos del bot (flujos que entran solos, secuencias): esos quedan **sin demostrar**, porque con este método no se pueden provocar.
  - «SÍ» → cuenta los envíos manuales de flujo (u otra actividad no identificada) y **no mide la regla aprobada**.
  - Si no hay ningún momento válido porque E es anterior a A, B-1 no puede hacerse en ese ciclo. Se espera a que haya una actividad del cliente seguida de un envío del bot; esos envíos los hacen otros pasos autorizados, nunca uno añadido solo para provocarla.
- **B-1′, estado previo sin envíos recientes**, alternativa a B-1 cuando ahora > máx(A, E) + 24 h: una observación. Se espera «NO». «SÍ» indicaría que cuenta algo más antiguo o desconocido: **se para ahí** (ni B-1 ni B-2 en ese ciclo), la condición nativa queda descartada para la bienvenida mientras no se explique y se sigue con el campo propio.
  - B-1′ **no dice nada sobre los envíos**: no hay ninguno dentro de las 24 h. Su propio envío pasa a ser el nuevo E, y **B-2 no se hace a continuación**. Lo que sí permite, solo tras un «NO», es un B-1 en el mismo ciclo (la excepción de arriba): como A + 24 h ya pasó, una segunda observación antes de (nuevo E) + 24 h cumple la condición de B-1. Hoy es el único camino, porque el momento de un B-1 directo sobre los envíos del 2026-11-08 ya pasó.
  - **Alcance de ese B-1:** su E es el envío de B-1′, hecho con la ventana cerrada, es decir, **no entregado**. Un «NO» demuestra solo que no cuentan los envíos manuales **no entregados**. Los envíos manuales **entregados** quedan sin demostrar; para ellos haría falta un B-1 directo: actividad del cliente, envío con la ventana abierta y una observación entre A + 24 h y E + 24 h.
- **B-2, estado posterior** (corregido el 2026-11-15): **solo después de un B-1 con «NO»**, que es lo único que demuestra que las observaciones hechas con la ventana cerrada no cuentan. Nunca directamente después de B-1′.
  - **B-2 a, control del cambio de modo:** Claude apaga el bot solo para el contacto (hace falta antes de que Henry escriba, para que no corra producción) y envía la copia. «NO» → apagar el bot no cuenta. «SÍ» → cuenta; B-2 b no es interpretable y se para ahí.
  - **B-2 b:** Henry escribe una vez «PRUEBA B2» y Claude envía la copia.
  - **Confusión que hay que aislar en B-2 b:** al escribir Henry se abre la ventana, y la copia actual entrega dos mensajes **antes** de llegar a la condición de 24 h. Un «SÍ» podría deberse a esos mensajes entregados y no al del cliente. Por eso B-2 b **no se hace con la copia actual**, sino con una variante en la que la condición de 24 h es el **primer paso** y los mensajes van después (`PRUEBA-CONDICIONES-02`, en la carpeta 20150; **no creada**; se crea y se revisa antes de la sesión). El envío de B-2 a, anterior al mensaje de Henry, se hace con la ventana cerrada: es de la clase que B-1 ya descartó.
  - Con esa variante, «SÍ» en B-2 b, con «NO» en B-1 y en B-2 a, solo demuestra que el mensaje del cliente cuenta **una vez registrado**. Con la copia actual, el «SÍ» **no sería concluyente**.
  - «NO» en B-2 b → la condición no cuenta un mensaje del cliente recién registrado (o tarda en reflejarlo): no sirve para la regla. Se anota la hora y **no se repite** la observación en ese ciclo.
  - **Limitación:** con «Enviar flujo», la consulta siempre ocurre después del mensaje. No se puede observar qué ve la entrada automática en el instante de entrar; eso solo lo mostraría C-13 (§13.3), que **no está autorizado**.
- **B-3, mensaje del asesor**, en otro ciclo y solo si B-1 demostró que los envíos manuales de flujo no cuentan:
  1. Mensaje de Henry como cliente a la hora T.
  2. **Solo un mensaje** de Henry como asesor a la hora T + 2 h como mínimo. En ese paso no asigna, no cierra y no devuelve la conversación al bot; si el panel hace alguna de esas cosas por su cuenta al escribir, se anota y el resultado deja de atribuirse al mensaje.
  3. Una observación con T + 24 h < ahora < (mensaje del asesor) + 24 h, sin nada nuevo.
  - «SÍ» → cuenta el **mensaje** del asesor. «NO» → no lo cuenta.
  - **No cubre el cierre ni la devolución al bot**, que son actividades distintas (el cierre es justo la que registra S9). Cada una necesitaría su propio ciclo con esa única acción en el paso 2; mientras no se hagan, quedan **sin demostrar** para la condición nativa.
  - El bloque A **no** sirve como pasos 1 y 2 de B-3: incluye envíos de flujo, «Asignar a mí» y un cierre a mano, que B-3 excluye. Se hace **después** de la observación de B-3, o en otro ciclo. Las horas se recalculan desde lo que se observe.
- **Si LucidBot no permite observar el estado previo** (sin entradas en «Flujos/Pasos Ejecutados» o solo con un error):
  - el comportamiento de la condición nativa queda **sin demostrar** y la regla sigue implementándose con el campo propio, con las reservas de (a): aproximación y sin probar hasta C-2/C-3;
  - la alternativa es un flujo de la carpeta 20150 que, según la condición, solo **establece** `PRUEBA-actividad_24h` = 1 o 0, sin enviar nada, cuando Henry aplique la intervención (§12). El valor se lee en la ficha del contacto, con las mismas reglas de momento válido.
- **Estado del requisito:** la regla de bienvenida (a) **no está aprobada**. Se demuestra con los casos C-2/C-3 sobre el campo propio (bloque C) y, para la entrada real, con C-13. Ningún resultado de B la aprueba.

### 13.3 Entrada automática (C-13): forma acotada de comprobarla
**Estado: propuesta separada, NO autorizada** (Henry, 2026-11-08: no se sustituye todavía el flujo de respaldo de producción). Se continúa con los casos manuales autorizados. No se cierra C-13 aceptando el riesgo sin más. Hay una forma acotada, vista en el Toolbox de Skool (L7 «Flujo de pruebas», revisión parcial con subtítulos, nota fuera de Git): un **flujo maestro de desvío** puesto como «Flujo de respaldo».
- **Diseño** (en la carpeta 20150, **sin IA** en la rama de prueba):
  - `PRUEBA-ENTRADA-MAESTRO`: primer ítem, una Condición «número de teléfono = contacto de prueba» (o la etiqueta de prueba, si está autorizada);
  - si se cumple, un flujo `[PRUEBA]` que solo envía un mensaje y registra la hora;
  - si no se cumple, «Iniciar flujo» → **«Inicial»**, sin cambios.
- **Prueba:**
  1. Antes del cambio, enviar a mano el flujo maestro al contacto de prueba (rama de prueba) y revisarlo en el editor.
  2. Henry cambia en Ajustes > General el «Flujo de respaldo» de «Inicial» a `PRUEBA-ENTRADA-MAESTRO`. Ajustes es solo de Henry.
  3. Henry escribe un texto que no sea palabra clave. Se comprueba que entró la rama de prueba sin envío manual: eso es C-13.
  4. Henry devuelve el respaldo a «Inicial» y se comprueba tras recargar.
  - Ventana máxima de 15 min, en horas de poco tráfico, con Henry presente.
- **Qué demuestra:** la entrada automática real por el respaldo para el contacto de prueba. **No** demuestra que la rama «no» se comporte igual que «Inicial» directo para los clientes. Por ejemplo, no se sabe si `{{last_input}}` llega igual por «Iniciar flujo».
- **Riesgos:**
  - durante la ventana **todos los clientes** pasan por el flujo maestro;
  - si la condición o el «Iniciar flujo» fallan, un cliente puede quedarse sin respuesta;
  - es un cambio de la entrada de producción, aunque sea temporal.
- **Comprobar la rama «no»** exigiría ejecutar «Inicial» con un contacto que no sea el de prueba, o con una copia del maestro con otra condición enviada al contacto de prueba. Eso consume la IA de producción de «Inicial» y, por tanto, depende de la decisión de Henry sobre la IA.
- **Autorización que necesitaría** (nada de esto está autorizado ni se ha hecho):
  - ampliar la 0017 para permitir, una vez, el cambio temporal del «Flujo de respaldo» de la cuenta, hecho por Henry, con ventana, reversión y criterio de parada;
  - declarar `PRUEBA-ENTRADA-MAESTRO` y el flujo de prueba en `recursos_sandbox`;
  - fijar la fecha y hora de la ventana;
  - decidir si se acepta probar la rama «no» con IA de producción o se deja sin probar.
- **Alternativa más débil**, ya descrita en §9.2: una palabra clave única. Prueba la entrada por palabra clave, no por «Inicial».

### 13.4 Webchat (Reportes > «Probar ahora»): inspección de solo lectura (2026-11-08)
**Cómo se hizo:** se abrió solo la página de Reportes (`/en/dashboard?acc=1207246`); no se abrió Ajustes ni se inició ninguna conversación.
- **Cuenta:** la tarjeta Webchat apunta a `/webchat/?p=1207246`, es decir, al canal webchat **de la cuenta de producción 1207246**. No es una cuenta ni un bot aparte.
- **Agente y flujo:** el enlace no permite elegir flujo ni agente. Según la documentación y los videos (artículo 9508895; ficha `9MhYFoERYWc` 09:43; Toolbox L7), el webchat recibe el **flujo de respaldo de la cuenta («Inicial»)**, las palabras clave y la IA configurada en Ajustes, igual que WhatsApp. Esto no se ha comprobado en Ajustes, que es zona de Henry.
- **Contactos y conversaciones reales:** en el Toolbox (L57, revisión parcial, 0:49), una prueba de Webchat crea en la bandeja un contacto «Guest NNNNN» con su conversación y el bot activo. En esta cuenta crearía un **contacto real** en los 6.693 de la cuenta, contaría en las métricas de Reportes y ejecutaría la entrada de producción.
- **Flujo de la carpeta 20150:** no se puede elegir desde el webchat. Solo podría enviarse a mano con «Enviar flujo» al contacto Guest, igual que con WhatsApp. Si el respaldo es el flujo maestro de §13.3, la condición «canal actual = Webchat» lo desviaría, pero eso es el mismo cambio de producción.
- **Herramientas, asignaciones e integraciones:** al ejecutar «Inicial», el webchat activaría lo mismo que con un cliente: el agente de OpenAI con la clave de producción (y `connect_user_to_human`, que puede asignar a asesores reales), las etiquetas, el CRM y las integraciones del flujo. **No es un entorno aislado.**
- **Conclusión:** no sirve como sandbox. No resuelve C-13 para WhatsApp, porque es otro canal, sin ventana de 24 h ni plantillas. Su único uso posible sería un segundo contacto sintético, y abrirlo ya ejecutaría producción e IA. Por eso **no se abre** sin una autorización expresa y sin la decisión sobre la IA.
