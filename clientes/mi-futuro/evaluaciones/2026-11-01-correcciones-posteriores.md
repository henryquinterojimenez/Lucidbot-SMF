# Mi Futuro: evaluación de las correcciones posteriores a T-20261101-01 y T-20261101-02

**Fecha**: 2026-11-01 · **Tarea**: T-20261101-03 · **Cliente**: mi-futuro · **Evaluador**: evaluador-independiente
**Alcance**: solo las correcciones hechas después de las dos aprobaciones, sobre las versiones confirmadas en Git: `d1a265e..91fc07d` (consolidado y propuesta P1-P3) y `4b13ff3~1..4b13ff3` (propuestas y `pruebas/test_mi_futuro_casos_p1_p3.py`). No se repitió la auditoría. Los archivos evaluados no tienen diferencias entre `4b13ff3` y la copia de trabajo.
**Fuentes de contraste**: la muestra guardada en `evidencia-mi-futuro/auditoria-conversaciones/` (solo lectura). El análisis de la muestra coincide con `indice.json` en las 200 conversaciones: identificador, archivo, número de mensajes y última actividad. También se usaron los informes del 2026-10-30, `politica.json`, `herramientas/botops/politica.py` y el registro del supervisor. No se abrió ninguna carpeta «privado», no se accedió a LucidBot ni a servicios externos y no se citan datos personales.

## Resultado: **APROBADO**
No hay hallazgos de gravedad alta. Las 15 correcciones resuelven su hallazgo. Las cifras de la tabla 2.1 coinciden exactamente con la muestra. Quedan **2 hallazgos medios y 10 bajos nuevos**. Todos son de trazabilidad o de redacción y ninguno afecta a producción.

## 1. Corrección → veredicto

### 1.1 Posteriores a T-20261101-01 (`91fc07d`)
| Corrección | ¿Resuelve? | ¿Introduce error? | ¿Coherente? |
|---|---|---|---|
| (media) Bloque 1 extraído el 2026-10-30 (consolidado l. 58) | **Sí.** `2026-10-30-muestra-real.md` fecha la extracción de las 20 conversaciones el 30; los bloques 2 a 10 llevan fecha del 31. La última actividad va del 2026-10-02 al 2026-10-30, según `indice.json` | No | Sí, con l. 25 («última actividad entre el 2 y el 30») |
| (baja) Qué evaluaciones contrastaron con la muestra (l. 71-76) | **Sí.** Coincide con el registro del supervisor: T-20261031-06 y los bloques 2 a 10 trabajaron con la muestra; la evaluación de T-20261031-16 trabajó con los informes | **Sí, N-11** (l. 73 frente a l. 63) | Parcial, ver N-11 |
| (baja) «21 no se retomaron» en la propuesta P1-P3 (l. 115) | **Sí.** Dice «sin seguimiento observado en el periodo revisado» y remite a §2.1 | No | Sí con el consolidado (l. 50, 58-60, 85). Falta la marca de «no evaluado», ver N-12 |
| (baja) Remisión a §2.1 en la fila «PAGO CONFIRMADO» (l. 54) | **Sí.** Recuento en la muestra: 16 conversaciones en los bloques 2 a 10 y 4 en el bloque 1 (las 4 citadas), 20 en total | No | Sí |

### 1.2 Posteriores a T-20261101-02 (`4b13ff3`, `2026-11-01-p3-implementacion.md` salvo indicación)
| Corrección | ¿Resuelve? | ¿Introduce error? | ¿Coherente? |
|---|---|---|---|
| Tabla 2.1, «Espera» sin 2.º intento en al menos 8 de 18 (l. 35) | **Sí.** «Espera» aparece en 20 mensajes y 18 conversaciones. En 11 de las 18, el mensaje sigue a la bienvenida sin «Cuéntanos» previo en el tramo guardado, incluidas conv-0066, 0077, 0081 y 0143. «Al menos 8» es prudente y correcto | No | Sí; queda marcado como **débil** y remite a V-3 |
| Tabla 2.1, «seguimos fuera» 13 / 12, hasta unas 15 y 18,5 h (l. 38) | **Sí.** 13 mensajes en 12 conversaciones. Desde el aviso previo pasan 15,1 h en conv-0045 y 18,5 h en conv-0053 | No | Sí |
| Tabla 2.1, respuestas libres 23 / 21 con 20 textos (l. 43) | **Sí.** 23 mensajes, 21 conversaciones y 20 textos distintos; solo «Claro, un asesor se va a conectar…» se repite (4 veces) | No | Sí |
| Tabla 2.1, «Cuéntanos» 158 / 77 (l. 32) | **Sí.** 155 + 3 de la variante «¡Cuéntanos…», todas en conv-0188, en 77 conversaciones. El resto de filas también coincide: 247/183, 61/53, 34/25, 18/16, 12/7, 11/11, 9/9, 8/8 y 4/3 | No | Sí con C2 (l. 83) y con el consolidado (53 avisos) |
| V-6 y descripción por sede de «Generar texto» (l. 21-22, 56) | **Sí.** Coincide con `2026-10-30-recorrido-y-confirmacion.md` l. 22, 32 y 50 | **Sí, N-3 y N-5** | Parcial |
| Relación 3.1-3.7 y aviso de 3.7 asignado a P-2 con P3-11 (l. 68-77) | **Sí** en este documento. P3-11 existe y cita el cambio 3.7 | **Sí, N-10** (la propuesta P1-P3 no recoge el cambio en P-2) | Parcial |
| conv-0175 (l. 84) | **Sí.** La solicitud aparece dos veces, con similitud de 0,91; la segunda vez llega después de 5 «Cuéntanos qué necesitas» | No | Sí con P3-10 |
| Criterio de «solo saludo» (l. 83; JSON `textos_propuestos_p3.saludo_sin_solicitud`, `uso_textos_propuestos_p3`) | **Sí.** Define el texto, retira «Cuéntanos» y el texto no contiene ninguna frase prohibida (lo comprueba una prueba) | No | Sí |
| Comprobaciones locales ampliadas (l. 94-100; prueba) | **Sí.** Hay 11 comprobaciones y pasan | **Sí, N-1** (el comando documentado falla) **y N-9** | Parcial |
| P3-12 y relación cambio-caso (l. 80-89; JSON) | **P3-12, sí**: C6 → P3-12, con `silencio_esperado`. **Relación cambio-caso, no del todo**: ver N-2 | **Sí, N-2** | No del todo |
| Propuesta P1-P3 con 23 casos (P1-P3 l. 129, 163, 187) | **Sí.** El JSON tiene 23 casos, con identificadores únicos | **Sí, N-4** (cabecera del documento P-3) | Parcial |
| Copia v4 como escritura externa (l. 109, 121) | **Sí.** Es coherente con la alta de T-20261031-04 y con `recursos_sandbox: []` | **Sí, N-6** (ubicación de la etapa) | Sí, salvo N-6 |
| Textos solo dentro de horario (l. 91; JSON `uso_textos_propuestos_p3`) | **Sí** | **Sí, N-7 y N-8** | Parcial |

## 2. Hallazgos nuevos
| # | Gravedad | Dónde | Hallazgo | Corrección mínima |
|---|---|---|---|---|
| N-1 | **Media** | `2026-11-01-p3-implementacion.md` l. 94 | El comando documentado `python -m unittest pruebas.test_mi_futuro_casos_p1_p3` **falla**: `ModuleNotFoundError: No module named 'base'`, porque `pruebas/` no es un paquete. Quien lo ejecute verá un ERROR y puede creer que fallan las comprobaciones. Sí funciona `discover`, también con `-p test_mi_futuro_casos_p1_p3.py` (11 OK) | Cambiar el comando por `python -m unittest discover -s pruebas -p test_mi_futuro_casos_p1_p3.py` |
| N-2 | **Media** | `2026-11-01-p3-implementacion.md` l. 86 (y l. 82, 83, 88) | En la relación cambio-caso, C5 (agradecimientos) remite a **P3-03**, que es un pedido tras «Buenos días». El caso de «¡Con gusto!» como máximo una vez es **P3-04**. Además, C1 no incluye P3-04 ni P3-05, que prohíben repetir la bienvenida; C2 no incluye P3-01 ni P3-03, que prohíben «Cuéntanos»; y P3-05 trata de la ventana de bienvenida (C1) más que de la agrupación (C7) | C5 → «P3-04, P3-09». Añadir P3-04 y P3-05 a C1, y P3-01 y P3-03 a C2. Revisar si P3-05 corresponde a C7 |
| N-3 | Baja | `2026-11-01-p3-implementacion.md` l. 21 | Dice «no se revisaron las funciones de la cuenta». Sí se leyeron los 38 nombres y su estado (`2026-10-30-auditoria-tecnica.md` l. 26; recorrido l. 96). Lo que falta es su contenido | «no se revisó el contenido de las 38 funciones (solo nombres y estado)» |
| N-4 | Baja | `2026-11-01-p3-implementacion.md` l. 6 | La cabecera dice «casos P3-01 a P3-10», pero ya existen P3-11 y P3-12 (l. 102) | «casos P3-01 a P3-12» |
| N-5 | Baja | `2026-11-01-p3-implementacion.md` l. 55 | Una línea en blanco separa V-6 de la tabla 2.2. En Markdown, V-6 se muestra como texto suelto, sin encabezado | Quitar la línea 55 |
| N-6 | Baja | `2026-11-01-p3-implementacion.md` l. 121 | Habla del «cambio de etapa en `politica.json`». La etapa está en `herramientas/botops/politica.py` (`ETAPA_NIVEL_MAXIMO`, que `docs/politica-autonomia.md` llama `etapa_global`). En `politica.json` están el nivel y `recursos_sandbox` | «… el cambio de etapa (`herramientas/botops/politica.py`) y del nivel en `politica.json`…» |
| N-7 | Baja | l. 91 frente al JSON `uso_textos_propuestos_p3` | El documento limita a dentro de horario dos textos («Un asesor te responde en breve» y «Te comunico con un asesor.»), pero el JSON limita **todos** los textos de P-3. P3-11 (martes 16:45, después del cierre) admite a la vez un «¡Con gusto!» | Igualar el alcance y aclarar si «¡Con gusto!» se permite fuera de horario |
| N-8 | Baja | JSON P3-09 y P3-11 | El «esperado» dice «sin bienvenida y sin aviso» / «ni bienvenida ni aviso». Sin embargo, ambos textos están en `prohibido_repetido`, que tolera uno, y no en `prohibido`. El criterio de paso (l. 104) exige además el «esperado», así que no hay contradicción, pero la lista comprobable es más laxa | Pasar «mensaje de bienvenida de la cuenta» y «aviso de fuera de horario» a `prohibido` en P3-09 y P3-11 |
| N-9 | Baja | l. 95-98 y JSON `separacion.comprobaciones_locales` | La lista de comprobaciones no menciona dos de las añadidas: que los textos no confirman existencias, precio ni entrega, y que el uso está restringido a dentro de horario y existen P3-08 a P3-12 | Añadir esas dos líneas |
| N-10 | Baja | `2026-10-31-p1-p3-horarios-fuera-horario-respuestas.md` l. 114-121 y 125 | El aviso tras un «Gracias» u «Ok» después del cierre se asigna a P-2 solo en el documento P-3 (l. 77). La sección P-2 de la propuesta P1-P3 no recoge ese cambio, y 3.7 sigue entero bajo P-3. Quien implemente P-2 desde esa propuesta puede pasarlo por alto | Añadir a la sección P-2 un cambio (p. ej. 2.9) con la condición y el caso P3-11, o una remisión en 3.7 |
| N-11 | Baja | `2026-10-31-consolidado-200.md` l. 73 frente a l. 63 | La l. 73 dice que T-20261101-01 contrastó las cifras de §2.1 con la muestra, pero la l. 63 sigue diciendo que el recuento de 4 conversaciones del bloque 1 «no tiene evaluación independiente». El recuento es correcto: 4, en las conversaciones citadas | Ajustar una de las dos frases para que digan lo mismo |
| N-12 | Baja | P1-P3 l. 115; consolidado l. 127 | La corrección de «21 no se retomaron» en la propuesta P1-P3 no lleva marca de «no evaluada». La nota del consolidado enumera 1 media y 2 bajas, sin esta tercera baja | Añadir la marca en la propuesta o mencionarla en la nota de l. 127 |

## 3. Pruebas ejecutadas (resultado real)
- `python -m unittest discover -s pruebas`, sin `-X utf8`, en la copia de trabajo. Los archivos evaluados son idénticos a `4b13ff3`:
  `Ran 740 tests in 117.061s` · `OK (skipped=1)`.
  La entrega registró 739. La diferencia es compatible con la prueba que se añadió después, `test_casos_p3_nuevos_y_uso_de_textos`.
- `python -m unittest discover -s pruebas -p test_mi_futuro_casos_p1_p3.py -v`: `Ran 11 tests` · `OK`.
- `python -m unittest pruebas.test_mi_futuro_casos_p1_p3` (el comando documentado en l. 94): `FAILED (errors=1)`, `ModuleNotFoundError: No module named 'base'` (N-1).
- Contraste con la muestra: un script local, sin red, contó los textos del bot por conversación y comprobó las horas. Sus resultados figuran en la tabla 1.2. El script y la copia del JSON se borraron del directorio temporal al terminar.

## 4. Límites
- La separación entre lo anterior y lo posterior a cada aprobación se hizo con las notas finales de cada documento y el registro del supervisor. `4b13ff3` contiene también la entrega original, y Git no conserva la versión intermedia aprobada.
- No se contrastó con el panel ni con las conversaciones sin minimizar.
