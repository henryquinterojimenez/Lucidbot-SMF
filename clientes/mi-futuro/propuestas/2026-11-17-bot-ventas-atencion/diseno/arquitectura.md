# Arquitectura del bot de ventas y atención (BVA v1.1)

> Estado: **propuesto**. Nada construido. Producto: **solo LucidBot** (`perfil.md:8`; `conocimiento/lucidbot/ecosistema/criterios-seleccion.md:30`, «si basta con esto, no se agrega nada»).
> **Versión 1.3** (2026-11-19, T-20261119-01): ficha devuelta por el agente y sede por confirmar en campo propio (P-01), clasificación según el estado de la conversación (N-10), pregunta de permiso de ofertas al cerrar y sugerencia «según gustos» solo con permiso; ver `../correcciones-2026-11-19.md`. Versión 1.2 (segunda corrección del 2026-11-18, `resultado-2.json`: N-01 a N-17; ver `../correcciones-2026-11-18.md` §6). Versión 1.1, corregida el 2026-11-18 (D-01 a D-20 de `evaluaciones/2026-11-17-bot-ventas-atencion/resultado.json`; detalle en `../correcciones-2026-11-18.md`).
> Códigos de procedimiento: `conocimiento/lucidbot/procedimientos/lucidbot.md` (PROC:línea). Estados: **comprobada**, **documentada**, **observada** (solo material de cursos o video; necesita sandbox), **por comprobar** (inferida; lleva alternativa).
> Nombres: en producción, `BVA-*`; en la carpeta de pruebas, `PRUEBA-BVA-*` (ver `../plan-pruebas-sandbox.md` §1).

## 1. Principios

1. **El flujo decide, la IA lee.** La IA clasifica y redacta dentro de reglas cerradas; las rutas, los traspasos, el contador de «sin avance», las etiquetas y los estados los pone el flujo (IA-02, PROC:351-362; L-03, L-33, L-38; D-02).
2. **Sin esperas abiertas.** Ningún paso «esperar respuesta»: cada mensaje del cliente vuelve a entrar por `BVA-ENTRADA`. El estado vive en `bva_estado_conv` y las preguntas fijas en `bva_pregunta_pendiente` (L-09, L-10; D-05, D-07).
3. **Leer antes de escribir.** [T] lee la actividad anterior, [R] registra la nueva y [H] comprueba el modo humano, **antes** de cualquier acción que cambie el modo, archive o asigne (L-80, L-81).
4. **Nunca prometer lo que no está en una fuente autorizada** (regla 3 de Henry, `autorizaciones/2026-11-01-p2-decision-y-lectura-v1-v6.md:12`).
5. **Ningún mensaje no solicitado**, con **excepciones declaradas**: M-GUARDAR-LISTA al cerrar una atención con pedido y, en una conversación posterior, M-PERMISO-OFERTAS (v1.3), y el saludo M-TOMA cuando un asesor toma la conversación (v1.3.1, decisión 11; V7-01), solo dentro de la ventana de 24 h desde el último mensaje del cliente, una pregunta por conversación, cada una una vez en la vida del contacto y nunca con `no-contactar` (R-15; D-10). Registrar el permiso de ofertas no autoriza enviar ofertas (nivel 3).
6. **Un mensaje por turno.** En cada turno del cliente el bot envía como máximo un mensaje; en un traspaso es el aviso de la tabla `motivo_a_aviso` y el agente no habla (D-04; L-04).
7. **Trato del cliente en todos los mensajes**: `pref_trato` = tu → «tú»; si no, «usted» (S11; D-06).
8. **Un traspaso siempre tiene vuelta**: `BVA-CERRAR` devuelve la conversación al bot (HUM-01) y `BVA-TOMAR` la pasa a humano antes de que un asesor escriba y presenta al asesor con su nombre (D-01, D-11; decisión 11 de Henry, v1.3.1).

## 2. Recorrido

```
Mensaje del cliente (WhatsApp; Instagram y Messenger por la misma entrada)
 │  agrupación: «Retraso de respuesta del bot» de la cuenta (15 s hoy; comparar 15/30 s)      [IA-10; observado en el panel 2026-10-30]
 ▼
BVA-ENTRADA  (respaldo de la cuenta en producción — HOR-04; en la carpeta de pruebas se envía a mano)
 ├─ [T] fecha_ultima_actividad hace > 24 h ? → actividad_24h                                 [FLU-05, FLU-10; C-2 por comprobar]
 ├─ [R] fecha_ultima_actividad = fecha_ultimo_msg_cliente = ahora                            [DES-03; C-3 por comprobar]
 ├─ [H] modo humano → etiqueta bva-entro-modo-humano y FIN en silencio                        [FLU-05; comprobada en lo básico 2026-11-08]
 ├─ asignada a una persona con estado con_asesor o pendiente_apertura → FIN en silencio      [HUM-05 observada, por comprobar; v1.2]
 ├─ nueva conversación (24 h o estado «cerrada») → reinicia contadores y vacía las intenciones
 ├─ intención anterior guardada; adjunto anterior borrado; origen (una vez)
 ├─ adjunto → BVA-MULTIMEDIA (texto en bva_adjunto_texto, o intención «comprobante», o respuesta y FIN) [FLU-05, IA-07]
 ├─ pregunta fija pendiente (lo_de_siempre / guardar_lista / pasar_asesor) → BVA-RESPUESTA-PREGUNTA (texto entero normalizado; «no» antes que «sí»; en la duda, sin permiso) [FLU-05]
 ▼
BVA-CLASIFICAR → bva_intencion (con estado, intención anterior, pregunta pendiente y pedido anterior) [IA-03; salida a campo por comprobar]
 ├─ fallo → M-FALLO + asesor (dentro) / M-FALLO-FUERA + pendiente + nota (fuera)
 ├─ sospechoso → revisar-mensaje, FIN en silencio
 ├─ etiqueta bva-atendido
 ├─ horario de atención por chat → bva_modo (ANTES de las rutas fijas, v1.2)                  [HOR-03 observado]
 ├─ dentro + pendiente-apertura (salvo cierre o baja) → BVA-PASO-ASESOR (aviso M-PASO-PENDIENTE) (v1.2)
 ├─ vacante · proveedor · baja · horario_sede · otro_cliente → BVA-RUTAS-FIJAS (a cualquier hora; la variante sale de bva_modo)
 └─ según bva_modo
      ├─ DENTRO → BVA-DENTRO
      │     asesor · queja · negocio · estado_pedido · pago · comprobante · pide_llamada → BVA-PASO-ASESOR
      │     saludo + 24 h + sin pedido abierto → bienvenida (o «lo de siempre» con pregunta pendiente)
      │     cierre sin pedido abierto → M-DE-NADA una vez
      │     resto → BVA-AGENTE-PEDIDOS (dentro)
      └─ FUERA → BVA-FUERA
            cierre → silencio · saludo → M-FUERA (≤ 1 cada 6 h) o recordatorio
            asesor · queja · negocio · estado_pedido · pago · comprobante · pide_llamada → pendiente + nota + UN aviso
            pedido · consulta · dato_pedido → pendiente ANTES de la IA → agente (fuera)
            otro → agente (fuera) sin pendiente; se marca si el cliente aporta algo
 ▼
BVA-AGENTE-PEDIDOS (IA con memoria, sin herramientas; JSON)                                    [IA-03, IA-04, IA-08 observado]
 ├─ claves → campos (vacío no sobrescribe; la ficha decl_ solo al confirmar)
 ├─ contador único: hubo_avance si → 0 · no → +1 · neutro → igual; ≥ 2 → asesor sin enviar la pregunta
 ├─ envía la respuesta solo si sigue la conversación (dentro) o en modo fuera; un mensaje (con prefijo de aviso si toca)
 ├─ pedido_listo → etiqueta + ficha + perfil; dentro: BVA-PASO-ASESOR; fuera: pendiente + BVA-NOTA
 └─ pasar_asesor → dentro: BVA-PASO-ASESOR; fuera: pendiente + BVA-NOTA

BVA-PASO-ASESOR: UN aviso (tabla motivo → mensaje, con trato; sede de la ficha como respaldo) → BVA-NOTA → equipo → quitar pendiente-apertura si el motivo es «pendiente» (v1.3) → transferir a humano  [HUM-01, HUM-03, HUM-07, HUM-09]
BVA-NOTA: P-RESUMEN (o nota armada con campos) → «Añadir nota»                                  [HUM-07 observada; HUM-09 documentada]
BVA-TOMAR (asesor, tras asignarse la conversación): transferir a humano, quitar pendiente-apertura y UN saludo M-TOMA con el nombre del asesor y la entrega   [HUM-01, HUM-02, HUM-03, CAM-01]
BVA-CERRAR (asesor, al terminar): limpia el pedido en curso → quita asignación → TRANSFERIR A BOT → M-GUARDAR-LISTA (o, en una conversación posterior, M-PERMISO-OFERTAS) si cumple todo [HUM-01, HUM-04; D-01, D-10]
```

**Agrupación (supuesto declarado, N-09)**: el retraso de respuesta agrupa los mensajes seguidos y el respaldo corre una vez por grupo; «Tipo de último mensaje» mira solo el último, así que un adjunto que no es el último del grupo no se lee. Riesgo abierto bajo; lo comprueba la comparativa 15/30 s en la entrada real.

## 3. Estados de la conversación (`bva_estado_conv`)

| Estado | Cómo se llega | Qué hace el siguiente mensaje | Sale por |
|---|---|---|---|
| `nuevo` (vacío) | Primer mensaje; o nueva conversación desde `cerrada`, `interes` o `con_asesor` en modo bot | Entrada completa; bienvenida si `actividad_24h` = 1 y es un saludo | Agente, ruta fija o asesor |
| `interes` | El agente responde una consulta sin productos anotados | Va al agente; no cuenta como pedido abierto | `tomando_pedido` si anota productos; a las 24 h, `nuevo` |
| `tomando_pedido` | El agente sigue con productos anotados | Va al agente con el pedido en curso en los campos `bva_*`; con 24 h sin actividad, el agente saluda breve y retoma (no hay bienvenida aparte) | `pedido_listo`, `pasar_asesor` o 2 respuestas sin avance |
| `pedido_listo` | Pedido confirmado dentro de horario (transitorio: pasa a `con_asesor` en el mismo turno) | — | `con_asesor` |
| `pendiente_apertura` | Petición fuera de horario (también pedido listo o consulta fuera) | Fuera: se añade a la solicitud. Dentro: M-PASO-PENDIENTE y asesor | `BVA-TOMAR` o `BVA-CERRAR` |
| `con_asesor` | BVA-PASO-ASESOR o BVA-TOMAR | Con modo humano, [H] deja el mensaje al asesor; si alguien devolvió la conversación al bot sin cerrar, se trata como nueva conversación | `BVA-CERRAR` |
| `cerrada` | BVA-CERRAR (que además devuelve al bot) | Como `nuevo`; la bienvenida exige 24 h desde la actividad registrada | — |

«Modo humano» (condición nativa) y «un asesor atiende» son estados distintos (`propuestas/2026-11-08-construccion-p2p3-carpeta.md:223-227`). **Pedido abierto** = etiqueta `pedido-solicitado` o estado `tomando_pedido`, `pedido_listo` o `pendiente_apertura` (D-11).

**Riesgo abierto (C-5/H-10)**: si el asesor termina o archiva **sin** ejecutar `BVA-CERRAR`, la conversación puede quedar en modo humano y el bot callará hasta que alguien la devuelva. Se mitiga con el procedimiento (RG y BVA-CERRAR en la formación del equipo), con la propuesta de que el flujo «Cerrar» de producción inicie `BVA-CERRAR` al publicar (decisión de Henry) y con el indicador I-16; no se da por resuelto.

## 4. Prioridad de las rutas (de arriba abajo; gana la primera)

1. Modo humano activo, o conversación asignada a una persona con estado `con_asesor` o `pendiente_apertura` → silencio.
2. Respuesta a una pregunta fija del bot (lo de siempre, guardar lista, oferta de asesor).
3. Fallo de la IA → mensaje neutro y asesor o pendiente.
4. Seguridad: enlace sospechoso → sin respuesta.
5. Dentro de horario con solicitud pendiente (salvo cierre o baja) → asesor con M-PASO-PENDIENTE.
6. Datos de otro cliente → M-OTRO-CLIENTE (o M-OTRO-CLIENTE-INSISTE con oferta de asesor); baja → M-BAJA; vacantes, proveedores, horario → respuesta fija, a cualquier hora, sin repetir la instrucción (L-11), con la variante de `bva_modo`.
7. Persona, queja, negocio, estado de pedido, pago, comprobante, llamada → asesor (dentro) o pendiente (fuera), con un aviso.
8. Pedido, consulta o dato de un pedido en curso → agente.
9. Saludo → bienvenida (si corresponde) o aviso fuera de horario.
10. Cierre sin pedido abierto → silencio fuera de horario; dentro, como máximo un «con gusto» por conversación, nunca ante una pregunta.

La prioridad de las condiciones de LucidBot es de arriba abajo y gana la primera que se cumple (FLU-05, PROC:272).

## 5. Entradas que el diseño necesita de la cuenta

| Pieza | Capacidad | Estado | Alternativa si falla |
|---|---|---|---|
| Entrada automática por el respaldo | Cada mensaje sin flujo abierto entra en el respaldo (C-13) | Por comprobar; compatible con la muestra (`propuestas/2026-11-04-alternativa-sencilla-p2-p3.md:152`) | No hay: sin C-13 el bot no se publica |
| Condición de modo humano | «Conversación transferida a humano» | Comprobada en lo básico (2026-11-08) | — |
| Transferir a bot desde un flujo | HUM-01 | Documentada (PROC:537-548) | El asesor usa el icono del robot (HUM-02) |
| Quitar la asignación | «Quitar Tarea» (HUM-04) | Observada | Se deja la asignación |
| Condición «conversación asignada» (salvaguarda de BVA-ENTRADA paso 3b) | HUM-05 | Observada (solo audio) | Solo el procedimiento BVA-TOMAR; sin él y sin asignación a una persona, el bot interrumpe (riesgo abierto, CP-66) |
| Mensajes del cliente en modo humano ejecutan algún flujo (C-12) | — | Por comprobar | Si no corren, [R] y la etiqueta de medición no se escriben (L1 de P-2/P-3) |
| Comparar y guardar fecha en un campo | C-2, C-3 | Por comprobar | Condición nativa «Interactuado en las últimas 24h» solo tras las tres pruebas de `propuestas/2026-11-08-construccion-p2p3-carpeta.md:239-244` |
| Salida de la IA a un campo propio | C-4 | Documentada (R2-60), no vista en la cuenta | Clasificador por palabras (FLU-05) |
| «Obtener datos de JSON» y condición «tiene algún valor» antes de establecer | IA-08, FLU-05 | Observada / documentada | Agente en modo texto + P-CLASIFICAR-ACCION |
| Salida «Fallo» de la IA | C-7 | Documentada | Condición «tiene algún valor» (IA-03) |
| Asignar a un equipo desde un flujo | HUM-03 | Documentada solo en el artículo (PROC:564) | Etiqueta de sede y filtro de bandeja |
| Horario | HOR-03 o «horario laboral» nativo | Observado | Condición de hora con franjas fijas |
| Tipo de último mensaje | FLU-05 | Documentada | Todo adjunto como «no legible» |
| Voz a texto y analizar imagen | IA-07 | Documentada | M-AUDIO-NO / M-ADJUNTO-NO-LEGIBLE |
| Botones en mensajes de flujo y su respuesta como texto | FLU-03 | Documentada (hasta 3); llegada como texto por comprobar (H-08) | Responder «1» o «2» |
| Lugares cerca de mí | H-8894986 | Documentada; no vista | M-SEDE-PREGUNTA |

## 6. Lo que el diseño **no** usa

- El agente predeterminado (795720), el agente de ventas de la plantilla (640295) ni ninguna función de IA de producción (L-38, L-39, L-41).
- `connect_user_to_human` en las acciones de IA (IA-06, PROC:408-416; contradicción 5).
- Secuencias, disparadores, difusiones y plantillas de marketing (R-15); los únicos envíos no inmediatos son las tres excepciones del principio 5 (M-GUARDAR-LISTA, M-PERMISO-OFERTAS y M-TOMA), todas dentro de la ventana de 24 h.
- Variables de la plantilla instalada (`*_LucidSales`) ni `{{api_key}}` (L-46, L-55).
- Flujos protegidos (L-50).
