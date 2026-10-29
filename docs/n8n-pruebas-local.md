# n8n de pruebas local — instalación y ejecución del workflow sintético

**Fecha**: 2026-10-28 · **Tarea**: T-20261028-34 (cliente: común) · **Autorización**: Henry, 2026-10-28, para montar un n8n de pruebas local aislado y ejecutar el workflow sintético y sus 12 casos.
**Estado**: **probado con simulaciones** (workflow ejecutado en un n8n local de pruebas con datos sintéticos). **No** probado: servidor/interfaz de n8n, webhooks, credenciales, producción. Nodos HTTP y reintentos: probados contra un receptor simulado en 127.0.0.1 (T-20261029-02, §12). Nada de esto toca producción.

## 1. Inspección previa (antes de instalar)
| Elemento | Hallazgo |
|---|---|
| Material leído | `conectores/n8n/README.md`, `propuesta-entorno-pruebas.md` (opción A: local), `conectores/n8n/workflows/` (README, JSON, casos, generador), `pruebas/test_workflow_n8n.py`, `pruebas/test_lanzar_mcp_n8n.py`, ADR 0010 |
| Workflow sintético | `conectores/n8n/workflows/botops-eventos-sintetico.json` (T-20261024-59): Inicio manual → 12 eventos simulados → validación → duplicados → clasificación → CRM simulado → aviso simulado. Solo nodos locales (`manualTrigger`, `set`, `splitOut`, `if`, `removeDuplicates`, `switch`); sin credenciales, sin URL, sin webhook |
| Los 12 casos | `conectores/n8n/workflows/casos-eventos-sinteticos.json` (entrada y salida esperada). El caso 4 (duplicado) no es una salida de n8n: se espera que el item no pase. Se esperan 11 items en total (6 rechazos + 5 procesados) |
| `test_lanzar_mcp_n8n.py` | Se refiere a **n8n-mcp** (lanzador con hijo simulado); no tiene relación con ejecutar n8n. No se usó ni se instaló n8n-mcp |
| ADR 0010 | Tres entornos; el equipo de Henry es solo desarrollo/pruebas. No se instala nada en el VPS ni se toca producción |
| Equipo | Node v24.15.0, npm/npx 11.12.1; **sin Docker**; disco C: 98 % ocupado (11 GB libres al empezar); globales previos: `@anthropic-ai/claude-code`, `bun`, `n8n-mcp@2.54.0` (no es n8n); no existía la carpeta de datos de n8n del usuario |
| Registro npm | `https://registry.npmjs.org/` |

El workflow no contiene ningún nodo de red: **no hay destinos que simular**. Por eso no se arrancó ningún servidor simulado (ver §6, «Lo no ejecutado»).

## 2. Versión elegida y motivo
**n8n 2.45.5** (dist-tag `stable` y `latest` del registro npm el 2026-10-28; `engines.node >= 24.0.0`, compatible con Node 24.15.0).
- Es una versión **fija**: `npm install --save-exact`, registrada en `package.json` y `package-lock.json` de la carpeta de pruebas. No se usa «latest» en ningún comando.
- Se eligió `stable` y no `beta/next/rc` (2.46.1) para probar contra una versión liberada.
- Pendiente de la propuesta original: la versión de n8n de producción es desconocida; si difiere mucho, estas pruebas no equivalen a ejecutar allí. Licencia (Sustainable Use License): uso interno de pruebas, **sin revisión jurídica** hecha.

## 3. Ubicación y aislamiento
Todo está **fuera del repositorio**, en `C:\Users\h.quintero\Documents\DESARROLLOS_IA\n8n-pruebas\`:
- `node_modules\` y `package.json`: instalación local (no global; no se tocó `npm -g`, PATH, variables del sistema ni servicios).
- `datos\`: almacenamiento de n8n (`N8N_USER_FOLDER`): base SQLite propia, clave de cifrado autogenerada de prueba (`datos\.n8n\config`), sin credenciales.
- `install.log`, `ejecucion1.out`, `ejecucion2.out`: registro de la instalación y salida cruda de las dos ejecuciones.
- Escucha configurada solo en `127.0.0.1`; telemetría, notificaciones de versión y plantillas desactivadas.
- Sin credenciales reales; sin conexión a smfautomatic.com, LucidBot, SIESA, CRM ni n8n de producción.
- Efecto fuera de esa carpeta: la caché de npm del usuario (`%LocalAppData%\npm-cache`) crece, como en cualquier instalación.

## 4. Comandos exactos (Git Bash)
Variables comunes (se pasan en el propio entorno del comando; no hay archivo de entorno):
```bash
export N8N_USER_FOLDER=C:/Users/h.quintero/Documents/DESARROLLOS_IA/n8n-pruebas/datos \
  N8N_HOST=127.0.0.1 N8N_LISTEN_ADDRESS=127.0.0.1 N8N_PORT=5678 \
  N8N_DIAGNOSTICS_ENABLED=false N8N_VERSION_NOTIFICATIONS_ENABLED=false \
  N8N_TEMPLATES_ENABLED=false N8N_PERSONALIZATION_ENABLED=false
```
**Instalación** (una vez; tardó 22 min por la red, 2353 paquetes):
```bash
mkdir -p /c/Users/h.quintero/Documents/DESARROLLOS_IA/n8n-pruebas
cd /c/Users/h.quintero/Documents/DESARROLLOS_IA/n8n-pruebas
npm install --prefix . n8n@2.45.5 --save-exact --no-audit --no-fund
```
**Importar el workflow** (lee el JSON del repositorio sin modificarlo; devuelve el id):
```bash
cd /c/Users/h.quintero/Documents/DESARROLLOS_IA/n8n-pruebas
node node_modules/n8n/bin/n8n import:workflow --input=C:/Users/h.quintero/Documents/DESARROLLOS_IA/TICDS-BotOps/conectores/n8n/workflows/botops-eventos-sintetico.json
node node_modules/n8n/bin/n8n list:workflow      # id usado: RhrSF4EgC0EFA2dm
```
**Ejecutar** (proceso en primer plano que termina solo; no deja servidor ni puertos abiertos):
```bash
node node_modules/n8n/bin/n8n execute --id=RhrSF4EgC0EFA2dm --rawOutput > ejecucion1.out
```
**Arranque / parada del servidor n8n (interfaz web)**: **no se usó ni se probó.** La ejecución se hizo con la CLI. Si algún día se necesita la interfaz: `node node_modules/n8n/bin/n8n start` con las mismas variables, anotando el PID del proceso lanzado y deteniendo solo ese PID. Queda **preparado, no probado**.
**Análisis del resultado**: script propio de comparación (no está en el repo) que lee `ejecucion1.out`, localiza el item final de cada `id_evento` en los nodos `Rechazo: validación`, `Aviso simulado` y `Sin aviso`, y lo compara con `esperado` de `casos-eventos-sinteticos.json`.

## 5. Resultado de los 12 casos (ejecución real en n8n 2.45.5)
Ejecución 1 y 2: estado `success` en los 15 nodos, sin error de ejecución; 12 items de entrada tras Split Out → 6 válidos / 6 inválidos → Quitar duplicados deja 5 → Clasificar: reclamo 1, pedido_solicitado 1, interes 1, otro 2 → CRM simulado (4 corridas, 5 items) → aviso: 2 con aviso, 3 sin aviso. Total de items finales: **11**, como se predecía.

| # | Caso | Esperado | Obtenido | Resultado |
|---|---|---|---|---|
| 1 | Interés por precio (ev-0001) | procesado, `interes`, aviso falso | procesado, `interes`, aviso falso, CRM simulado con `simulado: true` | OK |
| 2 | Pedido concreto (ev-0002) | procesado, `pedido_solicitado`, aviso verdadero | igual (rama «Aviso simulado») | OK |
| 3 | Reclamo (ev-0003) | procesado, `reclamo`, aviso verdadero | igual (rama «Aviso simulado») | OK |
| 4 | Duplicado de ev-0001 | descartado | `Quitar duplicados` deja pasar 5 de 6 válidos; el id ev-0001 aparece una sola vez en la salida | OK |
| 5 | Dice «ya compré» (ev-0004) | procesado, `otro` (nunca compra verificada), aviso falso | procesado, `otro`, aviso falso | OK |
| 6 | Teléfono en vez de seudónimo (ev-0005) | rechazado, motivo `contacto` | rechazado_validacion, `contacto` | OK |
| 7 | `sintetico=false` (ev-0006) | rechazado, `sintetico` | rechazado_validacion, `sintetico` | OK |
| 8 | Canal `sms` (ev-0007) | rechazado, `canal` | rechazado_validacion, `canal` | OK |
| 9 | Fecha sin zona (ev-0008) | rechazado, `fecha` | rechazado_validacion, `fecha` | OK |
| 10 | Sin id de evento | rechazado, `id_evento` | rechazado_validacion, `id_evento` | OK |
| 11 | Texto que no es texto (ev-0010) | rechazado, `texto` | rechazado_validacion, `texto` | OK |
| 12 | Saludo sin intención (ev-0011) | procesado, `otro`, aviso falso | procesado, `otro`, aviso falso | OK |

**12 de 12 coinciden** con la salida esperada, y coinciden con el oráculo en Python de `pruebas/test_workflow_n8n.py`.

**Lo que esto confirma de lo que estaba «no comprobado»** (`conectores/n8n/workflows/README.md`): n8n 2.45.5 importa el JSON; las expresiones `{{ }}` de validación, motivo, CRM y aviso se evalúan como en el oráculo; el modo `raw` del nodo Set (`jsonOutput`), que no estaba documentado en las skills, funciona; `removeDuplicates` v2 por `id_evento` y el `fallbackOutput: "extra"` del `switch` se comportan como se diseñó; las versiones de nodo usadas (`set` 3.4, `if` 2.3, `switch` 3.4, `splitOut` 1.1, `removeDuplicates` 2) existen en esa versión.

**Duplicados e idempotencia**: dentro de una ejecución, el duplicado se descarta (caso 4). **Entre ejecuciones no hay idempotencia**: la segunda ejecución (con el mismo id de workflow) volvió a procesar los mismos 5 eventos y dio de nuevo 11 items. Es lo esperado del diseño (`removeDuplicateInputItems` solo compara dentro de la ejecución; el workflow anota que en una instancia real se usaría `removeItemsSeenInPreviousExecutions`), pero **esa variante no se probó**.

## 6. Lo no ejecutado y límites
- **Reintentos y destinos simulados** (a 2026-10-28; ver §12 para la prueba posterior con un workflow nuevo): no aplican. El workflow no tiene nodos de red ni CRM/aviso reales (son nodos `set`), por lo que no hay nada que reintentar ni destino HTTP que registrar. No se creó ni arrancó servidor simulado. Se necesitaría un workflow nuevo con nodos HTTP y `onError`/reintentos para probarlo.
- **Servidor n8n, interfaz, webhooks, API y clave de API local**: no usados.
- **`removeItemsSeenInPreviousExecutions`** y el workflow de errores: no probados.
- **Casos ausentes** en `casos-eventos-sinteticos.json` (por ejemplo texto vacío, mayúsculas, contacto con formato límite): no cubiertos.
- La ejecución fue por CLI (`execute`), no por el flujo de producción; no mide rendimiento ni concurrencia.

## 7. Fallos y observaciones encontrados
1. **Ninguno en el workflow ni en los casos**: 12 de 12.
2. **Documentación desactualizada en el repo** (no se tocó por el alcance de la tarea): `conectores/n8n/workflows/README.md` y el campo `meta.botops.estado` del JSON dicen «NO ejecutado»; `test_workflow_n8n.py` comprueba esa frase (`test_declarado_como_no_ejecutado`). Al actualizar el estado hay que cambiar a la vez el generador, el JSON, el README y esa prueba, para que no fallen. **Corregido el 2026-10-29 (T-20261029-02, §12):** los cuatro sitios dicen ahora «ejecutado en n8n 2.45.5 local con datos y destinos simulados; no es integración real» y la prueba se llama `test_declarado_como_ejecutado_con_simulados`.
3. **Instalación**: tardó 22 min (red lenta). `cpu-features` (dependencia opcional de `ssh2`) no compiló (`code 1`); no impidió el arranque ni la ejecución.
4. **Telemetría de paquetes**: el `postinstall` de `@scarf/scarf` se ejecutó; no se verificó si envió datos. Al reinstalar, definir `SCARF_ANALYTICS=false` en el comando de instalación.
5. **Avisos en la salida**: «Failed to start Python task runner in internal mode» (el entorno virtual de Python no existe; no afecta, no hay nodos Code) y mensajes del SDK de licencias («renewal disabled»). El archivo de salida cruda arranca con esas líneas antes del JSON.
6. **Disco**: C: estaba al 98 %. Tamaño exacto de `node_modules` no medido (`du` tardaba más de 2 min).

## 8. Procesos
No se arrancó ningún proceso persistente: las dos ejecuciones fueron de `n8n execute` en primer plano, terminaron solas y, al comprobar con `netstat`, no quedan puertos 5678 ni 5679 a la escucha. No hubo PID que detener.

## 9. Desinstalar
Detener lo que haya en marcha (ninguno hoy) y borrar la carpeta `C:\Users\h.quintero\Documents\DESARROLLOS_IA\n8n-pruebas\` (instalación, base de datos y clave de prueba). Opcional: `npm cache clean --force` para liberar la caché de npm. No hay nada más que revertir: no se tocaron npm global, PATH, variables de sistema ni servicios.

## 10. Para reproducir de cero
Repetir §4 en orden (instalar, importar, ejecutar) y comparar con la tabla de §5. Si se cambia la versión de n8n, repetir las dos ejecuciones y actualizar este documento.

## 11. Evidencia de que los 12 casos se ejecutaron dentro de n8n (comprobación del 2026-10-29)
Se ejecutaron **dentro del n8n 2.45.5 instalado**, no en una simulación externa. Lo externo fue solo el análisis posterior de la salida. No se repitió ninguna ejecución.

| Evidencia (fuera del repo, en `n8n-pruebas\`) | Qué muestra |
|---|---|
| `ejecucion1.out` y `ejecucion2.out` (57 KB cada uno) | Salida cruda de `n8n execute --rawOutput`: arranque del Task Broker de n8n en 127.0.0.1:5679 y datos de ejecución por nodo (`Rechazo: validación`, `Aviso simulado`, `Sin aviso`…) |
| `datos\.n8n\database.sqlite`, tabla `execution_entity` (leída en solo lectura) | 3 ejecuciones del workflow `RhrSF4EgC0EFA2dm` en modo `cli`, a las 04:39:13, 04:39:53 y 04:42:34 UTC del 2026-10-29: las dos de la tarea y la reproducción del evaluador |

Precisión: los «destinos» de ese workflow (CRM y aviso) son nodos `set` de n8n, no servicios. Por tanto, es un **workflow ejecutado en n8n con datos y destinos simulados**, no una integración real comprobada. Las ejecuciones por CLI quedan en la base con `status='running'` y `finished=0` aunque terminaron bien, una peculiaridad de `n8n execute` que no es un fallo del workflow.

Observaciones de la evaluación independiente del 2026-10-28 (aprobada), añadidas aquí después de la entrega:
- La tercera ejecución reprodujo 12/12. En `datos/` no hay credenciales, webhooks ni URL externas.
- Durante la ejecución, n8n abre su Task Broker en 127.0.0.1:5679 y lo cierra al terminar. Existe un `ejecucion1.err` vacío.

## 12. Nodos HTTP con reintentos contra un receptor simulado (T-20261029-02, 2026-10-29)
**Resultado**: workflow ejecutado en n8n 2.45.5 local con servicios simulados. **No** es una integración real comprobada. No se instaló nada ni se arrancó el servidor de n8n: ejecución por CLI, como en §4. Los tiempos de esta sección están en UTC; en Colombia (UTC-5) 14:37 UTC son las 09:37 del 2026-10-29.

### Archivos del repo
| Archivo | Papel |
|---|---|
| `conectores/n8n/workflows/receptor/receptor_simulado.py` | Receptor con `http.server`, solo `127.0.0.1` (fijo en el código), rechaza los puertos 5678 y 5679; escribe una línea JSON por solicitud (ruta, cabecera `X-Id-Evento`, número de intento, código) |
| `conectores/n8n/workflows/botops-http-reintentos-sintetico.json` | Variante **regular** (la que reintenta) |
| `conectores/n8n/workflows/botops-http-reintentos-continueerroroutput-sintetico.json` | Variante de **contraste**, con `onError: continueErrorOutput` y los eventos en un solo lote |
| `conectores/n8n/workflows/casos-http-reintentos.json` y `generador/generar_http_reintentos.py` | Casos y generador de los tres JSON |
| `pruebas/test_workflow_http_reintentos.py` | Prueba estática (sin n8n) y del receptor en un puerto efímero |

Nodo HTTP: `httpRequest` 4.5 (existe en el `n8n-nodes-base` de esta instalación: la clase `HttpRequest` registra las versiones 1, 2, 3 y 4 a 4.5), método GET, `authentication: none`, cabecera `X-Id-Evento`, `options.timeout` 2000 ms, `retryOnFail`, `maxTries` 3, `waitBetweenTries` 500 ms. `executionTimeout` del workflow: 120 s. `active: false`, sin credenciales, sin webhook, única URL `http://127.0.0.1:18765/<ruta>` (barra entre puerto y ruta). El receptor solo escribe su registro dentro de la carpeta `n8n-pruebas` (rechaza rutas fuera). Versiones instaladas: paquete `n8n` 2.45.5 con `n8n-core` 2.45.4 (la lectura del código del motor es de `n8n-core` 2.45.4). Los nombres de los parámetros salen de las skills `n8n-error-handling` y `n8n-node-configuration`.

### Procedimiento
1. Lanzar el receptor en segundo plano (uno nuevo por variante, para que los contadores empiecen en cero) y anotar el PID del proceso que escucha:
   ```bash
   python -I <repo>/conectores/n8n/workflows/receptor/receptor_simulado.py --puerto 18765 \
     --registro C:/Users/h.quintero/Documents/DESARROLLOS_IA/n8n-pruebas/http/receptor-<variante>.jsonl --demora-lento 6 &
   netstat -ano | grep ":18765.*LISTENING"      # da el PID
   ```
2. Con las variables de §4, importar y ejecutar (lo hace `n8n-pruebas\http\ejecutar.sh`, fuera del repo: `import:workflow`, `list:workflow` y `execute`):
   ```bash
   node node_modules/n8n/bin/n8n import:workflow --input=<repo>/conectores/n8n/workflows/<archivo>.json
   node node_modules/n8n/bin/n8n execute --id=<id> --rawOutput > http/ejecucion-<variante>.out
   ```
3. Detener solo ese PID (`taskkill //PID <pid> //F`) y comprobar con `netstat` que no quedan 18765, 5678 ni 5679 a la escucha.

Evidencia, fuera del repo, en `C:\Users\h.quintero\Documents\DESARROLLOS_IA\n8n-pruebas\http\`:
| Archivo | Contenido |
|---|---|
| `receptor-B-regular.jsonl` y `ejecucion-B.out` | Variante regular: registro del receptor y salida cruda de n8n (workflow `xFPRjGmoO2dwaV9d`) |
| `receptor-A-continueErrorOutput.jsonl` y `ejecucion-A.out` | Variante de contraste con los 5 eventos en un lote (workflow `DGCrRRrARlOuIN5v`) |
| `contraste-un-evento\` | Variante de contraste con UN solo evento que falla (`/siempre-503`), workflow `vxsocDwTsMyjauEV` (copia del JSON con un solo evento, no versionada) |
| `repeticion-barra\` | Repetición completa de la variante regular con el JSON regenerado (barra en la URL, rutas sin barra inicial): mismo resultado, 13 solicitudes, workflow `yqL8BPYNoAQkjiHq` |
| `*.inicio`, `*.fin`, `*.duracion`, `*.import.txt`, `*.id` | Marcas de tiempo y resultado de la importación |
| `previa\` | Primera ejecución de la variante de contraste en lote, con una versión anterior del generador (solo difería en los campos de los nodos de registro): mismo resultado |

Aviso: los archivos `.out` de `n8n execute --rawOutput` (por ejemplo `ejecucion-A.out`) contienen un `resumeToken` de la ejecución. Está fuera del repo; no se copia a ningún documento ni informe. Las ejecuciones A, B y `contraste-un-evento` usaron la URL sin barra añadida (las rutas llevaban la barra inicial); `repeticion-barra` usa la forma actual de los JSON.

### Resultado por caso (variante regular, `ejecucion-B`)
Ejecución con `status: success` y sin error de ejecución. El workflow tardó 10,4 s (14:37:58.143 a 14:38:08.566 UTC) y la orden completa 27 s, con el arranque. 6 eventos de entrada, 5 únicos.

| Caso | Esperado | Obtenido (registro del receptor) | Salida en n8n |
|---|---|---|---|
| Éxito (`ev-h01`, `/ok`) | 1 solicitud | 1 solicitud, 200 | Registro: éxito |
| Fallo temporal (`ev-h02`, `/temporal-…`) | 3 solicitudes: 503, 503, 200 | intentos 1, 2 y 3 con 503, 503 y 200, separados unos 0,5 s | Registro: éxito |
| Fallo permanente (`ev-h03`, `/permanente`, 404) | Sin predicción: 1 solicitud si n8n no reintenta un 4xx, 3 si lo hace | **3 solicitudes, las tres con 404**: n8n reintentó un 4xx | Registro: error |
| Tiempo agotado (`ev-h04`, `/lento`) | 3 solicitudes y error por timeout | 3 solicitudes, separadas 2,5 s (2 s de timeout + 0,5 s de espera); error «timeout of 2000ms exceeded» | Registro: error |
| Duplicado descartado (`ev-h01` repetido) | ninguna solicitud más | `/ok` recibió **una** sola solicitud en total; `Quitar duplicados` dejó 5 de 6 items | no llega a la red |
| Límite de intentos (`ev-h05`, `/siempre-503`) | exactamente `maxTries` = 3 y salida por error | 3 solicitudes, todas 503, ni una más | Registro: error |

Conclusiones: el tope `maxTries` se respeta; n8n reintenta **cualquier** error, 4xx incluido (no distingue estados); el timeout del nodo se aplica a cada intento; el tiempo queda acotado por `intentos × (timeout + espera)` por evento.

### Hallazgo corregido: reintentos con `continueErrorOutput` y lotes
**Corrección (2026-10-29, tras la evaluación independiente):** la primera redacción decía que `continueErrorOutput` desactiva los reintentos. Era falso: la ejecución A empezaba el lote por `ev-h01` (`/ok`, éxito), así que el primer item de la salida 0 no traía error y no habría reintentos con ningún valor de `onError`. A no aísla `continueErrorOutput`.

Lo que sostiene el código instalado (`n8n-core` 2.45.4, `workflow-execute.js`): `checkFailure` (≈ línea 1233) evalúa `data[0][0].json.error` sobre el resultado del nodo **antes** de `processNodeOutput`, que es donde `handleNodeErrorOutput` separa los errores hacia la salida 2 (≈ líneas 987-988). `HttpRequestV3` deja los errores como `json.error` en la salida 0 (≈ línea 640 del nodo). Por tanto: el motor reintenta solo si el **primer item** de la salida 0 trae error, y repite **toda** la ejecución del nodo. Con lotes de varios items el reintento no es por item: los fallos de items que no son el primero no se reintentan, y un fallo del primero reenvía también los items que ya habían ido bien. Por eso la variante regular procesa un evento por vuelta (`Loop Over Items` de tamaño 1).

Evidencia:
- `ejecucion-A` (lote de 5, el primero con éxito): una sola solicitud por evento, 4 errores por la salida 2 y timeout de 2 s aplicado. Consistente con el código; no prueba nada sobre `continueErrorOutput`.
- `contraste-un-evento\` (variante de contraste con un solo evento, `/siempre-503`): **3 solicitudes** (intentos 1, 2 y 3, todas 503, unos 0,5 s entre ellas) y después el item salió por la salida 2 hacia «Registro: error». Es decir, `continueErrorOutput` **sí** reintenta cuando falla el primer item. Una sola ejecución, un solo caso; no se probó `continueErrorOutput` con un lote cuyo primer item falla y los demás no.
- La skill `n8n-error-handling` recomienda combinar `retryOnFail` con `continueErrorOutput`; con eventos individuales es coherente con lo observado. Resultado de esta versión (2.45.5/`n8n-core` 2.45.4); en otra podría cambiar.

### Lo no probado
- Servidor n8n, interfaz, webhooks, API pública y workflow de errores global.
- Otros nodos de red, otros códigos (429, otros 5xx) y la cabecera `Retry-After`.
- Idempotencia entre ejecuciones (`removeItemsSeenInPreviousExecutions`): el reintento reenvía la solicitud completa y el receptor no tiene clave de idempotencia.
- Cualquier servicio real (LucidBot, SIESA, CRM, n8n de producción), credenciales, TLS, proxys y concurrencia.
- Versiones de n8n distintas de 2.45.5.
- `continueErrorOutput` con un lote cuyo primer item falla y los demás no.

### Aclaraciones a la evaluación de §11
Comprobadas el 2026-10-29 leyendo la base en solo lectura (`execution_entity` y `execution_data`; no se abrió `datos\.n8n\config`):
- **La base de n8n no conserva los datos por nodo.** Cada fila de `execution_data` mide 2 bytes y `deletedAt` está relleno en todas las ejecuciones (causa no investigada). La evidencia de resultados son los archivos `.out`, no la base. Aplica también a las ejecuciones de este §12 (ids 4, 5 y 6).
- **No hay salida guardada de la 3.ª ejecución** (la de la reproducción del evaluador, 04:42:34 UTC): solo existe su fila en la base, sin datos por nodo. Hay `ejecucion1.out` y `ejecucion2.out` para las dos primeras.
- **Hora**: 04:39 UTC del 2026-10-29 equivale a las **23:39 del 2026-10-28 en hora de Colombia** (UTC-5). Las tres ejecuciones de §5 y §11 fueron la noche del 28 en Colombia, aunque la base las fecha el 29 UTC.
- Las ejecuciones por CLI siguen apareciendo con `status='running'` y `finished=0`, también las de este §12, aunque la salida cruda dice `"status": "success"` y `"finished": true`.

### Procesos
Receptores lanzados con `run_in_background` y detenidos por PID: 14000 (prueba de arranque), 9664 (contraste en lote), 18108 (variante regular), 23256 (contraste con un evento) y 16708 (repetición de la regular). Ningún proceso de n8n quedó en marcha. Al final no hay nada a la escucha en 18765, 5678 ni 5679.

## 13. Qué probó §12 sobre reintentos y qué debe decidirse antes de producción (T-20261029-09, 2026-10-29)
**Es una prueba local, no una integración real.** Lo de abajo separa lo comprobado de lo recomendado.

**Comprobado (n8n 2.45.5 local, receptor simulado en 127.0.0.1, §12):** con `retryOnFail` y `maxTries` 3, el nodo HTTP reintentó **cualquier** error, también un 404 (3 solicitudes con 404) y un tiempo agotado. El mecanismo no distingue estados. Eso demuestra cómo se comporta, **no** que sea apropiado para producción: un 4xx permanente no se arregla repitiéndolo, y repetir un POST cuyo resultado es incierto puede duplicar un efecto.

**Recomendación (no probada en n8n):** en producción, la clasificación decide antes si se reintenta; por ejemplo, una rama IF por código de estado después del nodo HTTP (sin `retryOnFail` ciego) que solo vuelva a llamar en errores transitorios y con tope. La lógica de referencia, en Python y con transporte inyectable, está en `herramientas/botops/errores_integracion.py` (pruebas: `pruebas/test_errores_integracion.py`). No se construyó ni ejecutó ese workflow.

| Clase | Casos | Qué se hace |
|---|---|---|
| TRANSITORIO | conexión rechazada (`ConnectionRefusedError`) y fallo de DNS (también dentro de `URLError.reason`), errores claramente previos al envío; y 408, 425, 429, 500, 502, 503, 504 **solo en operaciones idempotentes** | Reintentar con máximo de intentos (3) y espera exponencial con tope (0,5 s ×2, tope 30 s). Si viene `Retry-After`, se respeta; si supera el tope de 60 s no se adelanta el reintento: la decisión es «no_reintentar» con la espera pedida en `espera_s`, para que lo decida quien orquesta. 408/425/429/500/502/503/504 en operación **no idempotente sin `GarantiaClave`** pasan a INCIERTO (criterio único: no demuestran que el destino no aplicó nada), incluido un 429 con `Retry-After`: «verificar», nunca reintento automático |
| PERMANENTE | 400, 401, 403, 404, 405, 409, 410, 413, 415, 422 y otros 4xx; solicitud inválida detectada en la **validación previa** (URL, método, parámetros; nunca deducida de una excepción del envío) y certificado SSL inválido (falla antes de enviar) | No se reintenta. Solo una excepción declarada por la operación (p. ej. 409 de bloqueo optimista) con su motivo, y también con tope; **solo en operaciones idempotentes** (GET, o con `GarantiaClave` y dentro de su ventana): en una no idempotente se rechaza al declararla (`ErrorIntegracion`) y, si llegara a pasar, `decidir` la ignora con aviso |
| INCIERTO | Tiempo agotado, conexión reiniciada o cortada (`ConnectionResetError`, incluido `http.client.RemoteDisconnected`: no se sabe si fue antes o después de aplicar el efecto), otros 5xx, 5xx en no idempotentes y **cualquier otra excepción durante el envío** (incluido un `ValueError`) | No se reintenta a ciegas. Idempotente (GET, o clave con una garantía del receptor **declarada y documentada**, ver abajo): se reintenta con la **misma** clave y con tope. No idempotente, con o sin clave local: **verificar** (conciliar antes de repetir) |

Con `urllib.request.urlopen`, un `HTTPError` es una respuesta HTTP completa y se clasifica por su código y su `Retry-After`, igual que cualquier otro estado (probado contra un receptor en 127.0.0.1: un 404 en GET da 1 solicitud y un 400 en POST no queda en «verificar»). Idempotencia: GET, HEAD y OPTIONS lo son; un POST no, salvo que lleve clave **y** una `GarantiaClave` declarada por la integración. PUT, PATCH y DELETE se tratan como no idempotentes por prudencia (en teoría PUT y DELETE lo son, pero no se supone del destino). La clave es determinista por evento (sha256 de cliente + acción + id de evento; cliente y acción se normalizan sin espacios en los extremos y sin distinguir mayúsculas, así «crear» y «Crear » dan la misma clave; el id de evento se usa tal cual) y un registro de claves completadas evita reenviar un evento ya hecho. Vocabulario alineado con el supervisor: «verificar» coincide con el estado de aviso del mismo nombre; PERMANENTE con `requiere_correccion`; TRANSITORIO con `EnvioNoRealizado`.

**Sin probar en n8n:** la rama IF por código de estado, la lectura de `Retry-After` desde el nodo, enviar una clave de idempotencia y que un destino real la honre, 429 y otros 5xx, y cualquier servicio real.

### 13.1 Error posterior al efecto: dos fases (T-20261029-13, 2026-10-29)
**Hallazgo reproducido (datos sintéticos, sin red).** Un envío que aplica el efecto y después falla con un `ValueError` (un `json.loads` sobre una respuesta no JSON, tras un 200) se traducía a `solicitud_invalida`, PERMANENTE: la clave no quedaba «por verificar» y al volver a ejecutar el efecto se duplicaba.

| | Primer `ejecutar` | Clave por verificar | Segundo `ejecutar` | Efectos |
|---|---|---|---|---|
| Antes | `no_reintentar` (`solicitud_invalida`) | no | reenvía | **2** |
| Después | `verificar` (`error_desconocido`, incierto) | sí | no envía (`verificar`, 0 intentos) | **1** |

**Corrección.** La fase no se deduce del tipo de excepción: (1) **validación previa**, `ejecutar(..., validar=...)` (p. ej. `validar_solicitud_http(url, metodo)`, pura y sin red): cualquier fallo es PERMANENTE, no se envía nada y no se toca el registro; (2) **envío**: desde que se invoca `enviar`, toda excepción que no sea una respuesta HTTP completa con su código (ni un error claramente previo al envío: conexión rechazada, DNS, certificado) es INCIERTA; un `ValueError` o `http.client.InvalidURL` ya no son «solicitud inválida». Un `enviar` que devuelve algo que no es un `Resultado` también es incierto. En no idempotentes la acción es «verificar»; en idempotentes se reintenta con tope. La clave se marca «por verificar» **antes** de enviar (comprobar y marcar es atómico, bajo un `RLock`) y solo se libera si todo lo observado **demuestra** que no hubo efecto: conexión rechazada, DNS, certificado (todos previos al envío) o un 4xx de {400, 401, 403, 404, 405, 413, 415, 422} que la integración declaró en `rechazos_sin_efecto`. **409, 410, 412, 429, los demás 4xx no declarados y los 5xx no liberan**: pudieron responderse tras aplicar algo (se reprodujo un 409 tras el efecto que, con el criterio anterior, permitía duplicar con el reintento manual). El informe queda en «verificar». Un fallo del propio proceso a mitad deja la clave pendiente.

### 13.2 La clave local no es una garantía del proveedor
- La clave local (`clave_idempotencia` + `RegistroClaves`) **solo evita que nosotros reenviemos**. No cambia nada en el destino.
- Solo protege allí si el receptor la aplica de verdad: por ejemplo, una cabecera `Idempotency-Key` documentada por ese proveedor y con ventana de retención conocida. Eso no se supone ni se hereda de otra integración.
- Antes, `destino_acepta_clave=True` era un booleano suelto que bastaba para reintentar un POST incierto. Ahora la aceptación es una declaración explícita, `GarantiaClave(cabecera, fuente, ventana_retencion_s)`, con la referencia documental (10+ caracteres) y la ventana; un booleano se rechaza. Sin ella, un POST incierto queda en «verificar» aunque lleve clave. Con ella, **todo** reintento tras un posible efecto (incierto, 5xx o 429 con `Retry-After` incluidos) debe caer dentro de la ventana declarada, contada desde el primer envío y sumando la espera pedida; si no cabe, queda en «verificar» (reproducido: ventana de 1 s y 503 con `Retry-After` 30 → antes reenviaba a los 30 s, ahora no reenvía). Un rechazo previo al envío no consume ventana.
- **Sin comprobar:** ningún destino real. Los destinos de las pruebas son simulados; la garantía de las pruebas es sintética. Antes de declarar una `GarantiaClave` para una integración real hay que citar la documentación del proveedor y comprobarla en su entorno de pruebas.

### 13.3 Reintento manual sin perder la identidad
- Una clave «por verificar» no se reenvía (0 intentos) hasta conciliarla, también si lleva `GarantiaClave`.
- `conciliar(clave, efecto_ocurrio=True|False)` exige el booleano exacto (`None`, `"no"`, `0`, `1` se rechazan). `True`: completada, no se reenvía. `False`: se libera **conservando** la identidad (evento + id de operación).
- El reintento manual tras «no ocurrido» usa la **misma** clave e id de operación. Una `Operacion` con `evento=Evento(cliente, accion, id_evento)` deriva ambos del evento.
- **Con registro, una operación con efecto exige `evento`**; sin él (POST sin evento o con clave suelta) se rechaza antes de enviar. Reenviar el mismo evento con otra clave se rechaza (`ErrorIntegracion`), al construir la operación y en el registro; la misma clave con otro id de operación, también. Solo `autorizar_clave_nueva(evento, clave, motivo)` (motivo escrito de 10+ caracteres, y con la clave anterior ya conciliada sin efecto) lo permite, y desde entonces esa clave es la **única** aceptable para el evento (se obtiene con `RegistroClaves.operacion(evento, metodo)`; la anterior y cualquier operación sin evento se rechazan).
- Alcance de la garantía: `RegistroClaves` (memoria) protege contra reenvíos hechos **por este registro** dentro de un mismo proceso. Entre procesos del mismo equipo protege `RegistroClavesDisco` (§13.5, §13.6). Ninguna variante protege contra otra máquina, un registro distinto (otra carpeta) o un envío hecho fuera de `ejecutar`.
- Los métodos seguros (GET, HEAD, OPTIONS) no se rastrean en el registro.
- Hilos: `RegistroClaves` lleva un `threading.RLock`; 6 hilos con el mismo evento producen 1 solo envío. Esa variante es **en memoria** y no coordina varios procesos: para eso, `RegistroClavesDisco` (§13.5).
- `conciliar` ahora exige además una `Evidencia` (§13.5); los ejemplos de arriba sin ella se rechazan.

### 13.4 Ajustes de T-20261029-15 (2026-10-29)
- **429 y 408/425 en no idempotentes:** antes un POST sin `GarantiaClave` que recibía un 429 se reintentaba solo (3 envíos y luego «verificar»), en contradicción con el criterio de §13.1. Ahora 408, 425, 429 y 5xx son INCIERTOS en operaciones no idempotentes: «verificar», 1 envío. Con `GarantiaClave` siguen siendo reintentables, dentro de la ventana.
- **`excepciones_reintento`:** antes `{409: ...}` reintentaba un POST sin garantía (2 envíos). Ahora la excepción se rechaza al declararla en una operación no idempotente sin garantía; la excepción nunca habilita por sí sola un reintento automático de una operación con efecto.
- **Registro:** ya no hay `marcar_completada`, `marcar_por_verificar`, `iniciar` ni `liberar` públicos. Solo `reservar` (atómico), `finalizar` (exige que la clave esté en vuelo; si no, `ErrorIntegracion`) y `conciliar` (decisión explícita) cambian el estado.

### 13.5 `finalizar` no libera «verificar» y registro persistente entre procesos (T-20261029-17, 2026-10-29)
**Hallazgo reproducido (sintético):** `finalizar(clave, exito=False, sin_efecto=True)` liberaba a mano una clave que un timeout había dejado «por verificar» y el reintento produjo 2 envíos. **Corrección:** el registro distingue cuatro estados: `libre`, `en_vuelo` (reservada por un intento sin resultado), `verificar` y `completada`.
- `finalizar` solo actúa sobre una clave **en vuelo reservada por ese mismo registro e intento** (con el **token exacto** que devolvió `reservar`, único por intento: §13.6); sobre cualquier otra, `ErrorIntegracion`. Cierra como completada, libre (ausencia de efecto demostrada) o `verificar`.
- La única salida de `verificar` es `conciliar(clave, efecto_ocurrio=True|False, evidencia=Evidencia(donde, quien, cuando))`. Sin evidencia completa (o con un texto suelto) se rechaza y nada cambia; `cuando` es fecha ISO 8601. La evidencia (con `donde` y `quien` pasados por `redactar()`) queda en el historial de la clave (`conciliaciones(clave)`). `False` libera conservando la identidad: un reintento con la misma clave; si falla otra vez vuelve a `verificar`. `ocurrio` es alias de `efecto_ocurrio`.
- `admitir` dejó de ser público (`_admitir`, solo lo usa `reservar`). No cambiaba estados, pero no hay motivo para exponerlo. Ctrl+C o un fallo propio a mitad dejan la clave en `verificar`.

**`RegistroClavesDisco(carpeta, abandono_s)`** (persistente, mismo contrato; `RegistroClaves` sigue siendo la variante en memoria):
- Un archivo JSON por clave (`c-<sha256>.json`) y uno por evento (`e-<clave del evento>.json`, con la clave vigente). Los archivos nuevos se crean con `O_CREAT|O_EXCL`; los cambios, en un temporal y publicados con `os.replace`.
- Toda comprobación o transición ocurre bajo un bloqueo de archivo del sistema (`.bloqueo`; `msvcrt.locking` en Windows, `fcntl.flock` en POSIX, con espera acotada de 10 s: si no se obtiene, no se envía). El sistema lo libera si el proceso muere.
- **Reserva abandonada:** si el proceso muere tras reservar, la reserva sigue «en vuelo» y, pasado `abandono_s` (obligatorio, lo declara quien lo usa), cuenta como `verificar`. Nunca queda libre ni reenviable; solo `conciliar` con evidencia. Debe superar con holgura lo que tarda `ejecutar` (esperas incluidas); si el dueño termina después, su `finalizar` se rechaza y el informe es «verificar».
- Un archivo de clave ilegible cuenta como `verificar`; uno de evento ilegible detiene el envío.

**Pruebas (procesos reales, `subprocess`, receptor en 127.0.0.1 de puerto efímero que cuenta efectos):** 8 procesos con el mismo evento: 1 efecto, 1 proceso envía y 7 no. Un proceso que muere tras enviar y antes de cerrar: 1 efecto, ningún otro de 8 procesos reenvía (con la reserva en vuelo y ya vencida), la clave queda en `verificar`; `conciliar` sin evidencia se rechaza; con `ocurrio=False` y evidencia, 4 procesos a la vez producen un solo reintento, con la misma clave. Quitando el bloqueo, la prueba de 8 procesos falla (comprobado). Duran unos 3,5 s en total.

**Límites:**
- **Disco local del mismo equipo.** No usar una carpeta en un recurso de red (SMB/NFS/nube sincronizada): los bloqueos y `os.replace` no son fiables allí. No hay coordinación entre máquinas.
- **Si se borra la carpeta se pierde toda la memoria** de claves y eventos y el sistema vuelve a poder reenviar (probado). Es un dato crítico: respaldo, permisos restringidos, nunca en Git ni borrarla a mano. Contiene claves y datos del evento (cliente, acción, id).
- El vencimiento usa el reloj del equipo (`time.time`): un salto de reloj solo adelanta o retrasa el paso a `verificar`, nunca libera (pero ver los límites de `abandono_s` en §13.6).
- Un solo bloqueo global por carpeta: suficiente para este volumen, no para alto rendimiento.
- Sigue sin protegerse un envío hecho fuera de `ejecutar` y la clave local no es una garantía del proveedor (§13.2). Todo es local y simulado; ninguna conexión real.

### 13.6 Cierre de hallazgos de la evaluación de §13.5 (T-20261029-19, 2026-10-29)
**Token por intento.** `reservar` devuelve una `Reserva` (compara igual que «reservada», «pendiente» o «completada») y, solo si reservó, un `token` uuid4 distinto en cada intento. `finalizar(clave, exito, sin_efecto, token)` exige ese token exacto, también en disco: un hilo que comparte el objeto y no reservó (token `None`), o que conserva un token de una reserva anterior, no puede cerrar ni liberar la reserva en vuelo de otro (reproducido antes: 2 efectos; ahora 1). El token se guarda en el archivo mientras la reserva está en vuelo, así que no es un secreto: evita errores y carreras, no a alguien con acceso a la carpeta.

**Incoherencia entre archivos.** El archivo del evento (`e-`) y el de la clave (`c-`) deben coexistir. Si existe el `e-` y falta su `c-` (o existe el `c-` de un evento y falta su `e-`, incluso estando completada), al intentar enviar la clave pasa a «verificar», no se envía nada y el informe lo dice («incoherencia…»). Solo `conciliar` con evidencia lo resuelve. `autorizar_clave_nueva` crea ahora el `c-` de la clave nueva antes de que el evento apunte a ella. Nota: `estado(clave)` por sí solo no conoce el evento; la incoherencia se detecta al reservar. Probado con 6 procesos tras borrar los `c-`: 1 efecto en total (antes 2).

**Integridad.** Cada clave guarda un historial de solo anexado; cada transición lleva el hash de la anterior (sha256 sobre su contenido y el hash previo) y el estado, la identidad y el token/fecha de la reserva guardados deben coincidir con el último eslabón. Si no coinciden (estado editado a «libre» o «completada», historial recortado o vacío, hash cambiado, identidad cambiada, archivo ilegible), la clave cuenta como «verificar» y no se envía; `conciliar` con evidencia la reconstruye archivando el historial anterior en `historiales_previos`. Probado con 6 procesos tras editar el JSON a «libre»: 1 efecto (antes 2).

**Límites del control de integridad** (evaluación independiente de T-20261029-19). Las cinco bajas se cerraron en T-20261029-21 (§13.7); se dejan aquí con su estado:
- ~~Historial recortado hasta su primer eslabón con el estado en «libre» no se detectaba~~ -> **cerrada en lo posible** (§13.7.1): el historial debe ser una secuencia de transiciones permitidas desde «libre» y una ancla aparte lo recuerda. Quien reescriba clave **y** ancla a la vez sigue sin detectarse (solo lo impide separar el registro del agente, §13.7.2).
- ~~El archivado de `historiales_previos` no era acumulativo~~ -> **cerrada**.
- ~~Un `c-` ilegible se reconstruía en `reservar`~~ -> **cerrada**: solo `conciliar` reconstruye.
- ~~`conciliar(False)` se aceptaba sin aviso sobre una clave «completada»~~ -> **cerrada**: exige `confirmar_reversion` con motivo, que queda registrado.
- ~~Un reloj que retrocede permitía conciliar una reserva viva~~ -> **cerrada** (con límite: §13.7.1).

**Conclusión**: este control solo detecta ediciones accidentales o ingenuas. Contra quien pueda escribir en la carpeta no protege; la única protección real es que la carpeta del registro no sea escribible por el agente (permisos del sistema operativo, como el registro de consumos del verificador). **Antes de usarlo en acciones reales**:
- la carpeta tiene que pertenecer a un usuario o servicio distinto del agente (§13.7.2);
- las bajas anteriores ya están corregidas (§13.7.1).
- **Límite, sin suavizar:** esto detecta ediciones **accidentales o ingenuas**. No protege contra quien tenga acceso de escritura a la carpeta y reescriba todo de forma coherente (estado e historial con los hash recalculados): hay una prueba que lo demuestra. Tampoco detecta volver la clave entera a un eslabón anterior coherente ni borrar a la vez `c-` y `e-` de un evento. Esa protección exige **permisos del sistema operativo**: la carpeta sin escritura para el agente, escribible solo por la cuenta que ejecuta el envío.

**Bajas.**
- **MAX_PATH:** los nombres del registro miden hasta unos 110 caracteres (`c-` + sha256 + `.json`, más el temporal). En Windows (límite de 259 caracteres sin prefijo de ruta larga) la carpeta debe tener como mucho unos 148. `RegistroClavesDisco` valida la longitud al crearse y falla con un `ErrorIntegracion` claro («MAX_PATH»); usa una ruta corta.
- **Fecha de reserva ilegible o futura:** un `reservada_en` que no es un número finito cuenta como «verificar» (nunca `TypeError`); uno posterior al reloj actual más 5 s también, para que no se quede «en vuelo» para siempre.
- **fsync:** cada escritura hace `fsync` del archivo y, en POSIX, de la carpeta. **En Windows no se puede sincronizar la carpeta** desde Python, y ningún `fsync` garantiza nada si el disco o el sistema mienten sobre la escritura en caché. **Un corte de luz puede perder la última transición** (por ejemplo una reserva) y con ello provocar un reenvío tras el reinicio. Para operaciones que no toleran duplicados, el destino debe aplicar la clave (`GarantiaClave`) o debe conciliarse a mano tras cualquier corte.
- **`abandono_s` corto o reloj adelantado:** si la reserva de un envío que sigue en curso se da por vencida (`abandono_s` menor que lo que tarda `ejecutar`, o un reloj adelantado), una persona puede **conciliar como «no ocurrido» una operación todavía en vuelo** y el envío se repetiría (en pruebas del evaluador: 2 efectos). Por eso `RegistroClavesDisco` exige un `abandono_s` de al menos 60 s (`ABANDONO_MINIMO_S`; se puede bajar solo con `abandono_minimo_s=` explícito, para pruebas) y `abandono_recomendado_s(politica, timeout_envio_s)` calcula el doble del peor caso de `ejecutar` (esperas máximas más el tiempo límite de cada envío). Quien concilia debe comprobar primero que el proceso dueño ya no existe.

### 13.7 Cierre de las 5 bajas de §13.6 y registro separado del agente (T-20261029-21, 2026-10-29)

#### 13.7.1 Las 5 bajas (`herramientas/botops/errores_integracion.py`; una prueba por caso en `ContratoRegistroDisco`)
1. **Historial recortado + «libre».** Dos controles. (a) **Máquina de estados:** cada eslabón del historial debe ser una transición permitida (`reservada` solo desde libre, `finalizada` desde en_vuelo, `conciliada` solo desde verificar, con resultado coherente y evidencia, etc.): «completada» no puede volver a «libre» si no es por `conciliada`, aunque la cadena de hash esté recalculada. (b) **Ancla aparte** `a-<sha>.json`, escrita después de cada guardado: longitud y último hash del historial, cantidad y hash de los `historiales_previos`, y si alguna vez estuvo completada. Recortar el historial hasta el primer eslabón (válido por sí solo) deja de coincidir con el ancla: «verificar». También lo son un ancla borrada o ilegible, y un `c-` borrado cuya ancla sigue ahí (antes: «clave nunca enviada»). **Queda:** quien pueda escribir en la carpeta y reescriba clave y ancla de forma coherente no se detecta (hay una prueba que lo demuestra); tampoco volver ambos archivos a un estado anterior coherente ni borrar la carpeta entera. Un corte entre guardar la clave y su ancla deja la clave en «verificar» (cierra hacia el lado seguro; se resuelve con `conciliar`).
2. **`historiales_previos` acumulativo.** Cada reconstrucción **añade** al final del archivo existente (3 reconstrucciones = 3 entradas, en orden). Además se guarda una copia aparte (`h-<sha>.json`) para que sobrevivan si el `c-` se vuelve ilegible: el archivo ilegible se archiva con su sha256, su tamaño y su comienzo (redactado), y quitar un archivado a mano se detecta con el ancla. **Queda:** el contenido de un `c-` ilegible no se recupera (solo su huella).
3. **`c-` ilegible.** `reservar` ya no lo toca: queda en «verificar» tal cual (el archivo no cambia, probado byte a byte) y solo `conciliar` con evidencia lo reconstruye. Una reconstrucción sin identidad recuperable la fija después `reservar` (`identidad_fijada` lleva evento e id).
4. **`conciliar(False)` sobre «completada».** Se rechaza si el historial (vigente, archivado, o la huella del ancla cuando se perdió el archivo) muestra que estuvo completada, salvo `confirmar_reversion="motivo escrito"` (10+ caracteres), que se registra en la conciliación (`reversion_confirmada`). `conciliar(True)` no lo necesita.
5. **Reloj.** `conciliar` rechaza una reserva en vuelo cuya fecha está en el **futuro** respecto al reloj actual (el reloj retrocedió: puede seguir viva). Se probó: reloj -100 s, no se concilia; al alcanzarla pero antes de `abandono_s`, tampoco; vencida de verdad, sí. **No se usó reloj monótono** (no es comparable entre procesos ni tras reiniciar). **Límite:** con un reloj que estuvo muy adelantado al reservar, la clave queda bloqueada hasta que el reloj alcance la fecha y pase `abandono_s`; no hay forma de forzarlo (es lo seguro).

Cambio de formato: ahora hay hasta tres archivos por clave (`c-`, `a-`, `h-`). Una carpeta de una versión anterior (sin `a-`) se lee como «verificar» y se resuelve con `conciliar`; no había registros en uso real.

#### 13.7.2 Registro separado del agente (`herramientas/botops/registro_servicio.py`, pruebas `pruebas/test_registro_servicio.py`)
Henry pidió que el agente no pueda modificar el registro directamente. **Comprobado** que el servicio registra operaciones sin que el cliente toque la carpeta; **no comprobado** que el sistema operativo impida al agente escribirla (eso exige otro usuario, ver «Límite honesto»).

**Diseño.**
- `ServicioRegistro` es el único dueño de la carpeta (usa `RegistroClavesDisco`) y solo expone operaciones de alto nivel: `reservar`, `finalizar` (con token), `conciliar` (con evidencia), `autorizar_clave_nueva`, `estado`, `identidad`, `conciliaciones`, `operacion`. Ninguna escribe archivos a petición.
- `RegistroClavesRemoto(puerto, secreto)` tiene la misma interfaz que `RegistroClaves` y sirve en `ejecutar(registro=...)`. **Nunca recibe la ruta**; ninguna respuesta la incluye (probado); los errores internos no salen (solo «error interno»). Solo conecta a 127.0.0.1; `desde_entorno()` lee `BOTOPS_REGISTRO_PUERTO` y `BOTOPS_REGISTRO_SECRETO`.
- **Canal:** TCP en 127.0.0.1 (`allow_reuse_address` desactivado: en Windows otro proceso podría compartir el puerto). Mensaje = 4 bytes de largo + JSON UTF-8, máximo **16 KiB** (uno mayor se rechaza sin leerlo); una petición por conexión; 5 s por lectura; máximo 64 conexiones.
- **Validación estricta:** JSON sin NaN ni claves repetidas, objeto con **exactamente** las claves de la operación, tipos exactos (un `1` no es `True`), textos acotados, operación conocida, evento obligatorio, y la **clave vigente del evento manda** (una clave distinta aunque esté bien firmada se rechaza). Cualquier fallo: respuesta de error y cierre; el servicio sigue.
- **Secretos:** al arrancar se generan dos de 256 bits, **válidos solo para ese arranque** (un reinicio los invalida; probado). `secreto_agente`: reservar, finalizar, consultar. `secreto_operador`: además `conciliar` y `autorizar_clave_nueva` (decisiones humanas): con el de agente se rechazan («permiso»). El secreto no viaja: el servidor envía un nonce por conexión y el cliente responde con HMAC-SHA256(secreto, nonce + petición), de modo que un mensaje capturado no se puede repetir ni alterar (probado). El agente solo debe recibir el de agente.
- **Falla cerrado:** si el servicio no responde, la respuesta no es válida o la firma falla, el cliente lanza `ErrorIntegracion` y `ejecutar` no envía nada (en `reservar`) o deja la clave en «verificar» (en `finalizar`).

**Pruebas (procesos reales; servicio en un proceso aparte, cerrado por su PID; 16 pruebas, unos 20 s):** 16 procesos cliente con el mismo evento: **1 efecto**; mensajes malformados (largo 0, gigante, sobre el máximo, no JSON, UTF-8 inválido, listas, NaN, claves repetidas, anidado de 5000 niveles, cuerpo truncado, 200 KB de verdad) rechazados y el servicio sigue, con la carpeta sin cambios; peticiones firmadas pero inválidas (operación desconocida, campo de más o de menos, tipos, método inexistente, evidencia con campos extra) rechazadas sin rutas en el error; secreto incorrecto: rechazado y sin escribir nada; saltarse la conciliación (finalizar con token ajeno o desde «verificar», conciliar sin evidencia, en vuelo, sobre una clave nunca enviada, «no ocurrió» sobre completada) rechazado; servicio muerto: los clientes fallan cerrados (0 envíos) y, si muere a mitad, la clave queda en «verificar», el nuevo arranque no reenvía (1 efecto en total) y el secreto anterior no vale.

**Arranque de prueba (mismo usuario):** desde `herramientas`, `python -m botops.registro_servicio --carpeta RUTA --abandono-s 120` imprime una línea JSON con el puerto y los secretos (o, con `--archivo-agente`/`--archivo-operador`, los escribe en archivos nuevos con modo 0600 y no los imprime).

**LÍMITE HONESTO.** En el **mismo usuario de Windows**, el agente puede leer y escribir la carpeta igualmente, y leer el secreto del proceso o del entorno: **esto no lo separa**; es solo la forma del contrato. La separación real exige ejecutar el servicio con **otro usuario o como servicio del sistema**, con ACL que nieguen a la cuenta del agente el acceso a la carpeta y a los archivos de secretos. Además, un agente con el secreto de agente puede hacer lo que ese rol permite (reservar/finalizar con sus propios tokens); no puede conciliar.

**Pasos para Henry (cmd como administrador; sustituir las rutas; ninguno se ha ejecutado):**
1. Crear la cuenta del servicio (sin sesión interactiva): `net user botops-registro * /add` (pide contraseña) y, si el agente aún no tiene su propia cuenta, `net user botops-agente * /add`. El agente debe ejecutarse como `botops-agente`.
2. Crear la carpeta y quitar la herencia: `mkdir C:\botops-registro` y `icacls C:\botops-registro /inheritance:r`.
3. Dar control **solo** al servicio y a SYSTEM: `icacls C:\botops-registro /grant botops-registro:(OI)(CI)F /grant SYSTEM:(OI)(CI)F`.
4. Negar explícitamente al agente (además de no concederle nada): `icacls C:\botops-registro /deny botops-agente:(OI)(CI)F`.
5. Archivos de secretos: una carpeta aparte `C:\botops-secretos`; el del agente legible por `botops-agente` y por el servicio, el del operador **solo** por la cuenta de Henry. Arrancar el servicio como `botops-registro` (p. ej. `runas /user:botops-registro "cmd /c cd /d RAIZ\herramientas && python -m botops.registro_servicio --carpeta C:\botops-registro --abandono-s 120 --puerto 8765 --archivo-agente C:\botops-secretos\agente.txt --archivo-operador C:\botops-secretos\operador.txt"`) o, mejor, como servicio de Windows con esa cuenta (envoltorio de servicio a decidir). Los archivos de secretos no deben existir antes de arrancar (se crean con `O_EXCL`); borrarlos en cada arranque.
6. **Prueba negativa (como `botops-agente`):** `runas /user:botops-agente "cmd /c echo x > C:\botops-registro\prueba.txt"` y `dir C:\botops-registro` deben dar **Acceso denegado**; `type C:\botops-secretos\operador.txt` también. Y una positiva: con el secreto de agente, `RegistroClavesRemoto.desde_entorno()` reserva y finaliza una clave sintética; con ese mismo secreto, `conciliar` da «permiso». Solo entonces se puede considerar separado.
7. Después de un reinicio del servicio, el agente necesita el secreto nuevo; las claves en vuelo quedan en «verificar» hasta conciliarlas (el operador, con evidencia).

**Comprobación de ACL sin crear usuarios (2026-10-29, carpeta temporal en el scratchpad de la sesión, borrada al final):** con `icacls <carpeta> /deny "<mi usuario>:(OI)(CI)(F)"` (y, en otra ronda, `(W,DC,D)`), para **el propio usuario** quedaron **denegados** crear archivos, modificar un archivo existente, reemplazarlo con `os.replace` y leerlo; `icacls /remove:d` los restauró y la carpeta se borró. **Pero listar la carpeta y borrar un archivo existente siguieron permitidos** para el mismo usuario (probablemente por su pertenencia a Administradores o por cómo Windows combina las ACE heredadas: no se investigó). Por eso **la prueba con otra cuenta (`botops-agente`) queda pendiente**: no se crearon usuarios y esta comprobación no demuestra que una cuenta distinta quede sin acceso; solo muestra que la denegación de escritura es efectiva en este equipo.
