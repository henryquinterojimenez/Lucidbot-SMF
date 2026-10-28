# Procedimiento: cifrar y recuperar un respaldo local (2026-10-28)

**Para qué**: proteger una copia local que pueda contener secretos (por ejemplo, la carpeta privada de un cliente) sin dejar la frase de paso en el chat, en el historial de comandos ni en archivos.

**Probado** el 2026-10-28 con archivos ficticios y herramientas ya instaladas: gpg de Git for Windows, cifrado simétrico AES-256 con comprobación de integridad.
- Cifrado y recuperación con huellas SHA-256 idénticas.
- El texto ficticio no aparece en el archivo cifrado.
- Una frase equivocada y un archivo dañado se rechazan (código de salida 2).

**No se ha aplicado a ningún respaldo real.**

## 1. Cifrar
Lo ejecuta **la persona responsable**, en su propia terminal de Git Bash, no a través del agente. La frase se escribe en la ventana que abre gpg, sin eco: no se pone en el comando.

```bash
cd "<CARPETA_PADRE_DEL_RESPALDO>"
tar -cf - "<NOMBRE_DEL_RESPALDO>" | gpg --symmetric --cipher-algo AES256 --s2k-digest-algo SHA512 --s2k-count 65011712 -o "<NOMBRE_DEL_RESPALDO>.tar.gpg"
```
`tar` envía el contenido directamente a gpg, así que no se crea ningún `.tar` en claro intermedio.

## 2. Comprobar antes de borrar nada
```bash
gpg -d "<NOMBRE_DEL_RESPALDO>.tar.gpg" | tar -tf - | wc -l
find "<NOMBRE_DEL_RESPALDO>" | wc -l
```
gpg vuelve a pedir la frase. Los dos números deben coincidir; si no, no se borra nada. La copia en claro **solo se borra con una autorización expresa posterior**.

## 3. Recuperar
```bash
mkdir restaurado && gpg -d "<NOMBRE_DEL_RESPALDO>.tar.gpg" | tar -xf - -C restaurado
```

## 4. Respaldos de código futuros, sin secretos
- No copiar la carpeta del repositorio, porque arrastra las carpetas excluidas de Git, entre ellas los secretos.
- **Historia**: `git bundle create <archivo>.bundle main`, eligiendo explícitamente las referencias aptas. **No usar `--all`**: incluiría ramas de respaldo con material excluido, como `respaldo-pre-*`.
- **Trabajo sin commit**: un archivo con `git ls-files -m -o --exclude-standard`, que deja fuera lo ignorado.
- Comprobar el bundle con `git bundle verify` y listar sus referencias con `git bundle list-heads`.
