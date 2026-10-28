# Temas a verificar sobre LucidBot y LucidSales

- **Cliente:** comun. **Fecha:** 2026-10-28. **Alcance:** revisión solo documental; no se ejecutó ningún procedimiento ni se llamó a ninguna API.
- **Qué es:** ocho temas con enunciado neutral que surgieron durante el estudio del ecosistema (lucidbot.co) y que no deben usarse como hechos en una auditoría hasta verificarlos. Ninguno está «Capacidad comprobada».
- **Reglas de este archivo (va a Git):** solo contiene fuentes públicas del repositorio y, por tema, una línea genérica sobre fuentes restringidas. **No reproduce ni resume** contenido de Lucid Academy, del notebook del curso ni de la comunidad o el aula de Skool, y no dice hacia dónde apuntan esos indicios. El detalle está fuera de Git.
- **Clasificaciones usadas:** respaldo público directo · respaldo público parcial u oral (video de presentador, fechado) · sin respaldo público · hipótesis o correlación sin causalidad demostrada.
- **Códigos de fuente (bajo `conocimiento/lucidbot/`):** los números de artículo `H-<id>` y los códigos `R1-xx`, `R2-xx` y `S-02` son los de `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md`, `sintesis-plataforma-api-crm.md`, `sintesis-flujos-integraciones-ia.md` y `api-swagger.md`. Un código de 11 caracteres es el ID de un video público del canal oficial y su ficha está en `videos/fichas/`. Las fichas son análisis de subtítulos automáticos (sin imagen); lo que dice un presentador en directo es una instrucción oral fechada, no una especificación.
- **Reglas de uso:** estos temas se reportan como hallazgo o pregunta; no se recomiendan a un cliente ni se aplican sobre un bot real (Nivel 1-2). Las pruebas propuestas requieren una cuenta de pruebas autorizada y datos sintéticos.

## Resumen

| # | Tema a verificar | Producto | Clasificación | Indicios en fuentes restringidas |
|---|---|---|---|---|
| 1 | Requisito de proveedor de IA para la plantilla V3 | LucidBot + LucidSales | Sin respaldo público directo; apoyo oral parcial de uso | Sí, sin detalle |
| 2 | Capacidades multimodales por proveedor de IA | LucidBot (acciones de IA, Centro de IA) | Respaldo público parcial (oral, 2025); vigencia sin comprobar | Sí, sin detalle |
| 3 | Efecto de la verificación del proveedor de IA | LucidBot + LucidSales | Respaldo público parcial (oral) del requisito; efecto sin documentar | Sí, sin detalle |
| 4 | Procedimiento de actualización de la plantilla V3 | LucidBot + LucidSales | Sin respaldo público directo | Sí, sin detalle |
| 5 | Tiempo de agrupación de mensajes | LucidBot | Respaldo público parcial (videos con cifras distintas); ajuste nativo sin cifra pública | Sí, sin detalle |
| 6 | Registro de recompras en LucidSales | LucidSales + LucidBot | Sin respaldo público | Sí, sin detalle |
| 7 | Efectos de borrar productos en LucidSales | LucidSales | Sin respaldo público | Sí, sin detalle |
| 8 | Causas de bloqueos de Meta | LucidBot (secuencias) y número de WhatsApp | Hipótesis o correlación sin causalidad demostrada | Sí, sin detalle |

Para cada tema: «Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.»

## 1. Requisito de proveedor de IA para la plantilla V3

| Campo | Valor |
|---|---|
| Enunciado neutral | Qué proveedores de IA hay que tener conectados para usar la plantilla V3 de e-commerce |
| Producto | LucidBot con LucidSales (plantilla e-commerce V3) |
| Clasificación | Sin respaldo público directo; apoyo oral parcial de uso |
| Evidencia pública | `S-02` y R1-01: la plataforma admite OpenAI, Claude, Gemini, xAI y DeepSeek; `POST /agents/{id}` acepta cualquiera de los cinco. `OEC7_Xgw1fk` (2026-05-22) recomienda xAI y niega que OpenAI sea lo más barato. `uU8OKmZTniY`, `9MhYFoERYWc`, `PuAodKZy2Vk` (2025): las plantillas usan dos IA (xAI y OpenAI) y OpenAI hace audio e imagen. `R1-13`: si se conecta, OpenAI usa la cuenta y el saldo del cliente. Ninguna fuente pública fija un proveedor único como requisito de la plataforma |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | (a) Inspeccionar la exportación de la plantilla V3 y contar acciones con proveedor fijo. (b) En cuenta de pruebas con un solo proveedor conectado, enviar texto, audio e imagen sintéticos y registrar fallos. (c) Confirmación escrita de soporte con fecha |

## 2. Capacidades multimodales por proveedor de IA

| Campo | Valor |
|---|---|
| Enunciado neutral | Qué proveedores de IA procesan notas de voz e imágenes dentro de LucidBot y cuáles requieren otro proveedor |
| Producto | LucidBot (acciones de IA y Centro de IA) |
| Clasificación | Respaldo público parcial (oral, 2025); vigencia sin comprobar |
| Evidencia pública | Opinión oral del presentador en `PuAodKZy2Vk` (2025-10-28, [57:41]) y `9MhYFoERYWc` ([15:46]); `uU8OKmZTniY` (ramas de audio e imagen con acciones de OpenAI). **Sin resolver:** no hay artículo de ayuda sobre xAI (`HF5ARxQqifo`, 2025-10-16, lo señala); `S-02` solo lista xAI como modelo de agente y no tiene matriz de capacidades. No se distingue si es una limitación del modelo o de la integración |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | (a) En cuenta de pruebas con un solo proveedor: nota de voz e imagen sintéticas, con el resultado y el error. (b) Documentación oficial de cada proveedor sobre entradas soportadas (no consultada). (c) Registro de cambios de LucidBot |

## 3. Efecto de la verificación del proveedor de IA

| Campo | Valor |
|---|---|
| Enunciado neutral | Efecto de la verificación de la cuenta del proveedor de IA sobre el funcionamiento del bot |
| Producto | LucidBot con LucidSales (plantilla V3) |
| Clasificación | Respaldo público parcial (oral) del requisito de verificación; efecto sin documentar |
| Evidencia pública | `uU8OKmZTniY` (2025): para usar la familia de modelos más reciente de OpenAI hace falta la cuenta verificada (instrucción oral). `2GXEkvGrmfY` [32:21] describe un error de condiciones de la plantilla tras añadir un proveedor. `R1-13` y `sintesis-plataforma-api-crm.md` (nota 10) citan modelos y niveles antiguos de OpenAI y no mencionan la verificación |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | En cuenta de pruebas, un mensaje sintético con y sin verificación del proveedor; revisar «acciones ejecutadas» y el registro de errores. Documentación del proveedor sobre verificación (no consultada) |

## 4. Procedimiento de actualización de la plantilla V3

| Campo | Valor |
|---|---|
| Enunciado neutral | Procedimiento de actualización de la plantilla V3 |
| Producto | LucidBot con LucidSales (plantilla V3) |
| Clasificación | Sin respaldo público directo |
| Evidencia pública | `S-02` no documenta ningún procedimiento de actualización de plantillas. `2GXEkvGrmfY` [10:15] y [32:21]: el prompt del Centro de IA es delicado (hacer copia) y se recomienda instalar solo la actualización, no la plantilla completa, para no perder plantillas de WhatsApp. `NQJsWlB6T7c` [70:51]: al reinstalar se conservan versiones anteriores del flujo. El procedimiento puede variar por versión |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | (a) Fuente primaria: log de actualizaciones y enlace de actualización V3 (localizados, no accedidos). (b) En cuenta de pruebas, comparar la configuración antes y después de actualizar. Nada sobre un bot real |

## 5. Tiempo de agrupación de mensajes

| Campo | Valor |
|---|---|
| Enunciado neutral | Cuál es el tiempo máximo de recepción para agrupar mensajes seguidos y de qué depende |
| Producto | LucidBot (agrupar mensajes y tiempo de recepción; V3 y construcciones manuales) |
| Clasificación | Respaldo público parcial (videos con cifras distintas); ajuste nativo sin cifra pública |
| Evidencia pública | `AelKBfGrrfw` (2025-03-20, V2, técnica experimental): espera de 20 s construida con etiquetas y campos; en el repaso dice 15 s; «el tiempo lo decide cada uno». `xnuIKcjbWAc` (2025-05-23): 10 s, calibrable entre 10, 15 y 20. `B7blUrdFRXI` (2025-06-20): idea de 10 o 15 s. `R2-20` (9524910): espera por duración. **Fuente primaria pendiente:** el video oficial `m9QFMis9tFs` («Agrupar mensajes y tiempo de recepción») está localizado y sin revisar (`videos/inventario.md`). No hay cifra pública para el ajuste nativo |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | (a) Leer la transcripción de `m9QFMis9tFs`. (b) En cuenta de pruebas, ajuste en el máximo, tres mensajes sintéticos seguidos con cada proveedor, medir si se agrupan |

## 6. Registro de recompras en LucidSales

| Campo | Valor |
|---|---|
| Enunciado neutral | Cómo se registra la recompra de un contacto en LucidSales |
| Producto | LucidSales y LucidBot (subida de pedidos) |
| Clasificación | Sin respaldo público |
| Evidencia pública | **Sin respaldo.** `ecosistema/lucidsales.md`: no hay ayuda pública de LucidSales y su especificación se leyó el 2026-10-28 (`/b/swagger/swagger-ui-init.js`, sin webhooks). Relacionadas pero distintas: `druHoS6jJaY` (2025): en el CRM la acción modifica la última oportunidad y hay riesgo de sobrescribir una recompra; `2GXEkvGrmfY` [62:45]: en la plantilla B2 con Dropi no se actualiza un pedido, se cancela y se vuelve a subir; `4seGJ_-JmoA` [57:43]: riesgo de pedido repetido durante el cierre |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | En cuenta de pruebas: un contacto sintético con dos pedidos; comprobar pedidos, métricas y una subida simulada a logística. Fuente primaria: ayuda de LucidSales o confirmación escrita de soporte. No se ejecuta sobre contactos de un bot real |

## 7. Efectos de borrar productos en LucidSales

| Campo | Valor |
|---|---|
| Enunciado neutral | Efectos de borrar un producto en LucidSales |
| Producto | LucidSales |
| Clasificación | Sin respaldo público |
| Evidencia pública | **Ninguna a favor ni en contra.** `ecosistema/lucidsales.md` no documenta el borrado. `jL4cOE1xHiU` (2024-09, MasterShop) dice que al agregar o borrar productos hay que actualizar el catálogo del flujo: es otro asunto |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | En cuenta de pruebas: crear un producto y pedidos sintéticos, borrar el producto y observar el resultado. Fuente primaria: nota de versión o confirmación de soporte |

## 8. Causas de bloqueos de Meta

| Campo | Valor |
|---|---|
| Enunciado neutral | Qué prácticas de mensajería automática se asocian a bajas de calidad o bloqueos del número de WhatsApp |
| Producto | LucidBot (secuencias de mensajes) y número de WhatsApp de Meta |
| Clasificación | Hipótesis o correlación sin causalidad demostrada |
| Evidencia pública | **Apoya como práctica:** recomendación oral de limitar a 2 o 3 mensajes de inactividad por posibles reportes de spam en `NQJsWlB6T7c` (2025-05), `xbqQiT3coI4` (2025-10-22), `AelKBfGrrfw` [63:55], `9MhYFoERYWc` [40:08]; `bWDa9oYqL3Y` (2025-05-20) anota que es una advertencia del presentador y no una regla comprobada de Meta. **Contradice o matiza la causa:** el video oficial `K5W8n9ZfA58` (2026-04-08) atribuye los bloqueos al uso de WhatsApp Business o de bots no oficiales; `5MSjo1fT0bE` y `4c3xajW0ghA` mencionan portafolio sin verificar; la ayuda `H-10908252` enumera una guía para quitar la inhabilitación de un número. Regla documentada de Meta: ventana de 24 h y plantillas (`H-9834337`, `H-9524576`). No hay documento público de Meta en el repositorio |
| Indicios en fuentes restringidas | Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba |
| Prueba propuesta | No se puede probar de forma sintética (depende de Meta). Con autorización y en modo observación: cruzar el estado de calidad y los límites del número del bot auditado con el número y los horarios de envío de la inactividad. Documentación oficial de Meta sobre calidad y límites (fuente primaria, no consultada). En auditoría, reportar como señal de riesgo, no como causa |

## Pendientes de fuente primaria pública

1. Video `m9QFMis9tFs` (agrupar mensajes): localizado, sin revisar.
2. Log de actualizaciones y enlace fijo de actualización V3: localizados, no accedidos.
3. Documentación de OpenAI (verificación de cuenta), xAI (entradas soportadas) y Meta (calidad de plantillas): no consultada.
4. Especificación de LucidSales: leída el 2026-10-28 (`especificaciones/lucidsales-openapi-2026-10-28.json`); queda comprobar qué clave acepta cada ruta.
