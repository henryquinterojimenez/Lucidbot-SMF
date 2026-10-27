# Trabajar en TICDS BotOps desde otro equipo

**Fecha**: 2026-10-25, actualizada el 2026-10-27 · **Tarea**: T-20261025-21 · **Remoto real**: `https://github.com/TIC-Digital-Services/TICDS-BotOps.git`. Primer push hecho por Henry el 2026-10-27 con `main` en `84a3700` (comprobado con `git ls-remote`; detalle en `docs/propuestas/github-publicacion.md`). Visibilidad «Private» confirmada por Henry en la web el 2026-10-27. La guía aún no se ha probado en otro equipo.

El otro equipo solo recibe lo que ya esté en GitHub: los commits locales posteriores al último push no viajan hasta que Henry los sube.

## 1. Qué viaja por GitHub y qué no
| Viaja | No viaja (se configura a mano en cada equipo) |
|---|---|
| Código, pruebas, documentación, conocimiento, agentes, skills y `.claude/settings.json` del proyecto | El archivo de variables (`.env`), con secretos |
| Registro, traspasos y estado del supervisor | `clientes/*/privado/`, con datos reales de clientes (P24) |
| | `estudio-videos/` (Watch, yt-dlp y caché), que está fuera del repositorio |
| | Plugins y configuración de usuario de Claude Code (`~/.claude/`) |

## 2. Instalación
1. Instala Git para Windows (incluye Git Credential Manager), Python 3 y Claude Code.
2. Clona el repositorio. La primera vez se autentica en el navegador:
   ```powershell
   git clone https://github.com/TIC-Digital-Services/TICDS-BotOps.git
   cd TICDS-BotOps
   git log --oneline -1        # debe coincidir con el último commit subido desde el otro equipo
   ```
   Necesitas una cuenta con acceso al repositorio privado de la organización.
3. Identifica el equipo, para que los traspasos automáticos no se mezclen (ADR 0011):
   ```powershell
   setx BOTOPS_EQUIPO "nombre-del-equipo"
   ```
4. Crea el archivo de variables a partir de la plantilla y rellénalo **a mano**, sin copiarlo por chat ni por correo:
   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```
   Con los nombres exactos que esperan los conectores (`clientes/mi-futuro/variables-esperadas.json`). Compruébalo sin mostrar valores:
   ```powershell
   python herramientas/botops/cli.py credenciales mi-futuro
   ```
5. Comprueba la instalación:
   ```powershell
   python -m unittest discover -s pruebas
   python herramientas/validar_config.py
   python herramientas/botops/cli.py traspaso inicio
   ```
6. Abre `claude` en la carpeta. El hook de inicio muestra el último traspaso y avisa si viene de otro equipo.

## 3. Reglas al cambiar de equipo
- Antes de trabajar: `git pull`. Al terminar: commit local, y el push lo hace la persona (H12). Para saber si un equipo está al día, compara `git rev-parse HEAD` con `git ls-remote origin main` y revisa `git status`; el traspaso guardado no implica sincronización.
- No trabajes en los dos equipos a la vez sobre el mismo archivo. Haz el traspaso con `/traspaso`.
- Los datos privados de clientes no se copian por GitHub. Su transferencia segura está pendiente de P24.
- Watch: si se necesita en el otro equipo, se reinstala según `conocimiento/herramientas-externas/claude-video/instalacion-2026-10-24.md`.
