# Catálogo de herramientas externas

Herramientas, skills, plugins y servidores MCP de terceros que se evalúan para TICDS BotOps. Decisión: ADR 0014 (entrevista E13). Esta página es la fuente única de la política. Los demás documentos la enlazan, no la copian.

## Política (vigente desde 2026-10-24)

1. **Investigar y revisar no requiere autorización.** Claude puede leer el código, la documentación y la licencia de cualquier herramienta. **Antes de instalarla o ejecutar su código** prepara una ficha (`plantilla-ficha.md`) con:
   - procedencia y responsable;
   - licencia y compatibilidad con nuestro uso;
   - versión y commit completo o hash verificable;
   - dependencias, hooks y scripts de instalación;
   - permisos, credenciales y destinos de datos;
   - hallazgos, limitaciones y recomendación.
2. **Henry aprueba la primera instalación en una versión exacta.**
   - Cada actualización requiere revisar los cambios, ejecutar las pruebas y obtener su aprobación.
   - No hay actualizaciones automáticas, tampoco de las dependencias cuando se pueden controlar (versiones fijadas).
3. **Conectarse a terceros no descarta una herramienta.**
   - La ficha identifica qué datos envía, a quién y para qué.
   - Su uso depende de una autorización compatible con las restricciones de cada cliente (por ejemplo, E9/U20 en Mi Futuro).
   - Si incumple una condición obligatoria del proyecto (AGENTS.md §2), no se instala.
4. **Licencia.**
   - Si es incompatible con nuestro uso: se descarta y se registra el motivo.
   - Si es ambigua o falta: queda *pendiente de aclaración*.
5. **Pruebas en un entorno separado.**
   - Una carpeta de trabajo fuera del repositorio, con datos sintéticos y sin credenciales de producción.
   - Se conserva la versión anterior y un procedimiento de reversión, que está escrito en la ficha antes de instalar.
6. **Alcance de una revisión favorable.**
   - Significa «evaluada para este uso y esta versión», **no** «seguridad garantizada».
   - Aprobar una herramienta no autoriza todas sus acciones ni su uso con todos los clientes. Cada uso sigue pasando por `politica.py`, el aislamiento por cliente y las aprobaciones de ADR 0007.

La aprobación se registra en la ficha con la fecha, la versión, el commit y los clientes o usos autorizados. Mientras no exista el mecanismo verificable de ADR 0007 (P14), es una decisión registrada por la persona, no una autorización que un agente pueda escribir. Un agente nunca cambia el estado a `aprobada`.

## Estados
`en revisión` · `pendiente de aclaración` · `revisada — instalación pendiente de autorización` · `aprobada` · `descartada` · `retirada`

## Catálogo
| Herramienta | Tipo | Ficha | Versión revisada | Licencia | Estado | Aprobada para |
|---|---|---|---|---|---|---|
| Watch (`bradautomates/claude-video`) | plugin de Claude Code (skill + hook) | `claude-video/revision-2026-10-24.md` · `claude-video/plan-procesamiento.md` | v0.3.2 · `03ceb42f7fa2c4439aca01752118044baabffb8f` | MIT | revisada — instalación pendiente de autorización (H3, 2026-10-24: Henry autorizó la opción A; **instalada el 2026-10-24** en `estudio-videos/`, solo subtítulos, ver `claude-video/instalacion-2026-10-24.md`; el estado «aprobada» lo escribe Henry en la ficha, no el agente) | — |
| `instagram-agent-skill` (`Jakeschincariol/instagram-agent-skill`) | plugin con 13 skills `ig-*` y 6 scripts Python (no instalado) | `instagram-agent-skill/ficha-2026-10-24.md` | 1.0.0 · `d03c56bb598be770c60b201f94237e5d1a4268a6` | MIT | descartada (para instalar; R-07, H7. Apta con condiciones solo como conocimiento adaptado, sin redactar todavía) | — |
| example-skills (marketplace `anthropic-agent-skills`) | plugin de usuario **activo**, sin hooks | `example-skills/ficha-2026-10-24.md` | `dbd4588f9e10` | varias por skill (`doc-coauthoring` sin licencia en su carpeta) | en revisión | — |
| ui-ux-pro-max (marketplace `ui-ux-pro-max-skill`) | plugin de usuario **activo**; su skill `design` envía datos a Gemini, Atlas Cloud y MuAPI | `ui-ux-pro-max/ficha-2026-10-24.md` | 2.15.0 | MIT | en revisión | — |
| gstack (`garrytan/gstack`) | skills de usuario en `~/.claude/skills/`; `ship`, `land-and-deploy` y `review` activas | `gstack/ficha-2026-10-24.md` | v1.61.0.0 · `94993f74…` (completo en la ficha) | MIT | en revisión | — |
| n8n-mcp (`czlonkowski/n8n-mcp`, npm `n8n-mcp`) | servidor MCP **instalado el 2026-11-16** fuera del repositorio, con Node portable 24.22.3; dos servidores en `.mcp.json` por el lanzador propio: `n8n-docs` (documentación) y `n8n-pruebas` (solo n8n local 127.0.0.1) | `n8n-mcp/ficha-2026-10-24.md` · `n8n-mcp/instalacion-2026-11-16.md` · inventario en `n8n/inventario-2026-10-24.md` | **2.102.0** · npm `sha512-ODC0ffkR…` · gitHead `7a66ee627f7d0f070cfefcf5221c9d074ad73fe4` | MIT | en revisión (instalada por pedido de Henry en el chat; falta su firma en la fila de aprobación y probar `n8n-pruebas` con un n8n local real) | — |
| n8n-skills (`czlonkowski/n8n-skills`) | skills de Claude Code: **las 15 instaladas en `.claude/skills/` de este proyecto** (6 el 2026-10-24 y 9 el 2026-11-16, router incluida; sin plugin ni hooks) | `n8n-skills/ficha-2026-10-24.md` · `n8n-skills/instalacion-2026-10-24.md` · huellas en `skills-terceros.json` | 1.37.1 · `e037563e101749e630e6688d121d04529fe6ee7b` | MIT (hooks adaptados de Apache 2.0, con NOTICES) | revisada — instalación pendiente de autorización (estado del catálogo hasta que Henry marque «aprobada» en la ficha. La instalación sí está autorizada en R-07 y **hecha el 2026-10-24**, solo en este proyecto: workflow-patterns, node-configuration, expression-syntax, error-handling, validation-expert, code-javascript; el estado «aprobada» lo escribe Henry en la ficha, no el agente) | — |
| superpowers (`obra/superpowers`, marketplace `claude-plugins-official`) | plugin de usuario **ya instalado y activo** (hook de inicio + 15 skills) | `superpowers/ficha-2026-10-24.md` | 7.0.0 · `bb92a77741419a4ab5f06e711a283343f1ada0c3` (según `installed_plugins.json`) | MIT | en revisión | — |

Otros plugins y skills de usuario instalados antes de esta política: `inventario.md`. Mecanismos de actualización de cada uno y cambios posibles para cumplir el punto 2: `actualizaciones.md`. En `~/.claude/skills/` hay 53 copias de skills de gstack, el clon `gstack/`, 9 skills sueltas sin procedencia y `synced/`. Ojo: «56» en la ficha de gstack es el número de entradas en `off`, no el de copias de gstack. En `~/.claude/plugins/known_marketplaces.json`, los marketplaces `anthropic-agent-skills` y `ui-ux-pro-max-skill` tienen `autoUpdate: true`, y `claude-plugins-official` se actualiza solo por defecto según la documentación, lo que va contra el punto 2 de la política (H5).

`pruebas/test_catalogo.py` comprueba que cada ficha citada existe, que los estados son válidos y que una fila `aprobada` tiene un commit completo de 40 caracteres y el uso aprobado.
