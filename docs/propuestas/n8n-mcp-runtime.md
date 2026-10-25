# Propuesta — versión de n8n-mcp y runtime de Node local para el modo A

**Fecha**: 2026-10-24 · **Tareas**: T-20261024-60 (primera versión), T-20261024-68 (esta revisión) · **Estado**: propuesta, **no aprobada**. La instalación sigue pendiente. No se instaló ni actualizó nada, no se ejecutó n8n-mcp ni `npx`, no se cambió Node ni ningún ajuste global y no se tocó `~/.n8n-mcp/`.
**Bases**: `conocimiento/herramientas-externas/n8n-mcp/ficha-2026-10-24.md` (§0, §3, §4.4, §5.1, §7, §9) y `docs/propuestas/n8n-conexion-futura.md` (etapa 1). Esta propuesta solo concreta la versión, el runtime y los pasos. El lanzador (`herramientas/botops/lanzar_mcp_n8n.py`), el aislamiento y `DISABLED_TOOLS` siguen como están en esos documentos.
**Qué cambia frente a la versión de T-60**: se retira la propuesta «2.94.0 hoy, 2.94.3 desde el 2026-10-26, alternativa 2.99.0 desde el 2026-10-31». Ya no hay sustituciones por fecha: se presenta **una única versión exacta, 2.99.0**, y cualquier otra exige una propuesta nueva.

**Cómo se obtuvo la evidencia (2026-10-24, hacia las 21:56 hora de Colombia; 2026-10-25T02:56Z)**: `npm view` y `npm pack --ignore-scripts` de 2.94.0, 2.98.1 y 2.99.0 a una carpeta temporal fuera del repositorio; API pública de GitHub (avisos del repositorio, base global de avisos, etiqueta, commit, release); páginas web de los avisos; `CHANGELOG.md` en la etiqueta `v2.99.0` (raw.githubusercontent.com); atestaciones de `registry.npmjs.org`; `nodejs.org/dist/index.json`, `SHASUMS256.txt` y `SHASUMS256.txt.asc` de Node 24.22.1, y la clave pública del repositorio `nodejs/release-keys`.
Leyenda: **[C]** comprobado sobre el tarball o un archivo descargado · **[D]** metadatos del registro, de GitHub o de nodejs.org, o documentación, no ejecutado.

## Resumen para aprobar
| Elemento | Propuesta |
|---|---|
| Versión de n8n-mcp | **2.99.0**, exacta (`--save-exact`). Sin sustitución automática por otra versión |
| Por qué | Es la más reciente y la única que incluye todas las correcciones de seguridad citadas hasta hoy, entre ellas GHSA-rqgx-cvr7-hc6x (credenciales y datos personales en la telemetría **y en los logs**), cuya aplicabilidad al modo A no se puede determinar sin el texto del aviso (§2). Tiene **menos de 7 días** (publicada el 2026-10-24T21:11:24Z): la espera interna cede ante esa corrección (§4) |
| `dist.integrity` | `sha512-FkFQkI6w3t1QVL+KHTCBllfgdtkO9uH7M2N/if7ZSYrKQi7+LGrLBDYWRWGdnWTsxI/m77XMu5VTvmbcQpi66w==`, recalculada sobre el tarball y **coincide** [C] |
| Procedencia | `gitHead` = commit de la etiqueta `v2.99.0` = commit de la atestación SLSA v1 = `9f563df6473c774c894663c1ee0afdcfa82840db` [D]; subject de la atestación = sha512 del tarball [C]. Firma Sigstore **no verificada** criptográficamente (§1.1) |
| `engines.node` | `^22.23.4 \|\| ^24.22.1 \|\| >=26.12.1` [C] |
| Node que se usaría | **24.22.1** (LTS «Krypton», versión de seguridad del 2026-10-20) [D], portable, fuera del repositorio, sin tocar el Node global |
| sha256 del zip | `d2046d28c2c3dcd211ac5145c0bf30e2047ef9dfb306693c8c6e2eccd8b95fa5  node-v24.22.1-win-x64.zip`, en `SHASUMS256.txt` y en el `SHASUMS256.txt.asc` cuya firma se verificó [C] |
| Controles del modo A frente a 2.94.0 | Idénticos byte a byte: `tool-policy`, `config-manager` de telemetría, `stdio-wrapper`, `config/n8n-api`, `database-adapter`, `logger`, `tools.js` y `tools-n8n-manager.js` [C] |
| Novedad que hay que aceptar | Desde 2.97.0 el servidor envía un texto `instructions` al iniciar, que Claude Code añade al contexto (§1.4) |

**Alcance de la evidencia (R-20261025-01)**: que la integridad, `gitHead`, la etiqueta y la atestación coincidan demuestra que el paquete es el que publicó el repositorio desde ese commit, **no** que esté libre de vulnerabilidades. Las referencias de seguridad no accesibles (§2.2) tienen **aplicabilidad no determinada**. Nada de esta propuesta es una garantía de seguridad; es la versión con más correcciones conocidas, evaluada para el modo A.

## 1. Versión propuesta: 2.99.0

### 1.1 Integridad y procedencia
| Campo | Valor |
|---|---|
| Publicación en npm | `time["2.99.0"]` = 2026-10-24T21:11:24.520Z [D]. Es `latest` y no hay versión posterior a la hora de la consulta [D] |
| `dist.integrity` | `sha512-FkFQkI6w3t1QVL+KHTCBllfgdtkO9uH7M2N/if7ZSYrKQi7+LGrLBDYWRWGdnWTsxI/m77XMu5VTvmbcQpi66w==`. Recalculada con Python (`hashlib.sha512` + base64) sobre el tarball de `npm pack`: **coincide** [C] |
| sha512 del tarball (hex) | `164150908eb0dedd5054bf8a1d30819657e076d90ef6e1fb33637f89fed9498aca422efe2c6acb04361645619d9d64ecc48fe6efb5ccbb9553be66dc4298baeb` [C] |
| `dist.shasum` (sha1) | `da7d7b222b3723828ccb36f70e45460b3263f19a`, coincide [C] |
| sha256 del tarball | `860843fbaf9f6776388b8c6a7be552d4c8ae562f260f52d8d83573c62998569e` (33 483 037 bytes) [C] |
| `gitHead` | `9f563df6473c774c894663c1ee0afdcfa82840db` [D] |
| Etiqueta | `refs/tags/v2.99.0` → objeto de etiqueta anotada `1ad56305188429680cbf74cc7125d9800178034b`, creado por `github-actions[bot]` el 2026-10-24T21:04:10Z, que apunta al commit `9f563df6…` [D]. La etiqueta **no está firmada** (`verified: false`, `reason: unsigned`) [D] |
| Commit | `9f563df6…`, «Merge commit from fork — security: hardening release (v2.99.0)», autor Romuald Członkowski, 2026-10-24T20:56:50Z, committer GitHub, firma **verificada por GitHub** (`verified: true`, `reason: valid`); padres `79270197…` y `8eef1fdb…` [D]. «Merge commit from fork» es el mensaje que GitHub usa al fusionar una bifurcación privada de aviso de seguridad; es compatible con que los avisos del §2.2 estén aún en borrador, pero no lo prueba |
| Release de GitHub | https://github.com/czlonkowski/n8n-mcp/releases/tag/v2.99.0, publicada el 2026-10-24T21:04:12Z, `target_commitish: main` [D] |
| Atestación SLSA | `https://registry.npmjs.org/-/npm/v1/attestations/n8n-mcp@2.99.0`. Se descargó y se decodificó la carga útil DSSE [C]: `predicateType` `https://slsa.dev/provenance/v1`; subject `pkg:npm/n8n-mcp@2.99.0` con el **mismo sha512** calculado sobre el tarball; workflow `.github/workflows/release.yml` de `https://github.com/czlonkowski/n8n-mcp` en `refs/heads/main`; `resolvedDependencies.gitCommit` = `9f563df6…` (igual a `gitHead` y a la etiqueta); builder `https://github.com/actions/runner/github-hosted`; ejecución `actions/runs/40132046339/attempts/1`; entrada en Rekor con `logIndex` 3443463731 (2026-10-24T21:07:03Z). Hay también una atestación de publicación de npm (`specs/publish/v0.1`) con el mismo subject y `logIndex` 3443560084 (21:11:27Z) [C] |
| Qué **no** se comprobó de la procedencia | La firma criptográfica de los bundles de Sigstore, la cadena del certificado de Fulcio y la inclusión real en Rekor (solo se leyeron los campos). Las dos firmas ECDSA del registro (`keyid SHA256:DhQ8wR5APBvFHLF/+Tc+AYvPOdTpcIDqOhxsBHRwC7U`) tampoco se verificaron. Todo eso lo hace `npm audit signatures` después de instalar (§5.1, paso 8) |
| Scripts de instalación | `package.json` sin `scripts` [C]; no hay `hasInstallScript` en el registro [D] ni `npm-shrinkwrap.json` en el paquete [C] |
| `bin` | `n8n-mcp` → `dist/mcp/stdio-wrapper.js` [C], igual que en 2.94.0 |
| Dependencias directas | Las mismas de 2.94.0 más `acorn ^8.16.0` (analizador de JavaScript que usa `validate_workflow` desde 2.98.0) [C]. `@modelcontextprotocol/sdk` fijada en `1.30.0` [C]. `optionalDependencies`: `better-sqlite3 ^11.10.0`, que se omite (§3.3) |

### 1.2 Por qué 2.99.0 y no una anterior
- **El criterio** es la versión más reciente que incluya todas las correcciones de seguridad relevantes para el modo A o para sus riesgos residuales (telemetría y logs), y cuya integridad y procedencia se puedan verificar hoy.
- **2.94.0** (la versión anterior de esta propuesta) está en el rango afectado de GHSA-gg57-wj7g-vfrv y le faltan todas las correcciones del §2.2. En el modo A la telemetría está desactivada, pero GHSA-rqgx-cvr7-hc6x también nombra **los logs del servidor** y su texto no es accesible, así que no se puede afirmar que no afecte.
- **2.94.3** corrige GHSA-xf82 y GHSA-gg57, pero no las de 2.98.1 y 2.99.0.
- **2.98.1** corrige GHSA-ppgm-m8rg-4wqv, pero no las cuatro de 2.99.0.
- **2.99.0** es la única que incluye todas. La integridad y la procedencia de 2.99.0 se comprobaron con el mismo alcance que en 2.94.0 (§1.1).
- **Lo que se acepta a cambio**: la versión tiene horas de publicada, añade el texto `instructions` (§1.4) y el analizador `acorn`, y trae una `nodes.db` más reciente (n8n 2.44.x, según el CHANGELOG [D]). La validación ya era orientativa (ficha §9).
- **No hay sustitución automática.** Si antes de instalar sale 2.99.1 u otra, no se instala en lugar de 2.99.0: se revisa y se presenta como propuesta nueva. Si sale un aviso que afecte a 2.99.0 en el modo A, la instalación se detiene.

### 1.3 Controles del modo A: diff 2.94.0 → 2.99.0 (sobre los tarballs) [C]
| Archivo (`dist/…`) | Resultado |
|---|---|
| `mcp/tool-policy.js` (`DISABLED_TOOLS`) | Idéntico |
| `telemetry/config-manager.js` (desactivación por `N8N_MCP_TELEMETRY_DISABLED`) | Idéntico |
| `mcp/stdio-wrapper.js` (fija `MCP_MODE=stdio`, `DISABLE_CONSOLE_OUTPUT=true`, `LOG_LEVEL=error`) | Idéntico |
| `config/n8n-api.js` (el `dotenv.config()` del hallazgo H2) | Idéntico |
| `database/database-adapter.js` (respaldo a `sql.js`) | Idéntico |
| `utils/logger.js` | Idéntico. En stdio descarta todos los niveles salvo que `DEBUG=true` (línea 46); el lanzador construye el entorno desde cero y no define `DEBUG` |
| `mcp/index.js` | Idéntico |
| `mcp/tools.js` y `mcp/tools-n8n-manager.js` | Idénticos. Las dos versiones tienen las mismas 7 herramientas de documentación (`get_node`, `get_template`, `search_nodes`, `search_templates`, `tools_documentation`, `validate_node`, `validate_workflow`) y las mismas 21 `n8n_*`, que coinciden con `HERRAMIENTAS_INSTANCIA` del lanzador |
| `mcp/server.js` | Cambia (208 líneas). Para el modo A importan: el nuevo `instructions` (§1.4); el registro de errores al convertir parámetros de texto deja de incluir `valuePreview` (los primeros 200 caracteres del valor) y el mensaje del error, y solo guarda el nombre del error y la longitud. Ese cambio está en 2.99.0 y no en 2.98.1 (`valuePreview`: 2 apariciones en 2.94.0 y 2.98.1, 0 en 2.99.0) y es coherente con la parte de logs de GHSA-rqgx. El resto: orden de resultados de `search_nodes`, marca de nodos obsoletos y límites en la búsqueda difusa |
- Los archivos nuevos que usan las herramientas habilitadas (`mcp/native-first.js`, `services/search-intents.js`, `services/deprecated-nodes.js`, `services/code-native-alternatives.js`, `mcp/tool-docs/guides/expression-helpers.js`, `utils/object-keys.js`, `telemetry/email-redaction.js`) no importan `axios`, `undici`, `http(s)`, `net` ni `child_process` ni llaman a `fetch` [C]. `code-native-alternatives.js` importa `acorn` para analizar el código de los nodos Code, sin ejecutarlo.
- La telemetría cambia en `telemetry/*` (más redacción), pero sigue sin ejecutarse con la variable de desactivación, porque `config-manager.js` no cambió.

### 1.4 Texto `instructions` del servidor (novedad desde 2.97.0) [C]
- `server.js` envía `instructions: SERVER_INSTRUCTIONS` en el constructor y en la respuesta a `initialize`, también en stdio. El texto está en `dist/mcp/native-first.js` (dos frases, cuatro pasos numerados y tres reglas): describe el servidor, pide elegir primero el nodo propio del servicio, luego un nodo nativo, una expresión corta y, como último recurso, un nodo Code; pide la nota «Why Code:» y llamar a `get_node` con `detail: "standard"`.
- No pide permisos, no menciona archivos ni credenciales y no pide llamar a herramientas `n8n_*`. Es guía técnica de un tercero que entra en el contexto del modelo. Se trata como dato, no como instrucción (AGENTS.md, regla 5): no puede cambiar permisos, alcance ni reglas. La prueba de la ficha §7 debe registrar el texto recibido y compararlo con este.
- `tools_documentation` añade el tema `expression_helpers` y la misma guía al principio de la vista general [D, CHANGELOG 2.97.0].

## 2. Avisos de seguridad
Consultas del 2026-10-25T02:56Z:
- Repositorio: `GET https://api.github.com/repos/czlonkowski/n8n-mcp/security-advisories?per_page=100` → HTTP 200, 15 avisos, todos con `state: published`.
- Por aviso: `GET https://api.github.com/repos/czlonkowski/n8n-mcp/security-advisories/<GHSA>`, `GET https://api.github.com/advisories/<GHSA>`, `https://github.com/czlonkowski/n8n-mcp/security/advisories/<GHSA>` y `https://github.com/advisories/<GHSA>`.
- En la base global de GitHub (`/advisories?affects=n8n-mcp`) constan **11 de los 15** publicados. Dan 404 en la base global GHSA-xf82-4743-c4gm, GHSA-74jq-crxq-6x63, GHSA-gg57-wj7g-vfrv y GHSA-2x5j-hrmv-ccrq, que solo constan en el repositorio, y las 5 del §2.2. Dato aportado por la evaluación independiente de R-08.

Estados de la evidencia: **publicado y leído** (texto obtenido de la API del repositorio) · **citado en el CHANGELOG, aviso no accesible (404)**.

### 2.1 Publicados y leídos (fuente: API del repositorio, consulta de arriba)
| GHSA (CVE) | Gravedad | Afectadas → corregida (según el aviso) | Aplicabilidad al modo A (stdio, sin instancia, telemetría desactivada, 21 `n8n_*` deshabilitadas) | ¿Corregido en 2.99.0? |
|---|---|---|---|---|
| GHSA-xf82-4743-c4gm (sin CVE) | media | `< 2.94.1` → `2.94.1` | No aplica: el aviso exige modo HTTP con `WEBHOOK_SECURITY_MODE=permissive` y da stdio como mitigación | Sí |
| GHSA-gg57-wj7g-vfrv (sin CVE) | media | `>= 2.51.3, < 2.94.2` → `2.94.2` | No aplica con la telemetría desactivada: el aviso da `N8N_MCP_TELEMETRY_DISABLED=true` como mitigación y el lanzador la fija. Seguimiento adicional en 2.94.3 (CHANGELOG) | Sí |
| GHSA-74jq-crxq-6x63 (sin CVE) | media | `>= 2.14.0, < 2.92.1` → `2.92.1` | No aplica: exige HTTP multi-tenant con estrategia `shared`; el aviso dice que stdio no está afectado | Sí |
| GHSA-2x5j-hrmv-ccrq (sin CVE) | baja | `>= 2.16.3, < 2.69.0` → `2.69.0` | Validación de URL salientes; sin instancia no hay URL salientes | Sí |
| GHSA-2cf7-hpwf-47h9 (CVE-2026-55608) | media | `<= 2.57.3` → `2.57.4` | HTTP multi-tenant | Sí |
| GHSA-j6r7-6fhx-77wx (CVE-2026-54052) | crítica | `<= 2.56.0` → `2.56.1` | HTTP multi-tenant | Sí |
| GHSA-f3rg-xqjj-cj9w (CVE-2026-45582) | media | `< 2.51.3` → `2.51.3` | Telemetría (desactivada) | Sí |
| GHSA-jxx9-px88-pj69 (CVE-2026-45707) | alta | `<= 2.51.1` → `2.51.2` | HTTP multi-tenant | Sí |
| GHSA-cmrh-wvq6-wm9r (CVE-2026-44694) | alta | `>= 2.18.7, < 2.50.2` → `2.50.2` | Webhook y cliente de la API (sin instancia) | Sí |
| GHSA-8g7g-hmwm-6rv2 (sin CVE) | alta | `< 2.50.1` → `2.50.1` | Path traversal, SSRF por redirección y carga de la telemetría | Sí |
| GHSA-56c3-vfp2-5qqj (CVE-2026-42449) | alta | `>= 2.47.4, < 2.47.14` → `2.47.14` | SSRF en `validateUrlSync()` | Sí |
| GHSA-wg4g-395p-mqv3 (CVE-2026-42282) | media | `<= 2.47.12` → `>= 2.47.13` | Logs en modo HTTP | Sí |
| GHSA-pfm2-2mhg-8wpx (CVE-2026-41495) | media | `<= 2.47.10` → `>= 2.47.11` | Logs de peticiones `/mcp` (HTTP) | Sí |
| GHSA-75hx-xj24-mqrw (sin CVE) | alta | `<= 2.47.5` → `2.47.6` | Transporte HTTP | Sí |
| GHSA-4ggg-h7ph-26qr (CVE-2026-39974) | alta | `<= 2.47.3` → `>= 2.47.4` | HTTP multi-tenant | Sí |

Para los diez anteriores a 2.94.0 solo se leyó el resumen y el rango; como 2.99.0 está fuera de todos los rangos, su aplicabilidad no cambia la elección.

### 2.2 Citados en el CHANGELOG, aviso no accesible (404 en las cuatro URL de cada uno)
Fuente única: `https://raw.githubusercontent.com/czlonkowski/n8n-mcp/v2.99.0/CHANGELOG.md` (HTTP 200), sección «Security». No hay identificador CVE, gravedad ni rango oficial de versiones afectadas. «Corregido en» es lo que dice el CHANGELOG.
| GHSA | Texto del CHANGELOG | Corregido en | Aplicabilidad al modo A |
|---|---|---|---|
| GHSA-ppgm-m8rg-4wqv | «Fix prototype pollution in the workflow auto-fixer and in connection handling for partial workflow updates» | 2.98.1 | **No determinada** (sin aviso). Lo que indica el código [C]: `workflow-auto-fixer.js` y `workflow-diff-engine.js` solo se usan desde los manejadores de herramientas `n8n_*`, deshabilitadas en el modo A |
| GHSA-rqgx-cvr7-hc6x | «Fix credentials and personal data reaching telemetry and server logs» | 2.99.0 | **No determinada** (sin aviso). Lo que indica el código [C]: la telemetría no se ejecuta con la variable de desactivación; en stdio el logger no escribe nada sin `DEBUG=true`, y el lanzador no lo define; 2.99.0 deja de registrar `valuePreview` en `server.js`, en una ruta común a todas las herramientas. **Es el motivo principal para elegir 2.99.0** |
| GHSA-74hp-7jv7-vx4j | «`n8n_workflow_versions` now checks that n8n accepts the API key before serving local backups» | 2.99.0 | No determinada (sin aviso). La herramienta nombrada está deshabilitada y no hay instancia |
| GHSA-xvxq-x6hr-xc2c | «Fix denial of service in shared HTTP deployments through crafted tool input or n8n responses» | 2.99.0 | No determinada (sin aviso). El CHANGELOG lo limita a despliegues HTTP compartidos |
| GHSA-7mg3-m9wx-m555 | «The legacy HTTP server (`USE_FIXED_HTTP=true`) now refuses to start in production with the placeholder `AUTH_TOKEN`» | 2.99.0 | No determinada (sin aviso). El CHANGELOG lo limita al servidor HTTP heredado |

**Conclusión**: 2.99.0 queda fuera del rango de versiones afectadas de los 15 avisos publicados y leídos. Las cinco referencias del §2.2 no son accesibles: el CHANGELOG dice que están corregidas en 2.98.1 o 2.99.0, pero sin el aviso no hay rango oficial, así que su **aplicabilidad queda no determinada**. Esto **no demuestra que 2.99.0 no tenga vulnerabilidades**: solo que no consta ninguna publicada que la incluya. Antes de instalar se repiten estas consultas. Si alguno de esos avisos se publica con un rango que incluya 2.99.0, o aparece uno nuevo que afecte al modo A, no se instala.

## 3. Runtime de Node

### 3.1 Requisito real
- **2.99.0**: `engines.node` `^22.23.4 || ^24.22.1 || >=26.12.1` en el `package.json` del tarball [C]. Según el CHANGELOG de 2.96.2, sigue la versión de seguridad de Node.js de octubre de 2026 y npm solo avisa si no se cumple, salvo con `engine-strict` [D].
- **Node global actual: v24.15.0** [D]. **No cumple** `^24.22.1`. No se toca; se usa un Node portable aparte.
- **Versión exacta propuesta: Node v24.22.1** [D, `index.json`]: 2026-10-20, LTS «Krypton», `security: true`, npm 11.19.1, la más reciente de la rama 24. Cumple `^24.22.1`. No se propone 26.12.1 porque esa rama no es LTS (`lts: false`).

### 3.2 Integridad de Node 24.22.1 (`https://nodejs.org/dist/v24.22.1/`)
- `SHASUMS256.txt` (descargado [C]): `d2046d28c2c3dcd211ac5145c0bf30e2047ef9dfb306693c8c6e2eccd8b95fa5  node-v24.22.1-win-x64.zip`. Según la cabecera HTTP, el zip pesa 37 748 064 bytes, `Last-Modified` 2026-10-20T18:58:26Z [D]. **El zip no se descargó.**
- **Firma de `SHASUMS256.txt.asc`, verificada** [C], con un anillo de claves temporal en la carpeta temporal de la sesión (`GNUPGHOME` propio, borrado después; no se tocó el anillo del usuario):
  - clave pública de `https://raw.githubusercontent.com/nodejs/release-keys/main/keys/5BE8A3F6C8A5C01D106C0AD820B1A390B168D356.asc`;
  - `gpg --verify SHASUMS256.txt.asc` → «Good signature from "Antoine du Hamel"», clave EdDSA con huella `5BE8 A3F6 C8A5 C01D 106C 0AD8 20B1 A390 B168 D356`, firmada el 2026-10-21;
  - gpg avisa de que la clave no está certificada por una firma de confianza. Es lo normal con un anillo nuevo: la confianza viene de que la huella figura en el README de Node v24.22.1 (ficha de T-60) y en `nodejs/release-keys`;
  - el contenido firmado es idéntico a `SHASUMS256.txt`, y la línea del zip es la misma.
- **Lo que falta**: calcular el sha256 del zip cuando se descargue (§5.1, paso 3).

### 3.3 Instalación portable, local y sin tocar el Node global
- **Carpeta**: `%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\`, fuera del repositorio. **No se añade al `PATH`** y no se usa el `.msi`.
- **Ruta que recibe el lanzador**: `%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\node.exe` en `--node`, con `--version-node v24.22.1`. El lanzador no busca en el `PATH` y exige un `.exe`.
- **Paquete**: `--paquete %USERPROFILE%\herramientas-mcp\n8n-mcp-2.99.0\node_modules\n8n-mcp` y `--version-paquete 2.99.0`. Entrada: `dist/mcp/stdio-wrapper.js`.
- **Carpeta de trabajo**: `--carpeta %USERPROFILE%\herramientas-mcp\sesiones-n8n-mcp\` (vacía y sin archivos; el lanzador crea y borra una subcarpeta por arranque).
- **Instalación con el npm del Node portable**, sin pasar por el `PATH`. El zip de Windows incluye `node_modules\npm\bin\npm-cli.js` [D, estructura habitual; no comprobada]:
  ```
  "%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\node.exe" ^
    "%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\node_modules\npm\bin\npm-cli.js" ^
    install n8n-mcp@2.99.0 --prefix "%USERPROFILE%\herramientas-mcp\n8n-mcp-2.99.0" ^
    --save-exact --ignore-scripts --omit=optional --engine-strict ^
    --userconfig "%USERPROFILE%\herramientas-mcp\npmrc-vacio" ^
    --cache "%USERPROFILE%\herramientas-mcp\npm-cache"
  ```
  - `--ignore-scripts`: no se ejecuta ningún script de instalación, tampoco los de las dependencias transitivas. El paquete no tiene [C].
  - `--omit=optional`: no instala `better-sqlite3`, así que no descarga binarios ni compila. `database-adapter.js` recurre a `sql.js` (WASM) [C].
  - `--engine-strict`: si el Node no cumple `engines`, la instalación falla.
  - `--userconfig` vacío y `--cache` local: no hereda `~/.npmrc` (registro, tokens) ni usa ni modifica la caché global.
  - Sin `npm-shrinkwrap.json` [C], las dependencias transitivas se resuelven el día de instalar. El `package-lock.json` generado queda como referencia, y las reinstalaciones se hacen con `npm ci` sobre ese lockfile.
  - En el lockfile, `node_modules/n8n-mcp` debe tener `"version": "2.99.0"`, `"resolved": "https://registry.npmjs.org/n8n-mcp/-/n8n-mcp-2.99.0.tgz"` y `"integrity": "sha512-FkFQkI6w3t1QVL+KHTCBllfgdtkO9uH7M2N/if7ZSYrKQi7+LGrLBDYWRWGdnWTsxI/m77XMu5VTvmbcQpi66w=="`.

## 4. Sobre «esperar 7 días»
- **Es un criterio interno propuesto por BotOps** en la ficha (§0.2 y §9). **No es un requisito del proveedor** (ni n8n-mcp ni npm lo piden) **ni una garantía de seguridad.** Solo da tiempo a que se detecte una publicación maliciosa o rota y a que aparezcan avisos o retiradas; no dice nada de la calidad del código.
- **Cede ante una corrección de seguridad relevante.** Mantener una versión anterior solo para cumplir la espera no está justificado si una posterior corrige un fallo que puede afectar al modo A o a sus riesgos residuales (telemetría, logs). Es el caso de 2.99.0: tiene horas de publicada y se propone por GHSA-rqgx-cvr7-hc6x (§2.2).
- Cuando la espera cede, el resto de comprobaciones se mantienen y no se rebajan. Una versión es instalable si cumple **todo** lo siguiente, comprobado y registrado el día de la instalación:
  1. **Antigüedad**: al menos 7 días desde `time[<versión>]` en npm, **salvo** que la versión incluya una corrección de seguridad relevante que las anteriores no tienen (caso de 2.99.0).
  2. **Integridad**: el sha512 recalculado sobre el tarball coincide con `dist.integrity`, y el lockfile guarda ese valor.
  3. **Procedencia**: la atestación SLSA v1 existe; su subject coincide con el sha512; el repositorio es `czlonkowski/n8n-mcp`, el workflow es `.github/workflows/release.yml` y el commit es igual a `gitHead` y al de la etiqueta `v<versión>`. Después de instalar, `npm audit signatures` sobre la carpeta local no da errores.
  4. **Avisos**: ningún aviso publicado incluye la versión en su rango y afecta a stdio, a las 7 herramientas o a la desactivación de la telemetría. Las entradas de seguridad del CHANGELOG sin aviso accesible se anotan como «aplicabilidad no determinada».
  5. **Controles del modo A sin cambios o revisados**: diff contra la última versión revisada de los archivos del §1.3.
  6. **Runtime**: el Node portable fijado cumple `engines.node`, y se instala con `--engine-strict`.
- Estado de 2.99.0 hoy:
  - cumplidos: 1 (por la excepción), 2, 4 y 5, y la parte documental del 3;
  - pendientes de la instalación: `npm audit signatures` (punto 3) y `--engine-strict` (punto 6).

## 5. Pasos (solo después de la aprobación) y reversión

### 5.1 Henry (o el agente, con la aprobación registrada en la ficha §10)
1. **Repetir las comprobaciones del día**: `npm view n8n-mcp@2.99.0 dist.integrity gitHead` (mismos valores del §1.1) y las consultas de avisos del §2. Si algo cambió o hay un aviso nuevo que afecte al modo A, se detiene y se informa. No se cambia de versión por iniciativa propia.
2. Crear `%USERPROFILE%\herramientas-mcp\`, fuera del repositorio.
3. Descargar `https://nodejs.org/dist/v24.22.1/node-v24.22.1-win-x64.zip`, `SHASUMS256.txt.asc` y la clave del §3.2. `certutil -hashfile node-v24.22.1-win-x64.zip SHA256` tiene que dar `d2046d28c2c3dcd211ac5145c0bf30e2047ef9dfb306693c8c6e2eccd8b95fa5`.
4. Verificar la firma con un anillo temporal, como en el §3.2:
   ```
   export GNUPGHOME="$(mktemp -d)"
   gpg --import 5BE8A3F6C8A5C01D106C0AD820B1A390B168D356.asc
   gpg --verify SHASUMS256.txt.asc
   gpgconf --kill all; rm -rf "$GNUPGHOME"
   ```
   Tiene que decir «Good signature» de Antoine du Hamel con esa huella, y la línea del zip en el `.asc` debe ser la del paso 3.
5. Descomprimir en `%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\`, sin añadirlo al `PATH`. `...\node.exe --version` → `v24.22.1`.
6. Crear el archivo vacío `%USERPROFILE%\herramientas-mcp\npmrc-vacio`, la carpeta `%USERPROFILE%\herramientas-mcp\n8n-mcp-2.99.0\` y la carpeta vacía `%USERPROFILE%\herramientas-mcp\sesiones-n8n-mcp\`, sin ningún archivo de variables.
7. Ejecutar la instalación del §3.3.
8. Comprobaciones posteriores:
   - `integrity`, `resolved` y `version` del lockfile son los del §3.3;
   - no existe `node_modules\better-sqlite3`;
   - `npm audit signatures`, con el mismo `node.exe`, `npm-cli.js` y `--prefix`, no da errores (verifica las firmas del registro y las atestaciones);
   - se registran el sha256 de `node_modules\n8n-mcp\data\nodes.db` y la versión de `acorn` instalada.
9. **No** se ejecuta `n8n-mcp telemetry …` ni ningún otro comando del paquete, ni `npx`, y **no** se edita `~/.n8n-mcp/telemetry.json` (cambio global aparte, ficha §0.6).

### 5.2 Agente (tarea aparte, con pruebas)
1. **Lanzador hecho en R-07 (T-20261024-58)**, probado solo con un proceso simulado (`pruebas/test_lanzar_mcp_n8n.py`). Falta probarlo con el `node.exe` portable y `n8n-mcp-2.99.0` reales. Fija `N8N_MCP_TELEMETRY_DISABLED=true`, `N8N_MCP_VERSION_CHECK_DISABLED=true` (existe desde 2.96.0, así que en 2.99.0 sí tiene efecto), el `DISABLED_TOOLS` de las 21 herramientas y las credenciales vacías. No define `DEBUG`.
2. Añadir la entrada `n8n-docs` a `.mcp.json` del proyecto (ficha §9), que solo llama al lanzador con `--version-node v24.22.1 --version-paquete 2.99.0`.
3. Hacer la prueba de la ficha §7, puntos 3 a 6:
   - directorio de trabajo y entorno;
   - `tools/list` con exactamente 7 herramientas;
   - rechazo de `n8n_list_workflows`;
   - ninguna conexión de red;
   - `lastModified` de `telemetry.json` sin cambios. Con la variable de desactivación, `isEnabled()` devuelve `false` antes de leer el archivo, y `config-manager.js` es idéntico al de 2.94.0 [C];
   - además, el texto `instructions` recibido en `initialize` es el del §1.4.
4. Registrar los resultados en la ficha (historial), en `docs/estado.md` y en `tareas/registro.md`.

### 5.3 Reversión exacta
1. Quitar la entrada `n8n-docs` de `.mcp.json` (o `claude mcp remove n8n-docs --scope project`), y si hace falta `claude mcp reset-project-choices`.
2. Si hiciera falta, revertir con `git revert` el commit que cambió el lanzador o `.mcp.json`.
3. Borrar `%USERPROFILE%\herramientas-mcp\n8n-mcp-2.99.0\`, `...\npm-cache\`, `...\npmrc-vacio`, `...\sesiones-n8n-mcp\` y `...\node-v24.22.1-win-x64\`. Si la carpeta queda vacía, borrar también `%USERPROFILE%\herramientas-mcp\`.
4. No queda nada global por restaurar: no se tocan el `PATH`, el Node global 24.15.0, la configuración ni la caché global de npm ni `~/.n8n-mcp/telemetry.json`. El anillo de `gpg` era temporal.
5. Para cambiar de versión más adelante hace falta una propuesta nueva con la revisión del §4. La versión nueva va en su propia carpeta, y la de 2.99.0 se conserva hasta que pasen las pruebas.

## 6. Telemetría de la ejecución del 2026-05-21 (2.54.0)
- **Lo que se sabe**: existe `~/.n8n-mcp/telemetry.json`, creado el 2026-05-21 por 2.54.0 con `"enabled": true` (ficha, contexto local).
- **Lo que el código de 2.54.0 permite afirmar** (ficha §5.1, [C]):
  - crear `telemetry.json` no envía nada por sí mismo;
  - con la telemetría activa, se envía un evento si el arranque falla (`logStartupError`);
  - se envía `session_start` cuando un cliente MCP manda `initialize`;
  - se envían eventos de uso por cada llamada a una herramienta, en lotes.
- **Lo que no se sabe**: si hubo un fallo de arranque, si se conectó un cliente MCP o si se llamó a alguna herramienta en esa ejecución. **No hay evidencia en un sentido ni en otro**: no se puede afirmar ni que se enviaran datos ni que no se enviaran.
- Relación con el §2: 2.54.0 está en el rango de GHSA-gg57-wj7g-vfrv (`>= 2.51.3, < 2.94.2`). **Si** se hubiera validado algún workflow en esa ejecución, su texto libre podría haber llegado a la telemetría sin sanear. No hay constancia de que ocurriera. GHSA-rqgx-cvr7-hc6x podría afectar también a esa versión, pero sin el texto del aviso no se sabe.
- Para pedir el borrado, el aviso del paquete indica escribir a `romuald@n8n-mcp.com` con el ID de instalación (ficha §5.1). Decidirlo y hacerlo le corresponde a Henry. Este documento no muestra el ID.

## 7. Qué se aprueba con esta propuesta
1. Fijar para el modo A **n8n-mcp 2.99.0**, exactamente, con `dist.integrity` `sha512-FkFQkI6w3t1QVL+KHTCBllfgdtkO9uH7M2N/if7ZSYrKQi7+LGrLBDYWRWGdnWTsxI/m77XMu5VTvmbcQpi66w==` y `gitHead` `9f563df6473c774c894663c1ee0afdcfa82840db`. Ninguna otra versión queda aprobada por esta propuesta.
2. Aceptar que tiene menos de 7 días: la espera interna cede ante la corrección de GHSA-rqgx-cvr7-hc6x y las demás del §2.2.
3. Aceptar el texto `instructions` del §1.4 como dato de un tercero en el contexto.
4. Instalar el Node portable **24.22.1** (`node-v24.22.1-win-x64.zip`, sha256 `d2046d28…b95fa5`) en `%USERPROFILE%\herramientas-mcp\`, sin cambiar el Node global.
5. Usar el criterio del §4, incluida la excepción por seguridad, como regla para las próximas versiones.

Nada de esto autoriza el modo B, el uso con datos de clientes ni cambios en `~/.n8n-mcp/telemetry.json`.
