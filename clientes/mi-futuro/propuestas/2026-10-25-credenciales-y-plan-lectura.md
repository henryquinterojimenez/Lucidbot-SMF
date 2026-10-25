# Credenciales de Mi Futuro y plan mínimo de comprobación de solo lectura

**Fecha**: 2026-10-25 · **Tarea**: T-20261025-16 (ronda R-20261025-02) · **Cliente**: mi-futuro
**Estado**: propuesta. **No se conectó a nada.** Henry no ha autorizado conexiones reales, lectura de conversaciones, ejecución de workflows, instalaciones ni cambios en producción. Tener las credenciales no resuelve U20.

## 1. Cuatro cosas distintas que no se mezclan

| | Qué es | Dónde corre | Credencial | Qué puede hacer | Qué lo lee hoy en BotOps |
|---|---|---|---|---|---|
| **API de LucidBot** | API de plataforma (`https://panel.lucidbot.co/api`) | Remoto (LucidBot) | `MIFUTURO_LUCIDBOT_TOKEN` (cabecera `X-ACCESS-TOKEN`) | Lo que permita el token; BotOps solo deja pasar GET (nivel 2) | `conector_lucidbot.py`, con `aislamiento.credencial()` |
| **API REST de n8n** | API pública de la instancia (cabecera `X-N8N-API-KEY`, según la ficha de n8n-mcp §5; la ruta concreta de la API no tiene fuente en el repositorio) | Remoto (`smfautomatic.com`) | `MIFUTURO_N8N_API_URL` + `MIFUTURO_N8N_API_KEY` | Según la clave: suele leer **y modificar** workflows y ejecuciones | Nada |
| **MCP HTTP de la instancia de n8n** | Servidor MCP oficial de n8n en la propia instancia | Remoto (`…/mcp-server/http`, ruta dada por Henry, sin fuente en el repositorio) | `MIFUTURO_N8N_MCP_SERVER_URL` + `MIFUTURO_N8N_MCP_ACCESS_TOKEN` | Según la ficha de n8n-mcp, permite **ejecutar** workflows (prueba directa, agentes). No es de solo lectura | Nada |
| **Paquete n8n-mcp** (tercero, evaluado el 2026-10-24) | Servidor MCP **local** por stdio, propuesto en modo A (solo documentación de nodos) | Local | **Ninguna** en modo A: el lanzador define vacías `N8N_API_URL`, `N8N_API_KEY` y `N8N_MCP_ACCESS_TOKEN` | Documentación de nodos; sin instancia | `lanzar_mcp_n8n.py` (solo con un proceso simulado) |

- Ninguna credencial sirve para otro servicio. No se copian, renombran ni comparten.
- El paquete n8n-mcp puede usar las credenciales de n8n (su «modo B»), pero eso **no** está aprobado. La propuesta pendiente (H13) es el modo A, sin credenciales.
- Conectar el MCP HTTP de la instancia y además dar al paquete n8n-mcp la clave de la API sería un acceso redundante a la misma instancia. **No se instala ninguno de los dos.**

## 1 bis. LucidBot: qué representa cada dato y qué necesita el conector
Fuentes: la especificación oficial guardada (`conocimiento/lucidbot/especificaciones/plataforma-openapi*.json`, Swagger 2.0) y los artículos R1-11 y R1-21 (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md`).

| Variable | Qué representa según la documentación | ¿La necesita el conector? |
|---|---|---|
| `MIFUTURO_LUCIDBOT_TOKEN` | Token de la cuenta, que va en la cabecera `X-ACCESS-TOKEN`. Es el único esquema de seguridad de la especificación (`securityDefinitions.APIKeyHeader`) | **Sí, es la única** |
| `MIFUTURO_LUCIDBOT_ACCOUNT_ID` | `account_id` aparece como campo del sistema de la cuenta (R1-11). En la API solo se usa como parámetro de la URL **con la Whitelabel Master API Key** (R1-21). La especificación no tiene ningún parámetro `account_id`, y `GET /accounts/me` devuelve `page_id`, no `account_id`. Que `acc=` del panel y `page_id` sean ese mismo número es probable, pero **no está documentado** | No, con un token de cuenta. Sirve para comprobar la identidad |
| `MIFUTURO_LUCIDBOT_USER_ID` | Henry la copió de **Ajustes** del panel, junto a Account ID y Key. Su significado ahí no está documentado. En la especificación, `user_id` es «The contact ID» (esquemas de pedidos), y R1-11 lo describe como «ID del usuario en LucidBot» entre los campos del contacto. **No consta que identifique al propietario** | No. La especificación no lo pide para autenticar |
| `MIFUTURO_LUCIDBOT_PANEL_URL` | URL del panel web, para una persona. **No es la URL de la API** | No. La API es `https://panel.lucidbot.co/api/` (`schemes: https`, `host: panel.lucidbot.co/api`, `basePath: /` de la especificación), la misma que usa `conector_lucidbot.py` |
| `MIFUTURO_LUCIDBOT_KEY` | **Procedencia** (Henry, 2026-10-25): campo «Key» al final de *Ajustes* (`/en/settings`), debajo de User ID y Account ID. No viene de *Integraciones* ni de una pantalla de Whitelabel. **Función no documentada**: podría ser la `{{api_key}}` de la cuenta (R1-11), sin confirmar. **Uso pendiente** hasta comprobarla. No se confunde con el token ni se envía a ningún servicio | No |

Para comprobar la función de la Key sin usarla, el siguiente paso es buscar en la ayuda oficial qué es el campo «Key» de Ajustes. No se prueba enviándola.

## 2. Variables: local frente a remoto
- **Del servidor local (paquete n8n-mcp por stdio)**: `MIFUTURO_MCP_MODE`, `MIFUTURO_LOG_LEVEL` y `MIFUTURO_DISABLE_CONSOLE_OUTPUT`.
  - Corresponden a `MCP_MODE`, `LOG_LEVEL` y `DISABLE_CONSOLE_OUTPUT` del paquete.
  - No deciden cómo se conecta al endpoint HTTP remoto.
  - **Sobran en el archivo de variables.** No son secretos, ninguna herramienta lee el prefijo `MIFUTURO_` sin un mapeo explícito, y el envoltorio stdio de n8n-mcp ya fija esos tres valores (ficha, §4.1). Si algún día se usa el paquete, irán fijados en el código del lanzador, no en el archivo.
- **Del endpoint remoto**: `MIFUTURO_N8N_MCP_SERVER_URL` y `MIFUTURO_N8N_MCP_ACCESS_TOKEN`. Hoy no las lee nada. Para usarlas haría falta un mapeo explícito y aprobado (por ejemplo, una entrada `http` en `.mcp.json` con una cabecera `Authorization`), que **no se hace ahora**.
- **De la API REST**: `MIFUTURO_N8N_API_URL` y `MIFUTURO_N8N_API_KEY`. Hoy no las lee nada.
- **Qué conviene cambiar** (lo decides tú; no se ha tocado tu archivo):
  - quitar las tres variables del servidor local;
  - comprobar en n8n si la clave de la API puede limitarse a lectura (permisos de la clave, si la edición los ofrece). Si no se puede, tratarla como de escritura;
  - el token MCP da capacidad de ejecución: conviene **no conservarlo** hasta que se apruebe usar ese endpoint.

## 3. Comprobación local hecha (sin red)
`python herramientas/botops/cli.py credenciales mi-futuro` usa el proveedor de secretos existente y el catálogo `clientes/mi-futuro/variables-esperadas.json` y devuelve, por nombre:
- si la variable está presente;
- si su formato es válido;
- su uso.

No muestra valores. Solo mira las variables con el prefijo del cliente: el correo (`BOTOPS_MAIL_*`) queda fuera. También detecta un mismo secreto repetido en dos variables.

**Resultado del 2026-10-25** (solo nombres y formato):
- **n8n**: `MIFUTURO_N8N_API_URL`, `MIFUTURO_N8N_API_KEY`, `MIFUTURO_N8N_MCP_SERVER_URL` y `MIFUTURO_N8N_MCP_ACCESS_TOKEN` están presentes y con formato válido. Las URL usan https, el host es `smfautomatic.com` y la ruta MCP es `/mcp-server/http`. Ningún secreto se repite.
- **Sobrantes**: `MIFUTURO_MCP_MODE` y `MIFUTURO_DISABLE_CONSOLE_OUTPUT` están presentes; `MIFUTURO_LOG_LEVEL` no.
- **LucidBot**: el proveedor **no ve ninguna** de sus cinco variables (`TOKEN`, `ACCOUNT_ID`, `USER_ID`, `PANEL_URL` y `KEY`).
- **Causa** (diagnóstico local del 2026-10-25, solo con nombres): el proveedor lee el archivo de la raíz del repositorio, con `BOTOPS_SECRETOS` sin definir (por defecto «env») y sin ninguna variable del proceso con esos nombres. Las 20 claves que lee de ese archivo incluyen las de LucidBot, pero **con otros nombres**:

  | En el archivo | Nombre que espera BotOps |
  |---|---|
  | `MIFUTURO_Lucid_Bot_Token_API` | `MIFUTURO_LUCIDBOT_TOKEN` |
  | `MIFUTURO_AccountID` | `MIFUTURO_LUCIDBOT_ACCOUNT_ID` |
  | `MIFUTURO_UserID` | `MIFUTURO_LUCIDBOT_USER_ID` |
  | `MIFUTURO_URL_Lucid_Bot_` | `MIFUTURO_LUCIDBOT_PANEL_URL` |
  | `MIFUTURO_Key` | `MIFUTURO_LUCIDBOT_KEY` |

  Los nombres distinguen mayúsculas, y BotOps no hace mapeos implícitos. `MIFUTURO_LOG_LEVEL` no está entre las claves leídas, pero sobra de todos modos.
- **Resuelto el 2026-10-25**: Henry renombró las claves. Las 5 de LucidBot están presentes y con formato válido. `ACCOUNT_ID` y `USER_ID` coinciden con los valores no secretos que dio Henry, la URL del panel lleva el mismo `acc` y la Key no repite el token. No se conectó con nada.

## 4. Plan mínimo de comprobación real (solo lectura; NADA autorizado todavía)

| # | Endpoint o herramienta | Credencial | Qué devolvería | Cómo verificar la identidad | Autorización pendiente |
|---|---|---|---|---|---|
| 1 | Sin credencial: certificado TLS de `smfautomatic.com` (emisor, nombres, vigencia) | Ninguna | Datos públicos del certificado | El nombre del certificado y el de las dos URL coinciden; Henry confirma que es el dominio esperado | Conectar a la instancia (aunque sea sin credencial) |
| 2 | LucidBot `GET /accounts/me` mediante `conector_lucidbot.py` (una llamada). **Hecha el 2026-10-25 con autorización de Henry**: HTTP 200, `name` y `page_id` recibidos. Henry comprobó que `page_id` coincide con el `acc` del panel (coincidencia observada, no una regla general) | `MIFUTURO_LUCIDBOT_TOKEN` | Según la especificación: `page_id`, `name`, `active`, `created` y `total_users` | Henry compara `name` y `page_id` con el panel de Mi Futuro (que `page_id` sea el `acc` del panel no está documentado) | U2 (lecturas GET), U20, `permitir mi-futuro lectura_datos` |
| 3 | API de n8n: una lectura mínima de un solo workflow. Antes, confirmar el endpoint exacto en la documentación oficial de n8n (hoy no está en el repositorio) | `MIFUTURO_N8N_API_KEY` | Un workflow con sus nodos y parámetros, que pueden contener datos de negocio | Henry compara el nombre o el id con su panel de n8n. Que la clave autentique prueba que pertenece a esa instancia | Lectura en la instancia; decidir antes si es producción (abajo); U20 si hay datos de clientes |
| 4 | MCP HTTP: solo `initialize` y `tools/list`, **sin** `tools/call` | `MIFUTURO_N8N_MCP_ACCESS_TOKEN` | Nombre y versión del servidor y la lista de herramientas | Comparar el nombre y la versión del servidor que declare con lo que Henry ve en su panel (no consta que sea la versión de n8n) | Registrar el endpoint (mapeo explícito) y autorizar la conexión. No ejecuta workflows, pero el token sí podría |

Ninguna de estas pruebas lee conversaciones ni ejecuta workflows. La 3 y la 4 son alternativas: basta **una**, y se recomienda la 3, porque la clave de la API no ejecuta por sí sola.

## 5. Decisiones indispensables
1. **`smfautomatic.com`: resuelto (Henry, 2026-10-25).** Es una instancia de n8n **exclusiva de Supermercado Mi Futuro** y no ejecuta automatizaciones de otros clientes de TICDS. Sus credenciales y su configuración quedan en el ámbito `mi-futuro` (prefijo `MIFUTURO_`). Que sea exclusiva no la convierte en entorno de pruebas: se trata como **producción** hasta confirmar su uso (P22). Esta aclaración **no autoriza** ejecutar, modificar, activar ni desactivar workflows.
2. **U20** (tratamiento de datos de Mi Futuro): bloquea cualquier lectura con datos de clientes.
3. **U2**: autorizar lecturas GET en LucidBot, si se quiere hacer la prueba 2.
4. **Una sola vía para n8n**: API REST (recomendada para leer) o MCP HTTP. Además, qué hacer con el token MCP mientras tanto.
5. Retirar del archivo de variables las tres variables del servidor local (opcional; hoy no afectan a nada).
