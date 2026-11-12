# Propuesta · Plan de trabajo para corregir y reactivar el chatbot — Neumocesar

| Campo | Valor |
|---|---|
| Fecha | 2026-11-12 |
| Estado | `propuesto` · nada aplicado en la cuenta |
| Origen | Auditoría `auditorias/2026-11/` (borrador del informe, §3 y §4) |
| Decisión de Henry (2026-11-12) | «Apruebo las mejoras que tú sugieres» y «empieza ya», con la condición de no dañar recordatorio ni cancelación de citas |
| Cómo se interpreta esa decisión (interpretación de Claude, por confirmar) | Quedan aprobadas como dirección de trabajo las acciones A-01 a A-06 y la opción A de arquitectura (flujos primero, IA acotada). **No** equivale a autorización de publicar: `politica.json` sigue en nivel 1 y el conector bloquea toda escritura |
| Instantánea vigente en `versiones/` | No existe. Sin ella no se puede publicar ningún cambio |

## 1. Problema

La gerencia de NEUMOCESAR detuvo el chatbot por mal comportamiento. Hoy solo funcionan el recordatorio y la cancelación de citas. Fecha de detención ESTIMADA: 2026-10-06. **Qué hacía mal el bot no está documentado todavía** (`POR VERIFICAR`): no se ha leído ninguna conversación, ni el prompt, ni el contenido de los flujos.

Consecuencia para este plan: se puede empezar todo lo que no depende de la causa (protección, respaldo, orden, interruptor, casos de prueba, diseño). Las correcciones al prompt y a los flujos se escriben cuando haya causa con evidencia; proponerlas antes sería adivinar.

## 2. Qué se empezó hoy

| Entregable | Archivo | Estado |
|---|---|---|
| Línea de protección de recordatorio y cancelación | `linea-base-protegidos.json` + `herramientas/botops/linea_proteccion.py` | Hecho. Comprobado hoy por la API: los 4 flujos existen con su nombre |
| Casos de aceptación para la reactivación | `casos-prueba.json` | Hecho (sintéticos). Los resultados esperados que dependen de reglas del cliente quedan marcados `POR CONFIRMAR` |
| Plan por frentes con dueño y dependencia | Este documento, §4 | Hecho |
| Diseño de la opción A sobre capacidades de LucidBot | Este documento, §5 | Hecho como diseño; cada capacidad con su estado |

## 3. Lo que no se toca

- Flujos «Neumocesar · Recordatorio 24h» (1791662983825), «· Recordatorio 3h» (1791667042107), «· Cancelación» (1791664030543) y «· Alerta» (1791664355587).
- **Tampoco sus posibles dependencias, mientras no se conozcan:** la integración de Google Sheets, los campos de cita («FechaCita», «FechaHoraCita», «Confirmada», «Cancelada», «cancelacion_cuando», «cancelacion_paciente», «id_cancelacion», «IDCITA» y similares), las etiquetas «CitaConfirmada», «CitaCancelada» y «RecordatorioHorario», las plantillas de WhatsApp y cualquier regla de «Disparadores y Acciones». Qué usan de verdad esos flujos es `POR VERIFICAR` (se sabe al tener `flujo-recordatorio-24h.md`, `-3h.md` y `flujo-cancelacion.md` en `config/`).
- Por eso las acciones A-01 (archivar flujos sobrantes), A-02 y A-03 (campos) **no se ejecutan** hasta tener el mapa de dependencias: borrar un campo o un flujo que parece resto puede romper el recordatorio.
- Antes y después de cada cambio futuro se ejecuta la línea de protección (desde `herramientas/`):
  `python -m botops.linea_proteccion neumocesar ../clientes/neumocesar/propuestas/2026-11-12-reactivacion/linea-base-protegidos.json`
  Límite: la API solo deja ver que el flujo existe y conserva el nombre. Que nadie lo editó por dentro se revisa en el panel, en «Versiones del Flujo» (fecha de la última versión).

## 4. Plan por frentes

| # | Frente | Qué se hace | Quién | Depende de | Estado |
|---|---|---|---|---|---|
| 1 | Proteger | Línea base de los 4 flujos y comprobación antes y después de cada cambio | Claude | — | Hecho |
| 2 | Respaldar | Copia en texto del prompt, las funciones y los flujos en `config/`; duplicado de cada flujo que se vaya a cambiar; instantánea en `versiones/` (procedimientos HOR-05, FLU-08, FLU-02) | Henry copia; Claude registra huellas | Henry | Pendiente |
| 3 | Diagnosticar | Prueba 2a → censo de metadatos (F2) → lectura de la muestra (F3) → causas con evidencia (F4) | Henry ejecuta en el panel; Claude calcula y analiza | Prueba 2a, permiso de F3, fallas que reportó la gerencia | Bloqueado |
| 4 | Mapa de dependencias | Qué flujos, campos, etiquetas y reglas usa cada proceso, empezando por recordatorio y cancelación | Claude | Frente 2 | Pendiente |
| 5 | Interruptor de emergencia (A-04) | Procedimiento escrito para detener el bot conversacional sin afectar recordatorio ni cancelación (§6) | Claude redacta; Henry prueba con un número interno | Saber cómo se detuvo en octubre | Diseño hecho; prueba pendiente |
| 6 | Diseño de la opción A | Flujo de entrada único, menú, flujos por proceso, IA solo para clasificar y preguntas frecuentes, transferencia con horario (§5) | Claude | Frentes 2 y 3 para el detalle | Diseño general hecho |
| 7 | Correcciones | Texto completo antes y después del prompt y de cada flujo, en `cambios/`; una por causa confirmada | Claude | Frente 3 | No iniciado (sin causa no hay cambio) |
| 8 | Pruebas de aceptación | `casos-prueba.json` con números internos; evaluador independiente | Claude prepara; Henry y el cliente ejecutan | Frente 7; política en nivel que permita pruebas | Casos escritos |
| 9 | Orden de la cuenta (A-01, A-02, A-03, A-06) | Lista de flujos, campos y administradores sobrantes para que el cliente apruebe | Claude lista; el cliente decide | Frente 4 | Pendiente |
| 10 | SLA de atención humana (A-05) | Valores propuestos con mediana y P90 medidos | Claude propone; gerencia aprueba | Censo | Pendiente |
| 11 | Piloto y despliegue | Según el borrador del informe §3.4 (piloto limitado, criterios objetivos, reversión) | Henry y el cliente; Claude mide | Frente 8 aprobado; autorización de publicación | No iniciado |

## 5. Diseño de la opción A (flujos primero, IA acotada)

| Elemento | Cómo se haría en LucidBot | Procedimiento | Estado de la capacidad |
|---|---|---|---|
| Un solo flujo de entrada | Flujo de respaldo en Ajustes > General apuntando a un único flujo inicial | HOR-04 | Observado en video; sin comprobar en cuenta |
| La IA no responde por su cuenta | Apagar la respuesta automática de la integración de OpenAI; la IA solo actúa como paso dentro de un flujo | IA-02, IA-03 | Documentado; sin comprobar en cuenta |
| Menú y flujos fijos para agendar, reprogramar, cancelar y resultados | Mensajes con botones y pasos «Obtener información del usuario» | FLU-03, FLU-04 | Documentado |
| IA solo para clasificar texto libre | Acción de IA en el flujo que devuelve una categoría; el flujo decide con una condición | IA-03, FLU-05 | Documentado |
| Temas clínicos y dudas: a un asesor por regla | Acción «Transferir conversación a humano» con aviso a administradores | HUM-01, HUM-06 | Documentado |
| Dentro y fuera de horario | Condición por hora y día actual antes de transferir, con mensaje distinto en cada rama | HOR-03 | Documentado |
| La IA no cierra conversaciones | Retirar de la IA las funciones de cierre; el cierre queda en el flujo | IA-05 | Documentado; qué hacen hoy `CIERRE` y `FinalizarConversacion` es `POR VERIFICAR` |
| Confirmar al paciente solo si la agenda respondió | Solicitud externa con rama de éxito y rama de error; el mensaje de confirmación va solo en la de éxito | DES-04, INT-04 | Documentado; cuál es el sistema de agenda es `POR VERIFICAR` |
| Probar sin pacientes | Condición por teléfono de prueba que desvía a la copia nueva; el resto de contactos sigue igual | PRU-05 | Observado en video (solo audio) |
| Volver atrás | Duplicado previo y «Versiones del Flujo» > Restaurar > Publicar | FLU-08, FLU-02 | Documentado; sin comprobar en cuenta |

Alternativa si alguna capacidad no se comprueba: opción C del borrador (solo menú y flujos, sin IA), que usa únicamente FLU-03, FLU-04, FLU-05 y HUM-01.

## 6. Interruptor de emergencia (A-04) — diseño

Hecho de partida (`VERIFICADO`): con el bot detenido, las 10 funciones de IA y la integración de OpenAI siguen figurando activas. Cómo se detuvo en octubre es `POR VERIFICAR`; hay un flujo «Suspension» creado, por inferencia, el 2026-10-06.

| Mecanismo candidato | Detiene el bot conversacional | Riesgo para recordatorio y cancelación | Veredicto |
|---|---|---|---|
| Modo Desarrollo (PRU-03) | Sí: el bot solo responde a administradores | **Alto: detendría también recordatorio y cancelación** | Descartado como interruptor |
| Apagar la respuesta automática de IA (IA-02) | Solo la parte de IA global; los flujos siguen | Bajo, si esos flujos no usan IA (`POR VERIFICAR`) | Candidato parcial |
| Flujo de respaldo apuntando a un flujo de suspensión que informa y transfiere a asesor (HOR-04) | Sí, para quien escribe | Bajo, si recordatorio y cancelación se disparan por otra vía (`POR VERIFICAR`) | Candidato principal; parece ser lo que ya existe |

El procedimiento final se escribe al ver `flujo-suspension.md` y se prueba con un número interno, nunca con pacientes.

## 7. Recursos afectados

Hoy, ninguno: no se cambia nada. Los identificadores exactos de lo que cambiaría (flujo de entrada, funciones de IA, prompt) se fijan en el frente 7, con el contenido a la vista.

## 8. Hipótesis y métrica

- Hipótesis de diseño (`HIPÓTESIS`): limitar la IA a clasificar y dejar lo transaccional en flujos fijos elimina la conducta que motivó la detención. Se confirma o se cambia con F3.
- Métrica de éxito: los criterios del borrador §3.4 etapa 3 (cero fallas críticas, cero recurrencia, 100 % de citas y cancelaciones registradas). Los umbrales numéricos se fijan con la línea base del censo.

## 9. Riesgos

| Riesgo | Mitigación |
|---|---|
| Un cambio de orden rompe el recordatorio o la cancelación | §3: nada que pueda ser dependencia se toca sin mapa; línea de protección antes y después |
| Se corrige algo que no era la causa | Frente 7 no empieza sin causa con evidencia |
| El conocimiento de LucidBot es de documentación y videos, no de prueba en cuenta | Cada capacidad lleva su estado; se comprueba con número interno antes de depender de ella |
| Datos sensibles de salud en campos del bot | A-02 pasa a decisión del cliente con finalidad y autorización por campo |

## 10. Reversión

Nada que revertir hoy. Para cada cambio futuro: duplicado previo del flujo, texto anterior del prompt guardado en `versiones/`, restauración por «Versiones del Flujo» e interruptor de emergencia probado.

## 11. Para publicar haría falta (no está dado)

1. Causas confirmadas y `cambios/` completos.
2. Evaluación independiente (`/probar-propuesta`) aprobada.
3. Instantánea en `versiones/`.
4. Que una persona suba el nivel en `politica.json` y nombre aprobadores. Claude no edita ese archivo.
5. Autorización escrita de la gerencia de NEUMOCESAR para reactivar.
