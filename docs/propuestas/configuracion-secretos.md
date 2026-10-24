# Propuesta — cambios que hace una persona: plantilla de variables, permisos y hooks (P10, P23, P28)

**Fecha**: 2026-10-23 · **Estado**: **aplicada y comprobada el 2026-10-24** (secciones 1, 2 y 4 por la persona; sección 3 por Claude) · **Decisión**: ADR 0009

Claude no puede crear la plantilla de variables ni editar `.claude/settings.json`. Las dos cosas están protegidas a propósito: la regla `Read(./.env.*)` de `settings.json` impide escribir la plantilla, y el hook rechaza cualquier comando de shell que mencione el archivo. Los pasos 1 y 2 los hace una persona.

## 1. Crear `.env.example` en la raíz (a mano)
```
# Plantilla SIN secretos (ADR 0009). Copiar a .env en cada computador autorizado
# y poner SOLO las variables que ese equipo necesita. .env nunca va a Git,
# documentos, chats, registros ni carpetas sincronizadas.
# Las variables del proceso tienen prioridad sobre .env.

# Origen de secretos: env (proceso + .env) | entorno (solo proceso)
BOTOPS_SECRETOS=env

# Cliente activo para el hook (opcional; alternativa: .claude/cliente-activo)
# BOTOPS_CLIENTE=mi-futuro

# ── Cliente: mi-futuro (prefijo MIFUTURO_) ──
MIFUTURO_LUCIDBOT_TOKEN=valor-ficticio-reemplazar
# MIFUTURO_N8N_API_KEY=valor-ficticio-reemplazar
# MIFUTURO_SIESA_USUARIO=valor-ficticio-reemplazar
# MIFUTURO_SIESA_CLAVE=valor-ficticio-reemplazar
```
La prueba `pruebas/test_secretos.py::Plantilla` se activa sola cuando el archivo existe y comprueba que todas las credenciales tengan el valor `valor-ficticio-reemplazar`.

## 2. Ajuste en `.claude/settings.json` (lo hace una persona) — corregido el 2026-10-24
La versión anterior, una lista de variantes concretas, se descarta: dejaba fuera nombres como `.env.backup` o `.env.mifuturo`.

Lo que dice la documentación oficial (https://code.claude.com/docs/en/permissions.md, leída el 2026-10-24, Claude Code 2.1.310):
- **Precedencia**: el orden es deny → ask → allow. *"An allow rule can't carve an exception out of a deny rule."*
- **Excepción compatible**: una regla deny que empieza con `!` es una negación de gitignore. *"carves the paths it matches out of the `path` or `./path` rules listed before it"*. Por ejemplo, `Read(*.env)` seguida de `Read(!sample.env)`.
- **Límites de esa excepción**:
  - Solo sirve si va después de la regla que excluye y en el mismo archivo de configuración.
  - Se interpreta relativa al directorio actual.
  - *"A carve-out can't reopen a file inside a directory that a rule blocks as a whole"*, de modo que `privado/` y `secretos/` siguen bloqueados.
- **Cobertura en subcarpetas**:
  - Los nombres sin barra se aplican a cualquier profundidad: *"`Read(.env)` and `Read(**/.env)` are equivalent"*.
  - Un patrón con `./` delante queda anclado a la raíz, así que la regla actual `Read(./.env.*)` **no cubría las subcarpetas**.
  - `Read(privado/**)` como regla deny bloquea una carpeta `privado` a cualquier profundidad.
- Una regla deny de `Read` también bloquea `Edit` y `Write` sobre la misma ruta, pero no `NotebookEdit`.
- **Límite general**: estas reglas cubren las herramientas de archivos de Claude, los comandos que Claude Code reconoce en la shell (`cat`, `head`, `sed`, `tee`…) y las redirecciones. **No** cubren un `grep -r` sin nombrar el archivo ni un script de Python o Node que abra archivos por su cuenta. Para un bloqueo a nivel del sistema operativo hace falta el sandbox. Por eso son una barrera más, no la única: también están `.gitignore`, `proteger.py` y la regla de AGENTS.md.

Cambio mínimo en `permissions.deny`: se reemplazan las tres primeras líneas.
```json
"Read(.env)",
"Read(.env.*)",
"Read(privado/**)",
"Read(!.env.example)",
```
Comprobación: Claude puede leer `.env.example`. Un archivo ficticio con nombre de variante en una subcarpeta queda bloqueado (prueba en el paso 2 de la guía).

Plan B, si la comprobación falla: volver a la regla anterior y usar como plantilla `configuracion/variables.example`, que la persona copia a mano a `.env`.
Se añade `privado/`, porque AGENTS.md la define como la carpeta de secretos de cada cliente y hoy no tiene regla.

## Alcance real de cada barrera (precisión del 2026-10-24)
Ninguna de estas capas garantiza el aislamiento por sí sola:
- **`.gitignore`** evita que un archivo entre a Git **por defecto** en `git add`. No impide leerlo, copiarlo, enviarlo ni pegarlo en un chat. Además, `git add -f` lo puede forzar.
- **Reglas `deny` de `settings.json`** bloquean las herramientas de archivos de Claude y los comandos de shell que Claude Code reconoce. No bloquean un script que abra el archivo por su cuenta ni un `grep -r` sin nombrarlo (documentación oficial, sección 2).
- **Hook `proteger.py`** compara el texto del comando. Es una **protección parcial, no una garantía de aislamiento**: un comando escrito para esquivarlo, como un nombre armado con variables o comodines, podría pasar.
- **Bloqueo a nivel del sistema operativo**: solo el sandbox de Claude Code (no activado) o los permisos de archivos del sistema.
- **Lo que de verdad evita que un secreto salga** es no tenerlo donde no hace falta: cada equipo guarda solo lo que necesita (ADR 0009), los conectores tienen límites en el código (`politica.py`) y nada se envía sin aprobación (ADR 0007).

## 3. Hook (`herramientas/hooks/proteger.py`) — lo puede preparar Claude, con pruebas
- Permitir los comandos que solo mencionan `.env.example`, sin dejar de bloquear `.env`, `.env.local`, otras variantes y `privado/`.
- No bloquear texto citado dentro de documentación, por ejemplo la frase "git push" en un heredoc. Sí bloquear cuando se ejecute de verdad. Al ser una comparación de texto no es perfecta, así que el bloqueo real de publicación sigue estando en `settings.json` y en el conector.
- Pruebas antes de cambiar: casos que hoy se bloquean y deben seguir bloqueándose, y casos que hoy se bloquean de más.

## 4. Hooks de traspaso (ADR 0011) — los añade una persona
Dentro de `"hooks"`, **además** del `PreToolUse` actual, que se mantiene sin cambios:
```json
"SessionStart": [
  { "hooks": [ { "type": "command", "command": "python \"$CLAUDE_PROJECT_DIR/herramientas/hooks/traspaso_hook.py\"", "timeout": 20 } ] }
],
"SessionEnd": [
  { "hooks": [ { "type": "command", "command": "python \"$CLAUDE_PROJECT_DIR/herramientas/hooks/traspaso_hook.py\"", "timeout": 10 } ] }
],
"PreCompact": [
  { "hooks": [ { "type": "command", "command": "python \"$CLAUDE_PROJECT_DIR/herramientas/hooks/traspaso_hook.py\"", "timeout": 10 } ] }
],
"TaskCompleted": [
  { "hooks": [ { "type": "command", "command": "python \"$CLAUDE_PROJECT_DIR/herramientas/hooks/traspaso_hook.py\"", "timeout": 10 } ] }
],
"PostToolUse": [
  { "matcher": "Write|Edit|MultiEdit",
    "hooks": [ { "type": "command", "command": "python \"$CLAUDE_PROJECT_DIR/herramientas/hooks/traspaso_hook.py\"", "timeout": 10 } ] }
]
```
Comprobación después de aplicarlo:
1. `python herramientas/validar_config.py` y `python -m unittest discover -s pruebas -v`.
2. Abrir una sesión nueva y confirmar que el informe del traspaso aparece al inicio.
3. Salir con `/exit` y confirmar que se actualizó `tareas/traspasos/auto/<equipo>.md`.
