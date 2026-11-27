# Ficha del cliente: campos, etiquetas y reglas (propuesta)

> Estado: **propuesto**. Ningún campo ni etiqueta está creado. Los nombres son provisionales; se fijan al crearlos y se registran con su identificador. Acciones B1 a B5 de `../propuesta.md`.

## 1. Reglas de la ficha

1. **Lista cerrada.** El bot y la IA solo escriben en los campos de esta lista. Un dato que no cabe en ningún campo no se guarda.
2. **El origen va en el nombre.** `decl_` lo dijo el cliente; `obs_` se dedujo de sus conversaciones; `ver_` viene de SIESA. Un campo `obs_` nunca se presenta como compra.
3. **Una pregunta por conversación.** El bot hace como máximo una pregunta de perfil por conversación, solo si el campo está vacío y solo cuando sirve al pedido en curso.
4. **Nada sensible.** No se guarda salud, composición familiar, datos de terceros ni número de documento. Si el cliente los menciona, se atiende y no se registra. Las categorías que el negocio marque como sensibles (por ejemplo, droguería) no entran en `obs_categorias` ni en `obs_ultimo_pedido`.
5. **El último pedido solo se guarda con permiso.** `obs_ultimo_pedido` se escribe únicamente si el cliente aceptó guardarlo (T11 b), y nunca se muestra al saludar: se pregunta antes. Un número de WhatsApp puede usarlo más de una persona.
6. **El cliente manda.** Puede pedir que se borre su ficha o que no le escriban; se cumple en la misma conversación y queda la fecha.
7. **No se publica sin la decisión de tratamiento de datos** (`../../tratamiento-datos-pendiente.md`).

## 2. Campos

| Campo | Tipo en LucidBot | Valores | Quién lo escribe | Para qué sirve |
|---|---|---|---|---|
| `decl_sede_preferida` | Texto | Una de las sedes de la lista oficial | Pregunta del flujo o «Lugares cerca de mí» | Enrutar al equipo de esa sede; no volver a preguntar |
| `decl_modalidad` | Texto | `domicilio` / `recoger` | Pregunta con botones | Pedir solo los datos que faltan |
| `decl_zona` | Texto | Barrio o sector, sin dirección exacta | Pregunta del flujo | Tarifa y cobertura del domicilio; ofertas por sede |
| `decl_pago_habitual` | Texto | `efectivo` / `transferencia` / `datafono` / `credito` | Pregunta con botones | Confirmación en un solo mensaje |
| `decl_tipo_cliente` | Texto | `hogar` / `negocio` / `institucion` | Pregunta con botones | Ruta de ventas institucionales (A7, C7). Es lo que el cliente declara; **no** es el tipo comercial `minorista` / `mayorista` de `docs/modelo-comercial.md`, que solo se fija con datos del ERP |
| `decl_acepta_sustitutos` | Verdadero/Falso | — | Pregunta con botones | Faltantes (C2) |
| `obs_categorias` | Texto | Hasta 5 categorías de la lista del negocio, separadas por coma | IA al cerrar un pedido (B3) | Ofertas por gusto (C3, C4) |
| `obs_ultimo_pedido` | Texto | Lista de productos y cantidades, sin las categorías sensibles | IA al cerrar un pedido, solo si `permiso_guardar_pedido` = si | «Lo de siempre» (C1) |
| `permiso_guardar_pedido` | Texto | `si` / `no` / `sin_respuesta` | Pregunta con botones (T11 b) | Condición para escribir y usar `obs_ultimo_pedido` |
| `obs_fecha_ultimo_pedido` | Fecha | — | Flujo, al marcar pedido solicitado | Recompra (C5) |
| `obs_pedidos_solicitados` | Número | Contador | Flujo | Distinguir al recurrente del nuevo |
| `obs_ritmo` | Texto | `semanal` / `quincenal` / `mensual` / `sin_dato` | Cálculo fuera de LucidBot sobre la hoja de pedidos (B6). **Cómo vuelve a la ficha no está decidido** (plan §3, etapa 4) | Cuándo recordar (C5) |
| `obs_ultima_satisfaccion` | Número | 1 a 5 | Flujo de satisfacción (B7) | Excluir de ofertas a quien acaba de tener un problema |
| `permiso_ofertas` | Texto | `si` / `no` / `sin_respuesta` | Flujo de permiso (B5) | Filtro obligatorio de toda difusión |
| `permiso_fecha` | Fecha y Hora | — | Flujo de permiso | Evidencia del permiso |
| `permiso_origen` | Texto | `chat` / `qr_caja` / `qr_domicilio` / `anuncio` | Flujo de permiso | Medir C8 |
| `contacto_ultimo_envio` | Fecha | — | Cada flujo que envía algo no solicitado (C4, C5 y mensajes de regreso) | Tope único de 7 días |
| `ofertas_sin_respuesta` | Número | Contador; vuelve a 0 cuando el cliente responde | Flujo de envío y flujo de entrada | Pausar a quien no responde a tres seguidas |
| `ver_ultima_compra` | Fecha | — | Integración con SIESA (D1) | Relación: nuevo, recurrente, inactivo |
| `ver_compras_90d` | Número | — | Integración con SIESA (D1) | Ídem |
| `ver_categorias` | Texto | Categorías facturadas | Integración con SIESA (D1) | Sustituye a `obs_categorias` cuando exista |

Los tres campos `ver_` no se crean hasta que exista la integración. Las categorías dependen de la lista que entregue el negocio (decisión 5 del plan).

## 3. Etiquetas

Solo para lo que hay que filtrar rápido en la bandeja o en los envíos:

| Etiqueta | Cuándo se pone | Cuándo se quita |
|---|---|---|
| `cliente-negocio` | `decl_tipo_cliente` es negocio o institución | Si el cliente lo corrige |
| `pendiente-apertura` | Hay una solicitud sin atender, también fuera de horario. Es la misma etiqueta del diseño de P-2/P-3 | Cuando un asesor la toma o al cerrar |
| `no-contactar` | `permiso_ofertas` = no, o el cliente pide la baja | Solo si el cliente vuelve a dar permiso |
| `oferta-pausada` | Satisfacción de 3 o menos, o `ofertas_sin_respuesta` = 3 | A los 30 días o tras un pedido nuevo |

Las etiquetas de producción existentes no se tocan.

## 4. Segmentos para ofertas (se arman con filtros, no se guardan)

En el material revisado no constan segmentos guardados con nombre; se filtra cada vez por campos y etiquetas. Todos los filtros llevan además el tope único: `contacto_ultimo_envio` vacío o de hace más de 7 días. Los nombres de esta tabla describen **pedidos solicitados en el chat**; no son los valores `recurrente` e `inactivo` de `docs/modelo-comercial.md`, que exigen compras verificadas.

| Segmento | Filtro | Qué se le ofrece |
|---|---|---|
| Frecuente en el chat, por categoría | `permiso_ofertas` = si · sin `no-contactar` ni `oferta-pausada` · `obs_categorias` contiene la categoría · `obs_pedidos_solicitados` ≥ 2 | La promoción de esa categoría |
| A punto de recomprar | Permiso vigente · `obs_fecha_ultimo_pedido` según `obs_ritmo` | Su pedido habitual a un toque |
| Sin pedidos recientes | Permiso vigente · sin pedido solicitado en el plazo que fije el negocio | Un solo mensaje de regreso; si no responde, no se insiste |
| Negocio | `cliente-negocio` · permiso vigente | Lista de precios o promoción de volumen, por su vendedor |
| Nuevo | `obs_pedidos_solicitados` = 0 · permiso vigente | Nada promocional hasta su primer pedido |

Mientras no haya datos de SIESA, todo se calcula con pedidos **solicitados** en el chat, no con compras. Se declara así en cada informe.
