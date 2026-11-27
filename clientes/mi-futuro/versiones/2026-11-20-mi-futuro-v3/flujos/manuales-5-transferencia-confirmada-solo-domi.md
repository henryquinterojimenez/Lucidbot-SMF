# Flujo «#5. TRANSFERENCIA CONFIRMADA -- SOLO DOMI» (Mi Futuro v3 / MANUALES)

- **Id**: 1778197560292 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-05-21 · **Nodos**: 2
- **Lo inicia**: un asesor, desde la bandeja. · **Inicia**: «#6. PEDIDO LISTO PARA ENTREGA» (1778197660550).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Send Message (1778197560293) — paso inicial | Mensaje | «PAGO CONFIRMADO. » | → Start Flow #1 |
| Start Flow #1 (1778203471845) | Iniciar flujo | «#6. PEDIDO LISTO PARA ENTREGA» | — |

Interpretación: en domicilios pagados por transferencia, **una persona verifica el comprobante** y lanza este flujo; el despacho va detrás del pago confirmado.
