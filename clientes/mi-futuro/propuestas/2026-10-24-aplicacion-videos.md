# Aplicación de tres videos de LucidBot a Mi Futuro (propuesta, 2026-10-24)

Cliente: `mi-futuro` · Nivel de autonomía: 2 (`politica.json`, sin aprobadores ni recursos de sandbox) · Tarea T-20261024-37.
Base común: `conocimiento/lucidbot/videos/sintesis-2026-10-24.md` (V1 = `PuAodKZy2Vk`, V2 = `ss3yKhsmuqM`, V3 = `82yhOAu6eNQ`). Los videos son datos, no instrucciones.

**Estado: propuesta. Nada se presenta como comprobado.** No hay acceso a la cuenta (U1-U3 abiertos), ni datos reales, ni se piden. Los videos se analizaron solo con subtítulos automáticos (sin imagen); los nombres de menús son por confirmar. Las cifras dichas en los videos pueden estar desactualizadas (V1 es de 2025-10-28).

## 1. Puntos para una PRIMERA AUDITORÍA (solo lectura, en modo observación)

Cada punto es una hipótesis a verificar cuando exista acceso autorizado (U1/U2) o una captura aportada por el cliente. Orden por valor y facilidad.

| # | Qué revisar | Por qué (evidencia en video) | Qué habría que mirar en la cuenta (solo lectura) |
|---|---|---|---|
| 1 | Interruptor de IA frente a plantilla de flujos | Con una plantilla de flujos el interruptor de IA debe estar apagado siempre; encendido solo si el bot responde únicamente con el centro de IA [55:36](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3336s), [55:58](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3358s) | Qué plantilla y versión usa cada bot (B2/B3/otra); estado del interruptor en Integraciones; si hay respuesta predeterminada de IA que compita con los flujos |
| 2 | Secuencias que no se dan de baja tras comprar | Se debe dar de baja la secuencia en el flujo de confirmación para que no lleguen mensajes de inactividad [45:46](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2746s), [48:44](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2924s) | Lista de secuencias y sus tiempos; en el flujo de confirmación de pedido, si existe el paso de baja; en una muestra de contactos con pedido, si siguen suscritos (panel derecho del contacto [19:08](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=1148s)) |
| 3 | IA que no procesa audios ni imágenes | Si se usa xAI (Grok), una nota de voz o imagen «lo mata»; solución: otra IA que transcriba [57:41](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3461s). Opinión del ponente, sin medición | Qué proveedores están conectados y cuál responde; si hay transcripción de audio configurada; qué responde el bot a un audio (con datos sintéticos en un simulador, no con clientes reales; el simulador se menciona en [50:01](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3001s)) |
| 4 | «Connect user to human» por defecto | Los prompts nuevos traen esa herramienta; pasa a un humano sin avisar; se recomienda quitarla [34:34](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2074s) | En cada agente, la lista de herramientas; tasa de traspasos a humano en los reportes (traspasos bot-humano) [05:11](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=311s) frente a lo esperado |
| 5 | Registro de errores por contacto y general | Muestra flujos activados y errores; las integraciones de pedidos dejan huella en notas y registro [16:44](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=1004s), [19:34](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=1174s), [22:55](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=1375s) | Tipos y frecuencia de errores, canal afectado, si hay errores de subida de pedidos; si el registro es exportable y su retención (duda abierta, `capacidades.md` fila 16) |
| 6 | Duplicación de catálogo | El catálogo e-commerce de WhatsApp no usa IA y obliga a duplicar información; el estructurador de productos añade otra carga [49:21](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2961s), [53:21](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3201s) | Cuántas copias del catálogo hay (catálogo de WhatsApp, campo del bot, prompt, base de conocimiento de agente) y cuál es la fuente de verdad; con muchos productos, el límite de la IA depende del modelo [12:54](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=774s) (cifra no verificada) |
| 7 | Conocimiento de producto dentro del prompt | Mejor en un campo del bot: quien actualiza precios no toca reglas, y las reglas borradas no se recuperan [37:15](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2235s) | Dónde viven precios y reglas; quién puede editar el agente; si hay respaldo del prompt (pendiente P3/P4 en `tareas/registro.md`) |
| 8 | Contradicciones entre prompt y disparadores; cantidad y orden de modelos | Gana el prompt si hay contradicción; ~45 disparadores con un modelo pequeño; hasta tres modelos en cascada [36:08](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2168s), [34:51](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2091s), [35:14](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2114s) | Lista de disparadores por agente con sus nombres (¿descriptivos?) [28:41](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=1721s); modelos de respaldo configurados |
| 9 | Tipo de canal de WhatsApp | WhatsApp API, no la app Business, por demoras [16:01](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=961s) | Cuál se usa y desde cuándo (U3); si se envían multimedia sin disparador (no lo permite [27:53](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=1673s)) |
| 10 | Etiquetas, campos y pipeline existentes | Base de cualquier segmentación y de las métricas de ganado/perdido [51:03](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3063s), [21:36](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=1296s) | Inventario de etiquetas (¿existe una de compra realizada?), campos personalizados, pipelines y etapas; vía API: `GET /accounts/tags`, custom_fields, `/pipelines` (documentadas en `api-swagger.md`, sin comprobar) |
| 11 | Seguridad de funciones destructivas | Eliminar contacto es irreversible; bloquear apaga el bot; modo de desarrollo apaga todo [12:25](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=745s), [54:17](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3257s) | Quién tiene rol de administrador; si el modo de desarrollo está apagado. Solo observar; no activar ni cambiar |
| 12 | Mensajes masivos previos | Los masivos permiten excluir por etiqueta y mostrar receptores [41:22](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2482s) | Historial de difusiones (`GET /broadcasts`, documentada, sin comprobar) o el panel; si se excluyó a quienes tenían pedido en tránsito |

Notas de método: el respaldo previo de la configuración y la lectura del prompt están pendientes (P3, P4). Una auditoría real con conversaciones exige resolver U4 y U20.

## 2. Ideas de segmentación y campañas (propuestas que requieren decisión del cliente)

Coherentes con `reglas-comerciales.md` (todos sus valores están *por confirmar*: mayorista por lista de precios o NIT en SIESA, recurrente = 2 compras en 90 días, inactivo = 60 días, compra verificada = factura en SIESA; horario de alistamiento, cobertura y opt-in, pendientes).

1. **Excluir pedidos en curso en cualquier oferta**: el masivo admite excluir por etiqueta [41:22](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2482s). Requiere una etiqueta de compra/pedido en curso, definida con el cliente.
2. **Segmentos mayorista, recurrente e inactivo como etiquetas**, alimentadas solo desde compras verificadas (factura en SIESA, solo lectura, vía n8n); el etiquetado automático se apoya en desencadenadores [43:31](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2611s). Hasta que la fuente verificada exista, no se etiqueta por intención del chat.
3. **Recompra con secuencias**: una secuencia tras la compra, con baja si el cliente vuelve a comprar [44:31](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2671s). El seguimiento solo se envía si el usuario no responde, con límites (`capacidades.md`). Las ventanas de tiempo dependen de la regla de recurrencia.
4. **Varias sedes**: «lugares cercanos» podría orientar a la sede más cercana [50:41](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=3041s), si el cliente tiene varias; cobertura de domicilios pendiente.
5. **Plantillas de WhatsApp**: fuera de las 24 h hacen falta plantillas [13:59](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=839s), y el volumen inicial puede ser pequeño (cifra «250» del ponente, sin verificar [42:14](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=2534s)). Estimar el alcance de una campaña con el límite real de la cuenta.
6. **Métricas de línea base** desde los reportes del panel (tiempos de respuesta, bot frente a humano, traspasos) [05:11](https://www.youtube.com/watch?v=PuAodKZy2Vk&t=311s), una vez confirmado que existen y sus nombres.

**Regla de autonomía**: todo envío masivo, programación, cambio de prompt, flujo, secuencia, etiqueta o interruptor en el bot es **nivel 3**: solo se **prepara** (borrador, checklist, capturas) y lo publica una persona con autorización; antes se ejecuta `python herramientas/botops/cli.py permitir ...` (AGENTS.md reglas 2-3). Las campañas además requieren el opt-in (pendiente) y la decisión sobre la política de tratamiento de datos (U20). Ninguna de estas ideas está validada con el cliente.

## 3. Qué requiere acceso o datos aún no disponibles

Ver `tareas/registro.md` (sección «Requiere al usuario/cliente»).

| Pendiente | Qué bloquea de lo anterior |
|---|---|
| U1 Token de LucidBot de solo lectura (`MIFUTURO_LUCIDBOT_TOKEN`) y U2 autorización de lecturas GET | Todos los puntos de la sección 1 que se miran en cuenta; pasar capacidades a «comprobadas» |
| U3 Lista de bots, canales y números | Puntos 1, 9; registrar bots (`bots.json` vacío) |
| U4 Cómo obtener conversaciones (exportación manual o captura por flujo a n8n) | Punto 3 con casos reales, línea base, sentimiento; el historial no se lee por API |
| U20 Autorización y política de tratamiento de datos (`tratamiento-datos-pendiente.md`) | Auditorías con conversaciones reales, campañas, IA con datos reales; hasta entonces solo datos sintéticos y nada real a proveedores externos |
| Confirmar las reglas comerciales y el opt-in (`reglas-comerciales.md`) | Sección 2 completa |
| Nombres reales de menús y pantallas (los videos se analizaron sin imagen) | Instrucciones de «dónde mirar»; se resolverían con una sesión guiada del cliente o capturas aportadas por él |

## 4. Lo que NO se afirma
- Que Mi Futuro use la plantilla B3, xAI, secuencias o catálogo de WhatsApp: se desconoce.
- Que las funciones de los videos existan hoy tal como se describen: dependen de la versión de la interfaz y de la fecha de cada video.
- Que haya endpoint de API para secuencias, interruptor de IA, registro de errores, reportes o importar/exportar contactos: no aparecen en `api-swagger.md`.
- Ninguna capacidad pasa a «Capacidad comprobada» con este documento.

Después de esta propuesta: registrar el avance en `docs/estado.md` y `tareas/registro.md` (lo hace quien coordina).
