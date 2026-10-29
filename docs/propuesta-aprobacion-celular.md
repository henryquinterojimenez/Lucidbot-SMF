# Propuesta: aprobación desde el celular (P14)

**Fecha**: 2026-10-29 · **Tarea**: T-20261029-03 · **Cliente**: comun · **Estado**: **propuesta, no implementada**. P14 (`tareas/registro.md`) sigue **abierto**.

Bases: ADR 0007 (`docs/decisiones/0007-identidad-y-aprobacion-humana.md`): aprobar desde el celular con un servicio autenticado, sin llaves físicas ni claves locales, y evaluar GitHub. ADR 0016 (`docs/decisiones/0016-aprobacion-verificable.md`): el prototipo `ssh-keygen -Y` (`herramientas/botops/aprobacion.py`, `pruebas/test_aprobacion.py`) se conserva como **prototipo probado**, sin integrar. ADR 0010 (`docs/decisiones/0010-arquitectura-tres-entornos-e-ia.md`): el entorno de operación no tiene ubicación (P25, que depende de U5). ADR 0008 (`docs/decisiones/0008-repositorio-github.md`): repositorio privado en `TIC-Digital-Services`, plan gratuito según E3, por comprobar. ADR 0003 (`docs/decisiones/0001-0006-fundacionales.md`): `ETAPA_NIVEL_MAXIMO = 2`. Esta propuesta no la cambia.

**Comprobación de las afirmaciones sobre GitHub** (evaluación independiente del 2026-10-29, en documentación oficial):

| Afirmación | Estado | Fuente |
|---|---|---|
| El autor de un PR no puede aprobarlo | Confirmada | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews |
| «Prevent self-review» en Environments | Confirmada | https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment |
| Revisores obligatorios de Environments en repositorio privado: solo Enterprise (Free, Pro y Team, solo repositorios públicos) | Confirmada | https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments |
| Ramas protegidas y CODEOWNERS en repositorio privado de una organización: desde Team | Confirmada | https://docs.github.com/en/get-started/learning-about-github/githubs-plans y https://github.com/pricing |
| Precios: Team USD 4 y Enterprise USD 21 por usuario y mes | Confirmada el 2026-10-29 | https://github.com/pricing |
| Cuenta de máquina: una gratuita por persona, de cuyo uso responde su dueño | Confirmada | https://docs.github.com/en/site-policy/github-terms/github-terms-of-service |
| Aprobar un despliegue desde GitHub Mobile | Confirmada solo en un changelog de 2021 | https://github.blog/changelog/2021-04-01-reviewing-deployments-on-github-mobile/ |
| Aprobar un PR (y no solo «revisarlo») desde GitHub Mobile | **No encontrada**: la documentación solo habla de «review» | https://docs.github.com/en/get-started/using-github/github-mobile |

Lo que sigue marcado **[PC]** sigue sin comprobar.

## 1. Identidad que los agentes no puedan usar
**Por qué no vale un token en el equipo de desarrollo.** Los agentes corren con el mismo usuario de Windows (ADR 0007, Consecuencias). Hoy Henry hace los push con Git Credential Manager (`docs/propuestas/github-publicacion.md` §3). Ese token es **suyo** y tiene alcance de repositorio, así que cualquier proceso del mismo usuario podría usarlo para aprobar en su nombre por la API, ya sea una revisión de PR o un despliegue pendiente. Pasa lo mismo con una sesión de GitHub abierta en el Chrome que maneja Claude in Chrome: el agente podría pulsar «Approve». El 2FA protege el inicio de sesión, pero no un token ni una sesión que ya existen.

**Control propuesto: separar las cuentas.**
- **Cuenta de máquina** para los agentes (p. ej. `ticds-botops-bot`, nombre por decidir). Es la única credencial de GitHub en el equipo de desarrollo: rol mínimo, sin owner ni admin y nunca revisora.
- **Cuenta de Henry** (`henryquinterojimenez`; requisito: 2FA activo, sin comprobar [PC]) solo en la app GitHub Mobile y en dispositivos donde no corren agentes. Antes de dar la ruta por segura, Henry hace un **inventario y retira del equipo de desarrollo todas las credenciales de su cuenta**, y después lo comprueba:
  - la credencial de Git en el Credential Manager de Windows;
  - el token de la CLI `gh` (`gh auth login`), que ADR 0007 excluye expresamente («No valen»), y cualquier `GH_TOKEN` o `GITHUB_TOKEN` en variables o archivos;
  - los tokens personales (PAT clásicos y de grano fino) guardados en archivos, configuraciones o gestores;
  - las sesiones de GitHub en Chrome (incluido el perfil que usa Claude in Chrome), VS Code y GitHub Desktop;
  - las aplicaciones OAuth y GitHub Apps autorizadas en su cuenta que tengan alcance de escritura o de revisión;
  - las claves SSH y de firma de su cuenta que estén en el equipo. No sirven para aprobar, pero permiten hacer push como Henry y saltarse H12.

  Comprobación posterior, hecha por Henry desde el celular o desde otro equipo: en la configuración de su cuenta (*Sessions*, *Personal access tokens*, *Applications*) no queda ningún token, sesión ni aplicación que corresponda al equipo de desarrollo. Esto **no lo puede verificar el agente** sobre sí mismo.
- **Cambio de una decisión previa**: hoy los push los hace Henry (H12 y las reglas `deny` de `.claude/settings.json`). Con esta ruta, la cuenta de máquina abriría ramas y PR de solicitud. Si Henry lo acepta, hace falta una decisión explícita que revise H12 y el alcance de esa cuenta: solo ramas de solicitud, nunca `main`. Sin esa decisión, los agentes preparan la solicitud en local y Henry hace el push, como hoy.

**Límite honesto si se comparte la cuenta.** Si agentes y Henry usan la misma cuenta, **nada** impide que el agente apruebe. GitHub no deja que el autor de un PR lo apruebe, y en Environments la opción «Prevent self-review» impide que quien lanzó el despliegue lo apruebe (ambas confirmadas, ver la tabla). Pero las dos reglas miran la **cuenta**, no a la persona: con el token de Henry, el agente lanza con una cuenta y aprueba con la otra. La protección real es que la credencial de Henry no esté en el equipo. «Prevent self-review» solo es una segunda capa.

## 2. Qué ve Henry antes de aprobar
**Ruta recomendada (A): revisión de un PR desde GitHub Mobile.**
1. El agente abre un PR con la cuenta de máquina. El PR solo añade la carpeta `clientes/<id>/versiones/solicitudes/<nonce>/`, con `solicitud.json` (mismo formato canónico de `aprobacion.py`: cliente, acción, `hash_artefacto`, nonce, `emitida_en`, `vence_en`, aprobador y descripción) y el **artefacto exacto**.
2. En «Files changed», Henry ve el cliente (en la ruta y en el JSON), la acción, el hash y el contenido completo del paquete. El **diff lo dibuja GitHub, no el agente**. Por eso Henry no tiene que calcular hashes a mano, como sí exige el límite 4 de ADR 0016: la aprobación queda ligada al commit (`commit_id` de la revisión) y el verificador calcula él mismo el hash a partir de ese commit.
3. Henry pulsa «Approve». **Sin confirmar** que la app GitHub Mobile ofrezca «Approve» en un PR (la documentación solo dice «review»). Si no lo ofrece, Henry lo hace desde el navegador del celular en github.com, con la misma cuenta y 2FA, y el control no cambia. Se comprueba en la primera prueba con datos sintéticos.

El título y la descripción del PR los escribe el agente, así que solo informan. Lo que vale es la carpeta y el commit. Los paquetes deben ser pequeños, porque la app puede truncar los diff grandes [PC].

## 3. Verificación fuera del entorno de desarrollo
La verificación corre en el **entorno de operación** (ADR 0010, punto 4: «el servicio que ejecuta cada cambio real verifica la aprobación»), con código instalado por Henry en una versión fija. Como ese código lo escriben agentes, instalarlo en versión fija no basta: Henry (o una revisión independiente que él acepte) debe revisarlo antes de instalarlo. Ni el código ni la configuración se leen del repositorio en el momento de ejecutar, porque la cuenta de máquina puede escribir en él. Con un token **de solo lectura** del repositorio, de una identidad propia del verificador (una GitHub App instalada solo en este repositorio con permisos de lectura de contenido y PR, o un token de grano fino de solo lectura). **No** es la cuenta de Henry ni la cuenta de máquina, y vive solo en el servidor. Con él, el verificador:
- lee las revisiones del PR y exige que la **última** revisión de Henry tenga `state = APPROVED` (si después pidió cambios o la descartó, no vale), que el revisor sea el **id numérico** de Henry (no el login) y que figure en los aprobadores de la política del cliente **guardada en el servidor**. Además, que el autor del PR sea distinto del revisor, que `commit_id` sea igual al head actual y que el PR siga abierto;
- lee los archivos del PR en ese `commit_id` y exige que sean **exactamente** la carpeta de la solicitud. Cualquier otro archivo se rechaza, para que no pase como autorización un PR de código;
- reutiliza la lógica de `aprobacion.py` sin cambios de criterio: forma estricta y canónica; **comparación exacta** de cliente y acción con los de la ejecución real; hash calculado sobre los bytes que se van a ejecutar; vigencia con un máximo de 24 h, tolerancia de 2 min y una revisión hecha entre `emitida_en` y `vence_en`; y **uso único** con `_consumir()` (`O_CREAT|O_EXCL`), como último paso y antes de ejecutar.

Para esto haría falta separar en `aprobacion.py` la «ligadura» (forma, cliente, acción, hash, fechas y consumo) de la «prueba» (firma SSH o revisión de GitHub). Es otra tarea, con evaluación independiente. Aquí solo se propone.

**Alternativa (B): GitHub Environments.** Un job con `environment:` que tenga «required reviewers» (Henry) y «prevent self-review», y la opción de que el administrador se salte las reglas desactivada. Henry aprueba el despliegue desde GitHub Mobile [PC] y el runner de GitHub ejecuta. Así no hace falta servidor, pero en un repositorio **privado** los revisores obligatorios exigen **GitHub Enterprise** (confirmado, ver la tabla). Además, el verificador y el workflow viven en el repositorio, así que habría que proteger `main` con revisión obligatoria y CODEOWNERS (desde Team, confirmado). Y los secretos de los clientes quedarían en GitHub.

## 4. Registro y protección contra reutilización
- Un archivo por nonce en el servidor (`_consumir`, solo anexar), con el id de la revisión, el commit, el hash y la hora. Ese registro tiene respaldo, y el agente no tiene acceso al servidor.
- Antes de ejecutar se rechaza: nonce ya consumido, revisión descartada (*dismissed*), revisión de otro commit, PR cerrado y solicitud vencida. Después de ejecutar, la cuenta de máquina cierra el PR (el verificador solo lee). El cierre es solo orden: lo que impide reutilizar la aprobación es el nonce consumido en el servidor.
- Cualquier cambio de un byte obliga a abrir un PR nuevo, con nonce y revisión nuevos.

## 5. Costes y alojamiento (precios de GitHub comprobados el 2026-10-29; VPS [PC])
| Pieza | Requisito | Coste orientativo |
|---|---|---|
| GitHub, ruta A | Plan Free de la organización: PR y revisiones en repositorios privados, y la API de revisiones | USD 0. Con **Team** (≈ USD 4 por usuario y mes) se añaden rama protegida y CODEOWNERS (recomendado) |
| GitHub, ruta B | Environments con revisores en un repositorio privado | Enterprise ≈ USD 21 por usuario y mes, con la cuenta de máquina como un usuario más. Hay minutos de Actions incluidos |
| Cuenta de máquina | Permitida por las condiciones de GitHub | Gratis en Free; ocupa un puesto en Team o Enterprise |
| **Servidor de operación** (P25 sigue pendiente) | **Una opción: VPS Linux pequeño, aparte del n8n de producción** (opción C de `conectores/n8n/propuesta-entorno-pruebas.md`). 1 vCPU, 1-2 GB de RAM, unos 25 GB de disco, Ubuntu LTS, Python 3 con biblioteca estándar y un usuario de sistema propio. Solo HTTPS saliente: consulta GitHub, sin puertos de entrada salvo administración. Reloj sincronizado por NTP y respaldo del registro. Se administra desde la consola del proveedor con 2FA o con un acceso que no esté en el equipo de los agentes | ≈ USD 5-12 al mes. **No se despliega** |

## 6. Decisiones de Henry y simulaciones mientras tanto
Decisiones propuestas, sin tomar:
1. **Ruta**: A, el PR desde el celular con verificador en el servidor (recomendada), o B, Environments con Enterprise. La firma SSH se queda como prototipo en cualquiera de los dos casos.
2. **Cuenta de máquina** para los agentes, revisión de H12 (quién hace push y a qué ramas) y retirada del equipo de desarrollo de todas las credenciales de Henry, según el inventario de §1.
3. **Plan de GitHub**: seguir en Free, donde lo exige solo el verificador, o pasar a Team para tener además rama protegida y CODEOWNERS.
4. **Servidor de operación**: aceptar el VPS aparte, su presupuesto y el método de administración. Esto cierra P25 y necesita U5. No se vuelve a preguntar lo ya decidido: separado del n8n de producción, ADR 0010.

Se puede probar ya en local, con datos sintéticos: respuestas simuladas de la API de GitHub (revisiones, archivos y commits) en `pruebas/datos-sinteticos/`, y pruebas de rechazo para revisor ajeno, autor que se aprueba, estados `COMMENTED`, `DISMISSED` y `CHANGES_REQUESTED`, `commit_id` distinto del head, archivos de más, cliente de la ruta distinto al del JSON, hash, vencimiento y nonce repetido. Esas pruebas demuestran la lógica, no la seguridad: en el mismo equipo sigue valiendo el límite 0 de ADR 0016.

## 7. Riesgos y límites
- GitHub pasa a ser la raíz de confianza. Si se compromete la cuenta de Henry, se puede aprobar cualquier cosa. Si GitHub no está disponible, no se aprueba nada, lo que falla del lado seguro.
- La garantía se rompe cuando Henry inicia sesión con su cuenta en el equipo de los agentes, hasta que cierre esa sesión y revoque el token.
- Si el servidor se compromete, se pierde todo. La aprobación no protege de quien administra el ejecutor.
- Aprobar desde el celular invita a aprobar sin leer, porque el diff es pequeño y la pantalla también. Hay que limitar el tamaño del paquete y usar una vigencia corta.
- Los artefactos de clientes quedan en el repositorio privado: sin secretos ni datos personales, siempre pasando por `redactar()` (AGENTS.md, regla 6; H12).
- Nada de esto activa publicaciones: el nivel 3 sigue bloqueado (ADR 0003), y activarlo exigiría su propio ADR y una evaluación independiente.
