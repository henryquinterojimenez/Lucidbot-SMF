# LucidBot: variantes públicas de la especificación Swagger (marca blanca)

- **Fecha:** 2026-10-24 (tarea T-20261024-18, pendiente P2 de `tareas/registro.md`).
- **Alcance:** solo se descargaron las páginas Swagger UI y los JSON públicos que esas páginas cargan. **No se llamó a ningún endpoint de la API** (ni GET), no hubo inicio de sesión ni formularios. Las copias quedaron en el directorio temporal de la sesión, **no** en el repositorio.
- **Descargas usadas:** 8 de 15 (2 HTML, 4 variantes, 2 recargas de S-02/S-04 para detectar cambios).
- **Base de comparación:** especificaciones revisadas el 2026-10-23 en `especificaciones/plataforma-openapi.json` (S-02) y `especificaciones/herramientas-openapi.json` (S-04); síntesis en `api-swagger.md`.
- Ningún resultado de este archivo es «Capacidad comprobada». Todo es *documentado en especificación*.

## 1. Cómo se localizaron (sin adivinar rutas)

Las páginas S-01 y S-03 se volvieron a descargar y su HTML **no cambió** (SHA-256 `5e61de86…8c36` y `de0cee0c…7137`, iguales al 2026-10-23). Su `window.onload` elige la especificación así (plataforma; herramientas igual con `-tools`):

1. Si `location.href` empieza por `https://api.chatrace` → `swagger.json?v=21`.
2. Si contiene `/api/swagger` → `../../php/images.php?id=swagger.json` (lo que usa panel.lucidbot.co).
3. En otro caso → `swagger-wt.json?v=22`.

Las rutas relativas de las ramas 1 y 3 se resolvieron contra el directorio de la página (`https://panel.lucidbot.co/api/swagger/`). Todas respondieron 200 con `content-type: application/json`.

## 2. Tabla de variantes

| ID propuesto | URL | Título / versión declarada (`swagger`, `info`) | `host` declarado | Fecha consulta | Estado | Bytes | SHA-256 |
|---|---|---|---|---|---|---|---|
| S-06 | https://panel.lucidbot.co/api/swagger/swagger-wt.json?v=22 | `"swagger":"2.0"`, «API Docs» 1.1 | `api.appcontx.com` | 2026-10-24 | Leída | 101 433 | `71d8e675ed084ba58c8617c92808a75911c7fa872157f50cde49d49fc333d067` |
| S-07 | https://panel.lucidbot.co/api/swagger/swagger-tools-wt.json?v=2 | `"swagger":"1.0"`, «API Documentation» beta | `api.appcontx.com` | 2026-10-24 | Leída | 19 224 | `d4f3a2316b11bc6a6df5e54fbe15a1e74d45e17bf91b4751c1ad2a6a3aa0b535` |
| S-08 | https://panel.lucidbot.co/api/swagger/swagger.json?v=21 (rama Chatrace) | `"swagger":"1.0"`, «API Documentation» 1.1 | `api.chatrace.com` | 2026-10-24 | Leída | 100 400 | `55240d80ec768beea5184d30f5964cec2d2cf836c72d435e8e12e997a9d16601` |
| S-09 | https://panel.lucidbot.co/api/swagger/swagger-tools.json?v=2 (rama Chatrace) | `"swagger":"1.0"`, «API Documentation» beta | `api.chatrace.com` | 2026-10-24 | Leída | 19 214 | `a25eadb8392afe83c65d2e99a774512fc35f65ddcba9fc1cdd6584116e5699af` |
| S-02 (recarga) | https://panel.lucidbot.co/php/images.php?id=swagger.json | `"swagger":"2.0"`, «API Docs» 1.1 (sin cambio de versión) | `panel.lucidbot.co/api` | 2026-10-24 | Leída | — | `9874c95704c3ab94376207ebcac5fd62cc39fadee4719f225ad70b1402a60bbe` (**distinto** del 2026-10-23: `9424bd6f…a848`) |
| S-04 (recarga) | https://panel.lucidbot.co/php/images.php?id=swagger-tools.json | beta | `panel.lucidbot.co/api` | 2026-10-24 | Leída | 19 229 | `f48d2fd6…16c6` (igual al 2026-10-23) |
| — | https://docs.chatrace.com/kb/how-to-use-dynamic-contents/ (citada dentro de S-08) | — | — | — | Localizada | — | — |

## 3. Diferencias con la especificación revisada (hechos de la fuente)

Conteo con el mismo método para todas: operaciones = pares método+ruta. La base S-02 del 2026-10-23 da **65 operaciones en 48 rutas** con este método (`api-swagger.md` dice «54 rutas»; posible diferencia de criterio de conteo, ver pendientes).

### 3.1 Plataforma

| Aspecto | S-02 revisada (2026-10-23) | S-02 actual (2026-10-24) | S-06 `swagger-wt.json` | S-08 Chatrace `swagger.json` |
|---|---|---|---|---|
| Operaciones / rutas | 65 / 48 | 69 / 52 | 69 / 52 | 68 / 51 |
| Rutas añadidas | — | `GET /broadcasts`, `GET /broadcasts/{broadcast_id}`, `POST /broadcasts/{broadcast_id}/cancel`, `POST /broadcasts/{broadcast_id}/resend` (etiqueta «Broadcasts») | Las mismas 4 | Las mismas 4 + `GET /agents` (sin barra final) |
| Rutas quitadas | — | Ninguna | Ninguna | `GET /accounts/me` (getAccountInformation) y `GET /agents/` (con barra; existe como `/agents`) |
| Operaciones existentes modificadas | — | 0 | 0 | 40 (ver abajo) |
| Definiciones | — | Sin cambios; **`Broadcast` se referencia pero no está definida** (`$ref` colgante) | Igual que S-02 actual | Añade `Broadcast` (id, name, status ∈ DRAFT/NOT_SENT/SENTING/SENT/CANCELLED, sent_at, created_by, created_at); quita `Account`; cambia 9 (Admin, Agent, Cart, Contact, Custom_field, Order, Product, ProductCart, Tag) |
| Autenticación | `APIKeyHeader`: apiKey, cabecera `X-ACCESS-TOKEN`, global | Igual | Igual | Igual |
| Servidor | `https` + `panel.lucidbot.co/api` | Igual | **`api.appcontx.com`** | **`api.chatrace.com`** |

- **S-06 es idéntica byte a byte en contenido a la S-02 actual salvo el campo `host`** (comparación JSON completa con `host` excluido).
- Nuevas escrituras respecto a lo revisado: `POST /broadcasts/{id}/cancel` (cancela una difusión) y `POST /broadcasts/{id}/resend` (**reenvía una difusión**; efecto de envío masivo). Ambas devuelven `{"success": true}`; sin cuerpo de entrada.
- Nuevas lecturas: `GET /broadcasts` (arreglo `data` con `"maximum": "100"`, error 400 «Invalid parameters», sin paginación) y `GET /broadcasts/{id}` (404 «Broadcast not found»).
- Naturaleza de los 40 cambios de S-08 (Chatrace): tipos de parámetros de ruta `integer` → `number` (mayoría), descripciones «business account» → «bot account», 6 `operationId` renombrados (`createTag` → `createAccountTag`, `getTagById` → `getAccountTagById`, `deleteTag` → `deleteAccountTag`, `getTagByName` → `getAccountTagByName`, `createCustomField` → `createAccountCustomField`, `getCustomFieldById` → `getAccountCustomFieldById`), `POST /contacts/{id}/order/{order}` «Change order status» → «Update an order». En `Agent` añade la propiedad `toos` (arreglo de números; probable errata de `tools`). Enlaza a `docs.chatrace.com` en las descripciones de contenido dinámico y `actions`.
- **Sigue sin haber** en ninguna variante: GET de mensajes/historial de conversación, webhooks o suscripciones, creación/edición de flujos, límites de tasa ni esquema de error común. Esto responde la pregunta abierta 4 de `api-swagger.md` para estas variantes.

### 3.2 Herramientas

| Aspecto | S-04 revisada | S-07 `swagger-tools-wt.json` | S-09 Chatrace `swagger-tools.json` |
|---|---|---|---|
| Operaciones / rutas | 17 / 17 | 17 / 17 | 17 / 17 |
| Añadidas / quitadas / modificadas | — | 0 / 0 / 0 | 0 / 0 / 0 |
| Autenticación | `X-ACCESS-TOKEN` | Igual | Igual |
| Servidor | `panel.lucidbot.co/api` | **`api.appcontx.com`** | **`api.chatrace.com`** |

Única diferencia: el campo `host`.

### 3.3 Instrucciones embebidas

Se buscaron textos dirigidos a agentes (p. ej. «ignore», «instructions», «system prompt», «you must»). **No se encontraron instrucciones embebidas.** Las coincidencias son contenido legítimo: la descripción «It is ignored for the contact custom field» y los ejemplos de `role: assistant` de `save_messages`.

## 4. Interpretación para BotOps (inferencias, no hechos de la fuente)

1. **Refuerza el indicio de marca blanca** (S-05): el mismo HTML sirve tres variantes; la de marca blanca declara `api.appcontx.com` y la de origen `api.chatrace.com`, con el mismo contrato y la misma cabecera de autenticación. Sigue **sin confirmarse** por una fuente oficial que LucidBot sea Chatrace/Appcontx, ni que un token de LucidBot funcione en esos hosts (no se probará: sería llamar a la API).
2. **La especificación de LucidBot cambió en un día** (S-02: +4 operaciones de difusiones). La copia guardada en `especificaciones/plataforma-openapi.json` queda **desactualizada**. El contrato no está versionado (`info.version` sigue en 1.1), así que el número de versión no sirve para detectar cambios; hay que comparar hashes.
3. **Riesgo nuevo para la política de autonomía:** `POST /broadcasts/{id}/resend` permite reenviar una difusión masiva con una sola llamada y `cancel` altera campañas en curso. Deben clasificarse como **Envío/Escritura de nivel 3** y quedar bloqueados en `politica.py` como el resto de envíos. `GET /broadcasts` y `GET /broadcasts/{id}` serían lecturas útiles para auditar campañas (estado, fecha de envío), aunque la documentación no muestra métricas de entrega ni destinatarios.
4. **No conviene usar la variante Chatrace como referencia de LucidBot:** difiere en 40 operaciones y carece de `GET /accounts/me`. La variante `-wt` es la que coincide con LucidBot; la de Chatrace puede adelantar o atrasar cambios del proveedor (p. ej. ya define `Broadcast`, que falta en LucidBot).
5. Las herramientas (`/tools/...`) son iguales en las tres marcas: no aportan nada nuevo.

## 5. Filas propuestas para `fuentes.md` / `api-swagger.md` (no editados)

Para la tabla «Inventario» de `api-swagger.md` (prefijo S):

| ID | Título | URL | Tema | Fecha consulta | Versión | Estado |
|---|---|---|---|---|---|---|
| S-05 | Variantes `swagger-wt.json` / `swagger-tools-wt.json` / `api.chatrace…` | Referenciadas en S-01 y S-03 | Variantes de marca blanca y de origen; detalle en `swagger-variantes.md` | 2026-10-24 | — | Leída (vía S-06 a S-09) |
| S-06 | API Docs (marca blanca, plataforma) | https://panel.lucidbot.co/api/swagger/swagger-wt.json?v=22 | Igual a S-02 actual; host `api.appcontx.com` | 2026-10-24 | 1.1 | Leída |
| S-07 | API Documentation (marca blanca, herramientas) | https://panel.lucidbot.co/api/swagger/swagger-tools-wt.json?v=2 | Igual a S-04; host `api.appcontx.com` | 2026-10-24 | beta | Leída |
| S-08 | API Documentation (Chatrace, plataforma) | https://panel.lucidbot.co/api/swagger/swagger.json?v=21 | 68 operaciones; host `api.chatrace.com` | 2026-10-24 | 1.1 | Leída |
| S-09 | API Documentation (Chatrace, herramientas) | https://panel.lucidbot.co/api/swagger/swagger-tools.json?v=2 | Igual a S-04; host `api.chatrace.com` | 2026-10-24 | beta | Leída |
| S-10 | Chatrace KB: How to use dynamic contents | https://docs.chatrace.com/kb/how-to-use-dynamic-contents/ | Citada en S-08 | — | — | Localizada |

Cambios propuestos en `fuentes.md`: fila S → archivos `api-swagger.md` + `swagger-variantes.md` + `especificaciones/`, **10** fuentes; cobertura S: Leída 9 (S-01 a S-09), Localizada 1 (S-10). Ajustar totales (Leída 58 → 63; Localizada 27 → 27, porque S-05 pasa a Leída y entra S-10; Total 96 → 101). Advertencia 5: añadir «hosts `api.appcontx.com` y `api.chatrace.com` declarados en las variantes [S-06, S-08]; sigue sin confirmación oficial». Nueva advertencia: «S-02 cambió el 2026-10-24 sin cambiar `info.version` (+4 operaciones de difusiones); copia local desactualizada».

## 6. Pendientes

1. **Actualizar la copia local de S-02** (`especificaciones/plataforma-openapi.json`) y el catálogo de `api-swagger.md` §4 con las 4 operaciones `/broadcasts` (decisión del coordinador; esta tarea no escribe ahí).
2. **Clasificar en `politica.py`** `POST /broadcasts/{id}/resend` y `/cancel` como envío/escritura bloqueados (tarea de desarrollo con pruebas).
3. Aclarar el conteo de rutas de S-02 (48 con este método frente a 54 en `api-swagger.md`).
4. Leer `docs.chatrace.com` (S-10) y buscar documentación oficial de Chatrace/Appcontx que confirme o descarte la relación de marca blanca. No hecho por límite de alcance.
5. Vigilar cambios: comparar periódicamente los SHA-256 de S-02/S-06 (no programar monitoreo recurrente en esta etapa; solo manual).
6. No se intentó la página Swagger UI en `api.chatrace.com` ni `api.appcontx.com` (dominios no citados como URL de documentación; se evitó tocar hosts de API).
