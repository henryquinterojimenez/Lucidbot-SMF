# Flujo «FLUJO ASESOR» (Mi Futuro v3 / DIVISION)

- **Id**: 1778200476008 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-08-09 · **Nodos**: 3
- **Lo inicia**: ningún flujo directamente; se espera que lo dispare la función de IA ASESOR (ver `../recursos.md`).
- **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Send Message #1 (1778579507619) — primero del arreglo | Mensaje | «Uno de nuestros asesores se conectara contigo brevemente» | → Actions #1 (…46) |
| Actions #1 (177820113646) | Acciones | Pipelines «Add contact to pipeline»: embudo 207329 («CRM OTRO»), etapa 5, estado `open`, título «Asesor» · Transferir a humano (notifica) | → Actions #1 (…47) |
| Actions #1 (177820113647) | Acciones | Round Robin entre 8 administradores (los mismos ids que en FUERA DE HORARIO y VACANTES), reasignar si no hay respuesta en 60 | — |

Interpretación: quejas, reclamos, proveedores, «info», ubicación de sedes y todo lo ambiguo acaban aquí: un mensaje fijo, tarjeta «Asesor» en «CRM OTRO» y reparto entre 8 personas, **sin distinguir sede ni motivo**.
