# HANDOFF – Auditoría NEU (cuenta 1638151)
Última actualización: 2026-11-12 (tarde) (America/Bogota)

## Estado general
Fase activa: F1 y volúmenes de F2 · Modo: solo lectura · Vía de acceso: D (configuración), C (agregados del panel) y B (solo metadatos de mensajes, NEU-A02; **censo detenido hasta que Henry entregue el resultado de la prueba con un contacto**)
Periodo real auditado: **en replanteo, pendiente de aprobación** (ver «Periodo»). El aprobado el 2026-11-12 (2026-08-01 a 2026-10-31) quedó sin efecto con el contexto nuevo.

Especificación: `docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md` · Variables: `VARIABLES.md`

## Contexto del encargo (Henry, 2026-11-12)
- El chatbot fue **detenido por orden de la gerencia del cliente por mal comportamiento**. Hoy solo funcionan dos procesos: **recordatorio de citas** y **cancelación de citas**. La fecha de detención no se conoce.
- **Objetivo:** diagnosticar por qué falló y entregar un plan para corregirlo y reactivarlo.
- `POR VERIFICAR` (Henry no lo ha dicho): cómo se detuvo, qué fallas concretas reportó la gerencia y quién atiende el canal desde la detención.
- **No se cambia nada en la cuenta.** Los flujos de recordatorio y cancelación están en producción: no se modifican ni se prueban contra pacientes reales.

## Periodo
- **Fecha de detención ESTIMADA: 2026-10-06.** Dos indicios independientes:
  - Quiebre de nivel en los eventos diarios del panel: movidas a humano 116 (1 oct), 95 (2 oct), 107 (lunes 5 oct), 24 (6 oct), 3 (7 oct) y de 0 a 25 por día desde entonces. Asignadas y en seguimiento caen igual. Las archivadas siguen entre 150 y 340 por día hábil.
  - Existe un flujo llamado «Suspension» (id 1791293096855); leído como marca de tiempo en milisegundos, el identificador da 2026-10-06 08:24 (Bogotá). Que los identificadores sean la fecha de creación es una inferencia: coincide con la creación de la cuenta y de las funciones de IA.
  - Las exportaciones **no traen mensajes del bot por día**; la estimación usa eventos de transferencia. Se confirma con el censo.
- **Propuesta (sin aprobar):**
  - Tramo A, bot activo: **2026-07-01 a 2026-10-05** (julio, agosto y septiembre completos; 1 a 5 de octubre se informa aparte como última semana activa).
  - Tramo B, tras la detención: **2026-10-06 a 2026-10-31**, medido por separado. Noviembre hasta la extracción, aparte y rotulado incompleto.
  - Los eventos de asignación, transferencia y archivo solo existen desde el 2026-08-24.

## Completado
- F0 · 2026-11-12 · Aprobada por Henry y cerrada (commit `18baab7`). Carpeta `auditorias/2026-11/`, `.gitignore`, prueba de higiene, `VARIABLES.md`, NEU-A02 (`../../autorizaciones/2026-11-12-excepcion-via-b-metadatos.md`).
- F0 · 2026-11-12 · Vía D probada: `GET /accounts/me` → HTTP 200, `page_id` 1638151. Sal `NEUMOCESAR_AUDIT_HMAC_SALT` presente (comprobado sin imprimirla).
- F1 (parcial) · 2026-11-12 · `config/INVENTARIO.md`: inventario por la API del 2026-11-10 (commit `d6cabe6`).
- F2 (volúmenes) · 2026-11-12 · `evidencia/F2-volumenes-panel.md` con `herramientas/botops/volumenes_panel.py` (commit `d6cabe6`).
- Vía D, estado de hoy · 2026-11-12 · 10 lecturas `GET` guardadas en `DESARROLLOS_IA/neumocesar/fuentes/api-2026-11-12/`. Todo igual que el 2026-11-10: cuenta activa, 40 flujos, 10 funciones de IA **todas activas**, OpenAI y Google Sheets activas, 25 administradores (22 disponibles). La API no dice si un flujo está activo.
- Vía B · 2026-11-12 · `conectores/lucidbot/via-b/prueba_un_contacto.js`: el contacto de prueba lo escribe Henry en un cuadro de diálogo al ejecutar (no se guarda ni se imprime). Sintaxis comprobada con node y prueba estática en verde; **sin ejecutar contra la plataforma**.

- Documentos al día con el contexto nuevo · 2026-11-12 · `VARIABLES.md` (motivo, periodo en replanteo), `evidencia/F2-volumenes-panel.md` (hipótesis `CIERRE` retirada, serie diaria y fecha estimada), `config/INVENTARIO.md` (§8 nombres de archivo esperados, §9 estado de hoy, §10 fechas inferidas y correspondencia de recordatorio y cancelación).
- Censo · 2026-11-12 · `conectores/lucidbot/via-b/censo_metadatos.js`: **preparado, no ejecutado**. Solo metadatos, HMAC en el navegador con sal escrita en un cuadro de diálogo, menos de 60 solicitudes por minuto, partes cada 2.000 contactos, reanudable por índice. Unas 6 horas para 20.000 contactos.
- Simulación · 2026-11-12 · `pruebas/test_via_b_simulado.py` ejecuta los dos scripts con node contra un panel ficticio (`pruebas/datos-sinteticos/via_b_simulador.js`): no sale texto, nombres ni identificadores; la prueba con un contacto detecta un contacto marcado como leído. **No sustituye la prueba real:** los nombres de campos y la forma de las solicitudes son los de la especificación §5.2, sin confirmar en esta cuenta.
- Cálculo de F2 · 2026-11-12 · `herramientas/botops/sesiones_auditoria.py` (11 pruebas sintéticas): sesiones, espera, mediana y P90, solo bot, sin respuesta, por mes, por tramo y por quién inicia; da además el último día con mensajes del bot en sesiones de pacientes, para confirmar la fecha de detención.
- F3 (diseño) · 2026-11-12 · `F3-diseno-muestra.md`, estado `propuesto`: 385 sesiones, 60 % en las cuatro semanas previas a la detención, más muestras complementarias. **F3 no está autorizada; no existe script de lectura de texto.**
- Borrador del informe · 2026-11-12 · `BORRADOR_INFORME_AUDITORIA_NEU.md`: Validaciones, Planeación, Plan de mejora y reactivación, Arquitectura propuesta (tres opciones con trade-offs). Cada afirmación rotulada. **Ninguna causa de la falla confirmada.**

- Plan de trabajo de reactivación · 2026-11-12 · Henry: «apruebo las mejoras que tú sugieres», «empieza ya», sin dañar recordatorio ni cancelación. Creado `../../propuestas/2026-11-12-reactivacion/` (`propuesta.md` con 11 frentes, `casos-prueba.json` con 27 casos sintéticos, `linea-base-protegidos.json`). Estado `propuesto`; nada aplicado en la cuenta; `politica.json` sigue en nivel 1.
- Línea de protección · 2026-11-12 · `herramientas/botops/linea_proteccion.py` (4 pruebas). Comprobado por la API: los 4 flujos «Neumocesar · …» existen con su nombre. Corrección: el nombre real lleva punto medio «·», no raya; corregido en inventario, borrador y este archivo.

- Lectura del panel · 2026-11-12 · Modo observación con el protocolo del alcance §3 (sin Ajustes, bandeja ni contactos; nada guardado). `config/LECTURA-PANEL-2026-11-12.md`: estado y fecha de cada flujo, contenido de 14 flujos y el prompt completo de la acción OpenAI de «Inicial». «Inicial» y «Suspension» se modificaron el 2026-10-06 (apoya la fecha estimada). Los 4 flujos protegidos no se abrieron.
- Rediseño · 2026-11-12 · Henry: «rediseña todo el chatbot», reutilizando lo actual, con formularios de Meta y alternativas. `../../propuestas/2026-11-12-reactivacion/rediseno.md`, `cambios/prompt-clasificador.md`, `cambios/mensajes-fijos.md`; `casos-prueba.json` con 39 casos. Estado `propuesto`. Diez hipótesis de diseño (D1 a D10), ninguna confirmada.

## A medias
- **Volúmenes por mes separando sesiones iniciadas por el bot y por el paciente:** el código está listo, pero no hay datos: dependen del censo. Las exportaciones del panel no distinguen quién inicia.
- F1: inventario parcial; falta el contenido de la configuración.

## Decisiones que esperan a Henry (no se avanzó ninguna puerta)
- Periodo en dos tramos (el censo está configurado para leer desde el 2026-07-01; se cambia en la constante `DESDE` si decide otro inicio).
- Visto bueno para lanzar el censo, después de la prueba con un contacto.
- Definición de «sesión iniciada por el bot» (primer mensaje saliente con `sentBy = 0`).
- Reparto de la muestra de F3 (60 % y 40 %) y tamaños de las complementarias.
- Autorización de F3.
- Opción de arquitectura para la reactivación (A recomendada de forma provisional).
- Confirmar la interpretación de «apruebo las mejoras»: A-01 a A-06 y opción A como dirección de trabajo; no es autorización de publicar.
- Para aplicar cambios en la cuenta: una persona sube el nivel en `politica.json` y nombra aprobadores; autorización escrita de la gerencia.
- Horas exactas del horario de atención y festivos (están en «Inicial»; no se leían con nitidez).
- Henry mira en Ajustes: si la respuesta automática global de IA está encendida y cuál es el flujo de respaldo.
- Cliente: contenido del mensaje informativo (sedes, horario, PQR, historia clínica), texto del límite clínico, y si acepta solicitudes fuera de horario.
- Tiempos de la escalera de formularios (5 y 10 minutos propuestos).

## Correspondencia de recordatorio y cancelación (por nombre e identificador; sin ver el contenido)
- Recordatorio: «Neumocesar · Recordatorio 24h» (1791662983825) y «Neumocesar · Recordatorio 3h» (1791667042107).
- Cancelación: «Neumocesar · Cancelación» (1791664030543).
- Relacionado: «Neumocesar · Alerta» (1791664355587).
- Los cuatro tienen identificadores que dan 2026-10-10, cuatro días después de la detención estimada. Hay flujos más antiguos con nombres parecidos («Flujo 24HRS», «Neumocesar confirmacion», «005b_Cancelar cita - NC», «REPROGRAMAR-CANCELAR»); cuáles están en producción es `POR VERIFICAR`.

## Requisitos de medición (Henry, 2026-11-12)
- Mediana y P90 de espera, y **por mes: sesiones solo bot y sesiones sin respuesta**, comparando septiembre con octubre y el tramo A con el tramo B, sin mezclarlos.
- **Separar siempre las sesiones que inicia el bot (recordatorios) de las que inicia el paciente.** Definición propuesta: inicia el bot si el primer mensaje de la sesión es saliente con `sentBy = 0`; inicia el paciente si es entrante; las que abre un asesor se cuentan aparte.
- SLA: no existe; se proponen valores en el plan a partir de la mediana y el P90 medidos.
- El horario no se usa en F2 hasta que Henry lo confirme.

## Requisitos del informe (Henry, 2026-11-12)
- Secciones pedidas para el borrador: Validaciones, Planeación, Plan de mejora y reactivación, Arquitectura propuesta del bot (con al menos una alternativa y sus trade-offs). Cada afirmación rotulada `VERIFICADO`, `HIPÓTESIS` o `POR VERIFICAR`.
- **Plan de reactivación:** causas confirmadas de la falla, correcciones, pruebas de aceptación con números internos, criterios objetivos para volver a encender el bot y piloto limitado antes del despliegue completo.
- Recordatorio y cancelación van en «lo que funciona y se conserva», **con la verificación de que cada cancelación queda registrada** (hoy `POR VERIFICAR`: no se sabe en qué sistema se registra).

## Puntos por validar (no son hallazgos)
- **PV-1 · Caída de octubre.** Movidas a humano: 2.728 en septiembre y 456 en octubre (−83 %). **La hipótesis de que la función `CIERRE` (creada el 2026-10-02) la explica queda retirada** hasta contrastarla con la fecha de detención. Con la fecha estimada, la caída empieza el 2026-10-06 y no el 2026-10-02: del 1 al 5 de octubre los eventos siguen en su nivel habitual.
- **PV-2 · Campos con datos sensibles** (etnia, discapacidad, historia clínica, foto del documento): validar la necesidad de cada uno y la autorización del titular (Ley 1581 de 2012, art. 6).
- **PV-3 · Cuatro campos cuyo nombre parece un dato personal** (un número con forma de celular y tres nombres de persona). No se transcriben.
- **PV-4 · 25 administradores para 3 equipos:** validar quiénes están activos, sus roles y su reparto por equipo.
- **PV-5 · Las 10 funciones de IA y la integración de OpenAI siguen activas** con el bot detenido. Cómo se detuvo es `POR VERIFICAR`; por nombre, el flujo «Suspension» sería el mecanismo.

## Bloqueos (qué falta · quién lo resuelve)
- **Prueba con un contacto (condición 1 de NEU-A02)** · Henry la ejecuta en la consola del panel · sin ella no hay censo, ni tiempos por mensaje, ni sesiones por mes.
- **Aprobación del periodo en dos tramos** · Henry.
- **Contenido de la configuración** (prompt del agente, instrucciones de las funciones de IA, flujo de transferencia con la rama de fuera de horario, miembros por equipo, reglas de cierre) · Henry lo copia a `config/` · la API solo da nombres e identificadores.
- **Horario de atención** · sale del flujo de transferencia que copie Henry; no se usa en F2 hasta que lo confirme.
- **Fallas que reportó la gerencia, cómo se detuvo el bot y quién atiende desde entonces** · Henry.
- **Permiso para leer texto de mensajes (F3)** · Henry · no autorizada.
- **Abrir una conversación en el panel la marca como leída** (traspaso `tareas/traspasos/2026-11-10T131158-coorsistemas-T-20261110-01.md`) · la vía A está descartada; la prueba con un contacto comprueba que la vía B no lo haga.
- **Mensajes de bot y humano por mes y corte de bandeja** · no están en las exportaciones del 2026-11-10; salen del censo.

## Decisiones
- 2026-11-12 · Henry aprueba F0. Vía B solo metadatos (NEU-A02); vía A descartada; F3 sin autorizar; NIT «SIN NIT»; SLA no existe; datos sensibles Sí.
- 2026-11-12 · Datos fuera del repositorio en `C:\Users\h.quintero\Documents\DESARROLLOS_IA\neumocesar\` (`fuentes/`, `minimizado/`, `entregables/`): esa carpeta no es un repositorio Git ni está dentro de uno. Henry no ha indicado otra ruta.
- 2026-11-12 · Puerta de higiene evaluada solo con archivos de neumocesar; la exclusión de dos archivos de otros clientes en la prueba general es temporal (tarea en el `HANDOFF.md` de la raíz).
- 2026-11-12 · Contexto nuevo (bot detenido): periodo en replanteo; hipótesis `CIERRE` retirada.
- 2026-11-12 · El informe gerencial preliminar v3 (`DESARROLLOS_IA/neumocesar/entregables/`) no tiene validación independiente; esta auditoría recalcula sus cifras.

## Cifras verificadas
- Ninguna con estado `verificado`: no hay medición por mensaje todavía.
- Contraste del panel (no resultados), `evidencia/F2-volumenes-panel.md`: contactos nuevos ago 852 · sep 1.004 · oct 1.244; movidas a humano ago 738 (desde el 24) · sep 2.728 · oct 456.

## Próximos pasos
1. (Hecho el 2026-11-12: todo lo que no requería el panel ni texto de mensajes.)
2. Henry ejecuta la prueba con un contacto (`conectores/lucidbot/via-b/README.md`) y entrega el resultado y los contadores de bandeja antes y después.
3. Henry aprueba o corrige el periodo en dos tramos.
4. Si la prueba no cambió nada: mostrar el script del censo (60 solicitudes/min, avance reanudable, HMAC en el navegador, solo metadatos) antes de lanzarlo.
5. Henry copia la configuración a `config/` e indica las fallas que reportó la gerencia.
6. Con el censo: F2 completa por tramo y por quién inicia la sesión. Después, Henry decide F3.
