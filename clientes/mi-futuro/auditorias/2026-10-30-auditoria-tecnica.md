# Auditoría técnica del bot de Mi Futuro (primera, solo configuración)

> **Corrección del 2026-10-30, confirmada por Henry**: Mi Futuro usa **únicamente LucidBot**; **no** tiene LucidSales, LucidCalls ni LucidVoice. Los nombres con «LucidSales» («Flujo Principal - LucidSales», «Agente Ventas CO 5 mini - LucidSales», variables `*_LucidSales`, carpeta «Lucid Sales (V3 Pro)»…) son **nombres observados de componentes de una plantilla instalada en LucidBot**, no un producto contratado ni una integración activa. Se conservan los IDs, referencias y observaciones; solo se corrigen las interpretaciones. No se ha encontrado ninguna llamada demostrada a un servicio de LucidSales.

**Fecha**: 2026-10-30 · **Tarea**: T-20261030-06 · **Cliente**: mi-futuro · **Autorización**: Henry, 2026-10-30, para inspeccionar en solo lectura la configuración técnica.
**Método**:
- Lecturas GET de configuración con `conector_lucidbot.py` (política nivel 2, `permitir mi-futuro lectura_datos` → permitido).
- Panel de LucidBot en modo observación con Claude in Chrome: solo lectura; no se pulsó «Guardar» ni «Publicar» y no se activó ni desactivó nada.
**Excluido por U20**: bandeja (Inbox), contactos, oportunidades, administradores, equipos, registro de errores y cualquier conversación. **No se leyó ningún dato personal.**
**Evidencia**: las respuestas de la API, pasadas por `redactar()`, están fuera de Git, en `DESARROLLOS_IA/evidencia-mi-futuro/2026-10-30/` (con SHA-256 en el registro de la tarea). Las observaciones del panel se citan por pantalla.

Marcas que se usan en el informe:
- **[Observado]**: configuración vista.
- **[Hipótesis]**: riesgo deducido, sin probar.
- **[Comprobado]**: comportamiento verificado. **Ninguno** en esta auditoría: no hubo pruebas ni conversaciones.

Nada procede de la auditoría sintética del 2026-10-24.

## 1. Cobertura

| Elemento | Revisado | Cómo |
|---|---|---|
| Cuenta | Sí | API `GET /accounts/me` y Ajustes > General |
| Flujos | **Parcial**: 199 nombres (API). El estado de 19 flujos en 4 carpetas (panel). **El contenido de 1 solo flujo** («Inicial» de la carpeta «Mi Futuro v3») | API `/accounts/flows` (solo id y nombre) y panel |
| Agentes de IA | **Parcial**: 8 nombres; contenido de 2 (Default Agent y Agente Ventas CO 5 mini - LucidSales) | Panel, Centro de IA. La API `/agents/` responde 404 |
| Funciones de IA (disparadores) | Sí: 38 nombres y su estado | API `/agents/functions` y panel |
| Disparadores y acciones | Sí: 11 y su estado | Panel, Herramientas |
| Secuencias | Sí: 2 nombres y número de mensajes; su estado de activación no se ve en la lista | Panel |
| Integraciones de la cuenta | Sí: estado activo o inactivo | API `/accounts/integrations` |
| Embudos del CRM | Sí: 15 nombres y sus etapas (sin oportunidades) | API `/pipelines`, `/stages` |
| Etiquetas y campos personalizados | Sí: 80 y 284 (nombres y tipos) | API |
| Canales | Solo la lista (8 tipos); **no** el estado de conexión de cada uno | Panel, Ajustes > Canales |
| Variables del bot (`{{Catalogo_productos_LucidSales}}`, políticas, cuentas…) | **No**: no hay endpoint de lista y no se abrieron | — |
| «Flujo Principal - LucidSales» y los 197 flujos restantes | **No**: el nombre figura en la API, pero su contenido no se localizó en las subcarpetas del panel durante la tarea (el buscador del panel solo filtra la carpeta actual) | — |
| n8n y SIESA | **No**: no se conectó a la instancia de producción de n8n ni a SIESA. Solo se ve el lado de LucidBot (Google Sheets activo; flujos «Subir pedido Google Sheet», «Subir pedido MasterShop») | — |
| Registro de errores, conversaciones, contactos y pedidos | **No** (U20) | — |

## 2. Hallazgos

| # | Hallazgo | Evidencia mínima | Tipo | Severidad e impacto esperado |
|---|---|---|---|---|
| H1 | El agente de ventas de la plantilla instalada en LucidBot («Agente Ventas CO 5 mini - LucidSales», nombre observado) está escrito para una **tienda en línea con envío nacional**. Pide «Ciudad», «Departamento» y una «Dirección» que puede ser una oficina de transportadora («Oficina Interrapidísimo», «Servientrega»); asigna «contraentrega» si es el único método; sus ejemplos son de ropa. Mi Futuro es un supermercado con sedes, domicilio o recogida, y pago con datáfono, efectivo o transferencia (funciones de IA `DOMI`, `RECOGER`, `DATAFONO`, `EFECTIVO`, `TRANSFERENCIA`, `SedesActivas`) | Panel, agente id 640295, mensaje del sistema, §7.3 y §7.4. Flujo «Inicial» (Mi Futuro v3): con 1 intento o menos envía a «Flujo Principal - LucidSales» | [Observado] el texto del agente y la derivación desde «Inicial». [Hipótesis] el cliente recibe un proceso de compra ajeno. **No** se sabe qué agente usa «Flujo Principal - LucidSales» | **Alta**: pedidos con datos incorrectos (departamento o transportadora en vez de sede o domicilio), abandono y confusión |
| H2 | El agente de ventas **no tiene acciones ni herramientas de IA**: falta `connect_user_to_human`. El Default Agent sí la tiene | Panel: «Acciones de IA» vacía y «Herramientas de IA» vacía en el agente 640295 | [Observado]. [Hipótesis] si el cliente pide una persona, el paso a un asesor depende de flujos o funciones que no se revisaron | **Media**: escalados tardíos o inexistentes |
| H3 | El **Default Agent** («Agente Predeterminado») tiene como mensaje del sistema solo «You are a helpful assistant.», en inglés y sin contexto del negocio | Panel, agente id 795720 | [Observado]. [Hipótesis] si algún camino cae en él, responderá sin conocer catálogo, sedes ni políticas | **Media** si se usa; **baja** si no |
| H4 | En «Inicial», horarios y **festivos fijados a mano** por mes y día, con nombres de mes **mezclados**: «August», «October», «November», «December» frente a «enero». También días concretos (7 y 17, 2 y 16, 1 y 11, 8 y 25) y el 12 | Panel, flujo «Inicial» (Mi Futuro v3), condiciones #3 y #4 | [Observado]. [Hipótesis] una condición con «enero» puede no coincidir nunca si el motor usa nombres en inglés; las fechas fijas quedan desfasadas cada año | **Media**: mensajes de fuera de horario o de festivo equivocados |
| H5 | **Configuración duplicada y ambigua**: dos flujos «Inicial» (carpetas «Mi Futuro Nuevo» y «Mi Futuro v3») y el flujo de respaldo de la cuenta es «Inicial» sin poder saber cuál; dos «Sedes» más «SedesV2»; versiones v2, v3 y «Nuevo» conviven; los flujos vistos están todos en «Estado» activo; funciones solapadas (`Cancelar_Pedido` y `Cancelar_pedido_LucidSales`, este segundo visto en el panel porque en la evidencia de la API su nombre quedó redactado; `ASESOR`, `Conectar_Asesor` y `connect_user_to_human`; `Domicilio` y `DOMI`) | API `/accounts/flows` y `/agents/functions`; panel, Ajustes > General (respaldo «Inicial») | [Observado]. [Hipótesis] la IA o un flujo puede elegir la función o la versión equivocada | **Media**: rutas imprevisibles y mantenimiento difícil |
| H6 | Hay **flujos «-Grok» y un agente «XAI»**, pero la integración **xAI está inactiva**; solo OpenAI está activa | API `/accounts/integrations` (`xai.active=false`, `openai.active=true`); flujos «AD-Grok», «CB-Grok»…; agente «Agente Ventas CO XAI - LucidSales» | [Observado]. [Hipótesis] si algún camino usa Grok, la IA fallará | **Media** si se usa |
| H7 | El flujo de producción «Inicial» desvía a quien tiene la etiqueta **«PruebaLucidSales»** hacia otra rama | Panel, «Inicial», condición #3 | [Observado]. [Hipótesis] un cliente real con esa etiqueta recibiría la ruta de prueba | **Baja** |
| H8 | Las **11 reglas de «Desencadenadores y acciones»** están **inactivas** («Estado de pedido», «Subir pedido MasterShop», «Pago anticipado»…) | Panel, Herramientas > Disparadores | [Observado]. Puede ser intencionado; sin evidencia de impacto | **Baja / informativo** |
| H9 | Ajuste «Retraso de respuesta del bot» de **15 s**: agrupa los mensajes del cliente y el temporizador se reinicia con cada mensaje | Panel, Ajustes > General | [Observado] | Informativo: en mensajes urgentes la respuesta tarda al menos 15 s |
| H10 | El agente de ventas depende de variables del bot (`{{Nombre_empresa_LucidSales}}`, `{{Catalogo_productos_LucidSales}}`, `{{Politicas_empresa_LucidSales}}`, `{{Cuentas_bancarias_LucidSales}}`, `{{Tiempo_entrega_LucidSales}}`…). **No se verificó** si tienen los valores de Mi Futuro | Panel, mensaje del sistema del agente 640295 | [Observado] la dependencia. Valores sin revisar | **Media** si están vacías o son de otra empresa |
| H11 | Lo que dice el agente sobre catálogo y precios sale solo de `catalogo_de_productos` (JSON) y de la «tabla de precios» del catálogo. Su fuente, actualización y disponibilidad no se pudieron ver | Panel, agente 640295, «Catálogo» y regla 15 | [Observado] la fuente declarada. Sin evidencia de sincronización con SIESA | **Media**: precios o disponibilidad desactualizados |

## 3. Propuestas y pruebas (nada aplicado; todo exige preparar → probar en sandbox → aprobación)

| # | Propuesta | Prueba antes de aplicar |
|---|---|---|
| H1 | Adaptar el agente de ventas al modelo del supermercado: sede o domicilio, datos de entrega local y medios de pago reales. Quitar transportadoras, departamentos y contraentrega, salvo que Mi Futuro venda también a nivel nacional | 8 a 10 conversaciones sintéticas (domicilio, recogida en sede, datáfono, transferencia, pedido mixto) en un bot de pruebas o en modo desarrollo; comprobar el resumen del pedido y el JSON final |
| H2 | Añadir al agente de ventas la herramienta de paso a humano, o una función equivalente con una condición clara | Casos sintéticos «quiero hablar con una persona», queja y pedido grande: se escala en un máximo de 2 turnos |
| H3 | Dar al Default Agent un mensaje mínimo en español, con la identidad de Mi Futuro y el paso a un asesor, o asegurarse de que ningún camino lo use | Revisar qué flujos usan el agente predeterminado (pendiente) y hacer una prueba sintética del flujo de respaldo |
| H4 | Sustituir los festivos fijados a mano por un calendario mantenible (un campo o una hoja) y unificar el idioma de los meses | Para cada festivo de 2026-2027, simular la fecha (si el panel lo permite) o revisar la condición por escrito; probar en modo desarrollo |
| H5 | Inventario de versiones: archivar (no borrar) las versiones antiguas, renombrar los duplicados y fijar sin ambigüedad el flujo de respaldo | Lista de dependencias (qué flujo llama a cuál) antes de archivar; prueba de recorrido en modo desarrollo |
| H6 | O activar xAI con decisión y presupuesto, o quitar las rutas «-Grok» | Comprobar con datos sintéticos que ningún camino llega a un nodo de Grok |
| H7 | Mover la rama de prueba a un bot o una cuenta de pruebas, o documentar quién tiene la etiqueta | Revisar quién tiene la etiqueta: hace falta U20, porque es dato de contactos |
| H10 | Revisar los valores de las variables del bot | Lectura en el panel, solo de los campos del bot |
| H11 | Documentar la fuente del catálogo y su actualización, y valorar una consulta de solo lectura a SIESA (`consultas-permitidas.json`) | Comparar 10 productos del catálogo con la fuente oficial |

## 4. Dudas que requieren evidencia adicional (acción concreta)
1. Qué agente usa «Flujo Principal - LucidSales» y qué contiene: hace falta otra lectura del panel, dentro de la misma autorización.
2. Cuál de los dos «Inicial» es el flujo de respaldo: hace falta ver el id en el desplegable de Ajustes, o que lo confirme Henry.
3. Valores de las variables del bot (H10): lectura en el panel.
4. Estado de conexión de cada canal (WhatsApp, Instagram, Messenger…): lectura en el panel.
5. n8n y SIESA: hace falta autorizar una lectura de definiciones de workflows en n8n. **No** se hizo, por la prohibición previa de conectar con la instancia de producción.
6. Registro de errores del bot: mezcla datos de contactos, así que queda para después de U20.

## 5. Cinco mejoras prioritarias
1. **Adaptar el agente de ventas al supermercado** (H1, H10, H11): es el mayor impacto en ventas.
2. **Paso a humano en el agente de ventas** (H2).
3. **Limpiar versiones y fijar el flujo de respaldo** (H5, H3).
4. **Calendario de horarios y festivos mantenible** (H4).
5. **Decidir sobre xAI y Grok** (H6), y sacar la rama de prueba de producción (H7).

## 6. Conversaciones (U20)
> **Superado el 2026-10-30 (H24)**: U20 quedó resuelta para esta auditoría con la autorización escrita de Henry en la sesión (`clientes/mi-futuro/autorizaciones/2026-10-30-u20-henry.md`). No se exige escrito del responsable ni se vuelve a pedir. Por H23 (opción A), la muestra puede guardarse sin esperar al respaldo cifrado de P24. El texto siguiente se conserva como historial.

La auditoría de hasta 30 conversaciones **no empieza** hasta que se resuelva U20. Qué debe confirmar el responsable del tratamiento de Mi Futuro (el mensaje ya está preparado en `clientes/mi-futuro/u20-mensaje-responsable-2026-10-27.md`; detalle en `auditorias/u20-preparacion-2026-10-29.md`):
- una respuesta **escrita, con nombre, cargo y fecha**, a: (1) el acceso a hasta 30 conversaciones ya cerradas para auditar la atención y las ventas; (2) el análisis de la muestra minimizada con Anthropic (EE. UU.).

**Dónde se registra**: en la fila **U20** de `tareas/registro.md`, con la **ubicación del escrito** (por ejemplo, el correo o el documento), y una nota en `clientes/mi-futuro/tratamiento-datos-pendiente.md`. Una frase en el chat no basta. Después, la muestra sigue §2 y §3 de `propuestas/2026-10-25-muestra-real-procedimiento.md`: copia manual, minimización local y revisión humana íntegra. El respaldo cifrado (P24) tiene que estar listo antes de guardarla.
