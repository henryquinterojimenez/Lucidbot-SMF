# 0010 · Arquitectura en tres entornos e IA interactiva frente a IA de automatizaciones

**Fecha**: 2026-10-23 · **Estado**: aceptada como diseño (nada instalado ni conectado) · **Origen**: entrevista E8 · **Diagrama y reglas**: `docs/arquitectura.md` → "Despliegue en tres entornos"

## Decisión
1. **Computador de Henry**: Claude Code para desarrollo, investigación, pruebas y revisión de propuestas. No hace falta para que el monitoreo funcione.
2. **Entorno de operación de TICDS**: monitoreo y automatizaciones permanentes, aislado del n8n de producción actual. Su ubicación queda pendiente hasta revisar los recursos del VPS y las opciones de aislamiento.
3. **Servidor de Mi Futuro**: solo el conector local mínimo para SIESA y recursos internos, con autorización previa del cliente. Al principio es de solo lectura y no expone la base de datos a Internet.
4. El servicio que ejecuta cada cambio real **verifica la aprobación** (ADR 0007) antes de actuar.

## IA: uso interactivo frente a automatizaciones (verificado 2026-10-23)
| Hecho | Fuente | Estado |
|---|---|---|
| Pro y Max admiten iniciar sesión en Claude Code con la cuenta de claude.ai. Los límites de uso se comparten entre Claude y Claude Code, con un límite cada 5 horas y otro semanal | https://code.claude.com/docs/en/authentication.md ; https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan | Leída |
| `claude setup-token` genera un token OAuth válido por un año para CI o scripts. Usa la suscripción (Pro, Max, Team o Enterprise) y solo sirve para pedir respuestas al modelo | authentication.md, "Generate a long-lived token" | Leída |
| Agent SDK: "Unless previously approved, Anthropic does not allow third party developers to offer claude.ai login or rate limits for their products, including agents built on the Claude Agent SDK". Recomienda autenticarse con clave de API. Se rige por los Commercial Terms | https://code.claude.com/docs/en/agent-sdk/overview.md | Leída |
| Si `ANTHROPIC_API_KEY` está definida, Claude Code la usa y cobra por la API en lugar de la suscripción (en modo `-p` la usa siempre) | authentication.md; artículo de soporte | Leída |
| Max incluye créditos de API mensuales que **no** se pueden usar en Claude Code ni en las apps | artículo de soporte | Leída. Cuántos créditos son y si sirven para las automatizaciones: **por comprobar** |
| La política que limita el inicio de sesión con suscripción al "uso individual ordinario" | Solo fuente secundaria | **No comprobado** en una página oficial |
| Precio de la API (USD por millón de tokens, entrada/salida): Opus 5.5 $4/$20 · Sonnet 5.5 $2/$10 · Haiku 5.5 $0.10/$0.50 (hasta 100k tokens). Batch: −50 %. Lecturas de caché en Opus y Sonnet 5.5: 0,05× el precio de entrada | https://platform.claude.com/docs/en/about-claude/pricing (consultado 2026-10-23) | Leída |

**Conclusión de diseño (conservadora)**:
- **Uso interactivo**: Henry, en su computador, con su sesión de Max.
- **Automatizaciones permanentes**: **clave de API de la Consola de Claude**, de una organización o espacio de trabajo de TICDS, con límite de gasto. **No** se usa el token de Max (`setup-token`) en servidores ni en servicios permanentes mientras las condiciones oficiales no lo permitan expresamente para este uso.
- El `.env` del computador de Henry **no** incluye `ANTHROPIC_API_KEY`, para no cambiar sin querer la facturación de Claude Code.

## Pendiente
- Ubicación y aislamiento del entorno 2 (P25).
- Diseño del conector de Mi Futuro: conexión saliente, TLS, solo lectura (P26; depende de U6 y U17).
- Cuenta en la Consola, presupuesto mensual y créditos de API de Max (U19).
- Confirmar en las condiciones oficiales el uso de la suscripción fuera del uso interactivo (P27).
