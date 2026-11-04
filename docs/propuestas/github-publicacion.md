# Publicación en GitHub privado: revisión previa y pasos humanos (H12)

**Fecha**: 2026-10-25 · **Tarea**: T-20261025-21 (ronda R-20261025-04) · **Destino previsto**: `TIC-Digital-Services/TICDS-BotOps`, **privado**
**Estado** (2026-10-27): **primer push hecho por Henry** desde su terminal. Comprobado con lecturas el 2026-10-27:
- `git remote -v`: `origin` = `https://github.com/TIC-Digital-Services/TICDS-BotOps.git` (fetch y push);
- `git ls-remote origin`: `refs/heads/main` y `HEAD` = `84a3700888c5044e58e3420f1d851b9fb1f535f6`, igual que `git rev-parse HEAD` en ese momento, y `main` sigue a `origin/main`. Lo publicado es exactamente el historial revisado en §1 y §1.1 (los `git stash` no se publicaron);
- **visibilidad**: sin credenciales, `https://github.com/TIC-Digital-Services/TICDS-BotOps` y la API de GitHub responden 404 y el endpoint de Git responde 401, así que **no es público**. Eso no distingue «Private» de «Internal»; **Henry confirmó el 2026-10-27 que la web muestra «Private»** (el agente no usó `gh`).

Los commits hechos después de `84a3700` no están en GitHub hasta que Henry haga el siguiente push; antes de cada push se repite la revisión incremental de §1.1 sobre los commits nuevos.

## 1. Revisión de secretos (contenido actual e historial completo)
Script de un solo uso en el directorio temporal de la sesión, fuera del repositorio. Solo imprimió rutas, commits, tipos y recuentos. Revisó **378 blobs**: todas las versiones de todos los archivos, en todas las ramas.

| Comprobación | Resultado |
|---|---|
| Rutas con nombre sensible versionadas alguna vez: archivo de variables, carpetas `privado`, `secretos`, `conversaciones`, `exportaciones` o `respaldos`, `credenciales*.json`, claves `.pem`/`.key` | **Ninguna**, ni en el árbol actual ni en el historial |
| **Valores reales** de las 10 variables secretas del archivo local, leídos en memoria con el proveedor autorizado y buscados en cada blob | **Ningún secreto** en el historial: ni la clave SMTP, ni el token de LucidBot, ni las claves de n8n |
| Valores **no secretos** de la configuración de correo que sí aparecen | nombre visible «TIC Digital Services» y servidor SMTP (documentos y código); **las dos direcciones de correo de Henry** (remitente y destinatario) en `tareas/supervisor/estado.json` |
| Patrones de credenciales (cabecera o asignación) | valores ficticios de pruebas (`pruebas/`) y ejemplos de terceros (`.claude/skills/n8n-*`, documentos de n8n-mcp) |
| Límites del método | Solo se revisaron blobs (contenido), no los mensajes de commit ni los metadatos de autor. La búsqueda por valor exacto no detecta un secreto codificado (base64 o URL) ni partido |
| Cadenas largas de alta entropía | 7 casos, todos benignos: hashes de integridad de npm (`sha512-…`) de n8n-mcp, un nombre de clase de JavaScript y el ID público del canal de YouTube |

`.gitignore` excluye el archivo de variables y sus variantes (menos `.env.example`), `clientes/*/privado/`, conversaciones, exportaciones y respaldos, la caché de videos y multimedia, la configuración local de motores y las marcas de envío del supervisor.

### 1.1 Revisión incremental (2026-10-26)
Mismo método, sobre los 200 blobs de los commits posteriores a la revisión anterior (`525cb5e..main`; los `git stash` no se publican con `main`). Sin rutas sensibles. **Ningún valor secreto** (clave SMTP, token de LucidBot, claves de n8n). Aparecen solo valores no secretos ya aceptados en H12: nombre visible y servidor SMTP (documentos) y las direcciones de correo de Henry (`tareas/supervisor/estado.json`, también como usuario SMTP). Las coincidencias de patrones son falsos positivos comprobados: la palabra «token» en un texto, nombres de archivo, identificadores de artículos de ayuda y el ID público del canal de YouTube. Debe repetirse para los commits que se hagan después de esta revisión y antes del push.

### 1.2 Revisión incremental de `84a3700..331e622` (2026-10-27)
Mismo método, 6 blobs del commit `331e622`, antes del segundo push de Henry. Sin rutas sensibles ni valores secretos; solo el nombre visible y el servidor SMTP ya aceptados en H12. Las coincidencias de patrones eran nombres de archivo y una línea de texto de `docs/estado.md`. Los commits posteriores necesitan su propia revisión antes del siguiente push.

### 1.3 Revisión incremental de `de8faab..2539be9` y posteriores (2026-11-04)

- **Alcance:** 46 commits y 260 blobs nuevos. Solo se imprimieron rutas, tipos y recuentos.
- **Sin rutas sensibles.**
- **Coincidencias de patrones, todas comprobadas sin mostrar valores:**
  - correos: dominio corporativo de TICDS y una dirección personal de Henry en `tareas/supervisor/estado.json`, ya aceptadas en H12;
  - «teléfonos»: cadenas sintéticas de pruebas y del supervisor;
  - una cadena con forma de clave de OpenAI: es el vector ficticio de una prueba de redacción, presente desde `e21eefe`;
  - alta entropía: rutas, slugs y hashes.
- **No se hizo la comparación con los valores reales de las variables secretas.** Exige cargar en memoria la Key expuesta, y Henry ordenó no volver a usarla.
  - Henry la ejecuta en local con el mismo método del §1, sobre `de8faab..HEAD`, antes del push.
  - Comprueba en especial que el valor de la Key de Ajustes no esté en ningún blob (incidente §3 y §7).
- Los commits posteriores a esta revisión necesitan la suya.

## 2. Qué se versiona (decisión propuesta)
| Contenido | Propuesta | Motivo |
|---|---|---|
| Código, pruebas, `docs/`, `conocimiento/`, `.claude/` (agentes, skills, `settings.json` del proyecto) | Versionar | Es el sistema reutilizable |
| `tareas/registro.md`, `tareas/traspasos/` y `tareas/supervisor/` (estado y resúmenes de ronda) | Versionar | El traspaso entre equipos (ADR 0011) depende de ellos. Ya pasan por `redactar()` y no contienen secretos |
| `clientes/mi-futuro/` sin `privado/` (perfil, propuestas, auditoría **sintética**, catálogo de variables sin valores) | Versionar en el repositorio privado | No hay conversaciones reales. Sí hay información comercial de un cliente (nombre de la cuenta), así que el repositorio **nunca** debe hacerse público |
| Identificadores del cliente en el historial: `name` y `page_id` de la cuenta de LucidBot (commit 4e63759, `tareas/registro.md`; ya retirados del archivo actual el 2026-10-25) y host y ruta de la instancia n8n de producción del cliente (propuesta de credenciales, `variables-esperadas.json`, registro y mensaje del commit d532f26) | **Decide Henry antes del primer push** | No son secretos, pero identifican al cliente y su endpoint de producción. Quitarlos del historial exige reescribirlo antes de publicar; si se publica así, el repositorio no debe abrirse nunca a terceros |
| Correo de Henry como autor de los 13 commits (metadatos, no blobs) | Decide Henry | Un cambio en `estado.json` no lo quita del historial. Si su cuenta de GitHub bloquea pushes que exponen su correo, el push falla con GH007: o se permite, o se reescribe el autor con la dirección `noreply` de GitHub antes del primer push |
| Direcciones de correo de Henry en `tareas/supervisor/estado.json` | **Decide Henry** | Son datos personales propios, en un repositorio privado. Para quitarlas del historial habría que reescribirlo, una operación destructiva que **no** se propone sin decisión expresa |
| `clientes/*/privado/`, el archivo de variables y `estudio-videos/` (fuera del repositorio) | No se versionan | Datos reales y secretos (ADR 0009, 0012). Su copia va por P24 (cifrado), no por GitHub |

## 3. Pasos humanos, una sola vez (manteniendo las protecciones)
Las protecciones siguen vigentes: los `deny` de `git push` y `git remote add` en `.claude/settings.json` y la regla del hook. Los pasos los hace **Henry en su propia terminal de PowerShell**, no desde una sesión de Claude Code.

1. **Crear el repositorio** en https://github.com/organizations/TIC-Digital-Services/repositories/new:
   - nombre `TICDS-BotOps`;
   - visibilidad **Private**;
   - **sin** README, `.gitignore` ni licencia, para no crear un historial que choque con el local.
2. **Comprobación previa**, en la carpeta del repositorio:
   ```powershell
   git status --short          # debe salir vacío
   git log --oneline -1        # anota el commit
   ```
3. **Remoto y primer push.** La primera vez, Git Credential Manager (ya configurado: `credential.helper=manager`) abre el navegador para autenticarte en GitHub. No hace falta token ni contraseña en la terminal ni en el chat:
   ```powershell
   git remote add origin https://github.com/TIC-Digital-Services/TICDS-BotOps.git
   git push -u origin main
   ```
4. **Verificación**:
   ```powershell
   git ls-remote origin main   # debe coincidir con:
   git rev-parse HEAD
   ```
   Comprueba en la web que el repositorio dice **Private**.
5. Avísame. Compruebo de nuevo el remoto y el commit publicado con lecturas (`git remote -v`, `git ls-remote`) y solo entonces lo registro como publicado.

**Decisión de Henry (H12, 2026-10-25)**: se conserva el historial actual, con los identificadores del cliente y los correos aceptados, y se publica **solo** en el repositorio privado. No se hace público ni se comparte con clientes, y el historial no se reescribe.

**GitHub CLI**
- Instalada el 2026-10-25 a petición de Henry: `gh` 2.103.2, mediante winget (paquete `GitHub.cli`, MSI oficial, hash verificado), en `C:\Program Files\GitHub CLI\`. **Sin autenticar.**
- Es opcional:
  - `gh auth login` (con el navegador) es una alternativa a Git Credential Manager;
  - después de publicar, `gh repo view TIC-Digital-Services/TICDS-BotOps --json visibility` confirma que el repositorio es privado.
- **Límites de la protección.** Henry añadió `Bash(gh *)` a `permissions.deny`. Eso impide que un agente ejecute `gh` desde la herramienta Bash de Claude Code, pero **no es un aislamiento absoluto**:
  - no cubre `gh` lanzado desde la herramienta PowerShell ni a través de otro programa o script;
  - si `gh` queda autenticado, su credencial está en el equipo, y cualquier proceso del mismo usuario podría usarla.
  - Por eso los pasos de publicación los hace Henry, y el agente solo comprueba con lecturas.

**Pushes siguientes**: los hace Henry de la misma forma. Una autorización acotada para que lo haga el agente exigiría cambiar los `deny`, porque prevalecen sobre cualquier `allow`. Eso se decidiría aparte (H12).

## 4. Lo que no se hace
El agente no crea repositorios, no añade remotos, no hace push, no cambia la visibilidad y no retira protecciones. Que exista el remoto no significa que el trabajo local esté sincronizado: se comprueba cada vez comparando `git rev-parse HEAD` con `git ls-remote origin main` y revisando `git status`.

## 5. Qué bloquea la publicación desde un agente y cómo se publica (2026-10-29, T-20261029-22)
El 2026-10-29, Henry autorizó en el chat publicar `5f5800d`. El intento del agente se bloqueó con el mensaje «publicar en servicios externos (git push) no está autorizado en esta etapa». La autorización escrita en el chat no basta, porque el bloqueo tiene dos capas de configuración, independientes entre sí, y ninguna de las dos la cambia el agente:

| Capa | Dónde | Qué hace |
|---|---|---|
| Permisos de Claude Code | `.claude/settings.json`, `permissions.deny`: `Bash(git push *)`, `Bash(git push)` y `Bash(gh *)` | Claude Code rechaza la herramienta antes de ejecutarla. Un `deny` prevalece sobre cualquier `allow`, también sobre la aprobación que da la persona en el diálogo |
| Hook de protección | `herramientas/hooks/proteger.py`: patrón `_GIT_PUSH` (línea 63, también con `git -C` o `-c` delante) y su mensaje de rechazo (línea 295). Lo llama `PreToolUse` sobre Bash y PowerShell | Bloquea cualquier comando de shell que contenga un `git push` fuera de comillas (antes quita el texto citado con `_sin_texto_citado`), incluido el cuerpo de un heredoc o de un programa en línea. Ese fue el origen de los dos falsos positivos de esta sesión |

Además, la regla de procedimiento (§3, §4 y H12) reserva la publicación a Henry.

**Procedimiento autorizado (vigente):**
1. El agente hace el commit en local, con una lista explícita de archivos, y pide la revisión independiente **solo de los commits nuevos** desde el último hash revisado.
2. El agente entrega un único hash aprobado y el comando exacto. Henry lo ejecuta **en su propia terminal**, fuera de una sesión de Claude Code: `git push origin <hash>:refs/heads/main`, sin `--force`.
3. Henry, o el agente, comprueba el remoto con `git ls-remote origin refs/heads/main`. Solo con esa salida se registra como publicado. El reflog local no basta.

**Cambiarlo (no propuesto).** Para que un agente publicara habría que cambiar las dos capas: quitar los `deny` de `settings.json` y la regla del hook. Además haría falta una decisión registrada (revisar H12) y una prueba de que el cambio no abre otras publicaciones. Solo puede hacerlo Henry, y no se recomienda mientras P14 siga abierto.

**Pendiente de publicación (2026-10-29)**: `696c26c267af344024399718e9a2a89e07b1a0a1`, aprobado en la revisión incremental. Incluye `5f5800d` y avanza sobre `72b10af`, que es lo que hoy está en el remoto (comprobado con `git ls-remote`). No se registra como publicado hasta verlo en el remoto.
