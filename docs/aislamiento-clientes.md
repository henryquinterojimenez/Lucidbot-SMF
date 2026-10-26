# Separación entre clientes: controles activos y hallazgos abiertos

**Fecha**: 2026-10-26 · **Versión descrita**: la del último commit (sin el código apartado de T-20261025-36) · Desarrolla la regla 1 de `AGENTS.md`; no la sustituye.

**No hay aislamiento suficiente ni absoluto.** Este documento describe solo lo que el código activo hace, comprobado con pruebas sintéticas aisladas el 2026-10-26. Que pasen las pruebas existentes no demuestra la separación: hay hallazgos altos abiertos (§3).

## 1. Controles activos y comprobados
| Control | Qué hace realmente | Qué no hace |
|---|---|---|
| `aislamiento.ruta_cliente(cliente, relativa)` | Rechaza rutas que salen de `clientes/<id>/`: `..`, absolutas, espacio de nombres NT, UNC y junctions dentro de la carpeta (resuelve la ruta y compara) | No detecta un **enlace duro** a un archivo de otro cliente ni una carpeta `clientes/<id>` que sea en sí una **junction** hacia otro cliente (ambos aceptados en la prueba). Solo protege a quien la llama |
| `aislamiento.cargar_politica(cliente)` | Comprueba que `politica.json` declare el mismo cliente | — |
| `aislamiento.credencial(politica, nombre)` | Solo lee variables con el prefijo del cliente (pedir `BETA_X` desde alfa lee `ALFA_BETA_X`) | No comprueba que dos clientes tengan prefijos distintos ni que uno no contenga al otro |
| `secretos.estado_credenciales()` | Solo consulta variables con el prefijo del cliente | — |
| `preparar_muestra` | Lee y escribe con `ruta_cliente()` dentro de la carpeta del cliente | Hereda los límites de `ruta_cliente()` |
| Hook `herramientas/hooks/proteger.py` | Bloquea a Claude Code escribir en otra carpeta de cliente **solo si hay cliente activo** (`BOTOPS_CLIENTE` o `.claude/cliente-activo`), y editar cualquier `politica.json` | Compara texto: no resuelve enlaces. Sin cliente activo no limita. No ve otros programas |
| `.gitignore` | Excluye `clientes/*/privado/`, el archivo de variables, conversaciones, exportaciones y respaldos | — |
| Traspaso | Exige un cliente válido | — |

## 2. Lo que el código activo **no** controla
- **Registro de tareas (`Supervisor.crear`)**: no valida las rutas por cliente. Acepta que una tarea de un cliente declare `clientes/<otro>/` directamente (comprobado).
- **Huella de entrega (`Supervisor._huella`) y conjunto probado (`_conjunto_probado`)**: recorren con `rglob` las carpetas declaradas y `herramientas/`, `pruebas/` y `conectores/`, y siguen junctions y enlaces duros. Con una junction o un enlace duro hacia otro cliente, la huella lee sus archivos (comprobado: la huella cambia al modificar el archivo del otro cliente). Si una tarea declara una carpeta de cliente entera, la huella lee todo su contenido, incluida la carpeta privada.
- **Decisiones H**: no tienen cliente; una decisión puede desbloquear tareas de cualquier cliente.
- **Temporales y destinos externos**: no hay una función activa que los limite por cliente.
- **`validar_id`** acepta un id con salto de línea final.

## 3. Hallazgos abiertos (gravedad sin rebajar)
| Hallazgo | Gravedad | Afecta | Origen |
|---|---|---|---|
| `crear()` acepta archivos de la carpeta de otro cliente | **Alta** | Supervisor activo | Evaluaciones 1-3 de T-36; comprobado de nuevo el 2026-10-26 |
| Una carpeta declarada con una junction o un enlace duro hacia otro cliente se acepta y la huella lee sus archivos; `_conjunto_probado` también entra por junctions | **Alta** | Supervisor activo **y** el código apartado de T-36 | Cuarta evaluación de T-36 (H-1); comprobado en el activo con una prueba sintética aislada |
| `ruta_cliente()` acepta enlaces duros y una carpeta de cliente que es una junction | **Alta** | Código activo | Prueba sintética del 2026-10-26 |
| Prefijos de credenciales que se solapan no se detectan | Media | Código activo | T-36 (corregido solo en el código apartado) |
| Decisiones H sin cliente | Media | Supervisor activo | T-36 (corregido solo en el código apartado) |
| Declarar la carpeta padre esquiva los archivos solo de personas; `CONIN$`/`CONOUT$`; «comun» como id | Baja | Código apartado de T-36 (en el activo no hay lista de permitidos que eludir) | Cuarta evaluación de T-36 |

Hoy no hay ningún enlace, junction ni enlace duro en el repositorio (revisión de metadatos del 2026-10-26, 551 entradas). Los hallazgos exigen que alguien con el mismo usuario de Windows los cree, o un error al declarar una tarea.

## 4. Regla de procedimiento mientras sigan abiertos (P44)
- No se hacen entregas de tareas que declaren carpetas completas de clientes (la huella las recorrería). Una tarea de cliente declara archivos concretos.
- Antes de entregar, no debe haber enlaces ni junctions en el repositorio.
- No se declara aislamiento suficiente por pasar las pruebas existentes.

## 5. Código apartado de T-36 (referencia, no activo)
Correcciones 2 y 3 en `git stash` y en un respaldo local fuera del repositorio (`DESARROLLOS_IA/respaldos-ticds-botops/t36-codigo-apartado/`, recuperación comprobada). Henry decidió conservarlo como referencia sin activarlo; no hay corrección ni tarea nueva autorizada.

## 6. Límites del mismo usuario de Windows
Todo corre con un solo usuario y en un solo repositorio: cualquier proceso de ese usuario puede leer todas las carpetas y el archivo de variables, y crear enlaces. Los controles de BotOps reducen errores; no son una barrera del sistema operativo. Solo usuarios o equipos distintos por cliente lo serían.

## 7. Reglas de procedimiento
- Toda tarea, delegación, consulta, informe y traspaso declara su cliente; si falta, se pregunta antes de acceder a datos.
- A un subagente se le pasa solo la carpeta de ese cliente y el conocimiento común necesario.
- No se suponen instancias compartidas entre clientes (n8n, Odoo).
- Prefijos: fijado `MIFUTURO_`; propuestos `TORTASNEGLE_` y `MEDICINANUCLEAR_` hasta que Henry cree su `politica.json`.
