# CLAUDE.md — Entrada para Claude Code

Las reglas comunes están en AGENTS.md (fuente única); se importan aquí:

@AGENTS.md

## Específico de Claude Code

- **Motor principal**: Claude Code coordina, investiga, desarrolla y ejecuta. Codex está **desactivado** (`motores/codex/README.md`); ninguna función depende de él.
- **Subagentes** en `.claude/agents/` y **skills** en `.claude/skills/`. Catálogo y cuándo activar cada uno: `motores/claude/README.md`. Activa solo los necesarios para la tarea.
- **Concurrencia**: máximo 3-4 subagentes a la vez; nunca dos escribiendo el mismo archivo. Asigna a cada uno archivos de salida distintos.
- **Permisos de herramientas**: `.claude/settings.json` bloquea lectura de secretos y comandos de publicación; el hook `herramientas/hooks/proteger.py` bloquea escrituras cruzadas entre clientes. No los desactives.
- **Navegador (Claude in Chrome)**: solo para leer documentación pública o, con autorización, el panel de LucidBot en modo observación. No hacer clic en publicar/guardar/enviar.
- **Memoria**: lo que deba persistir del proyecto va a `docs/` o `tareas/`, no solo a la memoria del motor.
- Al terminar una tarea, actualizar `docs/estado.md` y `tareas/registro.md`.
- **Órdenes en lenguaje natural** (ADR 0013): ante un pedido de trabajo, ejecutar `python herramientas/botops/cli.py router "<pedido>"` y seguir su `accion`. Con `ejecutar`, se hace sin pedir otra confirmación, aunque sea largo; con `preguntar`, una sola pregunta; con `bloqueado`, se informa. Para tareas complejas se delega en `director` con la ruta. `requiere_aprobacion` solo se prepara y nunca se ejecuta.
- **Supervisor por rondas** (ADR 0015): el trabajo se registra en la cola (`python herramientas/botops/cli.py supervisor …`). Se ejecutan las tareas listas, se continúa con lo independiente cuando algo se bloquea y, al cerrar la ronda (10 tareas o 60 min), se presenta un único resumen con las decisiones H. Las respuestas de Henry se registran con `supervisor responder`. Una ronda nueva solo empieza con su autorización («continúa»); el silencio nunca es aprobación.
- **Traspaso** (ADR 0011): guardar con `/traspaso` al completar una tarea, registrar una decisión importante o encontrar un bloqueo. Al iniciar sesión, leer el último traspaso y comprobar Git y los archivos antes de continuar (`python herramientas/botops/cli.py traspaso inicio`). Guardar no equivale a sincronizar con GitHub.
