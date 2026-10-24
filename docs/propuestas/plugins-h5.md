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
Archivo reservado a la persona: `.claude/settings.json`. Guarda antes un respaldo en `C:\Users\h.quintero\respaldos-ticds\`.

**Cambio exacto**: añadir esta clave al nivel superior del JSON, junto a `permissions` y `hooks`, sin tocar nada más:
```json
"enabledPlugins": {
  "superpowers@claude-plugins-official": false,
  "superpowers@superpowers-marketplace": false
}
```
La segunda línea cubre la copia duplicada 6.2.0 de otro marketplace, que hoy está desactivada. Efecto: superpowers deja de cargarse y de inyectar instrucciones en las sesiones de **este** repositorio. Sigue instalado, en la misma versión, y activo en tus demás proyectos. Como el archivo se versiona, el cambio también se aplica a quien trabaje en el repositorio.

Alternativa: el mismo bloque en `.claude/settings.local.json`, que solo se aplica a ti y no se versiona. Si quieres esta, la creo yo, porque no está reservada.

**Comprobación**: abre una sesión nueva en este proyecto. El texto de superpowers no debe aparecer al iniciar, y `claude plugin list` lo seguirá mostrando como instalado.

## Parte B — Cambios globales (afectan a todos tus proyectos; se presentan por separado y **no se aplican sin tu confirmación**)
| # | Cambio | Cómo | Efecto global | Versiones |
|---|---|---|---|---|
| B1 | Desactivar la actualización automática de `claude-plugins-official` | `/plugin` → Marketplaces → `claude-plugins-official` → **Disable auto-update** (lo haces tú en una sesión) | Dejan de actualizarse solos superpowers 7.0.0 y los plugins desactivados de ese marketplace (code-review, context7, github, frontend-design, skill-creator, security-guidance, code-simplifier) **en todos los proyectos**. Las actualizaciones pasan a ser manuales (`claude plugin update <plugin>@<marketplace>`) | Se conservan |
| B2 | Lo mismo para `anthropic-agent-skills` (example-skills) | Igual que B1 | Ídem | Se conservan |
| B3 | Lo mismo para `ui-ux-pro-max-skill` | Igual que B1 | Ídem | Se conservan |
| B4 | gstack: sin consultas de versión ni actualización | Crear a mano `~/.gstack/config.yaml` con `update_check: false`, `auto_upgrade: false` y `telemetry: off`, sin ejecutar `gstack-config` | Las skills de gstack dejan de consultar GitHub en todos los proyectos | Se conservan (v1.61.0.0) |

Después de B1 a B3, la comprobación es esta: `~/.claude/plugins/known_marketplaces.json` **y** `extraKnownMarketplaces` de `~/.claude/settings.json` deben mostrar `"autoUpdate": false` (en `extraKnownMarketplaces` solo aparecen hoy `anthropic-agent-skills` y `ui-ux-pro-max-skill`; `claude-plugins-official` se comprueba en `known_marketplaces.json`), porque según la documentación de carga manda primero la clave del archivo de settings, donde hoy hay `true` en dos de ellos. Tras unos días de uso, `lastUpdated` de `installed_plugins.json` no debe haber cambiado.

**Skills sincronizadas desde claude.ai** (`~/.claude/skills/synced/`, también identificadas): se actualizan solas con la cuenta. La única vía documentada para cortarlo, `syncClaudeAiPlugins: false`, retira lo ya sincronizado, de modo que **no conserva las versiones**. Por eso no la propongo; si la quieres, es un cambio global aparte.

**No propuesto** (más amplio de lo pedido; lo menciono para que sepas que existe): la variable `DISABLE_AUTOUPDATER=1` también cortaría las actualizaciones de Claude Code, y desinstalar los plugins desactivados cambiaría lo instalado.

## Respuesta que necesito
- **Parte A**: la aplicas tú en `settings.json`, o me pides la variante `settings.local.json`.
- **Parte B**: confirma B1, B2, B3 y B4, o solo algunos. B1 a B3 los haces tú desde `/plugin`, porque son de tu configuración de usuario. B4 puedo crearlo yo si lo confirmas, ya que es un archivo nuevo de configuración fuera del repositorio.
