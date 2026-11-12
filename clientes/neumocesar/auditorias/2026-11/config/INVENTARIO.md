# F1 · Inventario de configuración — Neumocesar (cuenta 1638151)

**Estado: parcial.** Fuente única hasta ahora: la API oficial (vía D), lecturas `GET` del 2026-11-10 guardadas fuera de Git en `DESARROLLOS_IA/neumocesar/fuentes/api-2026-11-10/`. La API entrega **listas de nombres e identificadores**, no el contenido de los flujos ni las instrucciones del agente. Lo que no se pudo leer queda `POR VERIFICAR` y depende de que una persona lo copie desde el panel a esta carpeta (F1, especificación §7).

Estados: `existe` (visto en la fuente) · `no existe` (la fuente lo devuelve vacío) · `POR VERIFICAR` (la fuente no lo cubre).

## 1. Resumen por componente

| Componente | Estado | Qué se sabe | Fuente |
|---|---|---|---|
| Prompt principal e instrucciones del agente | `POR VERIFICAR` | `GET /agents/` respondió 404; no hay texto de instrucciones | `agents.json` |
| Base de conocimiento | `POR VERIFICAR` | Archivos de agentes: 0. Existe un flujo de sistema de preguntas frecuentes (id 15); su contenido no es legible por la API | `agents_files.json`, `accounts_flows.json` |
| Flujos | `existe` | 40 flujos (§2). Contenido, condiciones y nodos: `POR VERIFICAR` | `accounts_flows.json` |
| Funciones de IA | `existe` | 10, todas activas (§3) | `agents_functions.json` |
| Servidores MCP | `no existe` | 0 | `agents_mcp.json` |
| Variables y campos personalizados | `existe` | 121 campos (§4) | `accounts_custom_fields.json` |
| Etiquetas | `existe` | 23 (§5) | `accounts_tags.json` |
| Equipos | `existe` | 3: «Call Center» (1154), «EN ESPERA» (1942), «FUERA DE HORARIO» (1491). Miembros por equipo: `POR VERIFICAR` | `accounts_teams.json` |
| Administradores y roles | `existe` | 25 administradores; 22 marcados disponibles y 3 no. La API no trae rol. Nombres y correos no se copian | `accounts_admins.json` |
| Reglas de asignación y transferencia | `POR VERIFICAR` | Solo indicios: función `connect_user_to_human`, flujos «ASESOR» y «006_Espera Asesor - NC», equipo «EN ESPERA» | Nombres |
| Horarios | `POR VERIFICAR` | Ver §6 | Nombres |
| Archivo automático | `POR VERIFICAR` | Indicios: flujos «Cerrar Exitoso», «Cerrar Perdido», «Cierre Silencio - SOLO USAR EN EMERGENCIA», «002_Finalizado - Silencioso»; funciones `CIERRE` y `FinalizarConversacion` | Nombres |
| Mensajes fijos y plantillas | `POR VERIFICAR` | Indicios: flujos «Neumocesar — Recordatorio 24h», «— Recordatorio 3h», «— Cancelación», «— Alerta», «Neumocesar confirmacion» | Nombres |
| Difusiones | `no existe` | 0 | `broadcasts.json` |
| Calendarios de la plataforma | `no existe` | 0 (la agenda de citas, si existe, está en otro sistema: `POR VERIFICAR`) | `calendars.json` |
| Embudos (pipelines) | `existe` | 4: «CRM ATENCION», «CRM PARTICULARES», «Electrodiagnóstico», «Laboratorio Pulmonar» | `pipelines.json` |
| Integraciones | `existe` | Activas: OpenAI y Google Sheets. Inactivas: Gemini, Claude, xAI, DeepSeek, correo | `accounts_integrations.json` |
| Webhooks y solicitudes externas | `POR VERIFICAR` | Están dentro de los flujos. Indicios: campos `alerta_workflow`, `alerta_error`, `TipoERP` | Nombres |
| Canales | `existe` | WhatsApp y Webchat (exportación del panel, `contact_by_channel.csv`) | Panel 2026-11-10 |

## 2. Flujos (40)

Tres generaciones de nombres conviven; cuáles están en uso es `POR VERIFICAR` (hipótesis: la serie numerada «- NC» es la más antigua, por sus identificadores más bajos).

| Grupo | Flujos (id) |
|---|---|
| Serie numerada «NC» | 001_Flujo inicial - NC (1740935333240) · 001a_Confirmar Cita Agendada (1740957409547) · 001b_Confirmar Cita Cancelada (1741103488016) · 002_Menu - NC (1740935349473) · 002_Finalizado - NC (1740948464980) · 002_Finalizado - Silencioso (1749023268169) · 003_Consultar Usuario - NC (1740935352970) · 004_Router - NC (1740954156649) · 005a_Agendar cita - NC (1740935356582) · 005a_Agendar Particular (1749053682715) · 005b_Cancelar cita - NC (1740959039967) · 005c_Consultar Resultados - NC (1740954362715) · 005d_Cita Activa - NC (1753994553918) · 006_Espera Asesor - NC (1740956105227) · --Registrado - NC (1740935373137) |
| Serie en mayúsculas | AGENDAR (1780478679495) · AGENDARPARTICULAR (1780566249867) · ASESOR (1780566241199) · RESULTADOS (1780566236412) · REPROGRAMAR-CANCELAR (1780564963702) · FORMULARIO (1779875153719) · Inicial (1780477786603) · Router (1777510766844) · Cerrar Exitoso (1780569093099) · Cerrar Perdido (1780569310580) |
| Usuarios y carga | Main (1770279923989) · LoadUser (1770280639554) · CreateUserA (1770280816312) · CreateUserB (1770282177241) |
| Ventana de 24 h y gestión | Flujo 24HRS (1744387594256) · Flujo Gestion 24h (1769552961416) · Gestion Cita (1769554407546) · Neumocesar confirmacion (1769552729496) |
| Notificaciones «Neumocesar —» | Recordatorio 24h (1791662983825) · Recordatorio 3h (1791667042107) · Cancelación (1791664030543) · Alerta (1791664355587) |
| Otros | Suspension (1791293096855) · Cierre Silencio - SOLO USAR EN EMERGENCIA (1787612229167) · SYSTEM - List of frequently asked questions (15) |

## 3. Funciones de IA (10, todas activas)

| Función (id) | Creada |
|---|---|
| connect_user_to_human (1) | 2023-07-25 (de plataforma) |
| Registrar_Usuario (899329) · Registrar_Usuario2 (499956) | 2025-03-07 |
| FinalizarConversacion (135231) | 2026-06-03 |
| FLUJOAGENDAR (133381) · FLUJOASESOR (134556) · FLUJOCITAASESOR (181793) · FLUJOPARTICULAR (144487) · FLUJORESULTADOS (165544) | 2026-06-04 |
| CIERRE (176596) | 2026-10-02 (dentro del periodo auditado) |

A qué flujo lleva cada función: `POR VERIFICAR`.

## 4. Campos personalizados (121)

Por tipo de la API (código sin documentar): `0` = 104 · `1` = 8 · `2` = 2 · `3` = 2 · `4` = 2 · `5` = 1 · `-1` = 2.

Hechos observados en los **nombres** de los campos (no se leyó ningún valor de contacto):

- **Datos sensibles de salud e identificación como campos del bot:** «Historia Clinica», «Documento», «NumDoc», «TipoDoc», «FotoDoc», «Datos FotoDoc», «Fecha nacimiento», «Discapacidad», «Etnia», «EPS», «Regimen», «Tipo Afiliacion», «Autorizacion», «Procedimiento», «Especialidad», «Dr Asignado». El bot captura datos sensibles en el sentido de la Ley 1581 de 2012.
- **Cuatro campos cuyo nombre parece ser un dato personal o una prueba:** uno es un número de 10 dígitos con forma de celular y tres son nombres de persona. No se transcriben aquí. Hay además campos de prueba con nombres como «1», «True», «hoy» y una fecha y hora literal.
- **Duplicados probables:** «Correo» / «Correo_Electronico» / «Email»; «NombreComp» / «Nombre_Completo»; «Tiempo Permanencia» / «TIEMPO DE PERMANENCIA»; «subSueno» / «sunSueno»; «Hora Cita» / «HORA» / «cita_hora»; «IDCITA» / «IDCitaPersonal» / «cita_id».
- **Citas:** «FechaCita», «FechaHoraCita», «DIA CITA», «TIPO DE CITA», «CONFIRMACION», «Confirmada», «Cancelada», «cancelacion_cuando», «cancelacion_paciente», «id_cancelacion».

Si esos campos están en uso o son restos es `POR VERIFICAR` (requiere ver los flujos).

## 5. Etiquetas (23)

admin · Ayuda · CitaCancelada · CitaConfirmada · d · Desarrollador · Es Cliente · Espera · Espera2 · FECHA · Formulario · IA · MenuDirecto · MenuEnviado · MenuNC · n · Prepagada · Prepago · RecordatorioHorario · RegistroSimple · ResultadoFueraHorario · Resultados · Semicliente

Etiquetas de una letra («d», «n») y pares parecidos («Prepagada» / «Prepago», «Espera» / «Espera2»): posibles restos de pruebas, `POR VERIFICAR`.

## 6. Horario de atención (encargo de Henry del 2026-11-12)

**La vía D no permite extraerlo.** `GET /accounts/flows` devuelve solo `id` y `name`; la API no tiene lectura de nodos ni condiciones.

| Lo que pidió Henry | Resultado |
|---|---|
| Horario exacto (días, horas, zona) | `POR VERIFICAR` |
| Flujo y nodo o condición, con identificador | `POR VERIFICAR`. Ningún flujo lleva «horario» en el nombre |
| Más de un horario o reglas de festivos | `POR VERIFICAR` |
| Qué hace el bot fuera de horario | `POR VERIFICAR`. Indicios por nombre: equipo «FUERA DE HORARIO» (1491) y etiquetas «ResultadoFueraHorario» (1056574) y «RecordatorioHorario» (997350) |

Los indicios muestran que existe un tratamiento de fuera de horario; no dicen cuál es. El horario **no se usa en F2**.

## 7. Huellas SHA-256 de las fuentes (fuera de Git)

| Archivo | Bytes | SHA-256 |
|---|---|---|
| accounts_admins.json | 10031 | e383dc5f2494ad68a3f11017bd2414f5b5d5a4418df847ea7e87a24db5c12093 |
| accounts_custom_fields.json | 8196 | 733bd3b79c5fea83c3c14c7fef08f1408e89caa570899aa08f8abefa1c34c079 |
| accounts_flows.json | 2698 | 857d81f20a88d66c3b3c49d03013584324671cfb786ae4d9415ad27bda2e204c |
| accounts_integrations.json | 272 | 261b5a3b718e0b65bb43022bfc0cf4684bf090c12779c55be15a4d102c9b801b |
| accounts_tags.json | 1182 | 0bd8f5b18b9df4bffa4319cfe9cd6e9ba2d84e8ecbdefeaea88e22c5ef56db32 |
| accounts_teams.json | 159 | ae95122e8b25719a2e26312f7fea479d4e150f4ce2931fcaacc0cff502bfe342 |
| agents.json | 113 | b1f090df8e796364cde1b2944b34eddd228b21ab93c86dee4ae00df906c697cd |
| agents_files.json | 17 | 8132f26eb50d342f00c6867ead8fbef3595a0f14c4cff67bba51816c87c5bc83 |
| agents_functions.json | 1546 | 9ccbe1f686e1033268fbe756894d95355f804cecbf840a52d9e8fab40aaa7fc8 |
| agents_mcp.json | 17 | 8132f26eb50d342f00c6867ead8fbef3595a0f14c4cff67bba51816c87c5bc83 |
| broadcasts.json | 2 | 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945 |
| calendars.json | 17 | 8132f26eb50d342f00c6867ead8fbef3595a0f14c4cff67bba51816c87c5bc83 |
| pipelines.json | 562 | 7bb5caec8750f73899bec6974cd80d337c0aebf50cdb27e60597383cc9d22116 |

Los archivos no se copian al repositorio: `accounts_admins.json` tiene nombres y correos, y NEU-A01 deja las fuentes fuera de Git.

## 8. Lo que falta para cerrar F1

Una persona copia desde el panel, sin modificar nada, a esta carpeta `config/`:

1. Instrucciones del agente de IA (prompt), modelo y a qué flujo lleva cada función.
2. Los flujos en uso, en especial el de entrada, el menú, «ASESOR» / «006_Espera Asesor» y la rama de fuera de horario (con el horario).
3. Miembros por equipo (número, sin nombres) y la regla de asignación.
4. Archivo o cierre automático y sus tiempos.
5. Solicitudes externas de los flujos: solo dominio y método, sin cabeceras ni claves.
