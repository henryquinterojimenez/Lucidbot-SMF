"""Lanzador propio de n8n-mcp (T-20261024-58; modo de pruebas locales: P111, 2026-11-16).

Modos:
  - documentacion: modo A, «solo documentación y validación», sin ninguna instancia de n8n.
  - pruebas-local: además gestiona workflows, pero SOLO en el n8n de pruebas local. La URL tiene que
    apuntar a 127.0.0.1, localhost o ::1 (lo comprueba este código, no el del tercero), la key se
    toma únicamente de la variable N8N_PRUEBAS_API_KEY y quedan deshabilitadas las herramientas de
    credenciales, de recursos de terceros y de agentes. Nunca se apunta a producción (AGENTS.md §2.3).

Diseño: conocimiento/herramientas-externas/n8n-mcp/ficha-2026-10-24.md §0 y
docs/propuestas/n8n-conexion-futura.md. n8n-mcp ejecuta dotenv sobre su directorio de trabajo y
Claude Code arranca los servidores de .mcp.json en la raíz del proyecto, donde ADR 0009 guarda
los secretos. Este lanzador:
  - arranca el proceso en una subcarpeta NUEVA y vacía de una carpeta dedicada fuera del repositorio,
    creada en cada arranque y borrada al terminar;
  - le entrega un entorno construido desde cero, sin heredar el del padre;
  - desactiva la telemetría y la comprobación de versión con las variables comprobadas en el código;
  - usa una ruta absoluta y una versión exacta del ejecutable y del paquete;
  - si falta cualquier condición, falla sin buscar otra instalación.

No lee el archivo de variables. En el modo A no hay credenciales; en pruebas-local solo la key
del n8n de pruebas, desde su variable. Límite: el proceso
hijo corre con el mismo usuario y puede leer cualquier archivo que ese usuario pueda leer; el
lanzador evita que reciba secretos por el entorno o por dotenv, no lo encierra.

Uso (stdio MCP; stdout queda reservado al protocolo, los errores van a stderr):
  python herramientas/botops/lanzar_mcp_n8n.py --modo documentacion --node RUTA --version-node vX.Y.Z
      --paquete RUTA --version-paquete X.Y.Z --carpeta RUTA [--url-n8n http://127.0.0.1:5678]
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
import sys
from pathlib import Path
from urllib.parse import urlsplit

RAIZ = Path(__file__).resolve().parents[2]
MODOS = {"documentacion", "pruebas-local"}
# bin de package.json: n8n-mcp → dist/mcp/stdio-wrapper.js (ficha §3).
ENTRADA = Path("dist") / "mcp" / "stdio-wrapper.js"
# Las 21 herramientas que necesitan instancia (ficha §6, modo A).
HERRAMIENTAS_INSTANCIA = (
    "n8n_create_workflow", "n8n_get_workflow", "n8n_update_full_workflow", "n8n_update_partial_workflow",
    "n8n_delete_workflow", "n8n_list_workflows", "n8n_validate_workflow", "n8n_autofix_workflow",
    "n8n_test_workflow", "n8n_executions", "n8n_evaluations", "n8n_health_check", "n8n_workflow_versions",
    "n8n_deploy_template", "n8n_manage_datatable", "n8n_manage_folders", "n8n_manage_credentials",
    "n8n_audit_instance", "n8n_manage_agents", "n8n_explore_node_resources", "n8n_list_catalog",
)
# Fijas en el hijo. Las credenciales se definen vacías para que dotenv no pueda rellenarlas
# (dotenv no sobrescribe variables ya definidas).
FIJAS = {
    "N8N_MCP_TELEMETRY_DISABLED": "true",
    "N8N_MCP_VERSION_CHECK_DISABLED": "true",
    "DISABLED_TOOLS": ",".join(HERRAMIENTAS_INSTANCIA),
    "N8N_API_URL": "",
    "N8N_API_KEY": "",
    "N8N_MCP_ACCESS_TOKEN": "",
    # Otras que n8n-mcp lee y que un archivo de variables no debe poder fijar.
    "N8N_MCP_TELEMETRY_URL": "",
    "N8N_MCP_TELEMETRY_KEY": "",
    "ENABLE_MULTI_TENANT": "",
    "NODE_DB_PATH": "",
}
# Modo pruebas-local: n8n de pruebas en este equipo, nunca otro.
HOSTS_LOCALES = {"127.0.0.1", "localhost", "::1"}
VARIABLE_KEY_PRUEBAS = "N8N_PRUEBAS_API_KEY"
# Siguen deshabilitadas: leen o usan credenciales, consultan servicios de terceros con ellas o
# necesitan el token del MCP de instancia.
DESHABILITADAS_PRUEBAS_LOCAL = ("n8n_manage_credentials", "n8n_explore_node_resources", "n8n_manage_agents")
# Únicas variables que se copian del padre: rutas del sistema que Node necesita, sin secretos.
SISTEMA = ("SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "TEMP", "TMP", "TMPDIR")


class CondicionNoCumplida(Exception):
    """Falta una condición del lanzamiento; no se arranca nada."""


def _dentro(ruta: Path, base: Path) -> bool:
    try:
        ruta.relative_to(base)
        return True
    except ValueError:
        return False


def comprobar_carpeta(carpeta: str, raiz: Path = RAIZ) -> Path:
    ruta = Path(carpeta)
    if not ruta.is_absolute():
        raise CondicionNoCumplida("--carpeta debe ser una ruta absoluta")
    ruta = ruta.resolve()
    if not ruta.is_dir():
        raise CondicionNoCumplida(f"la carpeta de trabajo no existe: {ruta}")
    if _dentro(ruta, raiz.resolve()):
        raise CondicionNoCumplida("la carpeta de trabajo no puede estar dentro del repositorio")
    # Solo puede contener subcarpetas (las sesiones): ningún archivo, tampoco de variables.
    if any(not hijo.is_dir() for hijo in ruta.iterdir()):
        raise CondicionNoCumplida("la carpeta de trabajo no puede contener archivos (ni de variables ni otros)")
    return ruta


def comprobar_paquete(paquete: str, version: str, raiz: Path = RAIZ) -> Path:
    ruta = Path(paquete)
    if not ruta.is_absolute():
        raise CondicionNoCumplida("--paquete debe ser una ruta absoluta")
    ruta = ruta.resolve()
    if _dentro(ruta, raiz.resolve()):
        raise CondicionNoCumplida("el paquete no puede estar dentro del repositorio")
    try:
        manifiesto = json.loads((ruta / "package.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise CondicionNoCumplida(f"no hay package.json legible en {ruta}") from None
    if not isinstance(manifiesto, dict):
        raise CondicionNoCumplida("package.json no es un objeto")
    if manifiesto.get("name") != "n8n-mcp":
        raise CondicionNoCumplida("el paquete no es n8n-mcp")
    if manifiesto.get("version") != version:
        raise CondicionNoCumplida(f"versión del paquete {manifiesto.get('version')!r}, se exige {version!r}")
    entrada = ruta / ENTRADA
    if not entrada.is_file():
        raise CondicionNoCumplida(f"falta {ENTRADA.as_posix()} en el paquete")
    return entrada


def comprobar_url_local(url: str) -> str:
    """Solo una URL http(s) a este equipo, sin usuario ni ruta: el n8n de pruebas local."""
    try:
        partes = urlsplit(url or "")
        puerto = partes.port
    except ValueError:
        raise CondicionNoCumplida("--url-n8n no es una URL válida") from None
    if partes.scheme not in ("http", "https"):
        raise CondicionNoCumplida("--url-n8n debe ser http o https")
    if (partes.hostname or "") not in HOSTS_LOCALES:
        raise CondicionNoCumplida("--url-n8n solo puede apuntar al n8n de pruebas local (127.0.0.1, localhost o ::1)")
    if partes.username or partes.password or partes.query or partes.fragment or partes.path not in ("", "/"):
        raise CondicionNoCumplida("--url-n8n no admite usuario, ruta, consulta ni fragmento")
    host = f"[{partes.hostname}]" if ":" in partes.hostname else partes.hostname
    return f"{partes.scheme}://{host}" + (f":{puerto}" if puerto else "")


def entorno_minimo(origen=None, url_local: str | None = None, key_local: str | None = None) -> dict[str, str]:
    """Entorno del hijo construido desde cero: rutas del sistema y las variables fijas, nada más.

    Con `url_local` y `key_local` (modo pruebas-local) se habilita la gestión de workflows contra ese
    n8n local y se mantiene la protección SSRF en «moderate»: permite localhost, bloquea IP privadas.
    """
    origen = os.environ if origen is None else origen
    env = {nombre: origen[nombre] for nombre in SISTEMA if origen.get(nombre)}
    system32 = Path(env["SYSTEMROOT"]) / "System32" if "SYSTEMROOT" in env else None
    env["PATH"] = str(system32) if system32 else "/usr/bin:/bin"
    env.update(FIJAS)
    if url_local is not None:
        env.update({"N8N_API_URL": comprobar_url_local(url_local), "N8N_API_KEY": key_local or "",
                    "DISABLED_TOOLS": ",".join(DESHABILITADAS_PRUEBAS_LOCAL),
                    "WEBHOOK_SECURITY_MODE": "moderate"})
    return env


def comprobar_node(node: str, version: str, carpeta: Path, env: dict[str, str], raiz: Path = RAIZ) -> Path:
    ruta = Path(node)
    if not ruta.is_absolute():
        raise CondicionNoCumplida("--node debe ser una ruta absoluta (no se busca en PATH)")
    ruta = ruta.resolve()
    if not ruta.is_file():
        raise CondicionNoCumplida(f"el ejecutable no existe: {ruta}")
    if _dentro(ruta, raiz.resolve()):
        raise CondicionNoCumplida("el ejecutable no puede estar dentro del repositorio")
    if os.name == "nt" and ruta.suffix.lower() != ".exe":
        raise CondicionNoCumplida("el ejecutable debe ser un .exe (un .cmd o .bat pasaría por cmd.exe)")
    try:
        salida = subprocess.run([str(ruta), "--version"], cwd=carpeta, env=env, capture_output=True,
                                text=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise CondicionNoCumplida(f"no se pudo comprobar la versión del ejecutable: {type(e).__name__}") from None
    real = (salida.stdout or "").strip()
    if salida.returncode != 0 or real != version:
        raise CondicionNoCumplida(f"versión del ejecutable {real!r}, se exige {version!r}")
    return ruta


def preparar(args, raiz: Path = RAIZ, origen=None) -> tuple[list[str], Path, dict[str, str]]:
    """Comprueba todas las condiciones y devuelve (orden, carpeta, entorno) sin arrancar nada."""
    if args.modo not in MODOS:
        raise CondicionNoCumplida(f"modo {args.modo!r} no habilitado; solo {sorted(MODOS)} (producción "
                                  "no se conecta a este MCP: AGENTS.md §2.3)")
    for campo in ("node", "version_node", "paquete", "version_paquete", "carpeta"):
        if not getattr(args, campo, None):
            raise CondicionNoCumplida(f"falta --{campo.replace('_', '-')}")
    carpeta = comprobar_carpeta(args.carpeta, raiz)
    entrada = comprobar_paquete(args.paquete, args.version_paquete, raiz)
    if args.modo == "pruebas-local":
        url = comprobar_url_local(getattr(args, "url_n8n", None) or "")
        key = (os.environ if origen is None else origen).get(VARIABLE_KEY_PRUEBAS, "")
        if not key:
            raise CondicionNoCumplida(f"falta la variable {VARIABLE_KEY_PRUEBAS} con la key del n8n de pruebas local")
        env = entorno_minimo(origen, url, key)
    else:
        env = entorno_minimo(origen)
    node = comprobar_node(args.node, args.version_node, carpeta, env, raiz)
    return [str(node), str(entrada)], carpeta, env


def analizar(argv=None):
    p = argparse.ArgumentParser(description="Lanzador de n8n-mcp (documentación o n8n de pruebas local)")
    p.add_argument("--modo", required=True)
    p.add_argument("--node")
    p.add_argument("--version-node")
    p.add_argument("--paquete")
    p.add_argument("--version-paquete")
    p.add_argument("--carpeta")
    p.add_argument("--url-n8n")
    return p.parse_args(argv)


def main(argv=None) -> int:
    # Los mensajes llevan tildes: en Windows, sin esto, stderr sale en la página de códigos local
    # (cp1252) y quien lo lee como UTF-8 (Claude Code, Python en modo UTF-8) no lo decodifica.
    sys.stderr.reconfigure(encoding="utf-8")
    args = analizar(argv)
    try:
        orden, carpeta, env = preparar(args)
        # Subcarpeta nueva en cada arranque: nada preparado de antemano puede estar en ella.
        sesion = Path(tempfile.mkdtemp(prefix="sesion-", dir=carpeta))
    except (CondicionNoCumplida, OSError) as e:
        motivo = e if isinstance(e, CondicionNoCumplida) else f"error del sistema ({type(e).__name__})"
        print(f"lanzar_mcp_n8n: no se arranca: {motivo}", file=sys.stderr)
        return 2
    try:
        # stdin y stdout se heredan: son el canal MCP entre Claude Code y el servidor.
        return subprocess.run(orden, cwd=sesion, env=env).returncode
    except OSError as e:
        print(f"lanzar_mcp_n8n: no se arranca: error del sistema ({type(e).__name__})", file=sys.stderr)
        return 2
    finally:
        shutil.rmtree(sesion, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
