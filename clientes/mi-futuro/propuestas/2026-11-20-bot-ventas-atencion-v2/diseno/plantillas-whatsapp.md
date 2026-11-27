# Plantillas de WhatsApp (BVA v2.0)

> **v2.0 (2026-11-20)**: sin cambios frente a la v1.3.1, salvo que PL-RETOMA es también la salida de BVA-TOMAR y de los flujos de etapa cuando el último mensaje del cliente tiene más de 23 h (tercera excepción de R-15, V7-01). El bot no envía plantillas de marketing (nivel 3).

> Estado: **propuesto**. Ninguna plantilla está creada ni enviada a revisión.
> Regla de 24 h: dentro de las 24 h desde el último mensaje del cliente se escribe libremente; fuera, solo con plantilla aprobada por Meta (WA-01, PROC:770-781, documentada, no comprobada en la cuenta).
> Las plantillas se crean en Ajustes > Canales > WhatsApp > Gestionar > Plantillas (WA-02, PROC:787): **Ajustes es zona de Henry** (`informes/2026-11-01-incidente-key-panel.md:239-240`) y la revisión de Meta se hace con el número de producción, así que crearlas **tiene efecto fuera de la carpeta de pruebas** (L-58).
> Costos: las cifras que existen (utilidad unos 1 peso, marketing unos 52 pesos en Colombia) las dijo un ponente y **no están verificadas** (WA-09, PROC:869-877). No se usa ninguna cifra para decidir.

## 1. El bot v1 no envía ninguna plantilla

El bot solo responde a mensajes del cliente, siempre dentro de la ventana (R-15). Las cuatro excepciones declaradas (M-GUARDAR-LISTA y M-PERMISO-OFERTAS al cerrar una atención; M-TOMA, el saludo del asesor al tomar la conversación; los mensajes de etapa que lanza el asesor, con RG-ENTREGADO, BVA-ETAPAS paso 0) son mensajes libres que solo salen si el último mensaje del cliente es de hace menos de 23 h, así que no necesitan plantilla (v1.1, D-10; v1.3.1, V7-01). Si la solicitud tiene más de 24 h, BVA-TOMAR y los flujos de etapa no envían nada y deja una nota para que el asesor use PL-RETOMA (§2). No hay secuencias, difusiones, recordatorios ni seguimientos (L-66, L-73, L-102). Por eso v1 **no necesita** plantillas para funcionar.

## 2. Plantillas que necesita la operación (las usa el asesor desde la bandeja; WA-04)

| Id | Para qué | Categoría | Texto propuesto | Botones | Por qué hace falta |
|---|---|---|---|---|---|
| PL-RETOMA | Retomar una solicitud que el cliente dejó fuera de horario cuando ya pasaron más de 24 h (fin de semana con festivo) | Utilidad (la decide Meta) | «Hola {{1}}, te escribimos de Supermercado Mi Futuro por la solicitud que nos dejaste el {{2}}. ¿Seguimos con tu pedido?» | `Sí, seguir` (inicia flujo BVA-ENTRADA) · `Ya no` | 21 de 40 solicitudes sin seguimiento observado (L-07); con más de 24 h el asesor no puede responder libremente (CP-47) |
| PL-AVISO-ASESOR (opcional) | Avisar a un asesor por WhatsApp de un caso urgente (queja, negocio) | Utilidad | «Nuevo caso en el chat: {{1}}. Revísalo en la bandeja.» | — | HUM-06 (PROC:595-606, observada). Alternativa documentada sin plantilla: «Notificar a Administradores» por correo o Messenger (HUM-01 casilla; DES-03) |

Variables: `{{1}}` nombre de pila si existe (por comprobar el campo del sistema) o «hola»; `{{2}}` fecha del día. Cada variable con su ejemplo obligatorio (WA-02). Ninguna lleva datos del pedido ni del cliente más allá del nombre.

## 3. Plantillas de venta (fase 3, no en v1)

| Id | Para qué | Categoría | Condiciones previas |
|---|---|---|---|
| T13 del plan (recompra) | Ofrecer repetir el pedido habitual | Marketing | Permiso de ofertas (U10), nivel 3, `permitir mi-futuro campana` en PERMITIDO (hoy BLOQUEADO), autorización de Henry por campaña, tope de 7 días y baja en cada envío (lista de `propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:123-129`) |
| T14 del plan (oferta por categoría) | Oferta de lo que el cliente compra | Marketing | Ídem, más la lista de categorías y la promoción por escrito |

Se conservan tal como están en `propuestas/2026-11-16-plan-mejora-atencion-ventas/cambios/textos-propuestos.md:137-159`. Usar Utilidad con fines promocionales es un error de categoría (WA-09, interpretación del catálogo).

## 4. Riesgos

- **Calidad del número**: los envíos que molestan pueden bajar la calidad del número con el que se atiende a todos; la causa de los bloqueos es hipótesis sin causalidad demostrada (`conocimiento/lucidbot/ecosistema/afirmaciones-a-verificar.md:102-111`). Por eso v1 no envía nada no solicitado, salvo la excepción acotada de M-GUARDAR-LISTA (una vez por contacto, dentro de la ventana, nunca con `no-contactar`).
- **Contexto de la IA**: si un cliente responde a PL-RETOMA, el agente no sabe qué se le envió (WA-08, PROC:859-867, observada). El botón «Sí, seguir» inicia BVA-ENTRADA y el asesor ya tiene la nota con el pedido; el agente no se usa para esa respuesta (va al asesor por `pendiente-apertura`).
- **Método de pago de Meta** necesario para plantillas (CAN-05): lo comprueba Henry.
