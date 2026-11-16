"""Hook de Claude Code para el traspaso (ADR 0011). Nunca bloquea: sale con 0.

- SessionStart: imprime el informe de inicio como additionalContext.
- SessionEnd, PreCompact, TaskCompleted: guardado automático.
- PostToolUse (Write/Edit): guardado automático solo si se tocó
  tareas/registro.md, docs/estado.md o docs/decisiones/ (tarea completada,
  decisión o bloqueo registrados).
SessionEnd es un intento (presupuesto de tiempo corto; un cierre forzado puede
no ejecutarlo); por eso existen los otros puntos de guardado.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from botops import supervisor, traspaso, vigia_skool  # noqa: E402

_CLAVE = ("tareas/registro.md", "docs/estado.md", "docs/decisiones/")
_GUARDAR = {"SessionEnd": "session_end", "PreCompact": "pre_compact", "TaskCompleted": "task_completed"}


def _toca_clave(ruta: str, raiz: Path) -> bool:
    r = ruta.replace("\\", "/").lower()
    base = str(raiz).replace("\\", "/").lower().rstrip("/") + "/"
    rel = r[len(base):] if r.startswith(base) else r
    return any(rel == c or rel.startswith(c) for c in _CLAVE)


def _supervisor_inicio(raiz: Path, origen: str | None) -> str:
    """Estado de la cola (ADR 0015). Solo informa: podría haber otra sesión con tareas en curso."""
    try:
        return supervisor.Supervisor(raiz).informe_inicio()
    except Exception as e:  # nunca interrumpe el inicio de sesión
        return f"Supervisor: no se pudo leer la cola ({type(e).__name__})"


def _vigia_inicio(raiz: Path, ahora: datetime | None) -> str:
    """Aviso de la revisión semanal de Skool. Solo informa; nunca interrumpe el inicio."""
    try:
        return vigia_skool.aviso_inicio(raiz, ahora.date() if ahora else None)
    except Exception as e:
        return f"Vigia de Skool: no se pudo leer el estado ({type(e).__name__})"


def procesar(evento: dict, raiz: Path, ahora: datetime | None = None, equipo: str | None = None) -> int:
    nombre = evento.get("hook_event_name", "")
    try:
        if nombre == "SessionStart":
            texto = traspaso.informe_inicio(raiz, equipo) + "\n" + _supervisor_inicio(raiz, evento.get("source"))
            aviso = _vigia_inicio(raiz, ahora)
            if aviso:
                texto += "\n" + aviso
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                                     "additionalContext": texto}}))  # ASCII: la consola de Windows no es UTF-8
        elif nombre in _GUARDAR:
            traspaso.auto(raiz, ahora, equipo, _GUARDAR[nombre])
        elif nombre == "PostToolUse":
            ruta = (evento.get("tool_input") or {}).get("file_path", "")
            if ruta and _toca_clave(ruta, raiz):
                traspaso.auto(raiz, ahora, equipo, "registro")
    except Exception as e:  # el traspaso nunca debe interrumpir la sesión
        print(f"[TICDS BotOps] traspaso no guardado: {type(e).__name__}", file=sys.stderr)
    return 0


def main() -> int:
    try:
        evento = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    raiz = Path(os.environ.get("CLAUDE_PROJECT_DIR") or evento.get("cwd") or os.getcwd())
    return procesar(evento, raiz)


if __name__ == "__main__":
    sys.exit(main())
