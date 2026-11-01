# Mi Futuro: cambio mínimo de P-2 y P-3 según lo comprobado (preparado, **no aplicado**)

**Fecha**: 2026-11-01 · **Tarea**: T-20261101-05 · **Plataforma**: solo LucidBot · **Nivel**: preparar (2). Aplicar es una escritura externa (nivel 3), bloqueada hoy por la etapa del proyecto.
> **Borrador sin entregar ni evaluar.** Depende de T-20261101-04, cuya lectura no pasó la 1.ª evaluación. En particular, M6 a M8 deben revisarse con la causa que falta: la espera tras el aviso no caduca, así que «seguimos fuera» llega incluso dentro del horario. M1 y M5 deben revisarse con las esperas de OpenAI que no caducan.

**Base**:
- Lo comprobado en `../auditorias/2026-11-01-lectura-v1-v6.md` (T-20261101-04).
- La decisión comercial de Henry para P-2 (`../autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md` §1).
- Los hallazgos de `../auditorias/2026-10-31-consolidado-200.md`.

**Sustituye** la sección 4 de `2026-11-01-p3-implementacion.md`, cuyos componentes eran hipótesis.
**No se modifica producción. No se crean copias ni se activan flujos en la cuenta real.**

## 1. Qué cambia respecto a la propuesta anterior
- **C2 era innecesario.** Las instrucciones de «Generar texto» ya incluyen las reglas que pedía: no repetir la bienvenida, tratar los mensajes pendientes como una sola solicitud, conservar lo indicado y priorizar la solicitud sobre el saludo. El cambio mínimo ataca la causa probable: los mensajes se parten entre ejecuciones y la rama B no tiene salida.
- **C4 tiene otra causa.** La función Conectar_Asesor deriva a «Espera» y emite `{{Mensaje}}`. Las instrucciones piden «respuesta visible: ninguna», y «Espera» no envía nada. El cliente queda sin confirmación de que se le deriva (conv-0150).
- **C6 y C8 se retiran.**
  - C6: no existe un ajuste de pausa. El modo humano ya lo asignan los flujos de destino, y la repetición aparece cuando la conversación vuelve a «Inicial» tras «Cerrar».
  - C8: ningún texto observado necesita el Default Agent para explicarse.
- **El aviso de fuera de horario está en «Inicial»**, no en FLUJO FUERA DE HORARIO.

## 2. Cambios mínimos
Componentes por nombre e id de flujo. Todos se harían en el entorno de pruebas (§4) y no en la cuenta real.

### P-3
| # | Cambio | Antes [Comprobado en config.] | Después (propuesto) | Componente | Casos |
|---|---|---|---|---|---|
| M1 | Una bienvenida por conversación activa | «Send Message BIENVENIDA #5» se envía sin condición cada vez que la conversación entra en «Inicial» | Condición previa: se envía solo si el campo `fecha_ultima_bienvenida` está vacío o es más antiguo que la ventana B-6. Tras enviarla, se guarda la fecha | «Inicial» v3 (1778196538813): nodo nuevo de condición y acción «Establecer campo» | P3-04, P3-05, P3-06, P3-09, P3-11 |
| M2 | Agrupar los mensajes de una misma solicitud | Retraso de respuesta del bot: 15 s | Subirlo a 30 s, valor inicial para probar en el entorno de pruebas, no definitivo. Se mide si desaparecen las respuestas partidas | Ajustes > General > Retraso de respuesta del bot | P3-03, P3-06, P3-07 |
| M3 | Confirmar la derivación | Conectar_Asesor → «Espera» emite `{{Mensaje}}`; sin texto visible confirmado | Mensaje fijo en la función: «Recibimos tu solicitud. Un asesor la revisa y te responde por este chat.» (sin plazo, sin confirmar existencias, precio ni entrega) | Función de IA Conectar_Asesor (es de la cuenta: comprobar antes que no la usa otro flujo) | P3-08, P3-10 |
| M4 | Salida de la rama «otras sedes» | «Send Message OTRAS SEDES #1» vuelve a OpenAI (B) sin contador ni salida a «Espera» | El mismo patrón de la rama A: «Incrementar Intentos» y la condición «Intentos > 1» → «Espera» | «Inicial» v3, rama B | P3-02, P3-07 |
| M5 | Regla de saludo con historial | Instrucciones A y B, PASO 5: «Cuéntanos qué necesitas 😊» si todos los mensajes pendientes son un saludo | Añadir al PASO 5: «Si en la conversación reciente hay una solicitud del cliente que aún no se ha derivado, no es un saludo simple: aplica el paso que corresponda a esa solicitud». «Recordar conversación» ya está activo | «Generar texto» A y B de «Inicial» v3 | P3-01, P3-03, P3-07 |

### P-2 (decisión de Henry del 2026-11-01)
| # | Regla de Henry | Antes [Comprobado en config.] | Después (propuesto) | Componente | Casos |
|---|---|---|---|---|---|
| M6 | 3, 4 y 1. Recoger y dejar pendiente, sin confirmar ni prometer hora | El aviso pide «vuelve a escribirnos dentro de nuestro horario» | Nuevo texto (borrador): «🌙 En este momento estamos fuera del horario de atención por chat. Puedes dejarnos aquí tu solicitud y la dejamos pendiente para que un asesor la revise cuando retome la atención. Todavía no confirmamos existencias, precio, pago ni entrega.» No da hora de respuesta. El horario de domicilios se quita hasta validar P-1 | «Inicial» v3, «Enviar Fuera Horario #3» | P2-01, P2-07, P2-08, P2-09 |
| M7 | 1 y 2. Conservar lo indicado y pedir solo lo que falte | Si el cliente responde, recibe «Gracias por tu mensaje… seguimos fuera… vuelve a escribirnos» | Se sustituye ese mensaje por una acción OpenAI de fuera de horario con instrucciones nuevas (D). Esa acción reconoce lo pedido sin repetírselo, pide **solo** los datos mínimos que falten (lista por definir con Henry, §5), no confirma nada y no da hora. Ante un agradecimiento o una despedida no envía aviso (regla 6). Guarda la solicitud en `solicitud_pendiente` y pone la etiqueta `pendiente-apertura` | «Inicial» v3, rama fuera de horario; campo y etiqueta nuevos | P2-02, P2-03, P2-07, P2-08 |
| M8 | 6. Un «Gracias» no reinicia el aviso | Cada entrada en «Inicial» fuera de horario envía el aviso | Condición previa al aviso: no se envía si `fecha_ultimo_aviso` es del mismo periodo de cierre. Tras enviarlo, se guarda la fecha | «Inicial» v3; campo nuevo | P2-11, P3-11 |
| M9 | 5. No archivar automáticamente una solicitud pendiente | FLUJO FUERA DE HORARIO espera 11 o 12 h y llama a «Cerrar», que archiva | Se quita la llamada a «Cerrar» tras la espera. La conversación queda asignada a «4. FUERA DE HORARIO» y en atención humana hasta que un asesor la cierre | FLUJO FUERA DE HORARIO (1786314177338) | P2-10 |

**Fuera del mínimo**:
- La palabra clave «MifuturoV2» → «InicialV2» (sin leer).
- El flujo protegido.
- Los horarios por sede (P-1, pendiente de validación).
- Los textos de FLUJO VENTAS: dicen «confirme su pedido» y «Ya le confirmamos si hay», que no prometen precio ni entrega. Pueden revisarse en otra iteración.

## 3. Pruebas
**Comprobaciones locales** (se ejecutan hoy con `python -m unittest discover -s pruebas -p test_mi_futuro_casos_p1_p3.py`):
- la estructura y los identificadores de los casos;
- que los datos son sintéticos;
- que los textos propuestos de P-2 y P-3 no contienen frases prohibidas, no confirman existencias, precio, pago, pedido ni entrega, y no prometen una hora de respuesta;
- que cada regla de Henry tiene al menos un caso;
- que ningún caso figura como ejecutado.

**Verifican el documento, no el bot.**

**Pruebas de comportamiento** (no ejecutadas): los casos del JSON con `tipo_prueba = comportamiento`, incluidos P2-07 a P2-11 de las reglas de Henry. Solo en el entorno de §4. Criterio de paso:
- cada caso cumple su «esperado» y no envía nada de su lista «prohibido»;
- en M2, menos respuestas partidas que con 15 s en la misma batería sintética.

## 4. Entorno de pruebas propuesto
**Recomendación: una cuenta de LucidBot aparte, solo para pruebas**, a nombre de TIC Digital Services o de Mi Futuro según decida Henry. Se registra en `recursos_sandbox` de `clientes/mi-futuro/politica.json`.

| Elemento | Propuesta |
|---|---|
| Cuenta | Cuenta nueva de LucidBot, sin contactos reales ni conexión con la cuenta de producción |
| Canal | Chat web de la cuenta o un número de WhatsApp de pruebas propio. Nunca el número de Mi Futuro |
| Contenido | Réplica de «Inicial» v3, Espera, FLUJO FUERA DE HORARIO, FLUJO ASESOR, FLUJO VENTAS, FLUJO COTIZAR, FLUJO VACANTES, Cerrar y las funciones Conectar_Asesor, ASESOR, VACANTE, VENTA y COTIZAR. Primero tal como están (línea base) y después con M1 a M9. [Por comprobar]: si LucidBot permite exportar o duplicar flujos entre cuentas («generateSingleUseLink» o plantillas, `conocimiento/lucidbot/api-swagger.md`). Si no, se reconstruyen a mano desde la lectura |
| Integraciones | Clave propia de OpenAI para pruebas, que configura Henry (nunca se pide en el chat). La hoja de Google de «Obtener fila» se sustituye por una hoja sintética |
| Horario | Las condiciones de horario se prueban cambiando la hora de corte en la réplica, no esperando a la noche |
| Datos | Solo los mensajes sintéticos del JSON de casos |
| Registro | Cada ejecución se guarda en `clientes/mi-futuro/evaluaciones/` con fecha, caso, mensajes enviados y recibidos, y resultado |

**Descartados**:
- **«Modo desarrollo» de la cuenta real**: el bot deja de atender a los clientes.
- **Flujos de prueba con una etiqueta en la cuenta real**, como hoy «PruebaLucidSales»: implican escribir en producción, y Henry no lo autoriza por ahora.

**Lo que hace falta de Henry para montarlo**:
- autorizar la cuenta de pruebas y su coste, si lo tiene;
- autorizar el canal de pruebas;
- configurar personalmente la clave de OpenAI.

Después, un cambio registrado en `politica.json` (`recursos_sandbox`) para que la política permita `prueba_sandbox` sobre ese recurso.

## 5. Datos que dependen de Henry
- **Datos mínimos fuera de horario** (M7): qué pedir si falta. Es la siguiente pregunta comercial.
- **Ventana de conversación activa** (B-6), que usan M1 y M8.
- **Texto definitivo** de M3 y M6.
- **Horarios por sede y de atención humana** (P-1). Hasta validarlos, ningún mensaje promete una hora.

## 6. Reversión
| Componente | Qué se guarda antes | Cómo se revierte |
|---|---|---|
| «Inicial» v3 y FLUJO FUERA DE HORARIO | La versión publicada actual. El editor tiene «Versiones del Flujo» (`conocimiento/lucidbot/capacidades.md` fila 7) y, además, la exportación literal de las instrucciones A y B (fuera de Git si contienen datos) | Restaurar la versión anterior desde «Versiones del Flujo» |
| Función Conectar_Asesor | Su mensaje actual (`{{Mensaje}}`) | Volver a ese valor |
| Retraso de respuesta | 15 s | Volver a 15 s |
| Campos y etiqueta nuevos (`fecha_ultima_bienvenida`, `fecha_ultimo_aviso`, `solicitud_pendiente`, `pendiente-apertura`) | Lista de lo creado | Dejar de usarlos. No se borran hasta confirmar que nada depende de ellos |

**Riesgo de M9**: sin archivo automático, las conversaciones de fuera de horario se acumulan en «4. FUERA DE HORARIO» hasta que un asesor las cierre. Henry lo eligió (regla 5). Conviene medir el volumen en las primeras 48 h.

## 7. Requisitos antes de aplicar en producción
1. Pruebas de comportamiento superadas en el entorno de §4, con su registro.
2. Los datos de §5.
3. Una decisión registrada de Henry, el cambio de etapa (`ETAPA_NIVEL_MAXIMO` en `herramientas/botops/politica.py`) y el nivel en `politica.json`.
4. La autorización de nivel 3 para publicar, con las puertas de `docs/politica-autonomia.md`.

## Estado
- **Preparado**: este documento, los casos y las comprobaciones locales.
- **Probado con simulaciones**: nada.
- **Probado en real**: nada.
- **Pendiente**: el entorno de pruebas, los datos de §5 y la revisión de Henry.
