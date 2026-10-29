#!/bin/bash
# Recupera un respaldo cifrado en una carpeta NUEVA, detectando fallos de gpg y de tar.
# Uso: bash restaurar_respaldo.sh <ARCHIVO.tar.gpg> <CARPETA_DESTINO_NUEVA>
# - La carpeta de destino no debe existir: se crea y nunca se mezcla con otra.
# - Comprueba el código de salida de gpg Y de tar (pipefail + PIPESTATUS) y que gpg informó DECRYPTION_OKAY: un archivo
#   manipulado, truncado, sin cifrar (por ejemplo, hecho con gpg --store) o una frase incorrecta terminan con código 1.
#   Ante cualquier fallo o interrupción (Ctrl+C) la carpeta de destino se borra entera, sin restos parciales en claro.
# - La frase la pide gpg en su propia ventana, sin eco y sin caché. Solo para pruebas con archivos ficticios:
#   PRUEBA_FRASE_ARCHIVO=<archivo> (avisa siempre).
set -u
set -o pipefail
[ $# -eq 2 ] || { echo "uso: $0 <ARCHIVO.tar.gpg> <CARPETA_DESTINO_NUEVA>" >&2; exit 64; }
archivo="$1"; destino="$2"
case "$archivo" in -*) archivo="./$archivo";; esac
case "$destino" in -*) destino="./$destino";; esac
# Git Bash en Windows: admite rutas C:\... o C:/... convirtiéndolas al formato POSIX que esperan tar y gpg.
if command -v cygpath >/dev/null 2>&1; then archivo="$(cygpath -u "$archivo")"; destino="$(cygpath -u "$destino")"; fi
[ -f "$archivo" ] || { echo "ERROR: no existe el archivo cifrado" >&2; exit 66; }
if [ -e "$destino" ] || [ -L "$destino" ]; then echo "ERROR: la carpeta de destino ya existe; usa una nueva" >&2; exit 73; fi
mkdir -- "$destino" || { echo "ERROR: no se pudo crear la carpeta de destino" >&2; exit 73; }
estado_gpg="$(mktemp "${TMPDIR:-/tmp}/estado-gpg-XXXXXX")" || { rmdir -- "$destino"; echo "ERROR: no se pudo crear un temporal" >&2; exit 73; }
terminado=0
trap 'rm -f -- "$estado_gpg"; [ "$terminado" = 1 ] || rm -rf -- "$destino"' EXIT
trap 'echo "ERROR: interrumpido; restos parciales eliminados" >&2; exit 130' INT TERM HUP
extra=()
if [ -n "${PRUEBA_FRASE_ARCHIVO:-}" ]; then
  echo "AVISO: MODO DE PRUEBA, frase leída de un archivo (PRUEBA_FRASE_ARCHIVO). No usar con respaldos reales" >&2
  extra=(--batch --pinentry-mode loopback --passphrase-file "$PRUEBA_FRASE_ARCHIVO")
fi
gpg "${extra[@]}" --no-symkey-cache --status-file "$estado_gpg" -d -- "$archivo" | tar -xf - -C "$destino"
estados=("${PIPESTATUS[@]}")
if [ "${estados[0]}" -ne 0 ] || [ "${estados[1]}" -ne 0 ]; then
  echo "ERROR: recuperación fallida (gpg=${estados[0]}, tar=${estados[1]}): frase incorrecta, archivo dañado, manipulado o incompleto; restos parciales eliminados" >&2
  exit 1
fi
if ! grep -q '^\[GNUPG:\] DECRYPTION_OKAY' "$estado_gpg"; then
  echo "ERROR: el archivo no estaba cifrado (gpg no descifró nada); no es un respaldo válido. Restos eliminados" >&2
  exit 1
fi
terminado=1
echo "OK: recuperado en $destino (gpg=0, tar=0, descifrado comprobado)"
