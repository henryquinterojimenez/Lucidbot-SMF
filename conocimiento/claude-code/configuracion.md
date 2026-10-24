# Configuración de Claude Code usada en este proyecto

Consulta: 2026-10-23 · Versión local: Claude Code 2.1.309 · Estado: **Leída** (documentación oficial), validación local en `docs/estado.md`.

| Tema | Resumen | Fuente |
|---|---|---|
| Subagentes | `.claude/agents/<nombre>.md`, frontmatter YAML con `name` y `description` obligatorios; opcionales `tools`, `disallowedTools`, `model`, `permissionMode`, `skills`, `memory`, `maxTurns`, `effort`, `color`… Campos desconocidos se ignoran; YAML inválido → el agente se omite. Si la carpeta `agents` se crea durante la sesión, hay que reiniciar. Listar con `/agents`; validar con `claude plugin validate .claude/agents`. | https://code.claude.com/docs/en/sub-agents.md |
| Skills | `.claude/skills/<nombre>/SKILL.md`; `---` en la primera línea. Campos: `name`, `description`, `when_to_use`, `argument-hint`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `context: fork`, `agent`… `description`+`when_to_use` se truncan a 1 536 caracteres; SKILL.md < 500 líneas. Recarga en caliente; si la carpeta no existía al iniciar, `/reload-skills`. | https://code.claude.com/docs/en/skills.md |
| CLAUDE.md | Importa con `@ruta` (relativa al archivo que importa, máx. 4 saltos). Claude Code lee `AGENTS.md` de forma nativa desde 2.1.277; mantenemos `@AGENTS.md` en CLAUDE.md por compatibilidad. ~200 líneas recomendadas. | https://code.claude.com/docs/en/memory.md |
| Permisos | `permissions.{allow,ask,deny}`; orden deny → ask → allow. Reglas `Read(./ruta/**)`, `Bash(git push *)`, `WebFetch(domain:x)`. Las reglas `Bash(...)` son coincidencia de texto, **no** frontera de seguridad. | https://code.claude.com/docs/en/permissions.md |
| Hooks | `PreToolUse` recibe JSON por stdin (`tool_name`, `tool_input`, `cwd`…). Bloquear: exit 2 + motivo en stderr. | https://code.claude.com/docs/en/hooks.md |
| Diagnóstico | `claude doctor` (terminal), `/doctor`, `/status`, `claude --debug` (muestra campos ignorados), `claude --safe-mode`. | https://code.claude.com/docs/en/debug-your-config.md |

**No compatible automáticamente con Codex**: Codex usa `AGENTS.md` pero no lee `.claude/agents` ni `.claude/skills`. Ver `motores/codex/README.md`.
