# Rediseño del chatbot — Neumocesar

| Campo | Valor |
|---|---|
| Fecha | 2026-11-12 |
| Estado | `propuesto` · nada aplicado en la cuenta |
| Base | Lectura del panel del 2026-11-12: `../../auditorias/2026-11/config/LECTURA-PANEL-2026-11-12.md` |
| Encargo de Henry | Rediseñar todo el chatbot reutilizando lo actual; mantener los formularios de Meta para capturar datos y documentos; dar alternativas a quien no los llene |
| No se toca | Los cuatro flujos de «Kiara · Recordatorios» y lo que usen |

## 1. Qué es el bot hoy

Un bot de recepción y derivación. La IA saluda y clasifica; los flujos piden los datos con dos formularios de Meta (**REGISTRO** del paciente y **Solicitar Cita**) y entregan la conversación a un asesor del equipo «EN ESPERA», que es quien asigna la cita. Los servicios, el horario y los textos ya están en los flujos.

## 2. Qué puede haber fallado

Son **hipótesis de diseño** sacadas de leer la configuración. Ninguna está confirmada: falta contrastarlas con conversaciones y con lo que reportó la gerencia.

| # | Lo observado en la configuración (`VERIFICADO`) | Efecto probable para el paciente (`HIPÓTESIS`) |
|---|---|---|
| D1 | Una IA (modelo pequeño) debe escribir el saludo oficial «palabra por palabra» y decidir cuándo repetirlo | Saludos alterados, repetidos o a destiempo |
| D2 | Todo mensaje del paciente pasa por la IA en un ciclo hasta que una herramienta lo saca a un flujo | Respuestas distintas ante lo mismo; conversaciones que dan vueltas |
| D3 | Cualquier consulta que no sea cita o resultados (dirección, horario, precio, certificado, PQR) recibe «este canal es exclusivo para citas, llame a la línea» y la herramienta `CIERRE` cierra el chat. Creada el 2026-10-02, cuatro días antes de la detención estimada | El paciente siente que el bot lo despacha y le cierra |
| D4 | El prompt ordena responder a todo adjunto «solo podemos atenderte con mensajes de texto», pero AGENDAR pide la orden médica en foto o PDF, y «Inicial» transcribe audios y analiza imágenes | Mensajes contradictorios; documentos rechazados o leídos por la IA |
| D5 | En AGENDAR y AGENDARPARTICULAR, la salida de quien no llena «Solicitar Cita» está sin conectar | El paciente queda sin respuesta |
| D6 | En REGISTRO, quien no llena el formulario espera 40 minutos antes de pasar a un asesor | Abandono |
| D7 | Fuera de horario, al minuto se limpia y se archiva la conversación | La solicitud se pierde; el paciente debe volver a empezar |
| D8 | El agente predeterminado solo tiene el texto por defecto de la plataforma | Si la respuesta automática global está encendida, responde una IA sin reglas (`POR VERIFICAR` en Ajustes) |
| D9 | La IA analiza imágenes que pueden ser órdenes médicas o historias clínicas | Tratamiento de datos de salud por un tercero sin necesidad |
| D10 | Conviven la serie «NC», «Inicial - copy» y flujos con cambios sin publicar, todos activos | Riesgo de que un disparador viejo responda |

## 3. Principios del rediseño

1. **El menú lo envía un flujo, no la IA.** Texto fijo con botones: el saludo oficial queda idéntico siempre.
2. **La IA solo clasifica el texto libre.** Devuelve una etiqueta; no redacta, no saluda, no cierra.
3. **Nadie queda sin salida.** Todo mensaje que espera respuesta tiene rama de tiempo.
4. **Los formularios de Meta siguen siendo la vía principal**, con dos alternativas escalonadas.
5. **Ninguna consulta termina en cierre automático.** Lo que el bot no resuelve va a un mensaje informativo aprobado o a un asesor.
6. **Los documentos no pasan por la IA.**
7. **Recordatorio y cancelación siguen separados**, como hoy.

## 4. Recorrido propuesto

```
Paciente escribe
  └─ INICIAL v3 (copia de «Inicial»)
       1. Espera 5 s                                   [se conserva]
       2. Política de datos, una sola vez              [se conserva]
       3. Horario L–V y sábado                         [se conserva]
            ├─ fuera de horario → mensaje + «Resultados» + «Dejar mi solicitud»   [cambia]
            └─ dentro de horario
       4. MENÚ FIJO con botones                        [nuevo: reemplaza el saludo de la IA]
            ├─ botón → fija Seleccion → Main / Router  [se conserva]
            └─ texto libre → CLASIFICADOR (IA)         [nuevo: reemplaza el prompt actual]
                   ├─ etiqueta de opción → igual que el botón
                   ├─ INFO → mensaje informativo + menú
                   ├─ ASESOR o CLINICO → flujo ASESOR
                   └─ NO_CLARO → menú otra vez; a la segunda, ASESOR
  └─ Main → LoadUser / CreateUserA → FORMULARIO (REGISTRO) → CreateUserB   [se conserva]
  └─ Router → AGENDAR · AGENDARPARTICULAR · RESULTADOS · REPROGRAMAR-CANCELAR · ASESOR
  └─ Asesor atiende → Cerrar Exitoso / Cerrar Perdido                       [se conserva]
```

## 5. Qué se reutiliza y qué cambia

| Pieza actual | Decisión | Cambio |
|---|---|---|
| Inicial | **Copiar y modificar** («Inicial v3»); el original queda intacto para volver atrás | Quitar el ciclo de IA; añadir menú fijo y clasificador; quitar el análisis de imágenes y la respuesta con voz |
| Espera de 5 s, política de datos, etiqueta `admin`, condiciones de horario | Reutilizar tal cual | Ninguno |
| Mensaje de fuera de horario | Reutilizar el texto | Añadir el botón «Dejar mi solicitud» (§7) y quitar el archivo al minuto |
| Main, LoadUser, CreateUserB, Router | Reutilizar tal cual | Router: conectar la salida «ninguna» al menú |
| FORMULARIO (REGISTRO) | Reutilizar | Acortar la espera y añadir las alternativas (§6) |
| CreateUserA | Reutilizar | Retirar la rama de IA desconectada |
| AGENDAR, AGENDARPARTICULAR | Reutilizar: formulario «Solicitar Cita», categorías, documentos, nota al asesor, embudos | Conectar la salida de quien no llena el formulario (§6); rama de tiempo en la petición de documentos |
| RESULTADOS | Reutilizar tal cual | Ninguno |
| REPROGRAMAR-CANCELAR, ASESOR | Reutilizar tal cual | Añadir en el mensaje el tiempo de espera esperado, cuando haya SLA |
| Cerrar Exitoso, Cerrar Perdido, Cierre Silencio, Flujo 24HRS | Reutilizar tal cual | Ninguno |
| Suspension | Conservar como interruptor de emergencia | Ninguno |
| Prompt de la acción OpenAI de «Inicial» | **Reemplazar** por el clasificador (`cambios/prompt-clasificador.md`) | Reglas clínicas, de no inventar y de ignorar instrucciones se conservan |
| Herramientas `FLUJOAGENDAR`, `FLUJOCITAASESOR`, `FLUJOPARTICULAR`, `FLUJORESULTADOS`, `FLUJOASESOR` | Dejan de usarse en el camino principal: el flujo decide con una condición sobre la etiqueta | Se desactivan al final, no antes |
| Herramientas `CIERRE` y `FinalizarConversacion` | **Retirar de la IA** | El cierre queda en manos del asesor o de una regla de tiempo |
| `Registrar_Usuario`, `Registrar_Usuario2` | `POR VERIFICAR` si algo las usa | Decidir al ver «Herramientas de IA» |
| Agente predeterminado | Sin uso | Henry confirma en Ajustes que la respuesta automática global está apagada |
| Serie «NC», «Inicial - copy», `002_Finalizado - Silencioso` | Candidatos a archivar | Solo después del mapa de dependencias: los flujos de recordatorio podrían usar alguno (por ejemplo `001a` y `001b`) |
| Kiara · Recordatorios (4 flujos) | **No se tocan** | Ninguno |

## 6. Formularios de Meta y alternativas

Los dos formularios siguen siendo la primera opción: dan datos estructurados y validados.

**Escalera para REGISTRO y para «Solicitar Cita» (la misma en los dos):**

| Paso | Cuándo | Qué recibe el paciente |
|---|---|---|
| 1 | Al llegar | Mensaje actual con el botón del formulario **y dos botones más:** «No puedo abrirlo» y «Hablar con un asesor» |
| 2 | 5 minutos sin llenar | Un solo recordatorio con los mismos tres botones |
| 3 | «No puedo abrirlo», o 10 minutos más sin llenar | **Captura por chat:** preguntas una por una con el paso «Obtener información del usuario» |
| 4 | «Hablar con un asesor», tres respuestas inválidas seguidas, o 10 minutos sin responder en la captura por chat | Flujo ASESOR con etiqueta `FormularioPendiente` y nota de qué falta |

Hoy esto existe a medias: REGISTRO recuerda a los 20 minutos y pasa a asesor a los 40; «Solicitar Cita» no tiene salida. Los tiempos propuestos (5 y 10 minutos) son un punto de partida; se ajustan con el censo.

**Captura por chat (flujo nuevo, `CAPTURA-CHAT`):**

- Pide solo lo mínimo para que un asesor pueda continuar: tipo de documento (botones), número de documento, nombre completo, EPS o particular (botones), y para la cita, categoría (lista con las cinco actuales) y servicio.
- Guarda en los **mismos campos** que llenan los formularios, para que CreateUserB, AGENDAR y la nota al asesor funcionen sin cambios.
- No pide por chat sexo, género, discapacidad, etnia ni régimen: si la IPS los necesita, los completa el asesor o el formulario más tarde. Menos datos sensibles escritos en una conversación.
- Cada pregunta valida el formato y admite dos reintentos.
- Sin IA. La rama de IA desconectada de CreateUserA no se usa: recoger documentos de identidad con una IA generativa es más difícil de probar y de auditar.

**Por qué alguien no llena el formulario** (causas conocidas de la plataforma de WhatsApp, a confirmar con el censo): versión antigua de la aplicación, uso desde WhatsApp Web o de escritorio, dificultad con formularios, o abandono. El botón «No puedo abrirlo» cubre las tres primeras sin hacer esperar.

**Documentos (orden médica, historia clínica):**

- Se siguen pidiendo en el chat, en foto o PDF, como hoy.
- En «Inicial v3» el archivo o la imagen **no va a la IA**: si el paciente está en la etapa de documentos se guarda y se confirma recepción; si no, se le dice que se le pedirán más adelante.
- Alternativas: «No la tengo a la mano» → pasa al asesor con la nota «documentos pendientes»; 15 minutos sin enviar → lo mismo. Nadie queda detenido por un documento.
- Audios: se conserva la transcripción si el cliente la quiere; la respuesta con voz se retira. Decisión del cliente.

## 7. Fuera de horario

Hoy: mensaje, opción de resultados y archivo al minuto. Propuesta: el mismo mensaje con dos botones, «Resultados» (igual que hoy) y «Dejar mi solicitud». El segundo permite registrarse y llenar «Solicitar Cita»; la conversación queda en «EN ESPERA» con la etiqueta `RecordatorioHorario` para que el equipo la atienda al abrir, y el paciente recibe un mensaje claro de cuándo le responderán. Requiere decisión del cliente: implica que el equipo empiece el día con una cola.

## 8. Consultas que no son citas

Reemplaza a `CIERRE`. Un mensaje fijo con la información que el cliente apruebe (sedes, horario de atención, línea telefónica, cómo pedir copia de historia clínica, canal de PQR) seguido del menú. Si el paciente insiste, ASESOR. El contenido lo entrega y aprueba el cliente; el bot no lo redacta ni lo inventa. Borrador de estructura en `cambios/mensajes-fijos.md`.

## 9. Límites que se mantienen

- Sin orientación clínica ni interpretación de resultados: van a un asesor.
- Sin precios, sedes, horarios ni profesionales que no estén en un mensaje aprobado.
- La cita la confirma una persona; el bot nunca dice «tu cita quedó agendada».
- Mensaje de urgencia vital: si el clasificador marca CLINICO con señales de urgencia, mensaje fijo de acudir a urgencias antes de transferir. Texto por aprobar con el cliente.

## 10. Orden de construcción (cuando haya autorización)

1. Duplicar «Inicial» → «Inicial v3» y dejarla inactiva. Guardar en `versiones/` el prompt actual y las capturas de cada flujo que se vaya a cambiar.
2. Construir `CAPTURA-CHAT` y el menú fijo.
3. Conectar las salidas pendientes en AGENDAR, AGENDARPARTICULAR, FORMULARIO y Router **sobre copias**.
4. Cargar el prompt del clasificador en la acción OpenAI de la copia.
5. Probar con números internos mediante la etiqueta `admin` o una condición por teléfono de prueba (PRU-05), con «Suspension» todavía respondiendo a los pacientes.
6. Evaluación independiente con `casos-prueba.json`.
7. Piloto y despliegue según `propuesta.md` y el borrador del informe §3.4.

Antes y después de cada paso: línea de protección de los cuatro flujos de recordatorio y cancelación.

## 11. Capacidades de LucidBot que usa y su estado

| Capacidad | Procedimiento | Estado |
|---|---|---|
| Mensaje con botones y lista | FLU-03 | Documentado; **observado en esta cuenta** (Main y AGENDAR ya lo usan) |
| Botón que abre un formulario de Meta | — | **Observado en esta cuenta**; no está en la base de conocimiento común |
| Paso «Obtener información del usuario» con validación | FLU-04 | Documentado; sin comprobar en cuenta |
| Rama de tiempo cuando el paciente no responde | FLU-06, WA-07 | Observado en esta cuenta (FORMULARIO usa «Wait» de 20 minutos) |
| Acción OpenAI «Generar texto» que guarda la respuesta en un campo | IA-03 | **Observado en esta cuenta** |
| Condición sobre el valor de un campo | FLU-05 | Observado en esta cuenta |
| Duplicar un flujo y restaurar una versión | FLU-08, FLU-02 | Documentado; sin comprobar |
| Límite de botones por mensaje de WhatsApp (tres) y de filas en una lista (diez) | — | Regla de la plataforma de WhatsApp; a comprobar al construir. Por eso el menú va como lista |

## 12. Lo que no sé todavía

- Las horas exactas del horario y si hay festivos.
- Qué campos devuelven los dos formularios de Meta y si se pueden editar desde LucidBot o desde Meta.
- A qué flujo lleva cada herramienta de IA y qué hacen `CIERRE` y `FinalizarConversacion` por dentro.
- Cómo se desvía hoy el tráfico a «Suspension».
- Si los recordatorios dependen de `001a`, `001b`, «Gestion Cita» o «Neumocesar confirmacion».
- Qué pasa cuando un paciente responde con texto libre a un recordatorio.
- Si las hipótesis D1 a D10 coinciden con lo que vio la gerencia.
