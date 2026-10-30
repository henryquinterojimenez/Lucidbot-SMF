# Perfil de cliente — Supermercado Mi Futuro

| Campo | Valor |
|---|---|
| id | `mi-futuro` |
| Razón social | Supermercado Mi Futuro *(confirmar razón social y NIT)* |
| País / zona horaria | Colombia · `America/Bogota` *(confirmar)* |
| Plataforma de bots | **Solo LucidBot** (confirmado por Henry el 2026-10-30). **No** usa LucidSales, LucidCalls ni LucidVoice: los componentes con «LucidSales» en el nombre son de una plantilla instalada en LucidBot |
| Nivel de autonomía | **2** (ver `politica.json`; etapa global limita a 2) |
| Prefijo de variables de entorno | `MIFUTURO_` |
| Responsable comercial | *pendiente* |
| Aprobador de publicaciones | *pendiente* |
| Estado de accesos | LucidBot: token de API (lecturas GET) y panel en observación usados en la auditoría técnica del 2026-10-30. n8n: sin acceso directo; vía acordada: exportaciones saneadas por Henry (H22), aún no entregadas. SIESA y Meta: ninguno |

## Alcance acordado

Los 12 frentes de `docs/objetivos.md`. Prioridad propuesta (a validar con el cliente):

1. **Línea base** (frente 12): conversaciones, tasa de pedidos solicitados, tiempo de respuesta, escalados. Sin línea base no hay mejora verificable.
2. **Auditoría de instrucciones y flujos** (frente 1) en modo observación.
3. **Pedidos 24/7** (4) + **alertas a alistadores/vendedores** (8) vía n8n (2).
4. **SIESA solo lectura** (6) → compras verificadas → **segmentación** (5).
5. **CRM** (7), **recompra/disponibilidad** (9), **sentimiento** (10), **campañas** (11).
6. **Canales** (3) según decisión comercial.

## Segmentación
Usa `docs/modelo-comercial.md`. Valores propios en `reglas-comerciales.md`.

## Roles a alertar (frente 8)
| Rol | Evento | Canal | Estado |
|---|---|---|---|
| Supervisor | Conversación negativa / escalado sin atender > X min | por definir | diseño |
| Vendedor | Pedido mayorista solicitado | por definir | diseño |
| Alistador | Pedido confirmado para alistar | por definir | diseño |

## Bots registrados
Ver `bots.json` (vacío hasta tener acceso).

## Información pendiente del cliente
Ver `tareas/registro.md` (sección «Requiere al usuario/cliente»).
