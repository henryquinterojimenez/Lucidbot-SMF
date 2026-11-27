# Revisión estructural de los flujos de la carpeta PRUEBAS-BVA-2026-11 (2026-11-24, tarde)

Pedido de Henry: «revisa todos los flujos, valida que no haya flujos rotos, incompletos, con errores, con fallos. Corrige y mejora cualquier anomalía».

## Método
Script de lectura en el editor (grafo de rete, tras cargar cada flujo) para los 37 flujos: paso inicial presente; pasos sin conexión de entrada («sueltos»); «Enviar mensaje» vacío; «Iniciar Flujo» sin destino; Condición o Acciones sin contenido; ramas de condición sin salida. Además, lista de destinos de cada «Iniciar Flujo» para saber qué flujos se llaman.

## Resultado
| Hallazgo | Flujos | Qué se hizo |
|---|---|---|
| Bloque «Enviar mensaje» vacío y suelto (el que trae todo flujo nuevo) | ALISTADO, RESPONDER, AVISO-6H, MARCAR-CORPORATIVO, DESMARCAR-CORPORATIVO, CARGAR-PEDIDO-SINTETICO, ORDEN-DOMICILIO | Quitado con la papelera del editor, publicado («Éxito») y releído: 0 anomalías. Inocuo antes (no estaba conectado), pero ensuciaba el lienzo |
| Rama «si no» sin salida en RESPONDER (Condición #2 #3) | RESPONDER | Correcta: si no queda pregunta pendiente, el flujo termina. Sin cambio |
| Flujos con un único mensaje vacío (no construidos a propósito: su lógica quedó en RUTA y en los flujos de función, `construccion-2026-11-23.md` simplificación 5) | AGENTE, FUERA, DENTRO, RESPUESTA-PREGUNTA, PERFIL | Ningún flujo los inicia (comprobado en ENTRADA, RUTA, PASAR-ASESOR, PEDIDO-LISTO, CONTINUAR, PASO-ASESOR, RUTAS-FIJAS, MULTIMEDIA, TOMAR, ETAPA-FINALIZADO). Se dejan; PERFIL hará falta para la oferta «según gustos» |
| Resto (25 flujos) | — | OK |

Llamadas entre flujos observadas: ENTRADA → CLASIFICAR, MULTIMEDIA, CORPORATIVO · RUTA → PASO-ASESOR, NOTA, RUTAS-FIJAS, AVISO-6H · PASAR-ASESOR → PASO-ASESOR, NOTA, AVISO-6H · PEDIDO-LISTO → PASO-ASESOR, NOTA · CONTINUAR → PASAR-ASESOR · PASO-ASESOR → NOTA · MULTIMEDIA → PASAR-ASESOR, CLASIFICAR · ETAPA-FINALIZADO → CERRAR. Todos los destinos existen y tienen contenido.

## Límite
La revisión es estructural (forma del grafo). La lógica y los textos se validan con la prueba de mensajes y con la evaluación independiente.
