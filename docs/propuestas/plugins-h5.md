# Propuesta H5 — superpowers fuera de este proyecto y sin actualizaciones automáticas

**Fecha**: 2026-10-24 · **Decisión**: H5 de Henry («desactivar superpowers solo en este proyecto y deshabilitar las actualizaciones automáticas de las herramientas identificadas; conservar las versiones instaladas; los ajustes globales, por separado y antes de aplicarlos; para archivos reservados, el cambio exacto») · **Estado**: preparada, **nada aplicado** · **Tarea**: T-20261024-29

Fuentes:
- Documentación oficial «Install and manage plugins» (https://code.claude.com/docs/en/plugins/install.md, leída el 2026-10-24). Cubre scopes, `enabledPlugins`, valores por defecto de la actualización automática y cómo desactivarla por marketplace.
- Fichas e inventario de `conocimiento/herramientas-externas/` (`actualizaciones.md`).

Lo que dice la documentación:
- **Scopes**: el scope de proyecto se guarda en `enabledPlugins` de `.claude/settings.json` y el local en `.claude/settings.local.json`. *«the local setting overrides the project setting, and the project setting overrides the user setting»*.
- **Actualización automática por defecto**: está activada en `claude-plugins-official` y los demás marketplaces oficiales, y desactivada en los de terceros. Pero nuestros `anthropic-agent-skills` y `ui-ux-pro-max-skill` tienen `autoUpdate: true` puesto de forma explícita.
- **Cómo desactivarla**: *«run `/plugin` and go to the Marketplaces tab. Select the marketplace, then select Disable auto-update»*.
- Desactivarla no cambia nada de lo instalado: **se conservan las versiones actuales**.

## Parte A — Solo este proyecto (no afecta a otros proyectos)
Archivo reservado a la persona: `.claude/settings.json`. **Para aplicarlo, usa la guía única** `docs/propuestas/guia-manual-h8-h5a.md` (cambio 1: `enabledPlugins` con las dos entradas de superpowers en `false`). Aquí solo se explica el efecto.

Efecto: superpowers deja de cargarse y de inyectar instrucciones en las sesiones de **este** repositorio. Sigue instalado, en la misma versión, y activo en tus demás proyectos. La segunda entrada cubre la copia duplicada 6.2.0 de otro marketplace, que hoy está desactivada. Como el archivo se versiona, el cambio también se aplica a quien trabaje en el repositorio.

Alternativa: el mismo bloque en `.claude/settings.local.json`, que solo se aplica a ti y no se versiona. Si quieres esta, la creo yo, porque no está reservada.

**Comprobación**: la de la guía única. Primero la simulada y después la de carga en una sesión nueva.

## Parte B (H5-B) — Cambios globales: **no aprobados**; detalle exacto para decidir
**Estado (R-07)**: Henry no aprobó H5-B y pidió los nombres exactos. H5-A está autorizado y pendiente de aplicación manual (guía única); no se vuelve a pedir. Nada de esta parte está aplicado.

Datos leídos el 2026-10-24 (solo lectura) de `~/.claude/plugins/installed_plugins.json`, `~/.claude/plugins/known_marketplaces.json` y `~/.claude/settings.json`. Todos los plugins están instalados con scope **user**, sin `projectPath`.

| Plugin | Marketplace exacto (`plugin@marketplace`) | Repositorio del marketplace | Versión | ¿Activado? | `autoUpdate` hoy |
|---|---|---|---|---|---|
| superpowers | `superpowers@claude-plugins-official` | `anthropics/claude-plugins-official` | 7.0.0 | sí | sin clave → por defecto **activada** (marketplace oficial) |
| superpowers (copia) | `superpowers@superpowers-marketplace` | `obra/superpowers-marketplace` | 6.2.0 | no (no figura en `enabledPlugins`) | sin clave → por defecto desactivada (tercero) |
| example-skills | `example-skills@anthropic-agent-skills` | `anthropics/skills` | `dbd4588f9e10` | sí | **`true`** explícito (marketplace oficial de Anthropic: por defecto también se actualizaría, así que B2 necesita `false` explícito; quitar la clave no basta) |
| ui-ux-pro-max | `ui-ux-pro-max@ui-ux-pro-max-skill` | `nextlevelbuilder/ui-ux-pro-max-skill` | 2.15.0 | sí | **`true`** explícito |

| # | Cambio exacto | Cómo | A qué afecta |
|---|---|---|---|
| B1 | Marketplace `claude-plugins-official`: **Disable auto-update** | Tú, en `/plugin` → Marketplaces | **Todos tus proyectos** de este usuario y equipo: superpowers 7.0.0 y los demás plugins de ese marketplace (frontend-design, code-review, context7, skill-creator, code-simplifier, github, security-guidance, todos desactivados) dejan de actualizarse solos. Se actualizan a mano con `claude plugin update <plugin>@claude-plugins-official` |
| B2 | Marketplace `anthropic-agent-skills`: **Disable auto-update** (`autoUpdate: false`) | Igual que B1 | **Todos tus proyectos**: example-skills se queda en `dbd4588f9e10` |
| B3 | Marketplace `ui-ux-pro-max-skill`: **Disable auto-update** (`autoUpdate: false`) | Igual que B1 | **Todos tus proyectos**: ui-ux-pro-max se queda en 2.15.0 |
| B4 | gstack 1.61.0.0: crear `~/.gstack/config.yaml` con **una línea**: `update_check: false` | Archivo nuevo (hoy no existe). No se ejecuta `gstack-config` | **Todos tus proyectos**: hoy 50 skills de `~/.claude/skills/` (review, ship, land-and-deploy, qa, entre otras; scope de usuario) llaman a `gstack-update-check` en su preámbulo, y todas dejan de consultar: `bin/gstack-update-check` termina en su paso 0 sin consultar la versión remota. `auto_upgrade` (ya `false`) y `telemetry` (ya `off`) son los valores por defecto de `bin/gstack-config`, así que no hace falta escribirlos; si quieres dejarlos explícitos, se añaden con esos mismos valores. Reversión: borrar el archivo |

- `superpowers-marketplace` no necesita cambio: no tiene la actualización automática activada y su copia está desactivada.
- `thedotmack` (claude-mem 13.14.0, desactivado) no forma parte de lo pedido; tampoco tiene la actualización automática activada.
- Comprobación tras B1 a B3: `autoUpdate: false` en `known_marketplaces.json` y, para `anthropic-agent-skills` y `ui-ux-pro-max-skill`, también en `extraKnownMarketplaces` de `~/.claude/settings.json`, donde hoy está el `true` explícito. Tras unos días, `lastUpdated` de `installed_plugins.json` no cambia.
- Ningún cambio de B toca el repositorio ni las versiones instaladas.
- **Reversión**: B1 a B3, en `/plugin` → Marketplaces → *Enable auto-update*; B4, borrar `~/.gstack/config.yaml`. La precedencia de `extraKnownMarketplaces` sobre `known_marketplaces.json` sale de la documentación de carga de plugins de Claude Code, citada en la ficha de actualizaciones.

**Skills sincronizadas desde claude.ai** (`~/.claude/skills/synced/`, también identificadas): se actualizan solas con la cuenta. La única vía documentada para cortarlo, `syncClaudeAiPlugins: false`, retira lo ya sincronizado, de modo que **no conserva las versiones**. Por eso no la propongo; si la quieres, es un cambio global aparte.

**No propuesto** (más amplio de lo pedido; lo menciono para que sepas que existe): la variable `DISABLE_AUTOUPDATER=1` también cortaría las actualizaciones de Claude Code, y desinstalar los plugins desactivados cambiaría lo instalado.

## Respuesta que necesito (H5-B)
Confirma B1, B2, B3 y B4, o solo algunos. B1 a B3 los haces tú desde `/plugin`, porque son de tu configuración de usuario. B4 lo creo yo si lo confirmas: es un archivo nuevo fuera del repositorio.
