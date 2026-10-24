# Actualizaciones de plugins y skills de usuario (estado 2026-10-24)

Tarea T-20261024-17. Revisión estática y de solo lectura de `~/.claude/plugins/installed_plugins.json`, `~/.claude/plugins/known_marketplaces.json`, los clones de `~/.claude/plugins/marketplaces/`, la caché, `~/.claude/skills/` y las claves `enabledPlugins`, `extraKnownMarketplaces`, `skillOverrides` y `hooks` de `~/.claude/settings.json` (no se leyó `env`). También `claude plugin list` y `claude plugin marketplace list`. **No se cambió ninguna configuración.** Política: `README.md` (ADR 0014).

Leyenda: **[C]** verificado en archivos · **[D]** documentación, no verificada en esta revisión.

## Marketplaces

| Marketplace | Repositorio | `autoUpdate` | Última actualización del marketplace | Evidencia |
|---|---|---|---|---|
| `claude-plugins-official` | `anthropics/claude-plugins-official` | sin clave → **activa por defecto** (marketplace oficial) [D]; confirmado por el efecto: actualizó plugins el 2026-10-23 y el 2026-10-24 [C] | 2026-10-24 06:14 | `known_marketplaces.json`, `installed_plugins.json` [C] |
| `anthropic-agent-skills` | `anthropics/skills` | **`true`** (en `known_marketplaces.json` y en `extraKnownMarketplaces` de usuario) [C] | 2026-10-24 06:14 | [C] |
| `ui-ux-pro-max-skill` | `nextlevelbuilder/ui-ux-pro-max-skill` | **`true`** (ídem) [C] | 2026-10-24 06:14 | [C] |
| `thedotmack` | `thedotmack/claude-mem` | sin clave → desactivada por defecto (tercero) [D]; confirmado: sin cambios desde 2026-08-10 [C] | 2026-08-10 | [C] |
| `superpowers-marketplace` | `obra/superpowers-marketplace` | sin clave → desactivada por defecto [D]; sin cambios desde 2026-08-10 [C] | 2026-08-10 | [C] |
| `anthropic-plugin-directory` | integrado («Built in») | no aplica; ningún plugin instalado desde él | — | `claude plugin marketplace list` [C] |

## Plugins y skills instalados

Fechas en UTC (`installed_plugins.json`). «Se actualiza solo» = sin intervención de la persona.

| Elemento | Origen | Estado | Versión instalada | Instalado | Última actualización | Mecanismo | ¿Se actualiza solo? | Riesgo residual / evidencia |
|---|---|---|---|---|---|---|---|---|
| superpowers@claude-plugins-official | obra/superpowers vía marketplace oficial | **activo** | 7.0.0 · `bb92a777…` | 2026-08-10 | 2026-10-19 | `autoUpdate` del marketplace oficial | **Sí** | Ficha `superpowers/ficha-2026-10-24.md` (H2) [C] |
| example-skills@anthropic-agent-skills | anthropics/skills | **activo** | `dbd4588f9e10` · `dbd4588f…3d44` | 2026-08-05 | 2026-10-19 | `autoUpdate: true` | **Sí** | Ficha `example-skills/ficha-2026-10-24.md` [C] |
| ui-ux-pro-max@ui-ux-pro-max-skill | nextlevelbuilder (tercero) | **activo** | 2.15.0 · `56ea9cf1…` | 2026-08-10 | 2026-10-19 | `autoUpdate: true` | **Sí** (el clon del marketplace ya está en un commit del 2026-10-23) | Ficha `ui-ux-pro-max/ficha-2026-10-24.md` [C] |
| frontend-design@claude-plugins-official | Anthropic | desactivado | `58267944f921` | 2026-08-10 | **2026-10-24** | marketplace oficial | **Sí, aunque está desactivado** | Se reactiva con la versión nueva sin revisión. Sin ficha [C] |
| code-review@claude-plugins-official | Anthropic | desactivado | `58267944f921` | 2026-08-10 | **2026-10-24** | marketplace oficial | **Sí, aunque está desactivado** | Ídem [C] |
| context7@claude-plugins-official | Upstash (servidor MCP externo) [D] | desactivado | `58267944f921` | 2026-08-10 | **2026-10-24** | marketplace oficial | **Sí, aunque está desactivado** | Si se activa, envía consultas a un servicio externo [D]. Sin ficha |
| github@claude-plugins-official | GitHub (servidor MCP) [D] | desactivado | `58267944f921` | 2026-08-10 | **2026-10-24** | marketplace oficial | **Sí, aunque está desactivado** | Si se activa, acceso a GitHub con token: escrituras externas. Sin ficha |
| skill-creator@claude-plugins-official | Anthropic | desactivado | `58267944f921` | 2026-08-10 | **2026-10-24** | marketplace oficial | **Sí, aunque está desactivado** | Sin ficha [C] |
| security-guidance@claude-plugins-official | Anthropic | desactivado | 2.0.16 · `465f0934…` | 2026-08-10 | **2026-10-23** | marketplace oficial | **Sí, aunque está desactivado** | Incluye hooks [D]; sin ficha. Versiones 2.0.8 y 2.0.14 en caché [C] |
| code-simplifier@claude-plugins-official | Anthropic | desactivado | 1.0.0 | 2026-08-10 | 2026-08-10 | marketplace oficial | Sí en principio; sin versión nueva publicada [C] | Sin `gitCommitSha` registrado [C] |
| claude-mem@thedotmack | thedotmack/claude-mem (tercero) | desactivado | 13.14.0 · `4702c337…` | 2026-08-10 | 2026-08-10 | marketplace sin `autoUpdate` | No [C] | Plugin de memoria con hooks y almacenamiento de transcripciones [D, no revisado]; riesgo si se reactiva. Sin ficha |
| superpowers@superpowers-marketplace | obra (tercero) | desactivado | 6.2.0 · `44c9b2d6…` | 2026-08-10 | 2026-08-10 | marketplace sin `autoUpdate` | No [C] | Duplicado de superpowers; inyectaría otro arranque si se activa |
| gstack (56 de 64 carpetas de `~/.claude/skills/`) | garrytan/gstack (clon Git) | 7 activas (`careful`, `freeze`, `guard`, `unfreeze`, `review`, `ship`, `land-and-deploy`), resto `off` en `skillOverrides` | 1.61.0.0 · `94993f74…` | 2026-08-05 (clon) | 2026-08-10 (`git pull --ff-only` + `setup`) | Script propio: `gstack-update-check` en el preámbulo de cada skill + `/gstack-upgrade` (`git reset --hard origin/main` + `./setup`); `auto_upgrade` | **No por defecto** (`auto_upgrade: false`, no hay `~/.gstack/config.yaml`); avisa y ofrece actualizar al invocar `review`/`ship`/`land-and-deploy` | Ficha `gstack/ficha-2026-10-24.md` [C] |
| 9 skills de animación/diseño (`animate`, `apple-design`, `emil-design-eng`…) | Desconocido | `off` en `skillOverrides` | sin versión | 2026-08-05 | 2026-08-05 | Ninguno (copia manual) | No | Sin procedencia ni licencia; ver ficha de gstack §4.4 [C] |
| `~/.claude/skills/synced/` (skills de la cuenta claude.ai) | Cuenta de claude.ai | activas (`anthropic-skills:*`) | — | 2026-09-16 | 2026-10-24 17:31 (`.last-complete-round`) | Sincronización de la cuenta | **Sí** | Fuera del alcance de esta tarea; no se pueden fijar desde marketplaces. Pendiente de revisar |

Observación sobre `skillOverrides` [C]: en `~/.claude/settings.json` hay 80 entradas en `"off"` con nombres sin prefijo. Para las skills de `~/.claude/skills/` funcionan (en la sesión solo aparecen las 7 de gstack no apagadas), pero **no afectan a las skills de plugins**: `example-skills:*` y `ui-ux-pro-max:*` siguen disponibles aunque sus nombres figuren en `"off"`.

## Cómo cumplir ADR 0014 punto 2 (sin actualizaciones automáticas)

Cambios posibles, **no aplicados**. Los aplica la persona (son configuración de usuario fuera del repositorio; ningún agente debe tocarlos). Tras cada cambio, abrir una sesión nueva y comprobar con los criterios de verificación del final.

| # | Archivo / vía | Cambio | Efecto | Evidencia |
|---|---|---|---|---|
| 1 | `~/.claude/settings.json` → `extraKnownMarketplaces` | En `anthropic-agent-skills` y `ui-ux-pro-max-skill`, cambiar `"autoUpdate": true` por `"autoUpdate": false` (o quitar la clave: los marketplaces de terceros quedan desactivados por defecto [D]) | Estos dos marketplaces y sus plugins dejan de actualizarse al arrancar | clave actual [C]; comportamiento [D] |
| 2 | `/plugin` → pestaña Marketplaces → `claude-plugins-official` → desactivar autoactualización (o añadir `claude-plugins-official` a `extraKnownMarketplaces` con `"autoUpdate": false`) | Fijar el marketplace oficial | Deja de actualizar superpowers y los seis plugins desactivados. La vía por `extraKnownMarketplaces` para un marketplace oficial reservado no está verificada; preferir el menú `/plugin` y comprobar que aparece `"autoUpdate": false` en `known_marketplaces.json` | [D] |
| 3 | Variable de entorno `DISABLE_AUTOUPDATER=1` (en el entorno del sistema o en `env` de `~/.claude/settings.json`) | Corte general | Desactiva la autoactualización **de Claude Code y de todos los plugins** [D]. Efecto secundario: las versiones de Claude Code también pasan a ser manuales (coherente con ADR 0014, pero hay que planificar las actualizaciones de seguridad). `FORCE_AUTOUPDATE_PLUGINS=1` revertiría solo la parte de plugins [D]: no usarla | [D] |
| 4 | `claude plugin uninstall <plugin>@<marketplace>` para los 9 desactivados que no se usan | Reducir superficie | Evita que plugins desactivados se sigan actualizando en caché y se reactiven en una versión no revisada | fechas de `installed_plugins.json` [C] |
| 5 | `~/.gstack/config.yaml` (crearlo a mano; **no** con `gstack-config`, que es ejecutar código del paquete) con `update_check: false`, `auto_upgrade: false`, `telemetry: off` | Fijar gstack | Sin consultas de versión a GitHub ni ofertas de actualización; asegura que nunca se active la actualización silenciosa | formato y claves en `bin/gstack-config:18,34-41,118-120` [C] |
| 6 | `~/.claude/settings.json` → `skillOverrides`: añadir `"ship": "off"`, `"land-and-deploy": "off"`, `"review": "off"` | Apagar las skills activas que ejecutan el comprobador de versiones y hacen commit/push/PR | Elimina el disparador de `gstack-upgrade` y los flujos de publicación | formato existente [C] |
| 7 | `.claude/settings.json` **del proyecto** → `enabledPlugins` con `false` para `superpowers@claude-plugins-official`, `example-skills@anthropic-agent-skills`, `ui-ux-pro-max@ui-ux-pro-max-skill` | Aislar el proyecto | Las versiones no revisadas no actúan en TICDS BotOps aunque sigan actualizándose en otros proyectos. No evita la actualización en sí (eso son 1-3) | [D: la configuración de proyecto prevalece] |

Recomendación mínima: **1 + 2 (o 3) + 5**, y 7 para este repositorio. Para cada plugin que se quiera mantener: ficha, versión exacta aprobada por Henry y actualización solo manual (`claude plugin update <plugin>` tras revisar el diff y ejecutar pruebas) [D sobre el comando].

**Verificación tras aplicar**: `known_marketplaces.json` con `"autoUpdate": false` (o sin clave) en todos; `lastUpdated` de `installed_plugins.json` sin cambios durante una semana de uso; `~/.gstack/last-update-check` no aparece al usar gstack; `claude plugin list` muestra las mismas versiones.

### Sobre la documentación oficial de Claude Code
Lo marcado [D] procede de lo que recuerda el revisor de la documentación de plugins y marketplaces de Claude Code («Configure auto-updates»): los marketplaces oficiales de Anthropic tienen la autoactualización activada por defecto y los de terceros desactivada; se cambia por marketplace desde `/plugin`; `DISABLE_AUTOUPDATER` desactiva todas las actualizaciones automáticas (Claude Code y plugins) y `FORCE_AUTOUPDATE_PLUGINS` reactiva solo las de plugins. **No se verificó en línea en esta revisión** (sin red). Los datos locales son coherentes con ello: el marketplace oficial se actualiza sin clave `autoUpdate` y los de terceros sin clave no se actualizan. Pendiente: confirmarlo leyendo la página oficial.
