"""Receptor HTTP simulado para probar reintentos de n8n (T-20261029-02). Solo biblioteca estándar.

Escucha SOLO en 127.0.0.1. No reenvía nada a ningún sitio: responde con códigos deterministas
y registra cada solicitud recibida (una línea JSON por solicitud) en el archivo indicado.

Uso: python receptor_simulado.py --puerto 18765 --registro <carpeta n8n-pruebas>/.../receptor.jsonl [--demora-lento 6]
(--registro se rechaza si queda fuera de la carpeta n8n-pruebas, junto al repo.)

Rutas:
  /ok               -> 200
  /temporal-<id>    -> 503 las dos primeras veces y 200 desde la tercera
  /permanente       -> 404 (no reintentable por semántica; n8n lo reintenta igual si se lo pides)
  /siempre-503      -> 503 siempre
  /lento            -> espera --demora-lento segundos antes de responder 200
  cualquier otra    -> 404
El número de intento cuenta por (ruta, cabecera X-Id-Evento), desde 1, mientras viva el proceso.
"""
import argparse
import json
import threading
import time
from pathlib import Path
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Carpeta de pruebas (fuera del repo, junto a él): el registro solo se puede escribir dentro de ella.
CARPETA_PRUEBAS = Path(__file__).resolve().parents[4].parent / "n8n-pruebas"
HOST = "127.0.0.1"  # fijo: no se ofrece ninguna opción para escuchar fuera del equipo
CABECERA_ID = "X-Id-Evento"


def registro_permitido(ruta, carpeta=CARPETA_PRUEBAS):
    """Devuelve la ruta resuelta si cae dentro de la carpeta de pruebas; si no, lanza ValueError."""
    destino = Path(ruta).resolve()
    base = Path(carpeta).resolve()
    if base != destino and base not in destino.parents:
        raise ValueError(f"el registro debe estar dentro de {base}")
    return destino


def decidir(ruta, intento):
    """Devuelve (codigo, demora_en_segundos_antes_de_responder). Función pura, probada aparte."""
    if ruta == "/ok":
        return 200, False
    if ruta.startswith("/temporal-"):
        return (503 if intento <= 2 else 200), False
    if ruta == "/permanente":
        return 404, False
    if ruta == "/siempre-503":
        return 503, False
    if ruta == "/lento":
        return 200, True
    return 404, False


def crear_servidor(puerto, registro, demora_lento=6.0):
    cerrojo = threading.Lock()
    contadores = {}

    class Manejador(BaseHTTPRequestHandler):
        def _atender(self):
            ruta = self.path.split("?", 1)[0]
            id_evento = self.headers.get(CABECERA_ID, "")
            # Los reintentos de /temporal-<id> comparten ruta; el contador es por ruta + id de evento.
            with cerrojo:
                clave = (ruta, id_evento)
                contadores[clave] = contadores.get(clave, 0) + 1
                intento = contadores[clave]
                codigo, lento = decidir(ruta, intento)
                with open(registro, "a", encoding="utf-8") as f:
                    f.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
                                        "metodo": self.command, "ruta": ruta, "id_evento": id_evento,
                                        "intento": intento, "codigo": codigo, "lento": lento},
                                       ensure_ascii=False) + "\n")
            if lento:
                time.sleep(demora_lento)
            cuerpo = json.dumps({"simulado": True, "ruta": ruta, "intento": intento}).encode()
            try:
                self.send_response(codigo)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(cuerpo)))
                self.end_headers()
                self.wfile.write(cuerpo)
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                pass  # el cliente ya cerró por tiempo agotado

        do_GET = do_POST = _atender

        def log_message(self, *args):
            pass

    servidor = ThreadingHTTPServer((HOST, puerto), Manejador)
    servidor.daemon_threads = True
    return servidor


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--puerto", type=int, required=True)
    ap.add_argument("--registro", required=True)
    ap.add_argument("--demora-lento", type=float, default=6.0)
    a = ap.parse_args()
    if a.puerto in (5678, 5679):
        raise SystemExit("puerto reservado para n8n")
    try:
        a.registro = str(registro_permitido(a.registro))
    except ValueError as e:
        raise SystemExit(str(e))
    print(f"escuchando en {HOST}:{a.puerto}", flush=True)
    crear_servidor(a.puerto, a.registro, a.demora_lento).serve_forever()
