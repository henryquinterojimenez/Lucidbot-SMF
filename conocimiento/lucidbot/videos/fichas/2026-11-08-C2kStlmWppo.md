# Módulo 1 - (PASO 15) Reglas Adicionales para el Prompt

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=C2kStlmWppo |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 0:46 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 43 segmentos del subtítulo crudo, fusionados en 2 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos, audio breve. La palabra prompt sale como «prom» o «PROM». El audio no nombra la plataforma. Fecha sin dato |

## Qué explica (según el audio)
- **[00:00-00:15] Prompt base**: el prompt viene con reglas específicas que conviene «modificar con mucha cautela o no modificar o fallarán muchas integraciones para subir los pedidos a las plataformas» (cita parcial).
- **[00:15-00:35] Reglas adicionales**: se pueden agregar reglas que falten; ejemplos: «no se despachan pedidos al Amazonas» y no tener en cuenta un precio de otra página que mencione el cliente (cita parcial y paráfrasis).
- **[00:35-00:46] Peso de las reglas**: «estas reglas son bastante fuertes y el PROM las tomará muy en serio»; ponerlas con cautela; se pueden eliminar después (paráfrasis).

## Pendiente de revisión visual
El campo de reglas adicionales y si el prompt base es visible o editable desde esa pantalla.

## Relación con la documentación
- R2-64 «Cómo funciona el flujo del asistente principal» (Leída; `sintesis-flujos-integraciones-ia.md`): el flujo del asistente principal de las plantillas e-commerce encadena varias IA. Relación indirecta: habla de un asistente de plantilla, no de un campo de reglas adicionales.
- No hay artículo sobre «reglas adicionales» en `cobertura-2026-10-25.md` ni en `cobertura-2026-10-27.md`.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Revisar las reglas adicionales de cada bot: que no contradigan el prompt base ni rompan la subida de pedidos.
- Probar en sandbox las reglas restrictivas (zonas sin despacho, precios de terceros) con casos sintéticos.
- Nada de esto está comprobado en una cuenta real.
