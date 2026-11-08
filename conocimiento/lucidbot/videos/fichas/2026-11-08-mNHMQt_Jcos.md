# Módulo 3 - (PASO 2) Edición de Productos y Reglas Específicas

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=mNHMQt_Jcos |
| Canal / fecha | Lucid Bot (@lucidbotco) · fecha sin dato · 1:07 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 63 segmentos del subtítulo crudo, fusionados en 2 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos; la frase sobre el obsequio está mal transcrita («Si usted sigue un obsequio en el catálogo»). El audio no nombra la plataforma. El audio no dice la fecha del contenido |

## Qué explica (según el audio)
- **[00:00-00:45] Reglas por producto**: tras crear el mensaje inicial, se pueden agregar reglas propias del producto, distintas de las de la configuración del bot, «que son reglas generales de toda la tienda» (cita parcial). Se entra a editar producto > reglas > nueva regla. Ejemplos: «se despachan máximo cinco unidades» y «ventas al por mayor desde una docena». «El bot va a intentar seguir estas reglas cuando se esté hablando específicamente de este producto.»
- **[00:00-00:45] Obsequios**: se puede escribir una regla de obsequio con el nombre del producto del catálogo para que se agregue al resumen de pedido (paráfrasis).
- **[00:45-01:03] Alcance**: sirven para corregir algo del bot que no guste; el bot intentará cumplirlas «siempre y cuando no se solape con las reglas generales y no cause interferencia» (cita parcial).

## Pendiente de revisión visual
El formulario de reglas (campo de texto libre o estructurado), el límite de reglas por producto y dónde están las reglas generales de la tienda.

## Relación con la documentación
No contrastado: en la cobertura y en las síntesis no hay artículo sobre reglas por producto en Lucid Sales. El más cercano es 9814431 «Cómo enviar un mensaje inicial para un solo producto» (Leída), de MasterShop, que trata del mensaje inicial y no de reglas.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- Listar las reglas por producto y compararlas con las generales: según el audio, si se solapan el bot puede no cumplirlas.
- Revisar en conversaciones si se cumplen las reglas de cantidad máxima, mayoreo y obsequios, porque el audio solo dice que el bot «va a intentar» seguirlas.
- Nada de esto está comprobado en una cuenta real.
