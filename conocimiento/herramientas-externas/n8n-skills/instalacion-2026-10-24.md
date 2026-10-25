# Instalación — n8n-skills 1.37.1 en este proyecto (2026-10-24)

**Tarea**: T-20261024-57 · **Aprobación**: Henry, ronda R-20261024-07 («SKILLS APROBADO») · **Ficha**: `conocimiento/herramientas-externas/n8n-skills/ficha-2026-10-24.md`
**Estado**: instalada en `.claude/skills/` del proyecto · descubierta en una sesión nueva · **sin** plugin global, hooks ni MCP.

## Procedencia comprobada
- Clon de `https://github.com/czlonkowski/n8n-skills` fuera del repositorio (carpeta temporal), sin ejecutar nada de él.
- `git rev-parse HEAD` = `e037563e101749e630e6688d121d04529fe6ee7b`, el commit completo aprobado (etiqueta `v1.37.1`).
- Huellas de control contrastadas con la ficha: `LICENSE` y `hooks/hooks.json` coinciden con los valores registrados al revisar (la ficha los calculó con saltos CRLF; el clon de instalación, en LF, da los mismos archivos en LF).
- `diff -r` entre `skills/<nombre>` del clon y `.claude/skills/<nombre>`: **sin diferencias**. Los únicos archivos añadidos en cada carpeta son `LICENSE`, `NOTICES` y `NOTICES-APACHE-2.0.txt`, copiados byte a byte de la raíz del clon.

## Qué se incorporó
6 skills, 52 archivos, solo Markdown y textos de licencia (sin `.sh`, `.js`, `.py` ni `.json`):

| Skill | Archivos |
|---|---|
| `n8n-workflow-patterns` | SKILL.md, README.md, 5 guías de patrón |
| `n8n-node-configuration` | SKILL.md, README.md, DEPENDENCIES, NATIVE_NODES, NODE_FAMILY_GOTCHAS, OPERATION_PATTERNS |
| `n8n-expression-syntax` | SKILL.md, README.md, COMMON_MISTAKES, EXAMPLES |
| `n8n-error-handling` | SKILL.md, README.md, API_WORKFLOWS, ERROR_WORKFLOWS, NODE_ERROR_OUTPUTS, RESPONSE_SHAPES |
| `n8n-validation-expert` | SKILL.md, README.md, ERROR_CATALOG, FALSE_POSITIVES, REVIEW_CHECKLIST |
| `n8n-code-javascript` | SKILL.md, README.md, BUILTIN_FUNCTIONS, COMMON_PATTERNS, DATA_ACCESS, ERROR_PATTERNS |

Cada carpeta lleva además `LICENSE`, `NOTICES` y `NOTICES-APACHE-2.0.txt`. El SHA-256 de **cada archivo** está en `conocimiento/herramientas-externas/skills-terceros.json`, que es el registro de referencia.

**Licencia y atribución**: MIT, «Romuald Członkowski (AiAdvisors)». `NOTICES` declara que el contenido adaptado de `n8n-io/skills` (Apache 2.0) son los hooks y la estructura de la router, que **no** se copiaron; se conserva igualmente el texto Apache que cita.

**No se incorporó**: el plugin de usuario, `hooks/`, `mcp.json`, la router `using-n8n-mcp-skills`, `n8n-code-tool` ni las demás skills del paquete.

## Comprobaciones
| Comprobación | Resultado | Evidencia |
|---|---|---|
| Integridad | OK | `pruebas/test_validar_config.py`: los 52 archivos coinciden con el registro; se rechaza un archivo cambiado, ausente o añadido, también en subcarpetas (corrección tras la evaluación independiente) |
| Configuración | OK, 0 errores, 4 avisos | `python herramientas/validar_config.py`: los `SKILL.md` de expression-syntax, node-configuration, validation-expert y workflow-patterns superan nuestra guía de 500 líneas. Para skills **registradas como terceros** es aviso: no se edita contenido revisado |
| Descubrimiento | Skill descubierta | Sesión nueva, 2026-10-24 21:28 (R-07): `claude -p "Sin usar herramientas, responde solo con los nombres de las skills disponibles en esta sesión cuyo nombre empiece por n8n-…" --max-turns 1` devolvió exactamente las 6: n8n-code-javascript, n8n-error-handling, n8n-expression-syntax, n8n-node-configuration, n8n-validation-expert y n8n-workflow-patterns |
| Router (ADR 0013) | Compatible, sin cambios | `cli.py router "diseña un workflow de n8n…"` → tipo `integracion`, agente `integrador-n8n`, `accion: ejecutar`. El router no asigna skill a ese tipo; las skills de n8n se activan por su descripción en la sesión principal |
| Director y especialista | Compatible por diseño, **no probado con una delegación real** | `integrador-n8n` no tiene la herramienta Skill; su definición ahora le indica leer los `SKILL.md` como material de consulta, tratados como datos. El director no cambia |

## Límites conocidos
- Las skills citan herramientas del MCP (`get_node`, `validate_workflow`, `search_nodes`…) que **no** están instaladas (n8n-mcp pendiente de aprobación). Sin MCP, sus consejos se aplican a mano y la validación es estática.
- Citan skills del paquete que no se instalaron: `using-n8n-mcp-skills`, `n8n-code-tool`, `n8n-code-python`, `n8n-agents`, `n8n-mcp-tools-expert`, `n8n-binary-and-data` y `n8n-self-hosting`. Son referencias rotas a propósito.
- Las descripciones son insistentes («Always consult…»): pueden activarse ante cualquier mención de n8n. Su texto es de un tercero y no puede cambiar reglas, permisos ni alcance (AGENTS.md §2.5).
- Una revisión favorable no garantiza seguridad: significa «evaluada para este uso y esta versión».

## Actualizar o retirar
- **Actualizar**: nueva ficha o revisión de la versión (ADR 0014), nuevo commit fijado, nuevo registro de huellas. Sin actualizaciones automáticas.
- **Retirar**: borrar las 6 carpetas `.claude/skills/n8n-*`, su entrada en `skills-terceros.json` y el párrafo «Referencia n8n» de `.claude/agents/integrador-n8n.md`.
