# Informe de auditoría técnica: chatbot «Neumocesar» (corte del 2026-11-10)

**Cliente:** `neumocesar` · **Plataforma:** LucidBot · **Cuenta:** `acc=1638151` · **Alcance:** `auditorias/2026-11-10-alcance-inicial.md` · **Versión:** inicial, antes de cualquier lectura.

**Resumen:** la auditoría está preparada pero **no se ha leído nada del panel**. La política del cliente no existe todavía y el control en código bloquea toda lectura (`permitir neumocesar lectura_datos` → «BLOQUEADO: el cliente 'neumocesar' no tiene politica.json», 2026-11-10). No se abrió el navegador ni se accedió a la cuenta.

## 1. Configuración observada
Ninguna. No hay observación directa de canales, flujos, agentes, instrucciones de IA, funciones, disparadores, secuencias, derivación ni integraciones.

Datos **declarados por Henry** (no observados): plataforma LucidBot, bot existente llamado «Neumocesar», Account ID 1638151, User ID de acceso (de Henry; no se versiona), panel en el Inbox de esa cuenta.

## 2. Riesgos e hipótesis
| # | Tipo | Enunciado | Base | Cómo se comprueba |
|---|---|---|---|---|
| R1 | Riesgo | Las conversaciones pueden contener datos de salud de pacientes (datos sensibles) | El nombre sugiere una entidad de salud; **no confirmado** | Henry confirma el sector; la muestra y su tratamiento se definen aparte |
| R2 | Riesgo | El enlace recibido abre el Inbox: entrar por ahí puede mostrar o marcar como leída una conversación | En otra cuenta, un clic equivocado en la bandeja abrió una conversación de un tercero | El protocolo entra por Reportes y no toca la bandeja |
| R3 | Riesgo | La sesión de Henry tiene varias cuentas; cambiar `acc` puede cambiar la cuenta activa en otras pestañas | Hipótesis sin comprobar | Puerta de cuenta (alcance §3.4) y aviso a Henry (§4) |
| R4 | Riesgo | Ajustes muestra la clave de la cuenta | Ocurrió dos veces en otra cuenta de LucidBot | Ajustes, perfil y Whitelabel quedan fuera de alcance |
| R5 | Riesgo | Pasos de solicitud externa pueden mostrar tokens o cabeceras en claro | Capacidad de la plataforma, no observada en esta cuenta | Se anota su existencia, no su valor |
| R6 | Riesgo | La lectura se hace con la sesión de Henry, que puede editar: el nivel 1 pide credencial de solo lectura y aquí el límite es **solo de procedimiento** | No hay token ni usuario de solo lectura para esta cuenta | Protocolo (alcance §3.6); a medio plazo, un usuario de solo lectura si LucidBot lo permite (por comprobar) |
| H1 | Hipótesis | El bot usa agentes de IA con disparadores y derivación a asesores | Solo por ser un bot de atención; **sin evidencia** | Lectura de Herramientas de IA y flujos |

## 3. Aspectos no accesibles
| Aspecto | Motivo | Quién lo desbloquea |
|---|---|---|
| Todo el panel | Falta `politica.json` | Henry (paso exacto en `autorizaciones/2026-11-10-politica-inicial-pendiente.md`) |
| Ajustes (flujo de respaldo, horario laboral, equipos, administradores, clave, integraciones globales) | Prohibido para agentes | Henry lo lee y lo dicta |
| API | Sin token; generarlo exige Ajustes | Henry y otra autorización |
| Conversaciones, contactos, métricas con datos personales | Fuera de esta fase | Acuerdo de muestra y tratamiento |
| Sistemas externos (CRM, agenda, historia clínica, n8n) | Desconocidos; no se suponen | Henry o el cliente |

## 4. Comprobaciones pendientes
1. Crear `politica.json` y `privado/` (Henry).
2. Sesión de lectura con la puerta de cuenta: `acc=1638151` en la URL **y** «Neumocesar» en el selector; si no coinciden, parar.
3. Canales conectados (Reportes).
4. Inventario de flujos y flujo de entrada (sin Ajustes no se ve cuál es el respaldo: Henry lo dicta).
5. Agentes de IA: modelo, instrucciones, base de conocimiento, funciones y disparadores.
6. Secuencias y palabras clave.
7. Derivación a asesores: acción de transferencia, asignación, notificaciones, horario.
8. Integraciones visibles en pasos de flujo.
9. Registrar el bot en `bots.json` con `registrar-bot` (entrada preparada).
10. Llevar a un documento común versionado la regla de no abrir Ajustes en ninguna cuenta de LucidBot (hoy su fuente es de otro cliente).
11. Confirmar sector, responsable del cliente, aprobador, razón social y zona horaria.
