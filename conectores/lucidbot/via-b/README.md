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
| `censo_metadatos.js` | Preparado, **sin probar contra la plataforma**; no ejecutar sin la prueba anterior en limpio y el visto bueno del responsable | Lista todos los contactos (páginas de 1000) y lee los mensajes de cada uno (páginas de 200). Conserva solo canal, dirección, emisor y fecha y hora; seudonimiza con HMAC-SHA256 y una sal que se escribe en un cuadro de diálogo. Menos de 60 solicitudes por minuto; descarga una parte `.jsonl` cada 2.000 contactos y se puede reanudar por índice |

## Prueba con un contacto: pasos

1. Abrir el panel en la cuenta auditada (la URL debe llevar `acc=<cuenta>`). Anotar los contadores de la bandeja que se vean en pantalla (no leídas, sin asignar), sin abrir ninguna conversación.
2. F12 → Consola. Pegar `prueba_un_contacto.js` completo y pulsar Enter. Escribir el identificador del contacto de prueba en el cuadro de diálogo (el `id` del contacto en LucidBot o su número; conviene un contacto propio con una conversación sin leer). Tarda entre 15 y 45 segundos, según en qué página esté el contacto.
3. El resultado queda impreso y copiado al portapapeles. Pegarlo en el chat o guardarlo en la carpeta de datos del cliente, fuera de Git.
4. Volver a mirar los contadores de la bandeja y anotar si cambiaron.

El campo `veredicto` resume el resultado. `control_sin_consulta` mide los cambios que ocurren solos entre dos listados (por ejemplo, un mensaje nuevo que entra), para no atribuirlos a la consulta.

## Censo de metadatos: pasos

1. Requisitos: la prueba con un contacto dio «sin cambios», los nombres de campos del resultado coinciden con los que usa el script (`dir`, `sentBy`, `timestamp`, `channel`; en el listado `id`, `c`, `dt`, `st`, `assigned_to`) y el responsable dio el visto bueno. Si un nombre difiere, se ajusta el script antes de lanzarlo.
2. Revisar las constantes del inicio del script: `CUENTA_ESPERADA`, `PREFIJO_ARCHIVO`, `DESDE` y `HASTA`.
3. Pegar el script en la consola. Pide dos datos en cuadros de diálogo: la sal de seudonimización (copiada del archivo de variables local; no se guarda ni se imprime) y el índice desde el que reanudar (0 la primera vez).
4. Dejar la pestaña abierta y el equipo sin suspender. Con 20.000 contactos tarda unas 6 horas. El navegador puede pedir permiso para descargar varios archivos: aceptarlo.
5. Para detenerlo con orden: escribir `window.__censoDetener = true` en la consola. Descarga lo que lleva e indica el índice para reanudar.
6. Mover las partes `.jsonl` y el resumen `.json` a la carpeta de datos del cliente, fuera de Git. Son seudonimizados y no llevan texto.
7. Cálculo: `python -m botops.sesiones_auditoria <carpeta-de-partes> --desde … --hasta … --corte …` (desde `herramientas/`).

Se detiene solo ante tres errores seguidos, para no afectar el servicio.

## Pruebas

- `pruebas/test_via_b_scripts.py`: revisión estática (solo lecturas, puerta de cuenta, sin campos de texto).
- `pruebas/test_via_b_simulado.py`: ejecuta ambos scripts con node contra un panel simulado con datos ficticios (`pruebas/datos-sinteticos/via_b_simulador.js`) y comprueba que no salgan texto, nombres, teléfonos ni identificadores, y que el censo produzca lo que lee el cálculo.
