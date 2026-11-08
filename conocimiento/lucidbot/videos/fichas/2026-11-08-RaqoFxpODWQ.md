# Modulo 1 (PASO 1) Instalación de la Plantilla de Lucid Sales con Lucid Bot

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=RaqoFxpODWQ |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 1:30 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 74 segmentos del subtítulo crudo, fusionados en 2 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos: «Lucit Sales», «Lucitbot», «panel.lucitbot.co/store/». Hay frases contradictorias o mal transcritas sobre el flujo de respaldo y la palabra «pagar» parece ser apagar. El audio no dice la fecha del contenido |

## Qué explica (según el audio)
- **[00:00-00:47] Instalar la plantilla**: se entra a «panel.lucitbot.co/store/» (la tienda de plantillas) y se instala «la de e-commerce B3 Pro Lucit Sales» (cita parcial), que enlaza Lucid Sales con LucidBot. Se pulsa install, se elige el bot (si hay varios, el correcto) y se pulsa instalar. Se comprueba en flujos que exista la carpeta «Lucit Sale B3 Pro» (paráfrasis con cita parcial).
- **[00:00-01:27] Flujo de respaldo**: en Ajustes, el flujo de respaldo debe quedar en el flujo principal de Sales. Si se tiene una versión anterior («el flujo principal e-commerce B2», cita parcial), se mantiene esa mientras se configura Lucid Sales y luego se cambia al de Lucid Sales (paráfrasis). La frase sobre la primera instalación es confusa: «simplemente dejen el flujo de los sales y tienen que cambiarlo» (cita parcial).
- **[00:47-01:27] Respuesta automática con IA**: hay que tenerla apagada; en «integraciones, open AI» (cita parcial) se desactiva «para que el flujo funcione de la mejor forma posible» (cita parcial).

## Pendiente de revisión visual
El nombre exacto de la plantilla en la tienda, el selector de bot, el nombre exacto del flujo de respaldo y del interruptor de respuesta automática con IA en Integraciones > OpenAI.

## Relación con la documentación
- 9816548 «Cómo instalar la plantilla de MasterShop - Asistente de Ventas IA» (Leída): pide desactivar las respuestas automatizadas para que mande el flujo por defecto. El audio pide lo mismo para la plantilla de Lucid Sales (apagar la respuesta automática con IA en Integraciones > OpenAI).
- R2-57, artículo 8899248 «Mejora el servicio al cliente con OpenAI ChatGPT» (Leída): según la síntesis, la opción global Respuesta predeterminada en Ajustes > Integraciones > OpenAI ChatGPT hace que OpenAI responda cada mensaje que no coincida con una respuesta automática. Interpretación: es probablemente la opción que el audio manda apagar, pero sin ver la interfaz no se puede confirmar.
- 10136038 «Instalar plantillas Dropi» (Leída): mismo patrón de instalar desde la tienda y verificar el bot de destino.
- La síntesis (R2-38) documenta que las plantillas de tienda se instalan por enlace del tipo `panel.lucidbot.co/store/template.php?id=…`; coherente con la ruta del audio.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- En un bot con Lucid Sales, comprobar qué flujo está como flujo de respaldo y si la respuesta automática con IA está apagada; si no, la IA global y la plantilla podrían competir.
- Comprobar que la plantilla esté instalada en el bot correcto cuando la cuenta tiene varios.
- Nada de esto está comprobado en una cuenta real.
