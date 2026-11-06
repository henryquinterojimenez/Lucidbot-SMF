# Intervención única de Henry: tres cambios puntuales (2026-11-04)

Los tres archivos son reservados: los cambia Henry en su editor, no un agente. **Los cambios 1 y 2 habilitan la prueba; el 3 solo corrige la salida UTF-8 del hook** y se puede aplicar antes o después. Ninguno exige reemplazar un archivo completo. Antes de empezar, en PowerShell, desde la carpeta del repositorio:

```powershell
git status --short          # anota lo que ya estaba modificado
```

## Respaldo puntual (antes de cada cambio)

Cada respaldo lleva fecha y hora en el nombre y la orden se niega a escribir si ya existe, así que nunca sobrescribe uno anterior. Se guardan fuera del repositorio:

```powershell
$d = "..\respaldos-intervencion"; New-Item -ItemType Directory -Force $d | Out-Null
$s = Get-Date -Format "yyyyMMdd-HHmmss"
foreach ($f in "clientes/mi-futuro/politica.json","herramientas/hooks/proteger.py","docs/decisiones/README.md") {
  $dst = Join-Path $d ((($f -replace "[/\\]","__")) + ".$s")
  if (Test-Path $dst) { throw "ya existe $dst" } else { Copy-Item $f $dst }
}
Get-ChildItem $d
```

Además, los tres archivos están confirmados en Git (`1cd185e`): `git diff -- <ruta>` muestra exactamente lo que cambiaste.

## 1. `clientes/mi-futuro/politica.json`: una línea

Hoy `recursos_sandbox` está vacío, así que no hay entradas que conservar. Cambia solo la línea 5:

```diff
-  "recursos_sandbox": [],
+  "recursos_sandbox": ["lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11"],
```

Si en el futuro hubiera otras entradas, se añade esta cadena a la lista separándola con una coma. Las demás se conservan.

**Validar:**
```powershell
python -c "import json;json.load(open('clientes/mi-futuro/politica.json',encoding='utf-8'));print('JSON OK')"
python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11
#  -> PERMITIDO
python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246
#  -> BLOQUEADO (la cuenta entera no está autorizada)
python herramientas/botops/cli.py permitir mi-futuro escritura_externa --recurso lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11
#  -> BLOQUEADO (nivel 3)
```

**Restaurar sin perder cambios posteriores:** usa el respaldo fechado de este archivo (`..\respaldos-intervencion\clientes__mi-futuro__politica.json.<fecha-hora>`). Antes, compáralo con el actual: `git diff --no-index ..\respaldos-intervencion\clientes__mi-futuro__politica.json.<fecha-hora> clientes/mi-futuro/politica.json`. Si la diferencia es **solo** la línea de `recursos_sandbox`, copia el respaldo encima. Si aparece cualquier otra diferencia, alguien cambió el archivo después: no lo restaures entero; deshaz a mano solo la línea de `recursos_sandbox`. No uses `git checkout` sobre un archivo con trabajo ajeno.

**Esta entrada autoriza exclusivamente crear la carpeta.** Claude la crea, te da su id real y se detiene. Tú sustituyes la cadena por `lucidbot:1207246:carpeta:<id>:PRUEBAS-P2P3-2026-11`, con la misma validación. Solo entonces Claude construye el flujo mínimo.

## 2. Decisión 0017: un archivo nuevo y una fila en el índice

El texto completo está preparado en `docs/propuestas/2026-11-04-borrador-0017-pruebas-carpeta.md`. Revísalo y, si estás de acuerdo:

```powershell
git mv docs/propuestas/2026-11-04-borrador-0017-pruebas-carpeta.md docs/decisiones/0017-pruebas-carpeta-cuenta-real.md
```

Añade al final de la tabla de `docs/decisiones/README.md`, después de la fila 0016:

```
| 0017 | Pruebas de P-2/P-3 en una carpeta de la cuenta real de Mi Futuro: recurso por carpeta en dos pasos, nunca la cuenta; autorización registrada, no barrera técnica | aceptada | 2026-11-04 |
```

**Validar:** `python herramientas/validar_config.py` y `python -m unittest discover -s pruebas` (no deben cambiar).

**Restaurar sin perder cambios posteriores:** comprueba con `git diff -- docs/decisiones/0017-pruebas-carpeta-cuenta-real.md` y con `git log --oneline -- docs/decisiones/0017-pruebas-carpeta-cuenta-real.md` que nadie la editó después; solo si no hay cambios ajenos, haz `git mv docs/decisiones/0017-pruebas-carpeta-cuenta-real.md docs/propuestas/2026-11-04-borrador-0017-pruebas-carpeta.md`. Para el índice, usa el respaldo fechado de este archivo (`..\respaldos-intervencion\docs__decisiones__README.md.<fecha-hora>`). Antes, compáralo con el actual: `git diff --no-index ..\respaldos-intervencion\docs__decisiones__README.md.<fecha-hora> docs/decisiones/README.md`. Si la diferencia es **solo** la fila 0017, copia el respaldo encima. Si aparece cualquier otra diferencia, alguien cambió el archivo después: no lo restaures entero; deshaz a mano solo la fila 0017. No uses `git checkout` sobre un archivo con trabajo ajeno.

## 3. `herramientas/hooks/proteger.py`: una línea (UTF-8)

En `main()`, entre la línea 316 (`if motivo:`) y la 317 (`print(...)`), añade una sola línea con 8 espacios de sangría. El archivo usa finales de línea CRLF; tu editor los conserva:

```diff
     if motivo:
+        sys.stderr.reconfigure(encoding="utf-8")
         print(f"[TICDS BotOps] BLOQUEADO: {motivo}", file=sys.stderr)
         return 2
```

La prueba no necesita cambios: solo exige «BLOQUEADO», que es ASCII. Después, Claude reforzará la prueba para que también compruebe la tilde. Eso no es un archivo reservado.

**Validar:**
```powershell
cd pruebas
python -m unittest test_hook_y_segmentacion test_proteger_fp1 test_proteger_p32
python -X utf8 -m unittest test_hook_y_segmentacion test_proteger_fp1 test_proteger_p32
cd ..
python -m unittest discover -s pruebas
python -X utf8 -m unittest discover -s pruebas
```

Las cuatro órdenes deben terminar en OK. En una sesión de Claude Code, un bloqueo del hook debe mostrar «no está autorizado» con la tilde bien escrita.

**Restaurar sin perder cambios posteriores:** usa el respaldo fechado de este archivo (`..\respaldos-intervencion\herramientas__hooks__proteger.py.<fecha-hora>`). Antes, compáralo con el actual: `git diff --no-index ..\respaldos-intervencion\herramientas__hooks__proteger.py.<fecha-hora> herramientas/hooks/proteger.py`. Si la diferencia es **solo** la línea `sys.stderr.reconfigure(...)`, copia el respaldo encima. Si aparece cualquier otra diferencia, alguien cambió el archivo después: no lo restaures entero; deshaz a mano solo la línea `sys.stderr.reconfigure(...)`. No uses `git checkout` sobre un archivo con trabajo ajeno.

## 4. Antes del push (cuando quieras publicar): revisión local de secretos

No es configuración: es la revisión que el agente no puede hacer, porque exige cargar los valores reales y tú pediste no volver a usar la Key. En **tu** PowerShell, fuera de Claude Code:

```powershell
python herramientas/revisar_publicacion.py --desde de8faab --valores
```

- La primera parte es una **revisión por patrones**, y lo dice al imprimirse: **no garantiza** que no haya secretos.
- La segunda (`--valores`) busca el valor exacto de cada variable de `clientes/*/variables-esperadas.json`, también en base64 y codificado para URL, en cada blob nuevo de `de8faab..HEAD`. Lee los valores igual que el conector: primero el entorno y luego el archivo local.
- **Solo imprime nombres de variables y rutas, nunca valores.** Dentro de Claude Code se niega a ejecutarse.
- Termina con código 0 si no encuentra rutas sensibles ni valores, y con 1 en caso contrario.
- Si aparece la variable de la Key de Ajustes, **no hagas push**: el incidente §4 dice qué hacer.
- La Key de Ajustes solo se busca si figura en el catálogo de variables (`MIFUTURO_LUCIDBOT_KEY`) y está definida en tu entorno.

## Al terminar
Dile a Claude «aplicado». El contacto y la opción A ya están autorizados. El orden posterior está en la ficha, §8.1 (`clientes/mi-futuro/propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md`).
