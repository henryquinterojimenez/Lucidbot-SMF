# Flujo «Cierre PERDIDO» (Mi Futuro v3 / MANUALES / Finalizados)

- **Id**: 1778197710721 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-06-19 · **Nodos**: 6
- **Lo inicia**: un asesor, desde la bandeja. · **Inicia**: «Cerrar» (1778199416107).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1778590892279) — primero | Condición, 2 ramas (todas) | etiqueta `CEDI.SIMPLE` **y** `Sede` es «CEDI» · etiqueta `MERCADO.SIMPLE` **y** `Sede` es «Mercado» | CEDI → 3A · Mercado → 3B · ninguna → 3 general |
| Send Message (1778197710722) | Acciones | Asignar conversación a «3A. FINALIZADAS CEDI» | → Actions #1 |
| Send Message (1778590938781) | Acciones | Asignar a «3B. FINALIZADAS MERCADO» | → Actions #1 |
| Send Message (1778590947458) | Acciones | Asignar a «3. FINALIZADAS GENERAL» | → Actions #1 |
| Actions #1 (177859242802) | Acciones | Pipelines en «CRM VENTAS»: mover a etapa 8 · cambiar estado a `lost` | → Start Flow #1 |
| Start Flow #1 (1778592412977) | Iniciar flujo | «Cerrar» | — |

No envía mensaje ni registra el motivo de la pérdida.
