# Añadir notas a un usuario en un flujo

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=RcSwddDqnI8 |
| Canal / fecha | Lucid Bot (@lucidbotco) · 2024-06-25 · 0:47 |
| Tarea | T-20261026-07 (ronda R-20261026-02) |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 39 segmentos del subtítulo crudo, fusionados en 1 bloque; en `estudio-videos/cache/`). El último segmento (00:44) es la frase de cierre. **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; sin puntuación. Contenido de junio de 2024 |

## Qué explica (según el audio)
- **[00:00-00:06] Objetivo**: añadir notas a un usuario dentro de un flujo (paráfrasis).
- **[00:06-00:20] Acción**: elegir acciones, entrar a la sección de bandeja de entrada, pulsar «Añadir notas» y seleccionar de nuevo «Añadir notas» (el audio repite la opción).
- **[00:20-00:38] Contenido de la nota**: se escribe la nota; el ejemplo del audio es «resumen de pedido producto». Se puede insertar el dato de un campo personalizado (ejemplo: «producto») dentro de la nota (paráfrasis).
- **[00:38-00:47] Cierre**: al terminar la nota se pulsa continuar y la configuración queda en el flujo (paráfrasis).

## Pendiente de revisión visual
Cómo se ve el selector de campos personalizados dentro de la nota, el botón exacto de confirmación (el audio dice «continuar»), y dónde aparece la nota en la ficha del contacto. El audio no menciona límite de caracteres ni si se pueden editar.

## Relación con la documentación
- R2-25, artículo 'Añadir notas a un usuario en un flujo' (solo Localizada en `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md`, no leída): mismo título que el video; no se puede contrastar su contenido.
- Artículo 9518760 'Como Agregar una nota a un contacto desde la bandeja de entrada' (Leída): notas por contacto, máximo 2000 caracteres, editables y eliminables. Cubre notas manuales en la bandeja; el video trata la acción automática en un flujo, así que la relación es parcial.
- Artículo 8900499 'Cómo agregar una nota a un contacto en la bandeja de entrada' (Leída): misma función manual. Relación parcial.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Buscar flujos que guarden notas con datos del cliente (ejemplo del audio: resumen de pedido) y comprobar que no se anoten datos sensibles ni que la nota quede vacía por un campo sin valor.
- Nada de esto está comprobado en una cuenta real.
