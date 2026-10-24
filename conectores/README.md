# Conectores

Cada conector vive en código bajo `herramientas/botops/` y su configuración/documentación aquí. Regla: **todo conector pasa por `politica.permitir()` antes de tocar la red** y tiene pruebas en `pruebas/`.

| Conector | Código | Estado | Qué falta |
|---|---|---|---|
| LucidBot API de plataforma | `herramientas/botops/conector_lucidbot.py` | Construido, probado solo con transporte simulado. **No conectado.** | Token de solo lectura de Mi Futuro (`MIFUTURO_LUCIDBOT_TOKEN`) y autorización para lectura |
| LucidBot API de herramientas | — | No requerido por ahora (utilidades de texto/hash/QR, sin datos del bot) | — |
| n8n | `conectores/n8n/` | Diseño | URL de la instancia, credencial, decisión de hospedaje |
| SIESA | `herramientas/botops/siesa_guard.py` + `conectores/siesa/consultas-permitidas.json` | Guardia construida; consultas de ejemplo. **No conectado.** | Vistas reales, usuario de solo lectura, driver/ruta de red |

Credenciales: variables de entorno con prefijo del cliente, o `clientes/<id>/privado/.env` (excluido de Git). Nunca en este directorio.
