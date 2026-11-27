"""Puente: .claude/settings.json (copia local del 2026-11-17) apunta a orquestar_bot.py,
pero el hook real es orquestar_hook.py. Este archivo solo delega en él para que Claude Code
no bloquee el prompt. Borrar cuando settings.json vuelva a apuntar a orquestar_hook.py.
"""
import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    runpy.run_path(str(Path(__file__).resolve().parent / "orquestar_hook.py"), run_name="__main__")
except SystemExit as e:
    sys.exit(e.code or 0)
except Exception:
    sys.exit(0)  # nunca bloquear el prompt
