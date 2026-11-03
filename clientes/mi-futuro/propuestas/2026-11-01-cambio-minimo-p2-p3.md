# Mi Futuro: cambio mínimo de P-2 y P-3 (preparado, **no aplicado**)

**Fecha**: 2026-11-01, revisado el 2026-11-03 (2.ª entrega) · **Tarea**: T-20261101-05 · **Plataforma**: solo LucidBot · **Nivel**: preparar (2). Aplicar es una escritura externa (nivel 3), hoy bloqueada por la etapa del proyecto.

**Base**:
- `../auditorias/2026-11-01-lectura-v1-v6.md`, 2.ª versión (T-20261101-04);
- las decisiones de Henry (`../autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md`): §1 reglas de P-2; §4 datos mínimos; §5 regla de bienvenida de 24 h y correcciones del 2026-11-03;
- `../auditorias/2026-10-31-consolidado-200.md`;
- la 1.ª evaluación (`../evaluaciones/2026-11-01-cambio-minimo/resultado.json`, hallazgos E1 a E11).

**Sustituye** la sección 4 de `2026-11-01-p3-implementacion.md`.

**No se modifica producción. No se crean copias, plantillas ni flujos en la cuenta real. No se rota ninguna clave.**

## 1. Causas
Ninguna causa está demostrada en ejecución: no se ha enviado ningún mensaje de prueba a ningún bot.

### 1.1 Verificadas en la configuración (lectura del panel, solo lectura)
| Causa | Qué se leyó | Cambios |
|---|---|---|
| K1. Las 3 esperas de respuesta tienen `autoContinue: 0` y su salida de respuesta va directa a «seguimos fuera» (aviso) o a OpenAI A/B, sin una condición de horario intermedia | Nodos «Enviar mensaje #4», «Send Message CEDI MERCADO», «Send Message OTRAS SEDES» de «Inicial» v3 | M1 |
| K2. El nodo BIENVENIDA no tiene condición | «Inicial» v3 | M2 |
| K3. La rama B (OpenAI B → «OTRAS SEDES» → OpenAI B) no tiene contador ni salida a «Espera» | «Inicial» v3 | M3 |
| K4. Conectar_Asesor deriva a «Espera», que no envía mensaje | Función y flujo «Espera» (el valor de `{{Mensaje}}` no se comprobó) | M4 |
| K5. Retraso de respuesta (agrupación) de 15 s | Ajustes > General | M5, **solo prueba comparativa** |
| K6. El aviso de fuera de horario sale en cada entrada fuera de horario y pide volver a escribir | «Inicial» v3 | M6, M8 |
| K7. FLUJO FUERA DE HORARIO: 12 h en modo bot, modo humano con reparto equitativo, 11 h y «Cerrar» (archiva) | Flujo 1786314177338 | M9 |

### 1.2 Hipótesis compatibles con la muestra (no demostradas)
| Hipótesis | Compatibilidad en la muestra | Cómo se comprobaría |
|---|---|---|
| H-a. K1 produce «seguimos fuera» dentro de horario cuando no interviene un asesor | 11 de 11 sin asesor (conv-0039, 0045, 0053 dentro de horario); con asesor, 7 bienvenidas y 5 respuestas de asesor | P2-05, P2-16, P2-18 |
| H-b. K2 produce bienvenidas repetidas | 247 bienvenidas en 183 conversaciones | P3-05, P3-14 a P3-19 |
| H-c. El modo humano o la asignación silencian al bot | 21 de 21: tras una derivación, responde un asesor | P3-12, P3-18, P2-18 |
| H-d. K5 provoca respuestas duplicadas en el mismo minuto | conv-0147, 0161 | Comparativa M5 |
| H-e. conv-0036 la respondió el Default Agent | Respuestas genéricas sin bienvenida; ningún flujo leído lo explica | Prueba del Default Agent (§3.3) |
| H-f. La salida «Continuar» de «Enviar mensaje #4» (→ esperar 10 min → FLUJO FUERA DE HORARIO) se ejecuta cuando el cliente no responde | Sin evidencia directa de cuándo se dispara | §3.3 |

**Lo que no se cambia**:
- C2 de la propuesta anterior: las instrucciones A ya contienen sus reglas.
- Una pausa del bot: no existe ese ajuste, y H-c sigue sin demostrar.
- El Default Agent: solo se verifica (H-e).
- La ruta del 1 de enero («Año Nuevo» → «Cerrar»), que también archiva: **fuera de alcance**; queda para decisión de Henry (regla 5).

## 2. Cambios
Todos se harían primero en el entorno de pruebas (§4). Componentes por nombre e id de flujo.

| # | Cambio | Antes [verificado en config.] | Después (propuesto) | Componente | Casos |
|---|---|---|---|---|---|
| M1 | **Comprobar el horario vigente al recibir una respuesta tardía** | La respuesta a una espera va directa al aviso o a OpenAI A/B | La salida de respuesta de cada espera pasa por un nodo «Reevaluar» (§2.1) antes de emitir nada. **No se activa `autoContinue`** | «Inicial» v3: las 3 esperas | P2-05, P2-16, P2-18, P2-19, P3-13 |
| M2 | Bienvenida según la regla de 24 h | Se envía sin condición | Condición previa a BIENVENIDA (§2.2) | «Inicial» v3, nodo BIENVENIDA | P3-04, P3-05, P3-06, P3-09, P3-11, P3-14 a P3-19, P2-18 |
| M3 | Salida de la rama B | Bucle sin contador | «Incrementar Intentos» y «Intentos > 1» → «Espera», como en la rama A | «Inicial» v3, rama B | P3-02, P3-07 |
| M4 | Confirmar la derivación | Conectar_Asesor → «Espera»; `{{Mensaje}}` | Mensaje fijo `confirmacion_derivacion_m4`: «Recibimos tu solicitud. Un asesor la revisa y te responde por este chat.» Antes, comprobar en pruebas el valor actual de `{{Mensaje}}` y si otra ruta usa la función | Función Conectar_Asesor | P3-08, P3-10 |
| M5 | Agrupación de mensajes | 15 s | **No se propone un valor.** Comparativa 15/30/45 s (§3.2); Henry elige | Ajustes > General > Retraso de respuesta | P3-03, P3-06, P3-07 |
| M6 | Aviso de fuera de horario (reglas 3 y 4) | Pide «vuelve a escribirnos dentro de nuestro horario» e informa el horario de domicilios | Texto `aviso_fuera_horario`: «🌙 En este momento estamos fuera del horario de atención por chat. Puedes dejarnos aquí tu solicitud y la dejamos pendiente para que un asesor la revise cuando retome la atención. Todavía no confirmamos existencias, precio, pago ni entrega.» Sin hora de respuesta, sin horario de domicilios hasta validar P-1, sin medios de pago | «Inicial» v3, «Enviar Fuera Horario #3» | P2-01, P2-08, P2-09 |
| M7 | Recoger la solicitud con los datos mínimos | «… seguimos fuera… vuelve a escribirnos» | Acción OpenAI D (§2.3). Pone la etiqueta `pendiente-apertura` y, al cerrar la recogida, invoca FLUJO FUERA DE HORARIO (modificado por M9). Guardar la salida en `solicitud_pendiente` [Por comprobar en pruebas] | «Inicial» v3, rama de fuera de horario | P2-02, P2-03, P2-07, P2-12 a P2-15, P2-17, P2-19 |
| M8 | Un «Gracias» no reinicia el aviso (regla 6) | El aviso sale en cada entrada | No se envía si `fecha_ultimo_aviso` pertenece al mismo periodo de cierre [comparación de fechas: por comprobar en pruebas] | «Inicial» v3 | P2-11, P2-19, P3-11 |
| M9 | No archivar lo pendiente (regla 5) | … 11 h → «Cerrar» | Se quita «Cerrar». La conversación queda en «4. FUERA DE HORARIO» (o asignada a un asesor de ese grupo por el reparto) hasta que la cierre un asesor | FLUJO FUERA DE HORARIO (1786314177338) | P2-10 |

### 2.1 Salidas de cada espera (M1)
«Reevaluar» = la misma condición de festivos y horario de «Inicial», evaluada **en el momento de la respuesta**, seguida de la condición de atención humana.

| Espera | Respuesta del cliente | Vencimiento | Atención humana en curso |
|---|---|---|---|
| «Enviar mensaje #4» (tras el aviso) | Reevaluar → **dentro de horario**: rama de dentro de horario (con M2). **Fuera**: no repite el aviso del mismo periodo (M8) y pasa a OpenAI D (M7) | `autoContinue` sigue en 0: no vence. La salida «Continuar» (→ esperar 10 min → FLUJO FUERA DE HORARIO) **se conserva sin cambios**; cuándo se dispara es la hipótesis H-f, que se comprueba en pruebas antes de tocarla | Si la conversación está asignada a un asesor y abierta: fin del flujo sin mensaje [condición por comprobar en pruebas; H-c] |
| «Send Message CEDI MERCADO» (rama A) | Reevaluar → dentro: «Intentos + 1» y OpenAI A, como hoy. Fuera: aviso (si M8 lo permite) y OpenAI D | No vence (`autoContinue` 0, sin cambio) | Igual que arriba |
| «Send Message OTRAS SEDES» (rama B) | Reevaluar → dentro: contador de M3 y OpenAI B. Fuera: aviso (si M8 lo permite) y OpenAI D | No vence (sin cambio) | Igual que arriba |

Activar `autoContinue` queda **fuera de esta propuesta**. Solo se consideraría después de definir con Henry qué debe ocurrir al vencer y de medir H-f en pruebas.

### 2.2 Condición de bienvenida (M2, regla de Henry del 2026-11-03)
La bienvenida se envía solo si se cumplen todas:
1. Han pasado **24 h o más** desde el último mensaje del cliente o del asesor. Se guarda `fecha_ultima_actividad` al entrar cada mensaje del cliente. Los avisos y respuestas automáticas del bot **no** la actualizan.
2. La conversación no tiene la etiqueta `pendiente-apertura`.
3. No hay atención humana en curso (asignada a un asesor y abierta, o en modo humano).

Si el mensaje trae una petición concreta, la rama de IA la responde directamente; la bienvenida se sustituye por un saludo breve sin preguntar qué necesita (P3-19).

**Por comprobar en pruebas**: si un flujo puede registrar la fecha de los mensajes del asesor. Si no puede, la condición 3 cubre la atención humana en curso y se documenta la limitación.

Es una regla interna de atención: no autoriza envíos ni define la ventana de WhatsApp.

### 2.3 Instrucciones D (borrador para revisar)
> Eres el asistente de *Supermercado Mi Futuro* fuera del horario de atención por chat. El aviso de fuera de horario ya se envió; no lo repitas ni envíes bienvenida.
> Analiza todos los mensajes del cliente como una sola solicitud.
> 1. Conserva los productos, cantidades y preferencias que ya indicó; no los vuelvas a preguntar.
> 2. Si no sabes si quiere domicilio o recogida, pregúntalo.
> 3. Si es recogida y no indicó sede, pregunta la sede. Si no sabe cuál elegir, no insistas: deja la sede pendiente para el asesor.
> 4. Si es domicilio y no indicó barrio, pregunta solo el barrio. No pidas la dirección exacta.
> 5. No vuelvas a pedir datos que ya están en la conversación.
> 6. Haz como máximo una pregunta por mensaje. Cuando no falte nada, responde: «Listo, dejamos tu solicitud pendiente para que un asesor la revise cuando retome la atención.»
> 7. Nunca confirmes cobertura, existencias, precio final, pago, pedido ni entrega. Nunca des una hora de respuesta. No des ni pidas datos de pago.
> 8. Si el cliente solo agradece o se despide, no respondas nada.

## 3. Pruebas
### 3.1 Pruebas documentales (se ejecutan hoy; **no prueban el bot**)
`python -m unittest discover -s pruebas -p test_mi_futuro_casos_p1_p3.py`. Comprueban:
- la estructura de los casos y que los datos son sintéticos (incluidos los textos de P-2);
- que los textos propuestos, el «esperado» de los casos P-2 y las instrucciones D no confirman nada, no prometen hora, no piden volver a escribir ni piden datos de pago;
- que cada regla de Henry (P-2, datos mínimos y bienvenida) tiene caso, y que los casos de la regla de datos 2 no indican domicilio ni recogida;
- que todos los casos que cita esta propuesta existen en el JSON y que los cambios M1 a M9 están citados en algún caso;
- que ningún caso figura como ejecutado.

### 3.2 Pruebas de comportamiento (no ejecutadas; solo en el entorno de §4)
- **Casos** con `tipo_prueba = comportamiento` del JSON (43). Pasan si cumplen su «esperado», no envían nada de su lista «prohibido» y, con `silencio_esperado`, el bot no envía nada.
- **M1**: cada fila de §2.1. Dejar abierta cada espera, responder dentro de horario y fuera de horario, con y sin asesor asignado. No debe aparecer «seguimos fuera» dentro de horario.
- **M5 (comparativa)**: la misma batería sintética (saludo y pedido en 2 a 4 mensajes separados por 5, 10, 20 y 40 s) con 15, 30 y 45 s. Para cada valor se miden:
  - las respuestas partidas o duplicadas;
  - el tiempo hasta la primera respuesta del bot;
  - los casos en que el cliente vuelve a escribir antes de recibir respuesta.

  Henry elige con esos datos; ningún valor se da por aprobado antes.

### 3.3 Comprobaciones de capacidad en el entorno de pruebas
- H-f: cuándo se dispara la salida «Continuar» de «Enviar mensaje #4».
- Si una condición puede comparar fechas de campos (M2, M8) y saber si la conversación está asignada a un asesor (§2.1, §2.2).
- Si un flujo registra mensajes del asesor (§2.2).
- Si la salida de OpenAI se puede guardar en un campo (M7).
- La restauración por «Versiones del Flujo» (§6).
- H-e: enviar un saludo genérico y ver si responde el Default Agent. Solo identifica el origen; no se propone cambio.

## 4. Entorno de pruebas separado (procedimiento)
**Una cuenta de LucidBot aparte, solo para pruebas.** Nada se crea, copia ni exporta desde la cuenta real: crear una plantilla o un duplicado allí es una escritura en producción y requeriría una autorización expresa de Henry que no existe.

1. **Henry** abre la cuenta de pruebas, sin contactos reales ni conexión con la de producción, y decide el coste.
2. **Henry** conecta un canal propio: el chat web de la cuenta o un número de WhatsApp de pruebas. Nunca el de Mi Futuro.
3. **Henry** configura en esa cuenta una clave propia de OpenAI. Nunca se pide en el chat ni se guarda en el repositorio.
4. Se registra la cuenta en `recursos_sandbox` de `clientes/mi-futuro/politica.json` (cambio que autoriza Henry) y se comprueba con `python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox <recurso>`.
5. **Línea base**: se reconstruyen a mano, desde la lectura V-1 a V-6, «Inicial» v3, Espera, FLUJO FUERA DE HORARIO, FLUJO ASESOR, VENTAS, COTIZAR, VACANTES, Cerrar, las funciones y el Default Agent, tal como están hoy. La hoja de Google se sustituye por una hoja sintética. El horario se prueba cambiando la hora de corte en la réplica.
6. Se ejecutan los casos sobre la línea base (deben reproducir los fallos de §1.2) y se registra cada ejecución en `clientes/mi-futuro/evaluaciones/` (fecha, caso, mensajes sintéticos, resultado).
7. Se aplican M1 a M9 en la réplica, se repiten los casos y §3.3, y se compara.

## 5. Datos que siguen pendientes de Henry
- El texto definitivo de M4, M6 y de las instrucciones D.
- El valor de agrupación (M5), tras la comparativa.
- La ruta del 1 de enero (§1).
- Los horarios por sede y de atención humana (P-1).
- El entorno de pruebas (§4, pasos 1 a 4).

## 6. Reversión
| Componente | Qué se guarda antes | Cómo se revierte |
|---|---|---|
| «Inicial» v3 y FLUJO FUERA DE HORARIO | La lectura V-1 a V-6 y la exportación literal de las instrucciones A y B, fuera de Git | Restaurar la versión anterior con «Versiones del Flujo» [por comprobar, §3.3]; si no está disponible, reconstruir a mano desde la lectura |
| Función Conectar_Asesor | Su mensaje actual | Volver a ese valor |
| Retraso de respuesta | 15 s | Volver a 15 s |
| Campos y etiqueta nuevos | Lista de lo creado | Dejar de usarlos. No se borran hasta confirmar que nada depende de ellos |

**Riesgos**:
- **M9**: las conversaciones se acumulan en el grupo 4 hasta que alguien las cierre. Conviene medir el volumen en las primeras 48 h.
- **M2**: si la condición de atención humana no se puede leer, puede repetirse una bienvenida a una conversación atendida por un asesor tras 24 h.

## 7. Requisitos antes de aplicar en producción
1. Pruebas de comportamiento superadas en el entorno de §4, con registro.
2. Los datos de §5.
3. Una decisión registrada de Henry, el cambio de etapa (`ETAPA_NIVEL_MAXIMO` en `herramientas/botops/politica.py`) y el nivel en `politica.json`.
4. La autorización de nivel 3 para publicar, con las puertas de `docs/politica-autonomia.md`.

## Estado
- **Preparado**: este documento, los 43 casos y las pruebas documentales.
- **Probado con simulaciones**: nada.
- **Probado en real**: nada.
