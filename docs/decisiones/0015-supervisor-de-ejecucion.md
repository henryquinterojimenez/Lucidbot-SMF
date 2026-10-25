# 0015 · Supervisor de ejecución por rondas

**Fecha**: 2026-10-24 · **Estado**: aceptada e implementada (local; correo sin mecanismo autorizado) · **Origen**: pedido de Henry del 2026-10-24 («cambio de dinámica») · **Cubre**: R4, R5, R7; R6 y P13 en parte

## Decisión
- La entrevista pregunta por pregunta se **suspende**. Los temas pendientes están clasificados en `tareas/entrevista-fase2.md` («Entrevista suspendida»).
- El trabajo se organiza en **rondas**. Claude avanza solo en lo autorizado y, al cerrar cada ronda, presenta un único resumen con las decisiones humanas numeradas (H1, H2…). Henry responde en la sesión de forma breve: «H1: opción A; H2: pendiente; H3: dato».
- No se crearon agentes nuevos:
  - el **router** clasifica;
  - el **director** planifica e integra;
  - el **evaluador-independiente** revisa los cambios relevantes;
  - el **supervisor** (`herramientas/botops/supervisor.py`) lleva la cola;
  - el **traspaso** informa al abrir sesión.
- Con «continúa» se autoriza una ronda nueva dentro del mismo alcance, siempre que no queden decisiones pendientes que la afecten. Una ronda nunca arranca sola.

## Cola y estados
- **Estado**: `tareas/supervisor/estado.json`. Solo cambia con `python herramientas/botops/cli.py supervisor …`.
- **Resúmenes**: `tareas/supervisor/rondas/<ronda>.md`.
- **Estados de tarea**: pendiente · lista · en_ejecucion · en_evaluacion · completada · bloqueada_humano · bloqueada_tecnica · cancelada.
- **Campos de cada tarea**: id, cliente, objetivo, criterio verificable, dependencias, decisiones, alcance, responsable, archivos, evidencias, estimación, intentos, evaluaciones fallidas, resultado, motivo de bloqueo, siguiente acción e historial.
- **Resultado de la ronda**: finalizacion_completa · parada_por_limite · bloqueo_humano · bloqueo_tecnico.

## Controles que hace cumplir el código (probados en `pruebas/test_supervisor.py`)
| Control | Cómo |
|---|---|
| Criterio de terminación obligatorio; entregar exige evidencias | `crear`, `entregar` |
| Máximo 3 tareas en ejecución; ningún archivo o carpeta compartido entre ellas (P13) | `iniciar` |
| Evaluador no vacío y distinto del responsable (normalizado) | `evaluar` |
| 2 correcciones tras la primera evaluación fallida; a la tercera, bloqueo que solo se levanta con una decisión H nueva respondida (que el agente registra: ver dependencias) | `evaluar`, `desbloquear_tecnico` |
| Mismo fallo con las mismas evidencias → bloqueo; desbloquear exige evidencia nueva y conserva los contadores | `evaluar`, `desbloquear_tecnico` |
| Sin sucesoras con el mismo objetivo (normalizado) que una tarea no completada | `crear` |
| Ronda: 10 completadas (contando las en curso) o 60 min; no se inicia lo que no cabe; al cerrar por límite, lo que seguía en ejecución queda «comprobar efectos» y se registra el exceso | `iniciar`, `cerrar_ronda` |
| No se cierra una ronda con tareas listas y presupuesto disponible | `cerrar_ronda` |
| Ronda nueva solo con un texto de autorización registrado (lo escribe el agente: ver dependencias) y sin otra abierta | `iniciar_ronda` |
| Decisiones: id estable; solo una respuesta registrada desbloquea, y solo las tareas ligadas; «pendiente…» no desbloquea; el silencio no cambia nada | `nueva_decision`, `responder` |
| Dependencia cancelada → bloqueo técnico con motivo | `_refrescar` |
| Reanudación: lo que estaba en ejecución pasa a lista con «comprobar efectos» y conserva sus intentos; lo completado no se repite | `reanudar`, `verificar_efectos` |
| Aviso: uno por ronda cerrada; como máximo 1 intento inicial + 2 reintentos, solo si el transporte confirma que no salió por un fallo transitorio; un error que exige corrección (credenciales, configuración, política, rechazo 5xx) queda en «requiere_correccion» sin reintento; un error ambiguo o un corte quedan en «verificar»; una persona concilia con quién, cuándo y evidencia (enviado, no enviado o todavía incierto) sin que eso reenvíe nada, y otro intento exige su decisión explícita (P29, R-20261025-01); el destinatario no se guarda; sin mecanismo queda «no_configurado» y el resumen se conserva en local | `avisar`, `conciliar_aviso`, `reenviar_aviso` |
| Los textos libres del resumen pasan por `redactar()` completos; solo se protegen los ids de ronda y los nombres fechados `AAAA-MM-DD-tema` | `resumen`, `_redactar` |
| Cerrojo entre procesos sobre el estado | `Supervisor.abrir` |
| El hook impide editar el estado con las herramientas de archivos | `proteger.py` |

## Correcciones de la ronda R-20261024-02 (pedidas por Henry)
- **Tiempo desde el inicio real**: la ronda se abre antes de planificar. `iniciar_ronda --inicio` y `corregir_inicio` adelantan el inicio, nunca lo retrasan, como máximo 180 min respecto al inicio registrado y sin solaparse con otra ronda. Se guardan el inicio anterior, el exceso anterior y los minutos usados. R-20261024-01 se corrigió a 16:24:12: duró 61 min y excedió el límite en 1,0 min. Esa corrección se hizo con una versión anterior del código, así que no guarda `exceso_anterior` ni `minutos_usados`.
- **Lote frente a proyecto**: `finalizacion_completa` significa «lote de la ronda completado». El resumen lo dice así y añade cuántas decisiones humanas y tareas técnicas quedan.
- **Autoría y evaluación**: el resumen muestra, para cada tarea, quién la hizo, el resultado de la última evaluación, quién evaluó y si fue independiente. `reabrir_evaluacion` retira la tarea del lote donde se aprobó. Si se vuelve a aprobar, cuenta en la ronda abierta. T-11 y T-12 se reabrieron **antes** de que existiera esa retirada, que se añadió tras la primera evaluación de T-13. Por eso siguen en las completadas de R-20261024-01, donde el evaluador independiente las volvió a aprobar.

## Entrega con pruebas ligada a la revisión (ronda R-20261024-03)
- **Tareas de código** (las que declaran archivos en `herramientas/`, `pruebas/`, `conectores/`, `.claude/` o `.py`): `entregar` ejecuta las pruebas y rechaza la entrega si alguna falla.
- **Huella de la entrega**: se guarda para toda tarea. Cubre los archivos declarados y, en las de código, los `.py` y `.json` de `herramientas/`, `pruebas/` y `conectores/`. No cubre todo lo que leen las pruebas (ver límites).
- **Aprobar**: `evaluar` no aprueba si la huella cambió desde la entrega. Hay que volver a entregar.
- **Cambios sin dueño**: `entregar` se rechaza si Git muestra cambios de código que no declara ninguna tarea de la cola.
- Se añadió tras dos entregas de la ronda 2 cuya evidencia de pruebas no era cierta al entregar.

Límites:
- Las pruebas que ejecuta el evaluador no se registran ni se ligan a la revisión.
- Dos tareas de código evaluadas en paralelo se invalidan entre sí si una cambia código: es lo pedido, pero obliga a volver a entregar.
- Pendientes señalados por el evaluador (medios):
  - La huella se calcula después de ejecutar las pruebas, no antes y después.
  - La comprobación de cambios sin dueño cuenta como declarados los archivos de tareas ya completadas, así que no detecta un cambio ajeno en archivos centrales como `supervisor.py`. La huella sí lo detecta.
  - Fuera de la huella quedan archivos que también leen las pruebas: `.claude/agents`, `.claude/skills`, `docs/playbooks.md`, `tareas/registro.md`, `conocimiento/`, `docs/decisiones/` y `clientes/*/politica.json`.
  - Si `git status` falla, la comprobación de cambios sin dueño se omite sin aviso, y solo mira las carpetas `herramientas/`, `pruebas/`, `conectores/` y `.claude/`.

## Lo que todavía depende del comportamiento del agente (no es un control garantizado)
- **«Independiente»** se deduce solo del nombre del evaluador (`evaluador-independiente`). El código no puede comprobar qué agente evaluó de verdad.
- **Usar el supervisor**: nada obliga a registrar una tarea antes de trabajar en ella.
- **Honestidad de la evaluación**: el código exige que el nombre del evaluador sea distinto del responsable, pero no puede comprobar quién evaluó de verdad.
- **Respuestas de Henry**: el agente las registra con `responder` cuando Henry escribe en la sesión. El código no puede distinguir si el texto lo escribió Henry, así que un agente podría registrar una respuesta falsa. Mientras no exista P14, esto es un registro, no una aprobación verificable, y nunca autoriza acciones sensibles (ADR 0007).
- **Conciliar, reenviar y confirmar la recepción de avisos** (`conciliar-aviso`, `reenviar-aviso`, `confirmar-recepcion`; P29, P32). `--quien` es declarativo: el código rechaza unos pocos nombres de agente, pero **no verifica identidad**. Desde el 2026-10-25 (P32) los agentes **no** ejecutan estos comandos: los ejecuta Henry con los comandos preparados en `docs/propuestas/aviso-correo.md` §7. El hook los bloquea por coincidencia de texto (regla 6, con los límites que allí se declaran).
- **El reloj y las estimaciones** las pone el agente. El límite de 60 minutos se mide desde el inicio registrado. La ronda se abre antes de planificar o se corrige con `--inicio`, pero que ese inicio sea el real depende de quien lo registra.
- **La shell puede escribir el estado**, porque el hook solo cubre las herramientas de archivos. También se pueden crear sucesoras reformulando el objetivo.
- **Máximo 3 especialistas**: el código cuenta las tareas en ejecución, no los subagentes reales que se lancen.
- **Reanudar** es manual. El inicio de sesión solo informa, porque podría haber otra sesión con tareas en curso.
- **Fuera de una sesión no corre nada**: con Claude Code cerrado o el computador apagado, el supervisor no hace nada. La ejecución permanente en un servidor es otra fase (ADR 0010).

## Correo
- El transporte es una función inyectable. Hoy no hay ninguno autorizado, así que el aviso queda en `no_configurado` y el resumen se guarda en local.
- Al decidir H2 se implementa el transporte elegido, con la credencial en el archivo de variables local y nunca en el chat, junto con una prueba de envío.
- El correo solo informa: una respuesta por correo no es una autorización.
- No hay lector automático del buzón.

## Evaluación
Ronda 2: T-20261024-13 se aprobó en la segunda evaluación (en la primera, una reevaluación rechazada seguía contando como completada). T-21 y T-22 se registran en la cola.

El evaluador independiente revisó T-20261024-04 tres veces:
- **Primera**: lo rechazó con 3 hallazgos altos. Un evaluador vacío podía aprobar, se podía saltar el límite de correcciones y la redacción destruía los ids y las rutas.
- **Segunda**: lo rechazó con 2 hallazgos altos, uno de ellos nuevo. La redacción por fragmentos dejaba pasar secretos, y se podía desbloquear con una decisión que ya estaba respondida.
- **Tercera**: lo aprobó.

Su hallazgo medio sobre los marcadores de `_redactar` se corrigió en T-20261024-10. Quedan abiertos los casos de baja gravedad: secretos con forma de nombre fechado, ids de ronda con 3 dígitos, la raya como separador y otros caracteres de control (ANSI) que pasan al resumen. T-20261024-09 (router) se aprobó en su segunda evaluación.

## Incidencia: bloqueo del hook eludido (R-20261024-06)
Un evaluador independiente sorteó un bloqueo de `herramientas/hooks/proteger.py` partiendo el patrón en un comando. Regla, por decisión de Henry (R-07): **ante un bloqueo del hook, se detiene esa operación y se comunica, sin reformular comandos para eludirlo. Si es un falso positivo, se corrige por el procedimiento autorizado** (cambio del hook con pruebas). La regla va en el encargo de cada especialista. El supervisor no se amplía con funciones opcionales para esto.

## Correo (H2, R-07)
H2 respondida: remitente corporativo y destinatario autorizado (sus huellas, en `herramientas/botops/politica.py`, `AVISO_REMITENTES` y `AVISO_DESTINOS`). El transporte SMTP está preparado con las mismas restricciones que el hook y probado con un servidor simulado. Hasta confirmar el proveedor y activar el interruptor, el aviso sigue en `no_configurado`. **H11 (Henry, R-08): opción B.** El aviso no queda fuera del control central: `politica.py` tiene la operación `aviso_cierre_ronda`, solo para el ámbito interno «comun», con remitente y destinatario fijos, solo los campos del aviso, sin secretos ni datos que la redacción ocultaría, e intento según el registro persistente del supervisor. El conector SMTP y el hook de Gmail pasan por ella; Gmail queda siempre rechazado porque no declara el remitente corporativo. No se promete entrega exactamente una vez: un resultado incierto queda en «verificar» para conciliación. Cualquier otro envío sigue sujeto a AGENTS.md §2.3. Detalle: `docs/propuestas/aviso-correo.md`.

