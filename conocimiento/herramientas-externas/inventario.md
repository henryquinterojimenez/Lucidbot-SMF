# Inventario de herramientas disponibles en Claude Code (R5)

**Fecha**: 2026-10-24 · **Equipo**: coorsistemas · **Claude Code**: 2.1.310 · **Tarea**: T-20261024-06

Se comprobó leyendo la configuración con `claude plugin list`, `claude mcp list`, el listado de `~/.claude/skills/` y las herramientas visibles en la sesión. **No se usó ninguna de estas herramientas.** Que algo esté disponible no significa que esté autorizado: el uso se rige por ADR 0014, por `politica.py` y por las restricciones de cada cliente.

## Propias del proyecto (versionadas)
| Elemento | Dónde | Estado |
|---|---|---|
| 10 subagentes | `.claude/agents/` | Válidos (`validar_config.py`) |
| 11 skills | `.claude/skills/` | Válidas |
| Hooks `proteger.py` y `traspaso_hook.py` | `.claude/settings.json` | Activos y probados |
| CLI de controles (`permitir`, `endpoint`, `redactar`, `traspaso`, `router`, `supervisor`) | `herramientas/botops/cli.py` | Probada con datos sintéticos (`supervisor`: ver ADR 0015) |
| Servidores MCP del proyecto | `.mcp.json` | **No existe**: el proyecto no define ninguno |

## Conectores MCP de claude.ai (nivel de cuenta, fuera del repositorio)
`claude mcp list` los muestra como conectados. Las capacidades se toman de los nombres de herramientas que la sesión ofrece, sin usarlas. Son servidores MCP de terceros: ADR 0014 también se aplica a ellos y ninguno tiene ficha.

| Conector | Qué permite | Observación |
|---|---|---|
| Gmail | Leer, etiquetar, borrar y **enviar** correo | Cuenta conectada sin comprobar. Enviar es una comunicación externa: necesita autorización (H2). No se ha usado |
| Google Drive | Leer, crear, compartir y borrar archivos | Las carpetas sincronizadas no se usan para secretos (ADR 0009). No se ha usado |
| Google Sheets | Leer y escribir hojas | No se ha usado |
| Claude Docs | Documentos en claude.ai | No se ha usado |

También aparecen en la sesión las herramientas de Claude in Chrome (sin conectar, U12) y las del IDE.

## Plugins de usuario (`claude plugin list`)
| Plugin | Versión | Estado | Ficha ADR 0014 |
|---|---|---|---|
| superpowers (claude-plugins-official) | 7.0.0 | **activo**; su hook de inicio inyecta instrucciones en cada sesión | No |
| ui-ux-pro-max | 2.15.0 | **activo** | No |
| example-skills (anthropic-agent-skills) | dbd4588f9e10 | **activo** | No |
| claude-mem, code-review, code-simplifier, context7, frontend-design, github, security-guidance, skill-creator, superpowers 6.2.0 (otro marketplace) | varias | desactivados (9) | No |

## Skills de usuario (`~/.claude/skills/`, 64 carpetas)
Están principalmente las del paquete **gstack**, por ejemplo `ship`, `land-and-deploy`, `review`, `careful`, `guard`, `freeze`, `codex`, `setup-browser-cookies`, `browse` y `qa`. Algunas, como `ship` y `land-and-deploy`, incluyen pasos de commit, push y creación de PR.

En este proyecto el push está negado en `settings.json` y bloqueado en `proteger.py`. Aun así, son instrucciones que no se han revisado.

## Hallazgos
1. Estos plugins y skills se instalaron antes de ADR 0014 y no tienen ficha. Funcionan en todas las sesiones del usuario, también en esta. La decisión está en H5. Revisarlos es libre; desactivarlos para el proyecto es un cambio de configuración que hace la persona.
2. El conector de Gmail permitiría enviar el aviso de ronda sin instalar nada. Sin embargo, envía desde la cuenta conectada y solo funciona con Claude Code abierto. Es la opción B de H2.
3. **No hay barrera técnica** que impida enviar o borrar con Gmail ni compartir o borrar con Drive: `settings.json` no niega herramientas `mcp__`, y solo una instrucción lo impide, en contra de la regla 4 de AGENTS.md. El cambio está preparado en H8 y lo aplica la persona.
4. No hay servidores MCP propios para LucidBot, n8n ni SIESA. El diseño sigue pendiente en P15.
