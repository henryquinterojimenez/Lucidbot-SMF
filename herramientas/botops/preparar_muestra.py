"""Minimización LOCAL, sin IA, de una muestra de conversaciones copiada a mano del panel (T-20261025-19).

Entrada: un archivo de texto en clientes/<id>/privado/ con este formato (una o más conversaciones):

    ### CONVERSACION
    canal: whatsapp
    etiquetas: minorista, recurrente        (opcional; tal como las muestra el panel)
    --- 2026-10-20 09:15 | cliente
    Hola, quiero dos arroces de 5 kg
    --- 2026-10-20 09:16 | bot
    Con gusto...
    --- 2026-10-20 09:20 | asesor
    [audio]

Emisores: cliente, bot, asesor, sistema. Un mensaje que es solo «[audio]», «[imagen]», «[video]»,
«[archivo]», «[ubicacion]» o «[sticker]» se guarda como medio, sin contenido.

Salida: botops-conversaciones-v1 en clientes/<id>/privado/, con seudónimos c-0001…, el texto pasado por
redactar() y por reglas propias (nombres que la persona declara, direcciones, documentos, URL) y la marca
«revisión humana pendiente». Además, un informe con RECUENTOS de lo que se cambió y de los mensajes con
posibles datos personales que quedan, para que una persona los revise antes de que nada llegue a la IA.

Este módulo nunca imprime texto de las conversaciones: solo recuentos e identificadores. La minimización
automática NO garantiza anonimización (docs/formato-conversaciones.md): la revisión humana es obligatoria.
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

from .aislamiento import RAIZ, ErrorAislamiento, ruta_cliente
from .formato_conversaciones import validar
from .redaccion import redactar

ZONA = "-05:00"  # America/Bogota, sin horario de verano (perfil de Mi Futuro)
EMISORES = {"cliente": "contacto", "bot": "bot", "asesor": "humano", "sistema": "sistema"}
CANALES = {"whatsapp", "instagram", "messenger", "web", "telegram", "otro"}
MEDIOS = {"audio": "audio", "imagen": "imagen", "video": "video", "archivo": "archivo",
          "ubicacion": "ubicacion", "ubicación": "ubicacion", "sticker": "otro"}
_CABECERA_MSG = re.compile(r"^---\s*(\d{4}-\d{2}-\d{2})[ T](\d{1,2}:\d{2}(?::\d{2})?)\s*\|\s*(\w+)\s*$")
_MEDIO = re.compile(r"^\[(\w+)\]$")

# Reglas propias (además de redactar(): claves y lo que quede). Orden: de lo más específico a lo general.
_MAY = r"[A-ZÁÉÍÓÚÑ]"
_PALABRA_NOMBRE = _MAY + r"[a-záéíóúñü]+"
_VIA = (r"calle|cll|cl|carrera|cra|cr|kra|kr|avenida|av|ak|ac|diagonal|dg|transversal|tv|circular|cq")
_REGLAS = [
    ("url", re.compile(r"(?i)\bhttps?://\S+|\bwww\.\S+"), "[URL]"),
    ("correo", re.compile(r"[\w.%+-]+@[\w-]+(\.[\w-]+)+"), "[CORREO]"),
    ("documento", re.compile(r"(?i)\b(c\.?\s?c\.?|c[ée]dula|nit|documento|identificaci[oó]n)\b([^\d\n]{0,20})[\d.\- ]{5,}\d"),
     r"\1\2[DOCUMENTO]"),
    # Dirección: vía + nombre o número + «#»/«No.» + número(s). Sin «#» no se toca (p. ej. «TV 32 pulgadas»).
    ("direccion", re.compile(
        r"(?i)\b(" + _VIA + r")\b\.?\s*(\w+\.?\s*){1,4}?(#|n[°º]|no\.?|n[uú]mero)\s*\d+\w*(\s*-?\s*\d+\w*)?(\s+(sur|este))?"
        r"(\s*,?\s*(casa|apto|apartamento|torre|interior|int|bloque|piso|local|lote)\.?\s*\w+)*"), "[DIRECCION]"),
    ("direccion", re.compile(r"(?i)\b(mz|manzana)\.?\s*\w+\s*,?\s*(casa|lote|cs)\.?\s*\w+"), "[DIRECCION]"),
    ("direccion", re.compile(r"(?i)\b(barrio|urbanizaci[oó]n|vereda)\s+((?-i:" + _MAY + r"\w*)|\d+)(\s+(de|del|la|las|los|el|(?-i:"
                             + _MAY + r"\w*)|\d+)){0,4}"), r"\1 [LUGAR]"),
    # Placa: no si sigue una unidad («SAL 500 GR», «PAN 250 g»).
    ("placa", re.compile(r"\b[A-Z]{3}\s?-?\d{2}[A-Z0-9]\b(?!\s*(?i:gr|g|kg|ml|cc|l|lb|lt|und|unidades)\b)"), "[PLACA]"),
]
# Disparadores de nombre (sin distinguir mayúsculas). El nombre se toma palabra a palabra (ver _nombres).
_DISPARADOR = re.compile(
    r"(?i)\b(me llamo|mi nombre es|le habla|le escribe|te escribe|a nombre de|atentamente,?|att\.?|soy|habla|"
    r"mi (esposo|esposa|hijo|hija|mam[aá]|pap[aá]|hermano|hermana|vecino|vecina)|se[nñ]or|se[nñ]ora|sra\.?|sr\.?|don|do[nñ]a)"
    r"[\s,:]+")
_PARTICULAS = {"de", "del", "la", "las", "los"}
# Palabras que nunca son nombre: verbos y palabras frecuentes, y señales de segmento que la auditoría necesita.
_NO_NOMBRE = set("""quiero quisiera queria quería necesito tengo busco pido voy vengo estoy es soy y e o u para por con
que como cuando porque pero me le te se mi tu su sus el los las un una unos unas yo usted ustedes aqui aquí aca acá
hola buenas buenos buen dia día dias días tardes noches gracias favor bien ok si sí no ya en a al desde de del la
cliente clienta mayorista minorista frecuente distribuidor distribuidora tendero tendera comerciante nuevo nueva
ventas supermercado tienda empresa negocio domiciliario asesor asesora del equipo parte compra compran compro quiere
quieren pide piden necesita necesitan va viene dice pregunta manda revendedor revendedora encargado encargada dueño
dueña administrador administradora propietario propietaria""".split())
_PRECIO_ANTES = re.compile(r"(?i)(\$|\bvale[ns]?|\bvalor|\bprecio|\btotal|\bsubtotal|\bcuesta[ns]?|\bcobr\w*|\bpag\w*|"
                           r"\bdomicilio|\bson)\W{0,3}$")
_PRECIO_DESPUES = re.compile(r"(?i)^\s*(pesos|cop|mil|unidades|und|uds|kg|kilos|bultos|cajas|paquetes|litros)\b")
_NUMERICO = re.compile(r"(?<![\w$])(\+?\d[\d\s\-().]{5,}\d)(?![\w])")
_FECHA = re.compile(r"\d{1,2}[-/]\d{1,2}[-/]\d{2,4}")
_MILES = re.compile(r"\d{1,3}(\.\d{3})+(,\d{1,2})?")  # importe escrito con separador de miles
# Un número con forma de móvil colombiano nunca se protege como precio, aunque vaya junto a «son» o «total».
_MOVIL = re.compile(r"(\+?57[\s.\-]*)?\(?3\d{2}\)?[\s.\-]*\d{3}[\s.\-]*\d{4}")
# Cabecera que parece de mensaje pero no tiene el formato exacto: error en vez de pegarse al mensaje anterior.
_CABECERA_DUDOSA = re.compile(r"(?i)^\s*([-–—]\s*){2,}|^\s*[-–—].*\|\s*\w+\s*$|"
                              r"^\s*\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}.*\|\s*(cliente|bot|asesor|sistema)\s*$")
# Lo que puede seguir siendo un dato personal y debe mirar una persona (no se borra: podría ser un producto).
_RESTOS = [
    ("nombres_propios", re.compile(r"\b" + _PALABRA_NOMBRE + r"(\s(de|del|la|las|los|y))*\s" + _PALABRA_NOMBRE + r"\b")),
    ("placa_posible", re.compile(r"(?i)\b[a-z]{3}\s?-?\d{2}[a-z0-9]\b")),
    ("usuario_red", re.compile(r"(?i)\b(insta|instagram|ig|facebook|fb|tiktok|twitter)\b|\ben\s+(gmail|hotmail|outlook|yahoo)\b")),
    ("numero_grande", re.compile(r"\d{1,3}(\.\d{3}){3,}")),
    ("nombre_tras_saludo", re.compile(r"(?i)\b(gracias|hola|buenas|buenos d[ií]as|buen d[ií]a|chao|adi[oó]s)\s*,?\s+"
                                      r"(?-i:" + _PALABRA_NOMBRE + r")")),
    ("mayusculas", re.compile(r"\b[A-ZÁÉÍÓÚÑ]{3,}\s+[A-ZÁÉÍÓÚÑ]{3,}\b")),
    ("numeros_largos", re.compile(r"\d{5,}")),
    ("correo_posible", re.compile(r"(?i)@|\(at\)|\barroba\b")),
    ("usuario_posible", re.compile(r"(?i)\b[a-z]+[._][a-z0-9_.]*\d+\b")),
    ("direccion_posible", re.compile(r"(?i)#\s*\d|\b(barrio|conjunto|edificio|urbanizaci[oó]n|vereda|manzana|mz|lote)\b|"
                                     r"\b(" + _VIA + r")\b\.?\s*\d+")),
    ("tratamiento", re.compile(r"(?i)\b(se[nñ]or|se[nñ]ora|sr|sra|don|do[nñ]a)\.?\s+\w")),
]


class ErrorMuestra(Exception):
    pass


def _nombres(texto: str) -> tuple[str, int]:
    """Tras un disparador, sustituye hasta 5 palabras del nombre (sin importar mayúsculas), con partículas
    («de la») solo entre palabras de nombre; se detiene en una palabra que no puede ser nombre."""
    salida, pos, n = [], 0, 0
    for m in _DISPARADOR.finditer(texto):
        if m.start() < pos:
            continue
        palabras = list(re.finditer(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]+", texto[m.end():m.end() + 80]))
        tomadas, fin, i = 0, None, 0
        while i < len(palabras) and tomadas < 5:
            w = palabras[i]
            hueco = texto[m.end() + (palabras[i - 1].end() if i else 0):m.end() + w.start()]
            if i and not re.fullmatch(r"\s+", hueco):
                break
            low = w.group(0).lower()
            if low in _PARTICULAS and tomadas:
                sig = next((p for p in palabras[i + 1:] if p.group(0).lower() not in _PARTICULAS), None)
                if sig is None or sig.group(0).lower() in _NO_NOMBRE:
                    break
                i += 1
                continue
            if low in _NO_NOMBRE:
                break
            tomadas, fin, i = tomadas + 1, m.end() + w.end(), i + 1
        if fin is None:
            continue
        salida.append(texto[pos:m.end()] + "[NOMBRE]")
        pos, n = fin, n + 1
    salida.append(texto[pos:])
    return "".join(salida), n


def _numeros(texto: str) -> tuple[str, list[str], int]:
    """Protege precios, fechas y números cortos de redactar(); sustituye el resto (posibles teléfonos o
    documentos) por [TELEFONO] o [NUMERO]. Devuelve el texto con marcadores y los fragmentos protegidos."""
    protegidos, cambios = [], 0

    def tratar(m: re.Match) -> str:
        nonlocal cambios
        crudo, digitos = m.group(1), re.sub(r"\D", "", m.group(1))
        antes, despues = m.string[max(0, m.start() - 30):m.start()], m.string[m.end():m.end() + 30]
        movil = bool(_MOVIL.fullmatch(crudo.strip()))
        contexto_precio = (_PRECIO_ANTES.search(antes) or _PRECIO_DESPUES.match(despues)) and (
            _MILES.fullmatch(crudo.strip()) or not re.search(r"[\s\-()]", crudo.strip()) or _PRECIO_DESPUES.match(despues))
        if not movil and (len(digitos) < 7 or _FECHA.fullmatch(crudo.strip()) or contexto_precio
                          or (len(digitos) == 13 and crudo.isdigit())):
            protegidos.append(crudo)  # precio, fecha, cantidad o código de producto (EAN-13)
            return f"\x00{len(protegidos) - 1}\x00"
        cambios += 1
        es_movil = (len(digitos) == 10 and digitos.startswith("3")) or digitos.startswith("57")
        return "[TELEFONO]" if es_movil or crudo.startswith("+") else "[NUMERO]"
    return _NUMERICO.sub(tratar, texto.replace("\x00", "")), protegidos, cambios


def minimizar(texto: str) -> tuple[str, dict]:
    """Texto minimizado y recuento de cambios por tipo (sin contenido)."""
    cambios: dict[str, int] = {}
    for tipo, patron, reemplazo in _REGLAS:
        texto, n = patron.subn(reemplazo, texto)
        if n:
            cambios[tipo] = cambios.get(tipo, 0) + n
    texto, n = _nombres(texto)
    if n:
        cambios["nombre"] = n
    texto, protegidos, n = _numeros(texto)
    if n:
        cambios["numero"] = n
    redactado = redactar(texto)
    if redactado != texto:
        cambios["redactar"] = cambios.get("redactar", 0) + 1
    # redactar() conserva los 2 últimos dígitos de un teléfono; para la IA no hacen falta.
    redactado = re.sub(r"\[TEL…\d*\]", "[TELEFONO]", redactado)
    redactado = re.sub("\x00(\\d+)\x00", lambda m: protegidos[int(m.group(1))], redactado)
    return redactado, cambios


def restos(texto: str) -> list[str]:
    """Tipos de posible dato personal que quedan después de minimizar (para la revisión humana)."""
    return [tipo for tipo, patron in _RESTOS if patron.search(texto)]


def leer_plantilla(texto: str) -> list[dict]:
    """Convierte la plantilla en conversaciones crudas. Errores con número de línea, nunca con contenido."""
    conversaciones, actual, mensaje = [], None, None
    for n, linea in enumerate(texto.lstrip("﻿").replace("\r\n", "\n").split("\n"), 1):
        if linea.strip() == "### CONVERSACION":
            actual = {"canal": None, "etiquetas": [], "mensajes": []}
            conversaciones.append(actual)
            mensaje = None
            continue
        if actual is None:
            if linea.strip():
                raise ErrorMuestra(f"línea {n}: falta «### CONVERSACION» antes del contenido")
            continue
        m = _CABECERA_MSG.match(linea.strip())
        if not m and (linea.strip().startswith("---") or _CABECERA_DUDOSA.match(linea)):
            raise ErrorMuestra(f"línea {n}: cabecera de mensaje con formato distinto de "
                               "«--- AAAA-MM-DD HH:MM | emisor» (hora de 24 h)")
        if m:
            dia, hora, emisor = m.groups()
            if emisor.lower() not in EMISORES:
                raise ErrorMuestra(f"línea {n}: emisor no válido (usa cliente, bot, asesor o sistema)")
            hora = hora if hora.count(":") == 2 else hora + ":00"
            try:
                fecha = datetime.fromisoformat(f"{dia}T{hora.zfill(8)}{ZONA}")
            except ValueError:
                raise ErrorMuestra(f"línea {n}: fecha u hora no válida") from None
            mensaje = {"fecha": fecha.isoformat(), "emisor": EMISORES[emisor.lower()], "lineas": []}
            actual["mensajes"].append(mensaje)
            continue
        if mensaje is None and not actual["mensajes"]:
            clave, _, valor = linea.partition(":")
            if clave.strip().lower() == "canal":
                canal = valor.strip().lower()
                if canal not in CANALES:
                    raise ErrorMuestra(f"línea {n}: canal no válido ({', '.join(sorted(CANALES))})")
                actual["canal"] = canal
            elif clave.strip().lower() == "etiquetas":
                actual["etiquetas"] = [e.strip() for e in valor.split(",") if e.strip()]
            elif linea.strip():
                raise ErrorMuestra(f"línea {n}: antes del primer mensaje solo van «canal:» y «etiquetas:»")
            continue
        mensaje["lineas"].append(linea)
    for i, c in enumerate(conversaciones, 1):
        if not c["canal"]:
            raise ErrorMuestra(f"conversación {i}: falta «canal:»")
        if not c["mensajes"]:
            raise ErrorMuestra(f"conversación {i}: no tiene mensajes")
    return conversaciones


def preparar(texto_plantilla: str, cliente: str, periodo: dict, procedencia: str,
             ahora: datetime | None = None) -> tuple[dict, dict]:
    """(exportación minimizada, informe con solo recuentos)."""
    crudas = leer_plantilla(texto_plantilla)
    informe = {"conversaciones": len(crudas), "mensajes": 0, "cambios": {}, "revisar": []}
    salida = []
    for i, c in enumerate(crudas, 1):
        mensajes = []
        for j, m in enumerate(c["mensajes"], 1):
            cuerpo = "\n".join(m["lineas"]).strip()
            msg = {"id_mensaje": f"m{j}", "fecha": m["fecha"], "emisor": m["emisor"]}
            medio = _MEDIO.match(cuerpo)
            if medio and medio.group(1).lower() in MEDIOS:
                msg.update(tipo=MEDIOS[medio.group(1).lower()], adjunto={"tipo": medio.group(1).lower(), "referencia": "panel"})
            else:
                limpio, cambios = minimizar(cuerpo)
                for k, v in cambios.items():
                    informe["cambios"][k] = informe["cambios"].get(k, 0) + v
                msg.update(tipo="texto", texto=limpio or None)
                pendientes = restos(limpio)
                if pendientes:
                    informe["revisar"].append({"conversacion": f"conv-{i:04d}", "mensaje": f"m{j}", "tipos": pendientes})
            if m["emisor"] == "bot":
                msg["origen_respuesta"] = "desconocido"
            mensajes.append(msg)
        informe["mensajes"] += len(mensajes)
        etiquetas = [minimizar(e)[0] for e in c["etiquetas"]]
        pendientes = sorted({tipo for e in etiquetas for tipo in restos(e)})
        if pendientes:
            informe["revisar"].append({"conversacion": f"conv-{i:04d}", "mensaje": "etiquetas", "tipos": pendientes})
        salida.append({"id_conversacion": f"conv-{i:04d}", "canal": c["canal"], "contacto": f"c-{i:04d}",
                       "etiquetas": etiquetas, "mensajes": mensajes})
    exportacion = {
        "formato": "botops-conversaciones-v1",
        "exportacion": {
            "cliente": cliente, "origen": "panel-lucidbot",
            "generado": (ahora or datetime.now().astimezone()).isoformat(timespec="seconds"),
            "zona_horaria": "America/Bogota", "periodo": periodo, "sintetico": False,
            "procedencia": redactar(procedencia),
            "limitaciones": ["copiada a mano del panel", "minimización automática local; REVISIÓN HUMANA PENDIENTE",
                             "origen de las respuestas del bot desconocido", "medios sin contenido"],
            "seudonimizacion": "c-NNNN por orden de la muestra; la plantilla de entrada no lleva identificadores del contacto",
        },
        "conversaciones": salida,
    }
    # Solo se comprueba la estructura. El uso de datos reales sigue sujeto a U20: la auditoría llama a
    # validar()/normalizar() sin permitir_reales hasta que U20 esté registrada.
    errores, _ = validar(exportacion, permitir_reales=True)
    if errores:
        raise ErrorMuestra(f"la salida no cumple el formato ({len(errores)} errores)")
    return exportacion, informe


def preparar_archivo(cliente: str, entrada: str, salida: str, periodo: dict, procedencia: str,
                     raiz: Path = RAIZ) -> dict:
    """Lee y escribe solo dentro de clientes/<cliente>/privado/. Devuelve el informe (recuentos)."""
    origen, destino = ruta_cliente(cliente, entrada, raiz), ruta_cliente(cliente, salida, raiz)
    privado = ruta_cliente(cliente, "privado", raiz)
    for ruta in (origen, destino):
        if privado not in ruta.parents:
            raise ErrorMuestra("la entrada y la salida deben estar en la carpeta privado/ del cliente")
    if origen == destino:
        raise ErrorMuestra("la salida no puede sobrescribir la plantilla de entrada")
    exportacion, informe = preparar(origen.read_text(encoding="utf-8"), cliente, periodo, procedencia)
    destino.write_text(json.dumps(exportacion, ensure_ascii=False, indent=1), encoding="utf-8")
    return informe


def main(argv=None) -> int:
    """Desde herramientas/: python -m botops.preparar_muestra mi-futuro privado/muestra.txt privado/muestra.json
    AAAA-MM-DD AAAA-MM-DD "procedencia". Imprime solo el informe de recuentos, nunca texto de conversaciones."""
    import argparse
    p = argparse.ArgumentParser(prog="preparar_muestra")
    for nombre in ("cliente", "entrada", "salida", "desde", "hasta", "procedencia"):
        p.add_argument(nombre)
    a = p.parse_args(argv)
    try:
        informe = preparar_archivo(a.cliente, a.entrada, a.salida, {"desde": a.desde, "hasta": a.hasta}, a.procedencia)
    except (ErrorMuestra, ErrorAislamiento, OSError) as e:
        print(f"ERROR: {e}")
        return 2
    except UnicodeDecodeError:
        print("ERROR: la plantilla no está en UTF-8; guárdala como UTF-8")
        return 2
    print(json.dumps(informe, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
