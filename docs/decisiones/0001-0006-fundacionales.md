# Decisiones fundacionales — 2026-10-23

## 0001 · AGENTS.md como fuente única
**Contexto**: dos motores (Claude hoy, Codex futuro) y riesgo de reglas duplicadas que divergen.
**Decisión**: reglas comunes solo en `AGENTS.md`; `CLAUDE.md` lo importa con `@AGENTS.md` y añade solo lo específico de Claude. Claude Code ≥ 2.1.277 también lee AGENTS.md de forma nativa; se mantiene el import por compatibilidad.
**Consecuencia**: cambiar una regla = editar un archivo.

## 0002 · Límites en código
**Contexto**: los prompts no son barrera de seguridad; el contenido externo puede intentar manipular agentes.
**Decisión**: toda operación externa pasa por `herramientas/botops/politica.py` (lista blanca), con aislamiento por cliente, redacción de secretos y guardia SIESA sin SQL libre. El hook de Claude es una capa adicional.
**Consecuencia**: cada conector nuevo requiere pruebas que demuestren el bloqueo.

## 0003 · Etapa global nivel 2
**Decisión**: `ETAPA_NIVEL_MAXIMO = 2`. Ningún cliente puede publicar, enviar ni escribir externamente aunque su política diga 3.
**Para cambiarla**: nueva decisión aceptada por el responsable de TICDS + edición manual.

## 0004 · Biblioteca estándar
**Decisión**: Python 3 sin dependencias (JSON en lugar de YAML). Menos superficie y fácil de ejecutar en Windows.

## 0005 · Monitoreo en n8n (propuesta)
**Contexto**: skills y subagentes solo existen con una sesión abierta; la API no ofrece webhooks ni lectura de historial (`conocimiento/lucidbot/capacidades.md`).
**Propuesta**: captura persistente en n8n alimentada por flujos de LucidBot (solicitudes externas). Claude analiza lo capturado.
**Pendiente**: confirmar hospedaje de n8n y viabilidad en la cuenta.

## 0006 · Codex desactivado
**Decisión**: documentado en `motores/codex/README.md`; nada depende de él.
