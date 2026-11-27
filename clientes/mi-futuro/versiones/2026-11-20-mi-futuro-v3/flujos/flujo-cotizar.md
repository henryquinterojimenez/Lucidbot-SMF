# Flujo «FLUJO COTIZAR» (Mi Futuro v3 / DIVISION)

- **Id**: 1778200468055 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-12 · **Nodos**: 7
- **Lo inicia**: ningún flujo directamente; se espera la función de IA COTIZAR (ver `../recursos.md`).
- **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Send Message (177820121245) — primero | Mensaje | «En unos momentos alguien te ayudara con la consulta.» | → Actions #1 (…46) |
| Actions #1 (177820121246) | Acciones | Pipelines «Add contact to pipeline»: embudo 713045 («CRM VENTAS»), etapa 2, `open`, título «Oportunidad de compra {{Id_CRM}}», campo 237069 = `{{Sede}}` · Transferir a humano (notifica) | → Condition #1 |
| Condition #1 (177820121247) | Condición, 2 ramas | `Sede` contiene «Mercado» · `Sede` contiene «CEDI» | Mercado → …48 · CEDI → …49 · ninguna: sin salida |
| Actions #1 (177820121248) | Acciones | Round Robin sobre 1477 («2. MERCADO») | Éxito → …51 |
| Actions #1 (177820121249) | Acciones | Round Robin sobre 1714 («2. CEDI») | Éxito → …50 |
| Actions #1 (177820121251) | Acciones | Pipelines «Assign to admins» 1477 · Transferir a humano | — |
| Actions #1 (177820121250) | Acciones | Pipelines «Assign to admins» 1714 · Transferir a humano | — |

Interpretación: una cotización entra en el **mismo embudo y etapa** que una compra, con el mismo título; no hay nada que distinga «cotiza» de «compra», ni pregunta de sede, ni captura de lo que se quiere cotizar. Sin `Sede`, queda sin equipo.
