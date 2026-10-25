# Aviso a LucidBot: posible clave de API expuesta en la guía de Gemini (borrador)

- **Estado:** borrador para que Henry lo revise. **No se ha enviado.** Lo envía Henry, si lo aprueba, por el canal de soporte de LucidBot que prefiera.
- **Tarea:** T-20261024-30. **Decisión:** H9 (U11 en `tareas/registro.md`).
- **Fecha del borrador:** 2026-10-24.
- **Fuentes internas:** `conocimiento/lucidbot/fuentes.md` (advertencia 6) y `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md` (inventario R2-52 y sección 4, punto 7).
- **Qué no contiene:** el valor de la posible clave, capturas, datos de clientes ni otros secretos.

---

## Asunto propuesto

Posible clave de API visible en el artículo «Integrar Google Gemini» del centro de ayuda

## Cuerpo propuesto

> Hola, equipo de soporte de LucidBot:
>
> Les escribimos de TIC Digital Services para avisarles de algo que vimos en su centro de ayuda. Nos parece que conviene revisarlo.
>
> - **Artículo:** «Integrar Google Gemini»
> - **URL:** https://ayuda.lucidbot.co/es/articles/9534417-integrar-google-gemini
> - **Ubicación:** paso 10 de la guía.
> - **Qué observamos:** en ese paso aparece en texto plano una cadena con el formato de una clave de API de Google.
> - **Cuándo:** el 2026-10-23. Ese día el centro de ayuda no cargaba (fallaba la conexión segura), así que consultamos una copia pública del artículo en el archivo de Internet (Wayback Machine). Es posible que la versión publicada actualmente sea distinta.
>
> No hemos probado ni usado esa cadena, y no sabemos si es una clave activa o solo un ejemplo. Tampoco la reproducimos en este mensaje.
>
> Si la clave es real, les sugerimos revisarla, revocarla en Google Cloud o AI Studio y cambiarla en la guía por un marcador genérico, como `TU_CLAVE_DE_API`. Les recomendamos revisar también las copias archivadas públicas, porque el valor puede seguir visible ahí aunque se corrija el artículo.
>
> Quedamos atentos por si necesitan más detalles.
>
> Saludos,
> Henry Quintero
> TIC Digital Services

---

## Nota para Henry (no forma parte del mensaje)

**Lo que está verificado según el registro:**
- El artículo R2-52, «Integrar Google Gemini», y su URL constan en el inventario de `sintesis-flujos-integraciones-ia.md`. La fecha de consulta es el 2026-10-23 y el artículo figura como actualizado el 2024-06-27.
- La síntesis (sección 4, punto 7) dice que el **paso 10** muestra **en texto plano** una cadena con formato de clave de API de Google. No se registró el valor; tampoco se ha reproducido aquí.
- El 2026-10-23 el centro de ayuda en vivo falló en la conexión TLS. Todo el contenido de ayuda se leyó en copias de Wayback Machine, fechadas entre el 2026-03-05 y el 2026-06-13 según la columna de capturas de `sintesis-flujos-integraciones-ia.md`; la advertencia 1 de `fuentes.md` da el rango general de 2025-05 a 2026-06.

**Lo que no está verificado:**
- Si la clave está activa, revocada o es de ejemplo. No se probó, y no debe probarse.
- La fecha exacta de la copia archivada de R2-52. El inventario no la registra, solo el rango general.
- Si el artículo en vivo todavía la muestra.
- Si la cadena está solo en el texto o también en una imagen. El registro solo dice «texto plano».

**Antes de enviarlo:**
- Si el centro de ayuda ya carga, puede abrir la URL y ver si el paso 10 sigue mostrando la cadena. **No copie el valor.** Si ya no aparece, puede cambiar el mensaje para decir que la vio en una versión archivada y sugerir que revoquen la clave por si acaso, o puede decidir no enviarlo.
- Si conoce un canal de seguridad específico de LucidBot, úselo en vez del soporte general. No adjunte capturas.
- La firma y el tono son una propuesta. Ajústelos como quiera.

**Después de enviarlo:** registre en `tareas/registro.md` (U11) la fecha y el canal, y cierre H9.

## Registro de la decisión H9 (versión legible)
El registro original está en `tareas/supervisor/estado.json` → `decisiones.H9` y **no se modifica**: es una decisión ya respondida. Su título, motivo, recomendación y alternativas se guardaron con caracteres dañados, porque el CLI leía la entrada con la codificación de Windows. Ese fallo se corrigió en T-20261024-39. Lo que sigue es una transcripción legible del mismo registro, hecha el 2026-10-24 (T-20261024-44). Si hay diferencias, vale el original.

| Campo | Texto |
|---|---|
| Título | Avisar a LucidBot de la posible clave expuesta en su guía de Gemini (U11) |
| Motivo | Es una comunicación externa en nombre de TICDS; registrada como decisión tuya desde el 2026-10-23 |
| Recomendación | Avisar por su canal de soporte con un mensaje breve que no reproduzca la clave; lo redacto y tú lo envías |
| Alternativas | A: redacto el aviso y tú lo envías · B: no avisar · Pendiente |
| Respuesta registrada (2026-10-24 18:13) | preparar el borrador del aviso a LucidBot para que Henry lo revise y envíe, sin incluir ni probar la posible clave |

Estado: el borrador de arriba está **pendiente de que Henry lo revise y lo envíe**. El agente no lo envía.
