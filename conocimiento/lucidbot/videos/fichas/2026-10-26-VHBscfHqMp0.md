# Integracion Claude

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=VHBscfHqMp0 |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-06-27 · 0:50 |
| Tarea | T-20261026-08 (ronda R-20261026-02) |
| Cobertura | **Transcripción leída en parte** (subtítulos automáticos en español, 33 segmentos del subtítulo crudo, fusionados en 1 bloque; en `estudio-videos/cache/`). El subtítulo termina en 00:44 de 00:50 y sin frase de cierre; pueden faltar los últimos segundos. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos con errores: Claude sale como «Cloud», Anthropic como «antropic» y la dirección como «console.com» (probablemente la consola de Anthropic; es interpretación). Sin puntuación. Contenido de junio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:15] Objetivo**: integrar Claude en Lucid Bot y configurar las claves de API necesarias en Anthropic (paráfrasis; el subtítulo dice «Cloud»).
- **[00:15-00:26] En Lucid Bot**: ir a la configuración, a la sección de integraciones, elegir la integración de Claude y conectarla (paráfrasis).
- **[00:26-00:44] Clave de API**: hay que ir al sitio del proveedor y crear una clave de API: entrar en «claves de Api», crear una nueva, nombrarla, crearla, copiarla, ingresarla en Lucid Bot y finalizar la configuración (paráfrasis).

## Pendiente de revisión visual
Dirección exacta del sitio donde se crea la clave, nombre real del botón de la integración en Lucid Bot, si se elige un modelo o se escribe una instrucción, y si hay un mensaje de conexión correcta. El audio no lo dice, y el final del video puede no estar transcrito.

## Relación con la documentación
- R2-53, artículo 9534479 'Integración Claude' (Leída; `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md`): mismo título que el video; según la síntesis, la integración usa una clave de console.anthropic.com. Coincide con lo que el subtítulo deforma como «console.com» (interpretación).
- La cobertura de 196 artículos no lo incluye: está en la síntesis de flujos e integraciones.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Comprobar en Ajustes > Integraciones si hay una integración de Claude conectada y, de ser así, qué clave usa y quién la creó.
- Revisar si el bot depende de más de un proveedor de IA y cuál responde en cada flujo.
- Nada de esto está comprobado en una cuenta real.
