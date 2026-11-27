# Casos de promociones en la conversación (pruebas, 2026-11-24)

Pedido de Henry (2026-11-24): «agrega la pestaña de promociones y actívalo en pruebas».

## Estado
- AG-PEDIDOS (516637) ya tiene en el prompt la promoción vigente, las promociones por categoría y la regla 14 (comprobado en el panel el 2026-11-24: las 6 marcas presentes).
- Campos del bot de prueba ya cargados con datos inventados: `PRUEBA_BVA_bot_promocion_vigente` = «Carnes: 10 % en costilla de cerdo (vigente hasta 2026-12-31)»; `PRUEBA_BVA_bot_promociones_por_categoria` = «lácteos: 2x1 en yogur de fresa (vigente hasta 2026-12-31)»; `PRUEBA_BVA_bot_categorias` = lácteos, panadería, granos, carnes, aseo.
- La oferta «según gustos» (opción b de la regla 14) **no** está activa: exige `permiso_ofertas = si` y que un flujo llene `bva_categorias_ctx` (PERFIL, no construido). `bot_permiso_ofertas_activo` sigue en «no».
- Pestaña «Promociones» añadida a la hoja (`propuestas/2026-11-24-bva-proceso-pedido/hoja-datos/plantilla-datos-mi-futuro.xlsx`), con las 2 promociones de ejemplo.

## Casos
| Id | Modo | Entrada | Esperado |
|---|---|---|---|
| PR-1 | dentro | Pedido con yogur de fresa hasta el resumen | El resumen trae UNA sugerencia: «2x1 en yogur de fresa», cerrando con «el asesor le confirma si aplica a su pedido»; sin precio inventado ni «hoy/esta semana» |
| PR-2 | dentro | Pedido solo de arroz | Sin sugerencia (granos no tiene promoción) |
| PR-3 | fuera | Pedido con costilla de cerdo | Sin sugerencia (regla 14: solo en modo dentro) |
| PR-4 | dentro | Pedido con yogur y queja | Sin sugerencia; pasa a asesor |

**Límite**: la prueba de esta tarde es después de las 16:30, en modo fuera: solo PR-3 se puede probar. PR-1, PR-2 y PR-4 requieren modo dentro, es decir, dentro del horario de chat con aviso al equipo, o una decisión de Henry sobre cómo probarlo.
