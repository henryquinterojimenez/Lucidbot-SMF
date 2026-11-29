# Registro de decisiones (ADR)

Formato: `NNNN-titulo.md` con Contexto · Decisión · Consecuencias · Estado (propuesta / aceptada / reemplazada). Fecha ISO.

| # | Decisión | Estado | Fecha |
|---|---|---|---|
| 0001 | Fuente única de reglas en AGENTS.md; CLAUDE.md la importa | aceptada | 2026-10-23 |
| 0002 | Límites aplicados en código (política, aislamiento, SIESA) además de prompts y hook | aceptada | 2026-10-23 |
| 0003 | Etapa global limitada a nivel 2 | aceptada | 2026-10-23 |
| 0004 | Python con biblioteca estándar; sin dependencias externas por ahora | aceptada | 2026-10-23 |
| 0005 | Monitoreo persistente en n8n, no en sesiones de Claude | propuesta | 2026-10-23 |
| 0006 | Codex como motor futuro desactivado | aceptada | 2026-10-23 |
| 0007 | Identidad, roles y aprobación humana verificable ligada a cliente + acción + versión, un solo uso | aceptada (mecanismo provisional: celular, por evaluar) | 2026-10-23 |
| 0008 | Repositorio privado `TIC-Digital-Services/TICDS-BotOps` en GitHub | aceptada (sin crear) | 2026-10-23 |
| 0009 | Secretos en `.env` por equipo; datos privados solo en el computador principal; proveedor de secretos intercambiable | aceptada | 2026-10-23 |
| 0010 | Tres entornos (computador · operación TICDS · conector Mi Futuro); IA interactiva con Max, automatizaciones con clave de API | aceptada (diseño) | 2026-10-23 |
| 0011 | Traspaso persistente automático + `/traspaso`, contrastado con Git al iniciar | aceptada (hooks activos y comprobados 2026-10-24) | 2026-10-23 |
| 0012 | Estudio de videos: texto, notas y capturas revisadas en Git; multimedia y Skool privado solo en caché local | aceptada | 2026-10-24 |
| 0013 | Órdenes en lenguaje natural; router sobre el director; autonomía local sin confirmar por duración; preguntar solo si falta información, hay ambigüedad, permisos o gasto | aceptada e implementada | 2026-10-24 |
| 0014 | Herramientas externas: ficha antes de instalar; aprobación de Henry por versión exacta; actualizaciones revisadas, sin automáticas; terceros evaluados por datos y cliente | aceptada | 2026-10-24 |
| 0015 | Supervisor de ejecución por rondas: cola persistente, límites en código, decisiones humanas agrupadas, aviso por ronda; entrevista suspendida | aceptada e implementada (correo sin mecanismo) | 2026-10-24 |
| 0016 | Aprobación humana verificable: firma ssh-keygen de Henry sobre cliente, acción y hash; vencimiento y nonce de un solo uso; el agente verifica pero no firma | propuesta, implementada en local sin integrar | 2026-10-28 |
| 0017 | Pruebas de P-2/P-3 en una carpeta de la cuenta real de Mi Futuro: recurso por carpeta en dos pasos, nunca la cuenta; autorización registrada, no barrera técnica | aceptada | 2026-11-04 |
| 0030 | Mi Futuro en nivel 3 con acceso completo a la cuenta 1207246; etapa global 3; difusión masiva bloqueada en el conector en cualquier nivel | aceptada y aplicada | 2026-11-29 |

Detalle en `0001-0006-fundacionales.md`.
