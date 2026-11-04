# Mi Futuro: cambio mínimo de P-2 y P-3 (preparado, **no aplicado**)

**Fecha**: 2026-11-01; 2.ª entrega el 2026-11-03; **3.ª entrega el 2026-11-03** (H27 A, acotada a N1–N9) · **Tarea**: T-20261101-05 · **Plataforma**: solo LucidBot · **Nivel**: preparar (2). Aplicar es una escritura externa (nivel 3), hoy bloqueada por la etapa del proyecto.

**Base**:
- `../auditorias/2026-11-01-lectura-v1-v6.md`, 2.ª versión (T-20261101-04);
- las decisiones de Henry (`../autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md`): §1 reglas de P-2; §4 datos mínimos; §5 regla de bienvenida de 24 h y correcciones del 2026-11-03; H27 A;
- `../auditorias/2026-10-31-consolidado-200.md`;
- evaluaciones anteriores, que se conservan: `../evaluaciones/2026-11-01-cambio-minimo/resultado.json` (E1–E11) y `resultado-2.json` (N1–N9).

**Sustituye** la sección 4 de `2026-11-01-p3-implementacion.md`.

> **2026-11-04 (H28 A)**: su diseño (§2, §3 y §5) queda sustituido por la alternativa sencilla, `2026-11-04-alternativa-sencilla-p2-p3.md`. Este documento se conserva como historial de las tres evaluaciones.

**No se modifica producción. No se crean copias, plantillas ni flujos en la cuenta real. No se rota ninguna clave.**

**Tres tipos de prueba, que no se mezclan**:
- **Revisión documental**: las pruebas del repositorio (§6.1). Verifican documentos.
- **Simulación manual**: el recorrido en papel de cada caso contra este diseño (§5). No ejecuta nada.
- **Ejecución real del bot**: solo en la cuenta separada (§7). **No se ha hecho ninguna.**

## 1. Causas
Ninguna causa está demostrada en ejecución.

### 1.1 Verificadas en la configuración (lectura del panel, solo lectura)
| Causa | Qué se leyó | Cambios |
|---|---|---|
| K1. Las 3 esperas de respuesta tienen `autoContinue: 0` y su salida de respuesta va directa a «seguimos fuera» o a OpenAI A/B, sin condición de horario | Nodos «Enviar mensaje #4», «Send Message CEDI MERCADO», «Send Message OTRAS SEDES» de «Inicial» v3 | M1, M7 |
| K2. El nodo BIENVENIDA no tiene condición y va antes de la IA | «Inicial» v3 | M2 |
| K3. La rama B no tiene contador ni salida a «Espera» | «Inicial» v3 | M3 |
| K4. Conectar_Asesor deriva a «Espera», que no envía mensaje | Función y flujo «Espera» (valor de `{{Mensaje}}` sin comprobar) | M4 |
| K5. Retraso de respuesta (agrupación) de 15 s | Ajustes > General | M5, **solo prueba comparativa** |
| K6. El aviso sale en cada entrada fuera de horario, pide volver a escribir y el primer mensaje no se procesa. Tras él, una **respuesta** del cliente lleva a FLUJO FUERA DE HORARIO; también está configurada la ruta «Continuar → Esperar 10 min → FLUJO FUERA DE HORARIO», cuya ejecución es H-f (corregido 2026-11-04, O6) | «Inicial» v3 | M6, M7, M8 |
| K7. FLUJO FUERA DE HORARIO: desactiva la atención humana, 12 h en modo bot, modo humano con reparto, 11 h y «Cerrar» (archiva) | Flujo 1786314177338 | M1, M9 |
| K8. «Inicial» desactiva la atención humana (modo bot) y desarchiva **antes** de la bienvenida y de cualquier condición | «Inicial» v3, acciones del paso inicial | M1 |

### 1.2 Hipótesis compatibles con la muestra (no demostradas)
| Hipótesis | Compatibilidad en la muestra | Cómo se comprobaría |
|---|---|---|
| H-a. K1 produce «seguimos fuera» dentro de horario cuando no interviene un asesor | 11 de 11 sin asesor (conv-0039, 0045, 0053 dentro de horario); con asesor, 7 bienvenidas y 5 respuestas de asesor | P2-05, P2-16, P2-18 |
| H-b. K2 produce bienvenidas repetidas | 247 bienvenidas en 183 conversaciones | P3-05, P3-14 a P3-20 |
| H-c. El modo humano silencia al bot | Tras una derivación y antes de que intervenga un asesor, contesta un asesor en 21 ocurrencias de 20 conversaciones (y en 3 de vacantes no contesta nadie); hay contraejemplos después de la respuesta de un asesor (conv-0011, 0012, 0096, 0118, 0173), compatibles con un cierre (lectura V-4) | P3-12, P3-18, P2-18, P2-24 |
| H-d. K5 provoca respuestas duplicadas en el mismo minuto | conv-0147, 0161 | Comparativa M5 |
| H-e. conv-0036 la respondió el Default Agent | Respuestas genéricas sin bienvenida; ningún flujo leído lo explica | §7, paso 8 |
| H-f. La salida «Continuar» de «Enviar mensaje #4» se ejecuta cuando el cliente no responde | Sin evidencia | Deja de importar: M7 elimina esa espera (§7, paso 5 la mide en la línea base) |

**Lo que no se cambia**: las instrucciones A (ya contienen las reglas de P-3); el Default Agent (solo se verifica); la ruta del 1 de enero («Año Nuevo» → «Cerrar»), **fuera de alcance**, para decisión de Henry; los horarios (P-1, pendientes).

## 2. Diseño del recorrido
### 2.1 Diagrama único
```
Mensaje del cliente (agrupado según M5)
 │
 ▼
«Inicial»: ¿etiqueta PruebaLucidSales? ──sí──► Flujo Principal (sin cambios)
 │ no
 ▼
[H] ¿Atención humana en curso? (C-1) ──sí──► FIN: sin mensaje y sin tocar ningún estado
 │ no
 ▼
Acciones actuales: quitar tarea, desarchivar, modo bot, etiqueta, Intentos = 0, Sheets
 ▼
[C] Clasificar (IA, C-4) → tipo_mensaje = saludo | cierre | peticion
 ▼
[B] ¿Bienvenida? = saludo  ∧  ≥ 24 h desde fecha_ultima_actividad (C-2)  ∧  sin etiqueta pendiente-apertura
 │      sí ──► BIENVENIDA (texto actual)
 ▼
fecha_ultima_actividad = ahora (C-3; después de [B], nunca antes)
 ▼
Festivos y horario (sin cambios)
 ├── DENTRO ──► saludo con BIENVENIDA enviada ahora ──► FIN
 │              cualquier otro ──► OpenAI A (CEDI/MERCADO) o B (otras sedes) ──► espera A/B
 │                   espera A/B, al responder ──► [H] ──► [C] ──► horario vigente; si DENTRO: Intentos + 1 ──► > 1: «Espera» (M4) │ si no ──► A/B
 └── FUERA ──► cierre ──► FIN sin mensaje (regla 6)
               saludo ──► ¿aviso hace < 6 h? (M8, C-2) ── no ──► AVISO M6 ──► FIN
                                                        └ sí ──► texto invitacion_fuera_horario ──► FIN
               peticion ──► ¿aviso hace < 6 h? ── no ──► AVISO M6 ─┐
                                                └ sí ─────────────┤
                                                                  ▼
                            [D] OpenAI D-estado (estado_solicitud = completa | incompleta | consulta) + OpenAI D (Respuesta)
                             ├─ completa ──► etiqueta pendiente-apertura + asignar a «4. FUERA DE HORARIO»
                             │               ──► texto cierre_recogida_datos ──► FLUJO FUERA DE HORARIO (M9)
                             ├─ incompleta ─► etiqueta pendiente-apertura + asignar a grupo 4
                             │               ──► envía {{Respuesta}} (una pregunta) y ESPERA D (plazo T, C-6)
                             │                    ├─ respuesta ──► [H] ──► [C] (con memoria de D)
                             │                    └─ vence T ──► FLUJO FUERA DE HORARIO (M9), sin mensaje
                             ├─ consulta ──► envía {{Respuesta}} (o la herramienta VACANTE) ──► FIN
                             └─ fallo de la IA (C-7) ──► etiqueta + grupo 4 ──► FLUJO FUERA DE HORARIO, sin mensaje

FLUJO FUERA DE HORARIO (M9): [H] sí ──► FIN │ no ──► embudo, grupo 4, modo bot ──► 12 h ──► modo humano + reparto ──► FIN (sin «Cerrar»)
```
«Atención humana en curso» = modo humano activo o conversación asignada a un asesor concreto. Estar asignada al **grupo** «4. FUERA DE HORARIO» no cuenta.

### 2.2 Estados y transiciones
| Estado | Mensaje del cliente | Vencimiento | Intervención humana | Cambio de horario |
|---|---|---|---|---|
| E0. Sin flujo activo | Entra en «Inicial» → [H] | — | Si un asesor toma la conversación → E5 | Se aplica en el siguiente mensaje: el horario se evalúa siempre en el momento del mensaje |
| E1. Espera A/B (dentro de horario) | [H] → [C] → horario vigente; dentro, contador de intentos (M3) y A/B | No vence (`autoContinue` 0, sin cambio) | El siguiente mensaje cae en [H] → FIN sin mensaje | Si ya es fuera de horario, [C] lleva a la rama FUERA (aviso si M8 lo permite) |
| E2. Espera D (recogida incompleta, fuera de horario) | [H] → [C] → horario vigente: fuera → [D] con memoria; dentro → OpenAI A/B, que deriva la solicitud pendiente (M4) | Plazo T → FLUJO FUERA DE HORARIO, sin mensaje; la solicitud sigue pendiente, sin confirmar ni archivar | El siguiente mensaje cae en [H] → FIN; el bot no retoma la recogida | Si el cliente responde ya dentro de horario, no hay aviso y la solicitud pasa a un asesor |
| E3. Pendiente (etiqueta + grupo 4, FLUJO FUERA DE HORARIO en sus 12 h) | Entra en «Inicial» (compatible con la muestra, C-11) → [H] → [C]: sin bienvenida; aviso según M8; una petición nueva se **añade** a la pendiente | A las 12 h → modo humano + reparto → E5. No se archiva | → E5 | Igual que E0 |
| E4. Derivada (Espera, ASESOR, VENTAS, COTIZAR, VACANTES) | Modo humano → [H] → FIN (H-c) | — | Responde el asesor | — |
| E5. Atención humana | [H] → FIN sin mensaje | — | — | — |
| E6. Cerrada por el asesor («Cerrar» u otra vía) | Vuelve a E0; la bienvenida solo si se cumplen las 3 condiciones de [B] | — | — | — |

**La etiqueta `pendiente-apertura`** la ponen [D] y la quitan: el flujo «Espera» al derivar dentro de horario (después de «Transferir a humano»), «Cerrar», o el asesor a mano. Evitar otra bienvenida **nunca** impide tratar una solicitud nueva: [B] solo decide si se envía el texto de bienvenida; el mensaje sigue siempre a [C] y al horario.

### 2.3 Instrucciones de IA (borradores para revisar)
**Clasificar** (temperatura 0, entrada `{{ai.queued.messages}}`, salida al campo `tipo_mensaje`):
> Devuelve solo una palabra. «saludo» si el cliente solo saluda. «cierre» si solo agradece o se despide, sin pedir nada. «peticion» en cualquier otro caso, aunque también salude.

**D-estado** (temperatura 0, recuerda la conversación, salida al campo `estado_solicitud`):
> Devuelve solo una palabra. «completa» si ya constan productos y cantidades y la modalidad, con la sede si es recogida (o el cliente no sabe cuál) o el barrio si es domicilio. «incompleta» si pide productos pero falta alguno de esos datos. «consulta» si pregunta algo sin pedir productos.

**D** (recuerda la conversación, salida al campo `Respuesta`, herramienta VACANTE):
> Eres el asistente de *Supermercado Mi Futuro* fuera del horario de atención por chat. El aviso de fuera de horario ya se envió; no lo repitas ni envíes bienvenida.
> Analiza todos los mensajes del cliente como una sola solicitud. Si ya había una solicitud pendiente y pide algo nuevo, añádelo; no descartes lo anterior.
> 1. Conserva los productos, cantidades y preferencias que ya indicó; no los vuelvas a preguntar.
> 2. Si no sabes si quiere domicilio o recogida, pregúntalo.
> 3. Si es recogida y no indicó sede, pregunta la sede. Si no sabe cuál elegir, no insistas: deja la sede pendiente para el asesor.
> 4. Si es domicilio y no indicó barrio, pregunta solo el barrio. No pidas la dirección exacta.
> 5. No vuelvas a pedir datos que ya están en la conversación. Si aún no indicó productos, pide que escriba los productos y cantidades.
> 6. Haz como máximo una pregunta por mensaje.
> 7. Nunca confirmes cobertura, existencias, precio final, pago, pedido ni entrega. Nunca des una hora de respuesta. No des ni pidas datos de pago.
> 8. Si pregunta por vacantes, usa VACANTE. Si pregunta cuándo le responden, di que un asesor revisará su solicitud cuando retome la atención.

Textos fijos (nodos, no la IA):
- `cierre_recogida_datos`: «Listo, dejamos tu solicitud pendiente para que un asesor la revise cuando retome la atención.»
- `invitacion_fuera_horario` (saludo con el aviso suprimido): «Puedes dejarnos aquí tu solicitud y la dejamos pendiente para que un asesor la revise cuando retome la atención.»

## 3. Cambios
Todos se harían primero en la cuenta separada (§7). Componentes por nombre e id de flujo.

| # | Cambio | Antes [verificado en config.] | Después (propuesto) | Componente | Casos |
|---|---|---|---|---|---|
| M1 | **Atención humana primero y horario vigente en cada respuesta** | «Inicial» y FLUJO FUERA DE HORARIO pasan a modo bot sin comprobar nada; la respuesta a una espera sigue sin reevaluar el horario | Condición [H] como primer nodo de «Inicial» (tras PruebaLucidSales), de FLUJO FUERA DE HORARIO y de la salida de respuesta de cada espera. Tras [H], la respuesta vuelve a [C] y al horario vigente (§2.2). **No se activa `autoContinue` en las esperas A/B** | «Inicial» v3, FLUJO FUERA DE HORARIO | P2-05, P2-16, P2-18, P2-19, P2-23, P2-24, P3-12, P3-13, P3-18 |
| M2 | Bienvenida según la regla de 24 h | Se envía sin condición, antes de la IA | Clasificar [C] y condición [B] (§2.1). Una petición concreta va directa a su tratamiento, sin bienvenida fija | «Inicial» v3: nodo nuevo Clasificar y condición antes de BIENVENIDA | P2-11, P2-18, P2-20, P2-21, P3-04, P3-05, P3-06, P3-09, P3-11, P3-14 a P3-20 |
| M3 | Salida de la rama B | Bucle sin contador | «Intentos + 1» y «Intentos > 1» → «Espera», como en la rama A | «Inicial» v3, rama B | P3-02, P3-07 |
| M4 | Confirmar la derivación | Conectar_Asesor → «Espera»; `{{Mensaje}}` | Mensaje fijo `confirmacion_derivacion_m4`: «Recibimos tu solicitud. Un asesor la revisa y te responde por este chat.» Antes, comprobar el valor actual de `{{Mensaje}}` y si otra ruta usa la función | Función Conectar_Asesor; «Espera» quita `pendiente-apertura` | P2-23, P3-08, P3-10 |
| M5 | Agrupación de mensajes | 15 s | **No se propone un valor.** Comparativa 15/30/45 s (§6.2); Henry elige | Ajustes > General > Retraso de respuesta | P2-21, P3-03, P3-06, P3-07 |
| M6 | Aviso de fuera de horario (reglas 3 y 4) | Pide volver a escribir e informa el horario de domicilios | Texto `aviso_fuera_horario`: «🌙 En este momento estamos fuera del horario de atención por chat. Puedes dejarnos aquí tu solicitud y la dejamos pendiente para que un asesor la revise cuando retome la atención. Todavía no confirmamos existencias, precio, pago ni entrega.» Sin espera detrás | «Inicial» v3, «Enviar Fuera Horario #3»; se eliminan «Enviar mensaje #4» y «seguimos fuera» | P2-01, P2-07, P2-08, P2-09 |
| M7 | **Recoger la solicitud desde el primer mensaje** | Solo una respuesta posterior al aviso llega a FLUJO FUERA DE HORARIO | Tras el aviso (o sin él, si M8 lo suprime), [D] procesa el mismo mensaje: conserva lo aportado y pregunta solo lo que falte. Salidas de [D] y de ESPERA D en §2.1 y §2.2 | «Inicial» v3, rama FUERA: OpenAI D-estado, OpenAI D, ESPERA D | P2-02, P2-03, P2-06, P2-07, P2-08, P2-10, P2-12 a P2-15, P2-17, P2-19 a P2-24 |
| M8 | Aviso una vez por periodo de cierre; un «Gracias» no lo reinicia | El aviso sale en cada entrada | `cierre` nunca recibe aviso. Para `saludo` y `peticion`, el aviso se suprime si `fecha_ultimo_aviso` es de hace menos de 6 h (C-2). Como el periodo abierto más corto dura 6,5 h (domingos y festivos), la supresión nunca cruza una apertura; en un cierre largo (13,5 a 17,5 h) puede repetirse una vez | «Inicial» v3 | P2-11, P2-19, P2-20, P2-21, P3-11 |
| M9 | No archivar lo pendiente (regla 5) | … 11 h → «Cerrar» | [H] al principio; se quita «Cerrar» (y la espera de 11 h). La conversación queda en el grupo 4 o con el asesor del reparto hasta que la cierre un asesor | FLUJO FUERA DE HORARIO (1786314177338) | P2-10, P2-22 |

## 4. Capacidades de LucidBot que usa el diseño
| # | Condición o acción | Estado |
|---|---|---|
| — | Condición por etiqueta; condición de festivos y horario; condición sobre campo numérico (`Intentos > 1`); fijar campo numérico; añadir etiqueta; asignar a grupo; transferir a humano o a bot; reparto equitativo; esperar 12 h; ir a otro flujo; enviar texto fijo; enviar `{{Respuesta}}` con espera de respuesta; OpenAI con `{{ai.queued.messages}}`, memoria y salida a `{{Respuesta}}` (la salida a un campo propio solo está documentada [R2-60, R2-64], O6); herramientas de IA en una acción OpenAI; «Cerrar»; retraso de respuesta | **Verificadas en la configuración** de la cuenta (lectura V-1 a V-6) |
| — | Quitar etiqueta | Documentada [R2-31]; no vista en la cuenta |
| C-1 | Condición «modo humano activo» o «asignada a un asesor concreto», distinguiéndola del grupo 4 | **Por comprobar** (la condición tiene más de 50 criterios [R2-21], no leídos). Alternativa si no existe: etiqueta `atencion-humana` que ponen los flujos que transfieren a humano y quita «Cerrar»; no detectaría que un asesor tome la conversación a mano |
| C-2 | Comparar la fecha de un campo con la hora actual (≥ 24 h, < 6 h) | **Por comprobar** |
| C-3 | Guardar la fecha y hora actuales en un campo | **Por comprobar** (artículo de formato de fecha localizado, no leído [R2-36]) |
| C-4 | Condición sobre un campo de texto igual a un valor (`tipo_mensaje`, `estado_solicitud`) | **Por comprobar**; verificado solo para un campo numérico |
| C-5 | Registrar en un campo la hora del último mensaje del asesor, o que «Cerrar» corra al cerrar a mano | **Por comprobar**. Si no existe, la parte del asesor de la regla 1 de bienvenida solo se cumple mientras hay atención humana en curso (P3-20 fallaría) |
| C-6 | Espera de respuesta con continuación automática a un plazo T | **Por comprobar**: el campo `autoContinue` existe en la cuenta (valor 0), su comportamiento con plazo no. T se decide en pruebas (punto de partida: 30 min) |
| C-7 | Salida «Fallo» de una acción OpenAI | Documentada [R2, §3.8]; no vista en la cuenta |
| C-8 | Que «Inicial» entre mientras FLUJO FUERA DE HORARIO está en su espera de 12 h | Compatible con la muestra (lectura V-4); **por comprobar** |
| C-9 | Restaurar con «Versiones del Flujo» | Documentada [R2-17]; **por comprobar** |
| C-10 | Que el modo humano impida que el respaldo ejecute «Inicial» (H-c) | **Por comprobar**; [H] protege aunque no sea así |
| C-11 | Que una nueva ejecución de «Inicial» reemplace a una espera abierta (E2, E3) | **Por comprobar** |

Si C-1, C-2, C-3 o C-4 no existen, el cambio correspondiente no se puede construir así y vuelve a Henry con la alternativa sencilla de §8.

## 5. Simulación manual de los casos (recorrido en papel; **no es ejecución**)
| Casos | Recorrido en el diseño | Resultado de la simulación |
|---|---|---|
| P1-01, P1-02, P1-03, P1-04, P1-05 | Dependen de los horarios de P-1. Fuera de horario: [C] peticion → aviso → [D] consulta; dentro: A/B | El aviso cubre «está fuera de horario»; las horas concretas quedan **fuera de alcance** hasta validar P-1 |
| P2-01 | Fuera, peticion → aviso → [D] consulta: invita a dejar la solicitud, sin horario ni pago | Cumple |
| **P2-02** (primer mensaje con pedido completo) | Fuera, peticion → aviso → [D] completa → etiqueta, grupo 4, cierre, FLUJO FUERA DE HORARIO | Cumple: conserva todo, sin hora |
| P2-03 | Fuera (16:40), peticion → aviso (si M8) → [D]: sin datos de pago, retoma con memoria | Cumple |
| P2-04 | Operativo: el asesor ve la etiqueta y el grupo 4 | Verificación operativa, no del bot |
| P2-05, P2-16 (respuesta tardía) | Mensaje de día siguiente → E0 o E1/E2 → [H] → [C] → horario vigente: DENTRO | Cumple: sin «seguimos fuera» (el nodo desaparece) |
| P2-06 | Fuera, peticion → aviso → [D] consulta → VACANTE | Cumple si la herramienta se asocia a D |
| P2-07, P2-13 | [D] incompleta → pregunta solo el barrio → ESPERA D | Cumple |
| P2-08, P2-09 | [D] consulta: sin confirmar ni dar hora | Cumple |
| P2-10, P2-22 | [D] incompleta → ESPERA D → vence T → FLUJO FUERA DE HORARIO → 12 h → humano + reparto, sin «Cerrar» | Cumple; depende de C-6 |
| P2-11 | Fuera, cierre → FIN | Cumple: ni aviso ni bienvenida |
| P2-12, P2-14, P2-17 | [D] incompleta → una pregunta (sede o modalidad); «No sé cuál sede» → completa con la sede pendiente | Cumple |
| P2-15, P2-19 | [D] completa en el primer mensaje (P2-19: sin aviso por M8) → cierre | Cumple |
| **P2-18, P2-24** (intervención humana) | [H] sí → FIN, antes de tocar el modo y antes del horario | Cumple; depende de C-1 |
| **P2-20** (segundo pedido el mismo día) | E3 → [H] no → [C] peticion → [B] no (pendiente, < 24 h) → FUERA → aviso suprimido (< 6 h) → [D] añade la petición | Cumple: sin bienvenida y con la solicitud nueva tratada |
| **P2-21** (mensajes fragmentados) | «Hola» → [B] sí → bienvenida → aviso → FIN. 40 s después → [B] no (< 24 h) → aviso suprimido → [D] completa → cierre | Cumple; con M5 la diferencia es si llegan agrupados (entonces [C] peticion, sin bienvenida) |
| P2-23 (cambio de horario en ESPERA D) | Respuesta 06:20 → [H] → [C] → DENTRO → A → Conectar_Asesor (M4) | Cumple |
| P3-01, P3-03, P3-07, P3-10 | DENTRO, peticion → sin bienvenida fija → A/B deriva | Cumple; sin «Cuéntanos qué necesitas» si A respeta PASO 5 |
| P3-02, P3-08 | DENTRO → A/B → ASESOR o Conectar_Asesor (M4); rama B con contador (M3) | Cumple |
| P3-04, P3-09, P3-11 | Asesor ya cerró (P3-04) o sigue atendiendo (P3-09, P3-11: [H] → FIN); cierre → sin bienvenida ni aviso | Cumple: como máximo un «¡Con gusto!» de A |
| P3-05, P3-06 | peticion → sin bienvenida fija | Cumple con «como máximo una bienvenida» |
| P3-12, P3-18 | [H] → FIN | Cumple; depende de C-1 |
| P3-13 | Respuesta en E1 el domingo 14:00 → [H] → [C] → FUERA (sin contar intentos) → aviso → [D] | Cumple |
| P3-14, P3-16 | saludo, ≥ 24 h desde el último mensaje del cliente (el aviso no actualiza el campo) → bienvenida | Cumple; depende de C-2 y C-3 |
| P3-15 | saludo, 10 h → sin bienvenida | Cumple |
| P3-17 | Etiqueta pendiente → sin bienvenida → A deriva | Cumple |
| P3-19 | peticion → sin bienvenida fija → A deriva, sin `saludo_sin_solicitud` | Cumple |
| P3-20 | Mensaje del asesor hace 3 h | **Depende de C-5**; sin esa capacidad la simulación falla |

**Resultado de la simulación**: los 49 casos se recorren; P1-01 a P1-05 quedan fuera de alcance (P-1) y P2-04 es operativo. Dependen de capacidades por comprobar: C-1 (P2-18, P2-24, P3-12, P3-18), C-2 y C-3 (P3-14 a P3-16, M8), C-5 (P3-20) y C-6 (P2-10, P2-22).

## 6. Pruebas
### 6.1 Revisión documental (se ejecuta hoy; **no prueba el bot**)
`python -m unittest discover -s pruebas -p test_mi_futuro_casos_p1_p3.py`. Comprueba:
- estructura de los casos y datos sintéticos (incluidos los textos de P-2);
- que los textos propuestos, el «esperado» de los casos P-2 y las instrucciones D no confirman, no prometen hora, no piden volver a escribir ni datos de pago;
- que ningún texto propuesto contiene una frase prohibida por un caso;
- que cada regla de Henry (P-2, datos mínimos y bienvenida 1 a 4) tiene caso, y que la regla de datos 2 tiene una entrada sin modalidad;
- que los casos citados existen, que cada caso que cita un cambio M aparece en su fila, que los 49 casos están en la simulación y que el diseño incluye diagrama, tabla de estados y tabla de capacidades;
- que ningún caso figura como ejecutado.

### 6.2 Ejecución real del bot (no ejecutada; solo en la cuenta separada, §7)
- Los 49 casos: pasan si cumplen su «esperado», no envían nada de su lista «prohibido» y, con `silencio_esperado`, el bot no envía nada.
- **M5 (comparativa)**: la misma batería sintética (saludo y pedido en 2 a 4 mensajes separados por 5, 10, 20 y 40 s) con 15, 30 y 45 s. Para cada valor se miden las respuestas partidas o duplicadas, el tiempo hasta la primera respuesta del bot y los casos en que el cliente vuelve a escribir antes de recibir respuesta. Henry elige con esos datos.

## 7. Pasos para probarlo en la cuenta separada
Nada se crea, copia ni exporta desde la cuenta real: una plantilla o un duplicado allí es una escritura en producción que no está autorizada.
1. **Henry** abre una cuenta de LucidBot solo para pruebas, sin contactos reales, y decide el coste.
2. **Henry** conecta un canal propio (chat web o un número de WhatsApp de pruebas; nunca el de Mi Futuro) y configura una clave propia de OpenAI. No se pide en el chat ni se guarda en el repositorio.
3. Se registra la cuenta en `recursos_sandbox` de `clientes/mi-futuro/politica.json` (cambio que autoriza Henry) y se comprueba con `python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox <recurso>`.
4. **Capacidades primero**: se comprueban C-1 a C-11 en flujos mínimos de la cuenta de pruebas. Si falla C-1, C-2, C-3 o C-4, se detiene y se informa a Henry (§8).
5. **Línea base**: se reconstruyen a mano, desde la lectura V-1 a V-6, «Inicial» v3, Espera, FLUJO FUERA DE HORARIO, FLUJO ASESOR, VENTAS, COTIZAR, VACANTES, Cerrar, las funciones y el Default Agent, tal como están hoy, con una hoja de Google sintética. Se ejecutan los casos y se mide H-f.
6. Se construye el diseño de §2 en la réplica y se ejecutan los 49 casos y la comparativa M5. El horario se simula cambiando la hora de corte de la réplica.
7. Cada ejecución se registra en `clientes/mi-futuro/evaluaciones/` (fecha, caso, mensajes sintéticos, respuesta, resultado).
8. H-e: un saludo genérico para ver si responde el Default Agent (solo identifica el origen).

## 8. Alternativa más sencilla si falla una capacidad clave
Si no existen C-1, C-2, C-3 o C-4:
- sin Clasificar ni bienvenida condicionada: se quita el nodo BIENVENIDA y la saluda la IA A/B (sus instrucciones ya evitan repetirla);
- fuera de horario: aviso M6 y [D] siempre en el primer mensaje, sin supresión por fecha; un «Gracias» lo absorbe [D] sin responder;
- atención humana: etiqueta `atencion-humana` puesta por los flujos que transfieren a humano.

## 9. Datos que siguen pendientes de Henry
- Textos definitivos de M4, M6, `invitacion_fuera_horario` y de las instrucciones (§2.3).
- Valor de agrupación (M5) y plazo T (C-6), tras las pruebas.
- La ruta del 1 de enero; los horarios por sede y de atención humana (P-1); el entorno de pruebas (§7, pasos 1 a 3).

## 10. Reversión
| Componente | Qué se guarda antes | Cómo se revierte |
|---|---|---|
| «Inicial» v3 y FLUJO FUERA DE HORARIO | La lectura V-1 a V-6 y la exportación literal de las instrucciones A y B, fuera de Git | «Versiones del Flujo» → Restaurar (C-9); si no está disponible, reconstruir a mano desde la lectura |
| Función Conectar_Asesor | Su mensaje actual | Volver a ese valor |
| Retraso de respuesta | 15 s | Volver a 15 s |
| Campos, etiquetas y acciones OpenAI nuevos | Lista de lo creado | Dejar de usarlos. No se borran hasta confirmar que nada depende de ellos |

**Riesgos**: M9 acumula conversaciones en el grupo 4 (medir el volumen las primeras 48 h); Clasificar añade una llamada de IA por mensaje, y D-estado otra fuera de horario (coste y demora, medir en §6.2); si C-1 falla, una conversación atendida podría recibir mensajes del bot.

## 11. Requisitos antes de aplicar en producción
1. Ejecución real superada en la cuenta separada, con registro.
2. Los datos de §9.
3. Una decisión registrada de Henry, el cambio de etapa (`ETAPA_NIVEL_MAXIMO` en `herramientas/botops/politica.py`) y el nivel en `politica.json`.
4. La autorización de nivel 3 para publicar, con las puertas de `docs/politica-autonomia.md`.

## Estado
- **Preparado**: este documento, los 49 casos y la revisión documental.
- **Simulación manual**: hecha en §5; no es una prueba del bot.
- **Ejecución real del bot**: nada.
