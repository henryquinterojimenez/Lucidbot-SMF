# Perfil de cliente — Neumocesar

| Campo | Valor |
|---|---|
| id | `neumocesar` |
| Nombre comercial | Neumocesar (confirmado por Henry el 2026-11-10) *(confirmar razón social y NIT)* |
| País / zona horaria | *pendiente* |
| Objetivo del trabajo | **Auditar su chatbot existente**, también llamado «Neumocesar». No se construye un bot nuevo (Henry, 2026-11-10) |
| Plataforma del chatbot | **LucidBot** (confirmado por Henry el 2026-11-10). No se suponen Odoo, Lucy ni n8n |
| Chatbot | «Neumocesar», existente, en producción |
| Cuenta LucidBot | Account ID `1638151`; panel `https://panel.lucidbot.co/en/inbox?acc=1638151` (Henry, 2026-11-10). El User ID de acceso que dio Henry es de su usuario, no del cliente: no se versiona |
| Canales | *pendientes de observar* (Reportes muestra los canales conectados) |
| Integraciones (CRM, agenda, historia clínica, n8n u otras) | *pendientes de observar o confirmar* |
| Nivel de autonomía | **1**, cuando Henry cree `politica.json` (contenido propuesto en `autorizaciones/2026-11-10-politica-inicial-pendiente.md`). Mientras no exista, toda operación del cliente queda bloqueada |
| Prefijo de variables de entorno | `NEUMOCESAR_` (propuesto; lo fija `politica.json`) |
| Responsable del cliente / aprobador | *pendiente* |
| Estado de accesos | Ninguno concedido |

## Advertencias de separación
- No se suponen instancias, cuentas ni credenciales compartidas con otro cliente. Nada de otro cliente se reutiliza aquí (`docs/aislamiento-clientes.md`); solo herramientas y conocimiento comunes.
- Ninguna autorización de otro cliente se hereda: sandbox, autorizaciones de tratamiento o decisiones H de otros clientes no valen para Neumocesar.
- Por el nombre, el negocio podría ser del sector salud (*sin confirmar*). Si lo es, las conversaciones contienen **datos de pacientes**, que son datos sensibles: no se abren ni se tratan hasta tener su propia autorización de tratamiento y la definición de la muestra, que se acuerdan aparte.

## Alcance
Auditoría en solo lectura del chatbot «Neumocesar»: `auditorias/2026-11-10-alcance-inicial.md`.

## Estructura de la carpeta
| Carpeta | Contenido |
|---|---|
| `auditorias/` | Alcance y resultados de auditoría |
| `propuestas/` | Mejoras propuestas (nunca aplicadas sin autorización) |
| `evaluaciones/` | Evaluaciones independientes de las propuestas |
| `autorizaciones/` | Autorizaciones y decisiones propias de este cliente |
| `conocimiento/` | Conocimiento específico de este cliente (no se mezcla con `conocimiento/` común) |
| `evidencias/` | Evidencia redactada, sin datos personales ni de pacientes |
| `informes/`, `versiones/` | Informes al cliente e instantáneas de configuración |
| `privado/` | Credenciales locales y material sin redactar; excluida de Git (`.gitignore`: `clientes/*/privado/`) |

## Bots registrados
`bots.json` sigue vacío: `registrar-bot` exige `politica.json` (`permitir neumocesar escritura_local` → BLOQUEADO, 2026-11-10). La entrada preparada está en `autorizaciones/2026-11-10-politica-inicial-pendiente.md` §3.

## Información pendiente
Ver `tareas/registro.md` (P98).
