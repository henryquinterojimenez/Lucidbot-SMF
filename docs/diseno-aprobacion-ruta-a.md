# Diseño de la ruta A: aprobación por revisión de PR y verificador en el servidor

**Fecha**: 2026-10-29 · **Tarea**: T-20261029-10 · **Cliente**: comun · **Estado**: diseño previo a implementar. No se ha creado ninguna cuenta, token, aplicación ni servidor. P14 sigue **abierto**.

**Punto de partida.** Henry eligió la ruta A de `docs/propuesta-aprobacion-celular.md` como base, con los controles pendientes de validar. El plan de GitHub de la organización es **Free** (E3) y no se vuelve a preguntar. Siguen vigentes ADR 0007 (requisitos 1-4), ADR 0016 (formato canónico, consumo y límite 0), ADR 0010 (el ejecutor verifica, separado del n8n de producción) y ADR 0003 (`ETAPA_NIVEL_MAXIMO = 2`). Lo que va marcado **[PC]** está por comprobar en la documentación oficial o con el proveedor.

## 1. Identidad y permisos mínimos del agente
- **Cuenta de máquina** (nombre por decidir), gratuita y con 2FA. De su uso responde Henry. Es la **única** credencial de GitHub del entorno del agente (§7).
- **En la organización**: rol *Member*, nunca *Owner*. El permiso base de la organización debe ser «No permission» (*None*; comprobado que existe, falta ver el valor actual). El acceso se concede solo a `TICDS-BotOps`. Se desactiva además la **creación de repositorios por los miembros**, para que la cuenta de máquina no pueda crear repositorios en la organización.
- **En el repositorio** hay dos variantes, que decide Henry:

| | **A1**: rol *Read* y PR desde un fork privado | **A2**: rol *Write* y ramas `solicitud/*` en el repositorio |
|---|---|---|
| `main` y demás ramas del repositorio | GitHub impide escribir en ellas | Sin barrera. En privado con Free no hay ramas protegidas ni *rulesets* (comprobado), así que la cuenta puede hacer push, push forzado y borrado en `main`, fusionar sus PR y descartar revisiones (comprobado: *dismiss* con *Write*). «Solo `solicitud/*`» queda en el `deny` local y en la detección |
| Requisitos | Permitir en la organización el fork de repositorios privados (comprobado que existe, y que con *Read* se puede hacer fork si la organización lo permite). Dos tokens (ver abajo) | Un token |
| Riesgo propio | **Una copia completa del repositorio**, con historial y datos de clientes (H12), queda en la cuenta personal de máquina. Además, el permiso de hacer fork es un cambio de política de la organización. Que el fork se borre al retirar el acceso es [PC]. El entorno del agente ya tiene un clon completo; lo nuevo es la copia en GitHub | La integridad de `main` depende de que alguien detecte los cambios: Henry compara `main` con su copia antes de cada push |

- **Credenciales**: un token de grano fino tiene **un solo propietario** de recursos (una cuenta o la organización).
  - **A2**: un único token, cuyo propietario de recursos es la organización. Solo sobre `TICDS-BotOps`, con *Contents* y *Pull requests* de escritura y *Metadata* de lectura.
  - **A1**: dos tokens.
    1. Propietario de recursos, la cuenta de máquina: *Contents* de escritura solo sobre el fork, para hacer push.
    2. Propietario de recursos, la organización: *Pull requests* de escritura y *Metadata* de lectura solo sobre `TICDS-BotOps`, para abrir y cerrar el PR. Con rol *Read*, el permiso efectivo es la intersección del token y el rol. Que permita abrir el PR desde el fork por la API es [PC]; se comprueba en la primera prueba sintética.
  - La organización **puede exigir aprobación** de los tokens de grano fino (comprobado) y conviene activarla. GitHub admite hasta 366 días o tokens sin caducidad: la caducidad máxima (se propone 90 días) es **una política de la organización que hay que fijar**, no un límite de GitHub.
- **Puede**: crear ramas de solicitud (en A1, en su fork; en A2, `solicitud/*` en el repositorio), abrir, comentar y cerrar PR.
- **No puede, porque lo impide GitHub**: aprobar su propio PR (confirmado), cambiar la configuración, los colaboradores, los webhooks o las aplicaciones (no es admin), ni escribir en el repositorio base en A1.
- **No puede, porque lo impide el verificador**: que cuente una revisión suya o de cualquier otra cuenta distinta de la de Henry.
- **Free no impone en un repositorio privado**: rama protegida, *rulesets*, CODEOWNERS ni revisores obligatorios de Environments (todo comprobado). Por eso todos los controles de la §3 y la §4 los aplica el **verificador**. Además, se recomienda desactivar Actions en el repositorio, o al menos dejar desactivado «Allow GitHub Actions to create and approve pull requests» (ajuste comprobado).
- **Cambio de una decisión previa**: hoy los push los hace Henry (H12) y `.claude/settings.json` niega `git push` y `gh`. GitHub no deja que el autor apruebe su propio PR, así que en la ruta A el PR **tiene que abrirlo la cuenta de máquina**. Eso exige revisar H12. El `deny` de Bash no cubre llamadas a la API hechas desde Python, de modo que la decisión debe ser explícita y no depender solo de esa regla. Solo Henry puede editar `settings.json`.

## 2. Cuenta humana autorizada para aprobar
- Se identifica por el **id numérico** de `henryquinterojimenez`, no por el login, porque el login se puede renombrar y otra cuenta podría ocupar el nombre liberado.
- **Cómo lo obtiene Henry**: desde el navegador del celular abre `https://api.github.com/users/henryquinterojimenez` (endpoint público, sin sesión) y copia el campo `id`. En la primera prueba sintética comprueba que coincide con `user.id` de su revisión.
- **Dónde se fija**: en la configuración del **servidor**, nunca en el repositorio. Por ejemplo, `/etc/botops-verificador/config.json`, con propietario `root:verificador` y modo `0640`. Ahí van:
  - `aprobadores_github: {"henry": <id>}`;
  - la política por cliente (`{"mi-futuro": {"aprobadores": ["henry"], "acciones": [...]}}`);
  - el id del repositorio y el de la cuenta de máquina.
- La escribe Henry desde la consola del proveedor o desde un dispositivo sin agentes. El agente puede documentar el procedimiento, pero no escribe ni propone el valor del id.

## 3. Ligadura a cliente + acción + versión exacta
**Estructura del PR**: dos archivos añadidos, ni uno más.
```
clientes/<cliente>/versiones/solicitudes/<nonce>/solicitud.json
clientes/<cliente>/versiones/solicitudes/<nonce>/artefacto
```
`solicitud.json` contiene los bytes canónicos de `aprobacion.crear_solicitud()`, sin cambiar el formato: 9 campos, `aprobador: "henry"` y la vigencia predeterminada de 1 h.

**El verificador, en este orden:**
1. **PR**: lee `GET /pulls/{n}` y exige:
   - `state = open`;
   - `base.repo.id` y `base.ref = main` iguales a los configurados;
   - `user.id` igual al de la cuenta de máquina;
   - en A1, `head.repo.owner.id` igual al de la cuenta de máquina.

   Anota `H = head.sha`.
2. **Revisiones**: lee todas las páginas de revisiones del PR y se queda con las de `user.id` igual al id de Henry. La **última**, de cualquier estado, debe cumplir:
   - `state = APPROVED`;
   - `commit_id = H`;
   - `submitted_at` dentro de [`emitida_en` − 2 min, `vence_en`].

   Además, el autor del PR debe ser distinto del revisor.
3. **Archivos**: lee todas las páginas de archivos del PR. Deben ser exactamente esos dos, con estado `added`. El cliente de la ruta, el del JSON y el de la ejecución real deben coincidir, y el nonce de la ruta debe ser el del JSON.
4. **Contenido**: el verificador no usa la API de contenidos para leer el artefacto, porque esa API sigue los symlinks.
   - **Árbol**: lee con la API de Trees, **a través del repositorio base** (donde está instalada la GitHub App; en A1 el commit H del fork es accesible desde la base por el PR [PC]), el árbol del commit H y, para cada uno de los dos archivos, toma su `mode`, su `sha` de blob y su `size`. Exige `mode = 100644` (archivo normal) y rechaza `120000` (symlink), `160000` (submódulo) y cualquier otro modo.
   - **Bytes**: descarga cada blob por su `sha` y recalcula el SHA-1 de Git (`blob <tamaño>\0` + bytes). Si no coincide con el del árbol, se rechaza.
   - **Tamaño y tipo**: el artefacto debe ocupar **256 KB como máximo** y ser texto UTF-8 válido, sin bytes NUL. `solicitud.json`, 8 KB como máximo, como `MAX_DOCUMENTO`. Por encima de 1 MB la API de contenidos solo sirve el contenido en bruto (comprobado), y GitHub puede no dibujar los diffs grandes, con lo que Henry no vería el cambio que aprueba.
   - **Validación**: valida `solicitud.json` con la misma forma estricta y canónica de `aprobacion.py`, **calcula él mismo** el SHA-256 del artefacto y lo compara con `hash_artefacto`. Cliente y acción se comparan con los de la ejecución real, y la acción tiene que estar permitida para ese cliente en la política del servidor.
5. **Comprobación final y ejecución**: vuelve a leer el PR y las revisiones, consume el nonce y ejecuta **los bytes que descargó en el paso 4**, nunca bytes que le entregue el agente.

## 4. Invalidación
| Caso | Efecto |
|---|---|
| Nuevo commit en la rama | `head.sha` cambia: la revisión anterior se refiere a otro `commit_id` y no vale. Hace falta otra revisión |
| Caducidad | Se rechaza si `ahora ≥ vence_en` o si la revisión se hizo fuera de la ventana. Vigencia máxima: 24 h |
| Henry retira la aprobación | Basta con cualquier revisión posterior que no sea APPROVED (*Request changes* o *Comment*) o con descartar la suya (*dismissed*). Regla estricta: cuenta solo la última |
| PR cerrado o fusionado | Al fusionarse, `state` pasa a `closed` y se rechaza |

**Lo que no basta:**
- **Un comentario «aprobado»** no basta: es texto libre que puede escribir cualquier cuenta con acceso, incluida la de máquina; no está ligado a un commit, se puede editar después y GitHub no le aplica la restricción de autor.
- **Un PR fusionado** tampoco basta. En Free y con A2, la cuenta de máquina puede fusionar su propio PR. Fusionar no está ligado a una revisión de Henry, y el commit de fusión no es el commit revisado. Las solicitudes **no se fusionan**: se cierran después de ejecutarlas.

## 5. Prevención de reutilización
- **Nonce**: el servidor lo consume con `_consumir()` (`O_CREAT|O_EXCL`, un archivo por nonce, solo anexar) justo antes de ejecutar. En la misma carpeta se crea además un archivo `revision-<id>` con creación exclusiva, para que una revisión sirva una sola vez aunque cambie el nonce. Cada registro guarda el PR, el id de la revisión, `commit_id`, el hash, el cliente, la acción y la hora.
- **Mismo PR otra vez**: se rechaza porque el nonce ya está consumido. Para cambiar el nonce hace falta un commit nuevo, y por tanto una revisión nueva.
- **Mismo hash con otro nonce y otro PR**: es una ejecución nueva y solo vale con una revisión nueva de Henry. El hash solo garantiza que lo ejecutado es lo aprobado; no limita cuántas veces se aprueba.
- **Respaldo del registro**: una copia diaria fuera del servidor. Si se restaura un respaldo, los consumos posteriores a esa copia se pierden. Por eso el verificador anota el momento de la restauración y rechaza para siempre toda solicitud con `emitida_en` **anterior** a ese momento. Las solicitudes emitidas después funcionan con normalidad. Como la vigencia máxima es de 24 h, solo se pierden las solicitudes que estaban vigentes al restaurar, y bastan solicitudes nuevas.

## 6. Aislamiento del verificador
| Pieza | Dónde vive | Quién la escribe | Por qué el agente no puede cambiarla |
|---|---|---|---|
| Código | `/opt/botops-verificador/<versión>/`, de `root` y de solo lectura para el servicio | Henry, al instalar | No se lee del repositorio al ejecutar. El agente no tiene acceso al servidor |
| Configuración (id de Henry, política, ids del repositorio y de la cuenta de máquina) | `/etc/botops-verificador/` | Henry | Ídem |
| Credencial de lectura | Clave privada de una **GitHub App** de la organización, instalada solo en este repositorio, con *Contents*, *Pull requests* y *Metadata* de lectura. Genera tokens de instalación que caducan en 1 h (comprobado) | Henry | No es la cuenta de Henry ni la de máquina. Se recomienda una App y no un token personal, porque un token pertenece a una cuenta y solo hay una cuenta de máquina gratuita por persona |
| Registro de consumos | `/var/lib/botops-verificador/consumos/`, del usuario del servicio | Solo el servicio | El agente no tiene acceso al servidor |

**Revisión humana antes de instalar.** El código lo escriben agentes. Henry, o una evaluación independiente que él acepte, revisa la versión exacta: un archivo pequeño, solo con biblioteca estándar, que reutiliza la ligadura de `aprobacion.py`. Después se instala por commit y con el SHA-256 del paquete calculado **en el servidor**. Cada actualización sigue el mismo camino.

**Administración del servidor.** Desde la consola del proveedor con 2FA o con una clave SSH que no esté en el entorno del agente. La clave que se descarga al crear la App debe bajarse en un entorno sin agentes (§7) y borrarse en cuanto se copie al servidor.

## 7. Separar el entorno del agente de la sesión humana (antes de retirar nada)
| Opción en Windows | Qué aísla | Qué no aísla |
|---|---|---|
| **Usuario de Windows distinto para los agentes** (estándar, sin admin) | El Administrador de credenciales y DPAPI de Henry, su perfil (Chrome, VS Code, configuración de `gh` en `%APPDATA%`, `.ssh`), `HKCU` y sus variables de usuario, siempre que las ACL de `C:\Users\<henry>` lo nieguen [PC: comprobar en este equipo] | Nada si el usuario del agente es administrador. Tampoco las variables de sistema (`HKLM`), las carpetas compartidas ni que Henry inicie sesión en GitHub dentro de ese usuario. Hay que configurar de nuevo Claude Code, Git y la clonación del repositorio |
| **Perfil de Chrome distinto para Claude in Chrome** | La extensión solo controla ese perfil: no puede pulsar «Approve» con la sesión del perfil de Henry | Si es el mismo usuario de Windows, los procesos del agente pueden leer los archivos de los otros perfiles. Hasta dónde llega el cifrado de cookies de Chrome es [PC] |
| **Git Credential Manager por usuario de Windows** | Con usuarios separados, el almacén de GCM de cada uno solo contiene su cuenta | Con el mismo usuario, `git credential fill` obtiene cualquier cuenta guardada, aunque GCM distinga usuarios [PC] |
| **Variables de entorno por proceso** (token de máquina solo en el proceso del agente) | Qué credencial usa cada herramienta por defecto, lo que evita accidentes | No es una barrera: no impide leer archivos ni el almacén de credenciales |

**Recomendación.** Combinar las cuatro opciones *dentro* de un usuario de Windows propio y estándar para los agentes: Claude in Chrome en un perfil de ese usuario, GCM solo con la cuenta de máquina y el token solo en el proceso. Henry conserva su usuario y sus sesiones (incluidos sus push de H12 desde su propia copia). Así **no hace falta retirar credenciales de su usuario**. En este punto, este diseño sustituye a la §1 de `docs/propuesta-aprobacion-celular.md`, que pedía retirarlas todas: con un usuario separado basta con retirar lo que se lista abajo.

**Lo que no aísla ningún usuario de Windows: aplicaciones y conectores autorizados con la cuenta de Henry.** Algunas aplicaciones actúan con la cuenta de Henry desde fuera del equipo: aplicaciones OAuth, GitHub Apps autorizadas o instaladas y conectores de claude.ai o servidores MCP conectados a GitHub. Si tienen alcance sobre este repositorio y el agente puede invocarlas, por ejemplo con un conector de GitHub en la cuenta de claude.ai que usan las sesiones de los agentes, producirían revisiones con el `user.id` de Henry, y el verificador las aceptaría. En esta sesión no aparece ningún conector de GitHub, pero eso no sustituye al inventario.

**Inventario y medidas (decide Henry; solo para este repositorio):**
1. Henry revisa desde el celular:
   - en su cuenta, *Settings → Applications*: *Authorized OAuth Apps*, *Authorized GitHub Apps* e *Installed GitHub Apps*;
   - en la organización, las GitHub Apps instaladas y las políticas de acceso de terceros;
   - en claude.ai, los conectores.

   Para cada elemento anota si tiene alcance de repositorio y si llega a `TICDS-BotOps`.
2. **GitHub Apps instaladas en la organización**: cambiar su instalación a «Only select repositories» y **excluir `TICDS-BotOps`**. Las demás instalaciones y los demás repositorios no se tocan. Una autorización de usuario de una App solo alcanza los repositorios de su instalación [PC].
3. **Aplicaciones OAuth** con alcance `repo`: alcanzan todos los repositorios de Henry. La restricción de acceso de aplicaciones OAuth de la organización las limita, pero afecta a toda la organización, no solo a este repositorio. Henry elige entre esa restricción y revocar solo las que no use.
4. **Conectores de claude.ai o MCP con GitHub**: desconectarlos de la cuenta que usan los agentes, o limitar su instalación de forma que excluya este repositorio.
5. Lo que no se pueda limitar se registra como riesgo aceptado o como bloqueo de la ruta A.

**Cómo llega el trabajo ordinario a la copia de Henry (H12).** El agente hace commit en su propio clon, dentro de su usuario de Windows. Después exporta los commits nuevos con `git bundle` a una carpeta de intercambio: el agente escribe en ella y Henry la lee. Henry, desde su usuario:
- comprueba el paquete con `git bundle verify`;
- lo trae a **su** copia en un espacio de nombres propio, nunca sobre sus ramas locales ni con `refs/*:refs/*`: `git fetch <paquete> 'refs/heads/*:refs/remotes/agente/*'`, sin tags (`--no-tags`);
- revisa `git diff --text main..agente/main` (con `--text`, para que un `.gitattributes` con `-diff` no oculte cambios) y `git log main..agente/main` completos, con atención especial a `.gitattributes`, `.gitignore`, `.claude/`, `herramientas/hooks/`, binarios y archivos ejecutables (incluida la revisión de secretos de `docs/propuestas/github-publicacion.md` §1.1);
- solo después integra (`git merge --ff-only agente/main`) y hace el push como hasta ahora.

**Regla: en el usuario de Windows de Henry no se ejecuta código aportado por el agente.** Al integrar, su copia recibe `.claude/settings.json`, hooks, `herramientas/` y pruebas. Si Henry abre Claude Code, o ejecuta `unittest`, `cli.py` u otro script del repositorio en su usuario, ese código corre con su GCM y sus sesiones, y podría aprobar por la API con su `user.id`: sería un camino de autoaprobación que salta esta separación. Por tanto, en su usuario Henry solo usa Git para revisar, integrar y publicar. Las pruebas y los agentes se ejecutan en el usuario del agente, o en el servidor de operación. Excepción: código que Henry haya revisado línea a línea en esa misma versión. La regla incluye los editores: VS Code se abre en modo restringido, sin confiar en la carpeta (*Workspace Trust*), para no ejecutar tareas ni extensiones del repositorio. Incluye también la terminal: Git se ejecuta desde PowerShell o Git Bash, no desde `cmd.exe` situado dentro de la copia, porque `cmd` ejecuta antes un `git.bat` o `git.exe` de la carpeta actual.

Henry no ejecuta comandos de Git dentro del clon del agente, cuya configuración y hooks controla el agente. Los hooks de Git de su propia copia (`.git/hooks`) no viajan en el paquete, pero conviene comprobar que `core.hooksPath` no apunte a una carpeta del repositorio. En A1, otra opción es traer los commits desde el fork en GitHub, siempre con la misma revisión previa.

**Qué se retira, y solo eso:** lo que sea de Henry y resulte visible desde el usuario del agente y sirva para aprobar en este repositorio:
- variables de sistema `GH_TOKEN`/`GITHUB_TOKEN`;
- tokens incrustados en `.git/config` o en carpetas compartidas;
- sesiones de GitHub en el perfil de Chrome del agente.

No se revocan aplicaciones OAuth ni tokens de otros proyectos.

**Si se sigue con un solo usuario**, hay que retirar del equipo la credencial de Henry para `github.com` en GCM, cualquier sesión de GitHub en el perfil de Claude in Chrome, los tokens personales en archivos y la autenticación de `gh` (hoy no está autenticado). La garantía queda más débil, como señala el límite de la §1 de la propuesta.

**Comprobación.** La hace Henry desde el usuario del agente: `cmdkey /list` y que se deniegue el acceso a su perfil. Después revisa desde el celular *Sessions* y *Applications* de su cuenta.

## 8. Servidor: lo que falta por decidir
Ya decidido: separado del n8n de producción (ADR 0010), con la opción C de `conectores/n8n/propuesta-entorno-pruebas.md` como candidata. P25 sigue pendiente de U5.

| Punto | Propuesta | Por decidir |
|---|---|---|
| Proveedor | El del VPS actual, en una instancia aparte, u otro (Hetzner, DigitalOcean, Vultr, Lightsail) | U5 / Henry |
| Tamaño | 1 vCPU, 1 GB de RAM, 20-25 GB de disco. Basta para el verificador y para el ejecutor futuro | Si comparte con monitoreo. **No** con un n8n de pruebas al que accedan agentes |
| Región | La más cercana a Colombia (este de EE. UU.) [PC] | Henry |
| Sistema | Ubuntu 24.04 LTS, Python 3 del sistema, usuario de servicio `verificador`, sin puertos de entrada salvo administración y solo HTTPS saliente | — |
| Administración | Henry, desde la consola del proveedor con 2FA. Actualizaciones de seguridad automáticas | Quién lo sustituye si no está |
| Respaldo del registro | Instantánea del proveedor y copia diaria cifrada fuera del servidor, con la regla de restauración de la §5 | Destino de la copia |
| NTP | `systemd-timesyncd` o `chrony`. El verificador se niega a actuar si el reloj no está sincronizado [PC: forma de comprobarlo] o si difiere más de 2 min de la cabecera `Date` de GitHub | — |
| Coste mensual orientativo | USD 4-12 por el VPS y un 20 % más si se activan las copias del proveedor. Todos los precios [PC] | Presupuesto |

**Alternativas sin servidor.**
- **Un tercer usuario de Windows en este equipo**, sin escritura para el agente (ADR 0016, límite 0): no cuesta nada, pero solo funciona con el equipo encendido y depende de su administración. Sirve como paso intermedio.
- **GitHub Actions**: no sirve en Free con un repositorio privado. El *workflow* vive en un repositorio donde escribe la cuenta de máquina y no hay rama protegida (eso sería la ruta B).
- **Funciones sin servidor**: exigirían un almacén con escritura condicional para el nonce y dependencias externas. Más complejo [PC].

## 9. Pruebas posibles ya y su límite
Se pueden hacer ya:
- Respuestas simuladas de la API (`pulls`, `reviews`, `files`, `contents`, `users`) en `pruebas/datos-sinteticos/github/`, con datos sintéticos.
- Una función de verificación que reciba un lector de API inyectado. Sin red.

Pruebas de rechazo:
- revisor ajeno, o la cuenta de máquina aprobándose;
- estados `COMMENTED`, `CHANGES_REQUESTED` y `DISMISSED`, y una revisión posterior que no aprueba;
- `commit_id` distinto de `head.sha`;
- PR cerrado o fusionado;
- `base.ref`, repositorio o autor distintos;
- archivos de más, renombrados o modificados;
- cliente de la ruta distinto del JSON, nonce de la ruta distinto del JSON;
- hash alterado, forma no canónica;
- artefacto como symlink (`120000`) o submódulo (`160000`), SHA-1 de blob que no coincide, artefacto de más de 256 KB, binario o con NUL;
- revisión fuera de la ventana, solicitud vencida;
- nonce o revisión repetidos;
- paginación con la revisión decisiva en la segunda página;
- reloj desincronizado.

Estas pruebas demuestran la lógica, no la seguridad. Mientras el verificador corra en el mismo equipo y con el mismo usuario que el agente, rige el **límite 0 de ADR 0016**: el agente puede alterar el código, la configuración y el registro. La garantía solo existe con el verificador instalado fuera de su alcance (§6).

## 10. Decisiones pendientes de Henry
1. **Variante del agente**: A1 (*Read* y fork; GitHub impide escribir en `main`, pero deja una copia del repositorio en la cuenta de máquina y exige permitir forks privados) o A2 (*Write*; `main` sin barrera). Va junto con revisar H12: el PR lo abre la cuenta de máquina.
2. **Políticas de la organización**: permiso base «No permission», sin creación de repositorios por los miembros, aprobación obligatoria de tokens de grano fino y caducidad máxima de los tokens (se proponen 90 días).
3. **Aplicaciones y conectores de su cuenta** con alcance sobre este repositorio: qué se limita, qué se revoca y qué se acepta como riesgo (§7).
4. **Separación de entornos**: usuario de Windows propio para los agentes (recomendado), con paso de los commits por `git bundle`, o un solo usuario con la retirada acotada de la §7.
5. **Servidor**: proveedor, región, presupuesto y suplente de administración (cierra P25 y necesita U5), o el tercer usuario de Windows como paso intermedio.
6. **Identidad de lectura del verificador**: GitHub App (recomendada).
7. **Quién revisa el código del verificador** antes de instalarlo.
8. **Límites**: vigencia predeterminada de 1 h y máxima de 24 h (ADR 0016, pendiente 6), y tamaño máximo del artefacto de 256 KB.
