# Separación entre clientes: controles activos y hallazgos abiertos

**Fecha**: 2026-10-27 · **Versión descrita**: el árbol de trabajo con la corrección de T-20261027-28 (sin commit y **pendiente de evaluación independiente**; sin el código apartado de T-20261025-36) · Desarrolla la regla 1 de `AGENTS.md`; no la sustituye.

**No hay aislamiento absoluto.** Este documento describe solo lo que hace el código activo, comprobado con pruebas sintéticas en directorios temporales (`pruebas/test_separacion_activa.py`). Los tres hallazgos altos de la versión anterior tienen corrección en el código (§2), pero quedan **corregidos en código, pendientes de evaluación** hasta que un evaluador independiente los apruebe. Los controles reducen errores dentro del mismo usuario de Windows; no son una barrera del sistema operativo (§6).

## 1. Controles activos y comprobados
| Control | Qué hace realmente | Qué no hace |
|---|---|---|
| `aislamiento.validar_id(cliente)` | `fullmatch` de `[a-z0-9]+(-[a-z0-9]+)*`: rechaza un salto de línea final, mayúsculas, `_plantilla` y el id reservado «comun» | — |
| `aislamiento.segmentos_relativos(ruta)` | Cierre por defecto sobre el texto: solo segmentos `[A-Za-z0-9_.-]`, separador `/` o `\`. Rechaza absolutas, UNC, espacio de nombres NT (`\\?\`, `\\.\`, `\??\`), relativas a unidad (`C:x`), flujos alternos, `.`, `..`, segmentos vacíos, punto final, nombres cortos 8.3 (`~`), nombres de dispositivo (`CON`, `NUL`, `COM1`, `CONIN$`, `CONOUT$`…), controles, espacios y todo lo no ASCII | Rechaza también nombres legítimos con espacios o tildes (decisión de cierre por defecto) |
| `aislamiento.sin_enlaces_en_ruta(base, segmentos)` | Recorre cada tramo desde `base` con `lstat`: falla si alguno es enlace simbólico, junction u otro punto de reparse que redirige el nombre (`st_reparse_tag`, y `os.path.isjunction` si existe; Python 3.14 instalado). Después compara la ruta efectiva (`realpath`) con la escrita | No comprueba `base` ni lo que hay por encima: es la raíz de confianza |
| `aislamiento.sin_enlace_duro(ruta)` | Falla si un archivo regular tiene `st_nlink > 1` | Rechaza también enlaces duros inofensivos (cierre por defecto) |
| `aislamiento.recorrer_sin_enlaces(carpeta)` | Lista archivos con `os.scandir` sin seguir enlaces; ante un enlace, junction o entrada rara **falla** (no la salta: una huella que ignorara en silencio un archivo daría por válida una entrega cambiada) | — |
| `aislamiento.ruta_de_tarea(cliente, ruta)` | Ámbito de una ruta declarada por una tarea: (1) nunca un archivo de `RESERVADOS` ni una carpeta que lo contenga; (2) `clientes/<id>/…` solo si `<id>` es el cliente de la tarea, nunca la carpeta entera ni desde una tarea «comun»; (3) fuera de `clientes/`, solo recursos comunes de una lista de permitidos; (4) ningún tramo es un enlace; una carpeta declarada no puede contener enlaces ni archivos con varios enlaces duros | Ver §2 «Qué sigue sin controlar» |
| `aislamiento.RESERVADOS` (lista única) | `.claude/settings.json`, `.claude/settings.local.json`, `tareas/supervisor/estado.json`, `clientes/*/politica.json`, `clientes/*/privado`. Declarar `clientes/<id>/`, `.claude/`, `tareas/` o `tareas/supervisor/` se rechaza porque los contiene | No incluye `herramientas/hooks/` (tareas «comun» anteriores lo declararon; lo sigue protegiendo el procedimiento) |
| Recursos comunes permitidos | Tarea de cliente: `docs`, `tareas`, `herramientas`, `pruebas`, `conectores`, `conocimiento`. Tarea «comun»: además `motores`, `.claude`, `clientes/_plantilla`, `AGENTS.md`, `CLAUDE.md`, `README.md`, `.gitignore`, `.gitattributes` | Una tarea de cliente sí puede escribir en `conocimiento/`: la anonimización (regla 1) sigue siendo de procedimiento |
| `Supervisor.crear` | Exige un cliente con carpeta en `clientes/` (que no sea un enlace) o «comun», `archivos` como lista, y valida cada ruta con `ruta_de_tarea`; guarda la ruta normalizada (`/`) | — |
| `Supervisor._huella` (entregar y evaluar) | Vuelve a validar el ámbito de cada ruta con el cliente de la tarea (por si cambió el disco o el estado), recorre sin seguir enlaces y comprueba enlaces duros justo antes de leer cada archivo. Con un enlace, falla y no se entrega | Ver TOCTOU en §2 |
| `Supervisor._conjunto_probado` | `herramientas/`, `pruebas/` y `conectores/` sin seguir enlaces: si alguna es o contiene un enlace, junction o enlace duro (en `.py`/`.json`), falla | — |
| `Supervisor._solapan` (conflicto de escritura) | Compara sin distinguir mayúsculas | — |
| `aislamiento.carpeta_cliente` / `ruta_cliente` | `clientes/` y `clientes/<id>` no pueden ser enlaces; la ruta relativa pasa `segmentos_relativos`, ningún tramo puede ser un enlace y el destino no puede tener varios enlaces duros; se mantiene la comprobación de que no sale de la carpeta | Solo protege a quien la llama (hoy `preparar_muestra` y `secretos`) |
| `aislamiento.cargar_politica(cliente)` | Comprueba que `politica.json` declare el mismo cliente | — |
| `aislamiento.credencial(politica, nombre)` | Solo lee variables con el prefijo del cliente | No comprueba que dos clientes tengan prefijos distintos ni que uno no contenga al otro |
| `secretos.estado_credenciales()` | Solo consulta variables con el prefijo del cliente | — |
| Hook `herramientas/hooks/proteger.py` | Bloquea a Claude Code escribir en otra carpeta de cliente **solo si hay cliente activo**, y editar cualquier `politica.json` | Compara texto: no resuelve enlaces. Sin cliente activo no limita. No ve otros programas |
| `.gitignore` | Excluye `clientes/*/privado/`, el archivo de variables, conversaciones, exportaciones y respaldos | — |
| Traspaso | Exige un cliente válido | — |

**Decisión sobre enlaces: se rechazan, no se siguen ni se saltan.** Seguirlos es el fallo original. Saltarlos haría que la huella ignorara en silencio archivos que sí están en la carpeta declarada, y una entrega cambiada por ahí pasaría por válida. Rechazar obliga a quitar el enlace antes de entregar, que ya era la regla P44.

**Compatibilidad con las tareas reales** (lectura de `tareas/supervisor/estado.json` sin modificarlo, 2026-10-27): de 481 rutas declaradas, 479 pasan las reglas nuevas y todas las tareas no terminadas son válidas. Dos tareas **completadas** se rechazarían si se crearan hoy: T-20261024-28 (`.git/`: no es un recurso permitido; la huella habría leído todo el historial) y T-20261024-37 (tarea «comun» con un archivo de `clientes/mi-futuro/`: hoy se declararía con cliente `mi-futuro`). El estado guardado no cambia; solo afectaría si se volvieran a entregar. El conjunto probado real (`herramientas/`, `pruebas/`, `conectores/`) no tiene enlaces ni enlaces duros.

## 2. Lo que el código activo **no** controla
- **Mismo usuario de Windows (§6)**: cualquier proceso del usuario puede leer todo y crear enlaces; estos controles solo cubren lo que pasa por BotOps.
- **Carrera entre comprobar y leer (TOCTOU)**: la huella comprueba cada tramo y cada archivo justo antes de leerlo, pero un proceso del mismo usuario puede sustituir un archivo por un enlace entre la comprobación y la lectura. No se abre con `O_NOFOLLOW`/sin reparse (no hay forma portable en la biblioteca estándar).
- **Raíz y carpetas por encima**: no se comprueba si la raíz del repositorio (o lo que hay por encima) es un enlace; es la raíz de confianza.
- **Lecturas fuera del supervisor**: un agente o un programa que lea archivos directamente no pasa por `ruta_de_tarea`; el hook compara texto y no resuelve enlaces.
- **Decisiones H**: no tienen cliente; una decisión puede desbloquear tareas de cualquier cliente.
- **Temporales y destinos externos**: no hay una función activa que los limite por cliente.
- **`_no_declarados`** (cambios de código sin dueño) usa la salida de Git como texto; no valida ámbito por cliente.

## 3. Hallazgos (gravedad sin rebajar)
| Hallazgo | Gravedad | Estado | Origen |
|---|---|---|---|
| `crear()` acepta archivos de la carpeta de otro cliente | **Alta** | Corregido en código (T-20261027-28), **pendiente de evaluación independiente** | Evaluaciones 1-3 de T-36; comprobado de nuevo el 2026-10-26 |
| Una carpeta declarada con una junction o un enlace duro hacia otro cliente se acepta y la huella lee sus archivos; `_conjunto_probado` también entra por junctions | **Alta** | Corregido en código (T-20261027-28), **pendiente de evaluación independiente** | Cuarta evaluación de T-36 (H-1) |
| `ruta_cliente()` acepta enlaces duros y una carpeta de cliente que es una junction | **Alta** | Corregido en código (T-20261027-28), **pendiente de evaluación independiente** | Prueba sintética del 2026-10-26 |
| `validar_id` acepta un salto de línea final | Baja | Corregido en código (T-20261027-28), pendiente de evaluación | 2026-10-26 |
| Declarar la carpeta padre esquiva los reservados; `CONIN$`/`CONOUT$`; «comun» como id | Baja | Corregido en código en el activo (lista única `RESERVADOS`, dispositivos, «comun» reservado), pendiente de evaluación | Cuarta evaluación de T-36 |
| Carrera entre comprobar y leer en la huella (TOCTOU) | Media | **Abierto** (límite del mismo usuario, §2) | T-20261027-28 |
| Prefijos de credenciales que se solapan no se detectan | Media | **Abierto** | T-36 (corregido solo en el código apartado) |
| Decisiones H sin cliente | Media | **Abierto** | T-36 (corregido solo en el código apartado) |
| El hook compara texto y no resuelve enlaces; sin cliente activo no limita | Media | **Abierto** | 2026-10-26 |

Revisión de metadatos del 2026-10-26: ningún enlace, junction ni enlace duro en el repositorio (551 entradas). Los casos de enlaces exigen que alguien con el mismo usuario de Windows los cree.

## 4. Regla de procedimiento (P44)
Se mantiene hasta que un evaluador independiente apruebe T-20261027-28:
- No se declaran carpetas completas de clientes (ahora además el código lo rechaza). Una tarea de cliente declara archivos o subcarpetas concretas de su propia carpeta.
- Antes de entregar, no debe haber enlaces ni junctions en el repositorio (ahora la huella falla si los encuentra en lo que recorre).
- No se declara aislamiento suficiente por pasar las pruebas.

## 5. Código apartado de T-36 (referencia, no activo)
Correcciones 2 y 3 en `git stash` y en un respaldo local fuera del repositorio (`DESARROLLOS_IA/respaldos-ticds-botops/t36-codigo-apartado/`). Se consultó como referencia para T-20261027-28, que no lo aplica: la corrección activa es un cambio mínimo sobre la versión vigente y no incluye sus partes de prefijos, decisiones por cliente, temporales ni destinos.

## 6. Límites del mismo usuario de Windows
Todo corre con un solo usuario y en un solo repositorio: cualquier proceso de ese usuario puede leer todas las carpetas y el archivo de variables, y crear enlaces, junctions y enlaces duros. Los controles de BotOps reducen errores y cierran los caminos que pasan por el supervisor y por `ruta_cliente()`; no son una barrera del sistema operativo. Solo usuarios o equipos distintos por cliente lo serían.

## 7. Reglas de procedimiento
- Toda tarea, delegación, consulta, informe y traspaso declara su cliente; si falta, se pregunta antes de acceder a datos.
- A un subagente se le pasa solo la carpeta de ese cliente y el conocimiento común necesario.
- No se suponen instancias compartidas entre clientes (n8n, Odoo).
- Prefijos: fijado `MIFUTURO_`; propuestos `TORTASNEGLE_`, `MEDICINANUCLEAR_` y `NEUMOCESAR_` (alta del 2026-11-10) hasta que Henry cree su `politica.json`. Ninguno contiene a otro.
