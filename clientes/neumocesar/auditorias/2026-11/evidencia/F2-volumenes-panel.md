# F2 · Volúmenes mensuales del panel — Neumocesar, 2026-08-01 a 2026-10-31

**Naturaleza:** cifras de Analíticas del panel, exportadas el 2026-11-10. Son de **contraste**, no resultados (especificación §3.4): la definición de cada contador de la plataforma no está documentada. Los resultados saldrán del censo por mensaje.

**Reproducir** (desde `herramientas/`):
`python -m botops.volumenes_panel ../../neumocesar/fuentes/panel-2026-11-10 --desde 2026-08-01 --hasta 2026-10-31`
Salida guardada en `DESARROLLOS_IA/neumocesar/entregables/neu-volumenes-panel-2026-08_2026-10.json`. Código y pruebas: `herramientas/botops/volumenes_panel.py`, `pruebas/test_volumenes_panel.py`.

## Sumas por mes (recuentos diarios sumados)

| Contador del panel | Ago 2026 | Sep 2026 | Oct 2026 | Total |
|---|---|---|---|---|
| Contactos nuevos | 852 | 1.004 | 1.244 | 3.100 |
| Movidas a humano | 738 ¹ | 2.728 | 456 | 3.922 |
| Movidas a bot | 740 ¹ | 2.730 | 510 | 3.980 |
| Asignadas | 746 ¹ | 2.607 | 436 | 3.789 |
| En seguimiento | 666 ¹ | 2.337 | 443 | 3.446 |
| Archivadas | 1.174 ¹ | 4.210 | 5.021 | 10.405 |

¹ **Agosto parcial:** el primer día con valor distinto de cero es el 2026-08-24 en los cinco contadores de eventos. Del 1 al 23 de agosto no hay dato (no es cero).

Bloqueadas: sin dato en todo el periodo (la exportación está siempre en cero).

## Lectura

- **Hecho:** los contactos nuevos crecen cada mes (852 → 1.004 → 1.244; +46 % de agosto a octubre, (1.244 − 852) / 852).
- **Hecho:** entre septiembre y octubre las movidas a humano bajan de 2.728 a 456 (−83 %) y las asignadas de 2.607 a 436 (−83 %), mientras las archivadas suben de 4.210 a 5.021.
- **Hipótesis (sin comprobar):** un cambio de configuración a comienzos de octubre redujo las transferencias; la función de IA `CIERRE` se creó el 2026-10-02 (`config/INVENTARIO.md` §3). No hay evidencia de causalidad: se comprueba con los flujos (F1) y con el censo por mensaje.

## Lo que estas exportaciones no dan

- **Mensajes de bot y de humano por mes, y por administrador o equipo:** los archivos `messages_by_human_bot.csv`, `messages_by_admins.csv`, `assigned_by_admins.csv` y `unique_contacts_by_admins.csv` traen un solo total para todo el rango exportado, no para el periodo auditado. Hace falta volver a exportarlos con el filtro de fechas de cada mes, o medirlos con el censo.
- **Corte de bandeja con fecha y hora** (abiertas, sin asignar, sin responder, no leídas, en seguimiento): no hay exportación; se toma al ejecutar la vía B.
- **Series no sumables:** `contacts_per_day.csv` es un saldo acumulado de contactos y `response_time_per_day.csv` son promedios diarios del panel; la suma mensual que produce la herramienta para ellas no tiene significado y no se usa.
