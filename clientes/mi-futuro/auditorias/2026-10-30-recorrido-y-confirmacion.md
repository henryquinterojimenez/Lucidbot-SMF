# Mi Futuro: recorrido configurado y confirmación de hallazgos (auditoría técnica, parte 2)

> **Corrección del 2026-10-30, confirmada por Henry**: Mi Futuro usa **únicamente LucidBot**; **no** tiene LucidSales, LucidCalls ni LucidVoice. Los nombres con «LucidSales» («Flujo Principal - LucidSales», «Agente Ventas CO 5 mini - LucidSales», variables `*_LucidSales`, carpeta «Lucid Sales (V3 Pro)»…) son **nombres observados de componentes de una plantilla instalada en LucidBot**, no un producto contratado ni una integración activa. Se conservan los IDs, referencias y observaciones; solo se corrigen las interpretaciones. No se ha encontrado ninguna llamada demostrada a un servicio de LucidSales.

**Fecha**: 2026-10-30 · **Tarea**: T-20261030-08 · **Cliente**: mi-futuro · **Autorización**: Henry, 2026-10-30, para leer sin modificar:
- el «Flujo Principal - LucidSales» y lo que referencia;
- el estado de los canales;
- la identificación de los flujos «Inicial» y del respaldo;
- los nombres y usos de las variables;
- las definiciones de n8n.

**Método**: panel en observación, sin «Guardar» ni «Publicar», y API GET con política.
**No se leyó**: ninguna conversación, contacto, pedido, ejecución ni registro de errores (U20). Tampoco ningún valor secreto. De las variables solo se leyeron dos ajustes de negocio no secretos («Tiempo_entrega_LucidSales» y los horarios y modalidades de «LinkSedes»), con los teléfonos enmascarados. Están dentro de la autorización de Henry para ajustes de negocio no secretos «como horarios o modalidades de entrega»; Henry lo confirmó el 2026-10-30.

Marcas: **[Observado]** = configuración vista · **[Hipótesis]** = deducido, sin probar · **[Confirmado en config.]** = la referencia existe en la configuración. Fuente: **(panel)** = vista en el panel de LucidBot; **(API)** = lectura GET. Los ids de flujo coinciden con `/accounts/flows` (API); los ids de agente (640295, 795720) solo constan en el panel, porque `/agents/` responde 404. **Nada está comprobado en ejecución**: sin conversaciones ni ejecuciones, no se puede afirmar que un camino se use realmente.

## 1. Mapa del recorrido configurado

```
ENTRADA (canales conectados: WhatsApp, Messenger, Instagram; web sin estado claro)
  │
  ├─ 1. Palabras clave ── «MifuturoV2» (ACTIVA) ──► flujo «Inicial» (el panel no muestra el id)
  │                      «NuevoMiFuturo» (inactiva) ► «Inicial»
  │
  ├─ 2. Capa de IA ─────► [Hipótesis] Default Agent (id 795720): mensaje «You are a helpful assistant.»;
  │                       herramientas connect_user_to_human, Image Reader y Document Reader
  │
  └─ 3. Respaldo (Ajustes > General: «si no coincide palabra clave y la IA falla»)
        └──► «Inicial» id 1778196538813 (carpeta Mi Futuro v3)                  [Confirmado en config.]
              ├─ etiqueta «PruebaLucidSales» → rama de prueba
              ├─ Google Sheets «Obtener fila» (ramas Éxito/Fallo) · mensaje de bienvenida
              ├─ etiquetas CEDI.SIMPLE / MERCADO.SIMPLE → OpenAI «Generar texto» → mensajes CEDI, MERCADO u OTRAS SEDES
              ├─ más de 1 intento ──► «Espera» id 1778579967931                   [Confirmado en config.]
              │                       → asigna a «1A. PENDIENTE CEDI», «1B. PENDIENTE MERCADO» o «1. PENDIENTE GENERAL»
              │                       → «Transferir conversación a humano»
              ├─ en otro caso ──► «Flujo Principal - LucidSales» id 1755735819495  [Confirmado en config.]
              │                   → CONTENIDO NO LEGIBLE: «No tienes suficientes permisos»
              ├─ horario lun-sáb 06:00-16:30 / 06:00-12:30; festivos por mes y día
              │     └─► «FLUJO FUERA DE HORARIO» id 1786314177338
              │           → al embudo · asigna «4. FUERA DE HORARIO» · a humano por turno rotativo
              │           → espera 11 o 12 h → «Cerrar» id 1778199416107 (limpia campos y ARCHIVA)
              └─ «Cerrar» directo en otra rama
```

**Componentes y relación con la entrada:**

| Componente | Id | Relación con una entrada activa |
|---|---|---|
| Inicial (Mi Futuro v3) | 1778196538813 | **Respaldo de la cuenta** (Ajustes > General, comprobado en el selector) |
| Inicial (Mi Futuro Nuevo) | 1749909683324 | No es el respaldo. Puede ser el destino de la palabra clave activa «MifuturoV2», que apunta a «Inicial» sin distinguir cuál: **sin conexión confirmada**. Tiene otro horario (03:00/04:00-12:00), una regla de mayorista hacia un vendedor del CEDI y «Fin Silencioso» |
| Espera | 1778579967931 | Referenciado desde el respaldo |
| FLUJO FUERA DE HORARIO | 1786314177338 | Referenciado desde el respaldo |
| Cerrar | 1778199416107 | Referenciado desde el respaldo y desde fuera de horario |
| Flujo Principal - LucidSales | 1755735819495 | Referenciado desde el respaldo; **contenido protegido** |
| Agentes CO - LucidSales | 1759811661114 | Contenido protegido; no se sabe quién lo llama |
| Agente Ventas CO 5 mini - LucidSales | 640295 | **Sin conexión confirmada**: no se puede ver si «Flujo Principal» lo usa |
| Default Agent | 795720 | [Hipótesis] capa de IA general, antes del respaldo |
| Flujos «-Grok» y agente «XAI» | (carpeta «Lucid Sales (V3 Pro)») | **Sin referencia confirmada** desde una entrada activa; xAI inactiva |
| 11 reglas de «Desencadenadores y acciones» | — | Todas inactivas |

## 2. Confirmación de hallazgos (actualiza el informe de la parte 1)

| # | Antes | Ahora, con la evidencia | Severidad |
|---|---|---|---|
| H1. Agente de ventas de tienda en línea | Alta, hipótesis | **Configuración observada**: el agente 640295 tiene el texto de una plantilla de tienda en línea. El recorrido del respaldo **sí** llega a «Flujo Principal - LucidSales» [Confirmado en config.], pero **que ese flujo use el agente 640295 sigue pendiente**: la cuenta usada no puede abrirlo (L1) | **Impacto potencial alto** si está vinculado (pedidos con datos de entrega y pago ajenos al negocio). **Certeza de que afecte al bot activo: pendiente.** No cambia la severidad, solo se separan impacto y certeza |
| H2. Sin paso a humano en el agente | Media | Hay derivación en «Inicial», **antes** de entrar en ventas: «Espera» con más de 1 intento y «Fuera de horario» por turno rotativo [Confirmado en config. (panel)]. Dentro del recorrido de ventas (protegido) no se puede comprobar. `connect_user_to_human` del Default Agent depende de H3 [Hipótesis] | **Media**, pendiente de ver el flujo de ventas |
| H3. Default Agent genérico | Media | Ajustes > General describe el orden: palabras clave → IA → respaldo. [Hipótesis] el Default Agent atiende los mensajes libres que no coinciden con una palabra clave y no están dentro de un flujo con agente propio; si la IA falla, entra «Inicial». No hay ejecuciones que lo confirmen | **Media**, pendiente |
| H4. Festivos | Media | Lógica exacta: una rama por mes (agosto; octubre **y** día 12; noviembre; diciembre; enero), cada una con días concretos que coinciden con los festivos de Colombia de agosto de 2026 a enero de 2027. Las etiquetas mezclan idiomas, pero **no se demuestra** que «enero» no se cumpla, porque parece una etiqueta de desplegable | **Media** (mantenimiento anual), no por condición imposible |
| H5. Duplicados y respaldo ambiguo | Media | Respaldo identificado: **1778196538813**. Sigue la ambigüedad de la palabra clave activa «MifuturoV2» → «Inicial» | **Media** |
| H6. Grok con xAI inactiva | Media | El respaldo «Inicial» usa OpenAI. Los flujos «-Grok» están en las carpetas de componentes con «LucidSales» en el nombre; **podrían** llamarse desde «Flujo Principal» o «Agentes CO», que están protegidos, y por eso no se puede descartar. Tampoco se pudo ver su estado | **Media**, pendiente (ni confirmado ni descartado) |
| H7. Etiqueta de prueba en producción | Baja | Confirmada en «Inicial» v3 | Baja |
| H10. Variables de la plantilla | Media | `Catalogo_productos`, `Nombre_empresa`, `Politicas` y `Cuentas_bancarias` (con sufijo `_LucidSales` en el nombre) **no aparecen** entre los 9 campos de bot visibles. [Hipótesis] viven en la plantilla protegida. Sin poder ver sus valores | **Media, pendiente** |
| **H12 (nuevo)**. Tiempo de entrega | — | El campo `Tiempo_entrega_LucidSales` dice «El tiempo estimado de entrega es de 1 a 5 días hábiles» [Observado]. [Hipótesis] sería incoherente si la entrega es un domicilio local. **Requiere validación comercial antes de declararlo incorrecto**: puede corresponder a envíos nacionales | **Media si se confirma la incoherencia**; hoy, pendiente de validación |
| **H13 (nuevo)**. Horario único | — | «Inicial» v3 usa 06:00-16:30 (lun-sáb) y 06:00-12:30, que es el horario de MERCADO en el campo de bot LinkSedes [Observado (panel): sedes MERCADO y CEDI como principales; GALERIA, NEVADA, NOVALITO, SABANA y POPULANDIA (esta «no tiene atención por domicilio»); vigencia por confirmar]. CEDI atiende hasta las 17:00 y las 13:00. [Hipótesis] una consulta de CEDI entre las 16:30 y las 17:00 cae en fuera de horario. **Requiere validación comercial**: el horario de atención del bot puede ser distinto del de la sede a propósito | **Baja** hasta que se valide |
| **L1. Limitación de cobertura** (antes H14) | — | Con **la cuenta usada en esta auditoría**, «Flujo Principal - LucidSales» y «Agentes CO - LucidSales» devuelven «No tienes suficientes permisos». **No significa** que nadie de Mi Futuro o TICDS pueda abrirlos: puede tenerlos quien administre la plantilla. No se intentó eludir el permiso. **Impacto en la auditoría**: no se pueden confirmar H1, H2 (dentro de ventas), H6 ni H10 | **No es un hallazgo de severidad**: es una limitación de cobertura. Se resuelve con acceso de lectura para la cuenta auditora o una exportación |
| **H15 (nuevo)**. Cierre automático fuera de horario | — | «Fuera de horario» espera 11 o 12 h y archiva la conversación con «Cerrar» [Observado]. [Hipótesis] una conversación sin atender queda archivada | **Media** |

## 3. n8n
**Sin leer.** No existía ningún conector de BotOps para la API de n8n, así que se preparó el cambio mínimo: `conector_n8n.py`, de solo lectura de definiciones. Tenía lista blanca de dos rutas GET, `excludePinnedData=true`, minimización y redacción local.
- **Primera evaluación**: encontró fugas altas con datos simulados (secretos y código), que se corrigieron.
- **Segunda evaluación**: quedaron fugas medias (literales dentro de expresiones, claves como pin u otp, tokens cortos en rutas). Con eso se alcanzó el límite de correcciones.

El conector **nunca se usó contra la instancia real**. Su código está apartado sin activar (stash «T-20261030-09 conector_n8n NO APROBADO»).

Alternativa propuesta en la decisión **H22**: que Henry exporte solo los workflows relacionados, ya saneados, y el agente los analice sin conectarse.

### 3.1 Exportaciones saneadas de n8n (H22, opción A aceptada por Henry el 2026-10-30)
- **Workflows necesarios**: con lo observado **no se pueden identificar**. Ningún flujo revisado de LucidBot muestra una «Solicitud de API externa» hacia n8n. Las integraciones que se ven son Google Sheets y flujos de la plantilla instalada en LucidBot (nombres con «LucidSales»): «Subir pedido Google Sheet», «Subir pedido MasterShop». Por eso **no se piden exportaciones todavía**, sino **la lista de nombres** de los workflows de n8n que reciben o envían pedidos o mensajes de LucidBot.
- **Carpeta de depósito**: `C:\Users\h.quintero\Documents\DESARROLLOS_IA\evidencia-mi-futuro\n8n-exportaciones-saneadas\`, fuera del repositorio y por tanto de Git.
- **Procedimiento**: el agente **no abre ninguna exportación cruda**. Henry exporta cada workflow (Descargar en JSON) a una carpeta suya y ejecuta allí un extractor local que **solo conserva la estructura**: nombres y tipos de nodo, conexiones, método y dominio de las peticiones HTTP, y nombres de los campos, **sin ningún valor**. Ese extractor ya existe y está **aprobado** tras dos evaluaciones adversariales (T-20261030-10): `herramientas/extraer_estructura_n8n.py`. Henry lo ejecuta en su terminal, **fuera** de cualquier sesión de agente:
`python -I herramientas\extraer_estructura_n8n.py --sin-nombres <exportación.json> <salida.json>`
Se recomienda `--sin-nombres`. Sin esa opción, los nombres de nodo y de workflow pueden llevar nombres de persona sueltos que no se detectan. Aun con la opción, una clave camelCase o un dominio pueden contener un nombre: hay que revisarlo. Después Henry revisa la copia resultante y la deposita en la carpeta. «Sin credenciales» **no** basta: cabeceras, parámetros, URLs, código y datos fijados de prueba pueden contener secretos o datos personales. Por eso el extractor **no copia valores** de esos campos.
- **Comprobación previa de Henry**: abrir la copia saneada en un editor y buscar `http`, `@`, `Bearer`, `token`, `key` y secuencias de 7 o más dígitos. Si aparece algo, no se deposita.

## 4. Cobertura y límites
- **Revisado**: canales; palabras clave; ajustes generales con el respaldo por id; los 9 campos de bot (nombres; 2 valores de negocio); 6 flujos por contenido (los dos «Inicial», «Espera», «Fuera de horario», «Cerrar» y la lista de carpetas). Además, lo de la parte 1: 2 agentes, funciones, integraciones, embudos y disparadores.
- **No revisado**: el contenido de los flujos protegidos de la plantilla de LucidBot; 6 de 8 agentes; el resto de flujos; n8n (pendiente de las exportaciones saneadas, §3.1); SIESA (prohibido conectarse); ejecuciones y conversaciones (U20).
- **Límite principal**: sin ejecuciones no se sabe qué camino se usa realmente ni con qué frecuencia.

## 5. Preguntas humanas imprescindibles
1. ¿Quién administra la plantilla instalada en LucidBot, cuyos componentes llevan «LucidSales» en el nombre (proveedor o agencia) y puede Mi Futuro dar acceso de lectura a «Flujo Principal - LucidSales»? (H1, L1)
2. ¿Se vende a domicilio local, con envío nacional o con ambos? ¿Cuál es el tiempo real de entrega? (H12)
3. ¿La palabra clave «MifuturoV2» se usa todavía? ¿Debe apuntar al «Inicial» de la carpeta v3?
4. ¿Los horarios de LinkSedes están vigentes? ¿CEDI debe tener un horario propio en el bot? (H13)
5. Las 8 preguntas de datos de negocio de la propuesta: `propuestas/2026-10-30-agente-ventas-supermercado.md` §6.

## 5.1 Datos del negocio: tabla única
Fuentes: `perfil.md` y `reglas-comerciales.md`, donde todo figura «por confirmar», y la configuración observada en el bot, que **no** es regla validada.

| Dato | Valor confirmado y fuente | Duda concreta pendiente |
|---|---|---|
| País y zona horaria | Colombia, `America/Bogota` (perfil, *por confirmar*) | ¿Confirmado? |
| Sedes | **Sin confirmar.** Configurado en el bot: MERCADO y CEDI como principales; GALERIA, NEVADA, NOVALITO, SABANA y POPULANDIA (LinkSedes) | ¿La lista está vigente? |
| Horarios por sede | **Sin confirmar.** Configurado: LinkSedes por sede; «Inicial» usa el horario de MERCADO | ¿Están vigentes? ¿El bot debe usar el horario de cada sede? |
| Modalidades de entrega | **Sin confirmar.** Configurado: funciones DOMI, RECOGER y Domicilio; POPULANDIA «sin domicilio» | ¿Domicilio local, recogida y/o envío nacional? |
| Tiempo de entrega | **Sin confirmar.** Configurado: «1 a 5 días hábiles» | ¿Tiempo real del domicilio y, si existe, del envío nacional? |
| Cobertura y tarifa del domicilio; pedido mínimo | — (reglas-comerciales: pendiente) | Zonas, tarifa y mínimo |
| Medios de pago | **Sin confirmar.** Configurado: DATAFONO, EFECTIVO y TRANSFERENCIA | ¿Cuáles se aceptan por modalidad? ¿Quién verifica la transferencia? |
| Pedido confirmado y pagado | — | ¿Cuándo pasa un pedido a confirmado y cuándo a pagado? (Compra verificada = factura en SIESA, *por confirmar*) |
| Catálogo, precios y existencias | — | ¿Fuente autorizada (SIESA u otra) y frecuencia de actualización? |
| Criterio mayorista | Propuesto: lista mayorista o NIT en SIESA (*por confirmar*). Configurado: Tipo_Compra «Mayorista» → vendedor del CEDI | ¿Umbral o criterio real? |
| Pedidos fuera de horario | — | ¿Se reciben y se atienden al abrir? |
| Atención humana | Configurado: grupos «1A CEDI», «1B MERCADO», «1 GENERAL» y «4 FUERA DE HORARIO» | ¿Horario y responsables de cada grupo? |
| Modalidad comercial y plantilla instalada en LucidBot | — | ¿Quién administra la plantilla y puede dar acceso de lectura a la cuenta auditora? |

## 6. Entregables relacionados
- Propuesta del agente de ventas, sin aplicar: `clientes/mi-futuro/propuestas/2026-10-30-agente-ventas-supermercado.md`.
- Casos sintéticos (20): `clientes/mi-futuro/propuestas/2026-10-30-casos-agente-ventas.json`.
- Duplicados: **no se borró ni se archivó nada**. Procedimiento propuesto, sin aplicar:
  1. Inventario de referencias de cada duplicado: qué flujo, palabra clave o función lo llama (§1 cubre los del respaldo).
  2. Respaldo: compartir o empaquetar el flujo como plantilla (R2-63) o duplicarlo en una carpeta «Respaldo AAAA-MM-DD» antes de tocarlo.
  3. Cambio: mover a una carpeta «Archivado», nunca borrar, y desactivar solo si nada lo referencia.
  4. Reversión: volver a moverlo y reactivarlo.
  5. Prueba en modo desarrollo antes y después.
  Requiere autorización (nivel 3).
