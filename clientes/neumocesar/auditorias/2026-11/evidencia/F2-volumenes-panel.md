# F2 · Volúmenes del panel — Neumocesar, 2026-08-01 a 2026-10-31, y estimación de la fecha de detención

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
- **Retirado (2026-11-12):** la hipótesis de que la función de IA `CIERRE` (creada el 2026-10-02) explicaba la caída. Henry informó que el bot fue detenido por la gerencia; la caída se contrasta primero con la fecha de detención (abajo).
- **Advertencia:** octubre mezcla cinco días con el bot activo y el resto con el bot detenido. La tabla mensual de arriba no sirve para comparar meses; los indicadores se separarán por tramo.

## Fecha de detención: ESTIMADA 2026-10-06

Las exportaciones **no traen mensajes del bot por día** (solo un total de todo el rango), así que la estimación usa los eventos diarios del panel. Serie alrededor del quiebre:

| Día | Movidas a bot | Movidas a humano | Asignadas | En seguimiento | Archivadas | Contactos nuevos |
|---|---|---|---|---|---|---|
| lun 2026-09-28 | 116 | 116 | 111 | 105 | 206 | 58 |
| mar 2026-09-29 | 136 | 136 | 133 | 124 | 208 | 47 |
| mié 2026-09-30 | 111 | 110 | 116 | 97 | 171 | 40 |
| jue 2026-10-01 | 117 | 116 | 117 | 107 | 173 | 45 |
| vie 2026-10-02 | 96 | 95 | 99 | 91 | 158 | 31 |
| sáb 2026-10-03 | 41 | 41 | 31 | 23 | 62 | 10 |
| dom 2026-10-04 | 0 | 0 | 0 | 0 | 3 | 0 |
| lun 2026-10-05 | 108 | 107 | 112 | 100 | 189 | 46 |
| **mar 2026-10-06** | **24** | **24** | **23** | **22** | 208 | 35 |
| mié 2026-10-07 | 2 | 3 | 0 | 0 | 203 | 41 |
| jue 2026-10-08 | 5 | 3 | 3 | 3 | 189 | 36 |
| vie 2026-10-09 | 5 | 3 | 4 | 2 | 142 | 39 |
| sáb 2026-10-10 | 1 | 0 | 0 | 1 | 37 | 11 |
| lun 2026-10-12 | 0 | 0 | 0 | 0 | 10 | 2 |
| mar 2026-10-13 | 7 | 14 | 4 | 3 | 265 | 57 |

- **Hecho:** en días hábiles de septiembre y hasta el lunes 5 de octubre hay entre 83 y 140 movidas a humano por día; el martes 6 hay 24 y desde el miércoles 7 hasta el 10 de noviembre el máximo diario es 25. Asignadas y en seguimiento caen el mismo día.
- **Hecho:** las archivadas no caen (entre 142 y 341 por día hábil después del 6 de octubre) y los contactos nuevos tampoco.
- **Indicio independiente:** existe un flujo llamado «Suspension» con identificador 1791293096855; leído como marca de tiempo en milisegundos da 2026-10-06 08:24 (Bogotá). Que el identificador sea la fecha de creación es una **inferencia** (`config/INVENTARIO.md` §10).
- **Estimación:** el bot dejó de transferir el **2026-10-06** en la mañana. Se confirma con el censo (último día con mensajes del bot en sesiones iniciadas por pacientes) o con la fecha que dé la gerencia.
- **Contraste con `CIERRE`:** del 2 al 5 de octubre, ya creada la función, los eventos siguen en su nivel habitual. La caída empieza cuatro días después. Si la función tuvo algún efecto es `POR VERIFICAR`.

## Lo que estas exportaciones no dan

- **Mensajes de bot y de humano por mes, y por administrador o equipo:** los archivos `messages_by_human_bot.csv`, `messages_by_admins.csv`, `assigned_by_admins.csv` y `unique_contacts_by_admins.csv` traen un solo total para todo el rango exportado, no para el periodo auditado. Hace falta volver a exportarlos con el filtro de fechas de cada mes, o medirlos con el censo.
- **Corte de bandeja con fecha y hora** (abiertas, sin asignar, sin responder, no leídas, en seguimiento): no hay exportación; se toma al ejecutar la vía B.
- **Series no sumables:** `contacts_per_day.csv` es un saldo acumulado de contactos y `response_time_per_day.csv` son promedios diarios del panel; la suma mensual que produce la herramienta para ellas no tiene significado y no se usa.
