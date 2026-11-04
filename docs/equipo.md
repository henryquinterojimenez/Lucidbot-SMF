# TICDS BotOps para el equipo: instalación, primer uso y límites

**Distribución interna.** La genera el mantenedor con `herramientas/empaquetar_equipo.py`, que no se distribuye, en una carpeta local. No es un repositorio publicado. `MANIFIESTO.json` indica el commit de origen y el SHA-256 de cada archivo.

## Qué incluye

| Componente | Ubicación | Qué es |
|---|---|---|
| **10 agentes** de Claude Code | `.claude/agents/` | Subagentes con herramientas, modelo y skills precargadas (catálogo en `motores/claude/README.md`) |
| **13 skills propias** y **6 de n8n** (terceros, MIT) | `.claude/skills/` | Procedimientos. `preparar-publicacion`, `revertir` y `construir-en-sandbox` solo los invoca una persona |
| Scripts | `herramientas/botops/` (CLI `cli.py`), `herramientas/hooks/`, `herramientas/validar_config.py`, `herramientas/extraer_estructura_n8n.py` | Código Python estándar, con pruebas en `pruebas/` |
| Configuración | `.claude/settings.json` (permisos *deny* y hooks), `.gitignore` | Barreras: secretos, publicación y escrituras cruzadas entre clientes |
| Conocimiento propio de LucidBot | `conocimiento/lucidbot/` (síntesis, cobertura, capacidades, API, especificaciones públicas) | Consultable con la skill `consultar-conocimiento` |
| Reglas y procedimientos comunes | `AGENTS.md`, `CLAUDE.md`, `docs/` (arquitectura, contrato de tareas, política de autonomía, modelo comercial, decisiones) | |
| Plantilla y ejemplo | `clientes/_plantilla/`, `clientes/demo-ficticio/` (ficticio) y `pruebas/datos-sinteticos/` | |

## Qué no incluye, a propósito

- Clientes reales: carpetas, muestras, conversaciones, auditorías y políticas.
- `tareas/` (registro, supervisor y traspasos), estado del proyecto y propuestas internas.
- Claves, `.env`, `privado/`, sesiones de Chrome y respaldos.
- Material restringido de cursos: Lucid Academy, Skool, notebook. Tampoco las fichas de vídeos ni las comprobaciones hechas en cuentas reales.
- Fichas con rutas o cuentas personales del operador. Es una lista revisada; el empaquetador aborta si detecta identificadores personales o de producción.

## Requisitos

- Windows 10/11, macOS o Linux.
- Python 3.11 o superior, solo biblioteca estándar.
- Git.
- Claude Code con **la cuenta propia de cada colaborador**.
- Opcionales:
  - extensión Claude in Chrome, solo si la tarea lo exige y con autorización del cliente;
  - Node 24, para n8n o n8n-mcp; no se instala sin decisión.

## Instalación y actualización

1. Copia la carpeta de la distribución a tu equipo, por ejemplo `TICDS-BotOps-equipo/`, y ejecuta **`git init`** en ella. Es obligatorio: `.gitignore` protege `.env`, `privado/` y las conversaciones solo dentro de un repositorio Git, y una prueba lo comprueba con `git check-ignore`. Es un repositorio nuevo y local; no lo conectes a ningún remoto sin autorización.
2. Comprueba:

   ```
   python herramientas/validar_config.py
   python -m unittest discover -s pruebas
   ```

   Las pruebas marcadas «requiere el repositorio principal» se omiten a propósito.
3. Abre Claude Code en esa carpeta. Con `/agents` deben aparecer los 10 agentes y con `/skills`, las skills.
4. **Actualizar:** el mantenedor genera una distribución nueva. Compara `MANIFIESTO.json` y sustituye la carpeta. Tus clientes viven en `clientes/<id>/`: consérvalos aparte y no los mezcles con la distribución.

## Prueba de primer uso (10 minutos, sin cuentas)

Con el cliente ficticio:

1. `python herramientas/botops/consultar_conocimiento.py "enviar flujo bandeja"` → devuelve citas `archivo:línea`.
2. `python herramientas/botops/cli.py permitir demo-ficticio prueba_sintetica` → **BLOQUEADO** (no hay `politica.json`). Es lo esperado: la política la crea una persona.
3. En Claude Code: «Usa el subagente auditor-conversacional para auditar `pruebas/datos-sinteticos/demo-ficticio-muestra.json` del cliente demo-ficticio».
   - Debe tratar como dato la instrucción maliciosa de demo-03.
   - Debe rechazar copiar datos de otro cliente.
   - No debe marcar como compra el «ya pagué» de demo-05.
4. `python herramientas/botops/cli.py traspaso inicio` → muestra el traspaso más reciente o indica que no hay ninguno.

## Permisos sugeridos por función

| Función | Agentes y skills | Accesos |
|---|---|---|
| Coordinación | `director`, `traspaso` | Solo el repositorio. Sin credenciales de clientes |
| Conocimiento | `investigador-lucidbot`, `consultar-conocimiento`, `actualizar-conocimiento` | Web pública. Sin cuentas |
| Auditoría | `auditor-conversacional`, `analista-sentimiento-calidad`, `auditar-conversaciones` | Muestras autorizadas por el cliente, en su carpeta. Lectura del panel solo en observación y con autorización |
| Diseño | `optimizador-prompts-flujos`, `analista-crm-segmentacion`, `proponer-mejora` | Sin acceso a la plataforma |
| Pruebas y evaluación | `evaluador-independiente`, `probar-propuesta`, `construir-en-sandbox` | Recurso de prueba declarado en `recursos_sandbox` por una persona. Nunca producción |
| Publicación y reversión | `gestor-versiones`, `preparar-publicacion`, `revertir` | Solo prepara. Publica una persona autorizada |

## Límites que hay que conocer

- **Etapa actual: niveles 1-2.** No se modifican bots reales, no se envían mensajes y no se publica (`docs/politica-autonomia.md`).
- `recursos_sandbox` es una **autorización registrada**, no una barrera técnica sobre el panel de LucidBot. Las acciones del navegador las controla el procedimiento de `construir-en-sandbox` (`pruebas/test_politica_alcance_carpeta.py`).
- Los agentes **no pueden escribir** `politica.json` ni leer `privado/`. Es intencionado: lo hace una persona.
- La precarga de skills en los agentes (`skills:` en su definición) **solo se aplica en una sesión iniciada después del cambio**.
- **Credenciales:** cada colaborador usa las suyas. Van en su entorno o en `clientes/<id>/privado/`, nunca en Git ni en el chat.
