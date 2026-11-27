# Flujo «Cierre EXITOSO» (Mi Futuro v3 / MANUALES / Finalizados)

- **Id**: 1778197699797 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-08-09 · **Nodos**: 7
- **Lo inicia**: «#7. PEDIDO FINALIZADO» y un asesor desde la bandeja. · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (177859238076) — primero | Condición, 2 ramas (todas) | etiqueta `CEDI.SIMPLE` **y** `Sede` es «CEDI» · etiqueta `MERCADO.SIMPLE` **y** `Sede` es «Mercado» | CEDI → 3A · Mercado → 3B · ninguna → 3 general |
| Send Message (177859238077) | Acciones | Asignar conversación a «3A. FINALIZADAS CEDI» | → Actions #1 |
| Send Message (177859238079) | Acciones | Asignar a «3B. FINALIZADAS MERCADO» | → Actions #1 |
| Send Message (177859238078) | Acciones | Asignar a «3. FINALIZADAS GENERAL» | → Actions #1 |
| Actions #1 (1778592354519) | Acciones | Pipelines en «CRM VENTAS»: mover a etapa 7 · cambiar estado a `won` | → Actions #1 (limpieza) |
| Actions #1 (177931079119) | Acciones | Limpiar `LoadedADDRESS` y `LoadedID` | → Acciones #1 |
| Acciones #1 (177931079120) | Acciones | Quitar continuación · Quitar tarea · Transferir a bot · Archivar | — |

Interpretación: aquí la condición usa **«y»** (etiqueta SIMPLE **y** campo Sede), mientras que «#1. CONFIRMAR PEDIDO» usa **«o»**. Un cliente con solo la etiqueta o solo el campo cae en «3. FINALIZADAS GENERAL». Además, «Quitar tarea» se ejecuta después de asignar el equipo de finalizadas, así que esa asignación se pierde antes de archivar (no comprobado en ejecución).
