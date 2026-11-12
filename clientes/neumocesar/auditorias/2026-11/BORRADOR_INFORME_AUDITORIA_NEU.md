# Auditoría del chatbot de NEUMOCESAR — BORRADOR de trabajo

**Borrador del 2026-11-12. No es el informe final ni se entrega al cliente.** Todavía no hay medición por mensaje ni lectura de conversaciones: este documento ordena lo que se sabe, lo que se supone y lo que falta. El informe final seguirá la estructura de la especificación §9 e incorporará estas secciones.

| | |
|---|---|
| Cliente | NEUMOCESAR (IPS, sector salud) · sin NIT informado |
| Cuenta LucidBot | 1638151 · canales WhatsApp y Webchat |
| Motivo | El bot fue detenido por orden de la gerencia por mal comportamiento. Se pide diagnosticar la falla y un plan para corregirlo y reactivarlo |
| Periodo | En replanteo: tramo A (bot activo) 2026-07-01 a 2026-10-05; tramo B (tras la detención) 2026-10-06 a 2026-10-31. Sin aprobar |
| Elaborado por | TIC Digital Services – TICDS S.A.S. · responsable técnico Ing. Henry Quintero Jiménez · Valledupar, Cesar – Colombia |

**Rótulos.** `VERIFICADO`: hay evidencia registrada y reproducible. `HIPÓTESIS`: explicación posible, sin comprobar. `POR VERIFICAR`: dato que falta. Las cifras del panel son `VERIFICADO` como lectura del panel, pero son de contraste: no son resultados de la auditoría.

---

## 1. Validaciones

### 1.1 Lo comprobado

| # | Afirmación | Rótulo | Evidencia |
|---|---|---|---|
| V1 | La cuenta 1638151 responde por la API oficial y está activa | `VERIFICADO` | `GET /accounts/me` → HTTP 200, 2026-11-12 |
| V2 | Hay 40 flujos, 10 funciones de IA, 121 campos, 23 etiquetas, 3 equipos, 25 administradores y 4 embudos | `VERIFICADO` | `config/INVENTARIO.md` §1 a §5 |
| V3 | Las 10 funciones de IA y la integración de OpenAI figuran activas hoy, con el bot detenido | `VERIFICADO` | `config/INVENTARIO.md` §9 |
| V4 | La configuración no cambió entre el 10 y el 12 de noviembre | `VERIFICADO` | Comparación de las dos descargas, §9 |
| V5 | Conviven tres generaciones de flujos para los mismos procesos (serie «NC», serie en mayúsculas, serie «Neumocesar —») | `VERIFICADO` por nombres; cuáles están en uso, `POR VERIFICAR` | `config/INVENTARIO.md` §2 |
| V6 | El bot tiene campos para historia clínica, documento, foto del documento, etnia y discapacidad | `VERIFICADO` (existen los campos); si se usan y con qué autorización, `POR VERIFICAR` | `config/INVENTARIO.md` §4 |
| V7 | Cuatro campos tienen como nombre lo que parece un dato personal | `VERIFICADO` (nombres); origen, `POR VERIFICAR` | `config/INVENTARIO.md` §4 |
| V8 | En el panel, las movidas a humano pasan de entre 83 y 140 por día hábil hasta el 2026-10-05 a 24 el 2026-10-06 y a 25 o menos por día desde entonces | `VERIFICADO` (panel, contraste) | `evidencia/F2-volumenes-panel.md` |
| V9 | Los contactos nuevos no caen en octubre: 852, 1.004 y 1.244 en agosto, septiembre y octubre | `VERIFICADO` (panel, contraste) | Ídem |
| V10 | Los eventos de asignación, transferencia y archivo del panel empiezan el 2026-08-24 | `VERIFICADO` (panel) | Ídem |
| V11 | Los scripts de la vía B solo hacen lecturas y no dejan salir texto, nombres ni identificadores | `VERIFICADO` en simulación con datos ficticios; **sin probar contra la plataforma** | `pruebas/test_via_b_simulado.py` |

### 1.2 Lo estimado y lo supuesto

| # | Afirmación | Rótulo | Cómo se comprueba |
|---|---|---|---|
| E1 | El bot se detuvo el 2026-10-06 | `HIPÓTESIS` (fecha ESTIMADA con V8 y con el identificador del flujo «Suspension») | Censo: último día con mensajes del bot en sesiones iniciadas por pacientes; fecha de la gerencia |
| E2 | Los identificadores de los flujos son su fecha de creación | `HIPÓTESIS` (coincide con la creación de la cuenta y de las funciones de IA) | Contenido o historial de los flujos |
| E3 | La detención se hizo con el flujo «Suspension» y no apagando la IA | `HIPÓTESIS` | Copia del flujo en `config/` |
| E4 | Los procesos en producción son «Neumocesar — Recordatorio 24h», «— Recordatorio 3h» y «— Cancelación», creados el 2026-10-10 | `HIPÓTESIS` (por nombre y por E2) | Copia de esos flujos |
| E5 | La función `CIERRE` (2026-10-02) no explica la caída de octubre | `HIPÓTESIS` (del 2 al 5 de octubre los eventos siguen normales) | Instrucciones de la función y censo |
| E6 | Desde la detención, los pacientes que escriben quedan con menos atención de asesores (caen las transferencias y no los contactos nuevos) | `HIPÓTESIS` | Censo: sesiones sin respuesta del tramo B frente al tramo A |

### 1.3 Lo que falta

| # | Dato | Rótulo | Quién lo da |
|---|---|---|---|
| F1 | Qué fallas reportó la gerencia, con ejemplos y fechas | `POR VERIFICAR` | Henry |
| F2 | Fecha y forma de la detención; quién atiende el canal desde entonces | `POR VERIFICAR` | Henry |
| F3 | Prompt del agente, instrucciones de las funciones, contenido de los flujos | `POR VERIFICAR` | Henry copia a `config/` |
| F4 | Horario de atención y qué hace el bot fuera de él | `POR VERIFICAR` | Flujo de transferencia |
| F5 | Dónde queda registrada cada cita y cada cancelación (sistema de agenda) | `POR VERIFICAR` | Henry o el cliente |
| F6 | Tiempos de espera, sesiones solo bot y sin respuesta, por tramo y por quién inicia | `POR VERIFICAR` | Censo de metadatos |
| F7 | Qué decía el bot en las semanas previas a la detención | `POR VERIFICAR` | F3, no autorizada |
| F8 | Autorización de tratamiento de datos sensibles de los pacientes | `POR VERIFICAR` | Cliente |

**Causas de la falla: ninguna confirmada.** Sin F1, F3 y F7 no hay evidencia para afirmar por qué falló el bot.

---

## 2. Planeación

| Paso | Qué produce | Depende de | Estado |
|---|---|---|---|
| P1 | Prueba con un contacto: la consulta de mensajes no marca como leído | Henry la ejecuta | `preparado` |
| P2 | Aprobación del periodo en dos tramos | Henry | Pendiente |
| P3 | Censo de metadatos (unas 6 horas con la pestaña abierta) | P1 sin cambios y visto bueno | `preparado` |
| P4 | F2: mediana y P90 de espera, sesiones solo bot y sin respuesta, por mes, por tramo y por quién inicia; fecha de detención confirmada | P3 | Código listo y probado con datos sintéticos |
| P5 | F1 completa: inventario con el contenido de la configuración | Henry copia a `config/` | Parcial |
| P6 | Decisión sobre F3 | Henry, con los resultados de P4 | No autorizada |
| P7 | F3: lectura de la muestra (385 sesiones más complementarias) | P6 | Diseño `propuesto` (`F3-diseno-muestra.md`) |
| P8 | F4: diagnóstico con causas raíz localizadas | P4, P5, P7 | — |
| P9 | F5: plan de mejora y de reactivación con textos exactos y casos de prueba | P8 | Estructura en §3 |
| P10 | F6: verificación, informe final | P9 | — |

Riesgos de la planeación:

- **Si la prueba P1 muestra que la consulta marca como leído,** no hay censo por esta vía y los tiempos por mensaje quedan sin medir. Alternativa: exportación oficial de conversaciones, si la plataforma la ofrece (`POR VERIFICAR`).
- **Si el historial de mensajes no llega a julio,** el tramo A se acorta y se declara.
- **Sin F3,** el informe puede decir cuánto y cuándo, pero no por qué falló.

---

## 3. Plan de mejora y reactivación

Todo lo de esta sección está en estado `propuesto`. No se cambia nada en la cuenta. Los flujos de recordatorio y cancelación en producción no se modifican ni se prueban contra pacientes.

### 3.1 Lo que funciona y se conserva

| Proceso | Rótulo | Verificación pendiente |
|---|---|---|
| Recordatorio de citas (24 h y 3 h) | En funcionamiento según Henry; no medido | Censo: sesiones iniciadas por el bot y su respuesta. Muestra complementaria de F3 |
| Cancelación de citas | En funcionamiento según Henry; no medido | **Que cada cancelación quede registrada:** comparar las cancelaciones que el bot confirma con el registro del sistema de agenda (`POR VERIFICAR` cuál es) |

### 3.2 Causas confirmadas de la falla

Ninguna todavía. Esta tabla se llena en F4 con una fila por causa: causa · evidencia (cifra o cita con identificador) · frecuencia · dónde está (instrucción, flujo, regla, vacío de conocimiento o proceso humano).

### 3.3 Acciones

Las correcciones del bot salen del diagnóstico; no se proponen antes. Lo que sí se puede proponer ya, porque no depende de la causa:

| ID | Acción | Rótulo de su fundamento | Prioridad | Criterio de aceptación |
|---|---|---|---|---|
| A-01 | Dejar un solo conjunto de flujos vigente por proceso y archivar los demás con nombre que lo diga | V5 `VERIFICADO`; cuáles sobran, `POR VERIFICAR` | P1 | Cada proceso tiene un único flujo de entrada documentado |
| A-02 | Revisar los campos con datos sensibles: conservar solo los necesarios y documentar la autorización del titular | V6 `VERIFICADO`; necesidad, `POR VERIFICAR` | P0 (privacidad) | Lista de campos con finalidad y base de autorización, aprobada por el cliente |
| A-03 | Renombrar o retirar los cuatro campos cuyo nombre parece un dato personal y los campos de prueba | V7 `VERIFICADO` | P1 | Ningún campo con nombre de persona o número |
| A-04 | Definir el interruptor de emergencia: un único mecanismo documentado para detener el bot y otro para lo que debe seguir funcionando | E3 `HIPÓTESIS`; hoy la IA figura activa con el bot detenido (V3) | P0 | Procedimiento escrito y probado en un contacto interno |
| A-05 | Acordar un SLA de atención humana a partir de la mediana y el P90 medidos | SLA no existe (`VERIFICADO`, Henry) | P1 | Valores aprobados por la gerencia después de F2 |
| A-06 | Revisar administradores: 25 cuentas para 3 equipos | `VERIFICADO` el número; quiénes sobran, `POR VERIFICAR` | P2 | Lista de administradores activos con equipo y rol |

Cada acción del plan final llevará: evidencia, cambio exacto, dónde se aplica, quién lo ejecuta, esfuerzo, dependencias, prueba y reversión.

### 3.4 Plan de reactivación

**Etapa 0 · Condiciones previas (todas obligatorias)**

- Causas de la falla confirmadas y cada una con su corrección `preparada`.
- Corrección revisada por un evaluador independiente.
- Interruptor de emergencia probado (A-04).
- Recordatorio y cancelación sin cambios y funcionando.

**Etapa 1 · Pruebas de aceptación con números internos**

Se hacen con teléfonos del equipo de TICDS y de NEUMOCESAR, nunca con pacientes. Cada caso tiene resultado esperado escrito antes de ejecutarlo.

| Grupo de casos | Qué cubre |
|---|---|
| Por cada falla confirmada | Positivo (ya no ocurre), negativo (la entrada inválida se maneja bien) y regresión (lo que funcionaba sigue funcionando) |
| Recorridos completos | Agendar por EPS y particular, reprogramar, cancelar, consultar resultados, pedir asesor |
| Límites | Orientación clínica (el bot no la da), datos de otro paciente (no los muestra), preguntas fuera de alcance |
| Operación | Dentro y fuera de horario, paciente que retoma al día siguiente, mensajes de voz e imágenes, silencio del paciente |
| Registro | Cada cita agendada o cancelada aparece en el sistema de agenda |

Criterio para pasar: todos los casos aprobados; ningún caso de severidad `CRÍTICO` o `ALTO` fallido. Se repite la serie completa después de cada corrección.

**Etapa 2 · Piloto limitado**

Propuesta, por definir con la gerencia: un solo proceso o una franja horaria, con asesores disponibles para tomar cualquier conversación, durante dos semanas. La forma de limitar el piloto en LucidBot (por etiqueta, por horario o por porcentaje de contactos) es `POR VERIFICAR` contra la configuración.

Revisión diaria de todas las conversaciones del piloto durante la primera semana y de una muestra en la segunda.

**Etapa 3 · Criterios objetivos para el despliegue completo**

Los umbrales numéricos se fijan con la línea base de F2 y F3; no se proponen valores antes de medir.

| Criterio | Regla |
|---|---|
| Fallas `CRÍTICO` en el piloto | Cero. Una sola detiene el piloto |
| Recurrencia de las fallas que motivaron la detención | Cero casos |
| Error conversacional (sesiones con hallazgo / revisadas) | Menor que la línea base del tramo A, con el umbral que apruebe la gerencia |
| Sesiones sin respuesta | No mayor que la línea base del tramo A |
| Espera de atención humana | Dentro del SLA acordado (A-05) |
| Registro de citas y cancelaciones | 100 % de las confirmadas por el bot aparecen en la agenda |
| Quejas de pacientes o de la gerencia atribuibles al bot | Cero sin resolver |

**Reversión:** en cualquier etapa, el interruptor de emergencia devuelve el bot al estado de hoy (solo recordatorio y cancelación) y se informa a la gerencia el mismo día.

---

## 4. Arquitectura propuesta del bot

Estado `propuesto`. La elección depende del diagnóstico: si la falla estuvo en lo que la IA decía, pesa más limitarla; si estuvo en los flujos o en la atención humana, pesa menos. Las capacidades de LucidBot que cada opción necesita se comprueban contra `conocimiento/lucidbot/` antes de recomendar una en firme.

### 4.1 Lo que se sabe de la arquitectura actual

- `VERIFICADO`: funciones de IA que llevan a flujos (`FLUJOAGENDAR`, `FLUJOASESOR`, `FLUJORESULTADOS`, `FLUJOPARTICULAR`, `FLUJOCITAASESOR`), funciones de cierre (`CIERRE`, `FinalizarConversacion`) y de registro, con OpenAI como proveedor.
- `HIPÓTESIS`: desde junio de 2026 la IA decide a qué flujo va el paciente y cuándo cerrar la conversación; antes mandaba un menú (serie «NC» con «002_Menu» y «004_Router»).
- `POR VERIFICAR`: el prompt, los límites que tiene la IA y si puede responder por su cuenta sobre temas clínicos, horarios o requisitos.

### 4.2 Opciones

| | Opción A · Flujos primero, IA acotada (recomendada como punto de partida) | Opción B · IA primero, con barreras | Opción C · Solo menú y flujos, sin IA |
|---|---|---|---|
| Cómo funciona | Un menú y flujos fijos resuelven lo transaccional (agendar, cancelar, resultados). La IA solo clasifica la intención del texto libre y responde preguntas frecuentes desde una base de conocimiento aprobada. No decide cierres | La IA conversa y llama funciones, como hoy (por hipótesis), con instrucciones más estrictas, lista de temas prohibidos y transferencia obligatoria ante duda | El paciente elige opciones. Texto libre fuera del menú va a un asesor |
| Riesgo de respuestas inventadas | Bajo: la IA no redacta datos de citas ni requisitos | Medio: depende del prompt y del modelo | Nulo |
| Riesgo clínico y de privacidad | Bajo: temas clínicos se transfieren por regla | Medio: hay que demostrarlo con pruebas | Bajo |
| Experiencia del paciente | Buena en lo frecuente; rígida en lo raro | La más natural cuando funciona | Rígida; más pasos |
| Carga para los asesores | Media | Baja si funciona; alta si falla | Alta |
| Esfuerzo de construcción | Medio: reutiliza flujos existentes | Bajo en construcción, alto en pruebas y vigilancia | Bajo |
| Facilidad para probar y auditar | Alta: recorridos finitos | Baja: conducta variable | Muy alta |
| Costo de IA por conversación | Bajo | Alto | Ninguno |
| Cuándo conviene | Si el diagnóstico muestra fallas de la IA en lo transaccional o en los cierres | Si las fallas fueron de flujos o de atención humana y la IA respondía bien | Si la gerencia no acepta ningún riesgo de IA en la reactivación |

### 4.3 Recomendación provisional y sus condiciones

- **Reactivar con la opción A** y evaluar pasar funciones a la IA por etapas, cada una con su piloto. Rótulo: `HIPÓTESIS` de diseño; se confirma o se cambia con F3.
- La opción C es la salida si F3 no se autoriza: es la única que se puede defender sin haber leído qué decía el bot.
- Elementos comunes a cualquier opción:
  - Un solo flujo de entrada y un solo flujo por proceso (A-01).
  - Transferencia a asesor con regla explícita y mensaje de expectativa de tiempo, distinta dentro y fuera de horario.
  - Interruptor de emergencia (A-04).
  - Recordatorio y cancelación separados del bot conversacional, como hoy, para que detener uno no afecte al otro.
  - Registro de cada cita y cancelación en el sistema de agenda con confirmación de vuelta antes de decirle al paciente que quedó hecha.
  - Mínimo de datos sensibles en campos del bot (A-02).

### 4.4 Lo que esta sección no afirma

No afirma que la IA haya sido la causa de la detención, ni que LucidBot permita cada elemento tal como se describe. Ambas cosas están `POR VERIFICAR`.

---

## 5. Limitaciones de este borrador

- No hay ninguna cifra medida por mensaje. Las cifras citadas son recuentos del panel, usados como contraste.
- No se ha leído ninguna conversación ni el contenido de ningún flujo.
- Las fechas de creación de los flujos son inferidas de sus identificadores.
- El informe gerencial preliminar del 2026-11-10 no se usó como fuente: sus cifras no tienen validación independiente.
