# Módulo 1 - (PASO 6) Métodos de Pago

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=BBfGVz-dTKM |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 0:30 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 25 segmentos del subtítulo crudo, fusionados en 1 bloque; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Audio escaso (unas 75 palabras). Subtítulos automáticos. El audio no nombra la plataforma. Fecha sin dato |

## Qué explica (según el audio)
- **[00:00-00:08] Contraentrega**: «Por default tenemos contraentrega»; si no se usa, se puede desactivar.
- **[00:08-00:22] Cuentas**: se pueden agregar cuentas, por ejemplo bancarias, con nombre del banco y número de cuenta; «Podemos agregar múltiples métodos de pago».
- **[00:22-00:27] Uso por el bot**: el bot «va a saber qué métodos de pago a ofrecer cuando sea necesario» (cita parcial).

## Pendiente de revisión visual
La sección de pagos, el interruptor de contraentrega y los tipos de cuenta disponibles además de la bancaria.

## Relación con la documentación
No contrastado: en `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md` y las síntesis no hay artículos sobre métodos de pago del bot; la única mención de «método de pago» en las síntesis es un problema de pago en Meta, otro tema.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Comprobar que los métodos que ofrece el bot en conversaciones coinciden con los configurados y que la contraentrega está desactivada si el negocio no la usa.
- Tratar los números de cuenta como datos sensibles en informes.
- Nada de esto está comprobado en una cuenta real.
