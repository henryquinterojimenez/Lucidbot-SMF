# Motor: Codex — DESACTIVADO

Estado: **integración futura, no instalada.** Ninguna función del proyecto depende de Codex.

## Qué podrá hacer (cuando se active)
- Implementación de tareas acotadas o revisión independiente de lo hecho por Claude.
- Recibirá tareas en el formato de `docs/contrato-tareas.md` (`motor: codex`).

## Qué ya es compatible
- `AGENTS.md`: reglas comunes (Codex lo lee de forma nativa).
- Código, pruebas (`python -m unittest discover -s pruebas`) y validaciones: independientes del motor.

## Qué NO es compatible automáticamente
- `.claude/agents/` y `.claude/skills/`: formato propio de Claude Code. Si se necesitan en Codex, se traducen a su formato en `motores/codex/` sin cambiar las reglas comunes.
- El hook `herramientas/hooks/proteger.py` está conectado solo a Claude Code. Codex necesitará su propio mecanismo (sandbox/aprobaciones). **La barrera real sigue siendo el conector con política** (`herramientas/botops/`).

## Para activarlo (futuro)
1. Decisión registrada en `docs/decisiones/`.
2. Instalar y configurar con permisos mínimos (sin red de escritura).
3. Ejecutar una tarea de prueba con el contrato y verificar que respeta `archivos_autorizados`.
