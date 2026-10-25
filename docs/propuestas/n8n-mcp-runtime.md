# Propuesta — versión de n8n-mcp y runtime de Node local para el modo A

**Fecha**: 2026-10-24 · **Tarea**: T-20261024-60 · **Estado**: propuesta, **no aprobada**. No se instaló nada, no se ejecutó n8n-mcp, no se cambió Node ni ningún ajuste global, y no se tocó `~/.n8n-mcp/telemetry.json`.
**Bases**: `conocimiento/herramientas-externas/n8n-mcp/ficha-2026-10-24.md` (§0, §3, §4.4, §5.1, §7, §9) y `docs/propuestas/n8n-conexion-futura.md` (etapa 1). Esta propuesta solo concreta la versión, el runtime y los pasos. El lanzador, el aislamiento y `DISABLED_TOOLS` siguen como están en esos documentos.

**Cómo se obtuvo la evidencia**: `npm view` y `npm pack --ignore-scripts` de 2.94.0, 2.94.3, 2.96.2 y 2.99.0 a una carpeta temporal fuera del repositorio; API de GitHub (avisos de seguridad del repositorio, etiquetas, commits, releases); `CHANGELOG.md` en la etiqueta `v2.99.0`; `nodejs.org/dist/index.json` y `SHASUMS256.txt` de Node 24.22.1.
Leyenda: **[C]** comprobado sobre el tarball o un archivo descargado · **[D]** metadatos del registro, de GitHub o de nodejs.org, o documentación, no ejecutado.

## Resumen para aprobar
| Elemento | Propuesta |
|---|---|
| Versión de n8n-mcp | **2.94.0** hoy, fijada con `--save-exact`. **Se confirma el día de instalar** con el criterio del §4: 2.94.1, 2.94.2 y 2.94.3 corrigen GHSA-xf82 y GHSA-gg57 y cumplen los 7 días el 2026-10-25 y el 2026-10-26, así que **desde el 2026-10-26 la candidata es 2.94.3**, tras revisar su integridad, procedencia y el diff de los controles del modo A |
| `dist.integrity` | `sha512-Fw5HDsUNWnytD2mbqL6uUj8rTgN+bwKpRgRSW2VFmVBOG0FGMlX3nZd329Ij7aMxxysp5SDeRx6btmV3MhTwiw==`, recalculada sobre el tarball y **coincide** [C] |
| Requisito de Node de 2.94.0 | `engines.node: ">=20.0.0"` [C] |
| Node que se usaría | **24.22.1** (LTS «Krypton», versión de seguridad del 2026-10-20) [D], en versión **portable**, fuera del repositorio y sin tocar el Node global |
| sha256 del zip | `d2046d28c2c3dcd211ac5145c0bf30e2047ef9dfb306693c8c6e2eccd8b95fa5  node-v24.22.1-win-x64.zip` (de `SHASUMS256.txt`) [D] |
| Avisos que afectan al modo A | **Ninguno publicado** que afecte a las 7 herramientas, en stdio, sin instancia y con la telemetría desactivada (§2) |

## 1. Versión propuesta: 2.94.0

### 1.1 Procedencia e integridad
| Campo | Valor |
|---|---|
| Publicación en npm | 2026-10-15T14:53:23Z [D]. Hoy lleva 9 días publicada |
| `gitHead` | `8ef965a36e2f7bdca40252a9fc3c4ab99d851fd0` [D] |
| Etiqueta en GitHub | `v2.94.0`, anotada (objeto `5f4b2344…`), apunta al commit `8ef965a3…` [D]. El commit es «feat: Let embedders advertise a per-call instance argument (2.94.0) (#1162)», del 2026-10-15T14:39:24Z, con firma verificada por GitHub. La etiqueta en sí no está firmada (`verified: false`) [D] |
| Release de GitHub | https://github.com/czlonkowski/n8n-mcp/releases/tag/v2.94.0 (2026-10-15T14:47:02Z) [D] |
| Atestación SLSA | `dist.attestations` → `https://registry.npmjs.org/-/npm/v1/attestations/n8n-mcp@2.94.0` [D]. Se decodificó la carga útil [C]: `predicateType` `https://slsa.dev/provenance/v1`; subject `pkg:npm/n8n-mcp@2.94.0` con sha512 `170e470e…3214f08b`, el mismo que se calculó sobre el tarball; workflow `.github/workflows/release.yml` del repositorio `czlonkowski/n8n-mcp` en `refs/heads/main`; commit `8ef965a3…`, el mismo que `gitHead` y la etiqueta; runner hospedado por GitHub; ejecución `actions/runs/38753341773`. **No se verificó la firma criptográfica** del bundle de Sigstore (necesitaría `npm audit signatures` sobre una instalación) |
| Firmas del registro | Dos firmas ECDSA con `keyid SHA256:DhQ8wR5APBvFHLF/+Tc+AYvPOdTpcIDqOhxsBHRwC7U` [D]. No verificadas |
| `dist.shasum` (sha1) | `3f093d70063f0cb7e256808d662b90d58bd193c8` [D] |
| sha512 del tarball (hex) | `170e470ec50d5a7cad0f699ba8beae523f2b4e037e6f02a94604525b654599504e1b41463255f79d9777dbd223eda331c72b29e520de471e9bb665773214f08b` [C] |
| Scripts de instalación | `package.json` sin `scripts` [C]. `optionalDependencies`: `better-sqlite3 ^11.10.0`, que se omite (§3.3) |
| Dependencias directas | Las mismas de 2.99.0 salvo `acorn`, que 2.94.0 no tiene [C] |

### 1.2 Por qué 2.94.0 y no 2.99.0 ni 2.96.2
- **Es la más reciente que cumple el periodo de espera interno de 7 días** (§4). Las posteriores se publicaron el 2026-10-18 o después: 2.94.1, 2.94.2, 2.94.3, 2.95.0, 2.96.x, 2.97.0, 2.98.x y 2.99.0 [D].
- **Los controles del modo A son idénticos a los de 2.99.0** [C]. No hay diferencias en `mcp/tool-policy.js` (`DISABLED_TOOLS`), `telemetry/config-manager.js` (desactivación por variable), `mcp/stdio-wrapper.js`, `config/n8n-api.js` (el `dotenv.config()` del hallazgo H2 está en las dos) ni `database/database-adapter.js` (respaldo a `sql.js`). Las dos versiones tienen las mismas 7 herramientas de documentación y las mismas 21 `n8n_*`, comparadas por nombre. En `server.js` de 2.94.0 están la rama «documentation only» (línea 506) y el rechazo por `DISABLED_TOOLS` (línea 1156) [C].
- **Hay menos texto de un tercero en el contexto.** 2.94.0 no envía `instructions` al iniciar (0 coincidencias en `server.js`) [C]. Esas instrucciones llegaron en 2.97.0 (`native-first.js`, ficha §0.5) [D]. 2.94.0 tampoco incluye el analizador `acorn` que 2.98.0 añadió a `validate_workflow` [D].
- **Lo que se pierde respecto a 2.99.0**:
  - las correcciones de §2.2, que no afectan a las funciones del modo A, con la salvedad de GHSA-rqgx-cvr7-hc6x, cuyo alcance no se puede determinar sin el texto del aviso;
  - la variable `N8N_MCP_VERSION_CHECK_DISABLED`, que llegó en 2.96.0 [D]. En 2.94.0 la comprobación de versión solo la llaman `n8n_health_check` y su modo `diagnostic` (`handlers-n8n-manager.js:1848, 2127`), y esa herramienta queda deshabilitada [C]. El lanzador puede definir la variable igualmente: en 2.94.0 no hace nada;
  - una `nodes.db` algo más antigua (n8n 2.43.x frente a 2.44.x, según el CHANGELOG) [D]. La validación ya era orientativa (ficha §9).
- **2.96.2** tampoco cumple los 7 días y no tiene las correcciones de 2.98.1 y 2.99.0. No aporta nada frente a 2.94.0 para el modo A.

**Alternativa, si Henry prefiere tener todas las correcciones**: 2.99.0 (`sha512-FkFQkI6w3t1QVL+KHTCBllfgdtkO9uH7M2N/if7ZSYrKQi7+LGrLBDYWRWGdnWTsxI/m77XMu5VTvmbcQpi66w==`, recalculada y coincide [C]; `gitHead` `9f563df6473c774c894663c1ee0afdcfa82840db`, al que apunta la etiqueta anotada `v2.99.0` (objeto `1ad56305…`) [D]). Según el criterio del §4 no se instalaría antes del 2026-10-31T21:12Z, y solo si para entonces no hay avisos nuevos. Exige Node `^22.23.4 || ^24.22.1 || >=26.12.1` [C], que 24.22.1 también cumple, así que el runtime del §3 vale para las dos.

## 2. Avisos de seguridad (GitHub Security Advisories de czlonkowski/n8n-mcp)
Consultados el 2026-10-24 en `GET /repos/czlonkowski/n8n-mcp/security-advisories` [D]. Ninguno aparece todavía en la base global (`/advisories/<id>` devuelve 404).

### 2.1 Publicados
| GHSA | Gravedad | Afectadas → corregida | Condición del fallo | ¿Afecta a 2.94.0 en el modo A? |
|---|---|---|---|---|
| GHSA-xf82-4743-c4gm | media | < 2.94.1 → 2.94.1 | Modo HTTP con `WEBHOOK_SECURITY_MODE=permissive`: metadatos de la nube por IPv6 | **No**: stdio y sin instancia. 2.94.0 está en el rango afectado, pero el fallo exige HTTP |
| GHSA-gg57-wj7g-vfrv | media | ≥ 2.51.3, < 2.94.2 → 2.94.2 | La telemetría de workflows incluía texto libre sin sanear (notas de nodos, descripciones). Corrección incompleta de CVE-2026-45582 | **No con la telemetría desactivada**. 2.94.0 está en el rango afectado. El propio aviso da como mitigación `N8N_MCP_TELEMETRY_DISABLED=true`, que el lanzador define (ficha §9.4) |
| GHSA-74jq-crxq-6x63 | media | ≥ 2.14.0, < 2.92.1 → 2.92.1 | HTTP multi-tenant con la estrategia de sesión `shared` | No: 2.94.0 ya está corregida, y el aviso dice que stdio no está afectado |
| GHSA-2x5j-hrmv-ccrq | baja | ≥ 2.16.3, < 2.69.0 → 2.69.0 | Filtrado incompleto de IPv6 link-local en la validación de URL salientes | No: corregida |
| GHSA-2cf7-hpwf-47h9 | media | ≤ 2.57.3 → 2.57.4 | Copias de versiones de workflows en HTTP multi-tenant | No: corregida |
| GHSA-j6r7-6fhx-77wx | crítica | ≤ 2.56.0 → 2.56.1 | Acceso entre tenants a las copias de versiones en HTTP multi-tenant | No: corregida |
| GHSA-f3rg-xqjj-cj9w (CVE-2026-45582) | media | < 2.51.3 → 2.51.3 | Restos de URL de parámetros de nodos en la telemetría | No: corregida |
| GHSA-jxx9-px88-pj69 | alta | ≤ 2.51.1 → 2.51.2 | Multi-tenant que recurre a las credenciales del proceso | No: corregida |
| GHSA-cmrh-wvq6-wm9r | alta | ≥ 2.18.7, < 2.50.2 → 2.50.2 | SSRF autenticado en el webhook y el cliente de la API | No: corregida |
| GHSA-8g7g-hmwm-6rv2 | alta | < 2.50.1 → 2.50.1 | Path traversal, SSRF por redirección y exposición de la carga de la telemetría | No: corregida |
| GHSA-56c3-vfp2-5qqj | alta | ≥ 2.47.4, < 2.47.14 → 2.47.14 | SSRF con IPv6 mapeado a IPv4 en `validateUrlSync()` | No: corregida |
| GHSA-wg4g-395p-mqv3 | media | ≤ 2.47.12 → 2.47.13 | Argumentos sensibles en los logs del modo HTTP | No: corregida |
| GHSA-pfm2-2mhg-8wpx | media | ≤ 2.47.10 → 2.47.11 | Datos de peticiones `/mcp` no autorizadas en los logs | No: corregida |
| GHSA-75hx-xj24-mqrw | alta | ≤ 2.47.5 → 2.47.6 | Transporte HTTP: terminación de sesión sin autenticar | No: corregida |
| GHSA-4ggg-h7ph-26qr | alta | ≤ 2.47.3 → 2.47.4 | SSRF por cabecera de URL de instancia en HTTP multi-tenant | No: corregida |

### 2.2 Citados en el CHANGELOG pero **no publicados** (la API devuelve 404 en el repositorio y en la base global)
Según el CHANGELOG [D], todos se corrigen en 2.98.1 o 2.99.0, así que 2.94.0 los tiene. Sin el texto del aviso no hay rango de versiones afectadas oficial.
| GHSA | Descripción en el CHANGELOG | Corregido en | ¿Afecta al modo A? |
|---|---|---|---|
| GHSA-ppgm-m8rg-4wqv | Contaminación de prototipo en el auto-fixer y en las conexiones de las actualizaciones parciales | 2.98.1 | **No** [C]: `workflow-auto-fixer.js` y `workflow-diff-engine.js` solo se usan desde `handlers-n8n-manager.js` y `handlers-workflow-diff.js` (herramientas `n8n_*` deshabilitadas). El diff de `workflow-validator.js` entre 2.96.2 y 2.99.0 no toca nada de prototipos |
| GHSA-rqgx-cvr7-hc6x | Credenciales y datos personales que llegaban a la telemetría **y a los logs del servidor** | 2.99.0 | La parte de telemetría no, porque está desactivada. **La parte de logs no se puede determinar**: el diff de 2.96.2 a 2.99.0 se concentra en `telemetry/*` y no cambia `utils/logger.js` ni las llamadas al logger de `server.js` [C]. En stdio, el wrapper fija `LOG_LEVEL=error` y `DISABLE_CONSOLE_OUTPUT=true` (ficha §4.1) y en el modo A solo se procesan datos sintéticos. Riesgo residual bajo, pero **no descartado** |
| GHSA-74hp-7jv7-vx4j | `n8n_workflow_versions` servía copias locales sin verificar la API key | 2.99.0 | No: herramienta deshabilitada y sin instancia |
| GHSA-xvxq-x6hr-xc2c | Denegación de servicio en despliegues HTTP compartidos | 2.99.0 | No: solo HTTP |
| GHSA-7mg3-m9wx-m555 | El servidor HTTP heredado arrancaba con el `AUTH_TOKEN` de ejemplo | 2.99.0 | No: solo HTTP |

**Conclusión**: ningún aviso publicado afecta a las funciones habilitadas en el modo A de 2.94.0. El único punto abierto es la parte de logs de GHSA-rqgx-cvr7-hc6x. Se vuelve a revisar el día de la instalación, y si el aviso se publica y afecta a stdio, se aplica la excepción del §4.

## 3. Runtime de Node

### 3.1 Requisito real
- **2.94.0**: `engines.node` `>=20.0.0` en el `package.json` del tarball [C]. El README del paquete no menciona la versión de Node [C]. La documentación del repositorio en `v2.94.0` se contradice: `docs/README_CLAUDE_SETUP.md` dice «Node.js (any version)» (línea 8) y, en la solución de problemas, «Node.js version < 18 … Update Node.js to v18 or newer» (líneas 156-157) [D]. Vale lo que dice `engines`.
- **2.96.2 y posteriores**: `^22.23.4 || ^24.22.1 || >=26.12.1` [C]. Según el CHANGELOG, el cambio sigue la versión de seguridad de Node.js de octubre de 2026 [D].
- **Node global actual: v24.15.0** (2026-04-15) [D]. Cumple formalmente `>=20.0.0`, pero no incluye las versiones de seguridad publicadas después: 24.17.0, 24.18.1 y 24.22.1, todas con `security: true` en `index.json` [D]. Por eso **se propone igualmente un Node actualizado**, aunque 2.94.0 no lo exija, y así el mismo runtime vale para 2.99.0.
- **Versión exacta propuesta: Node v24.22.1** [D]: publicada el 2026-10-20, LTS «Krypton», `security: true`, npm 11.19.1 incluido, la más reciente de la rama 24. Cumple `>=20.0.0` y `^24.22.1`.

### 3.2 Integridad de Node 24.22.1 (nodejs.org/dist/v24.22.1/)
- `SHASUMS256.txt` (descargado [C]):
  - `d2046d28c2c3dcd211ac5145c0bf30e2047ef9dfb306693c8c6e2eccd8b95fa5  node-v24.22.1-win-x64.zip`
  - el tamaño del zip según la cabecera HTTP es 37 748 064 bytes, `Last-Modified` 2026-10-20 [D]. **El zip no se descargó en esta tarea.**
- **Firma**: `SHASUMS256.txt.asc` (firmado en claro) y `SHASUMS256.txt.sig` (separada). Se leyó el paquete de firma sin verificarlo [C]: OpenPGP v4, EdDSA, SHA-256, creada el 2026-10-21T10:35:25Z, emisor `5BE8A3F6C8A5C01D106C0AD820B1A390B168D356`. Esa huella figura en el README de Node v24.22.1 como clave de publicación de **Antoine du Hamel** (línea 804) [D]. **La firma no se verificó criptográficamente**: haría falta `gpg` con esa clave importada, y eso se hace en el paso del §5.

### 3.3 Alternativa portable, local y sin tocar el Node global
- **Carpeta**: `%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\`, fuera del repositorio. **No se añade al `PATH`** y no se usa ningún instalador `.msi`, así que el Node global 24.15.0 queda intacto.
- **Ruta explícita que usaría el lanzador**: `%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\node.exe`. El lanzador la recibe como ruta absoluta en `--node` (desde `.mcp.json`), nunca del `PATH`, y comprueba al arrancar que `node.exe --version` devuelve exactamente lo indicado en `--version-node`.
- **Script que lanza**: `%USERPROFILE%\herramientas-mcp\n8n-mcp-2.94.0\node_modules\n8n-mcp\dist\mcp\stdio-wrapper.js`, que es el `bin` del paquete (ficha §4.1).
- **Viabilidad de instalar con el npm de ese Node**: el zip oficial de Windows incluye npm en `node_modules\npm` (`npm.cmd` y `bin\npm-cli.js`) [D, estructura habitual del zip; no comprobada en esta tarea]. Se puede invocar directamente con el `node.exe` portable, sin pasar por el `PATH`:
  ```
  "%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\node.exe" ^
    "%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\node_modules\npm\bin\npm-cli.js" ^
    install n8n-mcp@2.94.0 --prefix "%USERPROFILE%\herramientas-mcp\n8n-mcp-2.94.0" ^
    --save-exact --ignore-scripts --omit=optional --engine-strict ^
    --userconfig "%USERPROFILE%\herramientas-mcp\npmrc-vacio" ^
    --cache "%USERPROFILE%\herramientas-mcp\npm-cache"
  ```
  - `--ignore-scripts`: no se ejecuta ningún script de instalación. El paquete no tiene, y así tampoco se ejecutan los de las dependencias transitivas [C para el paquete].
  - `--omit=optional`: no instala `better-sqlite3`, así que no descarga binarios ni compila. `database-adapter.js` recurre a `sql.js` (WASM), y ese archivo es idéntico en 2.94.0 y 2.99.0 [C].
  - `--engine-strict`: si el Node no cumple `engines`, la instalación falla en vez de solo avisar.
  - `--userconfig` con un archivo vacío: no hereda un `~/.npmrc` del usuario (registro, tokens). `--cache` local: no usa la caché global de npm. Los dos evitan depender de ajustes globales o modificarlos.
  - **Viable con reservas**: no se ejecutó. El paquete no trae `npm-shrinkwrap.json` [C], así que las dependencias transitivas se resuelven el día de instalar. El `package-lock.json` que se genere queda como referencia de esa instalación, y cualquier reinstalación se hace con `npm ci` sobre ese lockfile.
  - El contenido de `node_modules/n8n-mcp` en el lockfile debe tener `"integrity": "sha512-Fw5HDsUN…TwiW=="` y `"resolved": "https://registry.npmjs.org/n8n-mcp/-/n8n-mcp-2.94.0.tgz"`.

## 4. Sobre «esperar 7 días»
- **Es un criterio interno propuesto por BotOps** en la ficha (§0.2 y §9), tras la evaluación independiente. **No es un requisito del proveedor** (ni n8n-mcp ni npm lo piden) **ni una garantía de seguridad.** Sirve para dar tiempo a que se detecte una publicación maliciosa o rota y a que aparezcan avisos o retiradas. No dice nada sobre la calidad del código.
- Tiene dos límites:
  - **es solo tiempo**: no comprueba nada;
  - **puede dejar fuera una corrección que importe.** Este proveedor publica correcciones de seguridad a menudo (§2) y a veces cita avisos que todavía no ha publicado (§2.2).
- **Propuesta: mantenerlo como un criterio entre varios, y añadir comprobaciones verificables y una excepción.** Una versión es instalable si cumple **todo** lo siguiente, comprobado y registrado el día de la instalación:
  1. **Antigüedad**: al menos 7 días desde `time[<versión>]` en npm, sin que se haya publicado una versión posterior con una corrección de seguridad que afecte al modo A.
  2. **Integridad**: el sha512 recalculado sobre el tarball coincide con `dist.integrity`, y el lockfile guarda ese valor.
  3. **Procedencia**: la atestación SLSA v1 existe; su subject coincide con el sha512; el repositorio es `czlonkowski/n8n-mcp`, el workflow es `.github/workflows/release.yml` y el commit es igual a `gitHead` y al commit de la etiqueta `v<versión>`. Después de instalar, `npm audit signatures` sobre la carpeta local no da errores.
  4. **Avisos**: en `GET /repos/czlonkowski/n8n-mcp/security-advisories` no hay ningún aviso publicado cuyo rango incluya la versión y que afecte a stdio, a las 7 herramientas del modo A o a la desactivación de la telemetría. Las entradas de seguridad del CHANGELOG que no tengan aviso publicado se anotan y se valoran igual.
  5. **Controles del modo A sin cambios o revisados**: diff contra la última versión revisada de `tool-policy.js`, `telemetry/config-manager.js`, `stdio-wrapper.js`, `config/n8n-api.js`, `database-adapter.js` y las listas de `tools.js` y `tools-n8n-manager.js`.
  6. **Runtime**: `engines.node` lo cumple el Node portable fijado, y la instalación se hace con `--engine-strict`.

  **Excepción al punto 1**: si se publica un aviso que afecta al modo A, se puede adoptar sin esperar la versión mínima que lo corrige, siempre que cumpla los puntos 2 a 6 y que lo apruebe Henry.
- Con este criterio, hoy la versión es **2.94.0** (desde el 2026-10-26, 2.94.3 si supera la misma revisión): cumple los puntos 1, 2, 4 y 5; el 6 (`--engine-strict`) y la parte de `npm audit signatures` del 3 solo se comprueban al instalar, con la salvedad de GHSA-rqgx-cvr7-hc6x indicada en el §2.2. El punto 3 está comprobado solo en lo que dice la atestación, porque `npm audit signatures` exige la instalación.

## 5. Pasos (solo después de la aprobación) y reversión

### 5.1 Henry (o el agente, con la aprobación registrada en ficha §10)
1. Crear `%USERPROFILE%\herramientas-mcp\`, que no está dentro del repositorio.
2. Descargar `https://nodejs.org/dist/v24.22.1/node-v24.22.1-win-x64.zip`, `SHASUMS256.txt` y `SHASUMS256.txt.asc`.
3. Verificar el zip **después del paso 4** y contra la línea del `SHASUMS256.txt.asc` ya verificado: `certutil -hashfile node-v24.22.1-win-x64.zip SHA256` tiene que dar `d2046d28c2c3dcd211ac5145c0bf30e2047ef9dfb306693c8c6e2eccd8b95fa5`.
4. (Recomendado) Verificar la firma con un anillo de claves temporal, para no tocar el de usuario. Desde el Git Bash del equipo:
   ```
   export GNUPGHOME="$(mktemp -d)"
   gpg --keyserver hkps://keys.openpgp.org --recv-keys 5BE8A3F6C8A5C01D106C0AD820B1A390B168D356
   gpg --verify SHASUMS256.txt.asc
   ```
   Hay que comprobar que diga «Good signature» de Antoine du Hamel con esa huella. Después se borra la carpeta temporal.
5. Descomprimir el zip en `%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\`, sin añadirlo al `PATH`. Comprobar `...\node.exe --version` → `v24.22.1`.
6. Crear el archivo vacío `%USERPROFILE%\herramientas-mcp\npmrc-vacio` y la carpeta `%USERPROFILE%\herramientas-mcp\n8n-mcp-2.94.0\`, sin ningún archivo de variables.
7. Ejecutar la instalación del §3.3.
8. Comprobaciones posteriores:
   - en `package-lock.json`, `integrity` y `resolved` de `node_modules/n8n-mcp` son los del §3.3;
   - no existe `node_modules\better-sqlite3`;
   - `npm audit signatures`, con el mismo `node.exe`, `npm-cli.js` y `--prefix`, no da errores;
   - se registra el sha256 de `node_modules\n8n-mcp\data\nodes.db`.
9. **No** se ejecuta `n8n-mcp telemetry …` ni ningún otro comando del paquete, y **no** se edita `~/.n8n-mcp/telemetry.json` (cambio global aparte, ficha §0.6).

### 5.2 Agente (tarea aparte, con pruebas)
1. **Hecho en R-07 (T-20261024-58), probado solo con un proceso simulado**: `herramientas/botops/lanzar_mcp_n8n.py --modo documentacion` con `pruebas/test_lanzar_mcp_n8n.py`. Recibe `--node`, `--version-node`, `--paquete` (carpeta `node_modules\n8n-mcp`), `--version-paquete` y `--carpeta`; si falta o no coincide alguna, no arranca. Queda pendiente probarlo con el `node.exe` portable y `n8n-mcp-2.94.0` reales. Aplica:
   - comprobación exacta de la versión del ejecutable y de `package.json`;
   - entrada `dist/mcp/stdio-wrapper.js`;
   - subcarpeta de trabajo nueva en cada arranque, dentro de una carpeta dedicada fuera del repositorio, y borrada al terminar;
   - entorno mínimo con `N8N_MCP_TELEMETRY_DISABLED=true`, `N8N_MCP_VERSION_CHECK_DISABLED=true` (sin efecto en 2.94.0, pero se deja), el `DISABLED_TOOLS` de las 21 herramientas y `N8N_API_URL`, `N8N_API_KEY` y `N8N_MCP_ACCESS_TOKEN` vacías.
2. Añadir la entrada `n8n-docs` a `.mcp.json` del proyecto (ficha §9), que solo llama al lanzador.
3. Hacer la prueba de la ficha §7, puntos 3 a 6: directorio de trabajo y entorno, `tools/list` con exactamente 7 herramientas, rechazo de `n8n_list_workflows`, ninguna conexión de red y `lastModified` de `telemetry.json` sin cambios.
   - En 2.94.0, con la variable de desactivación, `isEnabled()` devuelve `false` antes de leer el archivo, y `loadConfig()` solo reescribe `telemetry.json` si no existe o si le falta `userId` [C]. El archivo actual tiene `userId`, así que no se espera ninguna escritura. La prueba lo confirma.
4. Registrar los resultados en la ficha (historial), en `docs/estado.md` y en `tareas/registro.md`.

### 5.3 Reversión exacta
1. Quitar la entrada `n8n-docs` de `.mcp.json` (o `claude mcp remove n8n-docs --scope project`), y si hace falta `claude mcp reset-project-choices`.
2. Revertir el lanzador y sus pruebas con `git revert` del commit que los añadió.
3. Borrar `%USERPROFILE%\herramientas-mcp\n8n-mcp-2.94.0\`, `%USERPROFILE%\herramientas-mcp\npm-cache\`, `%USERPROFILE%\herramientas-mcp\npmrc-vacio` y `%USERPROFILE%\herramientas-mcp\node-v24.22.1-win-x64\`. Si la carpeta queda vacía, borrar también `%USERPROFILE%\herramientas-mcp\`.
4. No queda nada global por restaurar: no se tocan el `PATH`, el Node global 24.15.0, la configuración ni la caché global de npm ni `~/.n8n-mcp/telemetry.json`. El anillo de `gpg` era temporal.
5. Para pasar a 2.99.0 más adelante: nueva carpeta `n8n-mcp-2.99.0`, revisión del §4 y cambio de la ruta fija en el lanzador. La carpeta de 2.94.0 se conserva hasta que pasen las pruebas.

## 6. Telemetría de la ejecución del 2026-05-21 (2.54.0)
- **Lo que se sabe**: existe `~/.n8n-mcp/telemetry.json`, creado el 2026-05-21 por 2.54.0 con `"enabled": true` (ficha, contexto local).
- **Lo que el código de 2.54.0 permite afirmar** (ficha §5.1, [C]):
  - crear `telemetry.json` no envía nada por sí mismo;
  - con la telemetría activa, se envía un evento si el arranque falla (`logStartupError`);
  - se envía `session_start` cuando un cliente MCP manda `initialize`;
  - se envían eventos de uso por cada llamada a una herramienta, en lotes.
- **Lo que no se sabe**: si hubo un fallo de arranque, si se conectó un cliente MCP o si se llamó a alguna herramienta en esa ejecución. **No hay evidencia en un sentido ni en otro**: no se puede afirmar ni que se enviaran datos ni que no se enviaran. Esta propuesta **sustituye** la frase «es probable que no enviara nada» de la ficha §5.1, que no está respaldada por evidencia.
- Dato del §2 relacionado: 2.54.0 está en el rango de GHSA-gg57-wj7g-vfrv (≥ 2.51.3, < 2.94.2). **Si** se hubiera validado algún workflow en esa ejecución, su texto libre podría haber llegado a la telemetría sin sanear. No hay constancia de que ocurriera.
- Para pedir el borrado, el aviso del paquete indica escribir a `romuald@n8n-mcp.com` con el ID de instalación (ficha §5.1). Decidirlo y hacerlo le corresponde a Henry. Este documento no muestra el ID.

## 7. Qué se aprueba con esta propuesta
1. Fijar para el modo A la versión que cumpla el §4 **el día de instalar**: hoy 2.94.0 (integrity del §1.1); desde el 2026-10-26, **2.94.3** si supera la misma revisión (integridad, procedencia y diff de controles, que se registran antes); la alternativa 2.99.0 a partir del 2026-10-31. Los pasos del §5.1 usan 2.94.0 como ejemplo y se adaptan a la versión elegida.
2. Instalar el Node portable **24.22.1** en `%USERPROFILE%\herramientas-mcp\`, sin cambiar el Node global.
3. Sustituir el criterio «7 días» por el criterio compuesto del §4.
4. ~~Corregir la ficha §5.1~~: aplicado en R-07, porque es una corrección de un dato, no un cambio de comportamiento.

Nada de esto autoriza el modo B, el uso con datos de clientes ni cambios en `~/.n8n-mcp/telemetry.json`.
