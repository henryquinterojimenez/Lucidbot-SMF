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
| TRANSITORIO | 408, 425, 429, 500, 502, 503, 504; conexión rechazada (`ConnectionRefusedError`) y fallo de DNS (también dentro de `URLError.reason`), errores claramente previos al envío | Reintentar con máximo de intentos (3) y espera exponencial con tope (0,5 s ×2, tope 30 s). Si viene `Retry-After`, se respeta; si supera el tope de 60 s no se adelanta el reintento: la decisión es «no_reintentar» con la espera pedida en `espera_s`, para que lo decida quien orquesta. 500/502/503/504 en operación **no idempotente** pasan a INCIERTO |
| PERMANENTE | 400, 401, 403, 404, 405, 409, 410, 413, 415, 422 y otros 4xx; URL inválida y certificado SSL inválido (no se pueden enviar tal cual) | No se reintenta. Solo una excepción declarada por la operación (p. ej. 409 de bloqueo optimista) con su motivo, y también con tope |
| INCIERTO | Tiempo agotado, conexión reiniciada o cortada (`ConnectionResetError`, incluido `http.client.RemoteDisconnected`: no se sabe si fue antes o después de aplicar el efecto), otros 5xx, 5xx en no idempotentes | No se reintenta a ciegas. Idempotente (GET, o clave aceptada por el destino): se reintenta con la **misma** clave y con tope. No idempotente sin clave: **verificar** (conciliar antes de repetir) |

Con `urllib.request.urlopen`, un `HTTPError` es una respuesta HTTP completa y se clasifica por su código y su `Retry-After`, igual que cualquier otro estado (probado contra un receptor en 127.0.0.1: un 404 en GET da 1 solicitud y un 400 en POST no queda en «verificar»). Idempotencia: GET, HEAD y OPTIONS lo son; un POST no, salvo que lleve clave y el destino la acepte. PUT, PATCH y DELETE se tratan como no idempotentes por prudencia (en teoría PUT y DELETE lo son, pero no se supone del destino). La clave es determinista por evento (sha256 de cliente + acción + id de evento) y un registro de claves completadas evita reenviar un evento ya hecho. Vocabulario alineado con el supervisor: «verificar» coincide con el estado de aviso del mismo nombre; PERMANENTE con `requiere_correccion`; TRANSITORIO con `EnvioNoRealizado`.

**Sin probar en n8n:** la rama IF por código de estado, la lectura de `Retry-After` desde el nodo, enviar una clave de idempotencia y que un destino real la honre, 429 y otros 5xx, y cualquier servicio real.
