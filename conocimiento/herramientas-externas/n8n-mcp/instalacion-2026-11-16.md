# Instalación de n8n-mcp 2.102.0 (2026-11-16)

- **Pedido**: Henry, en el chat del 2026-11-16: «instala todo lo de https://github.com/czlonkowski/n8n-mcp». Al preguntarle el alcance eligió **documentación + n8n de pruebas local** (no producción) y la versión **2.102.0 revisada**.
- **Prevalece** sobre la versión 2.99.0 de `docs/propuestas/n8n-mcp-runtime.md` y amplía el modo A de `ficha-2026-10-24.md` con un modo de pruebas local. La fila de aprobación (§10 de la ficha) la escribe Henry.

## 1. Revisión de la versión
| Comprobación | Resultado |
|---|---|
| Versión | 2.102.0, publicada el 2026-11-09T11:09:12Z; era `latest` el 2026-11-16 |
| `dist.integrity` | `sha512-ODC0ffkR4RlsQjvViQI+pbY1UknG/gqd0cNb6VqVslQ71Ax28Rvr0WDZEha63MLYvaqDpTq8tqzClV23p7TXNQ==`; recalculado sobre el tarball descargado con `npm pack --ignore-scripts`: **coincide**. El `package-lock.json` de la instalación tiene la misma |
| `gitHead` | `7a66ee627f7d0f070cfefcf5221c9d074ad73fe4` (no se cotejó con la etiqueta ni con la atestación) |
| Licencia | MIT, igual que en la ficha |
| `engines.node` | `^22.23.4 || ^24.22.1 || >=26.12.1` |
| Diff 2.99.0 → 2.102.0 de los archivos que controlan seguridad | Sin cambios en `mcp/tools.js`, `mcp/tools-n8n-manager.js`, `mcp/tool-policy.js`, `mcp/stdio-wrapper.js`, `config/n8n-api.js` (sigue con `dotenv.config()`), `telemetry/config-manager.js`, `telemetry/telemetry-types.js` y `utils/npm-version-checker.js`. Siguen 7 herramientas de documentación y 21 de instancia |
| Seguridad corregida después de 2.99.0 (CHANGELOG) | 2.99.1: GHSA-xvxq-x6hr-xc2c (denegación de servicio en la validación). 2.99.2: GHSA-qm7x-j9xp-x3gv (SSRF) y GHSA-q7jr-6fm4-vvhg (sesiones en HTTP multi-tenant y rutas en `n8n_test_workflow`). 2.101.1: GHSA-gwj8-fp64-q94q (normalización IPv4) y GHSA-68rj-xv59-f2ch (redacción de keys en telemetría). 2.101.3: endurecimiento por CodeQL. 2.101.4: procedencia SLSA firmada en los releases |
| Cambios funcionales | Base de nodos actualizada a n8n 2.46.7 (3.501 nodos). El n8n de pruebas local es 2.45.5: la validación es orientativa |
| Hallazgo nuevo | El cliente de la API valida la URL de la instancia con la protección SSRF en modo `strict` por defecto, que **bloquea localhost**. Para el n8n local el lanzador fija `WEBHOOK_SECURITY_MODE=moderate`: permite localhost y sigue bloqueando IP privadas y metadatos de nube |

## 2. Runtime
- Node **v24.22.3** portable (versión de seguridad del 2026-11-10), en `%USERPROFILE%\herramientas-mcp\node-v24.22.3-win-x64\`. No se tocó el Node global (v24.15.0), el PATH ni variables del sistema.
- `SHA256` del zip `e612af99f626ab415ea225af6bce5c971feb448cb5cae250bb1c3fa50c5f7d9f`, igual al de `SHASUMS256.txt`. La firma de `SHASUMS256.txt` es válida con la clave `5BE8A3F6C8A5C01D106C0AD820B1A390B168D356`, que figura en `nodejs/release-keys` (llavero temporal propio, sin tocar el global).

## 3. Instalación
- Carpeta `%USERPROFILE%\herramientas-mcp\n8n-mcp-2.102.0\`, fuera del repositorio: `npm install --save-exact --ignore-scripts --omit=optional --no-audit --no-fund n8n-mcp@2.102.0` con el npm del Node portable. 117 paquetes, sin `better-sqlite3` (usa `sql.js`), con lockfile.
- Carpeta de trabajo vacía `%USERPROFILE%\herramientas-mcp\trabajo\`.
- No se usó `npx` y no se tocó `~/.n8n-mcp/telemetry.json`.

## 4. Configuración
- `.mcp.json` del proyecto con dos servidores, ambos a través de `herramientas/botops/lanzar_mcp_n8n.py`:
  - `n8n-docs` (modo `documentacion`): 7 herramientas, sin instancia; las 21 `n8n_*` deshabilitadas.
  - `n8n-pruebas` (modo `pruebas-local`): gestión de workflows **solo** contra `http://127.0.0.1:5678`. El lanzador rechaza cualquier URL que no sea 127.0.0.1, localhost o ::1, toma la key solo de `N8N_PRUEBAS_API_KEY` y deshabilita `n8n_manage_credentials`, `n8n_explore_node_resources` y `n8n_manage_agents`. El token del MCP de instancia queda vacío.
- Telemetría y comprobación de versión desactivadas por variable en los dos modos.

## 5. Pruebas
| Prueba | Resultado |
|---|---|
| `pruebas/test_lanzar_mcp_n8n.py` (hijo simulado), con casos nuevos del modo local: URL externa, IP privada, subdominio engañoso, usuario en la URL, ruta, otro protocolo y falta de key | 16 OK |
| Saludo MCP real por el lanzador en modo `documentacion` | Servidor `n8n-documentation-mcp` 2.102.0; `tools/list` = 7 (`get_node`, `get_template`, `search_nodes`, `search_templates`, `tools_documentation`, `validate_node`, `validate_workflow`); `search_nodes("webhook")` responde |
| `~/.n8n-mcp/telemetry.json` | Fecha de modificación sin cambios (2026-05-21) |
| Carpeta de trabajo tras cerrar | Vacía |
| Modo `pruebas-local` contra un n8n real | **No probado**: el n8n local no está arrancado y no hay key. Ver §6 |
| Conexiones de red del proceso | **No comprobadas** con `Get-NetTCPConnection` |

## 6. Lo que falta (lo hace Henry)
1. Aprobar los dos servidores al abrir Claude Code (aparecen como pendientes de aprobación).
2. Para `n8n-pruebas`: arrancar el n8n de pruebas local (`docs/n8n-pruebas-local.md`, §3; hasta hoy solo se usó por CLI), crear la cuenta de propietario en `http://127.0.0.1:5678`, crear una API key en *Settings → n8n API* y guardarla en la variable de usuario `N8N_PRUEBAS_API_KEY` desde su propia terminal. Reiniciar Claude Code. Sin la variable, `n8n-pruebas` no arranca y lo dice.
3. Firmar la fila de aprobación de la ficha (§10).

## 7. Reversión
- Quitar los servidores de `.mcp.json`.
- Borrar `%USERPROFILE%\herramientas-mcp\` (Node portable, paquete, carpeta de trabajo y descargas).
- La variable `N8N_PRUEBAS_API_KEY`, si se creó, se borra y la key se revoca en el n8n local.
