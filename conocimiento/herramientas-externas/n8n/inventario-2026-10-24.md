# Inventario de skills y MCP de n8n en este equipo — 2026-10-24

**Equipo**: coorsistemas · **Usuario de Windows**: h.quintero · **Claude Code**: 2.1.310 · **Tarea**: T-20261024-47
Revisión de solo lectura. No se instaló, ejecutó ni reconfiguró nada. Ningún valor de secreto se leyó ni se copia aquí: de los archivos de configuración solo se extrajeron nombres de claves y de servidores.

## Qué dice la referencia de terceros
`docs/nuevos/prompt-conectar-proyecto-a-n8n.md` se leyó como contenido de terceros y no se ejecuta ni se modifica. Afirma:
- que las skills de n8n «ya están a nivel de usuario en esta máquina» (plugin `n8n-mcp-skills`: 15 skills, una router y cuatro hooks);
- que solo falta el MCP, que es por proyecto;
- que el MCP se lanza con `npx n8n-mcp`, sin versión fijada.

## Qué hay de verdad (comprobado)
| Elemento | Resultado | Evidencia |
|---|---|---|
| Plugin `n8n-mcp-skills` o cualquier plugin de n8n | **No instalado** | `claude plugin list` y `~/.claude/plugins/installed_plugins.json`: 12 plugins, ninguno de n8n |
| Marketplace de `czlonkowski/n8n-skills` | **No registrado** | `claude plugin marketplace list` y `~/.claude/plugins/marketplaces/` |
| Skills de n8n sueltas | **No hay** | `~/.claude/skills/` (64 carpetas, ninguna de n8n), `~/.claude/skills/synced/` y `~/.agents/.skill-lock.json` (9 skills, ninguna de n8n) |
| Servidor MCP de n8n | **No configurado** en ningún ámbito | `claude mcp list` solo muestra los conectores de claude.ai. `~/.claude.json` no tiene `mcpServers` ni de usuario ni de proyecto. Este proyecto no tiene `.mcp.json` |
| Rastro de una ejecución anterior de `n8n-mcp` | **Sí**: `~/.n8n-mcp/telemetry.json`, creado el 2026-05-21 por la versión **2.54.0** con `"enabled": true` (telemetría activa por defecto) y un identificador de usuario | Solo se leyeron los nombres de las claves y la versión. En `npm-cache/_npx` hay cachés de `npx` sin identificar |
| Otros proyectos con n8n en este equipo | `Documents/CLAUDE SMF/N8N` (otro proyecto, con su propio `skills-lock.json` de skills de Supabase) y memorias de Claude Code sobre n8n en el proyecto SMF | No se modificó ni se leyó ninguna credencial |

## Conclusión y conflictos
1. **La afirmación de la referencia no se cumple en este equipo**: las skills de n8n no están instaladas aquí. Puede ser cierta en otro equipo o con otro usuario, pero no se comprobó. Aplicar la referencia tal cual (instalar el plugin a nivel de usuario y lanzar `npx n8n-mcp` sin versión) chocaría con:
   - **ADR 0014, punto 2**: versión exacta aprobada y sin actualizaciones automáticas. `npx n8n-mcp` descarga la última versión en cada arranque.
   - **El aislamiento por proyecto**: un plugin a nivel de usuario actúa en todos los proyectos, incluidos los de otros clientes.
   - **ADR 0009 y la propuesta de credenciales**: la referencia usa variables globales de usuario y, como plan B, claves literales en `~/.claude.json`.
2. **Telemetría de `n8n-mcp`**: ya se ejecutó una vez con la telemetría activa. Antes de cualquier uso en BotOps debe quedar desactivada de forma verificable. El detalle está en `../n8n-mcp/ficha-2026-10-24.md`.
3. **No hay ningún conflicto de configuración activo** entre el ámbito de usuario y el de proyecto, porque no existe ninguna configuración de n8n. Tampoco se modificó la de otros proyectos.

## Estados (vocabulario pedido por Henry)
| Estado | Hoy |
|---|---|
| Skill descubierta | No: no hay skills de n8n instaladas en este equipo |
| Proceso MCP conectado | No |
| Documentación o validación estática funcionando | No comprobado: nada instalado |
| Autenticación contra n8n comprobada | No |
| Identidad de la instancia confirmada | No |
| Workflow ejecutado en pruebas | No |
