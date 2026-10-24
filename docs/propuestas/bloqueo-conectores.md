# Propuesta H8 — barrera técnica para los conectores de claude.ai

**Fecha**: 2026-10-24 · **Estado**: preparada, **sin aplicar**. `.claude/settings.json` lo edita la persona. · **Tarea**: T-20261024-19

## Problema
Los conectores Gmail, Google Drive y Google Sheets de tu cuenta de claude.ai están conectados y disponibles en este proyecto (`conocimiento/herramientas-externas/inventario.md`). Hoy solo una instrucción impide que se usen para enviar, compartir, crear o borrar. La regla 4 de AGENTS.md pide que los límites estén en el código.

## Nombres reales de las herramientas que ve esta sesión
Son los nombres que esta sesión recibe, sin usar ninguna herramienta. Solo se cargó la definición de `send_message` para conocer sus campos.

| Conector | Envían, comparten, crean, modifican o borran (se bloquean) | Solo leen (no se tocan) |
|---|---|---|
| Gmail (`mcp__claude_ai_Gmail__…`) | `send_message`, `forward`, `reply`, `create_draft`, `update_draft`, `delete_draft`, `trash_message`, `trash_thread`, `untrash_message`, `untrash_thread`, `mark_message_spam`, `mark_thread_spam`, `unmark_message_spam`, `unmark_thread_spam`, `create_label`, `update_label`, `delete_label`, `label_message`, `label_thread`, `unlabel_message`, `unlabel_thread`, `update_message_labels`, `apply_sensitive_message_label`, `apply_sensitive_thread_label` | `get_message`, `get_thread`, `get_draft`, `list_drafts`, `list_labels`, `search_threads` |
| Google Drive (`mcp__claude_ai_Google_Drive__…`) | `create_file`, `update_file`, `copy_file`, `share_file`, `trash_file` | `get_file_metadata`, `get_file_permissions`, `list_recent_files`, `read_file_content`, `download_file_content`, `search_files` |
| Google Sheets (`mcp__claude_ai_Google_Sheets__…`) | `append_values`, `update_values`, `batch_clear_values`, `update_formulas`, `update_spreadsheet`, `insert_dimension`, `copy_sheet_to_another_spreadsheet` | `get_spreadsheet`, `get_values` |

Claude Docs y Claude in Chrome quedan fuera de este cambio mínimo. Docs crea documentos privados en claude.ai, y Chrome tiene su propio control de permisos por sitio y no está conectado. Se pueden añadir después.

## Por qué no basta con `deny` para todo (compatibilidad con H2)
Según la documentación oficial de permisos (leída el 2026-10-24), una regla `allow` no puede abrir una excepción dentro de una `deny`. Si se negara `send_message`, el aviso de ronda no podría enviarse por Gmail **mientras esa regla estuviera activa**, aunque H2 eligiera esa vía. Habría que quitar la regla para habilitarlo. Por eso el cambio usa dos piezas:
1. **`deny`** para todo lo que nunca hará falta.
2. **El hook `proteger.py`** para `send_message`. Ya está implementado y probado (`pruebas/test_hook_y_segmentacion.py`, clase `TestConectores`). Bloquea cualquier envío salvo el aviso de ronda que cumpla **todas** estas condiciones:
   - un solo destinatario, igual a la variable `BOTOPS_AVISO_DESTINO`, que configura la persona en su archivo de variables local;
   - sin copia, copia oculta, adjuntos, borradores ni hilos;
   - **cuerpo idéntico al resumen que el supervisor genera desde el registro de esa ronda** (`Supervisor.resumen`). El hook lo regenera y compara: no basta con que el destinatario y el asunto sean correctos. El resumen ya sale redactado (claves, correos y teléfonos);
   - el supervisor tiene el aviso de esa ronda en estado «enviando», y el hook permite **un solo envío por intento**: deja una marca atómica en `tareas/supervisor/avisos/` y bloquea un segundo envío del mismo intento.
   - el asunto es **idéntico** al que genera el supervisor (`[TICDS BotOps] Ronda R-…: <resultado>`). No admite texto añadido.
   - cualquier error al comprobarlo bloquea el envío. Un fallo del propio hook también bloquea la acción (código 2).
   - solo admite los campos `to`, `subject` y `body`. Cualquier otro campo, como `htmlBody`, `from` o `includeSignature`, se rechaza, incluidos los que el conector añada en el futuro.

   Para los conectores, el hook usa una **lista blanca de herramientas de lectura**: cualquier otra herramienta de Gmail, Drive o Sheets se bloquea, incluidas las que aparezcan en el futuro. `insert_dimension` y las de etiquetas y spam no están en `deny`, pero el hook las bloquea.

   El hook también bloquea las demás herramientas de la tabla. Así hay doble barrera si alguna no queda en `deny`.

Si H2 elige un buzón por SMTP (opción A) o solo el resumen local (opción C), `send_message` también pasa a `deny` y el hook queda como segunda barrera.

## Instrucciones de aplicación manual (para Henry)
1. Cierra las sesiones de Claude Code de este proyecto.
2. Haz un respaldo, igual que en la configuración anterior: copia `.claude\settings.json` a `C:\Users\h.quintero\respaldos-ticds\settings.json.AAAA-MM-DD-h8.bak`.
3. Abre `.claude\settings.json` en VS Code y aplica los dos cambios de la sección siguiente, sin tocar nada más.
4. Comprueba que el JSON es válido: `python -m json.tool .claude/settings.json`. Sirve igual en PowerShell: si imprime el JSON, es válido; si hay un error, indica la línea.
5. Abre una sesión nueva y pídeme la «Comprobación tras aplicarlo». Yo no edito `settings.json`.
6. Para deshacerlo, restaura el respaldo.

## Cambio exacto en `.claude/settings.json` (lo aplica la persona)
**1. En `permissions.deny`**, añadir al final de la lista actual, sin quitar nada:
```json
"mcp__claude_ai_Gmail__forward",
"mcp__claude_ai_Gmail__reply",
"mcp__claude_ai_Gmail__create_draft",
"mcp__claude_ai_Gmail__update_draft",
"mcp__claude_ai_Gmail__delete_draft",
"mcp__claude_ai_Gmail__trash_message",
"mcp__claude_ai_Gmail__trash_thread",
"mcp__claude_ai_Gmail__delete_label",
"mcp__claude_ai_Google_Drive__create_file",
"mcp__claude_ai_Google_Drive__update_file",
"mcp__claude_ai_Google_Drive__copy_file",
"mcp__claude_ai_Google_Drive__share_file",
"mcp__claude_ai_Google_Drive__trash_file",
"mcp__claude_ai_Google_Sheets__append_values",
"mcp__claude_ai_Google_Sheets__update_values",
"mcp__claude_ai_Google_Sheets__batch_clear_values",
"mcp__claude_ai_Google_Sheets__update_formulas",
"mcp__claude_ai_Google_Sheets__update_spreadsheet",
"mcp__claude_ai_Google_Sheets__copy_sheet_to_another_spreadsheet"
```
Las herramientas de etiquetas y spam de Gmail y `insert_dimension` de Sheets no están en `deny`, para que la lista sea corta. Las bloquea el hook del paso 2. Nota: con `.*`, el `matcher` pasa a ser una expresión regular sin anclar, así que `Write` también coincide con `TodoWrite`. No tiene efecto, porque el hook ignora las herramientas que no conoce (documentación oficial de hooks, revisada por el evaluador el 2026-10-24).

**2. En `hooks.PreToolUse`**, en el `matcher` del hook de `proteger.py`, cambiar:
```json
"matcher": "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell"
```
por:
```json
"matcher": "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|mcp__claude_ai_Gmail__.*|mcp__claude_ai_Google_Drive__.*|mcp__claude_ai_Google_Sheets__.*"
```


## Comprobación tras aplicarlo
Sin usar realmente ningún conector:
1. `python -m json.tool .claude/settings.json` y `python herramientas/validar_config.py`.
2. En una sesión nueva, pedir que se ejecute una herramienta bloqueada, por ejemplo `mcp__claude_ai_Google_Drive__trash_file` sobre un id inventado. Debe ser rechazada por `deny`, sin llegar a Google.
3. Pedir `mcp__claude_ai_Gmail__send_message` hacia una dirección inventada. Debe aparecer «envío por Gmail bloqueado» (hook).

El formato de los nombres en `deny` y el patrón del `matcher` con `.*` se confirman en esa comprobación. Si alguno no funcionara, el plan B es negar el conector completo, por ejemplo `"mcp__claude_ai_Google_Drive"`, y dejar Gmail solo en el hook.

## Límites reales del hook (no es aislamiento absoluto)
- **Depende de `settings.json`**: si el `matcher` no incluye los conectores, el hook no se ejecuta, y quien edite la configuración puede quitarlo.
- **Compara campos y texto de la llamada.** No ve lo que el conector hace después ni puede impedir un fallo o un cambio de comportamiento del servicio.
- **Lista de herramientas conocida al 2026-10-24.** Las herramientas de lectura nuevas se bloquean por defecto, lo que es seguro, pero hay que añadirlas a la lista para usarlas.
- **La redacción no detecta nombres propios ni datos de clientes** que no tengan forma de clave, correo o teléfono. Por eso el cuerpo debe ser el resumen del supervisor, que solo contiene ids, objetivos y decisiones, y no un texto libre. Aun así, si un objetivo de tarea contuviera un nombre de persona, saldría en el correo.
- **Duplicados**: el hook permite un solo envío por intento registrado en el supervisor, con una marca en `tareas/supervisor/avisos/`. Si se borra la marca o el supervisor registra otro intento, se permite otro envío.
- **Otras vías**: el hook no controla otras formas de enviar correo, como un script con SMTP o el navegador. Esas vías dependen de las reglas `deny`, de `proteger.py` para la shell y de la política.

- **Sin sesión no hay aviso**: con el conector de Gmail, el aviso solo sale con Claude Code abierto.
- **Entrada que no es JSON**: si Claude Code entregara al hook un evento ilegible, el hook no bloquea (sale con 0). Es el comportamiento heredado del hook general.
