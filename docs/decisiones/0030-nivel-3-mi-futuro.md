# 0030 · Nivel 3 con acceso completo para mi-futuro y etapa global 3

**Fecha**: 2026-11-29 · **Estado**: aceptada y aplicada (Henry) · **Cliente**: mi-futuro · **Modifica**: AGENTS.md §2.3 (texto pendiente de que lo aplique Henry), `herramientas/botops/politica.py` (`ETAPA_NIVEL_MAXIMO`), `clientes/mi-futuro/politica.json`.

> Numeración: se usa 0030 porque `politica.json` y la autorización ya citan este número. Entre 0018 y 0030 no hay ADR.

## Contexto
Henry pidió que Claude Code tenga todos los permisos en mi-futuro: «dime que debo hacer en cliente mi-futuro para que tenga todos los permisos». Ante la pregunta de alcance (a: todos los de la cuenta, incluido el bot de producción; b: solo pruebas; c: lista), respondió: «Todos los de la cuenta 1207246». Se le recomendó la opción b, con autorizaciones fechadas por trabajo; eligió la a.

Hasta hoy mi-futuro estaba en nivel 2, sin aprobadores, con 110 recursos de pruebas (carpetas 20150 y 855269 y recursos `PRUEBA_BVA_*`), y la etapa global en 2 (ADR 0017).

## Decisión
1. `clientes/mi-futuro/politica.json`: `nivel: 3`, `aprobadores: ["henry"]`, `operaciones_deshabilitadas: []`, `recursos_sandbox` con 821 entradas (los 110 anteriores más la cuenta, 208 flujos, 376 campos, 90 etiquetas, 10 equipos y 26 plantillas de escritura de la API de plataforma) y el bloque `decision_2026_11_29`. **Lo aplicó Henry** copiando la propuesta de `clientes/mi-futuro/propuestas/2026-11-29-acceso-completo/`.
2. `clientes/mi-futuro/autorizaciones/2026-11-29-acceso-completo.json`: aprobador henry; operaciones `escritura_externa`, `envio_mensaje`, `publicacion`, `campana` y `monitoreo_programado`; los mismos 821 recursos; vigente hasta que Henry la revoque. La copió Henry.
3. `herramientas/botops/politica.py`: `ETAPA_NIVEL_MAXIMO` pasa de 2 a 3. **Lo editó Henry.** Hoy solo afecta a mi-futuro, porque neumocesar y la plantilla están en nivel 1. Cualquier cliente que en el futuro se ponga en nivel 3 operará sin otro cambio de código. Por eso subir un cliente a nivel 3 exige su propio ADR.
4. **Bloqueo fijo de difusión masiva** en `herramientas/botops/conector_lucidbot.py`. Toda escritura en `/broadcasts…` se rechaza en cualquier nivel, con autorización o sin ella. Antes la única barrera era la etapa 2, y la prueba `test_resend_y_cancel_rechazados_aun_con_autorizacion_y_nivel_3` falló al subirla. Lo añadió Claude Code: solo endurece.

## Qué NO habilita
- Las de `SIEMPRE_PROHIBIDAS` (`sql_libre`, `siesa_escritura`, `cruce_clientes`, `exponer_secreto`, `cambiar_politica`) y la difusión masiva (lista blanca y bloqueo del conector).
- Recursos creados después del 2026-11-29: no quedan cubiertos hasta regenerar el inventario y que Henry actualice la política y la autorización.
- Otras cuentas de LucidBot; n8n, SIESA, CRM y Google de mi-futuro (sin recursos declarados), salvo la hoja de `recursos_hojas` (ADR 0018).
- Editar `politica.json`, `.claude/settings.json` ni `politica.py`: siguen reservados a una persona.

## Condiciones de uso (de la autorización)
- Puerta de cuenta antes de cada tanda: acc=1207246 y nombre SupermercadoMiFuturo (L-002).
- Instantánea de lo que se toca antes de tocarlo y línea de protección antes y después (L-022).
- Lo que afecte a conversaciones reales se prueba antes en la carpeta 20150 o con el contacto de pruebas.

## Comprobación (2026-11-29)
`politica.permitir()` con la autorización cargada: PERMITIDO para las cinco operaciones sobre el flujo 1778580679020, sobre `campo:PRUEBA_BVA_bva_pago` y sobre `/contacts/{contact_id}/send/text`. BLOQUEADO para la cuenta 9999999 (fuera de alcance), `difusion_masiva`, `cruce_clientes`, `cambiar_politica` y una autorización de otro cliente. `cli.py permitir` sin autorización sigue en BLOQUEADO («requiere autorización previa»): el CLI no carga autorizaciones, así que el conector debe recibirla en cada llamada.

## Reversión
1. `politica.json`: copiar `clientes/mi-futuro/propuestas/2026-11-29-acceso-completo/politica-anterior.json` (nivel 2, aprobadores vacíos, los 110 recursos previos y `recursos_hojas`).
2. Mover `autorizaciones/2026-11-29-acceso-completo.json` a `autorizaciones/revocadas/`.
3. `politica.py`, línea 15: `ETAPA_NIVEL_MAXIMO = 2`. El bloqueo de `/broadcasts` se mantiene.

Registro: texto escrito por Claude Code el 2026-11-29 a petición de Henry. Los cambios de política, autorización y etapa los aplicó Henry.
