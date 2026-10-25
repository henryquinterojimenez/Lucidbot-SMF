# Guía única de cambios manuales — H8 y H5-A

**Fecha**: 2026-10-24 · **Para**: Henry (el agente no edita `.claude/settings.json`, que está protegido con `deny` y por el hook) · **Tareas**: T-20261024-38, T-20261024-51 (verificación simulada), T-20261024-70 (`send_message` en `deny` por H11)
**Basada en** el `.claude/settings.json` actual, con última modificación el 2026-10-24 a las 00:52 y sin `enabledPlugins`. Antes de publicar esta guía apliqué los tres cambios en memoria, sobre el texto del archivo actual y sin escribirlo. Cada bloque «Busca» aparece exactamente una vez y el JSON resultante es válido: 30 reglas `deny` (revisado en R-08, con `send_message`), `enabledPlugins` y el `matcher` ampliado.
**Única guía para aplicar H8 y H5-A**: `bloqueo-conectores.md` y `plugins-h5.md` solo explican el porqué y remiten aquí.
**Qué consigue**:
- **H8**: los conectores Gmail, Drive y Sheets de claude.ai solo pueden leer. Por Gmail no sale nada: desde H11 (opción B) el aviso de ronda solo sale por el conector SMTP propio con el remitente corporativo. Detalle: `bloqueo-conectores.md`.
- **H5-A**: superpowers deja de cargarse en este proyecto, sin afectar a otros proyectos. Detalle: `plugins-h5.md`.

Lo que **no** hace: no cambia nada global (H5-B queda pendiente) y no activa el correo (H2 pendiente).

## 0. Antes de empezar
Cierra todas las sesiones de Claude Code abiertas en este proyecto.

## 1. Respaldo (PowerShell)
```powershell
cd C:\Users\h.quintero\Documents\DESARROLLOS_IA\TICDS-BotOps
Copy-Item .claude\settings.json C:\Users\h.quintero\respaldos-ticds\settings.json.2026-10-24-h8-h5a.bak
Test-Path C:\Users\h.quintero\respaldos-ticds\settings.json.2026-10-24-h8-h5a.bak
```
La última línea debe responder `True`.

## 2. Cambios (abre `.claude\settings.json` en VS Code)

### Cambio 1 — H5-A: añadir `enabledPlugins`
Busca:
```json
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
```
Reemplázalo por:
```json
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "enabledPlugins": {
    "superpowers@claude-plugins-official": false,
    "superpowers@superpowers-marketplace": false
  },
  "permissions": {
```

### Cambio 2 — H8: ampliar `deny`
Busca, al final de la lista `deny`:
```json
      "Bash(git remote add *)"
    ],
```
Reemplázalo por (se añade una coma tras la línea existente y las líneas nuevas):
```json
      "Bash(git remote add *)",
      "mcp__claude_ai_Gmail__send_message",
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
    ],
```
**Cambio respecto a la versión anterior (R-08, por H11 opción B)**: `send_message` **también se niega**. El aviso de ronda solo sale por el conector SMTP propio (`herramientas/botops/aviso_correo.py`) con el remitente corporativo, y el conector de Gmail no puede declarar ese remitente: la operación `aviso_cierre_ronda` de `politica.py` lo rechaza siempre. Negarlo aquí no impide ningún uso autorizado.

### Cambio 3 — H8: que el hook vea los conectores
Dentro de `"PreToolUse"`, busca:
```json
        "matcher": "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell",
```
Reemplázalo por:
```json
        "matcher": "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|mcp__claude_ai_Gmail__.*|mcp__claude_ai_Google_Drive__.*|mcp__claude_ai_Google_Sheets__.*",
```
No cambies nada más. Guarda el archivo.

## 3. Comprobaciones
1. **JSON válido** (PowerShell): `python -m json.tool .claude\settings.json`. Si imprime el JSON, está bien; si muestra un error con número de línea, restaura el respaldo (paso 4) y vuelve a intentarlo.
2. **Configuración del proyecto**: `python herramientas\validar_config.py` → «Configuración válida».
3. **Comprobación simulada (sin llamar a ningún conector)**: `python herramientas\hooks\comprobar_h8_h5a.py`. Lee `settings.json` y debe mostrar «completo» en H8 `deny`, en el `matcher` y en H5-A `enabledPlugins`. Después pasa **eventos inventados** al hook y debe responder «OK» en los cuatro casos: trash, envío y escritura bloqueados, lectura permitida. Es una prueba **simulada**: demuestra que el archivo tiene los cambios y que el hook decide bien, no que Claude Code los aplique.
4. **Comprobación de carga en una sesión nueva** (`claude` en este proyecto): el texto de superpowers **no** debe aparecer al iniciar y `claude plugin list` debe seguir mostrándolo instalado, porque H5-A no desinstala nada. Para ver que Claude Code cargó la configuración, escribe `/permissions` en la sesión y comprueba que aparecen las reglas `deny` nuevas. **No se prueban los bloqueos invocando herramientas reales de Gmail, Drive o Sheets**, ni siquiera con identificadores inventados.
5. **Otros proyectos**: ábrelos como siempre; nada de esto les afecta (los cambios están en el `settings.json` de este repositorio).

## 4. Restaurar el respaldo (si algo falla)
```powershell
cd C:\Users\h.quintero\Documents\DESARROLLOS_IA\TICDS-BotOps
Copy-Item C:\Users\h.quintero\respaldos-ticds\settings.json.2026-10-24-h8-h5a.bak .claude\settings.json -Force
python -m json.tool .claude\settings.json
```
Cierra y vuelve a abrir Claude Code. El estado queda exactamente como antes de esta guía.

## Límites
- La barrera de H8 depende de que estos cambios se mantengan en `settings.json`. El hook compara campos de la llamada y no es un aislamiento absoluto (`bloqueo-conectores.md`, «Límites reales del hook»).
- H5-A no detiene las actualizaciones automáticas de superpowers; eso es H5-B, que queda pendiente. Solo impide que se cargue en este proyecto.
