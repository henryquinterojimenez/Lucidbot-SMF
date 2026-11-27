# Plantillas de WhatsApp y mensajes al equipo (alistador y domiciliario)

> Cliente `mi-futuro` · 2026-11-24 · Estado: **propuesto**. Ninguna plantilla está creada ni enviada a Meta. Las crea Henry en Ajustes > Canales > WhatsApp > Gestionar > Plantillas de mensajes > Añadir (WA-02, `conocimiento/lucidbot/procedimientos/lucidbot.md:783-797`, documentada) y las manda a revisión; la revisión se hace con el número de producción (`propuestas/2026-11-20-bot-ventas-atencion-v2/diseno/plantillas-whatsapp.md:7`).
> Para qué sirven: **solo de respaldo**. Si la persona del equipo escribió (o tocó un botón) en las últimas 24 h, el aviso sale como mensaje libre (§3) y no hace falta plantilla (WA-01, `lucidbot.md:770-781`). «Estoy en turno» al empezar abre esa ventana.
> Todos los ejemplos son **sintéticos**.
> **Versión 1.1** (tras `evaluaciones/2026-11-24-avisos-equipo-whatsapp/resultado.json`): aviso al alistador solo con el nombre de pila (V-AE-07); caso con productos en varias líneas (CP-446). **Versión 1.2** (V-AE-14): las plantillas aprobadas de la cuenta (`alerta_cliente_nuevo`, `contacto`, `encuesta_investigacion_digital_mi_futuro_v1`, `gran_50tazo_fruver`, `ruteo_sedes_compra`) son todas de **Marketing**, y `tempo_prueba_aviso` es de Utilidad pero de otro proyecto (`evaluaciones/2026-11-24-avisos-equipo-whatsapp/sondas-2026-11-24.md`). **Ninguna se reutiliza** para el aviso al equipo: un aviso operativo va en Utilidad (D-AV-5) y Marketing cuesta más. Hacen falta las dos de Utilidad de este archivo. SO-14 queda solo para saber qué hacen hoy en producción.

## 0. Reglas aplicadas (con fuente) y lo que no está en la base

| Regla | Fuente | Estado |
|---|---|---|
| Categoría **Utilidad** para avisos de un pedido activo; Marketing para promoción. Meta puede reclasificar | WA-02 (`lucidbot.md:793`); `videos/fichas/2026-11-08-7EHCrghp1V8.md:14`; `videos/fichas/2026-10-27-570f_L_RekU.md:13` | Documentada |
| La plantilla de aviso a un administrador del ponente se aprobó como Utilidad con encabezado, pie y un botón «enviar flujo» | `videos/fichas/2026-11-08-iZdd6K_kjSA.md` [01:30-03:48] | Observada en video (solo audio) |
| Nombre sin tildes, sin espacios y sin números; guion bajo permitido | `videos/fichas/2026-10-25-2GXEkvGrmfY.md:33`; WA-02 paso 2 | Observada en video |
| Variables `{{1}}`, `{{2}}`… en secuencia, con un ejemplo cada una (obligatorio) | WA-02 paso 5; `2GXEkvGrmfY.md:33` | Documentada |
| Máximo 6 emojis en Utilidad (aquí: ninguno) | `7EHCrghp1V8.md` [09:01-10:12] | Observada en video |
| Botón de 20 caracteres como máximo (error #131009) | WA-02 (`lucidbot.md:794`) | Documentada |
| Variable vacía al enviar → error #131008: el flujo rellena «sin dato» antes | WA-02 (`lucidbot.md:794`); WA-03 errores (`lucidbot.md:809`) | Documentada |
| Botones de tipo «enviar flujo»: su rama se conecta en el flujo donde se usa la plantilla | WA-02 paso 4; WA-03 paso 4 (`lucidbot.md:806`) | Documentada |
| Sin promoción en una plantilla de Utilidad | WA-09 (`lucidbot.md:874`, interpretación del catálogo); `videos/fichas/2026-10-26-rIXp8WLx-RU.md:28` | Interpretación / observada |
| **No documentado en la base local** (precaución, por comprobar al enviar a revisión; H-AV-5): que un valor de variable no pueda llevar saltos de línea, la longitud máxima de cada variable, que una variable no pueda abrir ni cerrar el cuerpo, y la proporción de variables frente a texto (aquí, 6 variables en unas 36 palabras: sin criterio de Meta en la base). El flujo no puede quitar saltos de línea de `bva_productos_txt` (no hay función documentada): regla de que los productos se escriban en una línea y caso CP-446. Por eso: ninguna variable abre o cierra el cuerpo, no hay dos seguidas sin texto entre ellas, y la lista de productos va en una sola línea separada por « · » | — | Por comprobar (H-AV-5) |

Coste: utilidad ≈ 1 peso colombiano por mensaje según un ponente, **sin verificar** (WA-09, `lucidbot.md:873`). Solo se paga cuando sale la plantilla (rama «sin ventana»); se mide con I-AV2.

## 1. Plantilla `pedido_para_alistar`

| Campo | Valor |
|---|---|
| Nombre | `pedido_para_alistar` |
| Idioma | Español |
| Categoría | Utilidad |
| Encabezado (texto) | Pedido para alistar |
| Pie | Aviso interno de Supermercado Mi Futuro |
| Botones (tipo «enviar flujo») | `Listo` (5 caracteres) → rama a PRUEBA-BVA-EQ-LISTO · `Falta algo` (10) → rama a PRUEBA-BVA-EQ-FALTA |

**Cuerpo**

```
Hola {{1}}, hay un pedido para alistar en la sede {{2}}.

Pedido de: {{3}}
Productos: {{4}}
Entrega: {{5}}
Acepta sustitutos: {{6}}

Botón «Listo»: el pedido quedó alistado. Botón «Falta algo»: hay una novedad con un producto.
```

| Variable | Campo del contacto del equipo | Ejemplo para Meta (sintético) |
|---|---|---|
| `{{1}}` | `{{first_name}}` del alistador | Ana |
| `{{2}}` | `PRUEBA_BVA_eq_sede` | Sede Centro |
| `{{3}}` | `PRUEBA_BVA_eq_cliente_nombre` (solo nombre de pila: el alistador no necesita el barrio; V-AE-07) | Luisa |
| `{{4}}` | `PRUEBA_BVA_eq_productos` | 2 arroz 500 g · 1 aceite 1 L · 12 huevos |
| `{{5}}` | `PRUEBA_BVA_eq_entrega` | Domicilio |
| `{{6}}` | `PRUEBA_BVA_eq_sustitutos` | Sí |

## 2. Plantilla `orden_de_domicilio`

| Campo | Valor |
|---|---|
| Nombre | `orden_de_domicilio` |
| Idioma | Español |
| Categoría | Utilidad |
| Encabezado (texto) | Orden de domicilio |
| Pie | Aviso interno de Supermercado Mi Futuro |
| Botones (tipo «enviar flujo») | `Recogido` (8) → PRUEBA-BVA-EQ-RECOGIDO · `Entregado` (9) → PRUEBA-BVA-EQ-ENTREGADO |

**Cuerpo**

```
Hola {{1}}, hay una orden de domicilio lista en la sede {{2}}.

Cliente: {{3}}
Barrio: {{4}}
Dirección: {{5}}
Pago: {{6}}
Valor a cobrar: {{7}}

Botón «Recogido»: el pedido salió de la sede. Botón «Entregado»: el cliente lo recibió.
```

| Variable | Campo | Ejemplo para Meta (sintético) |
|---|---|---|
| `{{1}}` | `{{first_name}}` del domiciliario | Carlos |
| `{{2}}` | `PRUEBA_BVA_eq_sede` | Sede Centro |
| `{{3}}` | `PRUEBA_BVA_eq_cliente_nombre` | Luisa |
| `{{4}}` | `PRUEBA_BVA_eq_barrio` | El Prado |
| `{{5}}` | `PRUEBA_BVA_eq_direccion` | Calle 10 # 20-30, casa 4 |
| `{{6}}` | `PRUEBA_BVA_eq_pago` | Efectivo |
| `{{7}}` | `PRUEBA_BVA_eq_valor` (copia de `bva_valor_cobrar`, que el asesor escribe solo con dígitos para que también sirva de valor de la tarjeta del CRM, CAM-03 paso 3) | 45800 |

**Variante con teléfono** (solo si Henry lo decide, D-H3; tratamiento de datos, decisión 6 de la v2.0): añadir la línea `Teléfono del cliente: {{8}}` después de «Valor a cobrar», con `{{8}}` = `PRUEBA_BVA_eq_cliente_tel` y ejemplo `3000000000`. Si no se decide, el domiciliario llama al supermercado y el asesor coordina.

El valor a cobrar **va solo al domiciliario**; al cliente nunca se le dice un total desde el bot (límite de la ficha).

## 3. Plantilla opcional `inicio_de_turno` (no recomendada ahora)

Solo haría falta si el negocio quiere que el bot **recuerde** a cada persona que abra su turno. Eso es un envío programado y no solicitado: hoy está prohibido programar envíos recurrentes (AGENTS.md §2.3) y añade coste y riesgo de calidad (R-AV-4). Alternativa sin plantilla: un enlace `wa.me` o un código QR en la sede con el texto «Estoy en turno»; la persona lo toca y la conversación la abre ella (servicio, sin coste según un ponente: `7EHCrghp1V8.md:14`).

Texto, por si Henry la quiere registrar: encabezado «Inicio de turno»; cuerpo «Hola {{1}}, para recibir los pedidos de la sede {{2}} por este chat, toca el botón «Estoy en turno».»; pie «Aviso interno de Supermercado Mi Futuro»; botón «enviar flujo» `Estoy en turno` (14) → PRUEBA-BVA-EQ-EN-TURNO. Ejemplos: Ana · Sede Centro.

## 4. Mensajes libres al equipo (dentro de la ventana de 24 h; los envía un flujo)

Sin emojis; trato neutro (sin «usted» ni «tú» marcados donde se pueda); botones de hasta 20 caracteres (SO-5). Variables solo de campos `eq_*` o del sistema.

| Id | Flujo | Texto | Botones |
|---|---|---|---|
| M-EQ-ALISTAR | EQ-AVISO-ALISTAR (rama ventana) | «PEDIDO PARA ALISTAR · Sede {{PRUEBA_BVA_eq_sede}}⏎Pedido de: {{PRUEBA_BVA_eq_cliente_nombre}}⏎Productos: {{PRUEBA_BVA_eq_productos}}⏎Entrega: {{PRUEBA_BVA_eq_entrega}}⏎Acepta sustitutos: {{PRUEBA_BVA_eq_sustitutos}}⏎⏎Botón «Listo»: pedido alistado. Botón «Falta algo»: novedad con un producto.» | `Listo` → EQ-LISTO · `Falta algo` → EQ-FALTA |
| M-EQ-DOMICILIO | EQ-AVISO-DOMICILIO (rama ventana) | «ORDEN DE DOMICILIO · Sede {{PRUEBA_BVA_eq_sede}}⏎Cliente: {{PRUEBA_BVA_eq_cliente_nombre}}⏎Barrio: {{PRUEBA_BVA_eq_barrio}}⏎Dirección: {{PRUEBA_BVA_eq_direccion}}⏎Pago: {{PRUEBA_BVA_eq_pago}}⏎Valor a cobrar: {{PRUEBA_BVA_eq_valor}}⏎⏎Botón «Recogido»: salió de la sede. Botón «Entregado»: el cliente lo recibió.» | `Recogido` → EQ-RECOGIDO · `Entregado` → EQ-ENTREGADO |
| M-EQ-TURNO-ABIERTO | EQ-EN-TURNO | «Turno abierto. Los pedidos de la sede llegan por este chat. Al terminar, botón «Terminar turno».» | `Terminar turno` → EQ-FIN-TURNO |
| M-EQ-TURNO-CERRADO | EQ-FIN-TURNO | «Turno cerrado. No llegan más pedidos por este chat hasta el próximo «Estoy en turno».» | `Estoy en turno` → EQ-EN-TURNO |
| M-EQ-MENU | EQ-ENTRADA (no entendió) | «Este chat es del equipo de la sede. Opciones: «Estoy en turno», «Terminar turno». Para un pedido pendiente, usar los botones del último aviso. Para hacer una compra personal, escribir a un asesor desde la sede.» | `Estoy en turno` · `Terminar turno` |
| M-EQ-LISTO-OK | EQ-LISTO | «Listo registrado: pedido de {{PRUEBA_BVA_eq_cliente_nombre}}. Pasa a caja. Gracias.» | — |
| M-EQ-SIN-PEDIDO | EQ-LISTO, EQ-FALTA, EQ-RECOGIDO, EQ-ENTREGADO (sin `eq_cliente_id`) | «No hay un pedido pendiente en este chat. Si es un error, avisar al asesor del pedido.» | — |
| M-EQ-FALTA-PREGUNTA | EQ-FALTA («Obtener información», tipo Texto) | «Escribir en un solo mensaje qué falta o qué se ofrece en su lugar (por ejemplo: «No hay arroz de 500 g; hay de 1 kg»). Sin precios, horas ni datos de personas.» | `Cancelar` (saltar) |
| M-EQ-FALTA-OK | EQ-NOVEDAD-ENVIAR | «Novedad registrada y enviada al cliente a nombre del supermercado. Cuando el pedido quede alistado, botón «Listo».» | `Listo` → EQ-LISTO |
| M-EQ-FALTA-CANCELADA | EQ-FALTA (saltar o vacío) | «Novedad cancelada. El pedido sigue pendiente.» | `Listo` · `Falta algo` |
| M-EQ-RECOGIDO-OK | EQ-RECOGIDO | «Recogido registrado: pedido de {{PRUEBA_BVA_eq_cliente_nombre}}. Al entregarlo, botón «Entregado».» | `Entregado` → EQ-ENTREGADO |
| M-EQ-ENTREGADO-OK | EQ-ENTREGADO | «Entrega registrada. Gracias.» | — |
| M-EQ-ROL-NO | EQ-LISTO/EQ-FALTA con `eq_rol` = domiciliario, o EQ-RECOGIDO/EQ-ENTREGADO con `eq_rol` = alistador | «Ese botón no corresponde a este turno. Si es un error, avisar al asesor del pedido.» | — |

`⏎` = salto de línea dentro del mismo mensaje. Revisión del `optimizador-prompts-flujos` pendiente (propuesta §13).

## 5. Notas internas de los flujos del equipo

Las notas-resumen de todos los flujos (cliente y equipo) están en `notas-crm.md` §1-§2.
