# Informe gerencial de Neumocesar: metodología, definiciones y fuentes (borrador del 2026-11-10)

**Estado:** metodología preparada; **sin datos**. No hay ninguna cifra calculada: la lectura del panel está bloqueada hasta que exista `politica.json` (`../../autorizaciones/2026-11-10-politica-inicial-pendiente.md`). Alcance autorizado: `../../autorizaciones/2026-11-10-ampliacion-informe-gerencial.md` (NEU-A01).

## 1. Periodo, zona y corte
- **Principal:** 2025-11-01 00:00 a 2026-10-31 23:59:59, `America/Bogota` (UTC−05:00, sin horario de verano).
- **Adicional:** 2026-11-01 hasta el instante de extracción («corte»), presentado aparte como **mes incompleto**; nunca se suma a los 12 meses ni se compara con ellos sin advertencia.
- Toda marca de tiempo se convierte a Bogotá antes de asignar día, hora o mes. Si una fuente no declara su zona, se registra como supuesto y se comprueba con un evento de hora conocida.

## 2. Unidades (no se mezclan)
| Unidad | Definición |
|---|---|
| **Contacto** | Identificador de contacto de la fuente, seudonimizado (`c-…`). Una persona con dos canales puede ser dos contactos: se dice así, no se fusiona |
| **Conversación** | La que defina la fuente (identificador propio). Se asigna al mes de su primer evento |
| **Sesión** | Solo si la fuente no trae conversaciones: eventos de un contacto separados por menos de **24 h** de inactividad (parámetro `--ventana-sesion`). Se rotula «sesión», nunca «conversación» |
| **Mensaje** | Un evento de mensaje entrante o saliente. Se asigna al mes de su marca de tiempo |

## 3. Esquema de entrada minimizado (lo que lee el cálculo)
Archivos CSV UTF-8 en `DESARROLLOS_IA/neumocesar/minimizado/`, producidos desde las exportaciones por adaptadores que se escriben **después** de ver su formato real (no se inventa el formato de LucidBot).

**`eventos.csv`** — una fila por evento:

| Columna | Contenido |
|---|---|
| `contacto` | Seudónimo `c-NNNN` |
| `conversacion` | Seudónimo `v-NNNN` o vacío (entonces se usan sesiones) |
| `canal` | `whatsapp`, `instagram`, `messenger`, `web`, `telegram`, `otro` |
| `ts` | ISO 8601 con desfase (`2026-03-04T09:15:00-05:00`) |
| `tipo` | `entrante`, `saliente_bot`, `saliente_humano`, `saliente_sin_clasificar`, `derivacion`, `asignacion`, `cierre_manual`, `cierre_automatico`, `archivado`, `reapertura`, `error`, `no_soportado`, `cita_solicitada`, `cita_confirmada`, `cita_reprogramada`, `cita_cancelada`, `encuesta` |
| `actor` | Seudónimo de asesor `a-NN` (solo salientes humanas y asignaciones) |
| `equipo` | Seudónimo de equipo `e-NN` o vacío |
| `valor` | Solo `encuesta`: puntuación numérica |
| `fuente` | Nombre del archivo de origen |

**`cobertura.csv`** — `fuente,desde,hasta`: qué intervalo cubre realmente cada fuente. Un mes fuera de cobertura queda **sin dato** (vacío), nunca 0. Un mes dentro de cobertura sin eventos sí es 0.

**`respuestas_humanas.csv`** (opcional, de `GET /inbox/admins/replies`): `actor,contacto,contact_message_at,agent_reply_at,response_time,msg_en_horario,resp_en_horario`.

**`panel_totales.csv`** (conciliación): `mes,indicador,valor`, copiados de Analíticas del panel para el mismo rango.

**`horario.json`** (opcional): horario de atención **confirmado** (lo dicta Henry desde Ajustes). Sin él, todo indicador «dentro/fuera de horario» es «No disponible», salvo los marcadores booleanos que trae la API de respuestas humanas.

## 4. Reglas de cálculo
- **Primera respuesta del bot:** primer `saliente_bot` posterior al primer `entrante` de la conversación.
- **Primera respuesta humana:** primer `saliente_humano` posterior al primer `entrante`. **Nunca** cuenta un `saliente_bot` ni un `saliente_sin_clasificar`.
- **Derivación → respuesta humana:** desde cada `derivacion` hasta el siguiente `saliente_humano` de la misma conversación. Sin evento `derivacion`, el indicador es «No disponible» (no se infiere).
- **Asignación → respuesta humana:** igual, desde `asignacion`.
- **Cierre:** solo con `cierre_manual` o `cierre_automatico`. `archivado` se cuenta aparte y **no** equivale a resuelto.
- **Estadísticos:** n, mediana, promedio y percentil 90 (rango más cercano: el valor en la posición ⌈0,9·n⌉ de la lista ordenada). Siempre con su n.
- **Intervalos de espera:** <1 min · 1–5 min · 5–15 min · 15–60 min · 1–4 h · 4–24 h · >24 h (límite inferior incluido).
- **Pendientes al corte:** conversaciones cuyo último mensaje es `entrante` sin saliente posterior; antigüedad = corte − ese mensaje, con los mismos intervalos. Las esperas de las respondidas **no incluyen** la espera final de las pendientes: se informan juntas.
- **Tipo de atención:** solo bot (salientes solo del bot) · solo humanos · mixta · sin respuesta. `saliente_sin_clasificar` deja la conversación como «no clasificable», no como bot.
- **Contacto nuevo en el mes:** su primer evento de toda la cobertura cae en ese mes; recurrente si ya tenía eventos antes. En el primer mes de cobertura no se distingue (no hay historia previa): se marca.
- **Variación mensual:** (mes − mes anterior) / mes anterior; vacía si alguno no tiene dato o el anterior es 0. **Promedio diario:** total del mes / días del mes (noviembre de 2026: días transcurridos hasta el corte).
- **Picos:** entrantes por día de la semana × hora (Bogotá).
- **Tiempo calendario** siempre; **tiempo hábil** solo con `horario.json` confirmado.
- **Asesores:** solo seudónimos; sus tiempos se presentan con carga, horario y asignaciones, y con la advertencia de que no son una evaluación individual.
- **Conciliación:** por mes e indicador, diferencia absoluta y relativa frente a `panel_totales.csv`; toda diferencia >2 % se explica (retención, duplicados, zona horaria, definición distinta).
- **Ninguna extrapolación:** una muestra no se proyecta a 12 meses; un mes sin fuente no se rellena.

### Decisiones de implementación (2026-11-10)
El cálculo las escribe además en `meta.decisiones` de `resultados.json`. Las principales:
- Un mes solo tiene dato si la cobertura lo cubre **entero**; cubierto en parte = sin dato (`meses_cobertura_parcial`).
- Si alguna fila no trae `conversacion`, todo se agrupa en **sesiones** (no se mezclan unidades).
- El total del periodo suma solo meses con dato y declara `meses_con_dato`; en contactos cuenta contactos distintos.
- Un tipo de evento que no aparece nunca en la fuente da «No disponible», no 0: no se distingue «no registrado» de «cero».
- A09 se mide desde el primer evento de la conversación hasta el primer cierre manual o automático.
- **Pendientes**: se informan el total, las abiertas y las cerradas o archivadas sin respuesta, por separado; archivada no es resuelta.
- **Canales**: la cobertura es la unión de las fuentes de eventos. Si una exportación cubre solo algunos canales, un 0 en otro canal puede ser falta de fuente: el informe lo advierte y la cobertura debe declararse por fuente.
- Tiempo hábil: no implementado; solo tiempo calendario.
- El PDF lleva siempre la marca de borrador salvo con `--final`, que exige una evaluación independiente que haya validado las cifras, fuentes no sintéticas y explicación de cada diferencia de conciliación; el texto libre pasa por `redactar()`.

## 5. Minimización (antes de que nada llegue al modelo)
1. Las exportaciones originales se guardan en `DESARROLLOS_IA/neumocesar/fuentes/` (fuera de Git). El modelo no las lee completas.
2. Un adaptador local, sin IA, lee solo las columnas de metadatos (identificador, fecha, canal, estado, tipo de emisor, asignación) y descarta **sin leer** las de texto, nombre, teléfono, documento, correo, adjuntos y campos personalizados.
3. Seudónimos con HMAC-SHA256 y una sal local que no sale de esa carpeta; la tabla de correspondencias no se crea.
4. Se comprueba con recuentos (no con contenido) que la salida no tiene columnas de texto libre ni patrones de teléfono, correo o documento; si los tiene, se detiene.
5. Solo `minimizado/` llega al cálculo.

## 6. Entregables
| Entregable | Dónde |
|---|---|
| Metodología y matriz de indicadores (sin datos) | Aquí (Git) |
| Cálculo reproducible | `herramientas/botops/metricas_atencion.py` + pruebas sintéticas |
| Tablas agregadas CSV, `resultados.json`, PDF | `DESARROLLOS_IA/neumocesar/entregables/` (fuera de Git) |
