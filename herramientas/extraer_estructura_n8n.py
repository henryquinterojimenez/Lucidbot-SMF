"""Extrae la ESTRUCTURA de exportaciones de workflows n8n, sin ningún valor.

Uso (lo ejecuta el responsable en su máquina; el agente nunca abre la exportación cruda):
    python -I herramientas/extraer_estructura_n8n.py [--sin-nombres] <exportacion.json> <salida.json>

ADVERTENCIA SOBRE LOS NOMBRES: los nombres de nodo y de workflow son texto libre escrito por el
usuario y pueden contener nombres de persona, clientes o datos que ninguna regex detecta de forma
fiable. Se les aplica redactar(), se quitan los correos completos (también el dominio), los dominios
sueltos, los tokens de 8+ caracteres que mezclan letras y dígitos y, como mejora parcial, las
palabras con inicial mayúscula que siguen a «a/de/para/con…». Aun así: REVISA LOS NOMBRES antes de
compartir la salida. La opción MÁS SEGURA es --sin-nombres: cada nodo pasa a «<tipo corto>#<n>» y el
workflow a «workflow#<n>» (también en las aristas), sin ningún texto del usuario.

Enfoque: lista blanca estructural, no redacción de valores. Solo se leen campos concretos
(nombre, tipo, versión, aristas, claves de parámetros, método y host de nodos HTTP/webhook,
tipos de credencial y tamaño del código). Todo lo demás (valores de parámetros, cabeceras, query,
body, expresiones, código, ruta de webhooks, notas, sticky, pinData, staticData, meta, shared,
id y nombre de credenciales) nunca se lee ni se copia.

Los nombres de nodo y de workflow los escribe el usuario: pasan por redactar() y se recortan.
Revisar la salida antes de compartirla.
El dominio de las URL se reduce al dominio registrable (los demás subdominios pasan a «*»).
Sin red. Solo biblioteca estándar. Por pantalla: solo recuentos.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

# Con «python -I» el directorio del script no entra en sys.path: se añade de forma explícita.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from botops.redaccion import redactar  # noqa: E402

FORMATO = "estructura-n8n/1"
MAX_ENTRADA_BYTES = 100 * 1024 * 1024
LONG_TEXTO = 80
PREVIO_REDACCION = 500       # se recorta antes de redactar() para acotar el coste, siempre > LONG_TEXTO
PROFUNDIDAD_MAX = 6
CAMPOS_MAX = 300

METODOS = {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"}
TIPOS_HTTP = {
    "n8n-nodes-base.httpRequest",
    "n8n-nodes-base.httpRequestTool",
    "@n8n/n8n-nodes-langchain.toolHttpRequest",
}
TIPOS_WEBHOOK = {"n8n-nodes-base.webhook"}
TIPOS_CODIGO = {
    "n8n-nodes-base.code",
    "n8n-nodes-base.function",
    "n8n-nodes-base.functionItem",
    "n8n-nodes-base.aiTransform",
    "n8n-nodes-base.executeCommand",
    "@n8n/n8n-nodes-langchain.code",
    "@n8n/n8n-nodes-langchain.toolCode",
    "n8n-nodes-base.postgres",
    "n8n-nodes-base.mySql",
    "n8n-nodes-base.microsoftSql",
    "n8n-nodes-base.oracleDatabase",
    "n8n-nodes-base.snowflake",
    "n8n-nodes-base.questDb",
    "n8n-nodes-base.timescaleDb",
    "n8n-nodes-base.cratedb",
}
# Claves de parámetros cuyo texto es código/consulta. Solo se mide su longitud.
CLAVES_CODIGO = ("jsCode", "pythonCode", "functionCode", "code", "command", "query", "instructions")

_RE_TIPO = re.compile(r"(@[a-z0-9-]+/)?[a-z0-9-]+(\.[A-Za-z0-9]+)+")
_RE_ID = re.compile(r"[A-Za-z0-9]{8,24}")
_RE_CREDENCIAL = re.compile(r"[A-Za-z0-9_]{1,80}")
_RE_CONEXION = re.compile(r"main|ai_[A-Za-z]{1,40}")
_RE_CLAVE = re.compile(r"[a-z][a-zA-Z0-9]{0,40}")      # camelCase de n8n
_RE_ETIQUETA = re.compile(r"[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?")
_RE_TLD = re.compile(r"[a-z]{2,24}")
_RE_CORREO = re.compile(r"[^\s@<>()\[\]]+@[^\s@<>()\[\]]+")
_RE_DOMINIO = re.compile(r"\b(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}\b")
_RE_TOKEN_MIXTO = re.compile(r"\b(?=[A-Za-z0-9_-]*\d)(?=[A-Za-z0-9_-]*[A-Za-z])[A-Za-z0-9_-]{8,}\b")
_RE_PERSONA = re.compile(r"\b((?i:a|de|del|para|con|por|cliente|sr|sra|don|doña))\s+"
                         r"[A-ZÁÉÍÓÚÑ][a-záéíóúñü]+(?:\s+(?:(?:de|del|la)\s+)?[A-ZÁÉÍÓÚÑ][a-záéíóúñü]+)*")
# Segundo nivel de sufijos públicos habituales (com.co, co.uk, com.mx…): el dominio registrable lleva 3 etiquetas.
_SEGUNDO_NIVEL = {"com", "net", "org", "gov", "edu", "ac", "co", "or", "ne", "go", "mil"}
VERSION_MAX = 100


class ErrorEntrada(Exception):
    """Entrada no válida. El mensaje es fijo: nunca incluye contenido de la exportación."""


def _texto(valor) -> str:
    """Nombre escrito por el usuario (texto libre): quita correos completos, dominios sueltos y tokens
    mixtos de 8+ caracteres, aplica redactar(), oculta nombres tras «a/de/para…» y recorta a 80.
    No detecta todos los nombres de persona: ver --sin-nombres."""
    if not isinstance(valor, str):
        return ""
    s = valor[:PREVIO_REDACCION]
    s = _RE_CORREO.sub("[CORREO]", s)
    s = _RE_DOMINIO.sub("[DOMINIO]", s)
    s = _RE_TOKEN_MIXTO.sub("[TOKEN]", s)
    s = redactar(s)
    s = _RE_PERSONA.sub(lambda m: f"{m.group(1)} [NOMBRE]", s)
    return s[:LONG_TEXTO]


def _tipo(valor) -> str:
    return valor if isinstance(valor, str) and len(valor) <= 120 and _RE_TIPO.fullmatch(valor) else "<tipo>"


def _numero(valor):
    """typeVersion: solo números finitos y razonables."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        return None
    return valor if math.isfinite(valor) and 0 <= valor <= VERSION_MAX else None


def _clave(clave) -> str:
    """Las claves de parameters las define n8n (camelCase); las dinámicas (nombres de columna, de
    persona, tokens…) no cumplen ese patrón y se sustituyen."""
    if isinstance(clave, str) and _RE_CLAVE.fullmatch(clave) and sum(c.isdigit() for c in clave) < 3:
        return clave
    return "<clave>"


def _campos(parametros) -> list[str]:
    """Rutas de claves (a.b.c; «[]» marca una lista), sin ningún valor, con límite de profundidad."""
    rutas: set[str] = set()

    def recorrer(valor, ruta: tuple[str, ...], nivel: int) -> None:
        if len(rutas) >= CAMPOS_MAX or nivel > PROFUNDIDAD_MAX:
            return
        if isinstance(valor, dict):
            for k, v in valor.items():
                nueva = ruta + (_clave(k),)
                rutas.add(".".join(nueva))
                recorrer(v, nueva, nivel + 1)
        elif isinstance(valor, list):
            for v in valor:
                recorrer(v, ruta + ("[]",) if not ruta or ruta[-1] != "[]" else ruta, nivel + 1)

    recorrer(parametros, (), 1)
    return sorted(rutas)[:CAMPOS_MAX]


def _entropia(s: str) -> float:
    return -sum(s.count(c) / len(s) * math.log2(s.count(c) / len(s)) for c in set(s))


def _etiqueta_sospechosa(etiqueta: str) -> bool:
    """Dígitos largos, mezcla de letras y dígitos en etiquetas largas o alta entropía."""
    if re.search(r"\d{4}", etiqueta):
        return True
    letras, digitos = any(c.isalpha() for c in etiqueta), any(c.isdigit() for c in etiqueta)
    if len(etiqueta) >= 8 and letras and digitos:
        return True
    return len(etiqueta) >= 20 or (len(etiqueta) >= 12 and _entropia(etiqueta) > 3.4)


def _registrable(host: str) -> str:
    """Dominio registrable (2 etiquetas, o 3 con sufijo de dos niveles); el resto de subdominios -> «*»."""
    etiquetas = host.split(".")
    if len(etiquetas) < 2 or not all(_RE_ETIQUETA.fullmatch(e) for e in etiquetas) \
            or not _RE_TLD.fullmatch(etiquetas[-1]):
        return ""
    n = 3 if len(etiquetas) >= 3 and len(etiquetas[-1]) == 2 and etiquetas[-2] in _SEGUNDO_NIVEL else 2
    registrable = etiquetas[-n:]
    if _etiqueta_sospechosa(registrable[0]):
        return ""
    resultado = ".".join(registrable)
    if len(etiquetas) > n:
        resultado = "*." + resultado
    return resultado if redactar(resultado) == resultado else ""


def _host(url) -> str:
    """Solo el dominio registrable de una URL literal http(s); vacío si es expresión, IP o dudoso."""
    if not isinstance(url, str):
        return ""
    url = url.strip()
    if not url or url.startswith("=") or "{{" in url or "$" in url or "\\" in url:
        return ""
    if not re.match(r"https?://", url, re.I):
        return ""
    resto = url.split("://", 1)[1]
    cabeza = re.split(r"[?#]", resto, maxsplit=1)[0]
    autoridad = cabeza.split("/", 1)[0]
    # Una «@» fuera de la autoridad (userinfo con «/» sin codificar) hace ambigua la URL: no se arriesga.
    if "@" in cabeza and "@" not in autoridad:
        return ""
    try:
        host = urlsplit(url).hostname or ""
    except ValueError:
        return ""
    return _registrable(host.lower())


def _metodo(valor) -> str:
    if isinstance(valor, str) and valor.strip().upper() in METODOS and not valor.startswith("="):
        return valor.strip().upper()
    if isinstance(valor, list) and valor:
        ms = {m.strip().upper() for m in valor if isinstance(m, str) and m.strip().upper() in METODOS}
        if len(ms) == len(valor):
            return ",".join(sorted(ms))
    return ""


def _longitud_codigo(parametros: dict) -> int:
    return sum(len(v) for k in CLAVES_CODIGO if isinstance(v := parametros.get(k), str))


def _extraer_workflow(wf: dict, numero: int = 1, sin_nombres: bool = False) -> tuple[dict, dict]:
    """Devuelve (estructura, recuentos)."""
    nombre_wf = f"workflow#{numero}" if sin_nombres else _texto(wf.get("name"))
    salida: dict = {"name": nombre_wf}
    wid = wf.get("id")
    if isinstance(wid, str) and _RE_ID.fullmatch(wid) and not wid.isdigit():
        salida["id"] = wid
    if isinstance(wf.get("active"), bool):
        salida["active"] = wf["active"]

    nodos_raw = wf.get("nodes") if isinstance(wf.get("nodes"), list) else []
    mapa: dict[str, str] = {}        # nombre original -> nombre seguro
    usados: set[str] = set()
    nodos: list[dict] = []
    credenciales: set[str] = set()
    n_codigo = 0
    long_codigo = 0
    contador = [0]

    def nombre_seguro(original, tipo: str = "desconocido") -> str:
        if isinstance(original, str) and original in mapa:
            return mapa[original]
        contador[0] += 1
        if sin_nombres:
            corto = tipo.rsplit(".", 1)[-1] if tipo != "<tipo>" else "tipo"
            final = f"{corto}#{contador[0]}"
        else:
            base = _texto(original)
            final, n = base, 1
            while final in usados:
                n += 1
                final = f"{base[:70]} #{n}"
        usados.add(final)
        if isinstance(original, str):
            mapa[original] = final
        return final

    for nodo in nodos_raw:
        if not isinstance(nodo, dict):
            continue
        tipo = _tipo(nodo.get("type"))
        parametros = nodo.get("parameters") if isinstance(nodo.get("parameters"), dict) else {}
        item = {
            "name": nombre_seguro(nodo.get("name"), tipo),
            "type": tipo,
            "typeVersion": _numero(nodo.get("typeVersion")),
            "disabled": nodo.get("disabled") is True,
            "campos": _campos(parametros),
        }
        if tipo in TIPOS_HTTP or tipo in TIPOS_WEBHOOK:
            clave_metodo = "httpMethod" if tipo in TIPOS_WEBHOOK else "method"
            item["metodo"] = _metodo(parametros.get(clave_metodo))
            item["dominio"] = _host(parametros.get("url")) if tipo in TIPOS_HTTP else ""
        if tipo in TIPOS_CODIGO:
            n_codigo += 1
            long_codigo += _longitud_codigo(parametros)
        creds = nodo.get("credentials")
        if isinstance(creds, dict):
            credenciales.update(k for k in creds if isinstance(k, str) and _RE_CREDENCIAL.fullmatch(k))
        nodos.append(item)
    salida["nodes"] = nodos

    aristas: list[dict] = []
    conexiones = wf.get("connections") if isinstance(wf.get("connections"), dict) else {}
    for origen, por_tipo in conexiones.items():
        if not isinstance(por_tipo, dict):
            continue
        desde = nombre_seguro(origen)
        for tipo_salida, salidas in por_tipo.items():
            if not (isinstance(tipo_salida, str) and _RE_CONEXION.fullmatch(tipo_salida)) \
                    or not isinstance(salidas, list):
                continue
            for i, destinos in enumerate(salidas):
                if not isinstance(destinos, list):
                    continue
                for d in destinos:
                    if not isinstance(d, dict):
                        continue
                    tipo_d = d.get("type")
                    t_entrada = tipo_d if isinstance(tipo_d, str) and _RE_CONEXION.fullmatch(tipo_d) \
                        else "<tipo>"
                    idx = d.get("index") if isinstance(d.get("index"), int) \
                        and not isinstance(d.get("index"), bool) and 0 <= d["index"] <= 1000 else 0
                    aristas.append({
                        "desde": desde,
                        "hacia": nombre_seguro(d.get("node")),
                        "salida": f"{tipo_salida}:{i}",
                        "entrada": f"{t_entrada}:{idx}",
                    })
    aristas.sort(key=lambda a: (a["desde"], a["salida"], a["hacia"], a["entrada"]))
    salida["connections"] = aristas
    salida["credential_types"] = sorted(credenciales)
    salida["nodos_codigo"] = {"cantidad": n_codigo, "longitud_total": long_codigo}
    return salida, {"nodos": len(nodos), "aristas": len(aristas), "codigo": n_codigo,
                    "credenciales": len(credenciales)}


def _workflows(datos) -> list:
    if isinstance(datos, list):
        return datos
    if isinstance(datos, dict):
        if isinstance(datos.get("data"), list):
            return datos["data"]
        if "nodes" in datos or "connections" in datos:
            return [datos]
    raise ErrorEntrada("formato de exportación no reconocido")


def extraer(datos, sin_nombres: bool = False) -> tuple[dict, dict]:
    """Función pura: datos JSON de la exportación -> (estructura, recuentos).
    Con sin_nombres=True ningún texto escrito por el usuario llega a la salida."""
    lista = _workflows(datos)
    resultado, total = [], {"workflows": 0, "nodos": 0, "aristas": 0, "codigo": 0, "omitidos": 0}
    tipos: set[str] = set()
    for wf in lista:
        if not isinstance(wf, dict):
            total["omitidos"] += 1
            continue
        est, c = _extraer_workflow(wf, len(resultado) + 1, sin_nombres)
        resultado.append(est)
        tipos.update(est["credential_types"])
        total["workflows"] += 1
        for k in ("nodos", "aristas", "codigo"):
            total[k] += c[k]
    total["tipos_credencial"] = len(tipos)
    return {"formato": FORMATO, "sin_nombres": sin_nombres, "workflows": resultado}, total


def procesar(entrada: Path, salida: Path, sin_nombres: bool = False) -> dict:
    if salida.exists():
        raise ErrorEntrada("la salida ya existe; no se sobrescribe")
    if not entrada.is_file():
        raise ErrorEntrada("la entrada no es un archivo")
    if entrada.stat().st_size > MAX_ENTRADA_BYTES:
        raise ErrorEntrada("la entrada supera el tamaño máximo")
    try:
        datos = json.loads(entrada.read_text(encoding="utf-8-sig"))
        estructura, recuentos = extraer(datos, sin_nombres)
        texto = json.dumps(estructura, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    except RecursionError:
        raise ErrorEntrada("la entrada está demasiado anidada") from None
    except ErrorEntrada:
        raise
    except (ValueError, UnicodeDecodeError):
        raise ErrorEntrada("la entrada no es JSON válido") from None
    try:
        with open(salida, "x", encoding="utf-8") as f:   # «x»: falla si existe, nunca sobrescribe
            f.write(texto)
    except FileExistsError:
        raise ErrorEntrada("la salida ya existe; no se sobrescribe") from None
    except OSError:
        raise ErrorEntrada("no se pudo escribir la salida") from None
    return recuentos


AYUDA = """Uso: python -I herramientas/extraer_estructura_n8n.py [--sin-nombres] <exportacion.json> <salida.json>

Extrae solo la estructura (sin valores) de workflows n8n exportados. No sobrescribe la salida.
Por pantalla imprime solo recuentos.

ATENCION: los nombres de nodo y de workflow son texto libre y pueden contener nombres de persona u
otros datos que no se detectan de forma fiable. REVISA la salida antes de compartirla.
--sin-nombres es la opcion MAS SEGURA: sustituye cada nombre por <tipo corto>#<n> (nodos) y
workflow#<n> (workflows), tambien en las aristas."""


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "-h" in argv or "--help" in argv:
        print(AYUDA)
        return 0
    sin_nombres = "--sin-nombres" in argv
    args = [a for a in argv if a != "--sin-nombres"]
    if len(args) != 2 or any(a.startswith("--") for a in args):
        print(AYUDA, file=sys.stderr)
        return 2
    try:
        r = procesar(Path(args[0]), Path(args[1]), sin_nombres)
    except ErrorEntrada as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except RecursionError:
        print("Error: la entrada está demasiado anidada", file=sys.stderr)
        return 1
    print(f"workflows: {r['workflows']}; nodos: {r['nodos']}; aristas: {r['aristas']}; "
          f"nodos de código: {r['codigo']}; tipos de credencial: {r['tipos_credencial']}; "
          f"omitidos: {r['omitidos']}; sin nombres: {'sí' if sin_nombres else 'no'}")
    print("Revisa la salida antes de compartirla." if sin_nombres else
          "Revisa la salida antes de compartirla: los nombres pueden contener nombres de persona "
          "(--sin-nombres es más seguro).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
