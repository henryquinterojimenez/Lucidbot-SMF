# Variables del encargo — Auditoría trimestral Neumocesar (2026-11)

Especificación: `docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md` §1. Diligenciado el 2026-11-12 (F0) solo con lo que hay en `clientes/neumocesar/` y en los metadatos agregados de `DESARROLLOS_IA/neumocesar/fuentes/` (carpeta del mismo cliente fuera de Git, autorizada en NEU-A01). Lo no comprobado queda `POR VERIFICAR`.

| Variable | Valor | Fuente |
|---|---|---|
| `{{CARPETA}}` | `neumocesar` | Argumento de `/auditar` |
| `{{CLIENTE}}` | NEUMOCESAR (razón social, Henry 2026-11-12). NIT: SIN NIT (Henry, 2026-11-12) | Henry, 2026-11-12 |
| `{{CLIENTE_CORTO}}` | `NEU` (propuesto) | Prefijo ya usado en NEU-A01 |
| `{{SECTOR}}` | Salud. Es una IPS | Henry, 2026-11-12 |
| `{{ACCOUNT_ID}}` | `1638151` | `perfil.md` (dato de Henry, 2026-11-10) |
| `{{URL_PANEL}}` | `https://panel.lucidbot.co/en/inbox?acc=1638151` (el protocolo de lectura entra por `/en/dashboard?acc=1638151`, no por el Inbox) | `perfil.md`, `auditorias/2026-11-10-alcance-inicial.md` §3 |
| `{{CANALES}}` | WhatsApp y Webchat (Webchat con 2 contactos en total) | `fuentes/panel-2026-11-10/contact_by_channel.csv` (exportación agregada del panel). Instagram y Messenger: `POR VERIFICAR` |
| `{{PERIODO}}` | **2026-08-01 a 2026-10-31**, aprobado por Henry el 2026-11-12. Agosto es **parcial** para asignación, transferencia y archivo (eventos desde el 2026-08-24) | Ver «Periodo real» abajo |
| `{{ZONA_HORARIA}}` | `America/Bogota` (por defecto; el perfil la tiene pendiente) | Especificación §1, NEU-A01 |
| `{{HORARIO_ATENCION}}` | `POR VERIFICAR` (el mensaje del 2026-11-12 traía solo el ejemplo de la plantilla, «L-V 07:00-17:00, sábado 07:00-12:00», entre corchetes; no se toma como dato). Está configurado en los flujos: se extrae en F1 y **no se usa en F2 hasta que Henry lo confirme** | Henry, 2026-11-12 |
| `{{MOTIVO}}` | `POR VERIFICAR` (el alta dice «auditar su chatbot existente», sin causa declarada) | `perfil.md` |
| `{{PROCESOS_CLAVE}}` | `POR VERIFICAR` (si gestiona citas está sin confirmar) | `reglas-comerciales.md` (todo pendiente) |
| `{{SLA}}` | `NO EXISTE`. En F5 se proponen valores a partir de la mediana y el P90 medidos | Henry, 2026-11-12 |
| `{{DATOS_SENSIBLES}}` | **Sí.** Aplica la regla 5 completa (Ley 1581 de 2012, arts. 5 y 6; Decreto 1377 de 2013) | Henry, 2026-11-12 |
| `{{RESPONSABLE}}` | Ing. Henry Quintero Jiménez (TICDS) aprueba las puertas; responsable del cliente `POR VERIFICAR` | `politica.json` (`aprobadores` vacío), `perfil.md` |

## Periodo real

Fuente: `DESARROLLOS_IA/neumocesar/fuentes/panel-2026-11-10/*_per_day.csv` (exportaciones agregadas por día, sin datos personales; cubren 2025-11-15 a 2026-11-10).

| Comprobación | Resultado |
|---|---|
| Meses con actividad (contactos nuevos > 0) | Todos de 2025-11 (parcial, desde el 15) a 2026-11 (parcial, hasta el 10) |
| Tres últimos meses completos | 2026-08, 2026-09, 2026-10 |
| Contactos nuevos por mes (panel, contraste) | ago 852 · sep 1.004 · oct 1.244 |
| Primer día con eventos de movida bot→humano, asignación, archivo y seguimiento | **2026-08-24** (antes, todo en 0) |

Consecuencia: los indicadores basados en eventos de asignación, transferencia y archivo solo cubren desde el 2026-08-24; agosto queda parcial para ellos (lección de IRD, §12). Las cifras del panel son contraste, no resultados (§3.4).

## Credenciales (solo nombres) y prueba de acceso — 2026-11-12

No existe un archivo de variables propio del cliente; están en el de la raíz, con el prefijo `NEUMOCESAR_` (inequívoco). Leídas con `herramientas/botops/secretos.py`, sin valores:

`NEUMOCESAR_LUCIDBOT_ACCOUNT_ID` · `NEUMOCESAR_LUCIDBOT_KEY` · `NEUMOCESAR_LUCIDBOT_PANEL_URL` · `NEUMOCESAR_LUCIDBOT_TOKEN` · `NEUMOCESAR_LUCIDBOT_USER_ID`

- Sal del HMAC-SHA256: `NEUMOCESAR_AUDIT_HMAC_SALT`, creada por Henry el 2026-11-12 (presencia por comprobar al preparar el censo, sin imprimir su valor).
- Prueba de la vía D: una sola petición `GET /accounts/me` con `ConectorLucidBot` (tras `permitir neumocesar lectura_datos` → PERMITIDO) → **HTTP 200**, `page_id` = 1638151. Solo se imprimieron el código y los nombres de los campos.
