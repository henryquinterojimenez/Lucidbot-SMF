# Crea tu cuenta en X y conecta la API a LucidBot (paso a paso) 🔑⚡

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=HF5ARxQqifo |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2025-10-16 · 3:51 |
| Tarea | T-20261028-12 (ronda R-20261028-06) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 180 segmentos del subtítulo crudo, fusionados en 5 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos. «X» parece ser xAI (interpretación): el audio dice «accounts.ex.ai», «XI» y «XDI». La plataforma sale como «los bot» y «losbot». Los importes salen incompletos («desde $.», «los $ que tengo»). Las condiciones de cobro de xAI son las que describe el presentador y pueden haber cambiado |

## Qué explica (según el audio)
- **[00:00-00:24] Crear la cuenta**: se entra en «accounts.ex.ai» (dejan el enlace, paráfrasis), se ingresa con Google, se elige el correo y se continúa hasta el panel.
- **[00:24-00:42] Consola**: desde la foto de perfil se va a «go to console», donde está el administrador del panel (paráfrasis).
- **[00:42-01:25] Recarga obligatoria**: antes de crear la clave hay que ir a Billing y «hacer una recarga para poder activar las APIs» (cita parcial). Recomienda «por ahí de 20»; en el ejemplo recarga «$5» tras añadir la tarjeta y dice que se puede recargar 10 o 20 según el consumo (paráfrasis).
- **[01:25-02:00] Diferencia con OpenAI y límite**: «este servicio es un poco diferente al de Open AI» (cita parcial); en la fecha de corte se cobra todo lo consumido. Tras la recarga se activa el límite, que asigna el sistema según la antigüedad de la cuenta y el consumo; en su caso, 25 (paráfrasis).
- **[02:00-03:07] Crédito**: primero se gasta el saldo recargado y luego el crédito de 25; el saldo pendiente aparece como próxima factura y se cobra al cierre del periodo («en 17 días» en su caso). Ejemplo: si gastó 15 de los 25, eso le cobran (paráfrasis).
- **[03:07-03:28] Crear la clave**: ir a «AP Kiss» (probablemente API Keys; interpretación), crear la clave con un nombre y copiarla (paráfrasis).
- **[03:28-03:51] Conectar en la plataforma**: «ajustes, integraciones, XDI, conectar», pegar la clave y continuar. Advierte: «tenemos que apagar respuestas automáticas con IA para que no vayan a afectar todos los flujos que tenemos».

## Pendiente de revisión visual
Las pantallas de la consola de xAI (Billing, límite, API Keys) y de la integración en LucidBot (nombre exacto de la tarjeta de xAI, campos, botón conectar). Dónde está el interruptor de respuestas automáticas con IA y qué efecto tiene. Si se elige un modelo: el audio no lo dice.

## Relación con la documentación
- **No hay artículo de ayuda sobre xAI** en `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md` ni en las síntesis. Solo consta que el sitio principal (R1-01, Leída) cita xAI entre los modelos, y que Skool anuncia Grok como modelo (cobertura 2026-10-25, punto 11 de dudas). El procedimiento de este video queda **No contrastado** con un artículo propio.
- Patrón análogo: R2-52 (9534417 *Integrar Google Gemini*, Leída) y R2-53 (9534479 *Integración Claude*, Leída) describen pegar en LucidBot una clave del proveedor; R2-57 (8899248 *Mejora el servicio al cliente con OpenAI ChatGPT*, Leída) sitúa la clave de OpenAI en Configuración > Integraciones > OpenAI. Coincide con la ruta «ajustes, integraciones» del audio (cita parcial).
- Apagar las respuestas automáticas con IA: el artículo 9816548 *Cómo instalar la plantilla de MasterShop - Asistente de Ventas IA* (Leída) pide desactivar las *respuestas automatizadas* para que mande el flujo por defecto, y la cobertura indica que ese ajuste está en Integraciones > OpenAI ChatGPT. Es una advertencia parecida, pero la **equivalencia no está confirmada** con el interruptor del video.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Inventariar si un bot usa xAI además de OpenAI u otro proveedor, quién creó la clave y quién paga la cuenta; el crédito pospagado descrito puede generar cobros al cierre del periodo que el cliente no espera.
- Comprobar si las respuestas automáticas con IA están apagadas cuando hay flujos que deben mandar, para evitar respuestas en conflicto.
- Tratar la clave como secreto: nunca en informes ni en Git.
- Nada de esto está comprobado en una cuenta real.
