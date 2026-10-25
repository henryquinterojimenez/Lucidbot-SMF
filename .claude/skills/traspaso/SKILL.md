---
name: traspaso
description: Guarda un traspaso de la sesión (objetivo, cliente, estado, decisiones, evidencias, pruebas, bloqueos y siguiente acción, separando lo terminado, lo propuesto y lo pendiente) para retomar el trabajo en otra sesión, agente o computador. Úsalo al completar una tarea, registrar una decisión importante o encontrar un bloqueo, y siempre que el usuario lo pida.
argument-hint: [tarea_id]
---
# Traspaso

Formato y reglas: `docs/decisiones/0011-traspaso-persistente.md`.

1. Comprueba el estado real antes de escribir: `git status` y `python herramientas/botops/cli.py traspaso inicio`.
2. Arma un JSON con todos estos campos:
   - `tarea_id`: formato `T-AAAAMMDD-NN`; usa `$0` o el de `tareas/registro.md`.
   - `objetivo`.
   - `cliente`: un id de `clientes/` o `comun`. Nunca mezcles dos clientes.
   - `estado`: `pendiente`, `en_curso`, `bloqueada`, `en_revision`, `hecha` o `descartada`.
   - Listas `terminado`, `propuesto`, `pendiente`, `decisiones`, `evidencias`, `pruebas` y `bloqueos`.
   - `siguiente_accion`.
3. Qué va en cada lista:
   - **Terminado**: solo lo hecho y comprobado.
   - **Propuesto**: escrito pero no aplicado ni aprobado.
   - **Pendiente**: lo que falta y quién lo hace.
   - En `evidencias`, pon cada ruta entre backticks.
   - En `pruebas`, pon el comando y su resultado real. No pongas un resultado que no viste.
4. **Nunca** incluyas secretos, tokens, datos personales ni contenido de conversaciones de clientes. El guardado aplica `redactar()`, pero no dependas de eso.
   - Opcionales: `ronda` (`R-AAAAMMDD-NN`, debe existir en el supervisor) y `huellas`, una **lista de etiquetas** (`["settings", "cuerpo_aviso"]`): el traspaso calcula cada huella desde su artefacto y no acepta valores. En el texto libre, una huella o un identificador de ronda se siguen redactando.
5. Guarda con `python herramientas/botops/cli.py traspaso guardar`, pasando el JSON por la entrada estándar. Cada guardado crea un archivo nuevo en `tareas/traspasos/` y nunca sobrescribe otro.
6. Informa al usuario de la ruta y del estado de sincronización que devuelve el comando. Guardar **no** sube nada a GitHub. No hagas commit ni push sin que te lo pidan.
