# Propuesta — n8n en BotOps: primero sin instancia, después conexión de pruebas

**Fecha**: 2026-10-24 · **Estado**: propuesta, **nada instalado ni configurado** · **Tarea**: T-20261024-53
**Bases**:
- `conocimiento/herramientas-externas/n8n/inventario-2026-10-24.md`: en este equipo no hay ni skills ni MCP de n8n.
- `n8n-mcp/ficha-2026-10-24.md` y `n8n-skills/ficha-2026-10-24.md`.
- ADR 0009 (secretos), ADR 0010 (tres entornos), ADR 0014 (herramientas externas).
- **Versión y runtime: `docs/propuestas/n8n-mcp-runtime.md` (revisión R-08) prevalece** sobre lo que aquí dice «2.99.0 o 2.96.2» y «actualizar Node»: propone **una sola versión exacta, 2.99.0**, con un Node portable 24.22.1 que no cambia el global. Pendiente de aprobación; no es una garantía de seguridad.
- E4: el n8n de TICDS está en un VPS, tiene automatizaciones de producción y no hay instalación de pruebas.

La referencia `docs/nuevos/prompt-conectar-proyecto-a-n8n.md` propone una variable distinta por proyecto. **Se conserva esa idea, pero no es aislamiento de seguridad**: evita que un proyecto use por error la instancia de otro, nada más. Cualquier proceso del usuario puede leer cualquier variable. Esta propuesta corrige lo demás:
- `npx n8n-mcp` sin versión;
- variables globales de usuario;
- claves literales como plan B;
- `DISABLED_TOOLS` con solo tres herramientas.

## Etapa 1 — sin instancia (lo único que se propone habilitar ahora)
**Objetivo**: diseñar workflows, consultar la documentación de nodos y validar JSON sintético. Sin URL ni API key.
- **n8n-mcp** en modo A, «solo documentación y validación», **lanzado siempre por el lanzador propio** (ficha §0). El paquete ejecuta `dotenv` sobre el directorio de trabajo, y Claude Code arranca los servidores de `.mcp.json` en la raíz del proyecto, donde está el archivo de variables de BotOps. Por eso el lanzador ya es necesario en la etapa 1: fija una carpeta vacía como directorio de trabajo y entrega un entorno mínimo. La versión se fija al instalar, con al menos 7 días sin avisos nuevos: 2.99.0 si los cumple, si no 2.96.2 (superado: ver `n8n-mcp-runtime.md`). Detalle en la ficha:
  - instalación fijada con lockfile, fuera del repositorio;
  - `N8N_MCP_TELEMETRY_DISABLED=true` y `N8N_MCP_VERSION_CHECK_DISABLED=true`;
  - `N8N_API_URL`, `N8N_API_KEY` y `N8N_MCP_ACCESS_TOKEN` **definidas y vacías**, porque el paquete ejecuta `dotenv` sobre el directorio de trabajo;
  - `DISABLED_TOOLS` con las **21** herramientas `n8n_*`;
  - se arranca desde una carpeta sin archivo de variables;
  - configuración solo de este proyecto.
  
  Antes hay que actualizar Node, porque 24.15 no cumple el mínimo de 2.96.2 y versiones posteriores (superado: Node portable, sin tocar el global).
- **n8n-skills 1.37.1** (commit `e037563e…`): copiar solo las 6 skills mínimas con `LICENSE` y `NOTICES` a `.claude/skills/` de este proyecto. No se instala el plugin de usuario ni sus hooks:
  - la router se inyecta en todas las sesiones y compite con ADR 0013;
  - los hooks de antes y después de `get_node` y `validate_workflow` sí se dispararían con el MCP del modo A. Solo añaden recordatorios, pero son más texto de un tercero en el contexto. Se prescinde de ellos.
- **Qué demuestra y qué no**: que `validate_workflow` o `get_node` respondan sobre un ejemplo demuestra **documentación o validación estática funcionando**. **No** demuestra conexión con nuestra instancia.

## Etapa 2 — conexión a una instancia de **pruebas** (diseño; requiere aprobación aparte)
Solo cuando exista la instancia de pruebas aislada (P22, `conectores/n8n/propuesta-entorno-pruebas.md`). **Producción no se conecta** en nivel 1-2 (AGENTS.md §2.3), tampoco en solo lectura.

### Credenciales
- **Nombres inequívocos por proyecto y entorno**: `BOTOPS_N8N_PRUEBAS_API_URL` y `BOTOPS_N8N_PRUEBAS_API_KEY`. Para producción, en el futuro, `BOTOPS_N8N_PRODUCCION_…`.
  - No se reutilizan las de otros proyectos, como `N8N_KIARA_*` o `N8N_TAROS_*`, ni las genéricas `N8N_API_*`.
  - El nombre evita confusiones; no protege nada.
- **Dónde viven**: en el archivo de variables local de BotOps del computador autorizado (ADR 0009), escritas por la persona y excluidas de Git.
  - **No** como variables globales de usuario de Windows.
  - **No** en `.mcp.json`, `~/.claude.json`, comandos, chats, registros ni archivos versionados.
- **`.mcp.json` no carga el archivo de variables**. Según la documentación de Claude Code, `${VAR}` se expande desde el entorno del proceso de Claude Code. Por eso no se usa `${VAR}` para la clave.
- **Integración con el proveedor de secretos**: el mismo lanzador propio, `herramientas/botops/lanzar_mcp_n8n.py`. Se implementa con pruebas al aprobar la etapa 1, porque ya hace falta para el modo A sin credenciales. En la etapa 2 añade la lectura de credenciales:
  1. comprueba `permitir()` y el entorno pedido, y **rechaza `produccion` en nivel ≤ 2**;
  2. lee **solo** las dos credenciales del entorno pedido **a través de `aislamiento.credencial()`**, la vía de ADR 0009 que impone el prefijo, y no directamente del proveedor;
  3. construye un entorno **mínimo** para el proceso hijo: las variables de sistema imprescindibles, `N8N_API_URL` y `N8N_API_KEY` con esos valores, la telemetría y la comprobación de versión desactivadas y el `DISABLED_TOOLS` del modo de lectura. **No** hereda el resto del entorno;
  4. arranca `node` sobre la instalación fijada con el directorio de trabajo en una carpeta vacía, sin archivo de variables;
  5. nunca imprime ni registra los valores.
  
  `.mcp.json` solo llamaría al lanzador (`python herramientas/botops/lanzar_mcp_n8n.py --entorno pruebas`), sin ninguna credencial.
- **Si algo falla al resolver las credenciales**, se diagnostica: ¿existe la variable en el archivo local? ¿la lee el proveedor? ¿el proceso hijo la recibe? Se usa `/mcp` en la sesión y el mensaje del lanzador, que nombra la clave que falta sin mostrar su valor. **No se pasa a claves literales.**

### Permisos reales
- Según la documentación oficial de n8n, recogida en la ficha, los *scopes* de las API keys solo existen en **Enterprise**. Una key que no es Enterprise tiene **acceso completo a los recursos y capacidades de la cuenta** que la creó.
- La documentación no aclara si el alcance se limita por proyecto. Por eso el límite del lado de n8n depende de:
  - **la cuenta**: usar un usuario de n8n propio para BotOps en la instancia de pruebas, con acceso solo a los proyectos y credenciales de prueba;
  - **la instancia**: pruebas aislada, con credenciales y datos de prueba, sin producción.
- `DISABLED_TOOLS` limita lo que expone el MCP. **No** sustituye esos dos límites, porque es código del tercero (AGENTS.md §2.4).
- **Restricciones para el modo de lectura** (detalle en la ficha):
  - fuera la creación y la modificación (`create`, `update_full`, `update_partial`, que también activa), la ejecución (`test`, `evaluations`, `manage_agents`) y la eliminación (`delete`, versiones, tablas, carpetas);
  - fuera las ejecuciones, que contienen datos personales, y las credenciales;
  - fuera `explore_node_resources`, que usa credenciales contra terceros.
  
  Las herramientas mixtas se quitan enteras, porque `DISABLED_TOOL_OPERATIONS` no las cubre todas.
- **Los bloqueos no se prueban con mutaciones reales**, solo con la lista de herramientas expuesta y eventos simulados.

### Credenciales y aislamiento por cliente (decisión pendiente)
- Una instancia de pruebas con **datos sintéticos** podría usar una credencial común de TICDS (`BOTOPS_N8N_PRUEBAS_*`, como recurso «comun»). Esa excepción al prefijo por cliente se registra como decisión **antes** de implementarla.
- Si la instancia aloja proyectos o datos de clientes, hace falta **una credencial por cliente y entorno**, por ejemplo `MIFUTURO_N8N_PRUEBAS_API_KEY`, leída con `aislamiento.credencial()` y la política de ese cliente. En `permitir()`, la operación sería `lectura_datos` para leer workflows y nunca `escritura_externa` en nivel ≤ 2.
- Como las keys sin scopes de n8n dan acceso a toda la cuenta, la separación real entre clientes la da **la cuenta de n8n**, una por cliente o un proyecto con permisos limitados. El nombre de la variable no la da.

### Condición del modo «lectura de instancia»
- La ficha (§6.2) concluye que limitar la lectura solo con `DISABLED_TOOLS`, que es código del tercero, no cumple AGENTS.md §2.4.
- La etapa 2 solo se habilita con una de dos condiciones:
  - **(a)** una key con scopes de solo lectura, que requiere Enterprise;
  - **(b)** un **conector propio** en `herramientas/botops/` que pase por `politica.py` y llame a los endpoints de lectura de la API de n8n, como el conector de LucidBot, en lugar del MCP del tercero para la instancia.
- Lo recomendado es (b). El MCP del tercero queda solo para el modo A, sin instancia.

## Estados (no se mezclan)
| Estado | Qué lo demuestra |
|---|---|
| Skill descubierta | La skill aparece en la sesión |
| Proceso MCP conectado | `/mcp` o `claude mcp list` lo muestran conectado |
| Documentación o validación estática funcionando | `get_node` o `validate_workflow` responden sobre JSON sintético |
| Autenticación contra n8n comprobada | Una lectura **autenticada** de la instancia de **pruebas** responde con 200 y una key inválida da 401. Por ejemplo, listar workflows con límite 1. **`n8n_health_check` no sirve**: consulta `/healthz` y `/rest/settings` sin enviar la key, así que una key errónea también daría «ok» |
| Identidad de la instancia confirmada | La URL coincide con la de pruebas registrada por Henry **y** aparece un workflow marcador sintético que Henry creó en esa instancia, con su id registrado. `n8n_health_check` no devuelve ningún identificador de instancia |
| Workflow ejecutado en pruebas | Ejecución en la instancia de pruebas con datos sintéticos y evidencia guardada |

## Qué necesita aprobación (ADR 0014)
1. **Etapa 1**: instalar n8n-mcp fijado (versión según `n8n-mcp-runtime.md`) en modo A con el lanzador propio, y copiar 6 skills de n8n-skills 1.37.1 a este proyecto. Además:
   - Node 24.22.1 portable fuera del repositorio (antes: actualizar el Node global; superado);
   - opcionalmente, poner `enabled: false` en `~/.n8n-mcp/telemetry.json`. Es un **cambio global del usuario**: afecta a cualquier otro uso de n8n-mcp en este equipo y se aprueba aparte. La variable del lanzador basta para BotOps.
   
   **No se cambia ningún otro proyecto** ni se crean variables globales.
2. **Etapa 2**, más adelante:
   - la instancia de pruebas (P22) y el usuario o los usuarios de BotOps en ella;
   - la decisión sobre la credencial común o por cliente;
   - la key de pruebas en el archivo local;
   - el conector propio de lectura de la condición (b).
