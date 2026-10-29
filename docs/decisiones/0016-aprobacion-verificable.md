# 0016 · Aprobación humana verificable (firma asimétrica ligada a cliente, acción y hash)

**Fecha**: 2026-10-28 · **Estado**: implementada **localmente** y probada con claves de prueba; **no integrada** en `politica.py` ni en los conectores; **no habilita producción** · **Origen**: pedido de Henry, T-20261028-35 · **Completa**: ADR 0007 (P14); no lo reemplaza: sus requisitos 1-4 siguen vigentes.

## Contexto
ADR 0007 exige que la prueba de aprobación venga de un control que el agente no pueda usar por su cuenta, y dejó el mecanismo «provisional» (preferencia: aprobar desde el celular con un servicio autenticado, a definir con GitHub y con el lugar donde corran las acciones reales). Las puertas de publicación (`docs/politica-autonomia.md`) piden hoy un JSON de autorización que un agente con permiso de escritura podría crear. ADR 0015 lo reconoce: lo que registra el agente «es un registro, no una aprobación verificable» y «nunca autoriza acciones sensibles».

Henry pidió diseñar, implementar localmente y probar ese mecanismo. Esta decisión implementa el módulo y sus pruebas; el servicio de aprobación desde el celular queda como evolución posible (ver «Pendiente»). Mientras tanto la barrera sigue siendo `ETAPA_NIVEL_MAXIMO = 2` (ADR 0003): nada de esto activa publicaciones ni envíos.

## Decisión
Una **aprobación** es un documento JSON canónico **firmado con la clave privada de la persona** (`ssh-keygen -Y sign`, ed25519, dominio `botops-aprobacion`). El repositorio solo guarda claves **públicas** (archivo `allowed_signers` de OpenSSH). El agente puede verificar firmas, pero no producir una que valga.

Código: `herramientas/botops/aprobacion.py` (biblioteca estándar + `ssh-keygen` por `subprocess`, sin shell). Pruebas: `pruebas/test_aprobacion.py` (52 pruebas con claves efímeras; las de firma se saltan con aviso si no hay `ssh-keygen`; las de «sin `ssh-keygen`» no lo necesitan). Se ejecutan con `python -m unittest discover -s pruebas -p "test_aprobacion.py"` (o todas: `python -m unittest discover -s pruebas`); `python -m unittest pruebas.test_aprobacion` **no** funciona porque las pruebas importan `base` como módulo de nivel superior.

### Documento firmado
Campos exactos (ni más ni menos): `version`, `cliente`, `accion`, `hash_artefacto` (SHA-256 de los **bytes exactos** del artefacto), `nonce` (128 bits aleatorios), `emitida_en`, `vence_en` (ISO 8601 con zona horaria), `aprobador` (nombre de la clave en `allowed_signers`) y `descripcion` (una línea, informativa: lo que ata el alcance es el hash). Serialización canónica: claves ordenadas, sin espacios, ASCII.

### Parámetros obligatorios de `verificar_y_consumir()` (nunca fallan abiertos)
- `aprobadores`: conjunto **no vacío** de nombres que la política del cliente admite (un `str` suelto, `None` o vacío se rechaza). Es el alcance por cliente: la firma prueba la identidad; esto prueba que esa identidad puede aprobar *a ese cliente*.
- `huella_firmantes`: SHA-256 del archivo `allowed_signers`, fijado por un canal que el agente no controle. Sin ella, se rechaza.
- `ssh_keygen`: **ruta absoluta** del ejecutable, fijada por configuración; nunca se busca en el `PATH`. Debe llamarse `ssh-keygen` o `ssh-keygen.exe` (se rechazan `.bat`, `.cmd` y otros nombres). Opcional y recomendado: `ssh_keygen_sha256`, el SHA-256 de ese ejecutable. `localizar_ssh_keygen()` solo ayuda a *configurar* la primera vez.
- Además del código de salida 0, se exige en la salida la línea exacta `Good "botops-aprobacion" signature for <aprobador> with <tipo> key SHA256:<huella>` con el dominio y el aprobador esperados.

### Qué rechaza `verificar_y_consumir()` (cada fila tiene prueba en `pruebas/test_aprobacion.py`)
| Caso | Motivo |
|---|---|
| JSON malformado, claves duplicadas, `NaN`, campos de más o de menos, `version` que no sea el entero 1 (ni `1.0` ni `true`), forma no canónica (se exige exactamente un salto de línea final), tamaños excesivos (documento, firma, firmantes, artefacto), firma no ASCII, descripción con caracteres de control, bidireccionales o separadores de línea | forma estricta antes de confiar en nada |
| Firma alterada, vacía o basura; documento cambiado tras firmar | firma inválida |
| Clave que no está en `allowed_signers`, o clave válida pero para otro aprobador | clave no autorizada |
| Firma hecha para otro uso (p. ej. `-n git`) | el dominio de la firma es parte de la verificación |
| Aprobador no admitido por la política del cliente (`aprobadores`, obligatorio) | alcance por cliente |
| Falta de `aprobadores`, de `huella_firmantes` o de una ruta válida de `ssh-keygen`; binario con otro nombre o con SHA-256 distinto; salida de `ssh-keygen` sin la línea `Good …` aunque el código de salida sea 0; firmantes o firma que cambian durante la verificación; excepciones del entorno (permisos, tiempo agotado, limpieza) | el verificador no se deja engañar por su entorno (con los límites de abajo) |
| Cliente o acción distintos a los de la ejecución real | se comparan con lo que se va a ejecutar, no con lo que dice el documento |
| Hash distinto: el artefacto cambió después de aprobarse | el módulo hashea los bytes que recibe |
| Vencida; aún no vigente (tolerancia de reloj 2 min); `vence_en` ≤ `emitida_en`; vigencia > 24 h; fechas sin zona. `crear_solicitud` y `solicitar --vigencia-min` también exigen una vigencia mayor que 0 y de 24 h como máximo | vigencia |
| Nonce ya consumido; registro no escribible | uso único; si no se puede registrar el consumo, no se ejecuta |

Orden: forma → firma → ligadura (cliente, acción, hash) → fechas → consumo. El consumo es **lo último**: un intento fallido (otro cliente, artefacto distinto) no gasta una aprobación legítima.

### Consumo atómico
El registro es una carpeta con **un archivo por nonce** (`<nonce>.json`), creado con `O_CREAT | O_EXCL`: de varios procesos o hilos simultáneos gana exactamente uno (probado con 8 hilos). Es solo-anexar: el módulo nunca modifica ni borra. Se consume **antes** de ejecutar; si la ejecución falla después, se necesita una aprobación nueva (falla hacia el lado seguro). `consumir=False` existe para simulaciones y **no** debe usarse para autorizar nada.

## Por qué el agente no puede aprobarse solo
La aprobación vale solo si la firma verifica contra una clave pública autorizada. Producirla exige la **clave privada**, que:
- vive fuera del repositorio y fuera de las carpetas de trabajo del agente (unidad extraíble o equivalente);
- está protegida por una **frase** que solo Henry conoce y teclea en **su** terminal;
- nunca se carga en `ssh-agent` ni se guarda en el gestor de credenciales de Windows (otro proceso del mismo usuario podría pedirle firmas).

Esto vale para **la firma**. Que la *verificación* no se pueda burlar exige además ejecutarla fuera del alcance del agente (límite 0 más abajo): con el mismo usuario y equipo, el agente no puede firmar pero sí podría alterar al verificador.

El agente sí puede crear la **solicitud** (es el borrador a firmar) y verificar, pero no firmar. Crear su propia clave no le sirve: no está en `allowed_signers`.

### Alternativas descartadas
- **HMAC con secreto compartido**: quien puede verificar puede fabricar. El agente tendría que conocer el secreto para verificar (variable de entorno, archivo), así que podría generar aprobaciones. Falla el requisito 3 de ADR 0007.
- **Respuesta por correo**: ya excluida en ADR 0007 y ADR 0015 («una respuesta por correo no es una autorización»); el agente tiene un conector de correo y no hay forma de distinguir quién escribió.
- **Confirmación en el chat de la sesión**: el agente registra lo que «dice» Henry (ADR 0015, `responder`); el código no distingue si lo escribió Henry. Sigue valiendo como registro de decisiones, no como aprobación de acciones sensibles.
- **JSON de autorización editable** (estado actual de `versiones/autorizaciones/`): lo puede crear el agente.
- **Firma de Git/GitHub con el token `gh` de la sesión**: ADR 0007 lo descarta; el agente lo tiene disponible.
- **GPG**: equivalente, pero obliga a instalar y configurar un llavero; `ssh-keygen` ya viene con Git for Windows y su verificación es un solo comando. No se descarta si Henry lo prefiere.

## Límites honestos (leer antes de confiar)
0. **El verificador corre donde corre, y ahí manda quien lo controle.** Mientras el verificador (este código, el binario `ssh-keygen`, los archivos temporales, la configuración con la huella y la ruta, y el registro de nonces) corra con el **mismo usuario de Windows y en el mismo equipo** que el agente, el agente puede alterarlo: editar `aprobacion.py`, anteponer un ejecutable falso, cambiar la ruta o la huella que se le pasan, sustituir los archivos temporales a mitad de la verificación o borrar el registro. Los controles de este módulo (ruta absoluta del binario, nombre exigido, SHA-256 opcional del binario, línea `Good …` exacta, relectura de los archivos temporales tras ejecutar, huella de firmantes) **suben el costo y cierran fallos accidentales o ingenuos, pero no son una barrera frente a un agente con el mismo usuario**: por ejemplo, un binario que imite la salida exacta pasa, y la sustitución de la copia temporal solo se detecta si el cambio sigue ahí cuando se vuelve a leer. **La garantía real exige ejecutar la verificación fuera del alcance del agente: otro usuario de Windows sin acceso de escritura para el agente, otra máquina o el servidor de ejecución (ADR 0010).** En esta etapa local, el mecanismo demuestra el diseño y bloquea errores; no protege de un agente hostil que corra con el mismo usuario.
1. **Los agentes corren con el mismo usuario de Windows** (ADR 0007). Si pudieran leer el archivo de la clave privada y conocieran o adivinaran la frase, la firma **no vale**. La protección real es: clave fuera del equipo de trabajo o en unidad extraíble solo conectada al firmar, frase larga (varias palabras), y firmar solo en la terminal de Henry. La opción más fuerte es una **llave física FIDO2** (`ssh-keygen -t ed25519-sk`): exige tocar el dispositivo, y entonces ni leer el archivo basta. Es la recomendación para producción.
2. **La raíz de confianza es `allowed_signers`.** Si un agente puede editar ese archivo y la configuración que fija su huella, agrega su propia clave y se aprueba solo (la prueba `test_archivo_de_firmantes_ajeno_y_huella_fijada` lo demuestra). Mitigaciones, de más débil a más fuerte: (a) revisión de Henry en cada cambio de ese archivo en Git; (b) protegerlo en el hook (`gobierno/`, ver ADR 0007: **no hecho aquí**, el hook no se toca en esta tarea); (c) rama protegida en GitHub con revisión obligatoria de Henry; (d) fijar la **huella SHA-256** del archivo (`huella_firmantes`, obligatoria) y la ruta y huella de `ssh-keygen` en una configuración que el agente no pueda escribir. **(d) solo es efectiva si esa configuración y el verificador viven fuera de su alcance (punto 0)**: en el mismo equipo y usuario, quien pueda editar el código o la configuración puede cambiar también la huella.
3. **El registro de nonces también es una carpeta**: quien pueda borrar sus archivos puede reutilizar una aprobación vigente (documentado en la prueba `test_limite_si_se_borra_el_registro_…`). Debe vivir donde ejecuta la acción real y fuera del alcance del agente; la vigencia máxima de 24 h acota el daño. En esta etapa local es de prueba.
4. **Lo que ve la persona: la verificación independiente del hash es obligatoria.** La firma cubre el hash, no el contenido, y `aprobacion.py mostrar` es código que el agente puede editar, así que **no es evidencia**. Antes de firmar, Henry debe (i) leer él mismo el campo `hash_artefacto` en el archivo `solicitud.json` crudo (es lo que se firma), (ii) calcular por su cuenta el SHA-256 del archivo que revisó con una herramienta del sistema que no es de este repositorio (`Get-FileHash -Algorithm SHA256 <archivo>` en PowerShell o `certutil -hashfile <archivo> SHA256`) y (iii) comprobar que ambos coinciden y que `cliente` y `accion` son los esperados. Si no coinciden o no lo comprobó, no firma.
5. **La descripción no es alcance**: un agente podría escribir una descripción engañosa; por eso el módulo solo ata el hash, el cliente y la acción. Se rechazan en ella los caracteres de control, bidireccionales y separadores de línea, pero sigue siendo texto elegido por quien redacta la solicitud.
6. **Sin red ni servidor**: la verificación es local y offline. No hay revocación centralizada: retirar una clave es editar `allowed_signers` (ver punto 2).

## Procedimiento manual de Henry (una sola vez)
Todo en **su** terminal, no en la del agente.
1. Elegir un lugar de la clave **fuera del repositorio** y de las carpetas de trabajo (idealmente una unidad extraíble). Generar la clave con frase:
   `ssh-keygen -t ed25519 -a 100 -C "henry botops-aprobacion" -f <RUTA_FUERA_DEL_REPO>\botops_aprobacion`
   Escribir una frase larga cuando la pida (no vacía). Guardar la clave privada y la frase donde solo Henry acceda. Para producción: preferir `-t ed25519-sk` con llave física.
2. Registrar la clave **pública** (`botops_aprobacion.pub`) en el archivo de firmantes, una línea:
   `henry namespaces="botops-aprobacion" ssh-ed25519 AAAA…`
   Ubicación propuesta: `gobierno/firmantes-autorizados` (ADR 0007). La crea Henry o la revisa en Git; el agente no la modifica. No incluir nunca la clave privada en Git.
3. No ejecutar `ssh-add` con esa clave y no usar `-U` al firmar.

## Procedimiento de cada aprobación
1. El agente (o Henry) genera la solicitud sobre el **artefacto exacto**:
   `python herramientas/botops/aprobacion.py solicitar --cliente <id> --accion <operacion> --artefacto <archivo> --aprobador henry --descripcion "…" --salida solicitud.json`
2. Henry revisa el artefacto y **comprueba por su cuenta** lo que se va a firmar (obligatorio, límite 4): lee `hash_artefacto` en `solicitud.json`, calcula el SHA-256 del archivo revisado con `Get-FileHash -Algorithm SHA256 <archivo>` (o `certutil -hashfile <archivo> SHA256`) y confirma que coincide, junto con `cliente` y `accion`. `python herramientas/botops/aprobacion.py mostrar solicitud.json --artefacto <archivo>` es solo una comodidad: lo ejecuta código que el agente puede editar.
3. Henry firma en su terminal y escribe la frase:
   `ssh-keygen -Y sign -f <RUTA_FUERA_DEL_REPO>\botops_aprobacion -n botops-aprobacion solicitud.json` → crea `solicitud.json.sig`.
4. Quien ejecuta llama a `verificar_y_consumir(solicitud, firma, cliente=…, accion=…, artefacto=<bytes que va a ejecutar>, firmantes=…, registro=…, ahora=…, aprobadores=…, huella_firmantes=…, ssh_keygen=<ruta absoluta fija>)`, **en un verificador fuera del alcance del agente** (límite 0). Si devuelve válida, el nonce ya está consumido y se ejecuta **inmediatamente** esos mismos bytes.
5. Cualquier cambio del artefacto, otro cliente, otra acción o el paso del tiempo exige repetir desde el paso 1.

## Integración propuesta (otra tarea, con evaluación independiente)
- `publicacion.puede_publicar()` sustituiría la lectura del JSON de `versiones/autorizaciones/` por `verificar_y_consumir()` como **primera puerta** de nivel 3, con `aprobadores=politica["aprobadores"]`, `huella_firmantes` y `ssh_keygen` tomados de la configuración del entorno de ejecución y `accion` = la operación de `politica.NIVEL_MINIMO` (solo las de nivel ≥ 3; nunca las de `SIEMPRE_PROHIBIDAS`).
- `politica.permitir()` conservaría la comprobación de alcance (operaciones y recursos); la firma probaría la identidad y el uso único, no el alcance.
- El consumo del nonce y la ejecución irían en la misma función del conector, sin pasos intermedios.
- `ETAPA_NIVEL_MAXIMO` seguiría en 2 hasta que se cumpla lo pendiente. Con esta integración, activar el nivel 3 sería una decisión aparte con ADR.
- Hook: añadir a `proteger.py` la protección de `gobierno/` y del registro de consumos (segunda capa; no es parte de esta tarea).

## Pendiente antes de producción (decisiones humanas)
1. **Dónde corre la verificación y la ejecución real**: servidor, otra máquina u otro usuario de Windows sin escritura para el agente (ADR 0010; límite 0), y quién lo opera. Ahí deben vivir el código verificador, `ssh-keygen` con su ruta y huella, `allowed_signers` con su huella y el registro de nonces. Sin esto, el mecanismo no protege de un agente con el mismo usuario.
2. **Tipo de clave**: archivo con frase en unidad extraíble (suficiente para pruebas) o llave física FIDO2 (recomendada para producción); presupuesto de la llave (y una de respaldo).
3. **Accesos**: quién custodia la clave de respaldo y qué pasa si Henry no está; cuándo se admiten más aprobadores (`colaborador-ticds`, `responsable-cliente`, ADR 0007) y si alguna acción exige dos firmas (hoy una sola).
4. **Ruta de aprobación desde el celular** (preferencia de ADR 0007): sigue abierta. Habría que evaluar un servicio autenticado que muestre cliente, acción y artefacto y firme con una clave que no esté en el equipo del agente; si se adopta, reutilizaría este documento y esta verificación.
5. **Integración y evaluación independiente** del párrafo anterior, y el cambio del hook.
6. ~~Confirmar con Henry la vigencia máxima (24 h) y la predeterminada (1 h).~~ **Confirmada por Henry el 2026-10-29**: 1 h por defecto y 24 h como máximo (T-20261029-18; `docs/diseno-aprobacion-ruta-a.md` §10.6 y §12).
