# Incidente: el campo «Key» del panel de LucidBot quedó expuesto en una sesión de IA

- **Cliente:** mi-futuro · **Tarea:** T-20261101-06 · **Fecha:** 2026-11-01
- **Estado:** informe y procedimiento propuesto. **No se ha rotado ni revocado nada.** Ejecuta Henry. **Segunda exposición el 2026-11-04 (§7)**; la rotación del §4 sigue pendiente y sin ejecutar.
- **Este documento no contiene ningún valor secreto.** Tampoco se leyó ninguno para escribirlo: no se abrió `privado/`, `.env` ni el transcript, no se buscaron cadenas con aspecto de clave y no se accedió a LucidBot ni a n8n.
- **Marcas:** **[Documentado]** = con fuente citada · **[Inferido]** = deducción propia, no comprobada · **[Por comprobar]** = sin fuente; lo comprueba Henry en el panel o en la ayuda.

## 0. Qué pasó

El 2026-11-01 se hizo una inspección de solo lectura del panel de LucidBot, en *Ajustes > General* (panel.lucidbot.co, cuenta de Mi Futuro). La herramienta de navegador de la sesión de IA devolvió el texto de la página, y en él estaba el campo «Key», que aparece junto a «User ID» y «Account ID». El valor llegó al transcript de la sesión de Claude Code y lo procesó el modelo. Es un hecho de partida del encargo; no se ha vuelto a comprobar.

## 1. Qué credencial es probablemente la «Key»

### 1.1 Lo documentado

| Hecho | Fuente |
|---|---|
| La API de plataforma (`https://panel.lucidbot.co/api/`) se autentica con un único esquema: `apiKey` en la cabecera **`X-ACCESS-TOKEN`**, aplicado a todas las operaciones | `conocimiento/lucidbot/api-panel-2026-10-27.md:55`; `conocimiento/lucidbot/api-swagger.md:43` |
| La especificación no dice cómo se obtiene el token, cuándo caduca, qué alcance tiene ni si es por cuenta, por bot o por usuario | `api-panel-2026-10-27.md:56`, `:170`; `api-swagger.md:44`, `:258` |
| Según la ayuda, el token de la API se genera en **Ajustes > Integraciones > «Lucid Bot Token de acceso a la API» > Generar**. Está documentado pero no se ha comprobado en una cuenta real | `conocimiento/lucidbot/cobertura-2026-10-25.md:230`, `:285` (artículos H-9816559 y H-9722085); `sintesis-plataforma-api-crm.md:173`; `capacidades.md:13` |
| Existe un campo del sistema de cuenta, `{{api_key}}`, descrito como «la clave API de la cuenta». Puede usarse como variable en los flujos | `sintesis-plataforma-api-crm.md:118` (R1-11: https://ayuda.lucidbot.co/es/articles/9800935-campos-del-sistema-de-lucid-bot) |
| Con la *Whitelabel Master API Key*, la WMAK va en `X-ACCESS-TOKEN` y `account_id` en la URL | `sintesis-plataforma-api-crm.md:172` (R1-21) |
| **Procedencia de la «Key», según Henry (2026-10-25):** es el campo «Key» al final de *Ajustes* (`/en/settings`), debajo de User ID y Account ID. **No viene de Integraciones ni de Whitelabel.** Su función no está documentada. En el repositorio se registró como `MIFUTURO_LUCIDBOT_KEY`, de tipo `desconocida`; ningún código la usa y se anotó «No es MIFUTURO_LUCIDBOT_TOKEN» | `clientes/mi-futuro/variables-esperadas.json:39-45`; `clientes/mi-futuro/propuestas/2026-10-25-credenciales-y-plan-lectura.md:28`, `:30` |
| La propuesta de credenciales ya decía que la Key «podría ser la `{{api_key}}` de la cuenta (R1-11), sin confirmar» | `propuestas/2026-10-25-credenciales-y-plan-lectura.md:28` |
| La API de Lucid Voice usa otro esquema (`Authorization`) y una clave «obtenido en el panel de usuario», sin decir qué panel | `conocimiento/lucidbot/api-voice-2026-10-27.md:5`, `:40` |
| En LucidCalls, el origen de su `x-api-key` está sin confirmar | `conocimiento/lucidbot/ecosistema/lucidcalls.md:55`, `:72` |
| Búsqueda pública del 2026-11-01 en ayuda.lucidbot.co: **ningún artículo describe un campo «Key» en Ajustes > General**. Los resultados remiten otra vez a Integraciones > Token de acceso a la API y a `{{api_key}}`. La lectura directa del artículo 9816559 falló por TLS, el mismo fallo ya registrado en `cobertura-2026-10-25.md` | WebSearch restringido a ayuda.lucidbot.co y lucidbot.co: [Campos del sistema](https://ayuda.lucidbot.co/es/articles/9800935-campos-del-sistema-de-lucid-bot), [Shopify](https://ayuda.lucidbot.co/es/articles/9722085-como-conectar-lucid-bot-con-shopify-utilizando-la-aplicacion-lucid-bot), [MasterShop](https://ayuda.lucidbot.co/es/articles/9816559-como-conectar-mastershop-con-lucid-bot), [API](https://ayuda.lucidbot.co/es/articles/8908026-documentacion-de-la-api-de-lucid-bot) |

### 1.2 Lo inferido

- **[Inferido] La hipótesis más probable es que la «Key» de Ajustes > General sea la clave de API de la cuenta,** la que expone `{{api_key}}` (R1-11). El indicio es que aparece junto a los otros identificadores de cuenta (`account_id` y User ID), igual que `{{api_key}}` aparece junto a `{{account_id}}` entre los campos de cuenta.
- **[Por comprobar] No se sabe si es el mismo valor que el token de Ajustes > Integraciones** (`X-ACCESS-TOKEN`, guardado como `MIFUTURO_LUCIDBOT_TOKEN`). Henry registró que no viene de Integraciones (`variables-esperadas.json:44`), pero eso dice dónde se ve, no si el valor es distinto. Pueden darse tres casos:
  - (a) es el mismo token, mostrado en dos sitios;
  - (b) es una clave de cuenta distinta, que la API también acepta;
  - (c) es una clave interna sin uso en la API.
- **Por precaución, se trata como una credencial con capacidad de API sobre la cuenta.** Si fuera el token de plataforma, permitiría operaciones con efectos: envíos, borrados, cambios de prompt (`api-panel-2026-10-27.md:127`; `api-swagger.md:214`). La política de BotOps limita lo que hace **nuestro** conector, no lo que podría hacer un tercero con la clave.
- **Cómo despejarlo sin exponer nada (lo hace Henry, en local):** comparar `MIFUTURO_LUCIDBOT_KEY` con `MIFUTURO_LUCIDBOT_TOKEN` con un comando que imprima solo `iguales: sí/no` y nunca los valores. Si son distintos, **no se prueba la Key expuesta contra la API** (regla de `propuestas/2026-10-25-credenciales-y-plan-lectura.md:30`, «No se prueba enviándola»). Se trata igualmente como comprometida y se sustituye. Plantilla para Henry, para ejecutar fuera de cualquier sesión de IA, que solo imprime sí o no:

  ```
  python -I -c "import os,hmac;a=os.environ.get('MIFUTURO_LUCIDBOT_KEY','').encode();b=os.environ.get('MIFUTURO_LUCIDBOT_TOKEN','').encode();print('iguales: si' if a and hmac.compare_digest(a,b) else 'iguales: no')"
  ```

## 2. Qué puede depender de ella

Solo se citan nombres y referencias, nunca valores.

| Posible dependiente | Qué consta | Estado |
|---|---|---|
| **Conector del repositorio** `herramientas/botops/conector_lucidbot.py` | Envía `X-ACCESS-TOKEN` con `credencial(politica, "LUCIDBOT_TOKEN")` (`conector_lucidbot.py:103`). Con el prefijo de `clientes/mi-futuro/politica.json:4` (`MIFUTURO_`), la variable que lee es **`MIFUTURO_LUCIDBOT_TOKEN`** (`herramientas/botops/aislamiento.py:195-210`). Se lee del entorno del proceso y, si `BOTOPS_SECRETOS=env`, también del `.env` de la raíz (`herramientas/botops/secretos.py:59-69`) | [Documentado] El conector **no** lee `MIFUTURO_LUCIDBOT_KEY` (`variables-esperadas.json:42`: `requerida_por: []`). **Solo depende de la Key si resulta ser el mismo valor que el token** |
| **Comprobación del 2026-10-25** | `GET /accounts/me` con el token de cuenta: HTTP 200 | [Documentado] `conocimiento/lucidbot/comprobaciones/2026-10-25-identificar-cuenta.md:3-8`; `clientes/mi-futuro/perfil.md:13` |
| **Workflows de n8n** (instancia `smfautomatic.com`, exclusiva de Mi Futuro) | El repositorio **no tiene definiciones de workflows**. Las exportaciones saneadas (H22) aún no se han entregado y se guardarán fuera del repositorio. El conector de n8n nunca se usó (está en stash sin aprobar). En los flujos de LucidBot revisados no aparece ninguna «Solicitud de API externa» hacia n8n | [Documentado] `clientes/mi-futuro/auditorias/2026-10-30-recorrido-y-confirmacion.md:79-91`; `perfil.md:13`. **No determinado:** si algún workflow de n8n llama a la API de LucidBot y con qué credencial |
| **Variables de n8n del repositorio** | `MIFUTURO_N8N_API_KEY` y `MIFUTURO_N8N_MCP_ACCESS_TOKEN` son credenciales **de n8n**, no de LucidBot. Hoy no las lee nada | [Documentado] `propuestas/2026-10-25-credenciales-y-plan-lectura.md:37-38`. No dependen de la Key |
| **Google Sheets / flujos «Subir pedido Google Sheet» y «Subir pedido MasterShop»** | La integración de Google Sheets figura activa en el lado de LucidBot | [Documentado] `auditorias/2026-10-30-auditoria-tecnica.md:35`. **No determinado:** si esos flujos usan `{{api_key}}` |
| **MasterShop / Shopify** | La ayuda pide pegar la clave de API de LucidBot (la de Integraciones) en MasterShop y en Shopify | [Documentado] para la plataforma: `cobertura-2026-10-25.md:193`, `:199`, `:304`. **No determinado** para Mi Futuro: hay un flujo «Subir pedido MasterShop», pero no consta que la tienda tenga pegada una clave de LucidBot |
| **LucidSales** | Comparte el token de acceso a la API del bot (se pega en los ajustes de la plantilla) | [Documentado] para la plataforma: `ecosistema/catalogo.md:43`; `ecosistema/lucidsales.md:47`. **No consta** que Mi Futuro use LucidSales |
| **Flujos con `{{api_key}}` o solicitudes externas / webhooks** | `{{api_key}}` puede insertarse en mensajes o en solicitudes externas. Ya estaba identificado como riesgo de auditoría | [Documentado] `sintesis-plataforma-api-crm.md:304`, `:336`; `capacidades.md:37`. **No determinado:** no se ha auditado ningún flujo de Mi Futuro buscando `{{api_key}}` |
| **SIESA / CRM** | Por diseño, LucidBot nunca habla con SIESA. No hay ninguna integración de CRM documentada que use la clave de LucidBot | [Documentado] `propuestas/2026-10-28-ecosistema-lucid.md:42`. [Inferido] no dependen de la Key |
| **Plantillas** | Ninguna fuente del repositorio relaciona las plantillas con una clave de cuenta | **No determinado** |

**Qué no se pudo determinar:**

1. Si la Key es el token `X-ACCESS-TOKEN` o tiene otra función.
2. Qué workflows de n8n llaman a la API de LucidBot.
3. Qué flujos de LucidBot usan `{{api_key}}`.
4. Si MasterShop, Shopify o LucidSales tienen pegada una clave de esta cuenta.
5. Si la plataforma tiene integraciones internas que dependan de la Key.

Una búsqueda por shell en todo el repositorio de referencias a la Key y a archivos de n8n quedó **bloqueada por el hook** `proteger.py` («los archivos de secretos no se leen ni manipulan desde la shell»), y esa línea de búsqueda no se siguió. El inventario del repositorio se basa en búsquedas acotadas a `conocimiento/`, `herramientas/` y `clientes/mi-futuro/`.

## 3. Alcance de la exposición

**Lo que se sabe:**

- El valor apareció en el resultado de una herramienta. Por eso está en el **archivo de transcript local** de la sesión, bajo `C:\Users\h.quintero\.claude\projects\C--Users-h-quintero-Documents-DESARROLLOS-IA-TICDS-BotOps\`. No se ha abierto.
- El valor **se envió al proveedor del modelo (Anthropic)** como parte de la conversación y el modelo lo procesó. **No quedó solo en este equipo.**
- Si la sesión siguió después de la lectura, el valor forma parte del contexto y pudo reenviarse en cada turno posterior. Si hubo subagentes con el contexto heredado (forks), también lo recibieron. [Inferido del funcionamiento de las sesiones]

**Lo que no se sabe:**

- **Cuánto tiempo lo conserva el proveedor.** Depende del plan y de la configuración de la cuenta (retención, uso para entrenamiento, registros de seguridad). Henry debe revisar las condiciones y la configuración de privacidad de su cuenta. Este informe no afirma ningún plazo.
- Si la carpeta `C:\Users\h.quintero\.claude\` se sincroniza con una copia de seguridad o una nube (OneDrive, copias corporativas). [Por comprobar]
- **Si el valor pasó a algún archivo del repositorio.** El traspaso automático (`herramientas/hooks/traspaso_hook.py:49-54`; `herramientas/botops/traspaso.py:285-324`) se construye a partir del traspaso manual, no del transcript. [Inferido] no copia salidas de herramientas. Aun así, el `git status` de inicio tenía archivos modificados sin confirmar (por ejemplo `tareas/traspasos/auto/coorsistemas.md`, `tareas/supervisor/estado.json` y `clientes/mi-futuro/autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md`). **Henry debe revisar ese diff antes de cualquier commit o push.** El agente no buscó el valor en ellos, porque está prohibido.
- No hay indicios de que el valor se publicara fuera del transcript y del proveedor, pero eso no está comprobado.

**Conclusión:** la exposición es real y está fuera del control local. Se trata como credencial comprometida y se sustituye.

## 4. Procedimiento de sustitución y verificación (lo ejecuta Henry)

Reglas generales del procedimiento:

- Ningún valor se pega en el chat ni en una sesión de IA.
- La navegación del panel la hace Henry, no un agente.
- Las variables se fijan en la propia terminal de Henry o en su almacén de secretos.

### 4.1 Inventario de dependientes (antes de tocar nada)

1. **Repositorio:** anota si `MIFUTURO_LUCIDBOT_KEY` y `MIFUTURO_LUCIDBOT_TOKEN` son el mismo valor. Usa una comprobación local que solo imprima sí o no (§1.2).
2. **n8n (`smfautomatic.com`):** en *Credentials*, lista las credenciales de tipo *Header Auth* o *HTTP* cuyo host sea `panel.lucidbot.co`. En *Workflows*, busca nodos HTTP Request hacia `panel.lucidbot.co/api`. No abras *Executions* ni ejecutes nada (como en `auditorias/2026-10-30-acciones-humanas.md:36`).
3. **LucidBot:** revisa los flujos con «Solicitud de API externa» o webhooks y busca la variable `{{api_key}}`. Incluye los flujos «Subir pedido Google Sheet» y «Subir pedido MasterShop».
4. **Terceros:** comprueba si MasterShop, Shopify o LucidSales tienen pegada una clave de LucidBot de esta cuenta.
5. Deja la lista de dependientes (solo nombres) en este informe o en `tareas/registro.md`.

### 4.2 Generar una clave nueva

- **Token de API:** según la ayuda, *Ajustes > Integraciones > «Lucid Bot Token de acceso a la API» > Generar* (`cobertura-2026-10-25.md:230`). **[Por comprobar]** si «Generar» invalida el token anterior en el acto.
- **Campo «Key» de Ajustes > General:** **[Por comprobar]** si tiene botón para regenerarlo. Ningún artículo público lo documenta (§1.1). Si no hay opción, pregunta a soporte de LucidBot cómo se rota esa Key y si coincide con el token de Integraciones. No envíes el valor en la consulta.
- Si regenerar invalida la clave anterior en el acto, haz los pasos 4.2 a 4.4 seguidos y en un horario de poco tráfico, porque los dependientes fallarán hasta que se actualicen.

### 4.3 Actualizar cada dependiente

- **n8n:** edita la credencial existente (no la dupliques) y pega el valor nuevo directamente en n8n.
- **Conector del repositorio:** fija `MIFUTURO_LUCIDBOT_TOKEN` (y `MIFUTURO_LUCIDBOT_KEY` si procede) en tu entorno o en el `.env` local, a mano y fuera del chat.
- **LucidBot (flujos con `{{api_key}}`):** si la variable es dinámica, se actualiza sola. [Inferido] Compruébalo en el paso 4.4.
- **MasterShop, Shopify y LucidSales:** pega la clave nueva en su configuración, si figuraban en el inventario.

### 4.4 Verificar con una lectura inocua por dependiente

- **Repositorio:** `GET /accounts/me` con `conector_lucidbot.py`. Debe dar HTTP 200 y una cuenta que coincida con el `acc` de la URL del panel, como en la comprobación del 2026-10-25 (`comprobaciones/2026-10-25-identificar-cuenta.md`). Requiere tu autorización de la llamada, igual que entonces.
- **n8n:** en un workflow de prueba o en una copia desactivada, un nodo HTTP `GET https://panel.lucidbot.co/api/accounts/me` con la credencial actualizada. No ejecutes workflows de producción.
- **Terceros:** usa la función de «probar conexión» de cada uno, si existe. No sincronices pedidos.
- **Comprobación negativa** (opcional; la hace Henry fuera de cualquier sesión de IA): después del paso 4.5, el mismo `GET /accounts/me` con el **token** antiguo debería dar 401. Para eso, antes del 4.3 se guarda el valor antiguo **solo** en el almacén local de secretos, con un nombre temporal, y se borra al terminar. No se hace con la Key de Ajustes > General (ver §1). `MIFUTURO_LUCIDBOT_KEY` no la usa ningún código (`variables-esperadas.json:39-45`): valora eliminarla en lugar de actualizarla.

### 4.5 Revocar la clave antigua

- Revoca la clave antigua si la plataforma separa generar de revocar. **[Por comprobar]** No hay documentación pública de que exista una revocación aparte.
- Si generar ya invalida la antigua, confírmalo con la comprobación negativa del paso 4.4.

### 4.6 Si algo se rompe

- **No se puede volver a la clave antigua:** es la comprometida. Corrige hacia adelante.
- Identifica el dependiente que falla (401 o 403 en n8n o en LucidBot) y vuelve a pegar la clave nueva en él.
- Si un flujo de pedidos queda parado, avisa a Mi Futuro y activa la atención humana mientras se corrige.
- Si la clave nueva tampoco funciona en `GET /accounts/me`, contacta con soporte de LucidBot.
- Registra el incidente en `tareas/registro.md`.

### 4.6 bis Revisar si hubo uso indebido durante la exposición (Henry, en el panel, solo observando)
Revisa, desde el 2026-11-01 hasta la rotación:
- administradores nuevos o cambios de permisos;
- cambios en instrucciones de agentes, acciones OpenAI o flujos (fechas de «Modificado» y «Versiones del Flujo»);
- difusiones o mensajes masivos no programados;
- integraciones, webhooks o solicitudes externas nuevas;
- contactos o pedidos anómalos.

Si aparece algo que el equipo no reconoce, no lo borres: anótalo con fecha, rota la clave de inmediato y contacta con soporte de LucidBot.

### 4.7 (Opcional) Purgar o limitar el transcript local

**Opción A:** borrar el archivo de la sesión afectada en `C:\Users\h.quintero\.claude\projects\…\`.

| A favor | En contra |
|---|---|
| Quita la copia local | Pierdes la sesión: no podrás reanudarla y se van la evidencia del incidente y el contexto del trabajo hecho |
| | No afecta a lo que ya recibió el proveedor |

**Opción B:** conservarlo y restringir el acceso a la carpeta.

**Recomendación:** una vez rotada la clave, la copia del transcript pierde valor como riesgo. Basta con no compartir esa carpeta ni sincronizarla con nubes de terceros. [Inferido]

## 5. Medida para lecturas futuras del panel: prevenir en origen

La regla actual solo dice «modo observación» (`CLAUDE.md:13`). No limita **qué** texto puede devolver una lectura del panel. Si se enmascara después, el valor ya ha llegado al modelo. Por eso la medida debe impedir que el valor salga de la página.

### 5.1 Propuesta de regla

1. **Pantallas prohibidas para agentes:**
   - *Ajustes > General* (`/settings`);
   - *Ajustes > Integraciones*;
   - Whitelabel;
   - perfil de usuario;
   - cualquier pantalla con campos de clave, token, contraseña o webhook con credencial.
   
   Si hace falta un dato de esas pantallas (por ejemplo, el flujo de respaldo o el retraso de respuesta), lo lee y lo transcribe Henry.
2. **Prohibido** extraer el texto completo de la página: `get_page_text`, `read_page` sin filtro ni volcados del DOM.
3. **Prohibido** leer objetos globales de JavaScript (`mainData` y similares), el almacenamiento del navegador (`localStorage`, `sessionStorage`, cookies) y las cabeceras de peticiones de red (`read_network_requests`).
4. **Solo selectores dirigidos** a campos con nombre de una **lista blanca**: por ejemplo, nombre de flujo, id de flujo, palabras clave, nombre de canal, estado de integración (activo o inactivo) y nombres de campos. Cada lectura declara antes qué campo lee y por qué.
5. **Comprobación previa a la lectura:** si el selector o la pantalla no están en la lista blanca, no se lee y se pregunta a Henry.
6. Si a pesar de todo aparece un valor con aspecto de secreto, se para la tarea, se avisa a Henry y se abre un incidente como este, sin copiar el valor a ningún archivo.

### 5.2 Dónde documentarla

**Recomendado:** una regla común en `docs/politica-autonomia.md`, o un documento nuevo `docs/lectura-panel.md` enlazado desde `AGENTS.md` (regla 6, «Secretos»). La lista blanca de campos legibles del panel iría como datos en un JSON versionado, por ejemplo `conectores/lucidbot/panel-lectura-permitida.json`, con el mismo patrón que `conectores/siesa/consultas-permitidas.json`. La regla de `CLAUDE.md:13` remitiría a ese documento.

**Complemento:**

- una sección en la skill `inspeccionar-capacidades` (`.claude/skills/inspeccionar-capacidades/SKILL.md`) que obligue a consultar la lista blanca antes de usar el navegador;
- valorar con Henry un hook o una regla de permisos (`.claude/settings.json`) que bloquee `get_page_text`, `javascript_tool` y `read_network_requests` sobre `panel.lucidbot.co`. Eso aplicaría el límite en código y no solo en instrucciones (AGENTS.md, regla 4).

Estos cambios no se hacen en esta tarea; requieren aprobación (decisión H).

## 6. Resumen y dudas abiertas

**Resumen:**

- La «Key» de *Ajustes > General* es, con mayor probabilidad, la clave de API de la cuenta (`{{api_key}}`, R1-11). Se trata como capaz de autenticar la API (`X-ACCESS-TOKEN`) hasta que se demuestre lo contrario.
- El conector del repositorio lee `MIFUTURO_LUCIDBOT_TOKEN`, no la Key. Solo depende de ella si los valores coinciden.
- La exposición abarca el transcript local y el proveedor del modelo.
- El procedimiento del §4 sustituye la clave sin pasar valores por el chat. El §5 propone impedir estas lecturas en origen.

**Dudas abiertas:**

1. Si la Key coincide con el token de Integraciones.
2. Si se puede regenerar o revocar desde el panel.
3. Si regenerar invalida la clave anterior.
4. Qué workflows de n8n, flujos con `{{api_key}}` y terceros (MasterShop, Shopify, LucidSales) dependen de ella.
5. Cuánto tiempo la conserva el proveedor.
6. Si `.claude\` se sincroniza con alguna nube.
7. Si el valor llegó a algún archivo modificado del repositorio (revisar el diff antes de cualquier commit).

> *Cambios posteriores a la aprobación de T-20261101-06, no evaluados*:
> - Se corrigieron las 3 observaciones medias: no probar la Key expuesta contra la API, con una plantilla de comparación local; orden y custodia del token antiguo para la comprobación negativa; revisión de uso indebido (§4.6 bis).
> - Se corrigió también la baja de la línea 114, que ahora compara con el `acc` de la URL.
> - Quedan abiertas 5 bajas:
>   - la cita sobre smfautomatic.com;
>   - otros artefactos locales y de la extensión del navegador, sin enumerar;
>   - la regla no cubre capturas, zoom ni find;
>   - los permisos de las herramientas del navegador no pueden filtrar por dominio, así que haría falta un hook;
>   - el lector de secretos lee por defecto también el archivo local de la raíz.

## 7. Segunda exposición (2026-11-04)

### 7.1 Qué pasó

- **Cuándo y dónde:** 2026-11-04, durante la revisión de las opciones de cuentas y suscripción que pidió Henry (H29), en la cuenta de **producción** de Mi Futuro (panel.lucidbot.co).
- **Cómo:** el agente abrió *Ajustes* para llegar a la pestaña Facturación. La página cargó desplazada al final de *Ajustes > General*, y la **primera captura de pantalla** incluyó el campo «Key» junto a User ID y Account ID.
- **Por qué no lo impidió nada:** el §5.1 ya prohibía *Ajustes > General* para agentes, pero era una propuesta sin aprobar ni aplicar en código. Además no cubría las capturas (baja abierta al final del §6). Tras el hecho, el agente se desplazó arriba y guardó una nota en su memoria para evitar esa zona. **Henry la consideró insuficiente**: una nota no impide la captura.

### 7.2 Alcance

- Es el **mismo campo de la misma cuenta** que en la primera exposición, así que el valor que hay que rotar no cambia. Si el valor no se ha regenerado desde entonces, la clave a sustituir sigue siendo la misma.
- La captura (una imagen) está en el transcript local de la sesión y **se envió al proveedor del modelo**, igual que en el §3.
- El agente **no copió, repitió ni guardó el valor** en ningún archivo, informe, memoria ni mensaje. Este apartado tampoco lo contiene.
- La ventana de revisión de uso indebido del §4.6 bis («desde el 2026-11-01 hasta la rotación») ya la cubre.
- **No se ha rotado ni revocado nada.** El procedimiento del §4 sigue pendiente y lo ejecuta Henry.

### 7.3 Procedimiento obligatorio antes de cualquier lectura del panel con el navegador

Rige para cualquier cuenta de LucidBot, **incluida la futura cuenta de pruebas**, que también tiene su propia Key en Ajustes. El agente lo cumple antes de cada lectura; si un paso no se puede cumplir, no lee.

1. **Zona prohibida para agentes:** toda la sección *Ajustes* (`/settings` y cualquier pestaña suya: General, Canales, Integraciones, Administradores, Facturación), además de perfil de usuario y Whitelabel.
   - Lo que haga falta de ahí lo lee, lo transcribe o lo cambia Henry. Por ejemplo: el plan y el coste, crear el administrador asesor, o activar Modo Desarrollo en la cuenta de pruebas.
2. **Navegar solo a URL explícitas** de la lista permitida: flujos, conversaciones o chat, contactos, campos, etiquetas y la página del chat web de pruebas.
   - Prohibido hacer clic en «Ajustes», en el engranaje o en el selector de cuenta, y abrir enlaces del menú lateral por clic.
3. **Comprobar la URL antes de cada captura, zoom, `find` o `read_page`:** llamar a `tabs_context_mcp` y confirmar que la URL de la pestaña no contiene `settings`, `profile` ni `whitelabel`.
   - Si la contiene, o no se puede comprobar, no se captura y se cierra la pestaña.
4. **Después de cualquier clic que pueda cambiar de página**, repetir el paso 3 antes de capturar.
5. **Siguen prohibidos los volcados del §5.1:** `get_page_text`, `read_page` sin filtro, `javascript_tool` sobre objetos globales o almacenamiento, y `read_network_requests`.
6. **Si a pesar de todo aparece un valor con aspecto de secreto:**
   - parar;
   - no volver a capturar esa zona;
   - avisar a Henry;
   - registrarlo en este informe sin el valor.

7. **Bandeja (añadido el 2026-11-21; medidas de `2026-11-15-incidencia-conversacion-ajena.md` §5, aprobadas por Henry ese día):** el agente no hace clic en la lista de conversaciones ni en el panel derecho por referencia de elemento. Al contacto de prueba se llega por su URL directa o por la búsqueda, y antes de cualquier clic se comprueba que la conversación abierta es la suya.
8. **Si se abre otra conversación:** se para, se anota la hora y se avisa a Henry en ese mismo turno. La restauración la decide Henry.

**Cambio del 2026-11-20 (Henry, expreso):** el punto 1 deja de prohibir la entrada a Ajustes; el agente puede entrar a todos los menús del panel cuando la tarea lo necesite. Se mantienen los puntos 3 a 6 y la regla de secretos: la Key de Ajustes > General no se captura, no se copia ni se repite, y se evita esa pestaña si no hace falta (`CLAUDE.md`, «Hacerlo, no encargarlo»).

**Límite técnico:** este procedimiento sigue siendo una regla de conducta.

- Un hook podría bloquear `navigate` hacia URL con `/settings` y los volcados de texto en `panel.lucidbot.co`.
- Pero no puede ver la URL de la pestaña en una captura (la llamada solo lleva el id de la pestaña), así que tampoco impediría del todo una captura tras un clic.
- Instalar ese hook o cambiar `.claude/settings.json` es decisión de Henry; el agente no lo hace.
