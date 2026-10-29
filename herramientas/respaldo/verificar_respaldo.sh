#!/bin/bash
# Verifica un respaldo cifrado: lo descifra en una carpeta temporal controlada y compara rutas, tamaños y SHA-256
# de cada archivo (incluidos ocultos y nombres con espacios) con la carpeta original.
# Uso: bash verificar_respaldo.sh <ARCHIVO.tar.gpg> <CARPETA_ORIGINAL> [CARPETA_TEMPORAL_PADRE]
# - Detecta fallos de gpg y de tar (pipefail + PIPESTATUS), incluido un archivo manipulado o truncado, y exige que gpg
#   informe DECRYPTION_OKAY: un archivo sin cifrar (por ejemplo, hecho con gpg --store) no se da por bueno.
# - Solo informa el resultado y las rutas que difieren; nunca muestra contenidos.
# - Los enlaces simbólicos y uniones no se siguen: si el original es o contiene uno (también escrito con barra final),
#   el resultado no es OK.
# - La copia restaurada (en claro) se borra al terminar, también si hay error o interrupción. Para conservarla y
#   revisarla a mano tras un resultado OK: CONSERVAR_RESTAURACION=1 (y después retirarla con:
#   rm -rf -- "<ruta que se imprime>"). Ante cualquier error o diferencia se borra siempre.
# - Los permisos de la carpeta temporal dependen de la carpeta padre (en Git Bash, chmod no cambia las ACL de Windows):
#   usa una carpeta local privada, no compartida ni sincronizada.
# - Necesita python 3 (solo biblioteca estándar). Solo para pruebas con archivos ficticios: PRUEBA_FRASE_ARCHIVO=<archivo>.
set -u
set -o pipefail
[ $# -ge 2 ] || { echo "uso: $0 <ARCHIVO.tar.gpg> <CARPETA_ORIGINAL> [CARPETA_TEMPORAL_PADRE]" >&2; exit 64; }
archivo="$1"; original="$2"; padre_tmp="${3:-${TMPDIR:-/tmp}}"
case "$archivo" in -*) archivo="./$archivo";; esac
case "$original" in -*) original="./$original";; esac
case "$padre_tmp" in -*) padre_tmp="./$padre_tmp";; esac
# Git Bash en Windows: admite rutas C:\... o C:/... convirtiéndolas al formato POSIX que esperan tar y gpg.
if command -v cygpath >/dev/null 2>&1; then archivo="$(cygpath -u "$archivo")"; original="$(cygpath -u "$original")"; padre_tmp="$(cygpath -u "$padre_tmp")"; fi
# Sin barras finales: con «carpeta/» [ -L ] sigue el enlace y no lo ve.
while [ "${#original}" -gt 1 ] && [ "${original%/}" != "$original" ]; do original="${original%/}"; done
[ -f "$archivo" ] || { echo "ERROR: no existe el archivo cifrado" >&2; exit 66; }
[ -L "$original" ] && { echo "ERROR: la carpeta original es un enlace simbólico o una unión; RESULTADO: NO COINCIDE" >&2; exit 2; }
[ -d "$original" ] || { echo "ERROR: no existe la carpeta original" >&2; exit 66; }
tmp="$(mktemp -d "$padre_tmp/verif-respaldo-XXXXXX")" || { echo "ERROR: no se pudo crear la carpeta temporal" >&2; exit 73; }
chmod 700 "$tmp"
estado_gpg="$tmp.estado-gpg"
resultado_ok=0
limpiar() {
  rm -f -- "$estado_gpg"
  if [ "${CONSERVAR_RESTAURACION:-0}" = 1 ] && [ "$resultado_ok" = 1 ]; then
    echo "Copia restaurada conservada en: $tmp (retírala con rm -rf -- \"$tmp\")"
  else
    rm -rf -- "$tmp"
  fi
}
trap limpiar EXIT
trap 'echo "ERROR: interrumpido; copia temporal eliminada" >&2; exit 130' INT TERM HUP
extra=()
if [ -n "${PRUEBA_FRASE_ARCHIVO:-}" ]; then
  echo "AVISO: MODO DE PRUEBA, frase leída de un archivo (PRUEBA_FRASE_ARCHIVO). No usar con respaldos reales" >&2
  extra=(--batch --pinentry-mode loopback --passphrase-file "$PRUEBA_FRASE_ARCHIVO")
fi
gpg "${extra[@]}" --no-symkey-cache --status-file "$estado_gpg" -d -- "$archivo" | tar -xf - -C "$tmp"
estados=("${PIPESTATUS[@]}")
if [ "${estados[0]}" -ne 0 ] || [ "${estados[1]}" -ne 0 ]; then
  echo "ERROR: restauración fallida (gpg=${estados[0]}, tar=${estados[1]}): frase incorrecta, archivo dañado, manipulado o incompleto" >&2
  exit 1
fi
if ! grep -q '^\[GNUPG:\] DECRYPTION_OKAY' "$estado_gpg"; then
  echo "ERROR: el archivo no estaba cifrado (gpg no descifró nada); no es un respaldo válido" >&2
  exit 1
fi
restaurado="$tmp/$(basename "$original")"
if [ -L "$restaurado" ] || [ ! -d "$restaurado" ]; then echo "ERROR: la restauración no contiene la carpeta esperada (o es un enlace)" >&2; exit 1; fi
salida_py="$(python -I -X utf8 - "$original" "$restaurado" <<'PY'
import hashlib, os, sys
def manifiesto(raiz):
    m = {}
    for d, subdirs, archivos in os.walk(raiz):  # os.walk no entra en carpetas enlazadas
        for n in archivos + [s for s in subdirs if os.path.islink(os.path.join(d, s))]:
            p = os.path.join(d, n)
            rel = os.path.relpath(p, raiz).replace(os.sep, "/")
            if os.path.islink(p):
                m[rel] = ("enlace", os.readlink(p))
                continue
            h = hashlib.sha256()
            with open(p, "rb") as f:
                for b in iter(lambda: f.read(1 << 20), b""):
                    h.update(b)
            m[rel] = (os.path.getsize(p), h.hexdigest())
    return m
a, b = manifiesto(sys.argv[1]), manifiesto(sys.argv[2])
faltan = sorted(set(a) - set(b)); sobran = sorted(set(b) - set(a))
distintos = sorted(k for k in set(a) & set(b) if a[k] != b[k])
enlaces = sorted(k for k in a if a[k][0] == "enlace")
print(f"Archivos en el original: {len(a)} | restaurados: {len(b)} | iguales (ruta, tamaño y SHA-256): {len(set(a) & set(b)) - len(distintos)}")
for titulo, lista in (("Faltan en la restauración", faltan), ("Sobran en la restauración", sobran),
                      ("Contenido distinto", distintos), ("Enlaces simbólicos en el original (no admitidos)", enlaces)):
    if lista:
        print(f"{titulo} ({len(lista)}):"); [print("  " + r) for r in lista]
if faltan or sobran or distintos or enlaces:
    print("RESULTADO: NO COINCIDE"); sys.exit(2)
print("RESULTADO: OK, la restauración es idéntica al original")
PY
)"
c=$?
printf '%s\n' "$salida_py"
# El OK exige el código 0 Y la línea de resultado: un python que termine con 0 sin comparar no basta.
if [ "$c" = 0 ] && printf '%s\n' "$salida_py" | grep -q '^RESULTADO: OK'; then
  resultado_ok=1
  exit 0
fi
[ "$c" = 0 ] && { echo "ERROR: la comparación no produjo resultado" >&2; exit 1; }
exit "$c"
