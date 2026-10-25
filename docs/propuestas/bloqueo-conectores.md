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
> **Superado por H11 (opción B, R-08)**: el aviso de ronda ya no sale por Gmail, sino por el conector SMTP propio (`herramientas/botops/aviso_correo.py`) a través de la operación `aviso_cierre_ronda` de `politica.py`. Por eso la guía vigente niega también `send_message`, y el hook rechaza cualquier envío por Gmail. Lo que sigue se conserva como historial del razonamiento anterior.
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

## Cómo aplicarlo y comprobarlo
**Una sola guía**: `docs/propuestas/guia-manual-h8-h5a.md`. Contiene el respaldo, los bloques exactos sobre el `settings.json` actual, las comprobaciones y la restauración.
- La comprobación es **simulada** (`herramientas/hooks/comprobar_h8_h5a.py`): se lee la configuración y se pasan eventos inventados al hook. A eso se suma la comprobación de carga en una sesión nueva (`/permissions`).
- **No se prueban los bloqueos invocando herramientas reales** de Gmail, Drive o Sheets, ni siquiera con identificadores o direcciones inventados. Si la configuración no hubiera cargado, la llamada sería real.

## Límites reales del hook (no es aislamiento absoluto)
- **Depende de `settings.json`**: si el `matcher` no incluye los conectores, el hook no se ejecuta, y quien edite la configuración puede quitarlo.
- **Compara campos y texto de la llamada.** No ve lo que el conector hace después ni puede impedir un fallo o un cambio de comportamiento del servicio.
- **Lista de herramientas conocida al 2026-10-24.** Las herramientas de lectura nuevas se bloquean por defecto, lo que es seguro, pero hay que añadirlas a la lista para usarlas.
- **La redacción no detecta nombres propios ni datos de clientes** que no tengan forma de clave, correo o teléfono. Por eso el cuerpo debe ser el resumen del supervisor, que solo contiene ids, objetivos y decisiones, y no un texto libre. Aun así, si un objetivo de tarea contuviera un nombre de persona, saldría en el correo.
- **Duplicados**: el hook permite un solo envío por intento registrado en el supervisor, con una marca en `tareas/supervisor/avisos/`. Si se borra la marca o el supervisor registra otro intento, se permite otro envío.
- **Otras vías**: el hook no controla otras formas de enviar correo, como un script con SMTP o el navegador. Esas vías dependen de las reglas `deny`, de `proteger.py` para la shell y de la política.
- **Sin sesión no hay aviso**: con el conector de Gmail, el aviso solo sale con Claude Code abierto.
- **Entrada que no es JSON**: si Claude Code entregara al hook un evento ilegible, el hook no bloquea (sale con 0). Es el comportamiento heredado del hook general.
