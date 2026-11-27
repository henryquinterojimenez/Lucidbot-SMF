# Bot nuevo de ventas y atención para Mi Futuro (BVA v1.3.1)

> **Sucedida por la v2.0 (2026-11-20)**: por encargo de Henry («aprovechar los agentes de IA al máximo»), el diseño continúa en `propuestas/2026-11-20-bot-ventas-atencion-v2/`, que traslada o cita todo lo que sigue valiendo de esta versión. Esta carpeta queda como referencia y como vuelta atrás si una capacidad del Centro de IA falla en la prueba.
> Cliente: `mi-futuro` · cuenta de LucidBot 1207246 · Tarea T-20261117-01 · 2026-11-17 · Procedimiento PROC-CONSTRUIR-BOT-v1 (fases 0 a 6) · Estado: **propuesto**. Nada está construido, probado ni publicado. **El bot actual no se toca.**
> **Versión 1.3.1 (2026-11-20, T-20261120-01)**: la sexta evaluación aprobó la v1.3 **como diseño listo para construir** en `PRUEBAS-BVA-2026-11` (`evaluaciones/2026-11-17-bot-ventas-atencion/resultado-6.json`; no es aprobación para publicar ni prueba en la plataforma). Esta versión corrige sus cuatro bajos (V6-01 a V6-04) e incorpora la **decisión 11 de Henry** (2026-11-20): «El asesor debe tener un flujo que traiga sus datos de usuario y saludo para que el cliente sepa con quién está hablando». BVA-TOMAR envía el saludo M-TOMA con el nombre del asesor; la parte de decisión de D-11 queda cerrada y su prueba en la plataforma sigue pendiente. Detalle en `correcciones-2026-11-20.md`. Nada simulado ni evaluado en esta ronda.
> **v1.3.1, tras la séptima evaluación (2026-11-20)**: `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-7.json` retiró la aprobación por dos medios: M-TOMA no estaba declarado como excepción a R-15 ni limitado a la ventana de 24 h (V7-01), y la continuación C2 podía convertir una queja en pedido (V7-02). Corregidos, con los bajos V7-03 a V7-05. Se incorporan los horarios de 11 sedes y la regla de corte de pedidos leídos en el flujo «Inicial» (`auditorias/2026-11-20-lectura-horarios-inicial.md`; observado en la configuración vigente, indicado por Henry como fuente; pendiente de confirmar vigencia con el negocio). Detalle en `correcciones-2026-11-20.md` §7. Nada simulado ni evaluado.
> **Versión 1.3, corrección tras la cuarta evaluación (2026-11-19)**: `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-4.json` (sin defectos altos; 9 medios). Primera de las dos rondas autorizadas por Henry. Cierra en el diseño Q-01 a Q-07, D-17 y la mayoría de los bajos; interruptores de decisión apagados por defecto para «lo de siempre» y el permiso de ofertas; intención `datos_personales`; promociones solo vigentes. **D-11 sigue abierto** (decisión de Henry). Detalle en `correcciones-2026-11-19.md` §5. Nada simulado ni evaluado en esta ronda.
> **Versión 1.3 (2026-11-19, T-20261119-01, encargo de Henry)**: tras `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-3.json` (24 aprobados, 0 fallidos, 4 no concluyentes): cierra P-01, N-03/D-02, N-10/D-15, P-02 a P-10, N-11 y las ambigüedades con `cambia_resultado` (`correcciones-2026-11-19.md`); cubre el plan del 2026-11-16 y los hallazgos de auditoría con una matriz (`cobertura-plan-y-auditoria.md`); añade el permiso de ofertas (solo captura, sin envíos), la venta sugerida y la oferta según gustos solo con permiso; carpeta de pruebas propia `PRUEBAS-BVA-2026-11` (cambio de Henry). **D-11 sigue abierto** (decisión de Henry). Nada simulado ni evaluado en esta ronda.
> **Versión 1.2 (2026-11-18, segunda corrección)**: tras `evaluaciones/2026-11-17-bot-ventas-atencion/resultado-2.json` (sin defectos altos; N-01 a N-17 y residuos de D-02, D-11, D-14, D-15, D-17): `correcciones-2026-11-18.md` §6.
> **Versión 1.1 (2026-11-18)**: corregida tras la evaluación independiente no aprobada (`evaluaciones/2026-11-17-bot-ventas-atencion/resultado.json`), con autorización de Henry para la ronda de corrección. Defectos D-01 a D-20 y fallos de fase 7: `correcciones-2026-11-18.md`.
> Encargo de Henry (2026-11-17): diseñar un chatbot nuevo, en paralelo, que mejore el actual, aprenda de todos los errores auditados y venda más atendiendo a cada cliente como le gusta.
> Este paquete **parte del trabajo previo y lo conserva**: el plan del 2026-11-16 (`propuestas/2026-11-16-plan-mejora-atencion-ventas/`), el diseño P-2/P-3 aprobado (`propuestas/2026-11-04-alternativa-sencilla-p2-p3.md`), el borrador del agente de supermercado (`propuestas/2026-10-30-agente-ventas-supermercado.md`) y el plan de la carpeta de pruebas (`propuestas/2026-11-08-construccion-p2p3-carpeta.md`). Los cita; no los sustituye.
> Rutas relativas a `clientes/mi-futuro/` salvo `conocimiento/`, `docs/` y `.claude/`. PROC:n = `conocimiento/lucidbot/procedimientos/lucidbot.md`, línea n.

## Índice del paquete

| Archivo | Contenido |
|---|---|
| `lecciones-aprendidas.md` | 113 lecciones: error → fuente → regla → caso (L-103 a L-113, de las evaluaciones del propio diseño) |
| `correcciones-2026-11-18.md` | Primera y segunda corrección (v1.1 y v1.2): defecto → cambio → archivo:línea → caso |
| `diseno/arquitectura.md` | Recorrido, estados, prioridades y capacidades que usa |
| `diseno/flujos.json` | Los 13 flujos paso a paso, con código y estado de cada capacidad, y las tablas clave → campo y motivo → aviso |
| `diseno/prompts.md` | Prompts completos: clasificador, agente de pedidos, resumen, perfil, horario, imagen |
| `diseno/mensajes.md` | Todos los mensajes fijos y las respuestas guardadas del asesor |
| `diseno/campos-etiquetas-embudo.md` | Campos, etiquetas, embudo y atribución |
| `diseno/personalizacion.md` | Cómo se adapta a cada cliente |
| `diseno/plantillas-whatsapp.md` | Plantillas, categoría y costo (sin verificar) |
| `diseno/integraciones.md` | Dueño de cada dato y automatismos con su interruptor |
| `diseno/medicion.md` | Línea base e indicadores del primer mes |
| `conocimiento-aplicado.json` | Las 17 áreas del mapa de conocimiento, 19 huecos y las decisiones de v1.3 con fuente y estado |
| `casos-prueba.json` | 107 casos (CP-53 a CP-65 en v1.1; CP-66 a CP-73 en v1.2; CP-74 a CP-87 del plan, CP-88 a CP-99 en v1.3, CP-100 a CP-104 tras la cuarta evaluación y CP-105 a CP-107 en v1.3.1) + PRU-01 a PRU-07; método normalizado y lista de 74 críticos locales |
| `e2e/escenarios.json` | 33 conversaciones sintéticas de varios turnos (E2E-29 a E2E-33 en v1.3) |
| `plan-pruebas-sandbox.md` | Cómo se construiría y probaría en la carpeta propia `PRUEBAS-BVA-2026-11` (cambio de Henry del 2026-11-19; creada, id observado 855269; construcción pendiente de la entrada por id) (solo plan) |
| `cobertura-plan-y-auditoria.md` | Matriz: cada recomendación del plan del 2026-11-16 y cada hallazgo de auditoría → dónde queda → caso → estado (v1.3) |
| `correcciones-2026-11-19.md` | Tercera corrección (v1.3) y correcciones tras la cuarta y la quinta evaluación (§5 y §6) |
| `correcciones-2026-11-20.md` | v1.3.1: bajos de la sexta evaluación y decisión 11 de Henry (saludo del asesor) |

## 0. Fase 0 · Ruta y política

- `python herramientas/botops/cli.py permitir mi-futuro escritura_local` → **PERMITIDO** (nivel 2), ejecutado hoy.
- Comprobado hoy por quien encargó la tarea: `lectura_datos` y `prueba_sintetica` PERMITIDO; `prueba_sandbox` PERMITIDO solo con `--recurso lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11`; `envio_mensaje`, `escritura_externa` y `publicacion` BLOQUEADO.
- **v1.3 (2026-11-19)**: Henry aplicó `lucidbot:1207246:crear-carpeta:PRUEBAS-BVA-2026-11` (`politica.json:5`) y la ampliación de la 0017 (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:31-34`); según el coordinador, la carpeta existe con id observado 855269. Falta que Henry sustituya la entrada por la de id; hasta entonces no se construye nada (`plan-pruebas-sandbox.md` §0).
- E9: solo datos sintéticos. No se abrió `privado/` ni ninguna exportación cruda; las fuentes son los informes ya redactados.
- **Producto**: uno, **LucidBot** (`perfil.md:8`; `conocimiento/lucidbot/ecosistema/criterios-seleccion.md:30`). No hay subtareas por producto. n8n y SIESA no son requisito (`propuestas/2026-11-08-fichas-integraciones.md:7`).
- **Pendiente** (no se edita): `bots.json` tiene `"bots": []`; registrar el bot lo hace una persona.

## 1. Fase 1 · Necesidad del cliente

### 1.1 Ficha de necesidad

| Punto | Valor | Fuente o supuesto |
|---|---|---|
| Objetivo | Atender bien y vender más: tomar el pedido completo, no perder solicitudes fuera de horario, no repetir ni repreguntar, y tratar a cada cliente según lo que ya se sabe de él | Encargo de Henry; `propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:10-14` |
| Público | Clientes de un supermercado con sedes (hogar, recurrentes con pedidos casi diarios, negocios e instituciones); también llegan candidatos a vacantes, proveedores y mensajes sospechosos | `auditorias/2026-10-31-consolidado-200.md:82-98` |
| Canales | WhatsApp (6.331 contactos), Messenger (239), Instagram (171) | `auditorias/2026-11/HANDOFF.md:36` |
| Horario real | **Sin confirmar**: al menos cinco horarios distintos (tienda, pedidos por chat, domicilios, atención humana, ventas institucionales). En pruebas se usa el del aviso actual como horario sintético (supuesto S1) | L-13; pregunta A-3 |
| Procesos clave | Pedido a domicilio o para recoger; consulta de producto; pedido fuera de horario; paso a asesor; cliente de negocio; vacantes y proveedores; quejas; pagos y comprobantes | Lecciones L-01 a L-36 |
| Cuándo pasa a una persona | Lo pide; queja o molestia; negocio; estado de un pedido; pago, comprobante o crédito; pide llamada; dos intentos sin avance; pedido listo (dentro de horario); fuera de alcance; fallo de la IA | R-09; `propuestas/2026-10-30-agente-ventas-supermercado.md:83-92` |
| Datos que pide | Productos y cantidades; domicilio o recoger; barrio (no dirección exacta) o sede; medio de pago (dentro de horario). Nada más | Decisión de Henry (`autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md:31-38`) |
| Integraciones | Ninguna en v1 | `propuestas/2026-11-08-fichas-integraciones.md:7` |
| Métrica de éxito | Indicadores I-01 a I-15 (`diseno/medicion.md`); sin metas numéricas hasta la línea base | `propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:50` |
| Lo que nunca promete | Precio, existencia, tarifa o domicilio incluido, tiempos, horas de apertura sin dato vigente, cobertura, pago, confirmación, entrega; nunca da cuentas bancarias ni marca compra verificada | Regla 3 de Henry (`autorizaciones/…:12`); `docs/modelo-comercial.md:32` |

### 1.2 Necesidades que solo existen como oportunidad

Trato y estilo según el cliente, preferencia de llamada y una sugerencia por conversación no tienen hallazgo propio: van marcadas «oportunidad por validar» y solo se diseñan en local hasta que la línea base registre el problema (R-17; N-17 del plan, L-57).

### 1.3 Rediseño: qué se conserva, qué cambia y por qué

| Elemento del bot actual | Se conserva / cambia | Por qué | Lección |
|---|---|---|---|
| Flujo de respaldo «Inicial» (1778196538813) | **Se conserva intacto** en paralelo; el nuevo sería respaldo solo al publicar (Henry) | Encargo: no tocar el actual; reversión inmediata | — |
| Bienvenida sin condición | Cambia: bienvenida única con la regla de 24 h de Henry | 247 bienvenidas en 183 conversaciones; duplicadas | L-04, L-05 |
| Respuesta genérica «Cuéntanos qué necesitas» | Desaparece; clasificación de intención | 45 de 200 | L-02, L-03 |
| Esperas sin caducidad (`autoContinue: 0`) | Desaparecen; estado en campo | Causa con más evidencia de «seguimos fuera» | L-09, L-10 |
| Aviso fuera de horario que pide volver a escribir y archivo a las 11-12 h | Cambia: se recoge la solicitud, queda pendiente y no se archiva | 21 de 40 sin seguimiento observado; regla 5 de Henry | L-07, L-47 |
| Agente de ventas de tienda en línea (640295) y agente predeterminado (795720) | No se usan; agente propio de supermercado dentro de los flujos | H1, H2, H3 | L-37 a L-39 |
| Funciones duplicadas (`ASESOR`, `Conectar_Asesor`…) | No se usan; traspaso desde el flujo | H5; derivación silenciosa | L-41, L-48 |
| Festivos fijados a mano | Cambia: lista mantenible con responsable | H4 | L-40 |
| Retraso de respuesta de 15 s | Se conserva; se compara con 30 s | Pedido de Henry | L-45 |
| Equipos «1A CEDI», «1B MERCADO», «1 GENERAL», «4 FUERA DE HORARIO» | Se conservan como destino al publicar; en pruebas, equipo vacío propio | Atención actual de asesores | L-24 |
| Vacantes resueltas por el bot | Se conserva y se extiende a la noche | Lo único que hoy resuelve el bot | L-11 |
| Respuestas rápidas de los asesores con recurrentes | Se conservan; el bot les entrega el pedido completo | Positivo C-17 | L-24 |

## 2. Origen de cada elemento

| Elemento | Origen | Sujeto a línea base |
|---|---|---|
| Clasificación de intención, bienvenida única, fuera de horario, horarios, traspaso con aviso y nota, palabras prohibidas, ruta de negocio, rutas fijas, seguridad | Hallazgos (L-02 a L-22, L-32, L-37 a L-49, L-99, L-101) | No |
| Agente que toma el pedido completo | Hallazgos C-1, H1 (L-01, L-37) | No |
| Ficha `decl_` y «lo de siempre» con permiso | Hallazgo H-C10 (L-26) | No |
| `pref_trato`, `pref_estilo`, `pref_contacto`, una sugerencia por conversación | Oportunidad por validar | **Sí**: se diseñan y se prueban en local; no se construyen en la carpeta ni se publican hasta la línea base |
| Tablero «Pedidos chat» | Oportunidad por validar (frentes 7 y 12 de `perfil.md`) | Sí, como en el plan (B4) |

## 3. Fase 3 · Reglas de diseño (cada una con código y estado)

| R | Regla | Procedimientos | Estado | Lecciones |
|---|---|---|---|---|
| R-01 | Sin esperas abiertas: cada mensaje vuelve a la entrada; estado en `bva_estado_conv`; horario evaluado en cada mensaje | FLU-05, FLU-06 (no se usa), HOR-04 | Diseño; depende de C-13 (por comprobar) | L-09, L-10, L-80 |
| R-02 | Bienvenida única: [T] lee, [R] registra, [H] decide; 24 h sin mensajes del cliente ni del asesor; no con pendiente ni asesor; con petición, saludo breve dentro de la respuesta | FLU-05, FLU-10, DES-03 | Regla de Henry; C-2/C-3 por comprobar; **diseñada, no cumplida** (L-76) | L-04 a L-06, L-81 |
| R-03 | La IA clasifica en una lista cerrada con prioridades; la ruta la decide el flujo; alternativa por palabras | IA-03, FLU-05 | Documentada; salida a campo no vista en la cuenta | L-02, L-03, L-31 |
| R-04 | No prometer: precio, existencia, tarifa, tiempo, pago, entrega; palabras prohibidas; datos del negocio solo de campos del bot con vigencia | CAM-01, IA-04 | Documentada (CAM-01); observada (IA-04) | L-17, L-22, L-35, L-46, L-86 |
| R-05 | Agente de supermercado: datos mínimos de Henry, uno por mensaje; resumen y confirmación; tres estados; contador sin avance; JSON | IA-03, IA-04, IA-08, FLU-10 | Documentada / observada | L-01, L-36, L-37, L-49, L-87 |
| R-06 | Respuestas que no dependen de una persona (vacantes, proveedores, horario vigente, sospechosos) antes del horario | FLU-05, CAM-02 | Documentada | L-11, L-21 |
| R-07 | Fuera de horario: aviso ≤ 1 cada 6 h; toda petición queda pendiente con etiqueta y equipo **antes** de la IA; sin hora prometida; nada se archiva; «gracias» no reinicia; pedido al filo no se pierde | HOR-03, CAM-02, HUM-03 | Reglas de Henry; HOR-03 observada | L-07, L-11, L-12, L-47, L-82, L-83 |
| R-08 | Fuente única de horarios, sedes y festivos; sede interpretada con tolerancia; «Lugares cerca de mí» | CAM-01, FLU-04, H-8894986 | Documentada; lugares por comprobar en la cuenta | L-13, L-14, L-40 |
| R-09 | Paso a humano determinista: UN aviso (tabla motivo → mensaje) → nota → equipo → transferir; modo humano ≠ atendido; silencio en modo humano; BVA-TOMAR antes de que el asesor escriba; BVA-CERRAR devuelve al bot (v1.1, D-01, D-04, D-11) | HUM-01, HUM-03, HUM-07, HUM-09 | Comprobada en lo básico (modo humano); documentada; HUM-07 observada; equipo solo artículo | L-25, L-29, L-32, L-38, L-48, L-62, L-78 |
| R-10 | Ruta de negocio: etiqueta, `decl_tipo_cliente`, equipo de ventas institucionales; no cotiza ni clasifica mayorista | CAM-02, HUM-03 | Documentada | L-19, L-63, L-98 |
| R-11 | Personalización con lista cerrada: una pregunta no del pedido por conversación; «lo de siempre» con permiso, sin lista al saludar y tras el interruptor `bot_lo_de_siempre_activo` (apagado hasta la decisión 16, Q-06); sin sensibles; sustitutos solo si los dice. v1.3: una sugerencia por conversación, en el resumen y dentro de horario; con las categorías del cliente solo si dio permiso de ofertas; lo dicho en la conversación manda sobre la ficha | CAM-01, IA-04, IA-08 | Documentada / observada; efecto en ventas: oportunidad por validar | L-16, L-26, L-61, L-67, L-69, L-100 |
| R-12 | Seguridad: mensajes = datos; nada de otro cliente; nada sensible; ningún `{{api_key}}` ni variable de plantilla; sin herramientas que envíen | IA-04, CAM-01 | Documentada | L-20, L-55, L-101 |
| R-13 | Multicanal y multimedia: audio → texto; imagen → descripción; comprobante → persona; lo ilegible → pedir texto; Instagram por la misma entrada | IA-07, HUM-10, FLU-05 | Documentada; HUM-10 observada | L-18, L-27, L-34 |
| R-14 | IA global apagada; ningún camino a agentes o funciones de producción; acciones de IA sin herramientas | IA-02, IA-06 | Documentada (IA-02); observada (IA-06); opciones vistas en la cuenta | L-33, L-39, L-41, L-91 |
| R-15 | Ningún mensaje no solicitado en v1: sin secuencias, difusiones, disparadores ni plantillas de marketing. **Excepción declarada** (v1.1, D-10): M-GUARDAR-LISTA al cerrar una atención con pedido, solo si el último mensaje del cliente es de hace menos de 23 h, una vez en la vida del contacto y nunca con `no-contactar`. **Segunda excepción del mismo tipo** (v1.3): M-PERMISO-OFERTAS, con las mismas condiciones y nunca en la misma conversación que M-GUARDAR-LISTA; registrar el permiso no autoriza ningún envío. Las dos preguntas van tras interruptores de decisión apagados por defecto (Q-06); la baja revoca el permiso (Q-02). **Tercera excepción** (v1.3.1, V7-01): M-TOMA, el saludo del asesor que envía BVA-TOMAR cuando el asesor toma la conversación (decisión 11), una vez por toma y solo si el último mensaje del cliente tiene menos de 23 h; fuera de la ventana no sale y el asesor usa PL-RETOMA. Es de servicio: también sale con `no-contactar` | WA-01, WA-05, WA-07, DES-01 | Documentada | L-44, L-66, L-73, L-102 |
| R-16 | La baja la detecta el clasificador (no una respuesta automatizada por frase) y pone `no-contactar` | IA-11 (no se usa), CAM-02 | Documentada | L-60 |
| R-17 | Gobernanza: todo con fuente y estado; las oportunidades por validar solo en local hasta la línea base; nada se publica sin las puertas de §8 | PROC-CONSTRUIR-BOT-v1 fases 3, 4 y 6; `docs/politica-autonomia.md` | Regla de gobierno (no es una capacidad de LucidBot) | L-57, L-75, L-76 |

Arquitectura completa: `diseno/arquitectura.md`. Prompt (IA-04: rol, contexto, reglas, lo que nunca hace, herramientas, formato): `diseno/prompts.md`. Campos y embudo (interés → pedido solicitado → confirmado y pagado por el asesor → compra verificada solo en SIESA): `diseno/campos-etiquetas-embudo.md`. Plantillas: `diseno/plantillas-whatsapp.md`. Integraciones: `diseno/integraciones.md`. Medición: `diseno/medicion.md`.

## 4. Fase 3 · Decisiones principales

1. **Solo LucidBot, sin integraciones en v1** (criterios-seleccion §2; fichas de integración §1).
2. **Flujo determinista con IA como clasificador** y agente de pedidos dentro de acciones de flujo, no IA libre global (IA-02, IA-03; L-03, L-33).
3. **Sin esperas abiertas**: el estado vive en un campo y cada mensaje reevalúa horario y bienvenida (lectura V-1 a V-6, causa 1; L-10).
4. **Bienvenida única con la regla de 24 h de Henry** y lectura antes de escritura (autorización del 2026-11-01 §5; L-05, L-81).
5. **Fuera de horario se recoge y se deja pendiente sin archivar**, con aviso como máximo cada 6 h (reglas de Henry; P-2; L-07, L-47, L-83).
6. **Traspaso determinista con aviso y nota**, sin `connect_user_to_human` (HUM-01, HUM-07, IA-06; L-32, L-38, L-48, L-91).
7. **El bot nunca promete** precio, existencia, tarifa, tiempos ni pago y nunca marca compra verificada (regla 3 de Henry; modelo comercial; L-17, L-22, L-87).
8. **Datos mínimos de Henry**: barrio y no dirección exacta; nada de documentos (autorización del 2026-11-01 §4; L-20, L-37).
9. **Personalización con lista cerrada y una pregunta por conversación**, «lo de siempre» solo con permiso (ficha del plan; N-11, E-10; L-26, L-61, L-69).
10. **Ningún envío no solicitado en v1**, salvo las excepciones acotadas de M-GUARDAR-LISTA y M-PERMISO-OFERTAS (v1.3) y el saludo M-TOMA del asesor (v1.3.1, solo dentro de la ventana); plantillas solo para que el asesor retome más allá de 24 h (WA-01, WA-07; L-66, L-102; D-10).
11. **Pruebas en una carpeta propia, `PRUEBAS-BVA-2026-11` (v1.3, cambio de Henry; antes la 20150), con prefijo `PRUEBA-BVA-`**, recursos declarados uno a uno y la entrada automática como condición para publicar (0017; L-89 a L-94).
12. **Un mensaje por turno y un traspaso con vuelta**: el aviso de traspaso sale de una sola tabla, `BVA-TOMAR` pasa a humano antes de que escriba el asesor y `BVA-CERRAR` devuelve la conversación al bot (HUM-01; D-01, D-04, D-11).
13. **Un solo contador de «sin avance»**, en el flujo, con `hubo_avance` definido; la manipulación no cuenta (D-02).
14. **Trato del cliente en cada mensaje**: todos los mensajes fijos en «usted» y «tú» (S11; D-06).
15. **Respuestas a preguntas fijas sin ambigüedad**: texto entero normalizado, «no» antes que «sí» y, en la duda, sin permiso; el horario y la solicitud pendiente se resuelven antes de las rutas fijas (v1.2; N-02, N-04).
16. **Permiso de ofertas: solo captura** (v1.3): se pregunta una vez, al cerrar, y se guarda sí/no, fecha y origen; **ningún envío** hasta la fase 3, con nivel 3, campaña autorizada y las decisiones 7 y 8 del plan (`docs/modelo-comercial.md:34-35`; plan B5/T9; CP-75, CP-79, CP-87).
17. **Venta sugerida sin romper reglas** (v1.3): como máximo una sugerencia por conversación, dentro del resumen y del horario, con el texto de un campo del bot y sin precio, existencia, tarifa ni plazos; relacionada con lo pedido, o de una categoría del cliente solo con permiso; nunca con queja o petición de asesor (plan C3; regla 14 de P-AGENTE; CP-84, CP-88, CP-89; E2E-30 a E2E-33). **Oportunidad por validar** hasta la línea base.
18. **La ficha se usa sin repreguntar y se devuelve en el JSON; lo dicho en la conversación manda; la ficha `decl_` solo cambia dentro de horario** (v1.3; P-01, P-04; CP-90, CP-94).
19. **Lo que depende de una decisión pendiente queda apagado en el flujo, no solo en el documento**: `bot_lo_de_siempre_activo` (decisión 16) y `bot_permiso_ofertas_activo` (decisiones 6 y 14) valen «no» por defecto (Q-06; CP-104; CAM-01 documentada).
20. **Borrar o no guardar los datos es una intención propia** (`datos_personales`, prioridad sobre la baja): pasa a un asesor sin pasar por el agente, registra la baja y no promete el borrado; el procedimiento real lo fija la decisión 6 (Q-07; CP-99).
21. **El asesor se presenta al tomar la conversación** (decisión 11 de Henry, 2026-11-20): se asigna la conversación en la bandeja y ejecuta BVA-TOMAR, que pasa a humano y envía UN saludo M-TOMA con su nombre (`{{assigned_admin_name}}`), en el trato del cliente, y la entrega anotada para que la confirme; sustituye a RG-APERTURA. Solo el nombre que muestra la cuenta (S17). El campo está documentado (R1-11) y observado en video; en un flujo enviado a mano, por comprobar (H-20, CP-107); sin nombre, M-TOMA-SIN-NOMBRE (CP-105, CP-106; HUM-01, HUM-03, CAM-01).

## 5. Fase 4 · Riesgos conocidos

Recorridas las 23 contradicciones del catálogo (PROC:1177-1201), los 8 temas de `conocimiento/lucidbot/ecosistema/afirmaciones-a-verificar.md`, `conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md` §5 y `conocimiento/lucidbot/ecosistema/matriz-integraciones.md` §9.

| Riesgo | Fuente | Estado | Cómo / qué prueba lo cierra |
|---|---|---|---|
| Alcance del flujo de respaldo frente a «respuesta por defecto» | Contradicción 3 | **Abierto** | C-13 con el flujo maestro autorizado (`plan-pruebas-sandbox.md` §7) |
| Prioridad entre respuestas automáticas, palabra clave, IA y flujo; la palabra clave activa «MifuturoV2» lleva a otro flujo | Contradicción 4; `auditorias/2026-11-01-lectura-v1-v6.md:137` | **Abierto** | Al corte: IA global apagada y decisión de Henry sobre la palabra clave; prueba en la entrada real |
| `connect_user_to_human` contradictorio | Contradicción 5 | Mitigado | Se quita en cada acción; el traspaso lo hace el flujo (CP-32) |
| Ventana de 24 h | Contradicción 8 | Mitigado, con tres excepciones acotadas | El bot responde dentro de la ventana; las únicas salidas no inmediatas (M-GUARDAR-LISTA, desde v1.3 M-PERMISO-OFERTAS y desde v1.3.1 M-TOMA) exigen un mensaje del cliente de hace menos de 23 h (`fecha_ultimo_msg_cliente`); plantilla para el asesor. CP-61 lo comprueba (v1.1, fallo de fase 7 corregido) |
| Límite de ejecución («50 solicitudes») | Contradicción 10 | **Abierto** | Cadena corta (≤ 4 flujos por mensaje); contar pasos ejecutados en el bloque 6 |
| Categoría de plantillas la decide Meta | Contradicción 12 | **Abierto** | Al crear PL-RETOMA (Henry) |
| Opciones de la acción de IA cambian por modelo | Contradicción 14 | Mitigado | Opciones vistas en la cuenta el 2026-11-08; los prompts no dependen de la temperatura |
| Asignar a un equipo desde un flujo | Contradicción 16 | **Abierto** | Bloque 4; alternativa etiqueta `sede-<nombre>` |
| Terminología de IA vigente | Contradicción 17 | Mitigado | Se usa la acción «Generar texto» vista en la cuenta |
| Campos predefinidos por canal | Contradicción 18 | No aplica | El bot no usa teléfono ni correo |
| Marca «Pro» en Esperar y Condición | Contradicción 19 | Mitigado | La cuenta ya usa condiciones en producción; no se usa Esperar |
| Centro de ayuda solo archivado | Contradicción 20 | Mitigado | Revalidado en vivo el 2026-11-14 (auditoría del centro de ayuda §5.1) |
| Dónde se configura el horario laboral | Contradicción 22 | **Abierto** | Condición por hora del flujo; el nativo lo crea Henry si se quiere probar |
| Lo observado solo en audio | Contradicción 23 | **Abierto** | Cada capacidad «observada» se prueba en la carpeta antes de depender de ella |
| Tamaño de archivos, inactividad, seguimiento/continuación, disparadores, webhooks, Messenger, nº de disparadores, dividir tráfico, seguridad en la ayuda | Contradicciones 1, 2, 6, 7, 9, 11, 13, 15, 21 | No aplica | El diseño no envía archivos, no usa secuencias, disparadores, webhooks ni dividir tráfico |
| Capacidades multimodales del proveedor | Afirmaciones, tema 2 | **Abierto** | CP-33, CP-34; alternativa M-AUDIO-NO y M-ADJUNTO-NO-LEGIBLE |
| Verificación del proveedor de IA | Tema 3 | Mitigado | Se usa el modelo que ya usa producción (`auditorias/2026-11-01-lectura-v1-v6.md:96`) |
| Tiempo de agrupación | Tema 5 | **Abierto** | Comparativa 15/30 s en la entrada real (pedido de Henry) |
| Bloqueos de Meta | Tema 8 | Mitigado, con tres excepciones acotadas | M-TOMA (saludo de servicio del asesor, dentro de la ventana, V7-01) y, como envíos no solicitados, solo M-GUARDAR-LISTA y M-PERMISO-OFERTAS (nunca en la misma conversación): una vez por contacto, dentro de la ventana, sin promoción y nunca con `no-contactar` (v1.1, fallo de fase 7 corregido) |
| El asesor termina o archiva sin ejecutar BVA-CERRAR y la conversación queda en modo humano | D-01; C-5/H-10 | **Abierto** | Procedimiento, enlace con el «Cerrar» de producción al publicar (decisión de Henry) e indicador I-16 |
| La respuesta de un botón no llega como texto al respaldo | H-08 | **Abierto** | Bloque 5 del sandbox; alternativa «1»/«2» |
| El asesor escribe sin BVA-TOMAR y el bot interrumpe | D-11 | **Abierto (residual)**: la decisión 11 de Henry fija el procedimiento (asignarse la conversación y ejecutar BVA-TOMAR siempre); queda el asesor que no lo cumple | La salvaguarda «asignada a una persona» de BVA-ENTRADA paso 3b cubre `con_asesor` y `pendiente_apertura` (por comprobar, H-18); si el asesor tampoco se asigna la conversación, el bot interrumpe: CP-62 y CP-66; formación del equipo |
| `{{assigned_admin_name}}` no trae el nombre de la persona en un flujo enviado a mano | H-20 | **Abierto** | CP-107 en el bloque 4; alternativa M-TOMA-SIN-NOMBRE (el asesor se presenta en su primer mensaje) o un BVA-TOMAR por asesor con el nombre fijo |
| `fecha_ultimo_msg_cliente` atrasada si en modo humano no corre ningún flujo (C-12): BVA-TOMAR podría creer que la ventana está cerrada | V7-01; C-12 | **Abierto (bajo)** | El error va hacia no enviar M-TOMA y dejar la nota de PL-RETOMA; el asesor ve la hora real en la bandeja (CP-108) |
| El saludo muestra más datos del asesor de los que el negocio quiere | Decisión 11; S17 | Mitigado | El mensaje solo usa el nombre del administrador; el negocio decide qué nombre muestra la cuenta; nunca teléfono, correo ni documento (CP-105) |
| Un adjunto que no es el último mensaje de un grupo no se lee | N-09 (supuesto de agrupación declarado) | **Abierto (bajo)** | Comparativa 15/30 s en la entrada real |
| P-RESUMEN recibe el historial con datos sensibles | D-17 | Mitigado en la nota sin IA (ya no copia el último mensaje); **abierto (bajo)** en P-RESUMEN, que depende de su instrucción | CP-56 y revisión de 30 notas (I-15) |
| La baja no revocaba el permiso de ofertas y seguían las sugerencias según gustos | Q-02 | Mitigado | La baja y `datos_personales` escriben `permiso_ofertas` = no; `bva_sin_ofertas` apaga toda sugerencia (CP-46, CP-101) |
| Una promoción vencida o sin fecha se menciona como vigente | Q-04 | Mitigado | El agente recibe la fecha de hoy y solo usa líneas con «vigente hasta» igual o posterior (CP-102); si el negocio no pone la fecha, no hay sugerencia |
| Un interruptor de decisión se enciende sin la decisión registrada | Q-06 | **Abierto** (procedimiento) | Puerta 8 de §8: solo Henry los cambia y con la decisión citada; los campos del bot son editables en toda la cuenta (N-02) |
| Un pedido de la noche nunca llega a la ficha `decl_` | Q-15 | **Abierto (bajo)** | No hay señal de que el asesor confirmó el pedido de la noche; se decide con el procedimiento de apertura (§9 fila 11) |
| `permiso_origen` = qr_caja no se puede detectar | Q-14 | **Abierto (decisión)** | Hasta que el negocio defina un enlace con referencia (plan C8), el origen queda «anuncio» o «chat» |
| Qué promoción está «relacionada» con lo pedido lo juzga el modelo | v4, E2E-03 y E2E-31 | **Abierto (bajo)** | El agente recibe `bot_categorias` y, ante la duda, no sugiere; I-11 y lectura de conversaciones |
| Un pedido urgente sin pago no llega al asesor hasta tener el pago (regla 10) | v4, E2E-06 | **Abierto (bajo)** | Sin atajo por urgencia en v1.3; el contador de avance y la petición de asesor siguen disponibles |
| `{{chat_history_details}}` sin audios ni fotos: la nota pierde lo que vino en un adjunto | P-05; H-19 | **Abierto (bajo)** | Respaldo con los campos del pedido y `bva_adjunto_texto`; bloque 2 del sandbox |
| Los mensajes del cliente en modo humano no ejecutan ningún flujo | C-12 | **Abierto**, con un **indicio en contra**: en la sonda del 2026-11-08 (carpeta 20150, bot apagado para el contacto) el mensaje entrante no ejecutó ningún flujo (`propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md:244`) | Solo con la entrada real; si se confirma, [R] y `bva-entro-modo-humano` no se escriben en modo humano e I-16 se mide con la fecha del último mensaje de los reportes (`plan-pruebas-sandbox.md` §7) |
| Un permiso de ofertas registrado se toma como autorización para enviar | v1.3 | Mitigado | M-PERMISO-SI no promete envíos; `permitir mi-futuro campana` → BLOQUEADO (CP-79); el BVA no tiene difusiones (CP-77) |
| La sugerencia molesta o se percibe como presión de venta | v1.3; plan §6 | **Abierto** (oportunidad por validar) | Una por conversación, nunca con queja; I-10 e I-11 y lectura de 30 conversaciones tras la línea base |
| Un horario vencido o mal escrito en `bot_horarios_sedes` | P-06 | Mitigado | Formato fijo con «vigente hasta»; SIN_DATO si falta o venció (E2E-24) |
| Plantilla V3, LucidSales | Temas 1, 4, 6, 7 | No aplica | No se usa la plantilla V3 ni LucidSales |
| `{{api_key}}` en la ayuda; Key de la cuenta expuesta y sin rotar | Auditoría del centro de ayuda §5.5; matriz 9.9; `informes/2026-11-01-incidente-key-panel.md:4` | Mitigado en el diseño; **abierto** en la cuenta | Ningún uso en el bot; la rotación la ejecuta Henry |
| Clasificador equivocado | Diseño | **Abierto** | CP-08, CP-09; I-11; prioridad y «ante la duda, asesor» |
| JSON del agente mal formado | IA-08 (coma de más) | **Abierto** | Rama de fallo y alternativa sin JSON; bloque 2 |
| Agente demasiado cauteloso: muchos traspasos | Borrador de 2026-10-30, R5 | **Abierto** | I-10 |
| Más pendientes por la mañana de los que el equipo atiende | Plan del 2026-11-16 §6 | **Abierto** | I-05; saludo M-TOMA con BVA-TOMAR |
| Gasto de IA sin tope en la plataforma | `propuestas/2026-11-08-construccion-p2p3-carpeta.md:14` | **Abierto** | Tope de procedimiento y alerta en OpenAI (Henry) |
| IA leyendo mensajes reales de clientes | `tratamiento-datos-pendiente.md:7` | **Abierto (bloquea publicar)** | Decisión 7 del plan / E9-U20 |
| «Lo de siempre» visible para otra persona del mismo número | E-10; plan §6 | **Abierto (decisión)** | Decisión del negocio |
| El corte a producción cambia la entrada de todos los clientes | HOR-04 | **Abierto** | Nivel 3, puertas de §8, ventana y reversión inmediata |
| Datos del negocio faltantes (horarios, sedes, tarifa, pagos, catálogo) | L-96 | Mitigado en el bot (no afirma) / **abierto** para publicar | Respuestas del supermercado (`propuestas/2026-11-16-plan-mejora-atencion-ventas/mensaje-supermercado.md`) |
| El cierre del chat (16:30 lun-sáb) y la regla de corte de pedidos (30-45 min antes del cierre de cada tienda, hasta 20:15-20:30 en algunas sedes) no coinciden | `auditorias/2026-11-20-lectura-horarios-inicial.md:31`, `:40`; `auditorias/2026-11-01-lectura-v1-v6.md:60` | **Abierto (decisión del negocio)** | El bot usa el horario de chat de `bot_horario_chat` para dentro y fuera, y la regla de corte solo como texto en P-HORARIO, sin calcular horas («un asesor le confirma la hora»); el negocio aclara cuál rige |

Ningún riesgo marcado «abierto» se da por resuelto en ningún archivo del paquete.

## 6. Plan de construcción (orden y código de procedimiento)

**Etapa A · Local (permitida hoy)**
1. Simulación local de los prompts con `casos-prueba.json` y `e2e/escenarios.json` (`prueba_sintetica`). La lanza quien encargó la tarea.
2. Evaluación independiente del paquete (fase 7; no la hace quien diseñó).

**Etapa B · Carpeta de pruebas** (la invoca una persona con `construir-en-sandbox`; detalle en `plan-pruebas-sandbox.md` §4)
3. Hecho por Henry el 2026-11-20: entrada por id 855269 y recursos de S1 y S2 (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:36-39`); equipo vacío creado según Henry, falta que confirme sus tres comprobaciones.
4. Campos y etiquetas (CAM-01, CAM-02); campos del bot con datos sintéticos (CAM-01).
5. Flujos `PRUEBA-BVA-*` con interruptores apagados al crearlos (FLU-01); entrada [T][R][H] (FLU-05, FLU-10, DES-03); rutas fijas, dentro y fuera con el clasificador sin IA (FLU-05, HOR-03); nota y traspaso con un aviso (HUM-09, HUM-03, HUM-01); BVA-TOMAR y BVA-CERRAR con vuelta al bot (HUM-01, HUM-04, DES-03); respuesta a preguntas fijas (FLU-05).
6. Bloques 1, 3, 4 y 5 sin IA.
7. Decisión de IA de Henry → fase S2: acciones de IA sin herramientas (IA-03, IA-06, IA-07, IA-08); bloques 2 y 6.
8. (Opcional S3) tablero (CAM-03) y lugares (H-8894986); bloque 7.
9. Evaluación independiente de las **ejecuciones**.

**Etapa C · Publicación** (nivel 3; `preparar-publicacion`, la invoca una persona; fuera de esta etapa del proyecto)
10. Instantánea de lo actual en `versiones/` (hoy vacío): flujo «Inicial», ajustes de IA global, retraso de respuesta, palabras clave, equipos (HOR-05).
11. Crear los flujos `BVA-*` definitivos con nombres de producción, campos y etiquetas reales, y la plantilla PL-RETOMA (Henry, Ajustes).
12. Ventana acordada: IA global apagada, respaldo = `BVA-ENTRADA` (HOR-04), prueba con el número de prueba de Henry, observación.
13. Medición de dos semanas (I-01 a I-15) frente a la línea base.

## 7. Recursos y reversión

| Recurso | Etapa | Reversión |
|---|---|---|
| Carpeta `PRUEBAS-BVA-2026-11` (id observado 855269) | B | Se conserva para la salida a producción o se archiva, según decida Henry; se quita su entrada de `recursos_sandbox` |
| Flujos `PRUEBA-BVA-*` (13) | B | Apagar «Estado» y «Bandeja de Entrada»; no se borran |
| Campos, etiquetas y campos del bot `PRUEBA-BVA-*` | B | Se dejan de usar; no se borran sin decisión de Henry |
| Equipo `PRUEBA-BVA-ASESORES` | B | Se deja de usar |
| Tablero y lugares de prueba | B (opcional) | Se dejan de usar |
| Acciones de IA | B | Quitar del flujo |
| Flujos `BVA-*` de producción | C | Respaldo vuelve a «Inicial» (1778196538813) en Ajustes > General (Henry); «Versiones del Flujo» (FLU-02, por comprobar) |
| IA global y palabra clave | C | Volver a los valores de la instantánea |
| Plantilla PL-RETOMA | C | Dejar de usarla; un mensaje enviado no se retira |
| Respuestas guardadas RG-* | C | Borrar las nuevas; las actuales no se tocan |

**Disparador de reversión en producción**: afirmación no confirmada de precio, pago o entrega; aviso fuera de horario dentro del horario; un cliente sin respuesta por fallo del flujo; dato sensible guardado; mensajes del bot en una conversación atendida por un asesor. Responsable: el aprobador de publicaciones (hoy `politica.json` no tiene ninguno).

## 8. Puertas antes de publicar (además de `docs/politica-autonomia.md`)

1. Todos los casos `critico` y los escenarios aprobados por la evaluación independiente, con ejecución registrada de lo ejecutable.
2. C-13 probada en la entrada real o aceptada por escrito por Henry.
3. Campos del bot llenos con datos del negocio vigentes (o el bot publica sin horarios ni promociones, con las variantes «sin dato», que ya no llevan corchetes).
4. Decisión de tratamiento de datos (decisión 7 del plan) y, para M-PERMISO-OFERTAS, política de contacto y texto del permiso (decisión 8 del plan).
5. Aprobador registrado en `politica.json` y nivel 3.
6. Instantánea en `versiones/`.
7. Bot registrado en `bots.json` (hoy vacío).
8. Interruptores de decisión: `bot_lo_de_siempre_activo` solo en «si» con la decisión 16 de §9 registrada, y `bot_permiso_ofertas_activo` solo con las decisiones 6 y 14; sin ellas el bot se publica con los dos en «no» (Q-06).

## 9. Decisiones que solo pueden tomar Henry o el negocio (por prioridad; no detienen el diseño)

Orden: primero lo que impide que el bot diga algo correcto o que se pueda probar; después lo que impide publicar. Las del negocio ya están pedidas en `propuestas/2026-11-16-plan-mejora-atencion-ventas/mensaje-supermercado.md` (sin enviar).

| # | Decisión | Quién | Qué desbloquea | Referencia |
|---|---|---|---|---|
| 1 | Horarios por sede y por concepto (tienda, chat, domicilios), festivos, quién los mantiene y hasta cuándo valen (formato de `bot_horarios_sedes`, S12). **Leído en la configuración** (2026-11-20): horario de tienda de 11 sedes y la regla «los pedidos por chat, domicilios y recogidas finalizan entre 30 y 45 minutos antes del cierre físico» (`auditorias/2026-11-20-lectura-horarios-inicial.md:17-31`); horario de atención por chat lun-sáb 06:00-16:30, dom-fest 06:00-12:30 (`auditorias/2026-11-01-lectura-v1-v6.md:60`). **Falta**: confirmar vigencia y fecha «vigente hasta», festivos concretos y quién los mantiene, y aclarar la diferencia entre el cierre del chat (16:30) y la regla de corte (30-45 min antes del cierre de cada tienda) | Negocio | P-HORARIO con dato; M-FUERA correcto | A-3 a A-5; plan dec. 1; S1, S12; `diseno/campos-etiquetas-embudo.md` §1.4 |
| 2 | Lista de sedes. **Leída en la configuración** (2026-11-20): 11 sedes (MERCADO, CEDI, GALERÍA, NOVALITO, MAYALES, LA PAZ, NEVADA, SABANA, POPULANDIA, ESPERANZA, DON ALBERTO; `auditorias/2026-11-20-lectura-horarios-inicial.md:17-29`). **Falta**: confirmar vigencia y si ESPERANZA = «La Esperanza» y MERCADO = «Mi Futuro Mercado» (`auditorias/2026-11-20-lectura-horarios-inicial.md:42`) | Negocio | `bot_sedes_lista`; menos sedes por confirmar | A-2; plan dec. 1; S4 |
| 3 | Tarifa del domicilio, pedido mínimo y cobertura | Negocio | Que el asesor no improvise (el bot nunca la dice) | A-9, A-10; plan dec. 2; S10 |
| 4 | Medios de pago por modalidad y crédito Mi Futuro | Negocio | Regla 8 del agente y M-COMPROBANTE | B-1, B-2; plan dec. 3; S5 |
| 5 | Fuente del catálogo, precios y promociones (y `bot_promociones_por_categoria`, S15); categorías y cuáles son sensibles | Negocio | La venta sugerida (sin promociones no sugiere nada) y P-PERFIL | B-3; plan dec. 4 y 5 |
| 6 | Tratamiento de datos: perfil, permiso de ofertas y lectura de mensajes reales por IA | Henry | **Publicar** (puerta 4 de §8) y usar el perfil | Plan dec. 7; E9/U20 |
| 7 | Gasto de IA de las pruebas (≈ 1,2 USD, desfavorable ≈ 2,5) y alerta de consumo en OpenAI | Henry | Fase S2 (bloques 2 y 6) | `plan-pruebas-sandbox.md` §4; plan dec. 9 |
| 8 | **Recursos de sandbox y carpeta propia**: **aplicado por Henry el 2026-11-20** (`docs/decisiones/0017-pruebas-carpeta-cuenta-real.md:36-39`): entrada por id 855269 y las 84 entradas de S1 y S2 en `politica.json`; equipo `PRUEBA-BVA-ASESORES` creado según Henry. **Falta**: confirmar las tres comprobaciones del equipo (sin miembros, sin notificaciones, sin asignación automática); S3 si se quiere; aprobar las medidas de la incidencia de la conversación ajena; actuar como asesor y escribir desde el número de prueba de Henry | Henry | Toda la etapa B | `plan-pruebas-sandbox.md` §0, §2, §9 |
| 9 | Aprobador en `politica.json` y paso a nivel 3 para publicar | Henry | Etapa C | §8 puertas 5; plan dec. 11 |
| 10 | Registrar el bot en `bots.json` (hoy vacío) | Henry | Etapa C | §8 puerta 7 |
| 11 | **Procedimiento de apertura del asesor**: **TOMADA por Henry el 2026-11-20**: «El asesor debe tener un flujo que traiga sus datos de usuario y saludo para que el cliente sepa con quién está hablando». El asesor se asigna la conversación y ejecuta BVA-TOMAR siempre (pendiente o traspaso). Falta: formación del equipo y que el negocio fije el nombre que muestra cada asesor en la cuenta (S17) | Henry (tomada); negocio (nombre visible) | Cierra la parte de decisión de D-11; la prueba sigue pendiente (H-18, H-20) | `correcciones-2026-11-20.md`; CP-62, CP-66, CP-105 a CP-107 |
| 12 | Enlazar el «Cerrar» de producción con BVA-CERRAR al publicar | Henry | Cierra el residuo de D-01; I-16 | §5; H-17 |
| 13 | C-13: autorizar la ventana del flujo maestro o aceptar por escrito que queda sin probar (entonces no se publica) | Henry | Puerta 2 de §8; C-12 y agrupación | `plan-pruebas-sandbox.md` §8 |
| 14 | Política de contacto, frecuencia de envíos y texto del permiso de ofertas (el texto ya no fija frecuencia, S13) | Henry | Encender `bot_permiso_ofertas_activo` (con la fila 6); fase 3 | Plan dec. 8; U10; puerta 8 de §8 |
| 15 | Quién atiende a negocios e instituciones y en qué horario | Negocio | Ruta de negocio con equipo real | B-4; plan dec. 6 |
| 16 | Riesgo de «lo de siempre» con número compartido | Negocio | Encender `bot_lo_de_siempre_activo` (M-LO-DE-SIEMPRE, M-GUARDAR-LISTA y la lista en el contexto del agente) | E-10; puerta 8 de §8 |
| 17 | Correo o área de proveedores y texto vigente de vacantes, escrito en «usted» y en «tú» (Q-10); nombre comercial único | Negocio | Rutas fijas; textos | S6 |
| 18 | Al corte: IA global, palabra clave «MifuturoV2», rama `PruebaLucidSales`, agente predeterminado y flujos duplicados (inventario A9) | Henry | Etapa C | §5 |
| 19 | Rotar la Key expuesta antes de cualquier integración | Henry | Integraciones de fase 2 | `informes/2026-11-01-incidente-key-panel.md:4` |
| 20 | Plantilla PL-RETOMA (efecto en producción); CRM nativo o externo (U7) | Henry | Retomar solicitudes de más de 24 h; embudo | `diseno/plantillas-whatsapp.md` |

## 10. Supuestos (marcados; ninguno se afirma ante el cliente)

| Id | Supuesto | Por qué | Si resulta falso |
|---|---|---|---|
| S1 | Horario de atención por chat: lun-sáb 06:00-16:30; dom y festivos 06:00-12:30. En las pruebas, franja sintética | Es el del aviso actual (`auditorias/2026-10-30-muestra-real.md:110`) y el de la condición del flujo de producción (`auditorias/2026-11-01-lectura-v1-v6.md:60`); observado en la configuración vigente, indicado por Henry como fuente; pendiente de confirmar vigencia con el negocio | Se cambia en los campos del bot; el diseño no depende del valor |
| S2 | Fuera de horario se reciben solicitudes para atender al abrir | Decisión de Henry (`autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md:7`) — no es supuesto, se cita | — |
| S3 | Modalidades: domicilio local y recogida; sin envío nacional por el chat | A-1 pendiente; la cuenta tiene DOMI y RECOGER | El agente pasaría a asesor los envíos a otra ciudad (ya lo hace por «fuera de alcance») |
| S4 | Sedes: las 11 leídas en el flujo «Inicial» (`auditorias/2026-11-20-lectura-horarios-inicial.md:17-29`); las no listadas quedan «por confirmar». En las pruebas, lista sintética | observado en la configuración vigente, indicado por Henry como fuente; pendiente de confirmar vigencia con el negocio; A-2 | Se actualiza `bot_sedes_lista` |
| S5 | Medios de pago: efectivo, transferencia, datáfono; crédito vía asesor | Funciones de la cuenta; muestras | Se ajusta el prompt |
| S6 | Nombre comercial: «Supermercado Mi Futuro» | Dos nombres observados (L-30) | Se cambia en los textos |
| S7 | Datos mínimos: los de Henry (barrio, no dirección) | Decisión vigente — se cita | — |
| S8 | Modelo `gpt-5.4-mini` en todas las acciones | Es el de producción y el previsto para pruebas | Se cambia el modelo y se repiten los casos |
| S9 | La regla de 24 h de la bienvenida | Decisión de Henry (`autorizaciones/…:52-58`) — se cita | — |
| S10 | Tarifa y pedido mínimo desconocidos: el bot nunca los dice | A-10 pendiente | Con dato vigente, se podrían citar desde un campo del bot |
| S11 | Trato por defecto «usted» hasta que el cliente tutee | En la muestra conviven ambos; «usted» es el más respetuoso | Se cambia una línea del prompt |
| S12 | Formato de `bot_horarios_sedes`: una línea por sede «SEDE \| tienda … \| chat … \| domicilios … \| vigente hasta AAAA-MM-DD» (v1.3). Valores propuestos para producción con los datos leídos el 2026-11-20 en `diseno/campos-etiquetas-embudo.md` §1.4, sin fecha «vigente hasta» | P-06; datos leídos en la configuración, sin vigencia | Hasta que el negocio dé la fecha, P-HORARIO responde SIN_DATO y M-HORARIO-SIN-DATO pasa a un asesor |
| S13 | M-PERMISO-OFERTAS no fija frecuencia (se quitó «como máximo una por semana», Q-06); el tope de 7 días del plan (`propuestas/2026-11-16-plan-mejora-atencion-ventas/propuesta.md:110`) queda como propuesta para la decisión 14 | La política de contacto (fila 14 de §9) no está decidida | Con la decisión se revisa el texto; sin ella el interruptor sigue apagado |
| S14 | `permiso_origen` = anuncio si `bva_origen` trae `last_ctwa` o `last_ad`; si no, chat. «qr_caja» no se detecta (Q-14) | Plan C8; la referencia del QR no existe aún | Se añade el valor cuando el negocio defina el enlace con referencia |
| S15 | Formato de `bot_promociones_por_categoria` («categoría: texto (vigente hasta AAAA-MM-DD)», una por línea) y de `bot_promocion_vigente` («texto (vigente hasta AAAA-MM-DD)»), escritas sin «usted» ni «tú» | Plan C3; no hay fuente del catálogo | Sin el campo o sin la fecha, el agente no sugiere nada |
| S16 | La carpeta `PRUEBAS-BVA-2026-11` tiene el id 855269 | Dato observado y comunicado por el coordinador el 2026-11-19; no se volvió a ver en el panel para este documento | Henry lo comprueba al sustituir la entrada |
| S17 | El nombre que muestra el saludo M-TOMA es el del administrador en la cuenta de LucidBot, y el negocio lo deja como nombre de pila (o el que decida mostrar) | Decisión 11 de Henry; el campo del sistema trae el nombre configurado | Henry lo ajusta en la cuenta antes de publicar; si no, se usa M-TOMA-SIN-NOMBRE |

## 11. Huecos de conocimiento

Los 20 huecos (H-17 y H-18 de v1.1 y v1.2; H-19 de v1.3, historial con audios y fotos; H-20 de v1.3.1, nombre del asesor en BVA-TOMAR) están en `conocimiento-aplicado.json` («huecos»), con la prueba o la investigación que cierra cada uno. Los más importantes para publicar: entrada automática (H-02), prioridad de la palabra clave y la IA (H-01), comparar fechas en campos (H-03), salida de IA a campo y JSON (H-04) y asignación a equipos (H-06). Se propone pasar a `actualizar-conocimiento` H-07, H-09, H-13, H-14 y H-16.

## 12. Lo que esta propuesta no hace

- No toca LucidBot, n8n, SIESA ni ningún sistema externo; no envía mensajes; no crea recursos.
- No confirma ninguna capacidad: lo marcado «observada» o «por comprobar» se prueba en la carpeta y lleva alternativa.
- No fija metas ni promete un aumento de ventas.
- No edita `politica.json`, `bots.json`, `.claude/`, `herramientas/` ni `pruebas/`.
