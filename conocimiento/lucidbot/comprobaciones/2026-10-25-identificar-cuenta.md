# Comprobación: identificar la cuenta (`GET /accounts/me`)

**Fecha**: 2026-10-25 · **Autorización**: Henry, una única llamada en la cuenta de un cliente (registrada en `tareas/registro.md`, P34) · **Herramienta**: `herramientas/botops/conector_lucidbot.py` con el token del cliente, leído por el proveedor de secretos

| Campo | Resultado |
|---|---|
| Endpoint | `GET https://panel.lucidbot.co/api/accounts/me` (cabecera `X-ACCESS-TOKEN`) |
| Respuesta | HTTP 200: la autenticación con un token de cuenta funciona |
| Campos recibidos | `active`, `created`, `name`, `page_id`, `total_users`, los mismos que declara la especificación |
| Identidad | La persona autorizada comprobó en el panel que `page_id` coincide con el `acc` de la URL del panel **en esa cuenta**. Es una coincidencia observada, no una regla general de la API |
| Límites | Una sola llamada, sin reintentos ni otros endpoints. No se registran aquí los valores ni datos del cliente |

**Estado**: `GET /accounts/me`, Capacidad comprobada. Las demás operaciones de identificación (`/admins`, `/teams`, `/integrations`) siguen solo documentadas.
