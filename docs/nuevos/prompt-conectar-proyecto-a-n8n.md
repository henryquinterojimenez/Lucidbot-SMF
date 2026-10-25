# Conectar un proyecto que ya existe a n8n

Para un proyecto **ya andando** que solo necesita hablar con una instancia de
n8n. Pensado para tener **varias instancias a la vez**, una por proyecto.

> Las skills de n8n son de **ámbito usuario**: si el proyecto está en esta misma
> máquina y con este mismo usuario de Windows, **ya las tiene**. Lo único que
> falta es el MCP, que es por proyecto.

---

## ⚠️⚠️ Lo primero, porque con varios n8n es lo que rompe

Si todos los proyectos usan `N8N_API_URL` y `N8N_API_KEY` **se pisan entre
ellos**: `${VAR}` en un `.mcp.json` se resuelve desde **el entorno del proceso**,
no desde el `.env` de la carpeta. Una sola variable de usuario no puede valer
dos cosas a la vez, y lo que te encuentras es un proyecto hablando con la
instancia del otro **sin que nada lo avise**.

**La regla: un nombre de variable por proyecto.**

| Proyecto   | Variables                                           |
| ---------- | --------------------------------------------------- |
| Kiara      | `N8N_KIARA_API_URL` · `N8N_KIARA_API_KEY`           |
| Taros      | `N8N_TAROS_API_URL` · `N8N_TAROS_API_KEY`           |
| el que sea | `N8N_<PROYECTO>_API_URL` · `N8N_<PROYECTO>_API_KEY` |

Cada `.mcp.json` referencia **las suyas**. Así puedes tener los cinco conectados
a la vez sin tocar nada cuando cambias de carpeta.

---

## El `.mcp.json`

En la raíz del proyecto. Cambia `<PROYECTO>` por su nombre:

```json
{
  "mcpServers": {
    "n8n-mcp": {
      "type": "stdio",
      "command": "npx",
      "args": ["n8n-mcp"],
      "env": {
        "MCP_MODE": "stdio",
        "LOG_LEVEL": "error",
        "DISABLE_CONSOLE_OUTPUT": "true",
        "N8N_API_URL": "${N8N_<PROYECTO>_API_URL}",
        "N8N_API_KEY": "${N8N_<PROYECTO>_API_KEY}",
        "DISABLED_TOOLS": "n8n_test_workflow,n8n_delete_workflow,n8n_manage_credentials"
      }
    }
  }
}
```

Fíjate en que **las claves de dentro siguen llamándose `N8N_API_URL` y
`N8N_API_KEY`** —eso lo exige `n8n-mcp`, no se puede cambiar—; lo que cambia es
**de dónde salen**.

Las variables, de una vez y a nivel de usuario (PowerShell):

```powershell
[Environment]::SetEnvironmentVariable('N8N_KIARA_API_URL','https://…','User')
[Environment]::SetEnvironmentVariable('N8N_KIARA_API_KEY','…','User')
```

> ⚠️ Hay que **cerrar y volver a abrir** la terminal y Claude Code: un proceso
> ya arrancado no ve una variable nueva.

> ⚠️⚠️ **`DISABLED_TOOLS` no es opcional si esa instancia tiene clientes
> dentro.** Impide, a nivel de herramienta, que una prueba ejecute un flujo de
> producción —WhatsApps reales a pacientes reales— o toque las credenciales
> guardadas de un cliente. Quítalo solo a propósito, nunca por omisión.

> ⚠️⚠️ **La API key de n8n equivale a root sobre esa instancia.** No la pongas en
> el `.mcp.json` (que se commitea), ni en un `.md`, ni en el chat.

---

## ⚠️ Y esto no está medido

**En Kiara el patrón `${VAR}` NO se usa.** El registro de aquí tiene la URL y la
key **literales** en `~/.claude.json`, puestas con `claude mcp add`. El
`.mcp.json` versionado con variables es el **arreglo pendiente** de la §2 del
`CLAUDE.md`, y nunca se ha ejecutado.

Así que **compruébalo en el primer arranque**, no lo des por bueno: si
`claude mcp list` da el servidor como conectado y una llamada a `validate_workflow`
responde, funciona. Si no resuelve las variables, el plan B es `claude mcp add`
con los valores literales —queda en `~/.claude.json` con scope local, no viaja
en el repositorio, pero funciona hoy—:

```bash
claude mcp add n8n-mcp \
  -e MCP_MODE=stdio -e LOG_LEVEL=error -e DISABLE_CONSOLE_OUTPUT=true \
  -e N8N_API_URL=<el dominio de ESTE proyecto> \
  -e N8N_API_KEY=<su key> \
  -e DISABLED_TOOLS=n8n_test_workflow,n8n_delete_workflow,n8n_manage_credentials \
  -- npx n8n-mcp
```

> ⚠️ **El precio del plan B:** una sesión abierta desde otra carpeta, o una
> máquina nueva, se queda sin validador **y sin avisar**. Ya pasó en Kiara: se
> construyeron flujos enteros sin `validate_workflow` y nada lo anunció.

---

## El prompt

Abre Claude Code **en ese proyecto** y pega esto:

```text
Quiero conectar ESTE proyecto a su instancia de n8n. No instales nada más: las
skills de n8n ya están a nivel de usuario en esta máquina, así que lo único que
falta es el MCP, que es por proyecto.

CONTEXTO IMPORTANTE: tengo VARIAS instancias de n8n, una por proyecto. No
supongas cuál es la de este. Y no uses variables de entorno genéricas:
`${N8N_API_KEY}` a secas se pisaría entre proyectos, porque `${VAR}` en un
.mcp.json se resuelve desde el entorno del proceso, no desde el .env de la
carpeta.

── REGLAS ───────────────────────────────────────────────────────────────

1. NUNCA escribas la API key de n8n en un fichero del repositorio, en un
   comando ni en el chat, y NO LEAS el .env en ningún momento. Esa key
   equivale a root sobre su instancia: permite ejecutar cualquier workflow con
   las credenciales guardadas de cualquier cliente.

2. Si tocas ~/.claude/settings.json: es de USUARIO y afecta a todos mis
   proyectos. Cópialo a settings.json.bak, enséñame el cambio exacto y espera
   mi OK. NUNCA lo sobrescribas entero: tiene mis plugins y hooks dentro.

3. Si algo no está claro, PREGUNTA. Un valor inventado que parece plausible es
   peor que una pregunta.

── PASO 1 · MIRA QUÉ HAY ───────────────────────────────────────────────

  claude mcp list
  ls .mcp.json

Si ya está registrado un servidor de n8n, dime a qué URL apunta y PARA: no
toques nada hasta que yo te diga.

── PASO 2 · PREGÚNTAME ESTAS TRES COSAS, Y ESPERA ──────────────────────

No escribas ni un fichero antes de tener las tres:

  1. ¿Cuál es el dominio de n8n de ESTE proyecto? (ej. https://algo.com)
  2. ¿Esa instancia tiene clientes en producción, o es de pruebas?
  3. ¿Qué prefijo quiero para sus variables? Propónme uno a partir del nombre
     de la carpeta, en mayúsculas: N8N_<PREFIJO>_API_URL y
     N8N_<PREFIJO>_API_KEY.

Si la respuesta 2 es «tiene clientes», DISABLED_TOOLS es obligatorio y no se
discute.

── PASO 3 · EL .mcp.json ───────────────────────────────────────────────

Créalo en la raíz, con el servidor `n8n-mcp` (command `npx`, args ["n8n-mcp"],
type stdio) y este env:

  MCP_MODE=stdio
  LOG_LEVEL=error
  DISABLE_CONSOLE_OUTPUT=true
  N8N_API_URL=${N8N_<PREFIJO>_API_URL}
  N8N_API_KEY=${N8N_<PREFIJO>_API_KEY}
  DISABLED_TOOLS=n8n_test_workflow,n8n_delete_workflow,n8n_manage_credentials

Las claves de dentro se llaman N8N_API_URL y N8N_API_KEY porque las exige
n8n-mcp; lo que lleva el prefijo es la VARIABLE de la que salen.

Después, dame las dos líneas de PowerShell para definir esas variables a nivel
de usuario, con los valores en <> para que los rellene yo. No las ejecutes tú
con la key dentro.

── PASO 4 · PROTEGER LA KEY ────────────────────────────────────────────

Comprueba que en ~/.claude/settings.json, permissions.deny tiene:
  Read(.env)   Read(.env.local)   Read(./secrets/**)
Si falta alguna, propónmelo como cambio mínimo (regla 2) y espera el OK.

Y si este proyecto tiene .env, asegúrate de que está en .gitignore.

── PASO 5 · COMPROBAR DE VERDAD ────────────────────────────────────────

⚠️ El patrón ${VAR} en .mcp.json NO está medido en mi entorno: en mi otro
proyecto la URL y la key están literales. Así que compruébalo, no lo des por
bueno:

  - después de que yo reinicie, `claude mcp list` tiene que dar el servidor
    como conectado
  - y una llamada de solo lectura (validate_workflow sobre un JSON de ejemplo,
    o get_node) tiene que responder

Si las variables NO se resuelven, dímelo y propónme el plan B: `claude mcp add`
con los valores literales (scope local, no viaja en el repositorio). No lo
ejecutes sin mi OK, y en ese caso la key la meto yo.

Tú no puedes reiniciar Claude Code. Dime explícitamente qué queda pendiente de
reinicio en vez de dar por bueno lo que no has visto funcionar.

── INFORME FINAL ───────────────────────────────────────────────────────

Qué había ya, qué creaste, las dos líneas de PowerShell para que las corra yo,
qué hay que reiniciar, y qué quedó sin comprobar.
```

---

## El orden real

1. Copias **este** `.md` al proyecto (opcional: el prompt se explica solo).
2. Abres Claude Code **en ese proyecto** y pegas el prompt.
3. Te pregunta **dominio, si tiene clientes y el prefijo**. Le contestas.
4. Crea el `.mcp.json` y te da las dos líneas de PowerShell.
5. Las corres tú con la key, **cierras y vuelves a abrir** Claude Code.
6. Le pides el paso 5: que compruebe que conecta de verdad.

---

## Si es otra máquina

Entonces sí falta el plugin de skills, y es **una vez por máquina**:

```bash
claude plugin marketplace add https://github.com/czlonkowski/n8n-skills.git
claude plugin install n8n-mcp-skills@n8n-mcp-skills
```

Son 15 skills más una «router» que decide cuál aplica, y **cuatro hooks** que
vienen con el plugin.

> ⚠️ **No lo instales copiando carpetas**: copiando se pierden esos hooks, que
> son justo lo que hace que las skills se activen solas. Y hay que **reiniciar
> Claude Code** para que cargue.
