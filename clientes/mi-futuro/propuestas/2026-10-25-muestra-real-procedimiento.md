# Muestra real de conversaciones de Mi Futuro: extracción, minimización y auditoría

**Fecha**: 2026-10-25 · **Tareas**: T-20261025-19 (herramienta) y T-20261025-20 (este documento) · **Ronda**: R-20261025-03
**Alcance pedido por Henry**: auditar hasta 30 conversaciones reales para revisar la atención al cliente y las oportunidades de venta, sin modificar el bot ni contactar a clientes.
**Autorización**: la de Henry, dentro de sus facultades. **No** es una autorización de Mi Futuro. U20 sigue **sin confirmar**. *(Superado el 2026-10-30: ver la nota siguiente.)*

> **Actualización 2026-10-30**: U20 resuelta para esta auditoría por la autorización escrita de Henry, que se identifica como administrador de Mi Futuro (`../autorizaciones/2026-10-30-u20-henry.md`). La pregunta de la §1 ya no se envía. Por H23 (opción A, 2026-10-30) la muestra puede guardarse antes del respaldo cifrado de P24, solo en este equipo. La vía sigue siendo la §2: la lectura de historiales no aparece en la especificación de la API (pregunta abierta en `api-swagger.md`), y abrir la bandeja con el navegador del agente enviaría datos sin minimizar a la IA y podría marcar chats como leídos.

## 1. Puerta U20: qué falta (una sola pregunta)
Ya consta en `clientes/mi-futuro/tratamiento-datos-pendiente.md` que no se sabe si existen la política, la autorización ni las finalidades. Para esta auditoría basta una confirmación concreta:

> **¿Puede el responsable del tratamiento de Mi Futuro confirmar por escrito, con nombre, cargo y fecha, que autoriza a TICDS a acceder a una muestra de hasta 30 conversaciones de sus clientes para auditar la atención y las ventas, y a procesarla, ya minimizada, con Anthropic, proveedor de IA en EE. UU.?**

Hasta que llegue esa confirmación:
- el agente **no lee** la muestra, porque leerla ya es procesarla con Anthropic;
- la extracción y la minimización son locales y las hace una persona;
- ~~la respuesta se registra como U20 con su evidencia (dónde está el escrito), no como una frase del chat.~~ *(Superado el 2026-10-30 por indicación de Henry: su autorización escrita en la sesión queda registrada como evidencia.)*

## 2. Cómo obtener la muestra (sin exportación ni API)
- La lectura del historial **no aparece en la especificación** de la API (`conocimiento/lucidbot/api-swagger.md`, pregunta abierta). *(Matiz 2026-10-30, H24.)*
- **No está documentado** que el panel exporte conversaciones (sí está documentada la exportación de contactos, que no sirve aquí).
- La captura con un flujo hacia n8n cambiaría un flujo de producción, así que queda fuera.
- La vía es **copiarla a mano desde la bandeja de entrada (Inbox) del panel**.

**Selección (30 como máximo, de las últimas 2 a 4 semanas):**
- unas 10 con intención de compra o pedido;
- unas 10 en las que intervino un asesor o el cliente pidió a una persona;
- unas 10 al azar, por ejemplo una de cada N en el orden de la bandeja.

Hay que mezclar canales si hay más de uno. Se excluyen las que traten datos de salud o de menores, o cualquier otro dato sensible, y se anota cuántas se excluyeron (solo el número). Anota también cómo elegiste: fechas y criterio.

**En el panel: consultar sin cambiar nada, sabiendo que consultar puede tener efectos.** Abrir un chat puede marcarlo como leído o sacarlo de filtros como «sin respuesta», y eso puede hacer que un asesor de Mi Futuro pase por alto a un cliente pendiente. No se afirma que mirar el panel no tenga efectos.

- Elige solo conversaciones **ya leídas y cerradas**. Excluye las no leídas, las que esperan respuesta y las que estén en curso.
- Si abres una no leída por error, avisa al equipo de Mi Futuro.

Pasos:
1. Abre *Inbox* y entra en cada conversación elegida.
2. **No** toques el indicador «El bot está activo», no reasignes, no uses «Enviar Flujo» y no escribas al cliente.
3. Copia los mensajes visibles en la plantilla de abajo. No copies el nombre, el teléfono ni la foto del contacto de la cabecera.
4. Guarda el archivo como UTF-8 en `clientes/mi-futuro/privado/` (Git lo excluye). Por ejemplo: `privado/muestra-2026-10.txt`.

**Plantilla** (una cabecera `### CONVERSACION` por conversación):
```
### CONVERSACION
canal: whatsapp
etiquetas: minorista, recurrente
--- 2026-10-20 09:15 | cliente
texto del mensaje (puede ocupar varias líneas)
--- 2026-10-20 09:16 | bot
texto
--- 2026-10-20 09:20 | asesor
[audio]
```
- **Emisores**: `cliente`, `bot`, `asesor` y `sistema`.
- **Medios**: una línea sola con `[audio]`, `[imagen]`, `[video]`, `[archivo]`, `[ubicacion]` o `[sticker]`.
- **Hora**: la de Colombia en formato de **24 horas** (`AAAA-MM-DD HH:MM`, por ejemplo `21:16`, no «9:16 p. m.»). Si el panel la muestra de otra forma, conviértela. Una cabecera con otro formato da error y no se procesa.
- **Canales**: `whatsapp`, `instagram`, `messenger`, `web`, `telegram` u `otro`.
- `etiquetas` es opcional, tal como aparezcan en el panel.

## 3. Minimización local (sin IA) y revisión humana
La ejecuta Henry en su terminal, desde la carpeta `herramientas/`. Solo imprime recuentos, nunca texto:
```powershell
python -c "import json; from botops.preparar_muestra import preparar_archivo as p; print(json.dumps(p('mi-futuro', 'privado/muestra-2026-10.txt', 'privado/muestra-2026-10.json', {'desde': '2026-10-01', 'hasta': '2026-10-25'}, 'copiada a mano del panel por Henry'), ensure_ascii=False, indent=1))"
```
(Ajusta los nombres de archivo y las fechas. También sirve el punto de entrada `python -m botops.preparar_muestra` con los mismos seis argumentos. El agente no ejecuta este comando: el hook bloquea en la shell las rutas de la carpeta privada.)

- **Qué intenta hacer** (cubre los casos de `pruebas/test_preparar_muestra.py`, no todos los posibles):
  - asigna seudónimos `c-0001`…;
  - sustituye nombres que la persona declara o que siguen a un tratamiento («me llamo…», «soy…», «mi esposo…», «don…»), en minúsculas o mayúsculas, además de correos, teléfonos, documentos (cédula o NIT), direcciones con `#`, placas, barrios y URL;
  - conserva precios (`$12.500`, «vale 125.000»), cantidades, fechas, horas y señales de segmento («soy mayorista»), porque la auditoría los necesita;
  - produce `botops-conversaciones-v1` marcado «REVISIÓN HUMANA PENDIENTE».
- **Qué no garantiza**: el seudónimo no anonimiza, y el texto libre puede seguir identificando a alguien. El informe enumera los mensajes que todavía parecen tener datos personales: dos palabras con mayúscula seguidas, números largos, «@», «don» o «señora» seguidos de un nombre.
- **Revisión humana obligatoria e íntegra**: la minimización no basta. Hay que leer **toda** la muestra, mensaje por mensaje:
  1. abre el `.json` y empieza por los mensajes del informe (`revisar`). **Esa lista no es exhaustiva**: no detecta, entre otros, nombres en minúsculas sin disparador («ana perez quiero arroz»), nombres en mayúsculas con partículas («ANA DE LA TORRE») ni direcciones sin `#` escritas con el nombre de la vía («av boyaca 12-34»). Además, «soy …» o «mi mamá …» seguidos de un oficio pueden quedar como `[NOMBRE]`: compáralo con tu plantilla;
  2. lee después **todos** los demás, buscando nombres, direcciones escritas de otra forma, correos o usuarios disfrazados, pedidos con datos personales o terceros mencionados;
  3. corrige a mano con `[NOMBRE]`, `[DIRECCION]` o `[DATO]`;
  4. avísame cuando esté revisada.

## 4. Guía de la auditoría (U20 confirmada el 2026-10-30; falta la muestra revisada)
Skill `auditar-conversaciones` con el agente `auditor-conversacional`. Por conversación y dimensión se registra lo observado, separado de las hipótesis:

| Dimensión | Qué se registra |
|---|---|
| Preguntas sin resolver y respuestas incorrectas | pregunta del cliente; si la respuesta fue correcta, incorrecta, incompleta o ausente; `causa_fallo` |
| Precios, disponibilidad y catálogo | precio o disponibilidad dichos por el bot frente a lo que se puede verificar. Sin catálogo de referencia queda como «no verificable», no como error |
| Intención, pedido y compra | `interes` o `pedido_solicitado`. **Nunca** `compra_verificada` sin evidencia del sistema de ventas (`docs/modelo-comercial.md`) |
| Cierre y venta complementaria | momento en que se pudo cerrar o sugerir otro producto y no se hizo |
| Minorista, mayorista o recurrente | señal concreta, por ejemplo volumen o «como siempre», y su grado de certeza; si no hay señal, `sin_clasificar` |
| Frustración y atención humana | sentimiento, frustración, si pidió una persona y si se escaló a tiempo |
| Seguimiento e integración | promesas sin cumplir («le confirmo»), flujos rotos, datos que el bot no tenía |

- **Resultado**: `clientes/mi-futuro/auditorias/AAAA-MM-DD-muestra-real.md`.
  - Métricas con n y porcentaje, **solo de la muestra** y **por grupo de selección** (pedido, asesor, azar), porque dos tercios se eligen a propósito: no se extrapolan a todos los clientes.
  - Citas mínimas pasadas por `redactar()`.
  - Prioridad según impacto comercial × frecuencia.
  - Propuestas concretas de prompt y de flujo para `/proponer-mejora`.
- **No** se publica nada, no se cambia el bot y no se contacta a nadie.
