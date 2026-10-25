# Propuesta — aviso de fin de ronda por correo corporativo (H2, H11)

**Fecha**: 2026-10-24 (revisada en R-20261024-08 y R-20261025-01) · **Tareas**: T-20261024-61, T-20261025-03 · **Estado**: conector preparado y probado con un servidor simulado. Henry confirmó la configuración el 2026-10-25 (§3). **No se ha conectado ni enviado nada.** Faltan las variables que pone Henry y su autorización de la comprobación de conexión y del asunto y el cuerpo exactos (§4).
**Decisiones de Henry**: H2, destinatario personal autorizado y remitente corporativo de ticds.com. H11, opción B: el aviso pasa por una operación propia de `politica.py`. Las direcciones no se copian en este documento; `politica.py` guarda su SHA-256.

## 1. Qué hay hecho
- `herramientas/botops/aviso_correo.py`: transporte SMTP sobre TLS para `Supervisor.avisar()`. Antes de conectar, **`politica.permitir(POLITICA_INTERNA, "aviso_cierre_ronda", mensaje=…)`** (H11 B) decide sobre el mensaje completo:
  - remitente y destinatario fijos, solo esos dos; ni copias, ni HTML, ni adjuntos, ni ningún otro campo;
  - sin secretos ni datos que la redacción ocultaría (claves, correos, teléfonos);
  - intento entre 1 y 3, el que registra el supervisor;
  - la operación solo existe en el ámbito interno «comun»: la política de un cliente no la admite.

  Además, el conector comprueba:
  - asunto y cuerpo idénticos a los que genera el supervisor desde el registro de la ronda, con el aviso en «enviando»;
  - ni la clave ni el usuario SMTP pueden aparecer en el aviso;
  - una sola vez por ronda e intento, con la **misma marca** que usa el hook. Si la marca ya existe (otro mecanismo lo intentó, o el estado se restauró desde Git con las marcas en disco), el aviso queda en «verificar» y **no se reintenta**: probado a través de `Supervisor.avisar()`;
  - si existe la variable del hook (`BOTOPS_AVISO_DESTINO`), debe ser el mismo destinatario que `BOTOPS_MAIL_TO`.
  
  Todas las comprobaciones ocurren **antes** de conectar.
- **Interruptor**: `BOTOPS_MAIL_ENVIO=activo`, leído **solo del archivo local de variables** (una variable de entorno del proceso no lo activa) y comprobado en **cada envío**, también si el transporte se construye a mano. Sin él, `transporte_configurado()` devuelve `None` y el aviso queda «no_configurado». Es una puerta de procedimiento: un proceso con el mismo usuario podría editar ese archivo. `cli.py supervisor ronda-cerrar` **no usa todavía** este transporte: conectarlo es el último paso, tras la prueba del §4.
- Pruebas: `pruebas/test_aviso_correo.py` (servidor simulado, direcciones `.test` y una clave ficticia; incluye TLS verificado, nombre visible, comprobación de conexión y prueba única), `pruebas/test_conciliacion_aviso.py` y `pruebas/test_politica.py` (operación `aviso_cierre_ronda`).
- **Gmail ya no es vía de aviso**: el hook pasa el aviso de Gmail por la misma operación, y como el conector de Gmail envía desde la cuenta conectada sin declarar remitente, la política lo rechaza siempre. Por eso H8 propone ahora negar también `send_message` (`docs/propuestas/guia-manual-h8-h5a.md`).
- **Qué garantiza y qué no** (no se promete entrega exactamente una vez; SMTP no lo permite):
  - **límite**: como máximo **3 intentos por ronda = 1 intento inicial + 2 reintentos**, y solo tras un fallo confirmado y transitorio. «Hasta 3 veces» en documentos anteriores significa esto, nunca 3 reintentos (R-20261025-01);
  - **fallo confirmado que exige corrección**: el mensaje no salió y reintentar no lo arregla. Ocurre con:
    - credenciales rechazadas;
    - un fallo de TLS o de certificado;
    - un servidor que no se resuelve o que no admite AUTH;
    - una restricción del aviso o de la política;
    - un mensaje que no se puede construir;
    - un rechazo permanente (5xx).

    El aviso queda en «requiere_correccion» y **no se reintenta automáticamente**. Otro intento exige que Henry corrija la causa y lo autorice (`supervisor reenviar-aviso`);
  - **fallo confirmado transitorio** (no conecta, o el servidor responde con un rechazo temporal 4xx): el mensaje no fue aceptado, y `avisar()` reintenta dentro del límite;
  - **resultado incierto** (corte, tiempo agotado o error de red durante o después de enviar los datos): el servidor pudo aceptarlo. El aviso queda en «verificar» en el estado persistente del supervisor y **no se reintenta**. Henry lo concilia a mano (`supervisor conciliar-aviso`, §4);
  - **aceptado** (respuesta 250): se guarda el Message-ID. Aceptado por el servidor no es lo mismo que entregado en la bandeja;
  - como mucho sale **un envío automático por intento**; tras un resultado incierto puede haber llegado uno que no consta.
- **Integración con el proveedor de secretos comprobada** (2026-10-24, `aviso_correo.comprobar()` ejecutado por la sesión principal en R-07; solo devuelve nombres y booleanos, y esa salida es la evidencia):
  - `BOTOPS_MAIL_FROM` y `BOTOPS_MAIL_TO` **ya están definidas** y coinciden con las autorizadas;
  - faltan `BOTOPS_MAIL_SMTP_HOST`, `BOTOPS_MAIL_SMTP_PUERTO`, `BOTOPS_MAIL_USUARIO` y `BOTOPS_MAIL_CLAVE`;
  - interruptor apagado.
  
  No se leyó ni mostró ningún valor en el chat ni en los registros.

## 2. Proveedor del correo de ticds.com (inferencia del DNS; datos confirmados por Henry en el §3)
DNS público, consultado el 2026-10-24:
- `MX ticds.com` → `mail.ticds.com` → `199.79.62.121`, cuyo nombre inverso es `cp-34.webhostbox.net`;
- SPF: `v=spf1 a mx include:websitewelcome.com ~all`.

Eso apunta a **correo del hosting compartido con cPanel** (Webhostbox / PublicDomainRegistry; el SPF incluye HostGator), no a Google Workspace ni a Microsoft 365. Henry confirmó el servidor, el puerto y la seguridad el 2026-10-25 (§3).

## 3. Configuración confirmada por Henry (2026-10-25)
Datos: servidor `mail.ticds.com`, puerto 465, **SSL/TLS implícito**, usuario y remitente el buzón corporativo de H11, nombre visible «TIC Digital Services» y destinatario el de H11. Nada se ha conectado ni enviado.

| Variable (nombre exacto que lee el código) | Valor | Notas |
|---|---|---|
| `BOTOPS_MAIL_FROM` | buzón corporativo (H11) | Ya definida (R-07) |
| `BOTOPS_MAIL_TO` | destinatario (H11) | Ya definida (R-07) |
| `BOTOPS_MAIL_SMTP_HOST` | `mail.ticds.com` | Es también el nombre con el que se valida el certificado |
| `BOTOPS_MAIL_SMTP_PUERTO` | `465` | TLS implícito: cifrado desde el primer byte |
| `BOTOPS_MAIL_USUARIO` | el mismo buzón corporativo | |
| `BOTOPS_MAIL_CLAVE` | la contraseña del buzón | Solo la escribe Henry en el archivo local de variables. Nunca se muestra |
| `BOTOPS_MAIL_NOMBRE` | `TIC Digital Services` | **Nueva** (R-20261025-01). Opcional: solo vale un nombre de `politica.AVISO_NOMBRES_VISIBLES` |
| `BOTOPS_MAIL_ENVIO` | `activo` | Solo cuando Henry autorice conectar. Hace falta **también para la comprobación de conexión**, y desde ese momento el transporte queda habilitado para enviar. El envío de prueba sigue exigiendo la huella aprobada (§4). Para apagarlo, se quita la línea |

**TLS**: no hay variable de modo TLS, y no hace falta una. El conector solo usa `smtplib.SMTP_SSL`, que es TLS implícito, con `contexto_tls()`. Ese contexto:
- valida el certificado con los certificados raíz del sistema;
- comprueba el nombre del servidor;
- exige TLS 1.2 o superior;
- se detiene antes de conectar si no verifica.

No admite STARTTLS ni conexiones sin cifrar. Variables como `SMTP_SSL` o `SMTP_SENDER` **no las lee el código**.

**Formato de las variables**: una línea `NOMBRE=valor` por variable. Las comillas externas se quitan y los espacios de los extremos también. Una contraseña que empiece o termine con espacios no se leería igual.

- Las escribe **Henry** en el archivo local de variables de BotOps (ADR 0009, excluido de Git), nunca en el chat, en `settings.json` ni en variables globales de Windows.
- Usar otro remitente (por ejemplo, un buzón propio para avisos) **cambiaría lo que Henry fijó en H11** y necesita una decisión suya antes. Después, su huella se añadiría a `politica.AVISO_REMITENTES`, con prueba.
- Si el proveedor resulta ser Google Workspace o Microsoft 365, la autenticación cambia (contraseña de aplicación u OAuth) y se ajusta el transporte antes de configurar nada.
- Comprobar sin enviar ni mostrar valores (desde `herramientas/`):
  `python -c "from botops import aviso_correo as ac; e = ac.comprobar(); print(e)"`

## 4. Prueba concreta (ejecutada el 2026-10-25 con autorización de Henry: un intento, aceptado; recepción confirmada por Henry)
1. Henry añade `BOTOPS_MAIL_SMTP_HOST`, `BOTOPS_MAIL_SMTP_PUERTO`, `BOTOPS_MAIL_USUARIO`, `BOTOPS_MAIL_CLAVE` y `BOTOPS_MAIL_NOMBRE`. `comprobar()` debe devolver `faltan: []` y todos los booleanos en `true`; no conecta.
2. **Comprobación de conexión y autenticación** (red; requiere autorización): `aviso_correo.probar_conexion()`.
   - Control en el código: sin `BOTOPS_MAIL_ENVIO=activo`, que pone Henry, no conecta. El envío sigue exigiendo además la huella aprobada (paso 4).
   - Abre TLS implícito verificado, se autentica y cierra **sin enviar nada**.
   - Solo devuelve `conexion_tls`, `autenticacion` y el tipo de error. Nunca devuelve valores, respuestas del servidor ni registros de autenticación (el modo de depuración de `smtplib` no se activa).
3. **Vista previa** (sin red y sin secretos): `aviso_correo.vista_previa(s, ronda, remitente, destino, "TIC Digital Services")`.
   - Devuelve el asunto y el cuerpo **exactos**, la huella SHA-256 del cuerpo y la decisión de `aviso_cierre_ronda` sobre el primer intento.
   - Henry autoriza el envío de esa huella concreta. El cuerpo incluye los pendientes de toda la cola: cualquier cambio en la cola cambia la huella, y entonces hay que mostrar y aprobar el cuerpo otra vez. Por eso la vista previa se muestra justo antes del envío.
4. **Envío único** (red; requiere autorización y `BOTOPS_MAIL_ENVIO=activo`): `aviso_correo.enviar_prueba_unica(s, ronda, huella)`.
   - Se ejecuta dentro de `with Supervisor.abrir() as s:`, para tener el cerrojo y guardar el resultado.
   - Pasa por `avisar()`, el transporte y la política, como cualquier aviso, y hace **un solo intento**.
   - Se niega en tres casos: si el cuerpo que se generaría ya no tiene la huella aprobada (por ejemplo, porque cambió la cola), si el aviso ya tuvo intentos o si falta configuración.
   - Si el intento falla de forma confirmada, el aviso queda en «no_enviado» o «requiere_correccion», sin reintento automático.
   - Resultado esperado: estado «enviado» con un `Message-ID` y **un** correo de «TIC Digital Services» desde el buzón corporativo, con el asunto y el cuerpo aprobados en texto plano.
5. Si queda en «verificar», Henry comprueba la bandeja de entrada y, si puede, la de enviados del servidor. Después registra lo que encontró, solo con su decisión:
   ```
   python herramientas/botops/cli.py supervisor conciliar-aviso R-… enviado|no_enviado|incierto --quien "Henry" --evidencia "dónde y cómo se buscó"
   ```
   - Queda registrado quién lo decidió, cuándo, con qué evidencia y en qué intento, y se conserva el historial del aviso.
   - **Conciliar no reenvía nada**:
     - «enviado» lo cierra;
     - «no_enviado» lo deja parado;
     - «incierto» lo mantiene en «verificar».
   - Solo hay otro intento con una decisión explícita, dentro del límite de 1 intento inicial + 2 reintentos:
     ```
     supervisor reenviar-aviso R-… --quien "Henry" --motivo "…"
     ```
     Si el resultado sigue incierto, además hay que aceptar expresamente un posible duplicado con `--acepto-duplicado`.
   - El estado se puede consultar con `supervisor aviso R-…`.
6. Repetir `avisar()` sobre la misma ronda no debe enviar un segundo correo.
7. Para desactivar: quitar `BOTOPS_MAIL_ENVIO`, o borrar las variables SMTP.

## 5. Límites
- Un dato de acceso de menos de 4 caracteres no se busca en el aviso (para no bloquear por coincidencias triviales).
- La redacción del resumen cubre claves, correos y teléfonos, no nombres propios (como en el hook).
- La huella de un correo se puede adivinar: evita publicar las direcciones, no las protege.
- La clave SMTP la lee el proceso que envía y vive en el archivo local, con los permisos del usuario.
- Relación con H8: el hook de Gmail actúa porque `settings.json` dirige a él las herramientas de Gmail (aplicado por Henry el 2026-10-25). Este conector no depende de H8 y no usa el conector de Gmail.

## 6. Autorización continua (Henry, 2026-10-25)
- **Qué cubre**: el aviso de cierre de cada ronda que Henry autorizó iniciar. Sale desde el buzón corporativo, solo al destinatario autorizado y con un resumen por ronda generado desde su registro. No lleva copias, adjuntos, secretos ni datos personales de clientes. Siempre pasa por `aviso_cierre_ronda` y los controles de este conector.
- **Cómo**: `supervisor ronda-cerrar` guarda el resumen en `tareas/supervisor/rondas/` y llama a `aviso_correo.avisar_cierre()`. Esta exige una ronda cerrada con la autorización registrada y el interruptor activo; sin él, el aviso queda «no_configurado» y local.
- **Integridad**: sustituye la aprobación de la huella de cada resumen. `avisar()` guarda la huella del cuerpo preparado y el transporte no envía un cuerpo con otra huella.
- **Límites**: 1 intento + 2 reintentos, y solo de fallos transitorios confirmados. Lo incierto queda en «verificar» y no se reenvía. Si el correo falla, la terminal lo informa y el resumen queda en local.
- **No cubre**: otros correos, iniciar rondas ni contactar clientes o proveedores. La recepción la registra la persona con `supervisor confirmar-recepcion R-… --quien … --evidencia …`.

## 7. Decisiones de la persona sobre avisos: control de procedimiento (P32, 2026-10-25)
- **Qué hay**: `conciliar-aviso`, `reenviar-aviso` y `confirmar-recepcion` exigen `--quien`, y el código rechaza unos pocos nombres de agente («Claude», «agente», «supervisor»…). **Eso no verifica que quien lo ejecuta sea una persona**: cualquier otro nombre pasa. Hoy es un **control de procedimiento**, no de identidad.
- **Mientras no exista un mecanismo verificable**, los agentes no ejecutan esos comandos.
  - El hook (`proteger.py`, regla 6) bloquea en Bash y PowerShell cualquier comando que **nombre** esas acciones o sus métodos, en cualquier posición, después de quitar comillas, barras invertidas y acentos graves. Solo pasa un `grep` simple en Bash.
  - Es coincidencia de texto. **No ve** código escrito antes en un archivo y ejecutado después, ni un nombre armado por partes, ya sea en la propia shell (variables partidas, `$(printf …)`, llaves, `$'\x2d'`, base64 o `rev` en una tubería, concatenación en PowerShell) o dentro de un intérprete. Por eso la regla para los agentes es procedimiento: no hacerlo nunca, aunque la shell lo permitiera.
  - Falso positivo aceptado: un `sed`, `Select-String` o mensaje de commit que nombre esas acciones también se bloquea.
- **Comandos preparados para Henry**, que los ejecuta él en su propia terminal de PowerShell, en la carpeta del repositorio. Sustituye `R-…` por la ronda y redacta tú la evidencia:
  ```powershell
  # Consultar el estado de un aviso (solo lectura; esto sí lo puede hacer un agente)
  python herramientas/botops/cli.py supervisor aviso R-…
  # Aviso en «verificar»: registrar lo que comprobaste (no reenvía nada)
  python herramientas/botops/cli.py supervisor conciliar-aviso R-… enviado --quien "Henry" --evidencia "dónde y cómo lo buscaste"
  python herramientas/botops/cli.py supervisor conciliar-aviso R-… no_enviado --quien "Henry" --evidencia "…"
  python herramientas/botops/cli.py supervisor conciliar-aviso R-… incierto --quien "Henry" --evidencia "…"
  # Autorizar otro intento (dentro de 1 + 2); con un resultado incierto, aceptar el posible duplicado
  python herramientas/botops/cli.py supervisor reenviar-aviso R-… --quien "Henry" --motivo "por qué"
  python herramientas/botops/cli.py supervisor reenviar-aviso R-… --quien "Henry" --motivo "por qué" --acepto-duplicado
  # Confirmar que el aviso llegó a tu bandeja
  python herramientas/botops/cli.py supervisor confirmar-recepcion R-… --quien "Henry" --evidencia "visto en la bandeja de entrada el AAAA-MM-DD"
  ```
  `reenviar-aviso` solo deja el aviso en «pendiente». Hoy no hay un comando que ejecute ese intento en una ronda ya cerrada: hace falta pedirlo de forma expresa, y no se construye ahora.
