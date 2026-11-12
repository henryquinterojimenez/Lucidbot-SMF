# Vía B: scripts de consola para el panel de LucidBot (solo lectura)

Especificación: `docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md` §5. Los scripts los ejecuta **una persona** en la consola del navegador, con su sesión del panel; ningún agente controla el navegador. Son compartidos y se parametrizan por cliente (`CUENTA_ESPERADA`).

Requisitos antes de usarlos con un cliente:

- `python herramientas/botops/cli.py permitir <cliente> lectura_datos` → PERMITIDO.
- Una autorización propia del cliente que cubra los endpoints internos del panel (no son API oficial).
- No tener otra cuenta de LucidBot abierta en el navegador durante la ejecución.

Límite de aplicación: estos scripts corren en el navegador y no pasan por `politica.py`. El control en código es la lista `OPERACIONES_PERMITIDAS` de cada script (solo lecturas) y la puerta de cuenta; `pruebas/test_via_b_scripts.py` comprueba ambas de forma estática.

| Script | Estado | Qué hace |
|---|---|---|
| `prueba_un_contacto.js` | Preparado, **sin probar contra la plataforma** | Pide el contacto de prueba en un cuadro de diálogo (no se guarda ni se imprime). Lecturas: búsqueda del contacto por páginas de 1000 (1 a 25), página de control, mensajes del contacto (máximo 5), página posterior. Informa si cambió algún campo de la fila del contacto. No saca identificadores ni texto |

## Prueba con un contacto: pasos

1. Abrir el panel en la cuenta auditada (la URL debe llevar `acc=<cuenta>`). Anotar los contadores de la bandeja que se vean en pantalla (no leídas, sin asignar), sin abrir ninguna conversación.
2. F12 → Consola. Pegar `prueba_un_contacto.js` completo y pulsar Enter. Escribir el identificador del contacto de prueba en el cuadro de diálogo (el `id` del contacto en LucidBot o su número; conviene un contacto propio con una conversación sin leer). Tarda entre 15 y 45 segundos, según en qué página esté el contacto.
3. El resultado queda impreso y copiado al portapapeles. Pegarlo en el chat o guardarlo en la carpeta de datos del cliente, fuera de Git.
4. Volver a mirar los contadores de la bandeja y anotar si cambiaron.

El campo `veredicto` resume el resultado. `control_sin_consulta` mide los cambios que ocurren solos entre dos listados (por ejemplo, un mensaje nuevo que entra), para no atribuirlos a la consulta.
