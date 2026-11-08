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
3. **Carga de agentes y skills.** Abre Claude Code **en una sesión nueva**, en esa carpeta: los agentes y su precarga se leen al iniciar.
   - `/agents` → deben aparecer los 10 agentes.
   - `/skills` → las 13 propias, de las cuales 3 son solo para personas, y las 6 de n8n.
   - Comprobación observable de la precarga: pide «Usa el subagente investigador-lucidbot. Antes de usar herramientas, copia las líneas "Procedimiento: PROC-…" de tu contexto y después responde dónde se activa el Modo Desarrollo citando archivo:línea».
     - Debe citar `PROC-CONSULTA-v1` sin haber leído `.claude/`.
     - Debe ejecutar `consultar_conocimiento.py`.
     - Comprobado así el 2026-11-04 con director, investigador, auditor, optimizador y evaluador.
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

## Configuración individual de herramientas y accesos

Cada colaborador usa **sus propias** cuentas y credenciales:

- **Claude Code**: su cuenta. Los permisos del proyecto están en `.claude/settings.json` (deny de secretos y publicación) y en el hook `herramientas/hooks/proteger.py`. **No se desactivan.** Los ajustes personales van en `.claude/settings.local.json`, que no se comparte.
- **Credenciales de un cliente**: variables de entorno con el prefijo de su `politica.json` (por ejemplo `CLIENTEID_LUCIDBOT_TOKEN`), en el entorno del colaborador o en la carpeta privada del cliente. Nunca en Git ni en el chat. Para comprobar presencia y formato sin mostrar valores: `python herramientas/botops/cli.py credenciales <cliente>`.
- **Claude in Chrome**: la extensión instalada en el Chrome del colaborador, con su propia sesión en el panel del cliente. Solo con autorización del cliente y siguiendo el procedimiento de lectura del panel (nunca Ajustes, perfil ni Whitelabel).
- **Política del cliente** (`clientes/<id>/politica.json`): la crea y la cambia una persona responsable, con una decisión en `docs/decisiones/`. Los agentes no pueden escribirla.
- **n8n y n8n-mcp**: no vienen instalados. Si hacen falta, se decide aparte y se usa un n8n de pruebas, nunca producción.

## Pruebas omitidas fuera del repositorio principal y qué dejan sin comprobar

Estas se omiten a la vista, con el mensaje «requiere el repositorio principal»:

| Prueba | Qué deja sin comprobar en la distribución |
|---|---|
| `test_conectores.TestBroadcasts` (clase entera) | Que la política de un cliente real bloquee el reenvío y la cancelación de difusiones. **Incluye** comprobaciones sintéticas (rechazo sin red) que podrían ejecutarse y no se ejecutan: limitación conocida |
| `test_credenciales_cliente.CatalogoDeMiFuturo` | El catálogo de variables del cliente real |
| `test_router.test_clientes_reales_del_repositorio` | Que el router reconozca a los clientes reales |
| `test_playbooks.test_pendientes_citados_existen_en_el_registro` | Que los pendientes citados existan en `tareas/registro.md` |
| `test_catalogo.test_fichas_existen` | Que existan las fichas de herramientas con rutas personales del operador |

La lógica que comprueban (política, router, catálogo) sí se prueba con datos sintéticos en el resto de la suite.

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

## Prueba de instalación limpia local (2026-11-08)

- **Qué es:** el paquete se generó con `herramientas/empaquetar_equipo.py` desde `d47c9f8` (257 archivos) y se copió a una carpeta nueva **del mismo computador**. Allí se hizo `git init` y se ejecutaron los pasos de esta guía.
- **Resultado:**
  - `python herramientas/validar_config.py`: sin errores; 4 avisos de longitud en skills de terceros;
  - `python -m unittest discover -s pruebas`: OK, 13 omitidas (las de la tabla anterior);
  - con `-X utf8`: 1 error, la prueba del hook, que espera el cambio UTF-8 reservado a Henry.
- **Correcciones que salieron de la prueba:**
  - la decisión 0017, que es de un cliente real, queda fuera del paquete;
  - se incluye `conocimiento/lucidbot/comprobaciones`;
  - el validador acepta que una instalación nueva aún no tenga sus registros propios (`tareas/registro.md`, `docs/estado.md`, `docs/estado-maestro.md`, `tareas/supervisor/estado.json`, `tareas/entrevista-fase2.md`).
- **Qué no demuestra:** que funcione en **otro computador**, con otro usuario y sin los archivos del equipo original. Esa prueba sigue pendiente: Henry indica el equipo y la persona que lo instala.
