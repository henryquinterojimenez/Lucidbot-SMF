# Workflows n8n de BotOps (diseño)

**Estado**: **ejecutado en n8n 2.45.5 local con datos y destinos simulados; no es integración real.** Los workflows se importaron y ejecutaron por CLI en el n8n de pruebas local (`docs/n8n-pruebas-local.md`, §5, §11 y §12). Los «destinos» son nodos `set` o un receptor simulado en 127.0.0.1: sin credenciales, CRM, LucidBot ni producción. n8n-mcp no está instalado. Datos: solo sintéticos.

Contenido: `botops-eventos-sintetico.json` (validación, duplicados, clasificación; sin red) y los dos workflows HTTP con reintentos, ver al final.

## `botops-eventos-sintetico.json` (T-20261024-59)
Flujo: evento simulado → validación → duplicados → clasificación → CRM simulado → aviso simulado.

| Paso | Nodo (tipo, versión) | Qué hace |
|---|---|---|
| Disparo | Inicio manual (`manualTrigger` 1) | Solo a mano. Sin webhook: no recibe nada de fuera |
| Evento simulado | Eventos simulados (`set` 3.4, modo raw) → Un evento por item (`splitOut` 1.1) | Los 12 eventos de `casos-eventos-sinteticos.json` |
| Validación | ¿Evento válido? (`if` 2.3, 6 condiciones booleanas con `and`) | `id_evento` no vacío; `contacto` con forma de seudónimo (`c-0001`, nunca un teléfono); canal admitido; `sintetico === true`; fecha ISO con zona; `texto` de tipo texto. Falso → **Rechazo: validación**, con el primer motivo incumplido |
| Duplicados | Quitar duplicados (`removeDuplicates` 2, por `id_evento`) | Dentro de la ejecución. En una instancia: `removeItemsSeenInPreviousExecutions` |
| Clasificación | Clasificar (`switch` 3.4, sin distinguir mayúsculas) | `reclamo` → `pedido_solicitado` → `interes` → `otro` (fallback). **Nunca `compra_verificada`**: solo la da un sistema transaccional (`docs/modelo-comercial.md`) |
| CRM simulado | `set` 3.4 | Añade `crm_simulado` con `simulado: true`. No llama a ningún CRM |
| Aviso simulado | ¿Requiere aviso? (`if` 2.3) → Aviso simulado / Sin aviso (`set` 3.4) | Avisa solo de `pedido_solicitado` y `reclamo`. No envía nada |

Ajustes: `active: false`, `saveDataSuccessExecution: none` y `saveManualExecutions: false`, para no guardar ejecuciones si algún día se importa.

## Entradas, salidas esperadas y errores
`casos-eventos-sinteticos.json` tiene 12 casos con su salida esperada:
- 4 procesados, uno por clase;
- 1 duplicado descartado;
- 6 rechazos, uno por regla: teléfono en vez de seudónimo, `sintetico=false`, canal `sms`, fecha sin zona, sin id y texto que no es texto;
- 1 mensaje que *dice* «ya compré», que se clasifica como `otro` y no como compra.

**Errores previstos**: los de datos van a la rama de rechazo con su motivo. Los nodos simulados no pueden fallar. En el diseño real, los nodos de CRM y de aviso llevarían salida de error (`onError: continueErrorOutput`) hacia un registro, y el workflow tendría un workflow de errores (skill `n8n-error-handling`).

## Fuente reproducible
`generador/generar_eventos_sintetico.py` genera los dos JSON. La prueba comprueba que los versionados coinciden con su salida, así que no hay un ejemplar único fuera del repositorio.

## Revisión frente a las skills de n8n (R-08)
- Switch: `options.fallbackOutput: "extra"` con `renameFallbackOutput`, y salidas con nombre. Coincide con `n8n-node-configuration/NODE_FAMILY_GOTCHAS.md` y `n8n-error-handling/API_WORKFLOWS.md`.
- IF: cada regla es una expresión booleana con guardas `typeof`, comprobada con `is true`. Así una entrada de tipo erróneo da falso en vez de lanzar un error. Con `typeValidation: strict`, una comparación tipada sí fallaría, y por eso no se usan. Coincide con `n8n-error-handling/API_WORKFLOWS.md`.
- Salida observable en n8n: el duplicado no aparece como item, porque Remove Duplicates no lo deja pasar. Se esperarían 11 items: 6 rechazos y 5 procesados.
- Split Out (`fieldToSplitOut`) y Remove Duplicates (`removeDuplicateInputItems`, `selectedFields`): coinciden con `n8n-node-configuration/NATIVE_NODES.md`.
- **No documentado en las skills**: el modo `raw` del nodo Set (`jsonOutput`), usado en «Eventos simulados». Se tomó del formato conocido de Set 3.x y no está verificado.

## Qué se comprobó y qué no
`pruebas/test_workflow_n8n.py` hace una revisión estática:
- **estructura**: nombres e ids únicos, conexiones válidas, sin nodos sueltos y un solo disparador;
- **seguridad**: solo nodos locales, sin credenciales, sin URL y sin webhook;
- **coherencia**: las reglas de los nodos son las de los casos;
- **oráculo**: uno independiente en Python reproduce las 12 salidas esperadas.

Una prueba de mutación (cambiar una palabra clave o `=== true`) hace fallar las pruebas.

**Comprobado después en n8n** (`docs/n8n-pruebas-local.md` §5): que n8n 2.45.5 importa el JSON, que las expresiones `{{ }}` se evalúan como en el oráculo, y el comportamiento de `removeDuplicates` y del fallback del `switch`.

**No comprobado**:
- las versiones de nodo frente a la instancia del cliente (la de producción es desconocida);
- `removeItemsSeenInPreviousExecutions` y el workflow de errores;
- ninguna integración real.

Las versiones de nodo se tomaron de las skills de n8n-skills 1.37.1, sin `validate_workflow`; existen en n8n 2.45.5 (comprobado al importar y ejecutar).

## HTTP con reintentos contra un receptor simulado (T-20261029-02)
Prueba de reintentos con un receptor local en 127.0.0.1 (`receptor/receptor_simulado.py`, solo biblioteca estándar; puerto 18765). Sin credenciales, sin otras URL y sin webhook; `active: false`.

| Archivo | Qué es |
|---|---|
| `botops-http-reintentos-sintetico.json` | Variante **«regular»**, la que reintenta: Quitar duplicados → Bucle de 1 evento → HTTP Request (`retryOnFail`, `maxTries` 3, `waitBetweenTries` 500, `timeout` 2000, `onError: continueRegularOutput`) → `¿Falló?` → registro de éxito o de error |
| `botops-http-reintentos-continueerroroutput-sintetico.json` | Variante de **contraste**, con `onError: continueErrorOutput` hacia la rama de error y los 5 eventos en un solo lote: el reintento no es por item (ver `docs/n8n-pruebas-local.md` §12). Con un solo evento que falla sí reintentó |
| `casos-http-reintentos.json` | Los 6 casos y su resultado esperado |
| `generador/generar_http_reintentos.py` | Genera los tres JSON anteriores; `pruebas/test_workflow_http_reintentos.py` comprueba que coinciden |

Los reintentos del motor se evalúan por **ejecución del nodo**: se repite solo si el PRIMER item de la salida 0 trae `error`, y se repite toda la ejecución del nodo (todos sus items). Con lotes de varios items el reintento no es por item; por eso la variante que reintenta procesa un evento por pasada. `continueErrorOutput` en sí **no** impide el reintento (comprobado con un solo evento que falla; §12).

## Reintentos: lo probado y lo recomendado (T-20261029-09)
Los workflows `botops-http-reintentos-*` demuestran, en n8n 2.45.5 local y contra un receptor simulado, que `retryOnFail` con `maxTries` 3 reintenta **cualquier** error, 404 incluido (prueba local, no una integración real). Eso describe el mecanismo; **no** significa que sea apropiado para producción. Recomendación (no probada en n8n): decidir antes con la clasificación TRANSITORIO / PERMANENTE / INCIERTO de `herramientas/botops/errores_integracion.py`, por ejemplo con una rama IF por código de estado en lugar de `retryOnFail` ciego, y con clave de idempotencia en operaciones no idempotentes. Reinicios y cortes de conexión se tratan como inciertos (no como seguros de repetir). Detalle y tabla: `docs/n8n-pruebas-local.md` §13.
