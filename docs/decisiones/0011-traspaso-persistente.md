# 0011 · Traspaso persistente entre agentes, sesiones y computadores

**Fecha**: 2026-10-23 · **Estado**: aceptada · código y pruebas **hechos**; hooks **activos y comprobados** desde el 2026-10-24 (SessionEnd, SessionStart y PostToolUse) · **Origen**: entrevista E10

## Decisión
Opción c: traspaso **automático** y también **a pedido** con `/traspaso`.

| Cuándo | Cómo | Dónde |
|---|---|---|
| Al completar una tarea, registrar una decisión importante o encontrar un bloqueo | Regla para agentes (CLAUDE.md) → `/traspaso`; además, un hook `PostToolUse` guarda automáticamente al editar `tareas/registro.md`, `docs/estado.md` o `docs/decisiones/` | Manual: `tareas/traspasos/<fecha>-<equipo>-<tarea>.md` |
| Al cerrar la sesión | Hook `SessionEnd`, como intento | Auto: `tareas/traspasos/auto/<equipo>.md` |
| Antes de compactar el contexto, o al completar una tarea de la lista | Hooks `PreCompact` y `TaskCompleted` | Auto |
| En cualquier momento | `/traspaso` o `python herramientas/botops/cli.py traspaso guardar` | Manual |
| Al iniciar sesión | Hook `SessionStart`: lee el último traspaso y lo contrasta con Git y los archivos | Contexto de la sesión |

**Contenido**: fecha, equipo, tarea_id, objetivo, cliente, estado, lo terminado / propuesto / pendiente, decisiones, evidencias, pruebas, bloqueos, siguiente acción y estado de Git (rama, HEAD, cambios sin commit, sincronización).

## Hooks verificados en la versión local (Claude Code 2.1.310, 2026-10-23)
Fuente: https://code.claude.com/docs/en/hooks.md (Leída).
- `SessionStart` (`source`: startup/resume/clear/compact/fork): su salida se añade al contexto (`hookSpecificOutput.additionalContext`).
- `SessionEnd` (`reason`): no puede bloquear, y por defecto **todos** los hooks de `SessionEnd` comparten 1,5 s; un `timeout` por hook amplía ese margen hasta 60 s. La documentación **no** garantiza que se ejecute si la terminal se cierra a la fuerza. Por eso es solo un intento y hay otros puntos de guardado.
- `PostToolUse` (recibe `tool_input.file_path` absoluto), `PreCompact`, `TaskCompleted` (sin matcher).
- Medición local: el hook de `SessionEnd` tardó **0,42 s**.

## Garantías (con pruebas en `pruebas/test_traspaso.py`)
- **Sin secretos ni datos personales**: los campos libres pasan por `redactar()` al guardar y otra vez al mostrarse. Se probó también con un archivo editado a mano.
- **No se pisa el trabajo de otro computador**: los traspasos manuales se crean con nombre único y nunca se sobrescriben. El automático es un archivo por equipo y solo lo escribe ese equipo.
- **Sincronización explícita**: cada traspaso dice si hay commits, si hay remoto, cuántos commits faltan por subir o bajar (sin hacer fetch) y qué archivos tienen cambios sin commit. Además indica: "Guardar este archivo **no** significa que esté en GitHub".
- **Al iniciar**: avisa si el traspaso viene de otro computador, si HEAD cambió, si alguna evidencia citada no existe y si hay trabajo pendiente de sincronizar.
- El hook **nunca** interrumpe la sesión: ante un error informa y termina con código 0.
- No se guarda dos veces lo mismo: si Git no cambió, el guardado automático no se repite.

## Pendiente
- Una persona añade los hooks a `.claude/settings.json` (`docs/propuestas/configuracion-secretos.md`, sección 4) y se comprueba en una sesión nueva que `SessionStart` muestra el informe.
- Esto **no** autoriza publicar en GitHub ni conexiones externas.
