# CLAUDE.md — Entrada para Claude Code

Las reglas comunes están en AGENTS.md (fuente única); se importan aquí:

@AGENTS.md

## Específico de Claude Code

- **Motor principal**: Claude Code coordina, investiga, desarrolla y ejecuta. Codex está **desactivado** (`motores/codex/README.md`); ninguna función depende de él.
- **Subagentes** en `.claude/agents/` y **skills** en `.claude/skills/`. Catálogo y cuándo activar cada uno: `motores/claude/README.md`. Activa solo los necesarios para la tarea.
- **Concurrencia**: máximo 3-4 subagentes a la vez; nunca dos escribiendo el mismo archivo. Asigna a cada uno archivos de salida distintos.
- **Permisos de herramientas**: `.claude/settings.json` bloquea lectura de secretos y comandos de publicación; el hook `herramientas/hooks/proteger.py` bloquea escrituras cruzadas entre clientes. No los desactives.
- **Scripts de hooks referenciados**: `.claude/settings.json` ejecuta scripts de `herramientas/hooks/` y solo lo edita una persona. Si un script de hook no existe, Claude Code bloquea el prompt del usuario. Por eso:
  - nunca se renombra, mueve ni borra un script referenciado en `.claude/settings.json` (ni en `.mcp.json`);
  - para cambiarle el nombre o la ubicación: 1) crear el archivo nuevo **sin** borrar el viejo; 2) dar al usuario el cambio exacto para `.claude/settings.json` (línea actual → línea nueva); 3) borrar el viejo solo cuando el usuario confirme que actualizó el settings;
  - antes de cerrar cualquier tarea que toque `herramientas/hooks/`, ejecutar `python -m unittest discover -s pruebas -p test_hooks_registrados.py` (unittest en `pruebas/`, convención del proyecto; no hay pytest ni `tests/`).
- **Navegador (Claude in Chrome)**: solo para leer documentación pública o, con autorización, el panel de LucidBot en modo observación. No hacer clic en publicar/guardar/enviar.
- **Hacerlo, no encargarlo** (Henry, 2026-11-20): lo que la política permite (`cli.py permitir …` → PERMITIDO) y Claude puede hacer por la extensión de Chrome o por la API, lo hace Claude y lo informa; no se le pide a Henry. A Henry solo se le deja lo reservado a una persona: editar `politica.json` y `.claude/settings.json`, las decisiones del negocio, escribir desde su número, credenciales y pagos. Lo bloqueado se le entrega como un cambio exacto, listo para pegar, de una sola vez. No relaja la política (`politica.json`, niveles, puertas de publicación). **Panel de LucidBot (Henry, 2026-11-20, cambio expreso de la regla del incidente §7.3):** Claude puede entrar a todos los menús del panel, Ajustes incluido, cuando la tarea lo necesite. Se mantiene la regla de secretos de AGENTS.md §2.6: la Key de la cuenta (Ajustes > General, al final de la página) y cualquier otro secreto no se capturan, no se copian, no se repiten ni se usan; se evita esa pestaña si no hace falta y, si un secreto aparece en pantalla, se deja de capturar esa zona y se avisa a Henry sin el valor.
- **Memoria**: lo que deba persistir del proyecto va a `docs/` o `tareas/`, no solo a la memoria del motor.
- Al terminar una tarea, actualizar `docs/estado.md` y `tareas/registro.md`.
- **Órdenes en lenguaje natural** (ADR 0013): ante un pedido de trabajo, ejecutar `python herramientas/botops/cli.py router "<pedido>"` y seguir su `accion`. Con `ejecutar`, se hace sin pedir otra confirmación, aunque sea largo; con `preguntar`, una sola pregunta; con `bloqueado`, se informa. Para tareas complejas se delega en `director` con la ruta. `requiere_aprobacion` solo se prepara y nunca se ejecuta.
- **Orquestador de bots**: todo pedido de crear, diseñar, rediseñar u orquestar el bot de un cliente (de cualquier cliente) se hace con la skill `construir-bot` y el agente `arquitecto-bot`, aplicando el conocimiento de Lucid, sin esperar a que se recuerde. El router lo marca como tipo `construir_bot` y el hook `herramientas/hooks/orquestar_hook.py` lo añade al contexto.
- **Supervisor por rondas** (ADR 0015): el trabajo se registra en la cola (`python herramientas/botops/cli.py supervisor …`). Se ejecutan las tareas listas, se continúa con lo independiente cuando algo se bloquea y, al cerrar la ronda (10 tareas o 60 min), se presenta un único resumen con las decisiones H. Las respuestas de Henry se registran con `supervisor responder`. Una ronda nueva solo empieza con su autorización («continúa»); el silencio nunca es aprobación.
- **Traspaso** (ADR 0011): guardar con `/traspaso` al completar una tarea, registrar una decisión importante o encontrar un bloqueo. Al iniciar sesión, leer el último traspaso y comprobar Git y los archivos antes de continuar (`python herramientas/botops/cli.py traspaso inicio`). Guardar no equivale a sincronizar con GitHub.
