# Mi Futuro: implementación de P-3 (preparada, **no aplicada**)

**Fecha**: 2026-11-01 · **Tarea**: T-20261101-02 · **Plataforma**: solo LucidBot · **Nivel**: preparar (2); aplicar es nivel 3 y necesita autorización aparte
**Parte de**: `2026-10-31-p1-p3-horarios-fuera-horario-respuestas.md` (cambios 3.1 a 3.7). Este documento concreta P-3; no la sustituye.
**Evidencia**: `../auditorias/2026-10-31-consolidado-200.md` (C-2, C-3 y siguientes) y la configuración leída en `../auditorias/2026-10-30-recorrido-y-confirmacion.md`.
**Pruebas**: `2026-10-31-pruebas-p1-p3.json` (casos P3-01 a P3-12) y `pruebas/test_mi_futuro_casos_p1_p3.py`.

> **Actualización 2026-11-01 (T-20261101-04)**: la lectura V-1 a V-6 (`../auditorias/2026-11-01-lectura-v1-v6.md`) determinó el origen real de cada texto y corrige varias hipótesis de este documento (por ejemplo, «Uno de nuestros asesores…» sale de FLUJO ASESOR, no de «Espera»; las instrucciones de «Generar texto» ya incluyen las reglas de C2). El cambio que corresponde a lo comprobado está en `2026-11-01-cambio-minimo-p2-p3.md`. Este documento se conserva como antecedente.

**No se modifica producción.** Nada de lo que sigue se ha guardado, publicado ni probado en LucidBot.

## 1. Objetivo
1. **Reconocer las solicitudes claras.** Un pedido, una consulta concreta o una petición de asesor no debe recibir «Cuéntanos qué necesitas».
2. **Conservar lo que el cliente ya dijo.** El asesor y el bot trabajan con ese texto; no se pide que lo repita.
3. **Evitar bienvenidas repetidas** en la misma conversación activa.
4. **Atender bien la petición de un asesor**: derivar de inmediato y decirlo.

## 2. Limitación: el origen de cada respuesta **no está determinado**
No se pudo establecer qué agente, flujo o ajuste genera cada respuesta observada:
- la muestra solo muestra el texto enviado, no el componente que lo envió;
- el recorrido del 2026-10-30 leyó la estructura de «Inicial» v3 y del flujo de fuera de horario, pero **no** el texto completo de las instrucciones de «Generar texto», las ramas que siguen a esa salida ni el contenido de «Flujo Principal - LucidSales» (protegido);
- no se comprobó si la capa de IA (Default Agent) llega a responder antes que el respaldo;
- la palabra clave activa «MifuturoV2» apunta a un «Inicial» que el panel no identifica (posiblemente «Inicial (Mi Futuro Nuevo)» 1749909683324, con otro horario), y no se revisó el contenido de las funciones de la cuenta (solo sus nombres);
- el recorrido describe la salida de «Generar texto» como «mensajes CEDI, MERCADO u OTRAS SEDES», es decir, por sede, no como un clasificador por categorías. La hipótesis de clasificador de la tabla siguiente se basa solo en los textos observados.

Por eso la tabla siguiente es una **hipótesis**, y los cambios de la sección 4 indican dónde se aplicarían **según cuál se confirme**.

### 2.1 Textos del bot en la muestra guardada (200 conversaciones) y origen probable
Recuento local sobre los archivos de la muestra, por coincidencia del texto (cifras ajustadas con el recuento de la evaluación de T-20261101-02). Mensajes / conversaciones.

| Texto observado | Mensajes / conv. | Origen probable [Hipótesis] | Base |
|---|---|---|---|
| Mensaje de bienvenida de la cuenta | 247 / 183 | Nodo de mensaje de «Inicial» v3, tras «Obtener fila» | [Config.]: el nodo existe en ese punto del recorrido |
| «Cuéntanos qué necesitas 😊» (y la variante «¡Cuéntanos…», 3 en conv-0188) | 158 / 77 | Rama por defecto tras «Generar texto» de «Inicial», cuando el texto no se clasifica | Texto fijo y repetido igual; [Config.]: tras «más de 1 intento», «Inicial» pasa a «Espera» |
| Aviso de fuera de horario | 61 / 53 | «FLUJO FUERA DE HORARIO» (1786314177338) | [Config.] |
| «En unos momentos le asigno a un asesor para que confirme su pedido…» | 34 / 25 | Rama «pedido» del clasificador | Texto fijo, con las mismas erratas en todos los casos |
| «Uno de nuestros asesores se conectara contigo brevemente» | 20 / 18 | «Espera» (1778579967931) | **Débil**: en al menos 8 de las 18 es la primera respuesta tras la bienvenida, sin un 2.º intento en el tramo guardado (p. ej. conv-0066, 0077, 0081, 0143). Puede haber otra ruta hacia «Espera» o la cuenta de intentos funciona de otra forma (V-3) |
| «Ya le confirmamos si hay…» | 18 / 16 | Rama «existencias» del clasificador | Texto fijo |
| «¡Con gusto! 😊» | 12 / 7 | Rama «agradecimiento» del clasificador | Texto fijo |
| «Gracias por tu mensaje. En este momento seguimos fuera…» | 13 / 12 | Flujo de fuera de horario, segundo mensaje mientras la conversación sigue en ese estado | **Débil**: llega hasta unas 15 h (conv-0045) y 18,5 h (conv-0053) después del aviso, más que la espera de 11-12 h leída antes de «Cerrar». Pendiente de V-3 y de P-2 |
| «En unos momentos alguien te ayudara con la consulta.» | 11 / 11 | Rama «consulta» del clasificador | Texto fijo |
| «🔔 Quédate pendiente…» | 9 / 9 | Respuesta guardada de los asesores, no del bot | Va tras «Estaré alistando tu pedido» |
| Respuesta de vacantes | 8 / 8 | Rama «vacantes» del clasificador | Texto fijo |
| «¿De cuál sede deseas conocer el horario? 😊» | 4 / 3 | Rama «horario» del clasificador | Texto fijo |
| Respuestas de redacción libre («Claro, un asesor se va a conectar…», «*MERCADO* está abierto hoy», etc.) | 23 / 21 (20 textos distintos) | IA generativa: Default Agent (795720), la salida de «Generar texto» u otro «Inicial» (V-6) | Redacción variable; solo «Claro, un asesor se va a conectar para ayudarle con esa información.» se repite (4 veces) |

**Hipótesis de trabajo**: «Generar texto» actúa como clasificador y cada categoría tiene un mensaje fijo. «Cuéntanos qué necesitas» sería la salida cuando no clasifica. Las respuestas libres saldrían del Default Agent. **Nada de esto está comprobado.**

### 2.2 Lectura previa obligatoria (solo lectura, antes de proponer el cambio definitivo)
| # | Qué leer en el panel | Para decidir |
|---|---|---|
| V-1 | El texto completo de las instrucciones de «Generar texto» en «Inicial» v3, qué datos recibe (¿solo el último mensaje?) y las ramas que siguen a su salida, con sus textos | Dónde se aplican C2, C3 y C5 |
| V-2 | Si el Default Agent está activo y en qué orden atiende frente a las palabras clave y al respaldo | Si C8 hace falta o sobra |
| V-3 | Cómo cuenta los intentos la condición «más de 1 intento» | C2 y C4 |
| V-4 | El ajuste de agrupación de mensajes (H9: 15 s) y si existe pausar el bot cuando un asesor tiene la conversación | C6 y C7 |
| V-5 | Si «Flujo Principal - LucidSales» envía alguno de los textos de la tabla (está protegido: se pide a quien lo administre) | Si hay un segundo origen de bienvenidas o derivaciones |
| V-6 | La palabra clave «MifuturoV2»: a qué «Inicial» apunta y qué textos envía ese flujo; y las funciones de la cuenta | Si hay un tercer origen de bienvenidas o respuestas libres |

Si V-1 o V-6 muestran que el origen es otro, se rehace la columna «Componente» de la sección 4 antes de tocar nada.

## 3. Componentes afectados (según la hipótesis)
- «Inicial» v3 (1778196538813): nodo de bienvenida, «Generar texto», las ramas de su salida y la condición de intentos.
- «Espera» (1778579967931): solo como destino. No se cambia.
- Default Agent (795720): sus instrucciones, solo si V-2 confirma que responde.
- Ajustes de la cuenta: agrupación de mensajes y pausa del bot con asesor asignado.
- Campos de usuario nuevos: `fecha_ultima_bienvenida` y `ultima_solicitud`.
- **No se tocan**: el flujo de fuera de horario (es P-2), «Cerrar», «Flujo Principal - LucidSales» y las palabras clave.

### 3.1 Relación con los cambios 3.1-3.7 de la propuesta P1-P3
| Cambio P1-P3 | Aquí |
|---|---|
| 3.1 Localizar el origen | Sección 2 (V-1 a V-6) |
| 3.2 Una sola bienvenida | C1 |
| 3.3 Silencio con asesor | C6 |
| 3.4 No pedir «qué necesitas» si ya lo dijo | C2, C3 y C4 |
| 3.5 «¡Con gusto!» como máximo una vez | C5 |
| 3.6 Agrupar mensajes | C7 |
| 3.7 Sin bienvenida ni aviso tras el cierre | La bienvenida, C1 y C5. **El aviso de fuera de horario tras un «Gracias» u «Ok» queda en P-2** (condición en el flujo de fuera de horario: no avisar si la conversación tuvo atención humana en las últimas horas, DATO_PENDIENTE B-6). Caso P3-11 |

## 4. Cambios: antes y después
| # | Cambio | Antes (observado) | Después (propuesto) | Componente [Hipótesis] | Casos |
|---|---|---|---|---|---|
| C1 | Una sola bienvenida por conversación activa | Bienvenida ante cada sesión nueva y a veces 2 en el mismo minuto: 247 bienvenidas en 183 conversaciones; hasta 5 en un día (conv-0148) | Condición antes del nodo de bienvenida: si `fecha_ultima_bienvenida` está dentro de la ventana, no se envía. Al enviarla, se guarda la fecha | «Inicial» v3, nodo de bienvenida | P3-04, P3-05, P3-06, P3-09, P3-11 |
| C2 | Clasificar con contexto y con más categorías | «Cuéntanos qué necesitas» ante un pedido con producto y cantidad (C-2; el texto aparece en 77 de las 200 conversaciones) | Las instrucciones del clasificador reciben los últimos mensajes del cliente, no solo el último. Añaden las categorías «pedido» (producto + cantidad, peso o «apartar»), «asesor», «reclamo» y «solo saludo». «solo saludo» recibe «¡Hola! ¿En qué te podemos ayudar?» y «Cuéntanos qué necesitas» deja de usarse | «Generar texto» de «Inicial» (V-1) | P3-01, P3-02, P3-03, P3-07, P3-10 |
| C3 | Conservar lo indicado | El cliente repite el pedido (conv-0175: lo escribe dos veces, tras 5 respuestas genéricas) | Se guarda el texto de la solicitud en `ultima_solicitud` antes de derivar, y el mensaje de derivación lo reconoce («Recibimos tu pedido…»). El asesor lo ve en la conversación | Rama «pedido» y «consulta»; campo nuevo | P3-07, P3-10 |
| C4 | Petición de asesor | Ante «Necesito un asesor…», solo bienvenida, a veces 2 veces, sin decir que deriva (conv-0150) | La categoría «asesor» va directo a «Espera», con el texto «Te comunico con un asesor.», sin pasar por la pregunta genérica | Rama nueva tras el clasificador → «Espera» | P3-08 |
| C5 | Agradecimientos | «¡Con gusto!» repetido o como respuesta a una pregunta; bienvenida tras «Gracias a ustedes» | «¡Con gusto!» como máximo una vez y solo ante un agradecimiento; nunca ante una pregunta | Rama «agradecimiento» | P3-04, P3-09 |
| C6 | Bot en silencio con asesor | El bot responde mientras un asesor atiende | Si la conversación está asignada a un grupo humano y abierta, el bot no envía bienvenidas, genéricas ni «¡Con gusto!» | Ajuste de pausa (V-4) o condición al inicio de «Inicial» | P3-12 |
| C7 | Agrupar mensajes seguidos | Dos mensajes en el mismo minuto reciben dos bienvenidas y dos respuestas distintas | Ampliar la agrupación por encima de 15 s (valor exacto por decidir con V-4) | Ajuste de la cuenta | P3-06 |
| C8 | Instrucciones del Default Agent | «You are a helpful assistant.»; respuestas libres que afirman cosas sin datos («*MERCADO* está abierto hoy») | Solo si V-2 confirma que responde: instrucciones en español que lo limiten a derivar, sin afirmar horarios, existencias, precios ni entregas | Default Agent 795720 | P1-01, P3-02 |

Textos propuestos: los de `textos_propuestos_p3` del JSON de pruebas. Son borradores para que Henry los revise. Todos los textos propuestos se usan **dentro de horario**; fuera de horario manda P-2, salvo un «¡Con gusto!» ante un agradecimiento (P3-11).

## 5. Pruebas
**Comprobaciones locales (se pueden ejecutar hoy)**: `python -m unittest discover -s pruebas -p test_mi_futuro_casos_p1_p3.py` (o el `discover` completo). Comprueban:
- la estructura del conjunto y que los identificadores son únicos;
- que los datos son sintéticos: sin teléfonos, correos ni números de documento;
- que los textos propuestos no contienen las frases que los casos prohíben;
- que ningún caso de comportamiento figura como ejecutado;
- que los textos propuestos no confirman existencias, precio ni entrega;
- que existen P3-08 a P3-12 y que los textos se limitan a dentro de horario.

**Verifican el documento, no el bot.**

**Pruebas de comportamiento (no ejecutadas)**: los 23 casos del JSON (13 anteriores y 10 nuevos: P1-05, P2-05, P2-06, P3-06 a P3-12). Requieren un bot o sandbox de pruebas registrado en `recursos_sandbox` de `politica.json`, que hoy no existe. **Ningún comportamiento se da por probado a partir de una revisión de texto.**

Criterio de paso, cuando se ejecuten: cada caso cumple su «esperado» y no envía nada de su lista «prohibido» ni repite lo de su lista «prohibido_repetido».

## 6. Reversión
| Componente | Qué se guarda antes | Cómo se revierte |
|---|---|---|
| «Inicial» v3 | Se trabaja sobre una **copia** (v4). La v3 queda intacta. Crear esa copia en la cuenta real ya es una escritura externa (ver sección 7) | Volver a apuntar el respaldo a la v3 |
| Instrucciones de «Generar texto» y del Default Agent | Texto completo anterior, fuera de Git si contiene datos | Restaurar ese texto |
| Ajustes de agrupación y de pausa | Valor anterior, anotado con fecha | Volver a ese valor |
| Campos `fecha_ultima_bienvenida` y `ultima_solicitud` | Lista de lo creado | Dejar de usarlos; no se borran hasta confirmar que nada depende de ellos |

Señal para revertir en las primeras 48 h: aumento de quejas de clientes («??», «Conteste mi pregunta»), derivaciones que no llegan a un grupo humano o bienvenidas que desaparecen en conversaciones nuevas.

## 7. Requisitos antes de aplicar
1. La lectura V-1 a V-6 (solo lectura, con autorización para entrar al panel en modo observación).
2. La decisión B-6: la ventana de conversación activa.
3. Un bot o sandbox de pruebas registrado en `politica.json`. Las pruebas de comportamiento se ejecutan allí.
4. Henry revisa los textos y el antes y después.
5. Una decisión registrada de Henry y el cambio de etapa (`ETAPA_NIVEL_MAXIMO` en `herramientas/botops/politica.py`) y de nivel en `politica.json` antes de **cualquier** escritura en la cuenta, incluida la copia v4. Hoy `etapa_global` lo bloquea.
6. La autorización de nivel 3 para publicar, con las puertas de `docs/politica-autonomia.md`.

C2 y C4 dependen de V-1. C6 y C7 dependen de V-4. C8 depende de V-2.

## Estado
- **Preparado**: esta propuesta, los casos y las comprobaciones locales.
- **Probado con simulaciones**: nada.
- **Probado en real**: nada.
- **Pendiente**: V-1 a V-6, B-6, el sandbox y la revisión de Henry.

> *Cambios posteriores a la aprobación de T-20261101-02, no evaluados*: se corrigieron las 4 observaciones medias (base de la tabla 2.1 con las cifras de la evaluación y las hipótesis débiles marcadas; V-6 y la descripción por sede de «Generar texto»; relación 3.1-3.7 y la parte del aviso de 3.7 asignada a P-2 con P3-11; conv-0175) y las 7 bajas (recuentos, criterio de «solo saludo», comprobaciones locales ampliadas, casos P3-12 y relación cambio-caso, propuesta P1-P3 actualizada, copia v4 como escritura externa, textos solo dentro de horario).

> *Cambios posteriores a la revisión T-20261101-03, no evaluados*: N-1 a N-7 y N-9 (comando de prueba, relación cambio-caso, funciones, cabecera, tabla V-6, etapa en `politica.py`, alcance de los textos, lista de comprobaciones locales) y la nota de actualización por la lectura V-1 a V-6.
