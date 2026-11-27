# Flujo «PEDIDO DIA SIGUIENTE» (Mi Futuro v3 / MANUALES)

- **Id**: 1779400899077 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-05-21 · **Nodos**: 3
- **Lo inicia**: un asesor, desde la bandeja. · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1779400947921) | Condición | Tiene oportunidad abierta en «CRM VENTAS» (713045) | Sí → Acciones #1 (…3477) · No → Acciones #1 (…52338) |
| Acciones #1 (177940093477) — marcado «Paso inicial» en el lienzo | Acciones | Pipelines: mover a **etapa 11** de «CRM VENTAS» con estado `won` · prioridad 2 · comentario «Alistador: {{admin_name}}⏎Fecha: {{Now}}» | — |
| Acciones #1 (1779400952338) | Acciones | Pipelines «Add contact to pipeline»: «CRM VENTAS», etapa 11, `open`, título «PEDIDO DIA SIGUIENTE», campo 237069 = `{{Sede}}` · prioridad 2 · mismo comentario | — |

**No envía ningún mensaje al cliente.** Interpretación: existe la figura de «pedido para el día siguiente» como etapa propia del embudo; es solo una marca interna. El lienzo rotula como «Paso inicial» la acción y no la condición: si es así, la condición nunca se evalúa (no comprobado en ejecución).
