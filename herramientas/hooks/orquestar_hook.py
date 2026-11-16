"""Hook UserPromptSubmit: si el pedido es crear, diseñar o rediseñar un bot, activa el orquestador.

Pasa el texto del usuario por el router (ADR 0013). Cuando sale el tipo `construir_bot`, añade al
contexto la instrucción de aplicar la skill `construir-bot` con el agente `arquitecto-bot`, para que
el conocimiento de Lucid se use sin que nadie lo recuerde. No bloquea nunca: ante cualquier error
sale sin decir nada y el pedido sigue igual.

Registro en .claude/settings.json (lo añade una persona; los agentes no pueden editar ese archivo):
  "UserPromptSubmit": [{"hooks": [{"type": "command",
      "command": "python \\"$CLAUDE_PROJECT_DIR/herramientas/hooks/orquestar_hook.py\\"", "timeout": 10}]}]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

TIPO = "construir_bot"


def contexto(pedido: str, enrutar=None) -> str:
    """Texto que se añade al contexto, o cadena vacía si el pedido no es construir un bot."""
    if not pedido or not pedido.strip():
        return ""
    if enrutar is None:
        from botops.router import enrutar
    ruta = enrutar(pedido)
    if TIPO not in ruta.tipos:
        return ""
    cliente = ruta.cliente or "sin identificar (pregúntalo una sola vez)"
    return (
        "Orquestador de bots (TICDS BotOps): este pedido es crear, diseñar o rediseñar un bot. "
        f"Cliente: {cliente}. Aplica la skill construir-bot con el agente arquitecto-bot: recorre entero "
        ".claude/skills/construir-bot/mapa-conocimiento.md, cita la fuente de cada decisión, revisa los "
        "riesgos conocidos, deja casos de prueba y pide evaluación independiente. Nivel 1-2: no se toca el "
        f"bot real ni se publica. Ruta del router: accion={ruta.accion}."
    )


def main() -> int:
    try:
        datos = json.load(sys.stdin)
        texto = contexto(str(datos.get("prompt", "")))
    except Exception:
        return 0
    if texto:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": texto}}))  # ASCII: la consola de Windows no es UTF-8
    return 0


if __name__ == "__main__":
    sys.exit(main())
