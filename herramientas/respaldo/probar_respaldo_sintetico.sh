#!/bin/bash
# Prueba sintetica de cifrar_respaldo.sh, verificar_respaldo.sh y restaurar_respaldo.sh. Solo archivos ficticios, frase
# ficticia y GNUPGHOME aislado (su gpg-agent se cierra al final y la carpeta de trabajo se borra).
# Uso: bash probar_respaldo_sintetico.sh <CARPETA_DE_TRABAJO_POSIX> (se crea y se borra w/ dentro de ella)
set -u
R="$(cd "$(dirname "$0")" && pwd)"
B="$1"; rm -rf -- "$B/w"; mkdir -p "$B/w"; cd "$B/w" || exit 1
export GNUPGHOME="$B/w/gnupg-aislado"; mkdir -p "$GNUPGHOME"; chmod 700 "$GNUPGHOME"
fin() { gpgconf --kill gpg-agent >/dev/null 2>&1; cd "$B" && rm -rf -- "$B/w"; }
trap fin EXIT
printf 'frase-ficticia-de-prueba-123\n' > frase_ok.txt; printf 'otra-frase-incorrecta\n' > frase_mala.txt
O="$B/w/origen ficticio"; mkdir -p "$O/sub carpeta/más profundo" "$O/.carpeta oculta"
printf 'hola\n' > "$O/nota.txt"; printf 'oculto\n' > "$O/.oculto.txt"
printf 'con espacios\n' > "$O/sub carpeta/archivo con espacios.md"; printf 'ñandú\n' > "$O/sub carpeta/más profundo/acentuado ñ.txt"
printf 'x\n' > "$O/.carpeta oculta/.doble oculto"; : > "$O/vacio.dat"; head -c 2000000 /dev/urandom > "$O/binario.bin"
T="$B/w/tmp-verif"; mkdir -p "$T"
n=0; f=0; ok(){ n=$((n+1)); if [ "$1" = 0 ]; then echo "  PASA: $2"; else f=$((f+1)); echo "  FALLA: $2"; fi; }
sin_restos() { [ -z "$(ls -A "$T")" ]; }
export PRUEBA_FRASE_ARCHIVO="$B/w/frase_ok.txt"
echo "1. Cifrado normal"; bash "$R/cifrar_respaldo.sh" "$O" "$B/w/r1.tar.gpg" 2>aviso.txt; ok $? "cifrado termina con 0"
grep -q "MODO DE PRUEBA" aviso.txt; ok $? "avisa del modo de prueba (PRUEBA_FRASE_ARCHIVO)"
ls r1.tar.gpg.parcial-* >/dev/null 2>&1; [ $? != 0 ]; ok $? "no quedan archivos parciales"
h1=$(sha256sum r1.tar.gpg | cut -c1-64)
echo "2. Verificacion normal"; out=$(bash "$R/verificar_respaldo.sh" "$B/w/r1.tar.gpg" "$O" "$T" 2>/dev/null); c=$?; echo "$out" | sed 's/^/     /'
ok $c "verificacion OK"; echo "$out" | grep -q "Archivos en el original: 7 | restaurados: 7 | iguales (ruta, tamaño y SHA-256): 7"; ok $? "7 archivos (ocultos, espacios, acentos, vacio, binario) iguales"
sin_restos; ok $? "carpeta temporal limpia tras verificar"
echo "3. No sobrescribe"; bash "$R/cifrar_respaldo.sh" "$O" "$B/w/r1.tar.gpg" 2>&1 | grep -v AVISO | sed 's/^/     /'; c=${PIPESTATUS[0]}
[ $c = 73 ]; ok $? "codigo 73 si la salida existe"; [ "$(sha256sum r1.tar.gpg | cut -c1-64)" = "$h1" ]; ok $? "archivo existente intacto"
echo "4. Frase incorrecta"; PRUEBA_FRASE_ARCHIVO="$B/w/frase_mala.txt" bash "$R/verificar_respaldo.sh" "$B/w/r1.tar.gpg" "$O" "$T" >/dev/null 2>&1; c=$?
[ $c = 1 ]; ok $? "falla con frase incorrecta"; sin_restos; ok $? "sin restos en claro"
echo "5. Archivo truncado al 90 % (ya hay texto en claro extraido cuando falla)"; t=$(( $(stat -c %s r1.tar.gpg) * 9 / 10 )); head -c $t r1.tar.gpg > trunc.tar.gpg
bash "$R/verificar_respaldo.sh" "$B/w/trunc.tar.gpg" "$O" "$T" >/dev/null 2>&1; c=$?; [ $c = 1 ]; ok $? "verificar falla con archivo truncado"; sin_restos; ok $? "sin restos en claro"
CONSERVAR_RESTAURACION=1 bash "$R/verificar_respaldo.sh" "$B/w/trunc.tar.gpg" "$O" "$T" >/dev/null 2>&1; sin_restos; ok $? "ante error no conserva restos aunque se pida CONSERVAR_RESTAURACION"
bash "$R/restaurar_respaldo.sh" "$B/w/trunc.tar.gpg" "$B/w/recup-trunc" >/dev/null 2>&1; c=$?; [ $c = 1 ]; ok $? "restaurar falla con archivo truncado"
[ ! -e recup-trunc ]; ok $? "restaurar borra los restos parciales en claro"
echo "6. Archivo manipulado (4 bytes cerca del final)"; cp r1.tar.gpg manip.tar.gpg; s=$(( $(stat -c %s manip.tar.gpg) - 40 )); printf 'XXXX' | dd of=manip.tar.gpg bs=1 seek=$s conv=notrunc 2>/dev/null
bash "$R/verificar_respaldo.sh" "$B/w/manip.tar.gpg" "$O" "$T" >/dev/null 2>&1; c=$?; [ $c = 1 ]; ok $? "verificar detecta la manipulacion"; sin_restos; ok $? "sin restos"
bash "$R/restaurar_respaldo.sh" "$B/w/manip.tar.gpg" "$B/w/recup-manip" >/dev/null 2>&1; c=$?; [ $c = 1 ]; ok $? "restaurar detecta la manipulacion"
[ ! -e recup-manip ]; ok $? "restaurar borra lo extraido de un archivo manipulado"
echo "7. Recuperacion correcta"; bash "$R/restaurar_respaldo.sh" "$B/w/r1.tar.gpg" "$B/w/recup ok" 2>/dev/null | sed 's/^/     /'; c=${PIPESTATUS[0]}
[ $c = 0 ]; ok $? "restaurar termina con 0"; diff -r "$O" "$B/w/recup ok/origen ficticio" >/dev/null; ok $? "lo recuperado es identico al original"
bash "$R/restaurar_respaldo.sh" "$B/w/r1.tar.gpg" "$B/w/recup ok" >/dev/null 2>&1; [ $? = 73 ]; ok $? "restaurar no reutiliza una carpeta existente (73)"
echo "8. Original cambiado tras el respaldo"; cp -r "$O" "$B/w/copia"; printf 'cambio\n' >> "$B/w/copia/sub carpeta/archivo con espacios.md"; printf 'nuevo\n' > "$B/w/copia/.nuevo oculto"; mv "$B/w/copia/nota.txt" "$B/w/copia/nota renombrada.txt"
mkdir -p "$B/w/cambiado"; mv "$B/w/copia" "$B/w/cambiado/origen ficticio"
out=$(bash "$R/verificar_respaldo.sh" "$B/w/r1.tar.gpg" "$B/w/cambiado/origen ficticio" "$T" 2>/dev/null); c=$?; echo "$out" | sed 's/^/     /'
[ $c = 2 ]; ok $? "codigo 2 NO COINCIDE"; echo "$out" | grep -q "^  sub carpeta/archivo con espacios.md$"; ok $? "lista el contenido distinto"
echo "$out" | grep -q "^  nota.txt$"; ok $? "lista el archivo que sobra en la restauracion"; echo "$out" | grep -q "^  .nuevo oculto$"; ok $? "lista el oculto que falta"
echo "9. Fallo de tar (simulado)"; mkdir -p shim_tar; printf '#!/bin/bash\necho falso >&2; exit 2\n' > shim_tar/tar; chmod +x shim_tar/tar
PATH="$B/w/shim_tar:$PATH" bash "$R/cifrar_respaldo.sh" "$O" "$B/w/r9.tar.gpg" >/dev/null 2>&1; c=$?
[ $c = 1 ]; ok $? "detecta tar != 0"; [ -z "$(ls r9.tar.gpg* 2>/dev/null)" ]; ok $? "salida parcial eliminada"
echo "10. Fallo de gpg (simulado tras escribir salida parcial)"; mkdir -p shim_gpg; printf '#!/bin/bash\nwhile [ $# -gt 0 ]; do [ "$1" = -o ] && { echo parcial > "$2"; }; shift; done; cat >/dev/null; exit 2\n' > shim_gpg/gpg; chmod +x shim_gpg/gpg
PATH="$B/w/shim_gpg:$PATH" bash "$R/cifrar_respaldo.sh" "$O" "$B/w/r10.tar.gpg" >/dev/null 2>&1; c=$?
[ $c = 1 ]; ok $? "detecta gpg != 0"; [ -z "$(ls r10.tar.gpg* 2>/dev/null)" ]; ok $? "salida parcial eliminada"
echo "11. tar falla al extraer (simulado)"; PATH="$B/w/shim_tar:$PATH" bash "$R/verificar_respaldo.sh" "$B/w/r1.tar.gpg" "$O" "$T" >/dev/null 2>&1; c=$?
[ $c = 1 ]; ok $? "detecta tar != 0 en la restauracion"; sin_restos; ok $? "sin restos"
echo "12. Carrera: el destino aparece mientras se cifra"; mkdir -p shim_carrera; G=$(command -v gpg)
printf '#!/bin/bash\necho ajeno > "%s/w/carrera.tar.gpg"\nexec "%s" "$@"\n' "$B" "$G" > shim_carrera/gpg; chmod +x shim_carrera/gpg
PATH="$B/w/shim_carrera:$PATH" bash "$R/cifrar_respaldo.sh" "$O" "$B/w/carrera.tar.gpg" >/dev/null 2>&1; c=$?
[ $c = 73 ]; ok $? "codigo 73"; [ "$(cat carrera.tar.gpg 2>/dev/null)" = ajeno ]; ok $? "el archivo ajeno sigue intacto"; [ -z "$(ls carrera.tar.gpg.parcial-* 2>/dev/null)" ]; ok $? "sin parciales"
echo "13. Conservar restauracion tras OK"; out=$(CONSERVAR_RESTAURACION=1 bash "$R/verificar_respaldo.sh" "$B/w/r1.tar.gpg" "$O" "$T" 2>/dev/null); c=$?; d=$(ls "$T" | head -1)
[ $c = 0 ] && [ -n "$d" ]; ok $? "se conserva tras OK"; echo "$out" | grep -qF "$T/$d"; ok $? "se imprime la ruta conservada"
rm -rf -- "$T/$d"; sin_restos; ok $? "retiro manual con rm -rf -- <ruta>"
echo "14. Rutas de Windows (C:\\... con espacios)"; WO=$(cygpath -w "$O"); WS=$(cygpath -w "$B/w")'\rw.tar.gpg'; WT=$(cygpath -w "$T")
bash "$R/cifrar_respaldo.sh" "$WO" "$WS" > /dev/null 2>&1; ok $? "cifra con rutas de Windows"
bash "$R/verificar_respaldo.sh" "$WS" "$WO" "$WT" >/dev/null 2>&1; ok $? "verifica con rutas de Windows"
gpg --batch --pinentry-mode loopback --passphrase-file "$PRUEBA_FRASE_ARCHIVO" -d rw.tar.gpg 2>/dev/null | tar -tf - | head -1 | grep -q "^origen ficticio/"; ok $? "el archivo guarda rutas relativas (origen ficticio/...)"
sin_restos; ok $? "sin restos"
echo "15. Entradas peligrosas"; bash "$R/cifrar_respaldo.sh" "$O" - >/dev/null 2>&1; [ $? = 64 ]; ok $? "rechaza '-' como salida"
mkdir -p "$B/w/-guion carpeta"; echo g > "$B/w/-guion carpeta/a.txt"; ( cd "$B/w" && bash "$R/cifrar_respaldo.sh" "-guion carpeta" "-guion.tar.gpg" >/dev/null 2>&1 ); c=$?
[ $c = 0 ]; ok $? "cifra una carpeta cuyo nombre empieza por guion"
( cd "$B/w" && bash "$R/verificar_respaldo.sh" "-guion.tar.gpg" "-guion carpeta" "$T" >/dev/null 2>&1 ); ok $? "verifica una carpeta cuyo nombre empieza por guion"
echo "16. Enlaces simbolicos"; mkdir -p "$B/w/fuera" "$B/w/con enlace"; echo objetivo > "$B/w/fuera/objetivo.txt"; echo a > "$B/w/con enlace/a.txt"
MSYS=winsymlinks:nativestrict ln -s "$B/w/fuera/objetivo.txt" "$B/w/con enlace/enlace.txt" 2>/dev/null
if [ -L "$B/w/con enlace/enlace.txt" ]; then
  bash "$R/cifrar_respaldo.sh" "$B/w/con enlace" "$B/w/enl.tar.gpg" >/dev/null 2>&1; [ $? = 65 ]; ok $? "cifrar rechaza origen con enlaces (65)"
  [ -z "$(ls enl.tar.gpg* 2>/dev/null)" ]; ok $? "sin salida"
  rm "$B/w/con enlace/enlace.txt"; bash "$R/cifrar_respaldo.sh" "$B/w/con enlace" "$B/w/enl.tar.gpg" >/dev/null 2>&1
  MSYS=winsymlinks:nativestrict ln -s "$B/w/fuera/objetivo.txt" "$B/w/con enlace/enlace.txt"
  out=$(bash "$R/verificar_respaldo.sh" "$B/w/enl.tar.gpg" "$B/w/con enlace" "$T" 2>/dev/null); c=$?
  [ $c = 2 ] && echo "$out" | grep -q "Enlaces simb"; ok $? "verificar no da OK si el original tiene enlaces"
else
  echo "  OMITIDA: este sistema no crea enlaces simbolicos nativos (modo desarrollador desactivado)"
fi
echo "17. Origen que es un enlace, escrito con barra final"; mkdir -p "$B/w/real dir"; echo r > "$B/w/real dir/r.txt"
MSYS=winsymlinks:nativestrict ln -s "$B/w/real dir" "$B/w/dir enlazado" 2>/dev/null
if [ -L "$B/w/dir enlazado" ]; then
  bash "$R/cifrar_respaldo.sh" "$B/w/dir enlazado/" "$B/w/e17.tar.gpg" >/dev/null 2>&1; [ $? = 65 ]; ok $? "cifrar rechaza el origen enlazado con barra final (65)"
  bash "$R/cifrar_respaldo.sh" "$(cygpath -w "$B/w/dir enlazado")\\" "$B/w/e17.tar.gpg" >/dev/null 2>&1; [ $? = 65 ]; ok $? "cifrar lo rechaza con ruta de Windows y barra final (65)"
  [ -z "$(ls e17.tar.gpg* 2>/dev/null)" ]; ok $? "sin salida"
  bash "$R/verificar_respaldo.sh" "$B/w/r1.tar.gpg" "$B/w/dir enlazado/" "$T" >/dev/null 2>&1; [ $? = 2 ]; ok $? "verificar no da OK con un original enlazado y barra final"
else
  echo "  OMITIDA: este sistema no crea enlaces simbolicos nativos"
fi
echo "18. Archivo sin cifrar (gpg --store) con el nombre del respaldo"; tar -cf - -C "$B/w" "origen ficticio" | gpg --batch --store -o "$B/w/store.tar.gpg" 2>/dev/null
bash "$R/restaurar_respaldo.sh" "$B/w/store.tar.gpg" "$B/w/recup-store" >/dev/null 2>&1; [ $? = 1 ]; ok $? "restaurar rechaza un archivo sin cifrar"; [ ! -e recup-store ]; ok $? "sin restos"
bash "$R/verificar_respaldo.sh" "$B/w/store.tar.gpg" "$O" "$T" >/dev/null 2>&1; [ $? = 1 ]; ok $? "verificar rechaza un archivo sin cifrar"; sin_restos; ok $? "sin restos"
echo "19. Salida dentro del propio origen"; bash "$R/cifrar_respaldo.sh" "$O" "$O/dentro.tar.gpg" >/dev/null 2>&1; [ $? = 64 ]; ok $? "rechazada (64)"; [ -z "$(ls "$O"/dentro.tar.gpg* 2>/dev/null)" ]; ok $? "sin salida"
echo "20. Salida que es un enlace colgante"; MSYS=winsymlinks:nativestrict ln -s "$B/w/no-existe.bin" "$B/w/colgante.tar.gpg" 2>/dev/null
if [ -L "$B/w/colgante.tar.gpg" ]; then
  out=$(bash "$R/cifrar_respaldo.sh" "$O" "$B/w/colgante.tar.gpg" 2>&1); c=$?; [ $c = 73 ] && echo "$out" | grep -q "ya existe"; ok $? "73 con mensaje correcto"
else
  echo "  OMITIDA: este sistema no crea enlaces simbolicos nativos"
fi
echo "21. Interrupcion (TERM) durante la recuperacion y el cifrado"; mkdir -p "$B/w/grande/g"; head -c 40000000 /dev/urandom > "$B/w/grande/g/g1.bin"
bash "$R/cifrar_respaldo.sh" "$B/w/grande/g" "$B/w/g.tar.gpg" >/dev/null 2>&1
bash "$R/restaurar_respaldo.sh" "$B/w/g.tar.gpg" "$B/w/recup-int" >/dev/null 2>&1 & p=$!; sleep 1; kill -TERM $p 2>/dev/null; wait $p; c=$?
{ [ ! -e recup-int ] || { [ $c = 0 ] && cmp -s "$B/w/grande/g/g1.bin" "$B/w/recup-int/g/g1.bin"; }; }; ok $? "restaurar interrumpido no deja restos parciales (rc=$c)"
bash "$R/cifrar_respaldo.sh" "$B/w/grande/g" "$B/w/g2.tar.gpg" >/dev/null 2>&1 & p=$!; sleep 1; kill -TERM $p 2>/dev/null; wait $p; c=$?
{ [ -z "$(ls g2.tar.gpg.parcial-* 2>/dev/null)" ] && { [ $c != 0 ] || [ -e g2.tar.gpg ]; }; }; ok $? "cifrar interrumpido no deja el parcial (rc=$c)"
echo "22. python falso que termina con 0 sin comparar"; mkdir -p shim_py; printf '#!/bin/bash\ncat >/dev/null; exit 0\n' > shim_py/python; chmod +x shim_py/python
PATH="$B/w/shim_py:$PATH" bash "$R/verificar_respaldo.sh" "$B/w/r1.tar.gpg" "$O" "$T" >/dev/null 2>&1; [ $? != 0 ]; ok $? "sin la linea RESULTADO: OK no hay codigo 0"; sin_restos; ok $? "sin restos"
echo "RESUMEN: $((n-f))/$n pasan"; [ $f = 0 ]
