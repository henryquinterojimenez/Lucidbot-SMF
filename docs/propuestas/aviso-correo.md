# Propuesta — aviso de fin de ronda por correo corporativo (H2)

**Fecha**: 2026-10-24 · **Tarea**: T-20261024-61 · **Estado**: conector preparado y probado con un servidor simulado. **No se ha enviado nada.** Proveedor y autenticación pendientes de confirmar.
**Decisión H2 (Henry)**: destinatario personal autorizado y remitente del correo corporativo de ticds.com. Las direcciones no se copian en este documento; el código guarda su SHA-256.

## 1. Qué hay hecho
- `herramientas/botops/aviso_correo.py`: transporte SMTP sobre TLS para `Supervisor.avisar()`, con las restricciones del hook de Gmail (`herramientas/hooks/proteger.py`):
  - un solo destinatario, el autorizado; remitente autorizado; ni copias, ni HTML, ni adjuntos;
  - asunto y cuerpo idénticos a los que genera el supervisor desde el registro de la ronda, con el aviso en «enviando»;
  - ni la clave ni el usuario SMTP pueden aparecer en el aviso;
  - una sola vez por ronda e intento, con la **misma marca** que usa el hook. Si la marca ya existe (otro mecanismo lo intentó, o el estado se restauró desde Git con las marcas en disco), el aviso queda en «verificar» y **no se reintenta**: probado a través de `Supervisor.avisar()`;
  - si existe la variable del hook (`BOTOPS_AVISO_DESTINO`), debe ser el mismo destinatario que `BOTOPS_MAIL_TO`.
  
  Todas las comprobaciones ocurren **antes** de conectar. Un fallo antes de enviar, incluido el de autenticación, cuenta como «no salió». Un corte después de enviar deja el aviso en «verificar» y no se reenvía a ciegas.
- **Interruptor**: `BOTOPS_MAIL_ENVIO=activo`, leído **solo del archivo local de variables** (una variable de entorno del proceso no lo activa) y comprobado en **cada envío**, también si el transporte se construye a mano. Sin él, `transporte_configurado()` devuelve `None` y el aviso queda «no_configurado». Es una puerta de procedimiento: un proceso con el mismo usuario podría editar ese archivo. `cli.py supervisor ronda-cerrar` **no usa todavía** este transporte: conectarlo es el último paso, tras la prueba del §4.
- Pruebas: `pruebas/test_aviso_correo.py` (20 casos con servidor simulado, direcciones `.test` y una clave ficticia; la segunda versión responde a la evaluación independiente).
- **Política**: el aviso es interno, a la persona responsable y sobre el propio proyecto (cliente «comun»). No es `envio_mensaje` a contactos de un cliente, así que no pasaría por `politica.py` de ningún cliente. Esa excepción es una **propuesta pendiente de decisión de Henry**, anotada en ADR 0015 («Correo»). Las restricciones están en el código del conector (AGENTS.md §2.4).
- **Integración con el proveedor de secretos comprobada** (2026-10-24, `aviso_correo.comprobar()` ejecutado por la sesión principal en R-07; solo devuelve nombres y booleanos, y esa salida es la evidencia):
  - `BOTOPS_MAIL_FROM` y `BOTOPS_MAIL_TO` **ya están definidas** y coinciden con las autorizadas;
  - faltan `BOTOPS_MAIL_SMTP_HOST`, `BOTOPS_MAIL_SMTP_PUERTO`, `BOTOPS_MAIL_USUARIO` y `BOTOPS_MAIL_CLAVE`;
  - interruptor apagado.
  
  No se leyó ni mostró ningún valor en el chat ni en los registros.

## 2. Proveedor del correo de ticds.com (inferencia, por confirmar)
DNS público, consultado el 2026-10-24:
- `MX ticds.com` → `mail.ticds.com` → `199.79.62.121`, cuyo nombre inverso es `cp-34.webhostbox.net`;
- SPF: `v=spf1 a mx include:websitewelcome.com ~all`.

Eso apunta a **correo del hosting compartido con cPanel** (Webhostbox / PublicDomainRegistry; el SPF incluye HostGator), no a Google Workspace ni a Microsoft 365. **No está confirmado**: Henry debe confirmarlo en el panel del hosting.

## 3. Qué configurar cuando se confirme
Si es cPanel, como apunta el DNS:

| Variable | Valor habitual en cPanel | Dónde se obtiene |
|---|---|---|
| `BOTOPS_MAIL_SMTP_HOST` | `mail.ticds.com`, o el servidor que indique cPanel («Configurar cliente de correo») | cPanel → Cuentas de correo → *Connect Devices* |
| `BOTOPS_MAIL_SMTP_PUERTO` | `465` (SSL/TLS) | Mismo sitio. El conector usa TLS implícito; 587 con STARTTLS no está implementado |
| `BOTOPS_MAIL_USUARIO` | La dirección completa del buzón | Mismo sitio |
| `BOTOPS_MAIL_CLAVE` | La contraseña del buzón | La pone Henry. Recomendado: un **buzón propio para avisos** (p. ej. `botops@`), con su contraseña, en vez de la del buzón personal |
| `BOTOPS_MAIL_ENVIO` | `activo` | Solo cuando Henry apruebe el primer envío real |

- Las escribe **Henry** en el archivo local de variables de BotOps (ADR 0009, excluido de Git), nunca en el chat, en `settings.json` ni en variables globales de Windows.
- Si se usa un buzón propio, su dirección debe ser `BOTOPS_MAIL_FROM` y su huella se añade a `REMITENTES_AUTORIZADOS` (cambio de código con prueba).
- Si el proveedor resulta ser Google Workspace o Microsoft 365, la autenticación cambia (contraseña de aplicación u OAuth) y se ajusta el transporte antes de configurar nada.
- Comprobar sin enviar ni mostrar valores (desde `herramientas/`):
  `python -c "from botops import aviso_correo as ac; e = ac.comprobar(); print(e)"`

## 4. Prueba concreta (no ejecutada; requiere la aprobación de Henry)
1. Henry añade las 4 variables SMTP. `comprobar()` debe devolver `faltan: []` con las dos direcciones autorizadas.
2. Henry pone `BOTOPS_MAIL_ENVIO=activo` y aprueba **un** envío real, que sea el aviso de una ronda **ya cerrada**: el resumen de esa ronda generado por el supervisor, sin texto adicional.
3. El agente conecta `transporte_configurado()` en `ronda-cerrar` (cambio de código con prueba) o lanza `avisar()` sobre esa ronda una sola vez.
4. Resultado esperado: estado «enviado» con un `Message-ID`; **un** correo en la bandeja del destinatario, con remitente corporativo, asunto `[TICDS BotOps] Ronda R-…: …` y el resumen en texto plano.
5. Si queda en «verificar», Henry comprueba la bandeja y se registra con `confirmar_aviso`. **No se reenvía.**
6. Repetir `avisar()` sobre la misma ronda no debe enviar un segundo correo.
7. Para desactivar: quitar `BOTOPS_MAIL_ENVIO`, o borrar las variables SMTP.

## 5. Límites
- Un dato de acceso de menos de 4 caracteres no se busca en el aviso (para no bloquear por coincidencias triviales).
- La redacción del resumen cubre claves, correos y teléfonos, no nombres propios (como en el hook).
- La huella de un correo se puede adivinar: evita publicar las direcciones, no las protege.
- La clave SMTP la lee el proceso que envía y vive en el archivo local, con los permisos del usuario.
- Relación con H8: el hook de Gmail solo actúa si `settings.json` dirige las herramientas de Gmail a él, y eso sigue pendiente de aplicación manual. Este conector no depende de H8 y no usa el conector de Gmail.
