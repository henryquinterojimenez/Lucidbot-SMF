# Mi Futuro: fichas de integración (2026-11-08)

> Estado: **preparado**. No se ha hecho ninguna lectura real nueva. Las simulaciones y las pruebas locales **no cuentan como integración real**. No se escriben pedidos, pagos ni inventarios.

## 1. Qué necesita realmente el nuevo chatbot (P-2/P-3)

El diseño aprobado (`propuestas/2026-11-04-alternativa-sencilla-p2-p3.md`) **no usa n8n ni SIESA**: deja la solicitud pendiente y **no confirma existencias, precios, pagos ni entregas** (regla 7 de D). Ninguna integración es requisito para terminar P-2/P-3. Las fichas siguientes son para el frente de integraciones (fase 3), no para el chatbot. No se añade CRM ni otros productos.

## 2. Fichas

| Campo | A. LucidBot API (lectura) | B. n8n de producción de Mi Futuro | C. SIESA (fuente de verdad) |
|---|---|---|---|
| Sistema y entorno | Plataforma LucidBot, cuenta 1207246 (producción) | Instancia n8n del cliente (`smfautomatic.com`, producción) | ERP SIESA del cliente, en su red |
| Operación exacta | `GET` de configuración (flujos, campos, etiquetas) con el conector de `herramientas/botops`, ya hecho el 2026-10-30 (auditoría técnica) | `GET /api/v1/workflows` (lista) y `GET /api/v1/workflows/{id}` de los que tocan pedidos, **solo lectura** | Las consultas con nombre de `conectores/siesa/consultas-permitidas.json` (`disponibilidad_producto`, `compras_cliente_por_documento`), con las vistas reales que confirme el cliente |
| Datos que se leen | Configuración, sin conversaciones | Estructura de los workflows (nodos y conexiones), sin credenciales ni ejecuciones (`herramientas/extraer_estructura_n8n.py --sin-nombres`) | Un producto de prueba (existencias) y un documento de prueba autorizado (compras), con una muestra mínima |
| Efecto esperado | Ninguno (lectura) | Ninguno (lectura); saber qué workflows reciben pedidos de LucidBot y cómo los identifican | Ninguno (lectura); comprobar el mapeo de producto y el tiempo de respuesta |
| Credencial necesaria (sin mostrarla) | Clave de API de LucidBot de la cuenta (variable del catálogo de Mi Futuro); **pendiente de rotación por el incidente de la Key** | Clave de API de n8n (`MIFUTURO_N8N_API_KEY` en el catálogo de variables), con permisos de lectura si la versión lo permite | Usuario de base de datos de solo lectura, limitado a las vistas `vw_botops_*` (U6) |
| Autorización vigente | Lectura de configuración autorizada (2026-10-30) | **H22: solo exportaciones saneadas**, que no se han entregado. **No hay autorización** para leer la API en vivo | **Ninguna**: faltan U6 (versión, vistas y usuario de solo lectura) y U17 (servidor Windows del cliente y forma de acceso) |
| Permiso o acceso que falta | Ninguno para leer; la rotación de la Key la hace Henry | Henry: o entrega las exportaciones saneadas (H22) o autoriza las dos lecturas `GET` en vivo | Henry con Mi Futuro: U6 y U17, y el diseño del conector local de P26 (saliente, TLS, solo lectura) |
| Qué se comprobará | Ya comprobado (lectura real con evidencia en la auditoría técnica) | Correspondencia entre los campos que envía LucidBot (Sheets/MasterShop) y los que lee n8n; autenticación; trazabilidad del pedido | Correspondencia producto-SIESA; resultados con la muestra; autenticación; trazabilidad; tiempos |

## 3. Lo preparado en local (se reutiliza; no es integración real)

- **SIESA:** `herramientas/botops/siesa_guard.py` (sin SQL libre; solo consultas con nombre y parametrizadas; solo lectura) con pruebas sintéticas en `pruebas/`. Las consultas son **ejemplos** hasta que el cliente confirme sus vistas.
- **n8n:** instalación local `DESARROLLOS_IA/n8n-pruebas/` (n8n 2.45.5, servicio detenido) con un workflow sintético y 12 casos ejecutados en ese n8n local (`docs/n8n-pruebas-local.md`, T-20261028-34), y nodos HTTP con reintentos contra un receptor simulado en 127.0.0.1 (T-20261029-02).
- **Errores, tiempos agotados y duplicados:** `herramientas/botops/errores_integracion.py` y sus pruebas, solo con simulaciones (clasificación de 404, 429, corte de conexión, tiempo agotado tras enviar y decisión de reintentar o verificar). **Son simulaciones**: no se provocan fallos en producción.
- Sin cambios hoy: la preparación local está completa para lo que no depende de los accesos.

## 4. Cierre de la fase 3

Queda **bloqueada** hasta que exista al menos una lectura real autorizada por integración (B y C). A está hecha. Ninguna escritura en producción sin una autorización específica posterior.
