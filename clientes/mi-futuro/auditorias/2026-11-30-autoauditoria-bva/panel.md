# Autoauditoría del BVA v2 — panel frente al diseño (2026-11-30)

> Cliente `mi-futuro` · cuenta 1207246 · carpeta 855269. Lectura del editor de flujos en Chrome (variables `all_tpts` y `steps` de la página), sin guardar nada. Hora: 13:40-14:00, Bogotá.
> Complementa `diseno.md` (arquitecto-bot) y `propuestas/2026-11-30-optimizacion-prompts-bva/` (optimizador).

## Objetivos de Henry para esta revisión (2026-11-30, textual resumido)

Que no se pierda ningún cliente; que se le ofrezca lo que vendemos; que no lo dejemos en visto; que le demos soluciones; que los asesores humanos hagan sus tareas; que cada conversación tenga seguimiento e indicadores. Y la queja principal: la atención fuera de horario.

## Hallazgos del panel

| Id | Gravedad | Hallazgo | Evidencia | Corrección propuesta |
|---|---|---|---|---|
| PA-01 | **alta** | **La ficha del cliente nunca se llena.** El diseño dice que PEDIDO-LISTO copia `bva_sede/modalidad/barrio/pago` a `decl_*` y suma `obs_pedidos_solicitados` (`diseno/campos-etiquetas-embudo.md:126-132`). En el panel, ningún flujo escribe `decl_*` ni `obs_*`: solo ENTRADA nombra `decl_tipo_cliente`. Revisados PEDIDO-LISTO, CERRAR, ETAPA-FINALIZADO, PASO-ASESOR, RUTA y ENTRADA. Consecuencia: AG-PEDIDOS recibe la ficha vacía, el cliente que vuelve es tratado como nuevo (bienvenida de nuevo, vuelve a preguntar barrio y pago) y no hay contador de pedidos para los indicadores. **Corrige la respuesta dada hoy a Henry («el bot usa la ficha»): está diseñado, pero no construido** | Búsqueda de `decl_` y `obs_` en `steps.data` de cada flujo | Añadir a PEDIDO-LISTO (o a ETAPA-ENTREGA, para contar solo pedidos atendidos) un paso «Establecer campo» que copie los `bva_*` a `decl_*` (pago salvo crédito) y sume 1 a `obs_pedidos_solicitados`, y guarde `obs_fecha_ultimo_pedido`. Se hace en la carpeta, sin decisión de Henry: son datos del pedido que el cliente ya dio, no un perfil por IA |
| PA-02 | media | 5 flujos vacíos (1 paso «Enviar mensaje» sin texto, con borrador sin publicar): BVA-AGENTE, BVA-DENTRO, BVA-FUERA, BVA-PERFIL, BVA-RESPUESTA-PREGUNTA. Su lógica pasó a RUTA y a las funciones o quedó apagada por decisión (`construccion-2026-11-23.md:125`) | `all_tpts`: `has_draft=1`; editor: 1 nodo | Eliminarlos de la carpeta antes de producción, o dejarlos marcados; si se construye PA-01 en PERFIL, reutilizar ese |
| PA-03 | media | Flujos solo de prueba que no deben llegar a producción: BVA-SONDA-AGENTE (sonda de IA, 4 pasos) y BVA-CARGAR-PEDIDO-SINTETICO. Con el nombre nuevo sin «PRUEBA» se confunden con flujos reales | Lista de la carpeta | Renombrarlos `ZZ-PRUEBA-…` o sacarlos al publicar; lista de exclusión en el plan de paso a producción |
| PA-04 | media | Cadena observada de «Iniciar Flujo»: ENTRADA → CLASIFICAR / MULTIMEDIA / CORPORATIVO; RUTA → PASO-ASESOR, NOTA, RUTAS-FIJAS, AVISO-6H; PASAR-ASESOR → PASO-ASESOR, NOTA, AVISO-6H; PEDIDO-LISTO → PASO-ASESOR, NOTA; CONTINUAR y RESPONDER → PASAR-ASESOR; PASO-ASESOR → NOTA. CLASIFICAR, CONTINUAR, PEDIDO-LISTO, PASAR-ASESOR y RESPONDER los disparan las funciones de IA. MULTIMEDIA conserva un «Iniciar Flujo» a CLASIFICAR sin entrada (V4-01) | Texto de los nodos | Borrar el paso suelto de MULTIMEDIA en la próxima edición |
| PA-05 | baja | `all_tpts` no devuelve el estado «Estado/Bandeja» de forma legible (campo `s` = 1 en todos, aunque estén apagados); la lista de la carpeta sí lo muestra (37 apagados, comprobado hoy) | — | Para comprobar estados, usar la lista, no `all_tpts` |

## Relación con los objetivos de Henry

| Objetivo | Estado en el BVA construido | Hueco |
|---|---|---|
| No perder clientes / no dejarlos en visto | Fuera de horario siempre responde (pendiente, aviso de 6 h); dentro, pasa a asesor con Round Robin y nota | **No hay seguimiento si el asesor no responde**: nada avisa si una conversación asignada queda sin respuesta X minutos. Sin la ficha (PA-01) el cliente recurrente no se reconoce |
| Ofrecer lo que vendemos | Una sugerencia por conversación en el resumen, solo con promoción escrita y vigente (regla 14) | Los campos de promociones están vacíos hoy: sin contenido no se ofrece nada |
| Dar soluciones | AG-INFO responde sedes y horarios; postventa y quejas pasan a asesor | Restaurante sin diseñar (U-REST) |
| Asesores hacen sus tareas | Etapas manuales (9 ETAPA), TOMAR/CERRAR, notas | No se mide si el asesor tomó, respondió o cerró a tiempo |
| Seguimiento e indicadores por conversación | Etiquetas y etapas; CRM diseñado (avisos v1.3) sin construir | Faltan campos de tiempos (primera respuesta del asesor, cierre) y un tablero de indicadores |
