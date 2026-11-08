# P-2/P-3 en la carpeta 20150: recursos, presupuesto de IA y plan de bloques (2026-11-08)

> Estado: **preparado**. Nada de esto está construido ni ejecutado salvo lo que se indica en §1. Ficha de la prueba y antecedentes: `2026-11-04-pruebas-carpeta-cuenta-real.md` (§8.1-§8.3). Diseño: `2026-11-04-alternativa-sencilla-p2-p3.md`.

## 1. Hecho el 2026-11-08 (después de la sonda)

- `PRUEBA-SONDA-01` (id 1794150558452) **retirada sin borrarla**: el panel no tiene la opción «Despublicar»; se apagaron sus interruptores «Estado» y «Bandeja de Entrada» en la lista de la carpeta 20150. Comprobado en «Enviar flujo» (conversación de prueba): ya no aparece y la búsqueda «PRUEBA» no devuelve nada. Se canceló el selector sin enviar.
- Comprobación de existencia, solo leyendo:
  - **Campos** (`/en/user-custom-fields`): la búsqueda abarca subcarpetas (muestra la ruta de cada coincidencia). «PRUEBA» → sin resultados. Tipos disponibles: Texto, Número, Fecha y Hora. Hay campos de producción con nombres parecidos (`INACTIVIDAD`, `Tipo_Compra`, `Fecha datos guardados`…) que no se tocan.
  - **Etiquetas** (`/en/tags`): no existe `PRUEBA-pendiente-apertura`. Existen las de producción `Prueba001` (512 contactos) y `PruebaLucidSales` (la que consulta «Inicial»); **no se usan ni se modifican**.
  - **Grupos (equipos)**: la bandeja solo lista los 9 equipos de producción («1. PENDIENTE GENERAL» … «4. FUERA DE HORARIO»), sin opción de crear. La creación de equipos no aparece fuera de Ajustes, que está prohibido para agentes (incidente §7.3). **Lo crea Henry.**

## 2. Recursos nuevos (autorizados por Henry el 2026-11-08)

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

## 4. Presupuesto de IA (pendiente de aprobación de Henry)

- **Modelo:** `gpt-5.4-mini`, el mismo de las acciones OpenAI de producción (`auditorias/2026-11-01-lectura-v1-v6.md:96`), para que el resultado sea representativo.
- **Precio oficial** (developers.openai.com/api/docs/pricing, consultado el 2026-11-08): 0,75 USD por millón de tokens de entrada; 4,50 USD por millón de salida.
- **Llamadas:** Clasificar (C) como máximo 1 por mensaje y D como máximo 1 por mensaje con petición. Unos 40 mensajes entre G1-G9 y C-4/C-7. **Tope: 100 llamadas.**
- **Tokens supuestos por llamada:** D 3 800 de entrada (instrucción de unos 12 000 caracteres más los mensajes) y 1 500 de salida, contando el razonamiento; C 600 y 500.
- **Coste estimado:** D ≈ 0,0096 USD y C ≈ 0,0027 USD por llamada; 50 + 50 llamadas ≈ **0,62 USD**. **Techo propuesto: 1,50 USD**, con más del doble de margen.
- **Corte:** Claude cuenta las ejecuciones de las acciones OpenAI en «Flujos/Pasos Ejecutados» y para al llegar a 100 o si una prueba se repite más de 2 veces. El consumo real solo lo ve Henry en la facturación de OpenAI.
- Se consume con **la misma clave de OpenAI que producción** (Ajustes > Integraciones; Claude no la abre ni la muestra). No se usa el agente de producción ni sus funciones.

## 5. Bloques

Antes de cada bloque: estado del contacto (bot, archivo, asignación, etiquetas, secuencias, seguimiento) y bot apagado solo para él, comprobado tras recargar. Al terminar: restaurar solo lo cambiado, comprobarlo, retirar de «Enviar flujo» los flujos que ya no se usen y registrar. Ante cualquier efecto inesperado, se para y se registra.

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

(vacío hasta que se creen)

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
Se autorizan, solo para las pruebas de P-2/P-3 en la carpeta 20150, estos recursos nuevos de la cuenta, con prefijo `PRUEBA-` y declarados uno a uno en `recursos_sandbox`: los campos `PRUEBA-actividad_24h` (Número), `PRUEBA-fecha_ultima_actividad` y `PRUEBA-fecha_ultimo_aviso` (Fecha y Hora) y `PRUEBA-tipo_mensaje` (Texto); la etiqueta `PRUEBA-pendiente-apertura`; y el equipo `PRUEBA-FUERA-DE-HORARIO`, sin miembros ni notificaciones a personas, que crea Henry. Son recursos compartidos de la cuenta aunque lleven prefijo. Se autoriza la acción OpenAI con `gpt-5.4-mini` en los flujos de la carpeta, con un tope de 100 llamadas y 1,50 USD aprobado por Henry; la política solo registra esta autorización. Siguen excluidos los recursos de producción, el equipo «4. FUERA DE HORARIO», el agente de producción y sus funciones, y cualquier conexión a entradas, palabras clave, disparadores, secuencias o canales. Los casos que necesitan un asesor quedan pendientes hasta disponer de un participante de prueba autorizado. Reversión: se quitan estas entradas; los recursos se dejan de usar y no se borran sin una decisión de Henry.
```

**c) En Ajustes (solo Henry):** crea el equipo `PRUEBA-FUERA-DE-HORARIO` sin miembros. Si el panel pide al menos un miembro o activa avisos, no lo crees y dímelo.

**Respaldo y restauración:** como en `docs/propuestas/2026-11-04-intervencion-henry.md` (respaldo con fecha y hora; comparar con `git diff --no-index` antes de restaurar).

**Comprobar:** `python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox --recurso <cada entrada>`, que debe dar PERMITIDO, y `python herramientas/validar_config.py`.
