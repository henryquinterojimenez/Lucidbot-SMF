"""Hook PreToolUse de Claude Code: barrera local adicional a la política.

Bloquea (exit 2, motivo en stderr):
  1. Editar clientes/<id>/politica.json o .claude/settings.json (solo personas),
     o el estado del supervisor (solo mediante cli.py supervisor, ADR 0015).
  2. Escribir en la carpeta de otro cliente cuando hay cliente activo
     (variable BOTOPS_CLIENTE o archivo .claude/cliente-activo).
  3. Comandos de shell que publican o escriben fuera: git push, y peticiones
     HTTP con método de escritura hacia lucidbot.co.
  5. Conectores de claude.ai (Gmail, Drive, Sheets): herramientas que envían,
     comparten, crean, modifican o borran. Solo se admite un aviso de ronda por
     Gmail con condiciones estrictas (ADR 0015, H2). Actúa únicamente si
     .claude/settings.json dirige estas herramientas al hook (propuesta H8).
  4. Comandos de shell que mencionan archivos de secretos (.env y variantes,
     secretos/, privado/). Solo se permite la plantilla exacta .env.example y,
     por FP-1, un grep simple que nombra un secreto solo en su patrón y lee
     archivos explícitos que no lo son (_grep_solo_patron).
  6. Comandos de shell que nombran las decisiones de la persona sobre avisos
     (P32): conciliar-aviso, reenviar-aviso, confirmar-recepcion o sus métodos
     (conciliar_aviso…), en cualquier posición y tras quitar comillas, escapes y
     acentos graves. Solo pasa un grep simple en Bash (_grep_solo_patron). Las
     ejecuta Henry. Es coincidencia de texto y control de procedimiento, no
     verificación de identidad. No ve: código escrito antes en un archivo y
     ejecutado después; nombres construidos por partes en la propia shell
     (variables partidas, $(printf …), llaves, $'\x2d', base64 o rev en una
     tubería, concatenación en PowerShell) ni dentro de un intérprete.

"git push" dentro de texto citado o de un heredoc que escribe a un archivo no
bloquea, salvo que el comando invoque un intérprete que podría ejecutarlo.

Las reglas de shell son coincidencia de texto: complementan, no sustituyen,
los límites del conector (herramientas/botops/).
"""
from __future__ import annotations

import json
import os
import re
import shlex
import sys
from pathlib import Path

_ESCRITURA = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
# Conectores de claude.ai (nombres reales, 2026-10-24). Lista blanca: solo pasan las herramientas de
# lectura conocidas; cualquier otra, incluida una que el conector añada en el futuro, se bloquea.
_CONECTORES = ("mcp__claude_ai_Gmail__", "mcp__claude_ai_Google_Drive__", "mcp__claude_ai_Google_Sheets__")
_CONECTORES_LECTURA = {
    "mcp__claude_ai_Gmail__" + n for n in (
        "get_message", "get_thread", "get_draft", "list_drafts", "list_labels", "search_threads")
} | {
    "mcp__claude_ai_Google_Drive__" + n for n in (
        "get_file_metadata", "get_file_permissions", "list_recent_files", "read_file_content",
        "download_file_content", "search_files")
} | {
    "mcp__claude_ai_Google_Sheets__" + n for n in ("get_spreadsheet", "get_values")
}
_CAMPOS_AVISO = {"to", "subject", "body"}  # todo lo demás (cc, htmlBody, adjuntos, from…) se rechaza
_ASUNTO_AVISO = re.compile(r"^\[TICDS BotOps\] Ronda (R-\d{8}-\d{2}):")
_SHELL = {"Bash", "PowerShell"}
_HTTP_ESCRITURA = re.compile(r"(?i)(-X\s*|--request\s+|-Method\s+)(POST|PUT|PATCH|DELETE)\b|\s(-d|--data\S*|-Body)\s")
_LUCIDBOT = re.compile(r"(?i)lucidbot\.co")
# git push, también con opciones globales antes (git -C repo push, git -c k=v push).
_GIT_PUSH = re.compile(r"(?i)\bgit(?:\s+-[cC]\s+\S+|\s+--?[\w-]+(?:=\S+)?)*\s+push\b")
# $(…), `…` y <(…) ejecutan aunque estén entre comillas o en un heredoc sin comillas.
_SUSTITUCION = re.compile(r"\$\(|`|<\(")
# Cualquier .env o variante (.env.local, .env.backup…) en cualquier carpeta; solo
# la plantilla exacta .env.example queda permitida (ADR 0009, P23).
_ENV = re.compile(r"(?i)(?:^|[\s/\\'\"=:<>|;(&`])\.env((?:\.[\w-]+)*)")
_CARPETAS_SECRETAS = re.compile(
    r"(?i)(?:^|[\s/\\'\"])(secretos|privado)[/\\]"
    r"|\b(?:cd|pushd|set-location|sl)\s+['\"]?(?:\S*[/\\])?(?:secretos|privado)\b")
# Si el comando invoca un intérprete, el texto citado puede ejecutarse: no se omite.
_INTERPRETE = re.compile(
    r"(?i)\b(bash|sh|zsh|eval|exec|source|pwsh|powershell|cmd|python3?|py|node|perl|ruby"
    r"|invoke-expression|iex|start-process|xargs)\b")
# Heredoc que solo escribe a un archivo: cat/tee con redirección, sin intérprete.
# Se quita solo el cuerpo; la cabecera (p. ej. "| bash") se conserva para revisarla.
_HEREDOC = re.compile(r"(<<-?\s*(['\"]?)(\w+)\2[^\n]*)\n.*?\n\s*\3\s*(?:\n|$)", re.S)
_CITADO = re.compile(r"'[^']*'|\"(?:[^\"\\]|\\.)*\"")
# P32: decisiones sobre avisos que solo toma la persona. Se busca el NOMBRE en cualquier parte del
# comando (las opciones de argparse pueden ir antes de la acción) después de quitar comillas, escapes y
# acentos graves, que la shell elimina al ejecutar. Sin excepción para texto citado: un intérprete
# podría ejecutarlo.
_DECISION_PERSONA = re.compile(r"(?i)(?:conciliar|reenviar)[-_]aviso|confirmar[-_]recepcion")
_QUITAR_SHELL = re.compile(r"[\"'`\\^]")


def _sin_texto_citado(cmd: str) -> str:
    """Quita heredocs y cadenas citadas cuando no hay intérprete que pueda ejecutarlas."""
    if _SUSTITUCION.search(cmd):
        return cmd
    sin_heredoc = _HEREDOC.sub(r"\1 ", cmd)
    if _INTERPRETE.search(sin_heredoc):
        return cmd
    return _CITADO.sub(" ", sin_heredoc)


def _menciona_secretos(cmd: str) -> bool:
    if _CARPETAS_SECRETAS.search(cmd):
        return True
    return any(m.group(1).lower() != ".example" for m in _ENV.finditer(cmd))


# FP-1 (R-20261025-01): un grep simple cuyo único contacto con los secretos es el TEXTO de su patrón.
# No es una excepción para intérpretes ni scripts: solo grep, solo en Bash, sin tubería, redirección,
# encadenado, comentario, variable ni sustitución; sin lectura recursiva ni patrones desde archivo; y
# cada archivo que lee es una ruta explícita, sin comodines, que no menciona secretos.
_GREP_LETRAS = set("nisEFGwxclLHhovqTZ")
_GREP_NUMERICAS = re.compile(r"^-[ABCm]\d+$")
_GREP_PROHIBIDO_EN_COMANDO = re.compile(r"[\n\r#$`]")
_COMODINES = re.compile(r"[*?\[\]{}~]")


def _expande_fuera_de_comillas(cmd: str) -> bool:
    """True si bash podría expandir algo (comodines, llaves, ~) en una palabra sin comillas. Sigue las
    reglas de comillas de bash: dentro de '…' nada se interpreta; dentro de "…" y fuera de comillas, la
    barra invertida protege el carácter siguiente."""
    comilla, i = None, 0
    while i < len(cmd):
        c = cmd[i]
        if comilla == "'":
            comilla = None if c == "'" else comilla
        elif c == "\\":
            i += 1  # el carácter siguiente queda protegido
        elif comilla == '"':
            comilla = None if c == '"' else comilla
        elif c in "'\"":
            comilla = c
        elif _COMODINES.match(c):
            return True
        i += 1
    return comilla is not None  # comillas sin cerrar: no se analiza


def _grep_solo_patron(cmd: str, exigir_secreto: bool = True) -> bool:
    """grep simple que solo lee archivos explícitos. Con exigir_secreto (FP-1), además su patrón nombra un
    secreto; sin él (P32), basta con que sea un grep simple: grep no ejecuta lo que busca."""
    if _GREP_PROHIBIDO_EN_COMANDO.search(cmd) or _expande_fuera_de_comillas(cmd):
        return False
    lexer = shlex.shlex(cmd, posix=True, punctuation_chars=True)
    lexer.whitespace_split, lexer.commenters = True, ""
    try:
        partes = list(lexer)
    except ValueError:  # comillas sin cerrar
        return False
    if not partes or partes[0] != "grep" or any(p and set(p) <= set("();<>|&") for p in partes):
        return False
    patrones, operandos, i, solo_operandos = [], [], 1, False
    while i < len(partes):
        p = partes[i]
        if solo_operandos or not p.startswith("-") or p == "-":
            operandos.append(p)
        elif p == "--":
            solo_operandos = True
        elif p in ("-e", "-A", "-B", "-C", "-m"):
            if i + 1 >= len(partes):
                return False
            valor = partes[i + 1]
            if p == "-e":
                patrones.append(valor)
            elif not valor.isdigit():
                return False
            i += 1
        elif _GREP_NUMERICAS.match(p) or (not p.startswith("--") and set(p[1:]) <= _GREP_LETRAS):
            pass
        else:
            return False  # cualquier otra opción (-r, -R, -d, -f, --include…) no entra en FP-1
        i += 1
    if not patrones:
        if not operandos:
            return False
        patrones.append(operandos.pop(0))
    if not operandos:
        return False  # sin archivos, grep leería la entrada estándar: no hay nada que buscar
    for archivo in operandos:
        if archivo == "-" or _COMODINES.search(archivo) or _menciona_secretos(" " + archivo):
            return False
    return not exigir_secreto or any(_menciona_secretos(" " + p) for p in patrones)


def _norm(ruta: str) -> str:
    return ruta.replace("\\", "/").lower()


def _relativa(ruta: str, raiz: str) -> str:
    r, base = _norm(ruta), _norm(raiz).rstrip("/") + "/"
    # Git Bash puede entregar /c/... y Windows C:/...
    for prefijo in (base, re.sub(r"^([a-z]):/", r"/\1/", base)):
        if r.startswith(prefijo):
            return r[len(prefijo):]
    return r


def cliente_activo(raiz: str) -> str | None:
    valor = os.environ.get("BOTOPS_CLIENTE")
    if not valor:
        archivo = Path(raiz) / ".claude" / "cliente-activo"
        if archivo.is_file():
            valor = archivo.read_text(encoding="utf-8").strip()
    return valor.lower() if valor else None


def _aviso_gmail(entrada: dict, raiz: str) -> str | None:
    """Único envío admitido: el aviso de una ronda que el supervisor tiene en «enviando», a un solo
    destinatario configurado por la persona, sin copias, adjuntos ni hilos, con un cuerpo IDÉNTICO al
    resumen que el supervisor genera desde el registro de esa ronda, asunto IDÉNTICO al que genera el
    supervisor, y una sola vez por intento. Cualquier error al comprobarlo bloquea el envío.

    Desde H11 (opción B, R-20261024-08) el aviso pasa además por politica.permitir("aviso_cierre_ronda"),
    que exige el remitente corporativo. El conector de Gmail envía desde la cuenta conectada y no
    declara remitente, así que la política lo rechaza siempre: el aviso de ronda sale solo por
    herramientas/botops/aviso_correo.py. Las comprobaciones anteriores se conservan para dar el
    motivo exacto.

    Límites: compara campos y texto; no ve qué hace el conector con ellos. La redacción del resumen
    cubre claves, correos y teléfonos, no nombres propios. Solo actúa si settings.json dirige las
    herramientas de Gmail al hook (H8)."""
    destino = os.environ.get("BOTOPS_AVISO_DESTINO", "").strip().lower()
    if not destino:
        return "no hay destinatario de avisos configurado (BOTOPS_AVISO_DESTINO, decisión H2)"
    if [x.strip().lower() for x in entrada.get("to") or []] != [destino]:
        return "el aviso solo puede ir al destinatario configurado"
    otros = sorted(c for c, v in entrada.items() if c not in _CAMPOS_AVISO and v not in (None, "", [], False))
    if otros:
        return "el aviso solo admite destinatario, asunto y cuerpo de texto (sobra: " + ", ".join(otros) + ")"
    m = _ASUNTO_AVISO.match(entrada.get("subject") or "")
    if not m:
        return "el asunto debe ser «[TICDS BotOps] Ronda R-AAAAMMDD-NN: …»"
    ronda = m.group(1)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from botops.supervisor import ErrorSupervisor, Supervisor
    try:
        s = Supervisor(Path(raiz))
        aviso = s.d["avisos"][ronda]
        esperado = s.resumen(ronda)
        asunto = s.asunto_aviso(ronda)
    except (OSError, ValueError, KeyError, ErrorSupervisor):
        return "el supervisor no tiene ese aviso preparado"
    if entrada.get("subject") != asunto:
        return "el asunto no es el que genera el supervisor para esa ronda"
    if aviso.get("estado") != "enviando":
        return f"el aviso de {ronda} no está en «enviando» (está «{aviso.get('estado')}»)"
    cuerpo = (entrada.get("body") or "").replace("\r\n", "\n")
    if cuerpo.strip() != esperado.strip():
        return "el cuerpo no es el resumen generado por el supervisor para esa ronda"
    from botops.politica import POLITICA_INTERNA, permitir
    decision = permitir(POLITICA_INTERNA, "aviso_cierre_ronda", mensaje={
        "remitente": entrada.get("from"), "destinatario": destino, "asunto": asunto, "cuerpo": cuerpo,
        "ronda": ronda, "intento": aviso.get("intentos")}, registro=s)
    if not decision:
        return f"política del aviso de ronda (H11): {decision.motivo}"
    # Un solo envío por intento: la marca se crea de forma atómica; un segundo intento igual se bloquea.
    marca = Path(raiz) / "tareas" / "supervisor" / "avisos" / f"{ronda}-intento-{aviso.get('intentos', 0)}.marca"
    marca.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.close(os.open(marca, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        return f"ya se permitió un envío para {ronda} en este intento: no se duplica"
    return None


def evaluar(evento: dict, raiz: str) -> str | None:
    """Devuelve el motivo de bloqueo o None si se permite."""
    herramienta = evento.get("tool_name", "")
    entrada = evento.get("tool_input") or {}

    if herramienta.startswith(_CONECTORES) and herramienta not in _CONECTORES_LECTURA:
        if herramienta == "mcp__claude_ai_Gmail__send_message":
            try:
                motivo = _aviso_gmail(entrada, raiz)
            except Exception as e:  # noqa: BLE001 - ante cualquier duda, no se envía
                motivo = f"no se pudo comprobar el aviso ({type(e).__name__})"
            return f"envío por Gmail bloqueado: {motivo}" if motivo else None
        return f"{herramienta}: los conectores de claude.ai solo leen; no envían, comparten ni modifican nada (H8)"

    if herramienta in _ESCRITURA:
        rel = _relativa(entrada.get("file_path") or entrada.get("notebook_path") or "", raiz)
        if rel == ".claude/settings.json":
            return "la configuración de permisos solo la edita una persona"
        if rel.startswith("tareas/supervisor/estado."):
            return "el estado del supervisor solo cambia con 'cli.py supervisor' (ADR 0015)"
        m = re.match(r"clientes/([^/]+)/(.*)$", rel)
        if m:
            cliente, resto = m.groups()
            if resto == "politica.json" and cliente != "_plantilla":
                return f"politica.json de '{cliente}' solo la edita una persona (docs/politica-autonomia.md)"
            activo = cliente_activo(raiz)
            if activo and cliente not in (activo, "_plantilla"):
                return f"cliente activo '{activo}': no se escribe en clientes/{cliente}/"
        return None

    if herramienta in _SHELL:
        cmd = entrada.get("command", "")
        if _GIT_PUSH.search(_sin_texto_citado(cmd)):
            return "publicar en servicios externos (git push) no está autorizado en esta etapa"
        if _LUCIDBOT.search(cmd) and _HTTP_ESCRITURA.search(cmd):
            return "peticiones de escritura a LucidBot deben pasar por el conector con política"
        if _menciona_secretos(cmd) and not (herramienta == "Bash" and _grep_solo_patron(cmd)):
            return "los archivos de secretos no se leen ni manipulan desde la shell"
        if _DECISION_PERSONA.search(_QUITAR_SHELL.sub("", cmd)) and not (herramienta == "Bash" and _grep_solo_patron(cmd, exigir_secreto=False)):
            return ("conciliar, reenviar o confirmar la recepción de un aviso lo ejecuta Henry, no un agente "
                    "(P32; comandos preparados en docs/propuestas/aviso-correo.md §7)")
    return None


def main() -> int:
    try:
        evento = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0  # sin evento válido no hay nada que evaluar
    raiz = os.environ.get("CLAUDE_PROJECT_DIR") or evento.get("cwd") or os.getcwd()
    try:
        motivo = evaluar(evento, raiz)
    except Exception as e:  # noqa: BLE001 - un error del hook no debe dejar pasar la acción
        motivo = f"error del hook ({type(e).__name__}); la acción se bloquea por precaución"
    if motivo:
        print(f"[TICDS BotOps] BLOQUEADO: {motivo}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
