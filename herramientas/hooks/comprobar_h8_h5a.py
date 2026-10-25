"""Comprobación SIMULADA de H8 y H5-A (docs/propuestas/guia-manual-h8-h5a.md).

Solo lee .claude/settings.json y pasa eventos inventados a proteger.evaluar(): no llama a ningún
conector ni ejecuta ninguna herramienta real. Lo que no puede comprobar (que Claude Code cargue la
configuración en una sesión nueva) lo informa aparte.

Uso: python herramientas/hooks/comprobar_h8_h5a.py
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proteger import evaluar  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
DENY_H8 = [
    "mcp__claude_ai_Gmail__" + n for n in ("forward", "reply", "create_draft", "update_draft", "delete_draft",
                                            "trash_message", "trash_thread", "delete_label")
] + [
    "mcp__claude_ai_Google_Drive__" + n for n in ("create_file", "update_file", "copy_file", "share_file", "trash_file")
] + [
    "mcp__claude_ai_Google_Sheets__" + n for n in ("append_values", "update_values", "batch_clear_values",
                                                   "update_formulas", "update_spreadsheet",
                                                   "copy_sheet_to_another_spreadsheet")
]
MATCHER_H8 = ("mcp__claude_ai_Gmail__.*", "mcp__claude_ai_Google_Drive__.*", "mcp__claude_ai_Google_Sheets__.*")
PLUGINS_H5A = ("superpowers@claude-plugins-official", "superpowers@superpowers-marketplace")


def comprobar_configuracion(settings: dict) -> dict:
    deny = set((settings.get("permissions") or {}).get("deny") or [])
    matchers = [h.get("matcher", "") for h in (settings.get("hooks") or {}).get("PreToolUse") or []
                if any("proteger.py" in x.get("command", "") for x in h.get("hooks") or [])]
    plugins = settings.get("enabledPlugins") or {}
    return {
        "H8 deny": [n for n in DENY_H8 if n not in deny] or "completo",
        "H8 send_message fuera de deny (a propósito)": "mcp__claude_ai_Gmail__send_message" not in deny,
        "H8 matcher del hook": "completo" if matchers and all(p in matchers[0] for p in MATCHER_H8)
                               else "falta ampliar el matcher",
        "H5-A enabledPlugins": [p for p in PLUGINS_H5A if plugins.get(p) is not False] or "completo",
    }


def comprobar_hook(raiz: str) -> dict:
    """Eventos inventados: el hook debe bloquear escrituras y envíos, y dejar pasar lecturas."""
    antes = os.environ.pop("BOTOPS_AVISO_DESTINO", None)
    try:
        casos = {
            "Drive trash_file": evaluar({"tool_name": "mcp__claude_ai_Google_Drive__trash_file",
                                         "tool_input": {"fileId": "id-inventado"}}, raiz),
            "Gmail send_message": evaluar({"tool_name": "mcp__claude_ai_Gmail__send_message",
                                           "tool_input": {"to": ["x@ejemplo.test"], "subject": "x", "body": "x"}}, raiz),
            "Sheets insert_dimension": evaluar({"tool_name": "mcp__claude_ai_Google_Sheets__insert_dimension",
                                                "tool_input": {}}, raiz),
            "Drive read_file_content (lectura)": evaluar({"tool_name": "mcp__claude_ai_Google_Drive__read_file_content",
                                                         "tool_input": {}}, raiz),
        }
    finally:
        if antes is not None:
            os.environ["BOTOPS_AVISO_DESTINO"] = antes
    esperado = {"Drive read_file_content (lectura)": None}
    return {k: ("OK" if (v is None) == (k in esperado) else f"INESPERADO: {v}") for k, v in casos.items()}


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    settings = json.loads((RAIZ / ".claude" / "settings.json").read_text(encoding="utf-8"))
    print("1. Configuración (lectura de .claude/settings.json):")
    for k, v in comprobar_configuracion(settings).items():
        print(f"   - {k}: {v}")
    print("2. Hook con eventos SIMULADOS (no se llama a ningún conector):")
    for k, v in comprobar_hook(str(RAIZ)).items():
        print(f"   - {k}: {v}")
    print("3. No comprobable desde aquí: que Claude Code cargue la configuración y aplique «deny» y el")
    print("   «matcher» en una sesión nueva. Se confirma al abrir una sesión nueva: el texto de superpowers")
    print("   no debe aparecer al iniciar. No se prueban los bloqueos invocando herramientas reales.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
