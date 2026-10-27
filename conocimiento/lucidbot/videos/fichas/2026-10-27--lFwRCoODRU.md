# Cómo conectar Google sheets

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=-lFwRCoODRU |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-08-12 · 2:00 |
| Tarea | T-20261027-05 (ronda R-20261027-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 91 segmentos del subtítulo crudo, fusionados en 3 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos, sin puntuación y con errores («Haz cli en el botón de conar», cita parcial). Al inicio el nombre de la plataforma sale deformado («a través debot y Google», cita parcial); al final sale como «lucid Bot». La última frase termina en «eficientemente y» en el segundo 01:59, al final del video. Narración tipo guía de clics: casi todo depende de lo que se ve en pantalla. Contenido de agosto de 2024 |

## Qué explica (según el audio)
- **[00:00-00:31] Conexión de la cuenta**: entrar en ajustes, «dirígete a la opción de integraciones», «Busca la sección de Google sheets», pulsar el botón de conectar (el subtítulo dice «conar») y «selecciona la opción de permitir» (paráfrasis con citas parciales).
- **[00:31-00:48] Alta de la hoja**: volver a Google Sheets, «selecciona la opción de gestionar», pulsar Añadir y «rellena los campos con los datos necesarios»; en «nombre de hoja y enlace» se selecciona y copia el enlace y se pulsa continuar (pegarlo en el campo es una interpretación) (paráfrasis con citas parciales).
- **[00:51-01:12] Flujo nuevo**: «selecciona la opción de flujos de trabajo», añadir y nombrar el flujo, y en el paso inicial añadir contenido (paráfrasis con citas parciales).
- **[01:12-01:36] Acción de hoja**: en acciones, «selecciona la opción de hojas de Google», luego «selecciona la hoja que has creado anteriormente», en datos «selecciona la opción de hoja uno» y asigna campos personalizados, en el ejemplo «nombre y teléfono» (cita parcial).
- **[01:36-01:55] Prueba**: guardar, «publica los cambios realizados», enviar el flujo y comprobar que «la información Se paso a la hoja de cálculo» (cita parcial).
- **[01:55-02:00] Cierre**: resumen («este guía detalla los pasos en lucid Bot para conectar Google sheets», cita parcial).

## Pendiente de revisión visual
Dónde están exactamente ajustes, integraciones y la sección de Google Sheets; qué pide la pantalla de permisos de Google; qué «campos» hay que rellenar al añadir la hoja, aparte del nombre y el enlace; qué operaciones ofrece la acción «hojas de Google» (el audio solo muestra el envío de datos a la hoja; no dice si hay otras como consultar o actualizar); cómo se asignan los campos personalizados a las columnas; qué significa «hoja uno» (interpretación: la pestaña de la hoja de cálculo, no confirmado).

## Relación con la documentación
- No se encontró en `cobertura-2026-10-25.md`, `cobertura-2026-10-27.md` ni en las síntesis un artículo de ayuda con el mismo título ni uno que describa la conexión de Google Sheets y la acción de flujo que escribe en la hoja. Según la síntesis de flujos, Google Sheets solo aparece en lo leído como fuente de opciones dinámicas [R2-06]; el video añade un uso (enviar datos a la hoja) que no está en lo leído. **No contrastado** en ese punto.
- Relacionados (otro uso de Google Sheets): R2-06 (8899797) «Opciones de múltiple elección dinámicas» (Leída) y 8903193 «Opciones dinámicas de selección múltiple» (Leída): opciones a partir de una API o de Google Sheets; 8908472 «Creando una Galería Dinámica desde cualquier Hoja de Google» (Leída).
- 10570871 «Crear una aplicación Marcablanca para Google Login, Google Sheets y Google Calendar» (Parcial → Leída en `cobertura-2026-10-27.md`): aplicación propia de Google Cloud con alcances de hojas, para marca blanca. El video no habla de marca blanca.
- R1-13 (9000632) «Errores comunes» (Leída, capturas no vistas): el error de Google Sheets `invalid_grant` se resuelve reconectando la integración. El video no trata errores.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Inventariar en cada bot qué flujos escriben en hojas de Google, a qué hoja y con qué campos personalizados, y si esos datos incluyen información personal (el ejemplo del audio usa nombre y teléfono).
- Comprobar quién conectó la cuenta de Google y si la integración sigue activa (relación con el error `invalid_grant` de R1-13).
- Nada de esto está comprobado en una cuenta real.
