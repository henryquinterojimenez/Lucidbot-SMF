# Flujo «FLUJO FUERA DE HORARIO» (Mi Futuro v3 / DIVISION)

- **Id**: 1786314177338 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-08-09 · **Nodos**: 5
- **Lo inicia**: «Inicial» (tras el aviso de fuera de horario, al responder el cliente o tras 10 min).
- **Inicia**: «Cerrar» (1778199416107).
- **Lectura**: 2026-11-20. Sin cambios frente a `2026-11-01-lectura-v1-v6.md` §3.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #1 (178631417736) — paso inicial | Acciones | Pipelines «Agregar contacto al pipeline»: embudo 207329 («CRM OTRO»), etapa 7, estado `lost`, título «Asesor», asignado a 1084 · Asignar conversación a «4. FUERA DE HORARIO» · Transferir conversación a bot | → Esperar 12 h |
| Esperar #1 (1786315197099) | Espera | 12 horas, todos los días | → Actions #1 (…35) |
| Actions #1 (178631417735) | Acciones | Transferir a humano (notifica) · Round Robin entre 8 administradores (ids de persona; nombres no leídos), reasignar si no hay respuesta en 60 (unidad no comprobada), ventana 86400 s | → Esperar 11 h |
| Esperar #1 (1786314493619) | Espera | 11 horas | → Enviar mensaje #1 |
| Enviar mensaje #1 (1786314516676) | Iniciar flujo | «Cerrar» | — |

**No envía ningún mensaje.** Interpretación: la oportunidad se crea ya en estado «perdida» (`lost`) en el embudo «CRM OTRO»; durante 12 h la conversación está en modo bot dentro del equipo «4. FUERA DE HORARIO»; a las 12 h pasa a humano por reparto y a las 23 h se archiva con «Cerrar».
