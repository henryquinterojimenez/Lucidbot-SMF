# Autorización NEU-A01: ampliación a reportes, métricas y exportaciones (Henry, 2026-11-10)

**Fuente:** mensaje de Henry en el chat del 2026-11-10 («Ampliación del encargo: informe gerencial en PDF de Neumocesar»). Propia de `neumocesar`; no se hereda de ningún otro cliente ni se extiende a ellos.

**Requisito previo que sigue vigente:** `clientes/neumocesar/politica.json` (nivel 1, `lectura_datos` permitida). Esta autorización amplía el **alcance** de la lectura; no sustituye a la política. Sin ella, `permitir` bloquea y no se lee nada.

## Autorizado
- Leer reportes y métricas operativas de la cuenta `acc=1638151` (panel o endpoints documentados).
- Obtener las exportaciones necesarias para el informe gerencial.
- Priorizar estadísticas agregadas y metadatos: identificadores seudonimizados, fechas, canal, estado, asignaciones y eventos de atención.
- Periodo principal 2025-11-01 a 2026-10-31; adicional noviembre de 2026 hasta la extracción (mes incompleto). Zona `America/Bogota`.

## No autorizado
- Cambios en el chatbot, envío de mensajes, marcar conversaciones como leídas.
- Historias clínicas, diagnósticos, resultados médicos, adjuntos.
- Abrir cuerpos de conversaciones para calcular métricas cuando basten los metadatos.
- Ajustes, perfil, Whitelabel; mostrar credenciales.
- Rutas no documentadas o inventadas.
- Publicar datos o archivos fuente en GitHub; push.

## Tratamiento
- Archivos fuente y exportaciones: **fuera de Git**, en `DESARROLLOS_IA/neumocesar/fuentes/`.
- Antes de que nada llegue al modelo: minimización local sin IA (seudónimos, sin nombres, teléfonos, documentos ni texto de mensajes) a `DESARROLLOS_IA/neumocesar/minimizado/`. Procedimiento en `informes/2026-11-gerencial/metodologia.md` §5.
- Entregables con cifras (PDF, CSV): `DESARROLLOS_IA/neumocesar/entregables/`, fuera de Git. En el repositorio solo van metodología, matriz y código, sin datos.
