# Integraciones, dueños de los datos y automatismos (BVA v2.0)

> **v2.0 (2026-11-20)**: igual que la v1.3.1. Se añaden tres hechos de producción (`versiones/2026-11-20-mi-futuro-v3/recursos.md:168-174`): la hoja de Google «Clientes» se lee en cada conversación con nombre, documento, correo, fecha de nacimiento y dirección; el despacho llama a un servicio externo de domicilios con nombre, teléfono y dirección del cliente, y su cabecera de autorización está **escrita en el nodo** (hallazgo de seguridad: se reporta sin valor y se recomienda moverla a una integración segura y rotarla); y el QR de pago es una imagen única. El BVA v2.0 **no** lee la hoja ni llama al servicio de domicilios: son escrituras o cesiones de datos que dependen de la decisión de tratamiento de datos y del nivel 3. Servidores MCP: ninguno (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md:13`); una consulta de precios o existencias por MCP queda sujeta a la política del cliente y a las reglas de SIESA del proyecto.

> Estado: **propuesto**. Ninguna integración es requisito del bot de atención (`propuestas/2026-11-08-fichas-integraciones.md:7`; L-97). v1 no llama a n8n, SIESA, Google Sheets ni MasterShop.

## 1. Dueño de cada dato

| Dato | Dueño (fuente de verdad) | Quién lo escribe en v1 | Lo lee el bot | Nota |
|---|---|---|---|---|
| Conversación, contacto, etiquetas, campos | LucidBot | Flujos BVA | Sí | `conocimiento/lucidbot/ecosistema/matriz-integraciones.md:142` |
| Intención, estado de la conversación | LucidBot (campos `bva_*`) | Flujos BVA | Sí | Estimación de IA; se audita con una muestra |
| Pedido solicitado | LucidBot (etiqueta y tarjeta) | Flujos BVA | — | No es compra |
| Confirmación, total, pago, entrega | Asesor (bandeja y tablero) | Asesor, a mano | No | El bot nunca los afirma |
| Compra verificada | SIESA (factura, por confirmar) | — | No | D1 del plan, bloqueado por U6/U17 |
| Catálogo, precios, existencias | Por decidir (B-3 / decisión 4 del plan) | — | No en v1 | Hoy no hay fuente comprobada (H11, L-46) |
| Horarios, sedes, festivos, promoción | Negocio | Henry o el negocio en campos del bot | Sí, solo si tienen vigencia | L-13 |
| Perfil `decl_`/`obs_`/`pref_` | LucidBot | BVA-AGENTE / BVA-PERFIL | Sí | Lista cerrada; nada sensible |
| Origen (anuncio) | Meta → campos del sistema de LucidBot | BVA-ENTRADA (copia una vez) | — | CAM-05 |

## 2. Automatismos que actúan solos (punto de auditoría) y cómo se desactivan

| Automatismo | Qué hace solo | Cómo se desactiva | Estado de la capacidad |
|---|---|---|---|
| BVA-ENTRADA como respaldo | Recibe cada mensaje sin flujo abierto | Ajustes > General > Flujo de respaldo vuelve a «Inicial» (1778196538813) — solo Henry | HOR-04, observada; contradicción 3 |
| Retraso de respuesta (agrupación) | Espera tras el último mensaje antes de responder | Ajustes > General (Henry) | Observado en el panel 2026-10-30 (`auditorias/2026-10-30-auditoria-tecnica.md:50`) |
| Acciones de IA (4) | Consumen saldo de OpenAI en cada mensaje: clasificador siempre; agente en pedidos; resumen y perfil en traspasos | Quitar la acción del flujo o apagar el flujo; tope fuera de LucidBot en la cuenta de OpenAI (Henry) | IA-03; sin límite de tokens de entrada ni de gasto en la acción (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:14`) |
| Asignación a equipo y transferencia a humano | Pone la conversación en la cola de asesores reales | Quitar los pasos de BVA-PASO-ASESOR | HUM-01, HUM-03 |
| Etiquetas nuevas | Pueden disparar reglas de «Disparadores y acciones» | Las 12 reglas están inactivas; antes de cada sesión se revisa que sigan así | CAM-02, DES-01 |
| Tarjeta del tablero | Crea una oportunidad por pedido | Quitar el paso Pipelines | CAM-03, observada |
| BVA-TOMAR (lo envía el asesor) | Pasa la conversación a humano y, dentro de la ventana de 24 h, envía el saludo M-TOMA (tercera de las cuatro excepciones declaradas a R-15, V7-01; decisión 11) | No ejecutarlo; sin él, la salvaguarda 3b (H-18) y el riesgo residual de D-11 | HUM-01 documentada; nombre del asesor por comprobar (H-20) |
| BVA-CERRAR (lo envía el asesor) | Devuelve la conversación al bot (HUM-01) y, con todas sus condiciones, envía M-GUARDAR-LISTA (excepción declarada a R-15, D-10) | Quitar el paso 4 de BVA-CERRAR; sin BVA-CERRAR la conversación queda en modo humano (riesgo abierto, I-16) | HUM-01 documentada |
| Disparadores, secuencias, difusiones | **Ninguno en v1** | — | R-15 |

Interruptor general de emergencia (decisión de Henry al publicar): volver el respaldo a «Inicial» y, si hace falta, apagar el bot solo en las conversaciones afectadas (HUM-02).

## 3. Integraciones existentes que el diseño no toca

- **Google Sheets** (activa) y los flujos «Subir pedido Google Sheet» y «Subir pedido MasterShop» (`auditorias/2026-10-30-recorrido-y-confirmacion.md:88`): no se reutilizan sin leer antes su esquema (L-88).
- **n8n** de producción: se desconoce qué hacen sus workflows (`propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:140`). Ningún flujo BVA llama a n8n.
- **OpenAI**: la misma clave de la cuenta (no se abre ni se muestra). xAI inactiva: no se usa (L-42).
- **La variable de la clave de la API**: ningún flujo la usa (L-55; V2-B11: se nombra sin escribir la variable). La Key expuesta sigue sin rotar (`informes/2026-11-01-incidente-key-panel.md:4`): antes de cualquier integración que use la API, Henry ejecuta el §4 del informe.

## 4. Integraciones de fases posteriores (diseñadas en el plan del 2026-11-16, no en v1)

| Id | Para qué | Bloqueo |
|---|---|---|
| D1 | Compras de SIESA → campos `ver_` | U6, U17, llave contacto-cliente, nivel 3 |
| D2 | Precio y existencia en el chat | Fuente oficial del catálogo; consultas nuevas revisadas |
| D3 | Alerta al alistador y al vendedor vía n8n | Canal de alerta, H22 |
| D4 | Eventos de medición hacia n8n | Solicitud externa por comprobar (DES-04; sin timeout, reintentos ni firma documentados, PROC:527) |

Cuando se diseñen, el integrador (`integrador-n8n`) valida origen con un secreto propio por cliente y deduplica por id + hash (`conocimiento/lucidbot/ecosistema/matriz-integraciones.md:96`).
