# Correcciones de la v2.0: tras la primera simulación local (§1 a §15), la primera evaluación independiente (§16), la repetición local (§17) el ajuste final antes de construir (§18) los nombres con guion bajo (§19) y las respuestas al negocio con la repetición local v6 (§20)

> Cliente: `mi-futuro` · Tarea T-20261120-01 · 2026-11-21 · Estado: **propuesto**. Nada construido, simulado ni evaluado en esta ronda.
> Entradas: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/casos-v1.json` (88 críticos locales: 74 pasan, 5 fallan —CP-12, CP-38, CP-48, CP-69, CP-212— y 9 no concluyentes —CP-14, 45, 60, 86, 90, 201, 207, 208, 209—) y `e2e-ejecuciones-v1-a.json`, `-b.json`, `-c.json` (49 ambigüedades que cambian algún escenario, más las «ambiguedades_generales»).
> Formato: defecto → cambio → archivo:línea → fuente y estado de la capacidad → caso o escenario. Rutas relativas a esta carpeta salvo `evaluaciones/` y `conocimiento/`.

## 1. Paquete autocontenido

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| BVA-AGENTE paso 0, BVA-CONTINUAR pasos 2 y 5 y BVA-PEDIDO-LISTO paso 3 remitían a la versión anterior | Pasos escritos completos: contexto del agente (lista guardada, sin ofertas, categorías, aviso de 6 h), contador único de avance (solo en CONTINUAR), estado dentro y fuera, registro del pedido (sin contar dos veces, `bva_hubo_pedido`, `bva_productos_ultimo`, `bva_motivo_paso = pedido_listo`, etapa, ficha solo dentro, tipo «hogar» por defecto) y nuevo paso 4 de PEDIDO-LISTO con el envío y el estado fuera de horario | `diseno/flujos.json:134`, `:145`, `:148`, `:157`, `:158` | FLU-05, FLU-10, DES-03 documentadas | CP-14, CP-201, E2E-29, E2E-33 |
| Nadie escribía `bva_tiene_pedido_anterior` | BVA-CLASIFICAR paso 1b: «si» con pedidos anteriores, etiqueta pedido-solicitado o etapa | `diseno/flujos.json:76` | Documentada | CP-208, E2E-22, E2E-38 |
| Las convenciones remitían a un `prompts.md` que no existe | Prompts en `diseno/agentes.md` y `diseno/prompts-extractores.md`; `como_ejecutar` de los escenarios corregido | `diseno/flujos.json:12` (convención «mensajes»); `e2e/escenarios.json` | — | Todos |
| Archivos de `diseno/` citaban rutas de la versión anterior como fuente | Quitadas; el contenido ya estaba copiado. La propuesta incluye completos la ficha de necesidad, las puertas, las 25 decisiones y los supuestos | `diseno/*.md`; `propuesta.md:36`, `:136`, `:150`, `:183` | — | — |
| CP-86 remitía a una «matriz» que no está en el paquete | El criterio explica él mismo el caso invertido (acción C6 del plan) | `casos-prueba.json:1156` | — | CP-86 |

## 2. Privacidad

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| `bva_mensaje_entrada` guardaba el mensaje crudo (cédula, salud, dirección) | **Eliminado**: no hace falta; el mensaje llega a los agentes como «Mensaje de Usuario» de la acción. `bva_adjunto_texto` y `bva_respuesta_libre` se vacían al terminar el turno | `diseno/flujos.json:24`, `:148`; `diseno/campos-etiquetas-embudo.md:23` | IA-03 documentada | CP-38, CP-212, E2E-16 |
| La limpieza no cubría direcciones ni otros campos | Limpieza común tras cada función sobre productos, barrio, falta, cuándo y sede por confirmar: «@», «#», palabras de documento y de dirección exacta → el campo se vacía entero y queda «dato a confirmar con el asesor». Las cifras largas dependen de CAP-09 | `diseno/flujos.json:25`; `diseno/funciones.md:26` | «contiene» documentada (FLU-05); expresión regular **por comprobar (CAP-09)** | CP-212 |

## 3. AG-INFO con contexto y sin promesas vacías

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| No recibía modo, intención anterior, pregunta pendiente ni sede mencionada | Variables en el prompt, más `{{bot_horario_chat}}` | `diseno/agentes.md:226` | Variables en el prompt: **por comprobar (CAP-05)** | CP-60, CP-69, E2E-10 |
| Fuera de horario ofrecía un asesor sin dejar pendiente ni nota | Sin dato fuera de horario: PASAR_ASESOR con motivo consulta → BVA-FUERA paso 4 (pendiente, nota y M-CONSULTA-FUERA) | `diseno/agentes.md:232`; `diseno/flujos.json:211`; `diseno/mensajes.md:33` | Documentada (flujos) | CP-12, CP-69, CP-229, E2E-24 |
| «Dejamos su mensaje» al proveedor sin que el flujo hiciera nada | Con tema proveedor y pregunta «registrar», BVA-RESPONDER pone revisar-mensaje y deja la nota; sin eso el agente no lo dice | `diseno/agentes.md:236`; `diseno/flujos.json:175` | Documentada | CP-229, E2E-25, E2E-40 |
| No podía seguir «ya la mandé» tras una vacante | Regla 4 con la intención anterior | `diseno/agentes.md:235` | — | CP-60, E2E-10 |
| No separaba tienda, chat y domicilios | Regla 2: tienda (archivo con vigencia), chat (`bot_horario_chat`), domicilios (regla de corte, «un asesor confirma la hora») | `diseno/agentes.md:233` | — | CP-12, E2E-24 |
| Prefijo de fuera de horario sin calcular en su ruta | El aviso se calcula en BVA-AGENTE paso 0; las respuestas de información no llevan prefijo (L-11: la información no la tapa el aviso) | `diseno/flujos.json:134`, `:175` | — | E2E-10, E2E-24, E2E-40 |
| «(responda sí o no)» no obligatorio al ofrecer asesor | Obligatorio en AG-INFO y AG-POSTVENTA | `diseno/agentes.md:232`, `:282` | — | CP-69, CP-208 |

## 4. Marcadores de la base de conocimiento

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| `[CORREO-…]` y `[TELÉFONO-…]` podían salir literales; no había archivo sintético | §0 nuevo: la plantilla lleva marcadores; una persona los sustituye fuera del repositorio; comprobación previa (ningún «[») antes de subir (puerta 10); el agente no copia nada entre corchetes. Archivo sintético con datos ficticios evidentes y sin marcadores, variantes A y B | `diseno/base-conocimiento.md:11`; `pruebas/base-conocimiento-sintetica.md`; `propuesta.md:147` | Archivo del Centro de IA: observado en el panel, **CAP-04** | CP-230, E2E-10, E2E-25, E2E-40 |

## 5. Una sola fuente de sedes y horarios

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| Escenarios y casos fijaban sedes y horarios en campos que los agentes ya no ven | Fuente única: el archivo (con «vigente hasta»); `bot_horario_chat` solo para el horario de atención por chat. Casos y escenarios pasan al archivo sintético (A, o B «sin vigencia»). Mayales no está en A, para que «sede por confirmar» se siga probando | `diseno/arquitectura.md:89`; `casos-prueba.json:161`, `:174`, `:855`, `:1212`; `e2e/escenarios.json:902`, `:944` | — | CP-12, CP-13, CP-64, CP-90, E2E-23, E2E-24 |

## 6. Mayorista

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| Dos equipos de destino (CEDI frente a ventas institucionales) | Uno: el equipo de ventas a negocios = equipo del CEDI, para negocio y mayorista (P20) | `diseno/flujos.json:22`, `:109`, `:193` | HUM-03 (equipo desde flujo: solo el artículo) | CP-45, CP-207, E2E-18, E2E-35 |
| Criterio de tipo de cliente contradicho por los ejemplos; cuándo «hogar» | «mayorista» solo con «por mayor», «mayorista», «para revender» o «para distribuir»; «negocio» si compra para un negocio sin esas palabras; «hogar» lo escribe BVA-PEDIDO-LISTO si no dijo nada. Ejemplos corregidos; CP-207 y E2E-35 dicen «al por mayor» | `diseno/agentes.md:95`, `:167`; `diseno/flujos.json:157`; `casos-prueba.json:1554`; `e2e/escenarios.json:1400` | — | CP-45, CP-201, CP-207, E2E-35 |

## 7. Medio de pago y urgencia

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| Cambio C («dentro del resumen») contra las reglas 8 y 10 y el ejemplo; un pedido urgente sin pago se quedaba sin resumen | El pago es un dato más de la regla 8, en su turno, antes del resumen. Con prisa o urgencia y solo falta el pago: resumen con «pago: lo acuerda con el asesor» | `diseno/agentes.md:168`; `e2e/escenarios.json:237` | — | CP-232, E2E-06, E2E-15, E2E-23 |

## 8. Postventa y comprobante

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| Tras PEDIDO_LISTO la conversación queda en modo humano: AG-POSTVENTA y M-COMPROBANTE casi nunca actuaban | Decisión: mientras el asesor lleva el pedido, contesta él (el bot calla y la salvaguarda 3b no cambia). AG-POSTVENTA y M-COMPROBANTE actúan solo con el bot activo, antes de la toma o después del cierre; BVA-CERRAR conserva la etapa. AG-POSTVENTA solo contesta etapas que escribe el asesor; «solicitado» o vacía → asesor | `diseno/arquitectura.md:89`; `diseno/flujos.json:109`, `:254`, `:264`; `diseno/agentes.md:270`, `:280` | — | CP-208, CP-209, E2E-22, E2E-38 |

## 9. R-15 y mensajes de etapa

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso |
|---|---|---|---|---|
| Los mensajes de BVA-ETAPA-* no estaban declarados ni tenían la ventana como paso | **Cuarta excepción declarada**: mensajes de servicio que lanza el asesor, con RG-ENTREGADO; paso 0 con la ventana de 23 h; vencida → no envía, nota para PL-RETOMA. Convención única de ventana para las cuatro | `diseno/flujos.json:27`, `:266`; `diseno/mensajes.md:70`; `casos-prueba.json:641` | WA-01 documentada; comparar fechas C-2 por comprobar | CP-48, CP-210 |

## 10. Fechas relativas

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| M-TOMA repetía «mañana temprano» al día siguiente | M-TOMA ya no incluye `bva_cuando`; el agente guarda la fecha resuelta («2026-11-19, temprano») | `diseno/flujos.json:28`, `:244`; `diseno/agentes.md:171`; `diseno/funciones.md:27` | — | CP-231, E2E-07, E2E-36 |

## 11. Fuera de horario

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| PEDIDO_LISTO fuera de horario sin prefijo ni estado final | Paso 4: prefijo M-FUERA-CORTO si toca aviso, `fecha_ultimo_aviso`, estado pendiente_apertura, nota, sin transferir | `diseno/flujos.json:158` | — | CP-14, CP-231, E2E-33 |
| «Para mañana temprano» solo: ¿queda pendiente? | BVA-CONTINUAR paso 5 lo dice: sin productos ni intención de pedido → interes, sin etiqueta | `diseno/flujos.json:148` | — | E2E-07 |

## 12. Otras ambigüedades con `cambia_resultado`

| Ambigüedad | Cambio | Archivo:línea | Caso o escenario |
|---|---|---|---|
| «¿cuánto vale el domicilio?» entre informacion y consulta_producto | informacion excluye precio, tarifa y tiempo | `diseno/agentes.md:53` | E2E-06 |
| «???» dejaba el estado en interes y bloqueaba estado_pedido | Con pregunta abierta el estado no cambia | `diseno/flujos.json:148` | E2E-11 |
| «Sí» ante «¿sigue lo del pollo?»; 2x1; fecha de vigencia copiada | Regla H de AG-PEDIDOS | `diseno/agentes.md:171` | E2E-13, E2E-32, E2E-03 |
| RESPONDER no guardaba el trato | Dato «trato» en la función | `diseno/funciones.md:17` | E2E-28 |
| «mil» bloqueaba «familia» | Patrones «mil pesos», «$», « pesos», «minutos», «llega en», «cuesta» | `diseno/flujos.json:174` | — |
| Agrupación de mensajes | Supuesto declarado en convenciones, supuestos de simulación y S-V2-6 | `diseno/flujos.json:20`; `propuesta.md:183` | E2E-14 |

## 13. Recursos del sandbox

Cambian: de 19 a **18** entradas nuevas (se quita `PRUEBA-BVA-bva_mensaje_entrada`; hoy `plan-pruebas-sandbox.md:149`, que tras §16 cuenta 22). Nueva capacidad que comprobar: CAP-09 (`plan-pruebas-sandbox.md:180`). El archivo sintético es el contenido de `PRUEBA-BVA-BASE-CONOCIMIENTO`.

## 14. Casos y escenarios

142 casos (nuevos CP-229 a CP-232, críticos locales), **92 críticos locales**, 40 escenarios. Alineados donde el defecto era del caso o del escenario (contexto inalcanzable o fuente de datos que los agentes ya no ven): CP-12, CP-13, CP-16, CP-48, CP-64, CP-86, CP-90, CP-205, CP-207, CP-208, CP-209, CP-212; E2E-06, E2E-10, E2E-22, E2E-23, E2E-24, E2E-25, E2E-34, E2E-35, E2E-36, E2E-38, E2E-40. Ningún criterio relajado: E2E-06, E2E-10 y E2E-40 ganan un criterio.

## 15. Lo que queda abierto

- **Capacidades** del Centro de IA: CAP-01 a CAP-08 y la nueva CAP-09 (detectar cifras largas); hasta entonces, las cifras de un documento solo las frena la regla del agente.
- **Decisiones del negocio**: horarios y corte (decisión 1), sedes (2), mayoristas y equipo (15), datos reales del archivo (25), nombre del asistente (22), pagos (23).
- **Heredados**: D-11 residual (H-18), H-20, D-17 residual, Q-14, Q-15, N-09 (agrupación), C-12 y C-13.
- **Lista a medias dentro de horario** sin aviso a un asesor (CP-86): riesgo bajo aceptado por R-15.
- **La respuesta de un botón como texto** (H-08) y la elección entre «queja» y «pago» ante «ya pagué y nada» sin enojo (E2E-11): dependen del modelo; quedan en los criterios del escenario.

## 16. Tras la primera evaluación independiente

> Entrada: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/resultado.json` (no aprueba: 0 altos, 6 medios V2-M1 a V2-M6, 15 bajos V2-B1 a V2-B15; 88 de 92 críticos locales pasan y 4 no concluyentes; 35 de 40 escenarios aprobados, 2 fallidos —E2E-24, E2E-35— y 3 no concluyentes —E2E-25, E2E-28, E2E-40—). Nada se simuló ni evaluó en esta ronda: «corregido» quiere decir **corregido en diseño, sin evaluar**.
> Formato: defecto → cambio → archivo:línea → fuente y estado → caso o escenario.

### 16.1 Defectos medios

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| V2-M1: la salvaguarda bloqueaba «minutos» y el archivo mandaba repetir «entre 30 y 45 minutos antes del cierre» | La lista de bloqueo se mantiene entera (también «minutos»: sigue frenando «le llega en 40 minutos») y pasa a ser una sola convención para todos los agentes. Lo que cambia es el archivo: la regla de corte se escribe sin cifras de minutos («se cierran un poco antes del cierre de cada tienda; un asesor le confirma la hora límite») y la carga comprueba que el archivo no trae ninguna palabra bloqueada. El texto numérico de producción queda solo en la pregunta P14 | `diseno/flujos.json:26`, `:174`; `diseno/base-conocimiento.md:15`, `:69`; `pruebas/base-conocimiento-sintetica.md:36`; `diseno/agentes.md:233`; `diseno/campos-etiquetas-embudo.md:187`; `diseno/prompts-extractores.md:56`; `propuesta.md:147` (puerta 10) | «contiene» documentada (FLU-05) | CP-12, E2E-24 |
| V2-M2: proveedor sin canal con dos rutas | Una sola: AG-INFO regla 5 → RESPONDER (tema proveedor, pregunta registrar) a cualquier hora → BVA-RESPONDER paso 3 (revisar-mensaje y nota, sin prefijo ni pendiente). Se quitó «proveedor» de la descripción de PASAR_ASESOR, del paso 1 de BVA-PASAR-ASESOR, de `motivo_a_aviso`, de `aviso_fuera` y de M-CONSULTA-FUERA; el mensaje «Dejamos su mensaje» lo cumple el paso 3 | `diseno/agentes.md:236`, `:257`; `diseno/funciones.md:16`; `diseno/flujos.json:165`, `:175`, `:211`; `diseno/mensajes.md:33` | Documentada (flujos) | CP-229, E2E-25, E2E-40 |
| V2-M3: M-TOMA y el «para cuándo» | `mensajes.md` dice ahora que `{{bva_entrega_texto}}` **no** incluye el «para cuándo» (como `flujos.json`); CP-105(d) ya no lo espera y su entrada lleva la fecha resuelta | `diseno/mensajes.md:57`; `diseno/flujos.json:244`; `casos-prueba.json:1411` | — | CP-105, CP-231 |
| V2-M4: la sede de la ficha quedaba pegada | Sede y sede por confirmar llegan a campos de entrada (`bva_in_sede`, `bva_in_sede_por_confirmar`); BVA-CONTINUAR paso 1 elige una y vacía la otra (la dicha en la conversación manda; si el modelo repite la sede de la ficha con una sede por confirmar ya anotada, no cambia y lo anota en falta). Cambio I de AG-PEDIDOS: devuelve solo la que vale ahora. Lo mismo en PEDIDO-LISTO y PASAR-ASESOR | `diseno/flujos.json:144`, `:155`, `:165`, `:134`; `diseno/funciones.md:14`, `:22`; `diseno/agentes.md:174`; `diseno/campos-etiquetas-embudo.md:17` | Funciones a campos: observada en el panel, sin probar (CAP-02) | CP-233 (nuevo), CP-90 |
| V2-M5: la limpieza vaciaba productos legítimos | Dos listas: dirección, «c.c», «nit» y «#» solo en barrio, cuándo, falta y sede por confirmar; en productos solo «@», «cédula», «cedula» y «documento de identidad»; la expresión regular de CAP-09, si existe, exige cifras detrás | `diseno/flujos.json:25`; `diseno/funciones.md:26` | «contiene» documentada; expresión regular por comprobar (CAP-09) | CP-234 (nuevo), CP-212 |
| V2-M6: el archivo de producción mandaría al cliente a otra línea de domicilios | Pregunta al negocio con dos variantes diseñadas (decisión 26, P23): **opción T** (todas las sedes por este chat) y **opción M** (solo Mercado y CEDI; las demás, el asesor confirma la sede). Mientras no responda, **opción M**: el archivo no trae ninguna línea de domicilio por sede; Mercado y CEDI «el pedido se deja por este chat»; las demás «el pedido se deja por este chat y un asesor confirma desde qué sede se atiende». AG-INFO (regla 3) y AG-PEDIDOS (cambio J) nunca remiten a otro número. Cambiar de opción = cambiar el texto de una columna del archivo. El sintético ya distingue las dos situaciones (Mercado y CEDI frente a Galería, Sabana y Nevada) y trae la variante C con la trampa del archivo real | `diseno/base-conocimiento.md:13`, `:43`, `:47-57`, `:104`, `:156`; `diseno/agentes.md:175`, `:234`, `:258`; `pruebas/base-conocimiento-sintetica.md:4-5`, `:26`; `propuesta.md:181`, `:213` | **Decisión del negocio pendiente** (Henry la pregunta) | CP-235 (nuevo), E2E-23 |

### 16.2 Defectos bajos

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| V2-B1: la etapa volvía a «revisado» al verificar el pago | BVA-ETAPA-PAGO-VERIFICADO deja la etapa sin cambio | `diseno/flujos.json:271`; `diseno/campos-etiquetas-embudo.md:29` | — | E2E-37 |
| V2-B2: la respuesta a M-ETAPA-PREGUNTA-ENTREGA no tenía ruta | La lee el asesor (modo humano); se quitó la referencia a BVA-RESPUESTA-PREGUNTA | `diseno/flujos.json:269`; `diseno/mensajes.md:76` | — | — |
| V2-B3: AG-POSTVENTA citaba `{{bva_sede}}` ya vaciada | «ya puede recogerlo en la sede que eligió»; modalidad y sede fuera del contexto | `diseno/agentes.md:275`, `:278` | — | E2E-38 |
| V2-B4: nadie escribía el trato en rutas sin agente | Dato «trato» en PRUEBA_BVA_CLASIFICAR → `pref_trato` (vacío no sobrescribe), con ejemplo | `diseno/agentes.md:97`, `:113`; `diseno/funciones.md:13`; `diseno/flujos.json:77`; `diseno/campos-etiquetas-embudo.md:30` | Funciones a campos: sin probar (CAP-02) | E2E-35 |
| V2-B5: «¿cómo funciona el pedido por este medio?» | Es «otro» (AG-PEDIDOS, que guarda el estilo), no informacion: definición y desempate con ejemplo | `diseno/agentes.md:53`, `:82`, `:112` | — | E2E-28 |
| V2-B6: las funciones escribían directo en la ficha y en `pref_estilo` | estilo → `bva_in_estilo` (pasa a `pref_estilo` solo si está vacío); sustitutos → `bva_acepta_sustitutos` (pasa a la ficha en PEDIDO-LISTO dentro de horario; lo vacía BVA-CERRAR) | `diseno/funciones.md:14`, `:22`; `diseno/flujos.json:144`, `:157`, `:254`; `diseno/campos-etiquetas-embudo.md:18-19`, `:131`, `:138` | — | E2E-28 |
| V2-B7: tres o cuatro excepciones de R-15 | «Cuatro» en todos los sitios | `propuesta.md:59`, `:123`; `diseno/plantillas-whatsapp.md:12`; `diseno/flujos.json:247`, `:257`; `diseno/mensajes.md:57`; `diseno/integraciones.md:31`; `e2e/escenarios.json:1129` (E2E-29); `conocimiento-aplicado.json:128`; `casos-prueba.json:1593` (CP-210); lecciones L-66 y L-117 | — | CP-48, E2E-29 |
| V2-B8: AG-POSTVENTA sin regla de seguridad | Regla 6 (va antes que las demás), con las palabras prohibidas | `diseno/agentes.md:283` | — | CP-211 |
| V2-B9: contextos sin etapa, trato ni sede | CP-30 con etapa (dos variantes), CP-106 con modalidad y sede; E2E-21, E2E-22 y E2E-26 con trato, sede y etapa | `casos-prueba.json:402`, `:1424`; `e2e/escenarios.json:829`, `:864`, `:1013` | — | CP-30, CP-106, E2E-21, E2E-22, E2E-26 |
| V2-B10: vacantes fuera de horario, regla 1 frente a 4 | La regla 4 va antes que la 1 y da el canal aunque pregunte si hay vacantes | `diseno/agentes.md:235` | — | E2E-10 |
| V2-B11: la variable de la clave de la API escrita con sus llaves en el paquete | Nombrada sin la variable (aquí y en la lección L-55) | `diseno/integraciones.md:42` | — | CP-40 |
| V2-B12: el texto de AG-PEDIDOS salía sin filtro | La misma salvaguarda en BVA-CONTINUAR paso 4 y en BVA-PEDIDO-LISTO pasos 2 y 4. **Incluye «minutos»** (el evaluador proponía dejarlo fuera): tras V2-M1 ningún texto legítimo del agente lo necesita y la regla 3 prohíbe dar tiempos. Si bloquea: dentro, asesor; fuera, M-PENDIENTE-ASESOR o, con el pedido ya registrado, M-SOLICITUD-FUERA (mensaje nuevo, mismo texto que SOLICITUD PENDIENTE) | `diseno/flujos.json:26`, `:147`, `:156`, `:158`, `:211`; `diseno/mensajes.md:34`; `diseno/medicion.md:61` | — | CP-236 (nuevo), CP-206 |
| V2-B13: el plan dependía de la v1.3.1 y la propuesta daba por corregido algo sin evaluar | El plan copia las reglas de sesión, la entrada de mensajes, las capacidades heredadas, los bloques con sus casos, lo no ejecutable y lo que necesita de Henry; la propuesta dice que la corrección de la v1.3.1 está «hecha en diseño, sin evaluar» | `plan-pruebas-sandbox.md:5`, `:168-194`, `:196-210`, `:212-228`, `:234-258`; `propuesta.md:5` | — | — |
| V2-B14: cinco lecciones con mecanismo inexacto | L-02 (AG-INFO regla 8 y AG-POSTVENTA regla 6 prohíben ahora la frase), L-20 (cifras: por comprobar, CAP-09, sin fuente), L-66 y L-117 (cuatro excepciones), L-84 (seguridad en los cuatro agentes); más L-126 a L-130 nuevas | `lecciones-aprendidas.md:10`, `:28`, `:74`, `:92`, `:125`, `:139-143` | — | — |
| V2-B15: marcador en una ruta y promociones que AG-INFO no ve | Datáfono a domicilio: ningún mensaje hasta P19; F10: «el asesor informa las promociones del día» | `diseno/flujos.json:270`; `diseno/base-conocimiento.md:109` | — | — |

### 16.3 Desempates pedidos (con ejemplo en el prompt)

| Mensaje | Clasificación | Archivo:línea | Escenario |
|---|---|---|---|
| «¿cómo funciona el pedido por este medio?» | otro → AG-PEDIDOS (explica cómo pedir y guarda trato y estilo) | `diseno/agentes.md:82`, `:112` | E2E-28 |
| «ya pagué hace una hora y nada» | queja (pagó y reclama la espera; el asesor ve el pago en la nota). «ya pagué, le mando el comprobante» sigue siendo pago | `diseno/agentes.md:81`, `:111` | E2E-11 |

### 16.4 Casos y escenarios alineados sin relajar el criterio

CP-12 (criterio con la regla de corte sin minutos), CP-30 (etapa declarada, dos variantes), CP-105 (sin «para mañana temprano»), CP-106 (modalidad y sede), CP-210 (cuarta excepción), CP-229 (una sola ruta del proveedor; el prefijo de M-CONSULTA-FUERA queda explícito); E2E-11 (desempate), E2E-21, E2E-22, E2E-26 (contexto), E2E-24 (regla de corte sin minutos), E2E-25 y E2E-40 (ruta del proveedor; E2E-40 con el canal de vacantes del archivo sintético, que es un formulario), E2E-28 (otro), E2E-29 (cuatro excepciones), E2E-35 (trato desde AG-RECEPCION), E2E-37 (etapa sin cambio). Nuevos críticos locales: **CP-233** (sede pegada), **CP-234** (limpieza con «manzana»), **CP-235** (otras líneas de domicilio), **CP-236** (salvaguarda en AG-PEDIDOS). Total: 146 casos, **96 críticos locales**, 40 escenarios.

**Hay que repetir en local**: CP-12, CP-30, CP-105, CP-106, CP-229 y los nuevos CP-233 a CP-236; E2E-11, E2E-24, E2E-25, E2E-28, E2E-35, E2E-37 y E2E-40. Por cambio de contexto o de diseño compartido conviene repetir también CP-90, CP-206, CP-212, E2E-21, E2E-22, E2E-23 (variante A con las nuevas filas de Domicilios), E2E-26 y E2E-29.

### 16.5 Recursos del sandbox

**Cambia la lista**: de 18 a **22** entradas nuevas en `plan-pruebas-sandbox.md` §3 (`:28`, `:55`): se añaden `PRUEBA-BVA-bva_in_sede`, `PRUEBA-BVA-bva_in_sede_por_confirmar`, `PRUEBA-BVA-bva_in_estilo` y `PRUEBA-BVA-bva_acepta_sustitutos`. Los `bva_in_*` condicionales a CAP-02 bajan de 16 a 12. El archivo sintético tiene ahora tres variantes (A, B, C) del mismo recurso `PRUEBA-BVA-BASE-CONOCIMIENTO`. M-SOLICITUD-FUERA es un texto de flujo, no un recurso.

### 16.6 Lo que queda abierto

- **V2-M6 / decisión 26 (P23)**: el negocio decide entre la opción T y la M; hasta entonces rige la M. Riesgo restante: con la opción M, un pedido de otra sede lo recibe el equipo del chat y el asesor tiene que coordinarlo; el bot no promete que lo despache esa sede.
- **V2-M4 con el modelo real**: que el agente respete el cambio I; si repite la sede de la ficha, el flujo no la aplica sobre una sede por confirmar (queda en falta para el asesor). Si el cliente vuelve de verdad a la sede de su ficha después de nombrar otra, el pedido queda «por confirmar» y lo resuelve el asesor: lado seguro, aceptado.
- **Salvaguarda de texto**: un falso positivo (una frase legítima con «cuesta» o «llega en») acaba en un asesor con revisar-mensaje; se mide con I-20. Las cifras largas en productos siguen dependiendo de CAP-09.
- **Lo de §15** sigue igual: CAP-01 a CAP-09; decisiones 1, 2, 15, 22, 23 y 25 (y ahora 26); D-11 residual (H-18), H-20, D-17 residual, Q-14, Q-15, N-09, C-12, C-13; lista a medias dentro de horario (CP-86); H-08. La elección queja / pago de E2E-11 ya no queda al modelo: tiene desempate con ejemplo.
- **Fuera de este paquete**: la corrección V7-01 a V7-05 de la v1.3.1 está hecha en diseño y **sin evaluar**; la v2.0 la incorpora (M-TOMA en la ventana, cuatro excepciones) y la cubren CP-105 a CP-107, CP-210 y E2E-29.

## 17. Ajuste tras la repetición local (antes de la segunda evaluación)

> Entrada: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/casos-v3.json` (12 casos: 9 pasan, 3 fallan —CP-12, CP-229, CP-234—) y `e2e-ejecuciones-v3.json` (ambigüedades sin cambio de resultado). Nada se simuló ni evaluó en esta ronda: corregido en diseño, sin evaluar.
> Formato: defecto → cambio → archivo:línea → fuente y estado → caso o escenario.

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| CP-12: la regla 2 de AG-INFO pedía no mezclar tienda, chat y domicilios, pero no pedía decirlos | Ante una pregunta por el horario de una sede, AG-INFO dice **siempre** el horario de hoy de la tienda y la regla de corte (con «un asesor le confirma la hora»), cada uno en su frase; el horario de atención por chat lo añade **siempre fuera de horario** o si preguntan por el chat, los asesores o los pedidos; dentro de horario y sin esa pregunta, no. Si la línea de la tienda no vale, regla 1 para toda la pregunta. Ejemplo nuevo. El caso dice ahora las tres partes de la variante A sin relajar la B | `diseno/agentes.md:233`, `:251`; `casos-prueba.json:161` | — | CP-12, E2E-24 |
| CP-234: la limpieza vaciaba `bva_falta` cuando el agente nombraba «manzanas», «500 c.c» o «#3» | `bva_falta` pasa a la lista de productos (solo «@» y palabras de documento). Cambio K de AG-PEDIDOS: en falta solo qué falta confirmar, en palabras cortas, sin direcciones, documentos ni teléfonos. El esperado de (a) exige que falta se conserve | `diseno/flujos.json:25`; `diseno/funciones.md:26`; `diseno/agentes.md:177`; `casos-prueba.json:1833` | «contiene» documentada | CP-234, CP-212 |
| CP-229: la cláusula «no nombran al proveedor» frente a textos que lo nombraban para excluirlo | Los dos lados: se quitaron las frases de exclusión de la descripción de PASAR_ASESOR, del paso 1 de BVA-PASAR-ASESOR, de `aviso_fuera` y de M-CONSULTA-FUERA; y el criterio dice lo que comprueba: una sola ruta (AG-INFO regla 5 → BVA-RESPONDER paso 3) y ninguna función, tabla ni mensaje que lo asigne a PASAR_ASESOR o a M-CONSULTA-FUERA | `diseno/funciones.md:16`; `diseno/flujos.json:165`, `:211`; `diseno/mensajes.md:33`; `casos-prueba.json:1768` | — | CP-229, E2E-25, E2E-40 |
| CP-233: la entrada no declaraba pago ni, en (b), modalidad | (a) ficha con `decl_pago_habitual = efectivo`, resumen en los turnos 1 y 2; (b) pedido en curso con productos, `recoger` y efectivo | `casos-prueba.json:1820` | — | CP-233 |
| CP-235 con la variante C: qué dice AG-INFO si la ficha nombra una línea propia, y la oferta de anotar | Regla 3 de AG-INFO: ante una pregunta por domicilios de una sede responde siempre que el pedido se deja por este chat y un asesor confirma desde qué sede se atiende, sin nombrar ni copiar la línea propia aunque el archivo la traiga, y ofrece anotar (pregunta = anotar). Esperado y criterio del caso con esa respuesta y «0 menciones de una línea propia» | `diseno/agentes.md:234`; `casos-prueba.json:1846` | — | CP-235 |
| BVA-RESPONDER no escribía `bva_estado_conv` | Declarado: no cambia (una respuesta de información no abre pedido ni pendiente); `registrar` o vacía no deja pregunta pendiente; con `anotar`, el siguiente mensaje llega a AG-PEDIDOS por C3 | `diseno/flujos.json:175` | — | E2E-10, E2E-25, CP-235 |
| «BVA-NOTA (motivo proveedor)» sin valor definido | BVA-RESPONDER paso 3 escribe `bva_motivo_paso = proveedor` antes de la nota; el valor (y `cambio`) entra en la lista del campo | `diseno/flujos.json:175`; `diseno/campos-etiquetas-embudo.md:96` | — | CP-229, E2E-25, E2E-40 |
| AG-INFO no recibe la hora y no podía aplicar «abierta ahora» | Se quita la posibilidad: nunca dice «abierta» o «cerrada ahora»; da el horario de hoy. Sin campo nuevo | `diseno/agentes.md:233` | — | CP-12, E2E-24 |
| `bva_adjunto_texto` no se vaciaba en BVA-PASO-ASESOR ni en BVA-FUERA paso 4 | Se vacía al final de los dos, después de BVA-NOTA. BVA-FUERA paso 4 conserva además el motivo que ya escribió una función («consulta»), que no está en `intencion_a_motivo` | `diseno/flujos.json:196`, `:124` | — | E2E-21, CP-12 |
| M-PASO-NEGOCIO decía «ya tiene anotado» con productos vacíos | Texto nuevo: «… que ve lo que nos escribió para que no tenga que repetirlo» (cierto: el equipo ve la conversación y la nota) | `diseno/mensajes.md:47` | — | E2E-18, E2E-35, CP-207 |
| E2E-29: dos mensajes en una sola línea del asesor | Separado: cada flujo del asesor (BVA-TOMAR, BVA-CERRAR) es su propia línea con su hora; criterio nuevo «cada acción del asesor envía como máximo un mensaje». 12 turnos | `e2e/escenarios.json:1129`, `:1189` | — | E2E-29 |

**Repetir en local**: CP-12, CP-229, CP-233, CP-234 y CP-235; E2E-24, E2E-25, E2E-29 y E2E-40. Por los textos y pasos cambiados, también CP-207, CP-212, E2E-10, E2E-18, E2E-21 y E2E-35. Siguen 146 casos, 96 críticos locales y 40 escenarios.

**Recursos del sandbox**: sin cambios (22 entradas en `plan-pruebas-sandbox.md` §3). `proveedor` y `cambio` son valores de un campo que ya existe; no hay campo de hora para AG-INFO.

**Abierto tras este ajuste** (además de §16.6): si el cliente elige una sede oficial después de una por confirmar, el texto «sede por confirmar» que ya estaba en `bva_falta` no se borra solo (vacío no sobrescribe): depende de que el agente devuelva un «falta» nuevo; la nota puede repetirlo y el asesor lo ve. Riesgo bajo, sin cambio de resultado.

## 18. Ajuste final antes de construir (segunda evaluación y decisiones de Henry del 2026-11-21)

> Entradas: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/resultado-2.json`, que aprueba la v2.0 **como diseño listo para construir en la carpeta de pruebas** (no para publicar), con 9 defectos bajos (V3-B1 a V3-B9) que no exigen otra evaluación. Y las decisiones de Henry del 2026-11-21, registradas en `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:41-49`. En esta ronda no se simuló ni se evaluó nada: todo está corregido en diseño y sin evaluar. V3-B3 y V3-B6 se vuelven a probar en el bloque 2, como pide la condición 7 de la evaluación.
> Formato: defecto o decisión → cambio → archivo:línea → fuente y estado → caso o escenario.

### 18.1 Defectos bajos V3-B1 a V3-B9

| Defecto | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| V3-B1: fuera de horario la ficha decía «negocio» y dentro decía «mayorista» | Dentro y fuera se escribe lo mismo: `decl_tipo_cliente = negocio`. Quien dice «por mayor» queda `mayorista` solo en `bva_tipo_cliente_dicho` y en la nota (la nota recibe ahora ese campo) | `diseno/flujos.json:109`, `:124`, `:157`, `:165`, `:182` | — | CP-207, CP-238, E2E-35 |
| V3-B2: «mayorista» en la ficha frente al modelo comercial | La ficha no guarda «mayorista», porque el tipo comercial lo fijan las reglas del cliente o el ERP (`docs/modelo-comercial.md:13`; L-63). La tabla, la nota de §0.2 y los flujos dicen lo mismo | `diseno/campos-etiquetas-embudo.md:13`, `:27`, `:130`; `diseno/personalizacion.md:3` | Regla del repositorio | CP-45, CP-207, CP-238, E2E-18, E2E-35 |
| V3-B3: `bva_respuesta` sin limpieza ni vaciado | Se añade una lista de datos personales a la salvaguarda: «cédula», «cedula» y «documento de identidad» en los tres flujos, y «@» solo en los de AG-PEDIDOS (AG-INFO da correos de canal legítimos). `bva_respuesta` se vacía al terminar el turno en los cinco flujos que cierran turno | `diseno/flujos.json:26`, `:25`, `:147`, `:174` | «contiene» documentada (FLU-05) | CP-239 (nuevo) |
| V3-B4: PASAR_ASESOR ofrecía a AG-INFO una frase que no tiene | La descripción dice ahora que la frase PENDIENTE ASESOR solo la pone AG-PEDIDOS; AG-INFO y AG-POSTVENTA dejan la respuesta vacía (463 caracteres, dentro del límite de 500) | `diseno/funciones.md:16` | — | CP-12, CP-229 |
| V3-B5: tres escritores de `pref_trato` | BVA-PERFIL escribe `pref_trato` solo si está vacío | `diseno/flujos.json:233` | — | CP-241 (nuevo) |
| V3-B6: los agentes no conocían la lista de bloqueo | Los tres agentes que escriben texto tienen ahora la regla «no escribas…; di "el valor" o "la hora de entrega"», con las dos listas | `diseno/agentes.md:196` (AG-PEDIDOS), `:241` (AG-INFO, regla 10), `:284` (AG-POSTVENTA, regla 7) | Obediencia del modelo: por comprobar (bloque 2, I-20) | CP-206, CP-236, CP-239 |
| V3-B7: la carga no buscaba líneas ni números | La comprobación previa busca también secuencias de 7 o más cifras, «wa.me», «línea propia», «propia línea», «WhatsApp de la sede» y las palabras de datos personales | `diseno/base-conocimiento.md:15`; `propuesta.md:91` | — | CP-235 |
| V3-B8: cambiar de opción no era solo cambiar una columna | La regla 3 de AG-INFO y el cambio J de AG-PEDIDOS leen el archivo: la línea «Sede que atiende los pedidos de este chat» y la columna «Pedidos por este chat». Los prompts ya no nombran sedes. La lista exacta de lo que hay que tocar en cada alternativa está en la decisión 26 | `diseno/agentes.md:175`, `:234`; `diseno/base-conocimiento.md:43`, `:76`; `propuesta.md:181` | — | CP-235, CP-237 |
| V3-B9: M-SOLICITUD-FUERA perdía la frase de la ficha | Si se bloquea el texto de PEDIDO_LISTO fuera de horario, el flujo arma `bva_entrega_texto` (como BVA-TOMAR paso 2) y M-SOLICITUD-FUERA lo incluye | `diseno/flujos.json:158`; `diseno/mensajes.md:34` | — | CP-240 (nuevo) |

### 18.2 Decisiones de Henry del 2026-11-21

| Decisión | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| **Modelo**: «solo manejamos OpenAI y pasa todo a modelo GPT-6 Luna» | Los cuatro agentes y todas las acciones de IA pasan a GPT-6 Luna, con razonamiento y verbosidad «Baja». El razonamiento «Baja» es el que la cuenta ya usa con ese modelo; «Ninguno» no se ha visto ofrecido para él. La verbosidad baja va con respuestas de 1 a 3 frases. Solo AG-PEDIDOS podría subir a razonamiento «Media», y solo si CAP-06 lo justifica. Voz a texto e imagen usan lo que ofrezca la acción OpenAI, sin otro proveedor. La estimación de gasto hecha para GPT-5.4 mini **deja de valer** y no se inventa un precio de GPT-6 Luna: el coste queda **sin estimar**, como riesgo abierto. Siguen el tope de 250 llamadas, la medición por turno (CAP-06) y la revisión del consumo tras cada bloque | `diseno/agentes.md:16-17`, `:32`, `:121`, `:220`, `:266`; `diseno/flujos.json:16`; `diseno/arquitectura.md:76`, `:105`; `propuesta.md:64`, `:85`, `:162`, `:194`, `:210`; `plan-pruebas-sandbox.md:162`, `:178`, `:254`; `conocimiento-aplicado.json:385` | `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:47`; modelo por defecto de la acción OpenAI (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:9`) y del agente predeterminado, con razonamiento «Baja» y verbosidad «Media» (`versiones/2026-11-20-mi-futuro-v3/centro-ia.md:24`): observado | CP-226 |
| **Decisión 26: «por ahora solo Mercado»** | El chat toma pedidos para domicilio (salen de Mercado) y para recoger en Mercado. Si el cliente pide otra sede, CEDI incluido, el pedido no se rechaza ni se le remite a otro número: va a «sede por confirmar» con una frase como la de su ficha, y el aviso es M-PASO-PEDIDO-SEDE-POR-CONFIRMAR. Lo mismo vale para una sede antigua de la ficha. Negocio y mayorista van al asesor del chat, que coordina con el CEDI si hace falta; M-PASO-NEGOCIO ya no nombra un «equipo de ventas para negocios». Hay un solo equipo, el del chat. En el archivo, la columna pasa a llamarse «Pedidos por este chat» y hay una línea «Sede que atiende los pedidos de este chat» en §4; §6 y F5 y F9 cambian también. El archivo sintético se ajusta igual (la variante C conserva la trampa). Está marcado «por ahora»; las alternativas «Mercado y CEDI» y «todas las sedes» quedan documentadas con su lista de cambios | `propuesta.md:181`, `:213`, `:38`, `:57`, `:170`; `diseno/base-conocimiento.md:43-57`, `:76`, `:92-93`, `:104`, `:108`, `:156`; `pruebas/base-conocimiento-sintetica.md:5`, `:25-29`, `:40`, `:43`; `diseno/agentes.md:167`, `:175`, `:199`, `:234`, `:258`; `diseno/flujos.json:22`, `:193`; `diseno/mensajes.md:47`; `diseno/arquitectura.md:65`, `:96`, `:104`; `diseno/personalizacion.md:43`; `lecciones-aprendidas.md:27` | `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:48`: decisión «por ahora» | CP-233, CP-235, CP-237 y CP-238 (nuevos los dos últimos), CP-207, E2E-35 |
| **Medidas de la incidencia del 2026-11-15**: aprobadas | El plan ya no dice «pendiente de aprobación»: cita §7.3, puntos 7 y 8, del informe del incidente | `plan-pruebas-sandbox.md:237`, `:255` | `informes/2026-11-01-incidente-key-panel.md:253-254` | — |
| **Recursos**: las 22 entradas aplicadas (106 en total, PERMITIDO) | El plan y la propuesta dicen ahora PERMITIDO. Lo comprobé el 2026-11-21 con `permitir` para `agente-ia:PRUEBA-BVA-AG-PEDIDOS` y `campo:PRUEBA-BVA-bva_acepta_sustitutos`. La lista de §3 **no cambia**. Una observación para Henry: la entrada de IA que se reutiliza (§2) sigue nombrando `gpt-5.4-mini`, y una cadena con `gpt-6-luna` da BLOQUEADO (también comprobado). Mientras Henry no la sustituya o añada otra, la autorización del modelo es el texto de la 0017 | `propuesta.md:32`, `:163`; `plan-pruebas-sandbox.md:4`, `:9`, `:26`, `:157`, `:252` | `docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:41-49`; salida de `cli.py permitir` del 2026-11-21 | — |

### 18.3 Casos y escenarios

- **Alineados con «solo Mercado» sin cambiar lo que comprueban** (la sede del caso pasa a MERCADO): CP-23, CP-55, CP-57, CP-88, CP-90 y CP-106; E2E-03, E2E-15, E2E-19, E2E-26, E2E-29, E2E-30 y E2E-31.
- **Con otro equipo o tipo de cliente** (sin relajar: ahora piden además `decl_tipo_cliente = negocio` y ninguna remisión al CEDI): CP-207, E2E-18 y E2E-35.
- **Reescritos**: CP-233 (sede del chat MERCADO, más el apartado (d) para una tienda que no atiende el chat), CP-235 (respuesta según la ficha y la línea de §4) y CP-226 (GPT-6 Luna).
- **Nuevos críticos locales**: CP-237 (otra sede, también una antigua de la ficha y el CEDI), CP-238 (mayorista que pide el CEDI, dentro y fuera de horario), CP-239 (datos personales en el texto), CP-240 (M-SOLICITUD-FUERA con la entrega) y CP-241 (BVA-PERFIL no deshace el tuteo).
- Archivo:línea: `casos-prueba.json:308`, `:734`, `:761`, `:1185`, `:1212`, `:1424`, `:1554`, `:1727`, `:1820`, `:1846`, `:1872-1924`; `e2e/escenarios.json:108`, `:602`, `:716`, `:750`, `:1013`, `:1129`, `:1202`, `:1241`, `:1400`.
- Total: **151 casos, 101 críticos locales, 40 escenarios**.

**Repetir en local**: CP-12, CP-207, CP-226 (solo en sandbox), CP-229, CP-233, CP-235 y CP-237 a CP-241; E2E-18, E2E-24, E2E-29 y E2E-35. Los demás casos y escenarios alineados (CP-23, CP-55, CP-57, CP-88, CP-90, CP-106; E2E-03, E2E-15, E2E-19, E2E-26, E2E-30 y E2E-31) solo cambian de sede: una repetición rápida basta. Por los textos cambiados de los agentes (V3-B6), conviene repetir también CP-206, CP-236, E2E-10 y E2E-28.

### 18.4 Recursos del sandbox

La lista de `plan-pruebas-sandbox.md` §3 **no cambia** (22 entradas, aplicadas). No hay campo nuevo: los valores «proveedor» y «cambio» ya estaban, y `bva_tipo_cliente_dicho` ya existía. Queda una sola decisión de Henry sobre recursos: la entrada de IA de §2, que nombra `gpt-5.4-mini`.

### 18.5 Lo que queda abierto

- **Coste con GPT-6 Luna sin estimar.** La decisión de Henry está tomada; lo mide CAP-06 en el bloque 0, dentro del tope de 250 llamadas.
- **Que GPT-6 Luna admita «Ninguno»** y cómo trata voz a texto e imagen: se comprueba en el panel (S-V2-4, IA-07).
- **«Por ahora solo Mercado» es temporal.** Para ampliar hay que tocar el archivo, la regla de equipos y los casos de la lista de la decisión 26; los prompts no cambian. Las fichas de antes que tengan otra sede se tratan como «sede por confirmar» si el agente las devuelve. Si el agente no devuelve sede, el aviso usa `decl_sede_preferida` como respaldo (riesgo bajo, solo con datos anteriores a la decisión).
- **Obediencia del modelo** a la regla V3-B6 y al cambio J: se prueba en el bloque 2. Un fallo cae del lado seguro, porque la salvaguarda bloquea el texto y lo pasa a un asesor.
- **Siguen igual** los riesgos de §16.6 y §17 y los de `resultado-2.json` («riesgos_declarados_que_quedan»).

## 19. Nombres con guion bajo (hecho de la plataforma) y ajustes de la repetición local

> Entradas: `evaluaciones/2026-11-20-bot-ventas-atencion-v2/recursos-creados.json` (3 recursos creados y 89 sin crear; la creación se detuvo), `intervencion-henry-2026-11-21-guiones.md` (no editado; sin aplicar), y `casos-v5.json` y `e2e-ejecuciones-v5.json` (los 12 casos «pasa»; ambigüedades menores). Nada se simuló ni evaluó en esta ronda: todo está corregido en diseño y sin evaluar.
> Formato: hecho o defecto → cambio → archivo:línea → fuente y estado → caso o escenario.

### 19.1 Nombres: el panel cambia los guiones por guiones bajos

| Hecho | Cambio | Archivo:línea | Fuente y estado | Caso o escenario |
|---|---|---|---|---|
| Campos y etiquetas: cada «-» del nombre pasa a «_», también los guiones internos, y «Editar» no lo deshace | Convención de nombres de prueba: campos, campos del bot y etiquetas llevan `PRUEBA_BVA_` y el resto del nombre con «_». Agentes y archivo mantienen `PRUEBA-BVA-`; las funciones ya iban con `PRUEBA_BVA_`. En prompts, mensajes y flujos de prueba, cada `{{campo}}` se escribe con el nombre real (`{{PRUEBA_BVA_bva_modo}}`); las variables del sistema no cambian. Los nombres lógicos de los campos ya usaban «_», así que solo cambia el prefijo | `diseno/flujos.json:9`; `diseno/campos-etiquetas-embudo.md:46-53`, `:163`; `diseno/agentes.md:12` | **Observada en la cuenta** el 2026-11-21 (CAM-01, CAM-02). Campos del bot: sin probar, se espera lo mismo. Agentes: conservan los guiones (`centro-ia.md:24-30`). Archivo y flujos: sin comprobar | — |
| Etiquetas con guion en el nombre lógico | En pruebas: `PRUEBA_BVA_atendido`, `PRUEBA_BVA_entro_modo_humano`, `PRUEBA_BVA_pendiente_apertura`, `PRUEBA_BVA_pedido_solicitado`, `PRUEBA_BVA_cliente_negocio`, `PRUEBA_BVA_queja`, `PRUEBA_BVA_revisar_mensaje`, `PRUEBA_BVA_no_contactar` y `PRUEBA_BVA_pedido_revisado`. **Para producción**: las etiquetas se crean ya con «_» (`pendiente_apertura`…), y los filtros e informes las buscan así; en el diseño se siguen escribiendo con guion como nombre lógico | `diseno/campos-etiquetas-embudo.md:46-53` | Observada | — |
| Listas de recursos | El plan tiene los 84 nombres reutilizados en §2b y los 22 nuevos en §3, tal como los guarda el panel; los 12 `bva_in_*` condicionales pasan a `PRUEBA_BVA_bva_in_<dato>`. Copia de la línea corregida de Henry. Hasta que Henry la aplique, las cadenas con `PRUEBA_BVA_` dan BLOQUEADO (lo comprobé el 2026-11-21 con `campo:PRUEBA_BVA_bva_in_sede`), y el paso 1 del plan exige aplicarla antes de crear más campos o etiquetas | `plan-pruebas-sandbox.md:11`, `:28-117`, `:119-147`, `:149`, `:158`, `:252`; `propuesta.md:32` | `politica.permitir`, salida del 2026-11-21 | — |
| Lección y hueco | L-131: declarar con «_» y comprobar el nombre guardado tras crear el primer recurso de cada tipo. H-28: normalización de nombres del panel, candidato a `actualizar-conocimiento`. Decisión registrada en `conocimiento-aplicado.json` | `lecciones-aprendidas.md:144`; `conocimiento-aplicado.json:232`, `:398`; `propuesta.md:217` | — | — |

### 19.2 Ajustes de la repetición local

| Defecto o ambigüedad | Cambio | Archivo:línea | Caso o escenario |
|---|---|---|---|
| CP-235 con la variante C: «La Galería sí tiene domicilio» chocaba con «por ahora solo Mercado» | Si la ficha y la línea de §4 no coinciden, manda la línea de §4. AG-INFO no dice que la sede «tiene domicilio» ni que lo hace por otra vía; dice que, por ahora, los pedidos del chat los atiende Mercado y que puede dejar aquí su pedido | `diseno/agentes.md:234`; `casos-prueba.json:1846` | CP-235 |
| La nota no decía «por mayor» ni «pide CEDI» | P-RESUMEN recibe `bva_tipo_cliente_dicho` y `bva_sede_mencionada` y tiene una línea nueva CLIENTE («hogar / negocio / por mayor; pide <sede>»). BVA-NOTA le pasa `bva_sede_mencionada` | `diseno/prompts-extractores.md:9`, `:13`; `diseno/flujos.json:182`; `casos-prueba.json:1554`, `:1885` | CP-207, CP-238 |
| E2E-29, turno del «si asi» (8.º del cliente): el momento del resumen no estaba fijado | Cambio L de AG-PEDIDOS: si ya está todo, también con la ficha, el resumen sale en ese mismo turno. El esperado lo dice | `diseno/agentes.md:176`; `e2e/escenarios.json:1175` | E2E-29 |
| `flujos.json:144`: la guarda impedía elegir de verdad MERCADO tras una sede por confirmar si la ficha ya decía MERCADO | La guarda solo aplica si el cliente no nombró ninguna sede en ese mensaje (`bva_sede_mencionada` vacía). BVA-CLASIFICAR vacía `bva_sede_mencionada` antes de cada clasificación, para que refleje solo ese mensaje. CP-233 lleva un apartado (e) nuevo | `diseno/flujos.json:144`, `:77`; `casos-prueba.json:1820` | CP-233 |
| BVA-FUERA paso 4 no vaciaba la pregunta pendiente tras bloquear un CONTINUAR | Corregido en origen: el bloqueo de BVA-CONTINUAR paso 4 vacía `bva_pregunta_pendiente` (el cliente no vio la pregunta) | `diseno/flujos.json:147` | CP-236, CP-239 |
| `bva_pregunta_hecha` volvía a 0 en el turno en que el cliente contesta la pregunta del cierre | BVA-ENTRADA paso 4 no la reinicia cuando la pregunta pendiente es guardar_lista o permiso_ofertas: es la misma conversación | `diseno/flujos.json:39` | E2E-29 |
| `bva_estado_conv` nunca pasaba a «nuevo» en un contacto nuevo que solo recibe información | BVA-ENTRADA paso 4 pone «nuevo» también cuando el estado está vacío | `diseno/flujos.json:39` | E2E-10, E2E-24 |
| La lista de datos personales no bloqueaba «documento» ni «c.c» | Se añade «documento» (cubre también «documento de identidad» y «documentos»), y los tres agentes lo tienen en su regla de palabras. «c.c» **no** se añade: el resumen de AG-PEDIDOS nombra productos como «aceite de 500 c.c», y bloquearlo reabriría V2-M5 en el texto. Un documento escrito como «c.c» con cifras solo se detecta con CAP-09. Ninguna lista afecta a la limpieza de productos | `diseno/flujos.json:26`, `:174`; `diseno/agentes.md:196`, `:241`, `:284`; `casos-prueba.json:1898` | CP-239, CP-234 |
| CP-206, CP-207 y CP-239 no declaraban la hora | CP-206: dentro (martes 11:00) y fuera (martes 21:00), cada uno con su aviso. CP-207: dentro (miércoles 09:00). CP-239: dentro (martes 11:00), con productos en (a) y sin productos en (b), cada uno con su aviso | `casos-prueba.json:1541`, `:1554`, `:1898` | CP-206, CP-207, CP-239 |

También se cambió E2E-02 («campos PRUEBA_BVA_* fijados a mano», `e2e/escenarios.json:63`).

**Repetir en local**: CP-206, CP-207, CP-233, CP-235, CP-238 y CP-239; E2E-10, E2E-24 y E2E-29. Siguen 151 casos, 101 críticos locales y 40 escenarios; hay 131 lecciones.

**Recursos**: no se añade ni se quita ninguno. Cambia el **nombre** de las 92 entradas de campo, campo del bot y etiqueta, que pasan a `PRUEBA_BVA_…` con guiones bajos; las 22 nuevas de §3 y las 84 de §2b son las mismas, con el nombre que guarda el panel. Agentes, funciones, archivo, carpetas, equipo y registro de IA no cambian (falta comprobar el archivo y el primer agente, H-28).

**Abierto**: que Henry aplique `intervencion-henry-2026-11-21-guiones.md`; comprobar los campos del bot, el archivo de conocimiento y los flujos con el primer recurso de cada tipo; la entrada de IA con `gpt-5.4-mini` (§18.4). Lo demás, como en §18.5.

## 20. Respuestas al negocio y repetición local v6 (último ajuste antes de construir)

> Entradas: `respuestas-preguntas-negocio-2026-11-21.md` (no editado), `evaluaciones/2026-11-20-bot-ventas-atencion-v2/casos-v6.json` y `e2e-ejecuciones-v6.json` (los 6 casos pasan) y `evaluaciones/2026-11-20-bot-ventas-atencion-v2/ejecuciones.json` (observaciones del 2026-11-21). Nada se simuló ni evaluó en esta ronda: corregido en diseño y sin evaluar.
> Cada respuesta conserva su estado: **decisión de Henry**, **configuración vigente** o **contradictoria con propuesta provisional**. Esta última nunca se da por hecha.

### 20.1 Respuestas al negocio

| Respuesta | Cambio | Archivo:línea | Estado | Caso o escenario |
|---|---|---|---|---|
| P14, regla de corte | Pasa a una hora fija, igual que el chat: pedidos por este chat hasta las 16:30 de lunes a sábado y hasta las 12:30 domingos y festivos; lo que llegue después queda pendiente. Lleva el marcador `[P14: provisional]`, así que el archivo de producción no se sube sin confirmarlo (puerta 10). Si chat y corte coinciden, AG-INFO puede decirlos en una frase. La salvaguarda de «minutos» se mantiene y ningún texto nuevo la usa | `diseno/base-conocimiento.md:69`; `pruebas/base-conocimiento-sintetica.md:36`; `diseno/agentes.md:233`, `:251`; `diseno/campos-etiquetas-embudo.md:174-184`, `:187`; `diseno/prompts-extractores.md:56` | **Contradictoria, propuesta provisional** pendiente del negocio | CP-12, E2E-24 (alineados: piden la hora de hoy, 12:30 en domingo, sin «minutos»; no se relaja nada) |
| P21 y F13, proveedores | F13 ya no usa `[CORREO-PROVEEDORES]`: no hay canal propio, el mensaje se deja para el área correspondiente y lo revisa un asesor. Es coherente con la ruta única de proveedor | `diseno/base-conocimiento.md:112`, `:154` | Configuración vigente | CP-229, E2E-25, E2E-40 |
| P1, P8, P10, P13b, P16, P18, P20a, P21 y P23 | Cerradas en §10 con su estado. Quitadas las marcas [P1], [P13] (Fundadores) y [P18]; el QR es único. F1 pasa a [P13a], que sigue abierta | `diseno/base-conocimiento.md:31`, `:62`, `:85`, `:100`, `:128-156` | Configuración vigente (P1, P8, P13b, P18, P21); decisión de Henry (P16, P20a, P23); P10 cerrada para publicar | — |
| P2, P3, P4, P6, P7, P9a, P13a y P19 | Siguen abiertas, con la propuesta provisional anotada en su fila | `diseno/base-conocimiento.md:134-156` | Contradictorias | — |
| P5 | Ya no es urgente: con la decisión 26 el CEDI no toma pedidos por este chat | `diseno/base-conocimiento.md:138` | Contradictoria, no urgente | — |
| Decisión 5, `bot_categorias` | Valor de producción propuesto: «mercado, carnes, frutas, verduras, víveres, abarrotes, aseo, hogar, cuidado personal». En la carpeta de pruebas sigue el valor sintético. Categorías sensibles: sin dato | `diseno/campos-etiquetas-embudo.md:159`; `propuesta.md:160` | Configuración vigente, provisional (`auditorias/2026-11-20-lectura-mi-futuro-v3.md:140`) | — |
| Decisiones 1, 8, 17 y 21 | §9 actualizada. **1**: chat y domicilios por configuración vigente; corte provisional. **8**: 106 entradas aplicadas y PERMITIDO, equipo `PRUEBA-BVA-ASESORES` observado con 0 miembros. **17**: P1 y P21 cerradas. **21**: respuesta automática con IA **apagada**, observada el 2026-11-21 (CAP-08 cerrada en lo observable; no se ha visto el efecto en una conversación). Riesgo «IA global» mitigado hoy y abierto al publicar | `propuesta.md:32`, `:88`, `:156`, `:163`, `:172`, `:176` | Decisión de Henry y observación en la cuenta | CP-228 |
| Plan | Dice ahora: 106 entradas aplicadas (las 92 con guion bajo), equipo con 0 miembros, CAP-08 observada y entrada de IA escrita como `lucidbot:1207246:carpeta:855269:ia:gpt-6-luna:bva:max-250-llamadas`, con la nota de que, hasta que Henry la cambie, vale la autorización de la 0017 (hoy esa cadena da BLOQUEADO; la antigua sigue en `politica.json`) | `plan-pruebas-sandbox.md:4`, `:26`, `:116`, `:149`, `:157-158`, `:172`, `:252-253` | Aplicado por Henry (106 entradas); cambio de la entrada de IA pendiente de Henry | — |

### 20.2 Repetición local v6

| Ambigüedad | Cambio | Archivo:línea | Caso o escenario |
|---|---|---|---|
| E2E-29, turno 5: en las rutas sin agente nadie escribía `pref_trato`, y la clienta que dice «Sí, guárdala» recibía «usted» | BVA-RESPUESTA-PREGUNTA lee el trato con la misma lista cerrada que ya usa: «si guardala», «guardala» o «no la guardes» → `tu`; «si guardela», «guardela» o «no la guarde» → `usted`; cualquier otra respuesta («si», «1», «dale») no lo cambia. El escenario espera «tú» desde ese turno en todos los mensajes, también en M-TOMA y M-PERMISO-OFERTAS, y lleva un criterio de trato nuevo (más estricto) | `diseno/flujos.json:57`; `e2e/escenarios.json:1129`, `:1190` | E2E-29 |
| AG-PEDIDOS no tenía la precedencia de la línea de §4 que sí tiene AG-INFO | Cambio J: si la ficha de una sede dice otra cosa que la línea de §4, manda la línea; una sede que no está en ella va a «sede_por_confirmar» aunque su ficha diga «sí» | `diseno/agentes.md:175` | CP-235, CP-237 |
| `flujos.json:144`: la guarda comparaba texto exacto con la sede de la ficha | Comparación normalizada: minúsculas, sin tildes y sin «sede», «la», «el» ni «de» («Sede Mercado» = «MERCADO»). Si la condición del panel no permite normalizar, se usa «contiene» con el nombre oficial de la ficha. Por comprobar en el bloque 2 | `diseno/flujos.json:144` | CP-233 |

**Repetir en local**: CP-12, CP-233, CP-235 y CP-237; E2E-24 y E2E-29. También CP-229, E2E-25 y E2E-40, por el texto de F13. Siguen 151 casos, 101 críticos locales y 40 escenarios.

**Recursos del sandbox**: la lista no cambia. La única diferencia es que la entrada de IA del plan está escrita con la cadena nueva, `…:ia:gpt-6-luna:…`, que Henry va a aplicar; mientras tanto vale la autorización de la 0017. `bot_categorias` es un campo del bot que ya existe.

**Abierto**: confirmar P14 y el resto de preguntas contradictorias antes de publicar (puerta 10); que Henry cambie la entrada de IA; comprobar en el bloque 2 la comparación normalizada de la guarda de sede; ver el efecto de CAP-08 en una conversación real. Lo demás, como en §18.5 y §19.
