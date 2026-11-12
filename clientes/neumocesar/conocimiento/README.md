# Conocimiento específico de Neumocesar

Solo lo propio de este cliente (configuración observada, vocabulario, servicios), con fuente, fecha y estado (*Localizada · Leída · Parcialmente revisada · Pendiente de acceso · Capacidad comprobada*).

- El conocimiento de plataforma (LucidBot u otra) va en `conocimiento/` común y se consulta desde allí; no se copia aquí.
- Lo reutilizable que se aprenda aquí pasa a lo común solo anonimizado (regla 1 de `AGENTS.md`).
- Sin datos de pacientes ni datos personales.

## Rutas del panel observadas (2026-11-12, estado: Leída)

Todas con `acc=1638151`. Se llegó a cada una por el menú lateral la primera vez; después se navega de forma explícita.

| Ruta | Qué muestra |
|---|---|
| `/en/dashboard` | Reportes |
| `/en/flows` y `/en/flows?folder=<id>` | Lista de flujos y carpetas (estado, bandeja de entrada, fecha de modificación) |
| `/en/flow?id=<id del flujo>` | Editor del flujo. Solo lectura: sin arrastrar, escribir ni publicar |
| `/en/ai` | Centro de IA: agentes y herramientas |
| `/en/agent?id=<id>` | Formulario del agente (tiene botón Guardar: solo mirar) |

Carpetas: NeumocesarV2 (81554) con DIVISION (342085), MANUAL (323424) y USERS (95122); Flujos Automaticos (259800); Kiara · Recordatorios (627288); new (747330).

Lo observado está en `../auditorias/2026-11/config/LECTURA-PANEL-2026-11-12.md`.
