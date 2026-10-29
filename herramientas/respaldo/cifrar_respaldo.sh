#!/bin/bash
# Cifra una carpeta con gpg (AES-256, simétrico) sin dejar un .tar en claro intermedio.
# Uso: bash cifrar_respaldo.sh <CARPETA_ORIGEN> <ARCHIVO_SALIDA.tar.gpg>
# - Se niega a sobrescribir un archivo de salida existente, también si aparece mientras se cifra: gpg escribe en un
#   archivo parcial propio y solo al final se mueve sin sobrescribir (mv -n); nunca se borra un archivo ajeno.
# - Comprueba el código de salida de tar Y de gpg (pipefail + PIPESTATUS); si falla cualquiera, o si se interrumpe
#   (Ctrl+C), borra su salida parcial.
# - Rechaza un origen que sea (o contenga) un enlace simbólico o una unión de Windows, también escrito con barra final:
#   tar guardaría solo el enlace, no el contenido. Rechaza también una salida dentro del propio origen.
# - La frase de paso la pide gpg en su propia ventana, sin eco: no va en el comando ni en el historial. Se pasa
#   --no-symkey-cache para que gpg-agent no la guarde. Solo para pruebas con archivos ficticios:
#   PRUEBA_FRASE_ARCHIVO=<archivo> (avisa siempre).
# - No muestra contenidos; solo el resultado.
set -u
set -o pipefail
[ $# -eq 2 ] || { echo "uso: $0 <CARPETA_ORIGEN> <ARCHIVO_SALIDA.tar.gpg>" >&2; exit 64; }
origen="$1"; salida="$2"
case "$salida" in -|"") echo "ERROR: la salida debe ser un archivo, no la salida estándar" >&2; exit 64;; esac
# Rutas que empiezan por guion: se anteponen «./» para que ninguna herramienta las lea como opciones.
case "$origen" in -*) origen="./$origen";; esac
case "$salida" in -*) salida="./$salida";; esac
# Git Bash en Windows: admite rutas C:\... o C:/... convirtiéndolas al formato POSIX que esperan tar y gpg.
if command -v cygpath >/dev/null 2>&1; then origen="$(cygpath -u "$origen")"; salida="$(cygpath -u "$salida")"; fi
# Sin barras finales: con «carpeta/» find y [ -L ] siguen el enlace y no lo ven.
while [ "${#origen}" -gt 1 ] && [ "${origen%/}" != "$origen" ]; do origen="${origen%/}"; done
[ -L "$origen" ] && { echo "ERROR: el origen es un enlace simbólico o una unión; indica la carpeta real" >&2; exit 65; }
[ -d "$origen" ] || { echo "ERROR: no existe la carpeta de origen" >&2; exit 66; }
if [ -e "$salida" ] || [ -L "$salida" ]; then echo "ERROR: el archivo de salida ya existe; no se sobrescribe" >&2; exit 73; fi
[ -d "$(dirname "$salida")" ] || { echo "ERROR: no existe la carpeta de destino" >&2; exit 66; }
if [ -n "$(find "$origen" -type l -print -quit)" ]; then
  echo "ERROR: el origen contiene enlaces simbólicos o uniones; tar guardaría solo el enlace. Sustitúyelos o exclúyelos" >&2; exit 65
fi
padre="$(cd "$(dirname "$origen")" && pwd -P)"; nombre="$(basename "$origen")"
origen_real="$padre/$nombre"; destino_real="$(cd "$(dirname "$salida")" && pwd -P)"
case "$destino_real/" in "$origen_real"/*) echo "ERROR: la salida no puede estar dentro del origen" >&2; exit 64;; esac
extra=()
if [ -n "${PRUEBA_FRASE_ARCHIVO:-}" ]; then
  echo "AVISO: MODO DE PRUEBA, frase leída de un archivo (PRUEBA_FRASE_ARCHIVO). No usar con respaldos reales" >&2
  extra=(--batch --pinentry-mode loopback --passphrase-file "$PRUEBA_FRASE_ARCHIVO")
fi
parcial="$(mktemp "$salida.parcial-XXXXXX")" || { echo "ERROR: no se pudo crear el archivo parcial" >&2; exit 73; }
terminado=0
trap '[ "$terminado" = 1 ] || rm -f -- "$parcial"' EXIT
trap 'echo "ERROR: interrumpido; salida parcial eliminada" >&2; exit 130' INT TERM HUP
tar -cf - -C "$padre" -- "$nombre" | gpg "${extra[@]}" --no-symkey-cache --yes --symmetric --cipher-algo AES256 \
  --s2k-digest-algo SHA512 --s2k-count 65011712 -o "$parcial"
estados=("${PIPESTATUS[@]}")
if [ "${estados[0]}" -ne 0 ] || [ "${estados[1]}" -ne 0 ]; then
  echo "ERROR: cifrado fallido (tar=${estados[0]}, gpg=${estados[1]}); salida parcial eliminada" >&2
  exit 1
fi
if [ -e "$salida" ] || [ -L "$salida" ]; then
  echo "ERROR: el archivo de salida apareció mientras se cifraba; no se sobrescribe y se descarta el cifrado" >&2; exit 73
fi
if ! mv -n -- "$parcial" "$salida" || [ -e "$parcial" ]; then
  echo "ERROR: no se pudo mover el cifrado a la salida (¿apareció un archivo con ese nombre?); no se sobrescribe y se descarta" >&2; exit 73
fi
terminado=1
echo "OK: cifrado completo (tar=0, gpg=0). Siguiente paso: verificar_respaldo.sh antes de borrar nada."
