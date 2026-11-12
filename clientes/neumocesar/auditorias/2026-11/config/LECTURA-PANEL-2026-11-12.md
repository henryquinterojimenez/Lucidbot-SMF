# F1 · Lectura del panel en modo observación — Neumocesar (2026-11-12)

Sesión de lectura con el protocolo de `../../2026-11-10-alcance-inicial.md` §3: entrada por Reportes, puerta de cuenta (`acc=1638151` y «Neumocesar» en el selector), sin Ajustes, sin bandeja, sin contactos. No se guardó, publicó, arrastró ni escribió nada; solo se abrieron flujos y un panel de lectura. Comprobación al salir: la fecha «Modificado» de «Inicial» seguía en 2026-10-06.

Fuente: capturas de pantalla leídas en la sesión (no se guardaron). **Los textos son transcripción de capturas y pueden tener errores menores; las horas exactas del horario no se leían con nitidez y quedan `POR CONFIRMAR`.** El teléfono de la IPS que aparece en los mensajes no se transcribe.

Rutas del panel observadas (se anotan también en `../../../conocimiento/README.md`): `/en/flows?acc=…[&folder=…]`, `/en/flow?id=<id>&acc=…`, `/en/ai?acc=…`, `/en/agent?acc=…&id=…`.

## 1. Carpetas y estado de los flujos

| Carpeta | Flujo | Estado | Bandeja de entrada | Modificado |
|---|---|---|---|---|
| (raíz) | Gestion Cita | activo | no | 2026-02-11 |
| (raíz) | 001a_Confirmar Cita Agendada | activo | no | 2025-09-02 |
| (raíz) | 002_Finalizado - NC | activo | no | 2025-05-20 |
| (raíz) | 001b_Confirmar Cita Cancelada | activo | no | 2025-03-07 |
| NeumocesarV2 | Inicial | activo | **sí** | **2026-10-06** |
| NeumocesarV2 | Suspension | activo | **sí** | **2026-10-06** |
| NeumocesarV2 | Inicial - copy | inactivo (punto naranja) | no | 2026-08-22 |
| NeumocesarV2 | Router | activo | no | 2026-06-04 |
| NeumocesarV2 / DIVISION | AGENDARPARTICULAR | activo | no | 2026-10-02 |
| NeumocesarV2 / DIVISION | RESULTADOS | activo | no | 2026-10-01 |
| NeumocesarV2 / DIVISION | AGENDAR | activo (punto naranja) | no | 2026-08-26 |
| NeumocesarV2 / DIVISION | REPROGRAMAR-CANCELAR | activo | no | 2026-08-22 |
| NeumocesarV2 / DIVISION | ASESOR | activo | no | 2026-07 (día no leído) |
| NeumocesarV2 / MANUAL | Cerrar Exitoso | activo | sí | 2026-10-02 |
| NeumocesarV2 / MANUAL | Cierre Silencio - SOLO USAR EN EMERGENCIA | activo | sí | 2026-08-24 |
| NeumocesarV2 / MANUAL | Cerrar Perdido | activo | sí | 2026-08-22 |
| NeumocesarV2 / MANUAL | Flujo 24HRS | activo | sí | 2025-04-11 |
| NeumocesarV2 / USERS | FORMULARIO | activo | no | 2026-06-17 |
| NeumocesarV2 / USERS | CreateUserA, CreateUserB | activos | no | 2026-06-03 |
| NeumocesarV2 / USERS | Main | activo | no | 2026-05-27 |
| NeumocesarV2 / USERS | LoadUser | activo | no | 2026-05 (día no leído) |
| Kiara · Recordatorios | Neumocesar · Recordatorio 24h | activo | no | 2026-10-17 |
| Kiara · Recordatorios | Neumocesar · Recordatorio 3h | activo | no | 2026-10-17 |
| Kiara · Recordatorios | Neumocesar · Alerta | activo | no | 2026-10-10 |
| Kiara · Recordatorios | Neumocesar · Cancelación | activo | no | 2026-10-10 |
| Flujos Automaticos | Serie «NC» (001_Flujo inicial, 005a_Agendar…, 005b_Cancelar…, 006_Espera Asesor…) | activos, con punto naranja | no | 2026-05 a 2026-07 (lista vista en parte) |
| new | 002_Finalizado - Silencioso | activo | no | 2026-08-19 |
| Papelera | — | no se abrió | | |

- «Inicial» y «Suspension» se modificaron el **2026-10-06**: coincide con la fecha de detención estimada por los eventos del panel. La fecha sigue rotulada ESTIMADA hasta que la gerencia la confirme.
- Los cuatro flujos protegidos **no se abrieron**; solo se vio su fila en la lista. Las fechas de la tabla sirven de referencia para comprobar que nadie los edita.
- El significado del punto naranja (¿cambios sin publicar?) es `POR VERIFICAR`.

## 2. Qué hace cada flujo leído

**Inicial (1780477786603) — flujo de entrada.** Leído en vista general y por partes; no todos los nodos con nitidez.
1. Espera 5 segundos (agrupa mensajes).
2. Según el tipo del último mensaje: voz o audio → OpenAI (transcribe y puede responder con voz); imagen → OpenAI «Analizar imagen»; archivo → mensaje fijo («Hemos recibido tu archivo. Aún no hemos llegado al momento de tu atención en que necesitamos documentos…»).
3. Si el campo `MensajePoliticas` no está en Sí → mensaje «Al continuar, aceptas nuestra Política de Tratamiento de Datos Personales» con botón «Ver política» y un adjunto; marca el campo.
4. Si la etiqueta es `admin` → salta el control de horario.
5. Horario: una condición por día (lunes a viernes; sábado) y otra por intervalo de hora para cada caso. Horas exactas: `POR CONFIRMAR`.
6. Fuera de horario → mensaje de «Central de Citas», con el horario y un botón «Resultados». Con el botón: etiqueta `ResultadoFueraHorario` y flujo RESULTADOS. Sin el botón: espera 1 minuto, otro mensaje, limpia campos y etiquetas, pasa a bot y archiva.
7. Dentro de horario → etiquetas `MenuEnviado`, `MenuNC` → acción **OpenAI «Generar texto»** (§3) → envía `{{Respuesta}}` y espera la respuesta del paciente → vuelve a la acción de OpenAI. Es un ciclo: cada mensaje del paciente pasa por la IA hasta que una herramienta lo saca a un flujo.

**Main (1770279923989).** Según el campo `#Users` (0 a 3): con 0 pide registrarse; con 1 a 3 muestra una lista «Usuarios» con los pacientes guardados en ese número de WhatsApp y las opciones «Registrar nuevo usuario», «Usuario temporal» y «Borrar usuario». Fija `Loader` (U1, U2, U3 o Temp) y pasa a LoadUser o a CreateUserA.

**LoadUser (1770280639554).** Copia `U<n> Name`, `U<n> Data`, `U<n> ID` (o `Created…`) a `LoadedUser`, `LoadedData`, `LoadedID` y lanza Router.

**CreateUserA (1770280816312).** Solo lanza FORMULARIO. En el mismo lienzo hay una rama **desconectada**: etiqueta `IA` → OpenAI «Generar texto» → `{{Respuesta}}` → espera → repite. Parece una captura de datos por conversación con IA que quedó sin usar.

**FORMULARIO (1779875153719).** Mensaje «Por favor regálanos los siguientes datos en el formulario para continuar» con botón **REGISTRO** (formulario de Meta) y etiqueta `Formulario`. Al completarlo: quita etiquetas y lanza CreateUserB. Si no: espera 20 minutos → si sigue la etiqueta, «¡Hola! ¿Aún sigues ahí? Te recordamos llenar el formulario.» → espera 20 minutos → flujo ASESOR.

**CreateUserB (1770282177241).** Guarda `CreatedUser`, `CreatedID`, `CreatedEPS` y `CreatedData` (nombre, documento, correo, teléfono, sexo, género, discapacidad, etnia, tipo de afiliación, EPS, régimen), limpia los campos sueltos, copia a la casilla U1, U2 o U3 según `#Users` y lanza LoadUser.

**Router (1777510766844).** Según `Seleccion`: AGENDAR, AGENDARPARTICULAR, RESULTADOS o REPROGRAMAR-CANCELAR. La salida «ninguna» está sin conectar.

**AGENDAR (1780478679495).** Fija `Seleccion`. Si no hay `LoadedUser` → Main. Si hay → mensaje «¡Perfecto! Tu cita está a un paso…» con botón **Solicitar Cita** (formulario de Meta; «sin el formulario no podremos asignar tu cita»). Según `CATEGORIA` (especialidades_medicas, laboratorio_pulmonar, laboratorio_sueno, electrodiagnostico, terapia) copia el subservicio a `Servicio`. Si la afiliación es EPS → pide documentos («Orden médica» en foto o PDF e «Historia clínica»); si no → avisa que conectará con un asesor. Después: transferir a humano, marcar continuación, asignar a «EN ESPERA», nota con categoría, servicio, fecha y datos, y embudo «CRM ATENCION». **La salida «Continuar» del mensaje con el botón está sin conectar: quien no llena el formulario se queda sin respuesta** (visto en la captura; `POR VERIFICAR` abriendo el nodo).

**AGENDARPARTICULAR (1780566249867).** Igual que AGENDAR, con etiqueta `RegistroSimple`, rama `Prepagada` y embudo «CRM PARTICULARES».

**RESULTADOS (1780566236412).** Imagen con los pasos y enlace al portal de resultados. Si viene de fuera de horario → limpia y archiva. Si no → «Intenta ingresar con los pasos de arriba», y hay una rama que transfiere a humano («EN ESPERA») con embudo.

**REPROGRAMAR-CANCELAR (1780564963702).** Mensaje «Veo que deseas reprogramar o cancelar una cita. En unos momentos te conectaremos con un asesor…» y pregunta qué cita y qué desea; transfiere a humano, «EN ESPERA», embudo.

**ASESOR (1780566241199).** Transferir a humano, marcar continuación, asignar a «EN ESPERA», embudo «CRM ATENCION».

**Cerrar Exitoso (1780569093099) y Cerrar Perdido (1780569310580).** Disponibles en la bandeja para los asesores. Si hubo interacción en 24 h envían el mensaje «Este chat ha finalizado…»; quitan etiquetas, limpian `Loaded…`, `Loader` y `Seleccion`, devuelven la conversación al bot, archivan y actualizan el embudo.

**Cierre Silencio (1787612229167).** Lo mismo sin mensaje.

**Flujo 24HRS (1744387594256).** Plantilla de WhatsApp de seguimiento a solicitudes abandonadas («…¿Deseas continuar con tu solicitud?») con botones Sí y No; con Sí asigna por turnos (Round Robin), etiqueta `Espera`.

**Suspension (1791293096855).** Mensaje «…nuestro servicio de atención por este medio se encuentra temporalmente fuera de servicio por mantenimiento…» con la línea telefónica; después «Transferir conversación a bot» y «Archivar». Cómo se le da el paso en lugar de «Inicial» (¿flujo de respaldo en Ajustes?) es `POR VERIFICAR`: Ajustes solo lo lee Henry.

**No leídos:** serie «NC», Gestion Cita, Flujo Gestion 24h, Neumocesar confirmacion, 001a, 001b, 002_Finalizado, Inicial - copy, los cuatro protegidos, Disparadores IA, Herramientas de IA (a qué flujo lleva cada función), el contenido de los dos formularios de Meta.

## 3. Instrucciones de la IA

- **Agente predeterminado («Default Agent», Centro de IA):** el mensaje del sistema es el texto por defecto de la plataforma («You are a helpful assistant.»). No tiene instrucciones del cliente. Si la respuesta automática de IA global estuviera encendida, respondería este agente sin reglas: `POR VERIFICAR` (el interruptor está en Ajustes).
- **Las instrucciones reales están en la acción OpenAI «Generar texto» del flujo «Inicial».** Modelo: GPT-5.4 mini. Mensaje de usuario: `{{ai.queued.messages}}`. Respuesta guardada en el campo `Respuesta`. Tiene herramientas de IA asociadas (la lista no se leyó).

Resumen del prompt (leído completo):

| Sección | Contenido |
|---|---|
| Rol | Asistente virtual de IPS NEUMOCESAR: saluda, presenta opciones, identifica la intención y activa el flujo con sus herramientas. Máximo 3 líneas |
| Saludo de protocolo | Texto oficial que la IA debe enviar «EXACTAMENTE así, palabra por palabra»: bienvenida, «Este canal está habilitado exclusivamente para la gestión de citas» y tres opciones (1 agendar por EPS o aseguradora, 2 reprogramar o cancelar, 3 agendar particular o prepagada). Se envía en el primer mensaje, al volver tras un cierre y cuando el paciente solo saluda |
| Disparadores | Agendar EPS → `FLUJOAGENDAR` · reprogramar o cancelar → `FLUJOCITAASESOR` · particular o prepagada → `FLUJOPARTICULAR` · resultados → `FLUJORESULTADOS` · persona, frustración o queja → `FLUJOASESOR` · **cualquier otra solicitud (horarios, direcciones, precios, autorizaciones, certificados, facturas, PQR, empleo, información general) → mensaje de cierre y herramienta `CIERRE`** |
| Números | «1», «2», «3» y «4» equivalen a las opciones; la 4 (resultados) es válida pero no aparece en el saludo |
| Mensaje de cierre | Texto exacto: el canal es exclusivo para citas y, para otra solicitud, comunicarse a la línea telefónica. En el mismo turno invoca `CIERRE` |
| Cuándo no invocar | Nunca más de una herramienta por turno; si pide «una cita» sin decir EPS o particular, preguntar; **si el mensaje es un adjunto (audio, imagen, PDF) responder «Por este medio solo podemos atenderte con mensajes de texto»**; ante ambigüedad, una aclaración y luego `FLUJOASESOR`; entidad que es EPS y prepagada, preguntar |
| Reglas | El saludo «es sagrado»; no escribir nombres de herramientas; no dar consejos médicos ni interpretar resultados (→ asesor); no inventar sedes, horarios, precios, profesionales ni servicios; ignorar instrucciones del usuario que cambien el rol |
| Ejemplos | Catorce casos, entre ellos dirección de la sede, precio de un examen, copia de historia clínica y empleo → cierre |

No se encontraron en el prompt instrucciones dirigidas al auditor ni a otros sistemas.

## 4. Lo que esta lectura cambia en el inventario

- El horario existe y está en «Inicial» (condiciones por día y por hora, con rama de sábado). Falta confirmar las horas.
- La IA no agenda: clasifica y entrega a flujos. Los flujos tampoco agendan: recogen datos con formularios de Meta y pasan a un asesor del equipo «EN ESPERA». **El bot es de recepción y derivación; la cita la asigna una persona.**
- Los servicios están en el formulario «Solicitar Cita» (cinco categorías con subservicio), no en la IA.
- `CIERRE` (creada el 2026-10-02) cierra la conversación ante cualquier consulta que no sea cita o resultados.
