# n8n de pruebas local — instalación y ejecución del workflow sintético

**Fecha**: 2026-10-28 · **Tarea**: T-20261028-34 (cliente: común) · **Autorización**: Henry, 2026-10-28, para montar un n8n de pruebas local aislado y ejecutar el workflow sintético y sus 12 casos.
**Estado**: **probado con simulaciones** (workflow ejecutado en un n8n local de pruebas con datos sintéticos). **No** probado: servidor/interfaz de n8n, webhooks, nodos de red, reintentos, credenciales, producción. Nada de esto toca producción.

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
- **Reintentos y destinos simulados**: no aplican. El workflow no tiene nodos de red ni CRM/aviso reales (son nodos `set`), por lo que no hay nada que reintentar ni destino HTTP que registrar. No se creó ni arrancó servidor simulado. Se necesitaría un workflow nuevo con nodos HTTP y `onError`/reintentos para probarlo.
- **Servidor n8n, interfaz, webhooks, API y clave de API local**: no usados.
- **`removeItemsSeenInPreviousExecutions`** y el workflow de errores: no probados.
- **Casos ausentes** en `casos-eventos-sinteticos.json` (por ejemplo texto vacío, mayúsculas, contacto con formato límite): no cubiertos.
- La ejecución fue por CLI (`execute`), no por el flujo de producción; no mide rendimiento ni concurrencia.

## 7. Fallos y observaciones encontrados
1. **Ninguno en el workflow ni en los casos**: 12 de 12.
2. **Documentación desactualizada en el repo** (no se tocó por el alcance de la tarea): `conectores/n8n/workflows/README.md` y el campo `meta.botops.estado` del JSON dicen «NO ejecutado»; `test_workflow_n8n.py` comprueba esa frase (`test_declarado_como_no_ejecutado`). Al actualizar el estado hay que cambiar a la vez el generador, el JSON, el README y esa prueba, para que no fallen.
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
