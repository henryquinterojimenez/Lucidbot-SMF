# HANDOFF – Auditoría NEU (cuenta 1638151)
Última actualización: 2026-11-12 03:00 (America/Bogota)

## Estado general
Fase activa: F1 y volúmenes de F2 · Modo: solo lectura · Vía de acceso: D (configuración), C (agregados del panel) y B (solo metadatos de mensajes, NEU-A02; **censo detenido hasta que Henry vea la prueba con un contacto**)
Periodo real auditado: 2026-08-01 a 2026-10-31 (aprobado por Henry el 2026-11-12; agosto parcial para asignación, transferencia y archivo, eventos desde el 2026-08-24)

Especificación: `docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md` · Variables: `VARIABLES.md`

## Completado
- F0 · 2026-11-12 · Carpeta creada en `clientes/neumocesar/auditorias/2026-11/` (se usa la carpeta existente `auditorias/`, no una nueva `auditoria/`, según §4 «adaptarse a los existentes»).
- F0 · 2026-11-12 · `.gitignore`: añadidos `**/data/` y `*.parquet` (ya estaban `.env` y `*.csv`, `*.xlsx`).
- F0 · 2026-11-12 · Prueba de higiene `pruebas/test_higiene_auditoria.py` (data/ versionada; celulares y documentos rotulados en archivos versionados, con salida enmascarada).
- F0 · 2026-11-12 · `VARIABLES.md` diligenciado; periodo determinado con las exportaciones agregadas por día.
- F0 · 2026-11-12 · `permitir neumocesar lectura_datos` → PERMITIDO; `envio_mensaje` → BLOQUEADO.
- F0 · 2026-11-12 · Vía D probada con una sola lectura: `GET /accounts/me` → HTTP 200, `page_id` 1638151. Variables del cliente listadas por nombre (`VARIABLES.md`).
- F0 · 2026-11-12 · Henry confirma: razón social NEUMOCESAR, sector salud (IPS), datos sensibles Sí, SLA NO EXISTE.

- **F0 aprobada por Henry el 2026-11-12.** Decisiones: periodo aprobado; vía B solo metadatos (`../../autorizaciones/2026-11-12-excepcion-via-b-metadatos.md`, NEU-A02); vía A descartada; F3 sin autorizar; NIT «SIN NIT»; sal `NEUMOCESAR_AUDIT_HMAC_SALT`; carpeta `auditorias/2026-11/`; puerta de higiene evaluada solo con archivos de neumocesar (prueba `test_puerta_por_cliente_auditado`) y coincidencias de otros clientes registradas como tarea en el `HANDOFF.md` de la raíz.

## En curso

## Bloqueos
- **Abrir una conversación en el panel la marca como leída** (bloqueo heredado del traspaso `tareas/traspasos/2026-11-10T131158-coorsistemas-T-20261110-01.md`). Cualquier vía para F3 tiene que evitarlo. Resuelve: Henry · desde 2026-11-10.
- **Trabajo previo:** existe un informe gerencial preliminar v3 (PDF, `DESARROLLOS_IA/neumocesar/entregables/`) sin validación independiente de sus cifras. Esta auditoría no reutiliza sus cifras como resultados; las recalcula.
- **Horario de atención:** `POR VERIFICAR` por instrucción de Henry (2026-11-12): está configurado en los flujos y se extrae en F1. Reportar: horario exacto (días, horas, zona), flujo y nodo o condición con su identificador, si hay más de un horario (equipo, sede, canal) o reglas de festivos, y qué hace el bot fuera de horario (mensaje, transferencia, equipo). **No usarlo en los cálculos de F2 hasta que Henry lo confirme.**
- **La vía D no entrega el contenido de los flujos:** `GET /accounts/flows` devuelve solo `id` y `name` (40 flujos en la descarga del 2026-11-10) y la especificación no tiene otra ruta de lectura de flujos. El horario no se puede extraer por la vía D; hace falta que Henry copie el flujo desde el panel o autorice leer el editor de flujos en modo observación. Resuelve: Henry · desde 2026-11-12.

## Decisiones
- 2026-11-12 · Henry pidió guardar los datos fuera del repositorio «en [ruta de la carpeta]», sin diligenciar la ruta: se mantiene la de NEU-A01 hasta que indique otra.
- 2026-11-12 · Los datos de la auditoría viven en `DESARROLLOS_IA/neumocesar/` (`fuentes/`, `minimizado/`, `entregables/`), fuera del repositorio, y no en `data/` dentro de él · motivo: lo exige NEU-A01 y es más restrictivo · descartada: `auditorias/2026-11/data/` (queda ignorada por `.gitignore` por si se usa).
- 2026-11-12 · `{{DATOS_SENSIBLES}}` = Sí (Henry): regla 5 completa; no se transcribe información clínica y las citas se recortan al mínimo.

## Cifras verificadas
- Ninguna. Solo conteos de contraste del panel para fijar el periodo (no son resultados): contactos nuevos ago 852, sep 1.004, oct 1.244; primer evento de asignación/transferencia/archivo 2026-08-24.

## Próximos pasos
1. Henry aprueba (o corrige) periodo, vía de acceso y tratamiento de datos.
2. F1: inventario de configuración a partir de `fuentes/api-2026-11-10/` (flujos, etiquetas, equipos, campos, funciones de IA, integraciones) más lo que Henry copie del panel; SHA-256 por archivo.
3. F2 con agregados del panel ya descargados; tiempos por mensaje solo con la vía autorizada.
