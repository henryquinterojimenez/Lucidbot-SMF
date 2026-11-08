# Módulo 4 - (PASO 1) Agregar AD ID Manualmente

| Campo | Valor |
|---|---|
| URL | https://www.youtube.com/watch?v=WJ-OJSZn-eE |
| Canal / fecha | Lucid Bot (@lucidbotco) · sin dato (fecha no registrada en el inventario) · 1:32 |
| Tarea | T-20261108-01 |
| Cobertura | **Transcripción completa leída** (subtítulos automáticos en español, 73 segmentos del subtítulo crudo, fusionados en 3 bloques; en `estudio-videos/cache/`). **Revisión visual: ninguna.** |
| Limitaciones | Subtítulos automáticos («Adid»; una frase empieza cortada: «maner las campañas»). El audio no dice dónde se pega el identificador ni nombra la plataforma. Anuncia una conexión con Facebook «Muy próximamente», sin fecha. |

## Qué explica (según el audio)
- **[00:00-00:45] Para qué sirve el Ad ID**: se agregan solo de forma manual; «Muy próximamente» habrá un video para conectar la cuenta de Facebook y agregarlos en Meta con métricas (paráfrasis). Lo importante es que «el bot sepa de qué campaña viene el producto» (cita parcial) para ofrecerlo sin preguntar, porque a veces la persona cambia el mensaje de la plantilla y el bot se confunde. En el administrador de anuncios de Meta se recomienda personalizar las columnas y añadir «identificador del anuncio».
- **[00:45-01:32] Copiar y pegar**: hay que estar en la pestaña de anuncios, no en la de campañas; se copia el identificador y se pega (ejemplo: una campaña de shorts) (paráfrasis). Cada campaña nueva requiere agregar su identificador.

## Pendiente de revisión visual
- Pantalla donde se pega el identificador (el audio no nombra la plataforma) (el audio solo dice «Copio, pego, enter»).
- Si el identificador se asocia a un producto y cómo.

## Relación con la documentación
- **No contrastado.** No hay artículo sobre Ad ID en la cobertura ni en las síntesis. Relacionados pero distintos: 9922486 «Qué son y cómo uso los POST ID de los anuncios de Facebook» (Pendiente de acceso; POST ID, no Ad ID) y 8909607 «Cómo obtener el código JSON para Facebook Ads» (Leída; anuncios Click to Messenger). R2-41 y R2-55 (Integración de Facebook Ads, Leída) tratan mensajes patrocinados, no este identificador.

## Aplicación a la auditoría (hipótesis, no comprobadas)
- En bots de e-commerce con anuncios, comprobar si los anuncios activos tienen su identificador registrado y si el bot reconoce el producto sin preguntarlo.
- Nada de esto está comprobado en una cuenta real.
