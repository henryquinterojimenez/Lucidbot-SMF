# Mi Futuro: cambio mínimo de P-2 y P-3 (preparado, **no aplicado**)

**Fecha**: 2026-11-01 · **Tarea**: T-20261101-05 · **Plataforma**: solo LucidBot · **Nivel**: preparar (2). Aplicar es una escritura externa (nivel 3), hoy bloqueada por la etapa del proyecto.

**Base**:
- `../auditorias/2026-11-01-lectura-v1-v6.md`, 2.ª versión (T-20261101-04);
- las decisiones de Henry del 2026-11-01 (`../autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md`: §1, reglas de P-2; §4, datos mínimos);
- `../auditorias/2026-10-31-consolidado-200.md`.

**Sustituye** la sección 4 de `2026-11-01-p3-implementacion.md`.

**No se modifica producción. No se crean copias ni se activan flujos en la cuenta real.**

## 1. Causas en las que se apoya
| Causa | Evidencia | Cambios |
|---|---|---|
| K1. Las 3 esperas de respuesta no caducan (`autoContinue: 0`): una respuesta tardía sigue el flujo anterior sin reevaluar el horario, mientras no intervenga un asesor | Ruta comprobada. Compatible con la muestra sin intervención de asesor (11 de 11): «seguimos fuera» dentro de horario (conv-0039, 0045, 0053) y respuestas de la IA sin bienvenida ni horario | M1 |
| K2. La bienvenida no tiene condición | Ruta comprobada. Compatible con 247 bienvenidas en 183 conversaciones | M2 |
| K3. La rama B no tiene contador ni salida a «Espera» | Ruta comprobada | M3 |
| K4. Conectar_Asesor deriva a «Espera», que no envía mensaje | Ruta comprobada; el valor de `{{Mensaje}}` no se comprobó | M4 |
| K5. Agrupación de 15 s, con ejecuciones duplicadas en el mismo minuto | Ajuste comprobado; efecto no demostrado | M5, **solo prueba comparativa** |
| K6. El aviso se repite en cada entrada fuera de horario | Ruta comprobada | M6, M8 |
| K7. FLUJO FUERA DE HORARIO: 12 h en modo bot y después «Cerrar» (archiva) | Ruta comprobada | M9 |

**Lo que no se cambia por falta de causa comprobada**:
- C2 de la propuesta anterior: las instrucciones ya contienen sus reglas.
- El ajuste de pausa: no existe, y la muestra es compatible con que el modo humano silencie al bot.
- El Default Agent: conv-0036 es un candidato sin demostrar. Se propone verificarlo en pruebas (§3), no cambiarlo.

## 2. Cambios
Componentes por nombre e id de flujo. Todos se harían primero en el entorno de pruebas (§4).

| # | Cambio | Antes [comprobado en config.] | Después (propuesto) | Componente | Casos |
|---|---|---|---|---|---|
| M1 | **Reevaluar el horario al responder** | La respuesta a una espera va directamente a «seguimos fuera» (aviso) o a OpenAI A/B (dentro de horario) | Tras cada espera, una condición de horario igual a la de «Inicial». Si **ahora** es horario de atención, se va a la rama de dentro de horario, sin bienvenida si M2 lo indica. Si sigue fuera, se va al paso de recogida de P-2 (M7). Además se activa `autoContinue` con un límite (valor por decidir en pruebas; ver §3), que termina el flujo sin enviar nada. Así un mensaje posterior vuelve a entrar en «Inicial» y pasa por todas las comprobaciones | «Inicial» v3 (1778196538813): nodos «Send Message CEDI MERCADO», «Send Message OTRAS SEDES» y «Enviar mensaje #4» | P2-05, P2-16, P3-13 |
| M2 | Una bienvenida por conversación activa | Se envía sin condición | Se envía solo si el campo `fecha_ultima_bienvenida` está vacío o es más antiguo que la ventana B-6. Al enviarla, se guarda la fecha | «Inicial» v3, nodo BIENVENIDA | P3-04, P3-05, P3-06, P3-09, P3-11 |
| M3 | Salida de la rama B | Bucle OpenAI B → respuesta → OpenAI B, sin contador | «Incrementar Intentos» y la condición «Intentos > 1» → «Espera», como en la rama A | «Inicial» v3, rama B | P3-02, P3-07 |
| M4 | Confirmar la derivación | Conectar_Asesor → «Espera»; mensaje `{{Mensaje}}` | Mensaje fijo: «Recibimos tu solicitud. Un asesor la revisa y te responde por este chat.» Antes, comprobar en pruebas qué valor tiene hoy `{{Mensaje}}` y si otra ruta usa la función | Función de IA Conectar_Asesor | P3-08, P3-10 |
| M5 | Agrupación de mensajes | 15 s | **No se propone un valor.** Se comparan 15, 30 y 45 s en pruebas (§3) y Henry elige | Ajustes > General > Retraso de respuesta | P3-03, P3-06, P3-07 |
| M6 | Aviso de fuera de horario (reglas 3 y 4 de P-2) | Pide «vuelve a escribirnos dentro de nuestro horario» | «🌙 En este momento estamos fuera del horario de atención por chat. Puedes dejarnos aquí tu solicitud y la dejamos pendiente para que un asesor la revise cuando retome la atención. Todavía no confirmamos existencias, precio, pago ni entrega.» Sin hora de respuesta. Se quita el horario de domicilios hasta validar P-1 | «Inicial» v3, «Enviar Fuera Horario #3» | P2-01, P2-08, P2-09 |
| M7 | Recoger la solicitud con los datos mínimos | «… seguimos fuera… vuelve a escribirnos» | Una acción OpenAI de fuera de horario (instrucciones D, §2.1). Guarda la solicitud en `solicitud_pendiente` y pone la etiqueta `pendiente-apertura` | «Inicial» v3, rama de fuera de horario | P2-02, P2-03, P2-07, P2-12 a P2-15 |
| M8 | Un «Gracias» no reinicia el aviso (regla 6) | El aviso sale en cada entrada | No se envía si `fecha_ultimo_aviso` pertenece al mismo periodo de cierre | «Inicial» v3 | P2-11, P3-11 |
| M9 | No archivar lo pendiente (regla 5) | 12 h en modo bot → modo humano → 11 h → «Cerrar» | Se quita «Cerrar» tras las esperas. La conversación queda asignada a «4. FUERA DE HORARIO» hasta que la cierre un asesor | FLUJO FUERA DE HORARIO (1786314177338) | P2-10 |

### 2.1 Instrucciones D (borrador para revisar)
> Eres el asistente de *Supermercado Mi Futuro* fuera del horario de atención por chat. El aviso de fuera de horario ya se envió; no lo repitas ni envíes bienvenida.
> Analiza todos los mensajes del cliente como una sola solicitud.
> 1. Conserva los productos, cantidades y preferencias que ya indicó; no los vuelvas a preguntar.
> 2. Si no sabes si quiere domicilio o recogida, pregúntalo.
> 3. Si es recogida y no indicó sede, pregunta la sede. Si no sabe cuál elegir, no insistas: deja la sede pendiente para el asesor.
> 4. Si es domicilio y no indicó barrio, pregunta solo el barrio. No pidas la dirección exacta.
> 5. No vuelvas a pedir datos que ya están en la conversación.
> 6. Haz como máximo una pregunta por mensaje. Cuando no falte nada, responde: «Listo, dejamos tu solicitud pendiente para que un asesor la revise cuando retome la atención.»
> 7. Nunca confirmes cobertura, existencias, precio final, pago, pedido ni entrega. Nunca des una hora de respuesta.
> 8. Si el cliente solo agradece o se despide, no respondas nada.

## 3. Pruebas
**Pruebas documentales** (se ejecutan hoy: `python -m unittest discover -s pruebas -p test_mi_futuro_casos_p1_p3.py`). Comprueban:
- la estructura de los casos y que los datos son sintéticos;
- que los textos propuestos no confirman nada, no prometen hora ni piden volver a escribir;
- que cada regla de Henry (P-2 y datos mínimos) tiene al menos un caso;
- que ningún caso figura como ejecutado.

**Verifican documentos, no el bot.**

**Pruebas de comportamiento** (no ejecutadas; solo en el entorno de §4):
- **Casos** con `tipo_prueba = comportamiento` del JSON. Pasan si cumplen su «esperado» y no envían nada de su lista «prohibido».
- **M1, respuesta tardía**: dejar abierta una espera, responder pasado el límite y dentro de horario. No debe aparecer «seguimos fuera» y debe aplicarse la rama vigente. Comparar varios límites de `autoContinue`.
- **M5, agrupación (comparativa)**: la misma batería sintética (saludo y pedido en 2 a 4 mensajes separados por 5, 10, 20 y 40 s) con 15, 30 y 45 s. Para cada valor se miden:
  - las respuestas partidas o duplicadas (dos bienvenidas o dos respuestas para una misma solicitud);
  - el tiempo hasta la primera respuesta del bot;
  - los casos en que el cliente vuelve a escribir antes de recibir respuesta.

  Henry elige con esos datos; ningún valor se da por aprobado antes.
- **Default Agent**: enviar un saludo genérico y comprobar si responde algo con el estilo de conv-0036 y sin bienvenida. Solo sirve para identificar el origen; no se propone ningún cambio.

## 4. Entorno de pruebas propuesto
**Una cuenta de LucidBot aparte, solo para pruebas**, registrada en `recursos_sandbox` de `clientes/mi-futuro/politica.json`.

| Elemento | Propuesta |
|---|---|
| Cuenta | Nueva, sin contactos reales ni conexión con la de producción |
| Canal | Chat web de la cuenta o un número de WhatsApp de pruebas propio. Nunca el de Mi Futuro |
| Contenido | Réplica de «Inicial» v3, Espera, FLUJO FUERA DE HORARIO, FLUJO ASESOR, VENTAS, COTIZAR, VACANTES, Cerrar, las funciones usadas y el Default Agent. Primero tal como están (línea base) y después con M1 a M9. [Por comprobar]: exportación o duplicado entre cuentas (`conocimiento/lucidbot/api-swagger.md`, plantillas); si no es posible, reconstrucción a mano desde la lectura |
| Integraciones | Una clave propia de OpenAI, que configura Henry; nunca se pide en el chat. La hoja de Google se sustituye por una hoja sintética |
| Horario | Se prueba cambiando la hora de corte en la réplica |
| Datos | Solo mensajes sintéticos del JSON de casos |
| Registro | Cada ejecución en `clientes/mi-futuro/evaluaciones/`: fecha, caso, mensajes y resultado |

**Descartados**:
- «Modo desarrollo» de la cuenta real: el bot deja de atender a los clientes.
- Flujos de prueba con etiqueta en la cuenta real: implican escribir en producción.

**Qué necesita de Henry**:
- autorizar la cuenta de pruebas, su coste y el canal;
- configurar la clave de OpenAI;
- el registro en `politica.json` para que la política permita `prueba_sandbox` sobre ese recurso.

## 5. Datos que siguen pendientes de Henry
- La ventana de conversación activa (B-6), que usan M2 y M8.
- El texto definitivo de M4, M6 y de las instrucciones D.
- El valor de agrupación (M5) y el límite de `autoContinue` (M1), que se deciden tras las pruebas.
- Los horarios por sede y de atención humana (P-1).

## 6. Reversión
| Componente | Qué se guarda antes | Cómo se revierte |
|---|---|---|
| «Inicial» v3 y FLUJO FUERA DE HORARIO | Versión publicada actual («Versiones del Flujo», `conocimiento/lucidbot/capacidades.md` fila 7) y la exportación literal de las instrucciones A y B, fuera de Git | Restaurar la versión anterior |
| Función Conectar_Asesor | Su mensaje actual | Volver a ese valor |
| Retraso de respuesta | 15 s | Volver a 15 s |
| Campos y etiqueta nuevos | Lista de lo creado | Dejar de usarlos. No se borran hasta confirmar que nada depende de ellos |

**Riesgos**:
- **M9**: las conversaciones se acumulan en el grupo 4 hasta que alguien las cierre. Conviene medir el volumen en las primeras 48 h.
- **M1**: un límite de `autoContinue` demasiado corto puede cortar una conversación en curso.

## 7. Requisitos antes de aplicar en producción
1. Pruebas de comportamiento superadas en el entorno de §4, con registro.
2. Los datos de §5.
3. Una decisión registrada de Henry, el cambio de etapa (`ETAPA_NIVEL_MAXIMO` en `herramientas/botops/politica.py`) y el nivel en `politica.json`.
4. La autorización de nivel 3 para publicar, con las puertas de `docs/politica-autonomia.md`.

## Estado
- **Preparado**: este documento, los casos y las pruebas documentales.
- **Probado con simulaciones**: nada.
- **Probado en real**: nada.
