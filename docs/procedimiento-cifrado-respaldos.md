# Procedimiento: cifrar y recuperar un respaldo local (2026-10-28)

**Para qué**: proteger una copia local que pueda contener secretos (por ejemplo, la carpeta privada de un cliente) sin dejar la frase de paso en el chat, en el historial de comandos ni en archivos.

**Herramientas** (Git Bash; gpg de Git for Windows, cifrado simétrico AES-256 con comprobación de integridad; `verificar_respaldo.sh` necesita además python 3):
- `herramientas/respaldo/cifrar_respaldo.sh`;
- `herramientas/respaldo/verificar_respaldo.sh`;
- `herramientas/respaldo/restaurar_respaldo.sh`.

**Probado con simulaciones** el 2026-10-28 con `herramientas/respaldo/probar_respaldo_sintetico.sh`: 63/63 comprobaciones, solo archivos y frase ficticios, con un GNUPGHOME aislado. Cubre:
- ocultos, carpetas ocultas, nombres con espacios, acentos o guion inicial, un archivo vacío y uno binario;
- negativa a sobrescribir, también si el destino aparece mientras se cifra (el archivo ajeno queda intacto) o es un enlace colgante; negativa a escribir la salida dentro del propio origen;
- fallos de `tar` y de `gpg` simulados al cifrar: detectados, con la salida parcial eliminada;
- frase incorrecta, archivo truncado al 90 %, archivo manipulado y archivo sin cifrar (`gpg --store`) al verificar y al recuperar: detectados (código 1), sin restos en claro;
- interrupción (TERM) al cifrar y al recuperar: sin parciales ni restos en claro;
- un `python` que termine con 0 sin comparar no produce OK;
- original cambiado después del respaldo: informe de faltantes, sobrantes y contenido distinto (código 2);
- enlaces simbólicos y uniones, dentro del origen o como el propio origen (también escrito con barra final, como lo deja el autocompletado): el cifrado los rechaza y la verificación no da OK;
- rutas de Windows (`C:\...`) con espacios.

**Sin probar**: la petición interactiva de la frase (la ventana de gpg), que gpg-agent no la guarde en caché con `--no-symkey-cache` (en modo de prueba no se puede demostrar) y cualquier respaldo real. **No se ha aplicado a ningún respaldo real.**

Ejecútalo en la terminal de Git Bash de la persona responsable, no a través del agente. La frase se escribe en la ventana que abre gpg, sin eco: no va en el comando, en el historial ni en archivos, y gpg no la guarda en caché (`--no-symkey-cache`), por lo que debería pedirla en cada paso (comprobarlo en el primer uso real). **No uses `PRUEBA_FRASE_ARCHIVO`**: es solo para las pruebas ficticias y, si está definida, los scripts muestran «AVISO: MODO DE PRUEBA». Si ves ese aviso con un respaldo real, detente, ejecuta `unset PRUEBA_FRASE_ARCHIVO` y repite.

## 1. Cifrar
```bash
bash herramientas/respaldo/cifrar_respaldo.sh "<CARPETA_DEL_RESPALDO>" "<DESTINO>.tar.gpg"
```
- `tar` envía el contenido directamente a gpg: no se crea ningún `.tar` en claro intermedio.
- Comprueba el resultado de `tar` **y** de `gpg`; si falla cualquiera, borra su salida parcial y termina con código 1.
- Si el destino ya existe, o aparece durante el cifrado, no lo toca (código 73).
- Si el origen es o contiene un enlace simbólico o una unión, se niega (código 65): tar guardaría solo el enlace. Si la salida estaría dentro del origen, se niega (código 64).
- Si se interrumpe (Ctrl+C), borra su salida parcial.

## 2. Verificar antes de borrar nada
```bash
bash herramientas/respaldo/verificar_respaldo.sh "<DESTINO>.tar.gpg" "<CARPETA_DEL_RESPALDO>" "<CARPETA_TEMPORAL_PADRE>"
```
- Restaura en una carpeta nueva `verif-respaldo-XXXXXX` dentro de la carpeta temporal indicada (por defecto `$TMPDIR` o `/tmp`).
- **Elige una carpeta padre local y privada**, no compartida ni sincronizada con la nube. En Git Bash, `chmod` no cambia los permisos de Windows: la carpeta temporal hereda los de su padre.
- Compara ruta relativa, tamaño y SHA-256 de cada archivo. Muestra solo los recuentos, las rutas que difieren y `RESULTADO: OK` (código 0) o `RESULTADO: NO COINCIDE` (código 2); nunca muestra contenidos. Un error de gpg o tar, incluido un archivo manipulado, truncado o que no estaba cifrado (gpg debe informar `DECRYPTION_OKAY`), termina con código 1.
- Compara archivos, no carpetas vacías ni permisos.
- **Copia temporal**: se borra sola al terminar, también si hay error. Con `CONSERVAR_RESTAURACION=1` delante del comando se conserva y se imprime su ruta, pero solo tras un resultado OK; ante un error o una diferencia se borra siempre. Después se retira con `rm -rf -- "<ruta impresa>"`.

Solo con `RESULTADO: OK` puede plantearse borrar la copia en claro, y **solo con una autorización expresa posterior**.

## 3. Recuperar
```bash
bash herramientas/respaldo/restaurar_respaldo.sh "<DESTINO>.tar.gpg" "<CARPETA_NUEVA>"
```
- La carpeta nueva no debe existir: si existe, termina con código 73.
- Comprueba gpg **y** tar, y que gpg descifró de verdad (`DECRYPTION_OKAY`). Con una frase incorrecta o un archivo dañado, manipulado, truncado o sin cifrar, termina con código 1 y borra la carpeta nueva entera, sin dejar restos parciales en claro. Lo mismo si se interrumpe con Ctrl+C.
- No uses `gpg -d … | tar -xf -` a mano: sin `pipefail`, un archivo manipulado puede terminar con código 0.

## 4. Respaldos de código futuros, sin secretos
- No copiar la carpeta del repositorio, porque arrastra las carpetas excluidas de Git, entre ellas los secretos.
- **Historia**: `git bundle create <archivo>.bundle main`, eligiendo explícitamente las referencias aptas. **No usar `--all`**: incluiría ramas de respaldo con material excluido, como `respaldo-pre-*`.
- **Trabajo sin commit**: un archivo con `git ls-files -m -o --exclude-standard`, que deja fuera lo ignorado.
- Comprobar el bundle con `git bundle verify` y listar sus referencias con `git bundle list-heads`.
