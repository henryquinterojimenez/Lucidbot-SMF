# Hook `proteger.py`: mensajes de bloqueo en UTF-8 (lo aplica Henry)

**Fecha**: 2026-11-04 · **Cliente**: comun · **Estado**: propuesto. El hook es un componente reservado y no lo edita un agente.

## Causa comprobada

Las 4 pruebas fallaban con `python -X utf8 -m unittest discover -s pruebas`. La reproducción con un evento ficticio está en el scratchpad de la sesión, en `repro_utf8.py`:

| Proceso padre | El hijo escribe en stderr | Resultado |
|---|---|---|
| Modo UTF-8 (`-X utf8`) | `no est\xe1 autorizado` (cp1252, la página de códigos de Windows cuando stderr es una tubería) | `UnicodeDecodeError` en el hilo lector; `r.stderr` es `None`, y la prueba falla con `TypeError` |
| Modo por defecto (cp1252) | igual | se decodifica bien, y la prueba pasa |

- **No es un fallo de la prueba ni de la consola.** Es del código: los procesos hijos escriben stderr en la página de códigos local.
- **Efecto real:** Claude Code lee el stderr del hook como UTF-8 y muestra «no est� autorizado» en el mensaje de bloqueo. Se observó en esta sesión el 2026-11-04.
- **Corregido ya, fuera de lo reservado:** `herramientas/botops/lanzar_mcp_n8n.py` (stderr en UTF-8) y su prueba, que ahora decodifica con `encoding="utf-8"` y no con la página local. Las 3 pruebas del lanzador pasan en los dos modos.

## Cambio que aplica Henry

`herramientas/hooks/proteger.py`, en `main()`:

```diff
     if motivo:
+        sys.stderr.reconfigure(encoding="utf-8")
         print(f"[TICDS BotOps] BLOQUEADO: {motivo}", file=sys.stderr)
         return 2
```

`pruebas/test_hook_y_segmentacion.py`, en `test_proceso_real_exit_code`, en las dos llamadas a `subprocess.run`:

```diff
-        r = subprocess.run([sys.executable, str(script)], input=evento, capture_output=True, text=True)
+        r = subprocess.run([sys.executable, str(script)], input=evento, capture_output=True, encoding="utf-8")
```

Los dos cambios van juntos: si solo se cambia la prueba, falla en los dos modos.

**Comprobación tras aplicarlo:**

```
python -m unittest discover -s pruebas
python -X utf8 -m unittest discover -s pruebas
```

Las dos órdenes deben dar OK.
