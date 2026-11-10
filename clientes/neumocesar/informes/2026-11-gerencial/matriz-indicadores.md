# Matriz de indicadores: Neumocesar (estado al 2026-11-10, antes de cualquier lectura)

Definiciones y reglas: `metodologia.md`. **Ningún indicador está calculado.** El estado indica qué fuente podría darlo según el conocimiento común, que todavía no está comprobado en esta cuenta.

**Fuentes candidatas:**
- **PA:** Analíticas del panel. Documentadas en la ayuda oficial (R1-20): rango de fechas personalizado, cantidad de contactos, contactos nuevos, mensajes enviados por el bot y por humanos, y contactos por canal y por país. **No se sabe** si exporta ni cuánto historial guarda.
- **API-R:** `GET /inbox/admins/replies`. Da tiempos de respuesta humana por asesor, con marcas «en horario». Necesita token (se genera en Ajustes) y el `admin_id` de cada asesor.
- **EXP:** exportaciones del panel (contactos o conversaciones). **Por identificar** en la cuenta.
- **ERR:** Registro de errores de Flujos. Solo en el panel; no se sabe si es exportable ni su retención.
- **CFG:** configuración observada (flujos, disparadores, IA, horario dictado por Henry).

**Estados:**
- **Pendiente de fuente:** hay una fuente candidata; falta leerla.
- **Condicionado:** solo si la fuente trae el evento.
- **Probablemente no disponible:** ninguna fuente documentada lo da; se dirá qué registro lo permitiría.

| ID | Indicador | Unidad | Fórmula / regla | Fuente candidata | Estado | Registro que lo permitiría si falta |
|---|---|---|---|---|---|---|
| V01 | Conversaciones iniciadas | conversación | Conversaciones con primer evento en el mes | EXP | Pendiente de fuente | Exportación con id de conversación y fecha |
| V02 | Contactos únicos atendidos | contacto | Contactos distintos con ≥1 entrante en el mes | PA, EXP | Pendiente de fuente | — |
| V03 | Contactos nuevos / recurrentes | contacto | Primer evento en el mes / con eventos anteriores | PA (nuevos), EXP | Pendiente de fuente | Fecha de creación del contacto |
| V04 | Mensajes entrantes | mensaje | Entrantes en el mes | EXP | Condicionado | Exportación por mensaje con emisor |
| V05 | Mensajes salientes del bot / de asesores | mensaje | Salientes por tipo de emisor | PA | Pendiente de fuente | — |
| V06 | Distribución por canal | contacto / conversación | Por canal, sin mezclar unidades | PA, EXP | Pendiente de fuente | — |
| V07 | Días y horas de mayor demanda | mensaje entrante | Matriz día × hora (Bogotá) | EXP | Condicionado | Marca de tiempo por mensaje entrante |
| V08 | Solicitudes dentro / fuera de horario | mensaje entrante | Según `horario.json` confirmado | EXP + CFG; API-R (solo respondidas por humanos) | Condicionado | Horario confirmado por Henry |
| V09 | Variación mensual y promedio diario | según indicador base | Ver metodología §4 | Derivado | Depende de V01-V05 | — |
| A01 | Conversaciones sin respuesta | conversación | Entrante sin ningún saliente posterior | EXP | Condicionado | Eventos por mensaje |
| A02 | Tiempo hasta primera respuesta del bot | segundos | Primer saliente_bot − primer entrante | EXP | Condicionado | Eventos por mensaje con emisor |
| A03 | Tiempo hasta primera respuesta humana | segundos | Primer saliente_humano − primer entrante | API-R (por mensaje del contacto), EXP | Pendiente de fuente | — |
| A04 | Derivación → respuesta humana | segundos | Ver metodología §4 | EXP | Probablemente no disponible | Evento de derivación con fecha (acción «Transferir a humano» o etiqueta fechada) |
| A05 | Asignación → respuesta humana | segundos | Ver metodología §4 | EXP | Probablemente no disponible | Evento de asignación con fecha |
| A06 | Mediana, promedio, p90 de A02-A05 | segundos | Rango más cercano | Derivado | Depende | — |
| A07 | Distribución de esperas por intervalos | conversación | 7 intervalos fijos | Derivado | Depende | — |
| A08 | Pendientes al corte y antigüedad | conversación | Último mensaje entrante sin respuesta | EXP (estado actual de la bandeja, solo contadores) | Pendiente de fuente | — |
| A09 | Tiempo hasta cierre | segundos | Solo con evento de cierre | EXP | Probablemente no disponible | Evento de cierre fechado |
| R01 | Solo bot / solo humanos / mixtas | conversación | Metodología §4 | EXP | Condicionado | Emisor por mensaje |
| R02 | Derivaciones a asesores | evento | Recuento de `derivacion` | EXP, CFG | Probablemente no disponible | Etiqueta o campo fechado puesto por el flujo de transferencia |
| R03 | Conversaciones reabiertas | conversación | Recuento de `reapertura` | EXP | Probablemente no disponible | Evento de reapertura |
| R04 | Cierres automáticos / manuales | evento | Por tipo | EXP | Probablemente no disponible | Evento de cierre con origen |
| R05 | Resueltas / no resueltas | conversación | Solo con evidencia explícita | — | Probablemente no disponible | Campo «resuelto» que alguien marque; «archivada» no cuenta |
| R06 | Citas solicitadas / confirmadas / reprogramadas / canceladas | evento | Solo con registro del evento | CFG (integración de agenda), EXP | Probablemente no disponible | Registro del sistema de agenda o campos fechados por el flujo |
| R07 | Errores y mensajes no soportados | evento | Recuento por tipo | ERR | Pendiente de fuente | — |
| R08 | Satisfacción | respuesta | Respuestas a encuesta / encuestas enviadas | CFG, EXP | Probablemente no disponible | Flujo de encuesta con campo de respuesta |
| E01 | Volumen atendido por equipo | conversación | Por equipo asignado | EXP | Probablemente no disponible | Asignación a equipo fechada |
| E02 | Carga y tiempos por asesor (seudónimo) | respuesta | n y estadísticos por `a-NN` | API-R | Pendiente de fuente | — |
| E03 | Derivaciones pendientes y cobertura por horario | conversación / hora | Pendientes con derivación; respuestas por hora | API-R, EXP | Condicionado | — |
| C01 | Conciliación con el panel | — | Diferencia por mes e indicador | PA | Pendiente de fuente | — |
