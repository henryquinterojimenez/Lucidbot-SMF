# Flujo «Cerrar» (Mi Futuro v3 / MANUALES / Finalizados)

- **Id**: 1778199416107 · **Estado**: activo · **Bandeja de entrada**: no · **Modificado**: 2026-08-09 · **Nodos**: 2
- **Lo inicia**: «Inicial» (1 de enero), «Sedes» (ambas sedes cerradas), «FLUJO FUERA DE HORARIO» (a las 23 h), «FLUJO VACANTES» (a los 2 min si no está en humano), «Cierre PERDIDO». · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #1 (1778199397606) — paso inicial | Acciones | Limpiar `LoadedADDRESS` y `LoadedID` | → Acciones #1 |
| Acciones #1 (177819948562) | Acciones | Quitar conversación de continuación · Quitar tarea (asignación) · Transferir conversación a bot · **Archivar** | — |

No envía mensaje. No quita las etiquetas `DOMI`, `RECOGER`, `Pedido Confirmado` ni `DesactivarMenu`, ni limpia `Sede`, `Intentos` o `TOTAL PEDIDO` (interpretación: esas marcas sobreviven a la siguiente conversación; `Intentos` lo reinicia «Inicial»).
