# Inventario de conectores y accesos visibles para los agentes (2026-10-29)

**Tarea**: T-20261029-23 · **Base**: §7 y §15 d) de `docs/diseno-aprobacion-ruta-a.md` · **Estado**: parcial. Solo recoge lo que se puede consultar desde la sesión de Claude Code con los accesos actuales. **No se extrajo ninguna credencial, ningún token ni el contenido de ningún correo o archivo**: solo nombres de herramientas, nombres de destino del almacén de credenciales y la configuración de Git.

**Lo que no se puede ver desde aquí** lo completa Henry desde el celular (§15 d):
- en GitHub: *Settings → Applications* de su cuenta y las apps de la organización;
- en claude.ai: la lista de conectores y su cuenta;
- en Google: los permisos concedidos a terceros.

## 1. Conectores de esta sesión (herramientas MCP disponibles)
| Conector | Tipo | Cuenta | Capacidades que expone (por nombre de herramienta) | ¿Llega a GitHub o a TICDS-BotOps? | Riesgo para la ruta A |
|---|---|---|---|---|---|
| Gmail (claude.ai) | Conector MCP | La de claude.ai de Henry [cuenta de correo: la comprueba Henry] | Buscar y leer hilos y mensajes, y leer borradores. Las herramientas de etiquetas, spam y papelera aparecen, pero el hook solo deja pasar las de lectura. El conector **sí** expone envío, respuesta y reenvío (`docs/propuestas/bloqueo-conectores.md`), pero están denegados en `.claude/settings.json` y bloqueados por el hook, y por eso no aparecen en esta sesión | No directamente | **Alto**: si es el correo de recuperación de GitHub o del proveedor del servidor, un agente podría leer un enlace de restablecimiento (§11). Henry comprueba cuál es el correo de recuperación |
| Google Drive (claude.ai) | Conector MCP | Ídem | Buscar, leer, descargar, metadatos y permisos de archivos | No | Medio: lectura de documentos; sin relación con GitHub |
| Google Sheets (claude.ai) | Conector MCP | Ídem | Leer hojas e **insertar filas o columnas** (escritura) | No | Bajo para la ruta A |
| Claude Docs (claude.ai) | Conector MCP | Ídem | Crear y editar documentos de Claude | No | Bajo |
| Claude in Chrome | Extensión del navegador | **Las sesiones reales del Chrome de Henry** | Navegar, hacer clic, leer páginas y ejecutar JavaScript en pestañas nuevas | **Sí, si Henry tiene la sesión de GitHub abierta en ese perfil**: el agente podría pulsar «Approve» | **Alto**: es exactamente el caso de §7. Mitigación: perfil de Chrome propio de `botops-agente` sin sesión de GitHub |
| IDE (`mcp__ide__*`) | Integración local | — | Diagnósticos y ejecución de código en el editor | No | Bajo |

## 2. Credenciales de Git y GitHub en el equipo (usuario de Windows de Henry)
| Elemento | Qué se observó (solo metadatos) | Riesgo |
|---|---|---|
| `credential.helper` | `manager` (Git Credential Manager), definido en `C:/Program Files/Git/etc/gitconfig` | — |
| Administrador de credenciales de Windows | Dos destinos: `git:https://github.com` y `GitHub - https://api.github.com/henryquinterojimenez`. **No se leyó su contenido** | **Alto**: como los agentes corren con el mismo usuario de Windows, un proceso del agente podría usar esas credenciales para actuar como Henry en GitHub, incluida una revisión «Approve». Es el límite 0 de ADR 0016 y el motivo del usuario `botops-agente` (§7) |
| CLI `gh` | No hay configuración en `%APPDATA%\GitHub CLI`; además, `gh` está denegado en `.claude/settings.json` | Bajo |
| Variables de entorno | No existen `GH_TOKEN`, `GITHUB_TOKEN` ni otras de GitHub. `GIT_ASKPASS` está definida (la pone VS Code) | Bajo |
| Claves SSH | `~/.ssh` solo contiene `known_hosts`; no hay claves privadas | Bajo |

## 3. Conclusión para la ruta A
Hoy, desde el usuario de Windows de Henry, un agente tiene al menos **dos vías** para actuar con la identidad de GitHub de Henry: la credencial del Administrador de credenciales y la sesión de Chrome a través de Claude in Chrome. A eso se suma una posible vía de recuperación de la cuenta, el correo leído por el conector de Gmail, si es el correo de recuperación. Por eso:
- el verificador **no** se puede dar por seguro mientras los agentes corran en el usuario de Henry;
- la separación de la §7 (usuario `botops-agente`, perfil de Chrome propio y sus propias credenciales) es **requisito previo**, no una mejora;
- no se retira nada del usuario de Henry. Es el entorno del agente el que deja de verlo (§7).

## 4. Lo que completa Henry (desde el celular; nada lo hace un agente)
| # | Dónde | Qué anota | Cómo se verifica |
|---|---|---|---|
| 1 | GitHub → *Settings → Applications* (*Authorized OAuth Apps*, *Authorized GitHub Apps*, *Installed GitHub Apps*) | Nombre, alcance y si llega a `TICDS-BotOps` | Captura o nota con la fecha |
| 2 | Organización `TIC-Digital-Services` → *GitHub Apps* y *Third-party access* | Ídem | Ídem |
| 3 | claude.ai → conectores | Qué conectores hay y con qué cuenta (Gmail, Drive, Sheets, Docs y cualquier conector de GitHub) | Ídem |
| 4 | Correo de recuperación de GitHub, del proveedor del servidor y del propio correo | Si coincide con la cuenta del conector de Gmail; dónde está el 2FA (app o llave, nunca el correo) | Ajuste visible en *Settings → Password and authentication* |
| 5 | Chrome | Qué perfil usa Claude in Chrome y si tiene la sesión de GitHub abierta | `chrome://settings/people` y el icono de la extensión |

Plantilla para cada fila: nombre · tipo · cuenta · alcance · acceso a TICDS-BotOps (sí/no) · decisión (mantener / limitar / desconectar de la cuenta de los agentes).
