# Workflows n8n de BotOps (diseño)

**Estado**: **diseñado y revisado estáticamente; no ejecutado.** No hay instancia de n8n de pruebas (P22), y n8n-mcp no está instalado. Ninguno de estos archivos se ha importado en n8n. Datos: solo sintéticos.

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

**No comprobado**:
- que n8n importe el JSON;
- que las expresiones `{{ }}` se evalúen igual que en el oráculo;
- el comportamiento real de `removeDuplicates` y del fallback del `switch`;
- las versiones de nodo frente a la instancia del cliente.

Las versiones de nodo se tomaron de las skills de n8n-skills 1.37.1, sin `validate_workflow`. Para pasar a «workflow ejecutado en pruebas» hace falta la instancia de pruebas (P22) y una ejecución con evidencia guardada (`docs/propuestas/n8n-conexion-futura.md`, «Estados»).
