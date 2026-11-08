# Módulo 8 - Lucid Voice

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=WaxTeWlzZbQ |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 5:26 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 201 segmentos del subtítulo crudo, fusionados en 7 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos: el producto sale como «Lucit Voice» o «Lucy Voice», Lucid Sales como «Lucit Sales» o «usit sales», y la dirección de registro como «voice.bot.com», que puede estar mal transcrita. El precio de los créditos sale como «Valen $8,000 créditos», frase incompleta o mal transcrita. El audio no dice la fecha del contenido |

## Qué explica (según el audio)
- **[00:00-00:47] Objetivo y registro**: crear una cuenta en Lucid Voice, clonar una voz e integrarla con Lucid Sales para la plantilla de e-commerce. El registro pide nombre de la empresa, nombre completo, teléfono, correo y contraseña (paráfrasis).
- **[00:47-01:33] Clonar voz**: se sube uno o varios audios; el límite es que el peso total no supere «los 20 MB o» (cita parcial) los 5 minutos de grabación. El audio dice que con 5 minutos basta para una voz natural (paráfrasis). También hay voces públicas.
- **[01:33-03:06] Configurar la voz**: dos modelos, Flash («consume 0.6 créditos por caracter») y Pro («un crédito por caracter»); recomienda «el 2.5, que es el modelo más moderno hasta el momento» (cita parcial). Se puede ajustar emoción, acceso público, velocidad, volumen, tono, frecuencia de muestreo, tasa de bits y canales (paráfrasis).
- **[03:06-03:53] Voces públicas y crear audio**: se pueden usar voces públicas y generar audios, útiles para los mensajes iniciales de Lucid Sales; el audio generado se descarga para subirlo luego a Lucid Sales (paráfrasis).
- **[03:53-04:38] Uso y créditos**: hay una vista de uso, créditos usados e historial de pagos; los créditos se compran y, según el audio, «hasta que no se les acabe no se les va a cobrar más» (cita parcial).
- **[04:38-05:20] Integración**: se copia una clave (el audio dice «Esta es la piqu de ustedes»; interpretación: probablemente API key), se pega en Lucid Sales en «ajustes, integraciones, lucit voice» (cita parcial), se copia el Voice ID de la voz elegida y se pulsa conectar (paráfrasis).

## Pendiente de revisión visual
La dirección real del registro, los nombres exactos de los menús (clonar voz, configurar, voces públicas, crear audio), los valores por defecto de la configuración, el precio real de los créditos y dónde está en Lucid Sales la pantalla de integración con Lucid Voice.

## Relación con la documentación
- R2-38, artículo 11828347 «Integración - Lucid Voice» (Parcialmente revisada; según la cobertura del 2026-10-27, solo encabezados: Registro, Recarga, Clonar voz, Integrar, Instalador, Agregar voz a flujos, y 6 videos). Los temas del audio coinciden con Registro, Recarga, Clonar voz e Integrar. El audio no habla del Instalador ni de agregar la voz a flujos. Este video no figura entre los 6 videos incrustados en ese artículo.
- La síntesis (R2-38) y el artículo 10908252 (Leída) hablan de un costo de 44 USD; el audio habla solo de créditos y no menciona esa cifra.
- La integración del audio es con Lucid Sales, no con Ajustes > Integraciones de LucidBot; sin ver la interfaz no se puede afirmar si son la misma pantalla.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Inventariar dónde está guardada la clave de Lucid Voice (pantalla de integración de Lucid Sales) como secreto del cliente.
- Revisar el modelo de voz elegido y el consumo de créditos por carácter frente al volumen de mensajes de voz.
- Comprobar que las voces clonadas o públicas usadas tengan autorización de su dueño.
- Nada de esto está comprobado en una cuenta real.
