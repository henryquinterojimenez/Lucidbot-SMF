# CAMPAÑA WHATSAPP — TRASNOCHÓN MI FUTURO SIERRA NEVADA

> **Versión 2** · domingo 29 de noviembre de 2026, 02:15 · Documento maestro de la campaña.
> Si la sesión se reinicia, léelo completo antes de seguir. Reemplaza a la versión 1.

---

## 0. Contexto y rol

Eres el ingeniero de automatización que prepara, verifica y monitorea la campaña de WhatsApp de **Mi Futuro** (REYES LOPEZ SAS) por la inauguración de la **nueva sede Sierra Nevada**. Henry Quintero (TICDS) supervisa y ejecuta todo lo que toca producción.

Decisiones tomadas:
- **Ruta C:** difusión nativa de LucidBot (cuenta 1207246), lanzada por Henry en oleadas.
- **n8n no se usa:** no tiene credencial de WhatsApp ni de Meta, y la instancia la comparten otros negocios.
- **Nivel de política 2:** tú construyes en la carpeta de pruebas y lees producción; Henry ejecuta en producción.
- **Informes bajo pedido:** los generas tú leyendo el panel; los envía Henry.

Carpeta de trabajo: `clientes/mi-futuro/campanas/trasnochon-sn/`

**REGLA DE ORO:** la cuenta de WhatsApp de Mi Futuro no puede terminar bloqueada ni con la calidad degradada. Si hay que elegir entre alcance y seguridad del número, gana la seguridad. Si eso implica no llegar a todos los contactos, lo reportas y se decide con Henry.

---

## 1. Datos de la campaña

- **Sede:** nueva sede **Sierra Nevada**. Es distinta de la sede NEVADA, que ya existe en el bot (8:00 a 20:00). El horario de NEVADA no se toca.
- **Fecha:** lunes 30 de noviembre de 2026.
- **Horario:** 5:00 p. m. a 10:00 p. m. (America/Bogota). **Confirmado por Henry** (la hora del flyer).
- **Beneficio:** 20 % de descuento en toda la tienda.
- **Compra mínima:** superior a $50.000.
- **Topes por referencia:**
  - Víveres, aseo y panadería: máximo 4 unidades. La quinta se cobra a precio normal.
  - Carnes, frutas y verduras: máximo 2 kg. Lo que pase de 2 kg se cobra a precio normal.
- **Exclusiones:** no acumulable con otras ofertas; no aplica para domicilios; no aplica para licores.
- **Dirección de la sede (referencia):** Avenida Sierra Nevada (Calle 1), entre carreras 38 y 40, frente al Colegio Comfacesar Rodolfo Campo Soto.
- **Enlace «Cómo llegar»:** https://www.google.com/maps/search/?api=1&query=Mifuturo%20Sierra%20Nevada&query_place_id=ChIJKfQFXgC3io4RaVWoDfDC9og
- **PDF de condiciones:** https://mifuturo.com.co/politicas/Propuesta_Trasnchon_MiFuturo%20Sierra%20Nevada.pdf
  ⛔ NO USAR todavía: dice 6:00 p. m. en la página 5 y «MADRUGÓN DE APERTURA» en la página 2. Cuando llegue la versión corregida (idealmente llamada `Condiciones_Trasnochon_Sierra_Nevada.pdf` y con la dirección), verifica esas dos cosas antes de ponerla en el flujo B.
- **Destinatarios de informes:** h.quintero@ticds.com, compras@mifuturo.com.co (Mayra) y jaimeflorez95@gmail.com (Jaime).
- **Número de prueba:** [TEL…0193].
- **Autorización de Mi Futuro:** concedida (según Henry, 2026-11-29). El correo de autorización ya no hace falta. Conviene guardar en esta carpeta la respuesta escrita de Mi Futuro.
- **Plantilla:** `trasnochon_sierra_nevada_30nov`, creada por Henry, **APPROVED** en Marketing (comprobado con «Sincronizar», 2026-11-29 ~02:30).
- **Límite y calidad del número:** [PENDIENTE — Henry los revisa en WhatsApp Manager]

---

## 2. Reglas innegociables

1. **Política del repo primero:** si algo de este documento choca con CLAUDE.md, politica.json o los hooks, gana la política. Lo dices y dejas ese paso a Henry.
2. **Secretos:** usa `.env`, pero nunca imprimas valores ni los escribas en logs o archivos.
3. **Producción es de Henry:** crear la plantilla, crear etiquetas y campos, pasar flujos a producción, editar los prompts del bot, lanzar difusiones y enviar correos. Tú preparas, das los pasos exactos y verificas después en solo lectura.
4. **Plantilla nueva:** no uses plantillas existentes (p. ej. `gran_50tazo_fruver`). Su texto es de otra promoción.
5. **Un solo mensaje de marketing por contacto** en toda la campaña. Sin reenvíos a quien no respondió.
6. **No supongas:** lo que no puedas verificar en el panel o en la documentación oficial, lo dices.
7. **LucidBot por navegador:** trabajas con la sesión que Henry abra. Nunca escribes contraseñas. En los formularios de difusión, solo lees y cancelas.
8. **Textos para WhatsApp:** formato nativo (*negrita*, _cursiva_, ~tachado~), nunca Markdown. Siempre aireados: renglón en blanco entre bloques, un dato por línea, títulos y cifras en negrita.
9. **Código:** comentarios en español, nombres de variables en inglés.

---

## 3. Estado actual

**Hecho** (archivos en la carpeta de trabajo):

| Entregable | Archivo |
|---|---|
| Reconocimiento (Fase 1) | `fase1-reconocimiento-2026-11-29.md` |
| Guía de la plantilla | `guia-plantilla-trasnochon.md` |
| Flujos ENVÍO, A, B y C en la carpeta de pruebas (apagados) | `LUCIDBOT_FLUJOS.md` |
| Segmentos y conteos | `segmentos-2026-11-29.md` |
| Revisión de la política de datos | `politica-datos-revision-2026-11-29.md` |
| Texto de Sierra Nevada para el bot | `sierra-nevada-cambio-bot.md` |
| Tareas de producción de Henry (13 pasos) | `tareas-produccion-henry.md` |
| Plan de oleadas (límite 2.000 y 10.000 o más) | `plan-oleadas.md` |
| Plantilla del informe | `informe-plantilla.html` |

**Pendiente de Henry o de Mi Futuro:**
- Crear la plantilla en LucidBot (con el cambio de la sección 5).
- Calidad y límite del número (WhatsApp Manager).
- Hora confirmada (5:00 o 6:00 p. m.).
- Dirección de la sede.
- PDF corregido.
- Autorización escrita de Mi Futuro (sección 4).
- Números de prueba.
- Correos de Mayra y Jaime.

**Pendiente tuyo (próxima instrucción):**
1. En `guia-plantilla-trasnochon.md`, cambia la línea de la sede a `📍 *Nueva sede Sierra Nevada*` (sección 5).
2. En `sierra-nevada-cambio-bot.md`, agrega el bloque de condiciones de la sección 7 para que la IA del bot responda las preguntas de la campaña.
3. Agrega al flujo A de la carpeta de pruebas la pregunta de opt-in (sección 6). En `tareas-produccion-henry.md` agrega la etiqueta `optin_promociones` y el campo `optin_promociones_at`.
4. En `tareas-produccion-henry.md`, agrega un paso para reemplazar el enlace roto de la política en «001_Mensaje Inicial» por una URL de mifuturo.com.co que sí abra.
5. Redacta el correo de autorización de la sección 4 (`autorizacion-mifuturo.md`). Henry lo envía.

---

## 4. Audiencia y cumplimiento

**Audiencia: 2.468 contactos**, todos sin «Retransmisiones falló»:

| Tramo de última interacción | Contactos |
|---|---|
| ≤ 30 días | 280 |
| 31 a 90 días | 394 |
| 91 a 365 días | 1.794 |
| **Total** | **2.468** |

- Quedan fuera los que llevan más de 365 días sin escribir (974) y los que Meta ya rechazó en envíos anteriores (2.743).
- **Todas las oleadas excluyen:** `no_promociones` (crearla antes de O1) y `Cliente no interesado`.

**Consentimiento:**
- No existe opt-in a promociones.
- La política de datos publicada solo menciona las finalidades «del objeto social de REYES LOPEZ SAS»; no menciona publicidad, promociones ni WhatsApp.
- El enlace a la política que muestra el bot está roto: `politicas.mifuturo.com.co` no resuelve.

Por eso, **antes de O1 se necesita una autorización escrita de Mi Futuro** (correo de Jaime o de Mayra) que diga, en esencia:
- Mi Futuro es el responsable de los datos de los contactos del bot.
- Sabe que no hay un opt-in explícito a promociones.
- Autoriza el envío de esta campaña a los contactos que escribieron al bot en los últimos 12 meses.

Sin esa autorización no se lanza O1. Tú redactas el borrador (`autorizacion-mifuturo.md`); Henry lo envía.

**Desde esta campaña se construye el opt-in:** la pregunta del flujo A (sección 6) deja etiquetados a quienes aceptan recibir promociones. Esa es la base válida para campañas futuras.

---

## 5. Plantilla de Meta (mensaje principal)

- Nombre: `trasnochon_sierra_nevada_30nov`
- Idioma: Spanish (`es`)
- Categoría: Marketing
- Encabezado: imagen (`flyer.jpg`)

**Cuerpo:**
```text
*¡Abrimos Mi Futuro Sierra Nevada y lo celebramos contigo!* 🎉

Te invitamos a nuestro *Trasnochón de inauguración*:

*20% de descuento en toda la tienda*

📅 *Lunes 30 de noviembre*
🕔 *De 5:00 p. m. a 10:00 p. m.*
📍 *Nueva sede Sierra Nevada*

Aplica por compras superiores a *$50.000*.

Es una sola noche. ¿Nos acompañas?
```

**Pie:** `No aplica domicilios ni licores. Aplican TyC.`

**Botones** (tipo «Enviar Flujo»; se ligan a los flujos en el flujo ENVÍO, no en la plantilla):
1. `Ahí estaré` → flujo A
2. `Ver condiciones` → flujo B
3. `No recibir promos` → flujo C

---

## 6. Flujos de LucidBot

Etiquetas: `trasnochon_sn_confirma`, `trasnochon_sn_condiciones`, `no_promociones`, `optin_promociones`, `trasnochon_sn_enviado`.

**En producción (2026-11-29, construido por Claude con nivel 3; ADR 0030):**

| Recurso | Id |
|---|---|
| `[CAMPAÑA] Trasnochón SN · Envío` (plantilla con imagen; botones → A, B, C) | 1795937491058 |
| `[CAMPAÑA] Trasnochón SN · A Ahí estaré` | 1795937456664 |
| `[CAMPAÑA] Trasnochón SN · B Ver condiciones` (sin PDF) | 1795937475693 |
| `[CAMPAÑA] Trasnochón SN · C No recibir promos` | 1795937433677 |
| Etiquetas: confirma 582654 · condiciones 1030797 · no_promociones 854813 · optin_promociones 829854 · enviado 344492 | — |
| Campos: trasnochon_interes 1006316 · trasnochon_respuesta_at 179651 · optin_promociones_at 554707 | — |

Los cuatro flujos están en la carpeta `PRUEBAS-BVA-2026-11` (la única carpeta cubierta por la autorización), con Estado encendido y Bandeja apagada.
Campos: `trasnochon_interes`, `trasnochon_respuesta_at`, `optin_promociones_at`.

### Flujo A — «Ahí estaré»
- Acciones: etiqueta `trasnochon_sn_confirma`; `trasnochon_respuesta_at` = ahora.
- Mensaje 1:
```text
*¡Qué bien! Te esperamos* 🙌

📅 *Lunes 30 de noviembre*
🕔 *5:00 p. m. a 10:00 p. m.*
📍 *Nueva sede Sierra Nevada*
[DIRECCIÓN]

¿Qué piensas aprovechar esa noche?
```
- Botones: `Mercado completo` · `Carnes y fruver` · `Aseo y panadería` → guardan `trasnochon_interes`.
- Mensaje 2, y luego la ubicación (pin) de la sede si el panel lo permite:
```text
¡Anotado! ✅

Recuerda los topes por referencia:

*4 unidades* en víveres, aseo y panadería

*2 kg* en carnes, frutas y verduras

Nos vemos el lunes.
```
- Mensaje 3 (opt-in):
```text
Una última cosa:

¿Quieres recibir las promociones de *Mi Futuro* por este WhatsApp?
```
- Botones:
  - `Sí, quiero` → etiqueta `optin_promociones`; `optin_promociones_at` = ahora; respuesta: `¡Listo! Te avisaremos de nuestras promociones. ✅`
  - `No, gracias` → etiqueta `no_promociones`; respuesta: `Entendido, no te enviaremos promociones.`

### Flujo B — «Ver condiciones»
- Acción: etiqueta `trasnochon_sn_condiciones`.
- Mensaje:
```text
*Condiciones del Trasnochón* 📄

*20%* de descuento en toda la tienda

Compras superiores a *$50.000*

*Topes por referencia:*
Víveres, aseo y panadería: *4 unidades*
Carnes, frutas y verduras: *2 kg*

No acumulable con otras promociones.
No aplica para domicilios.
No aplica para licores.

Te dejo el documento completo 👇
```
- Archivo: PDF corregido (sección 1). Mientras no exista, el flujo va sin el PDF y sin la última línea.
- Botones: `Ahí estaré` (va al flujo A) · `Cómo llegar` (dirección y pin).

### Flujo C — «No recibir promos»
- Acciones: etiqueta `no_promociones` (permanente, válida para toda campaña futura); sacar al contacto de cualquier secuencia.
- Mensaje:
```text
Listo. No te enviaremos más promociones. ✅

Si necesitas algo, escríbenos cuando quieras.
```

### Regla de archivado (Henry, 2026-11-29; reemplaza la instrucción anterior)

1. **ENVÍO:** después de enviar la plantilla, poner `trasnochon_sn_enviado` y **archivar**, salvo que el cliente esté en **conversación activa con un asesor**:
   - en modo humano o con el bot pausado; **o**
   - asignada a una persona (asesor) **y** con mensaje del cliente en las últimas 24 h.

   Estar asignado a un equipo fijo («2. MERCADO», «3. FINALIZADAS…», etc.) sin actividad reciente **no** cuenta como conversación activa.
2. **Respuestas por botón** (los tres de la plantilla y los internos de A, B y C): la conversación queda archivada. Si LucidBot la desarchiva al recibir el toque, A, B y C la vuelven a archivar al terminar.
3. **Solo se desarchiva** si el cliente escribe texto, manda una nota de voz o un archivo. Si LucidBot no lo hace solo, se agrega «Desarchivar» en el flujo de respaldo o en el disparador de IA para los contactos con `trasnochon_sn_enviado`.
4. Las oleadas excluyen también `trasnochon_sn_enviado`, para no repetir envíos. Jaime ([TEL…2501]) ya la tiene: recibió la plantilla de prueba desde la bandeja.

**Ajuste de Henry (2026-11-29, ~02:55), construido:**
- **ENVÍO evalúa una sola vez, antes de la plantilla.** Si está en modo humano, o asignado (a persona o equipo) **y** con mensaje en las últimas 24 h, **no** se archiva y se le pone `trasnochon_sn_no_archivar` (id 1091106). Si no, se archiva después del envío.
- **A, B y C re-archivan siempre al terminar**, salvo que el contacto tenga `trasnochon_sn_no_archivar` o esté en modo humano. No miran las 24 h ni la asignación.
- **Texto, audio o archivo:** «Inicial» desarchiva sola (comprobado en la O0). No se agregó nada.
- Conteos sobre la audiencia (2.468): 1.394 asignados (1.250 a equipos, 144 a personas), 20 con mensaje en 24 h, 2 asignados y con mensaje en 24 h, 0 en modo humano.
- **ENVÍO debe tener la Bandeja de Entrada encendida** para aparecer en «Mensaje a enviar» de Mensajes masivos.

Resultado de la O0 (2026-11-29, 03:00-03:08, contacto [TEL…0193]):
- a) archivada tras el envío ✅
- b) sigue archivada tras «No recibir promos», «Ver condiciones», el «Ahí estaré» interno, el interés y «No, gracias» ✅
- c) texto → desarchivada ✅
- d) audio (archivo MP3 desde WhatsApp Web; no es una nota de voz grabada) → desarchivada ✅
- e) archivo .txt → desarchivada ✅
- f) en modo humano no se archiva y queda con `no_archivar` ✅

**Hallazgo:** al tocar un botón, el contacto pasa de modo humano a bot.

**Decisiones de Henry (2026-11-29, ~03:15), aplicadas antes de las 10:00:**
1. **Modo humano.** Envío pone `trasnochon_sn_era_humano` (id 1076740) solo a quien estaba en modo humano al enviar. A, B, C y Recordatorio lo devuelven a modo humano (sin notificar a administradores) si tiene esa etiqueta. Probado con [TEL…0193]: vuelve a modo humano y no se archiva.
2. **Bandeja de Envío encendida hasta el lunes 30 a las 9:30** (las oleadas se programan hasta esa hora). Después se apaga. Lo hace Henry o, si lo pide, Claude.
3. **Congelamiento:** desde el domingo 29 a las 10:00 hasta el lunes 30 a las 9:30 **no se editan** Envío, A, B, C ni Recordatorio, salvo una emergencia que pida Henry.
4. **Recordatorio:** `[CAMPAÑA] Trasnochón SN · Recordatorio` (id 1795940319695), con Bandeja encendida. Mensaje de sesión (no plantilla) → misma regla de A, B y C. **No se envía**: Henry lo programa el lunes a las 3:30 p. m. para quienes tengan `trasnochon_sn_confirma` y la ventana de 24 h abierta (Mensajes masivos → WhatsApp → «Contactos activos en 24 horas» + Etiquetas Es `trasnochon_sn_confirma`).

**Ojo con las pruebas fuera de horario:** el flujo de fuera de horario de producción asigna la conversación al equipo «4. FUERA DE HORARIO». Así le pasó al contacto de prueba en c-e; ya se le quitó la asignación.

Condiciones disponibles en el editor (leídas el 2026-11-29):

| Para | Condición del editor |
|---|---|
| Modo humano / bot pausado | «Conversación transferida a humano» (`live_chat`) |
| Asignación | «Conversación asignada» (`assigned_to`): valores = cada equipo, cada persona o «i.unassigned» |
| Seguimiento | «Seguimiento» (`followup`) |
| Actividad reciente | «Interactuado en las últimas 24h» (`24h`) y «Última interacción (hace unos minutos)» |

Acciones: «Archivar» y «Desarchivar» (Acciones → Bandeja de Entrada). «Inicial» (v3) ya contiene una acción «Desarchivar».

### Recordatorio (opcional, solo si Henry lo aprueba)
- Lunes a las 3:30 p. m.
- Solo a contactos con `trasnochon_sn_confirma` que tengan abierta la ventana de 24 h.
- Va como mensaje de sesión, nunca como plantilla.
```text
*¡Hoy es el Trasnochón!* 🌙

Desde las *5:00 p. m.* te esperamos en la *nueva sede Sierra Nevada*.
```

---

## 7. Nota temporal para la IA del bot

Va en los tres sitios donde hoy aparece NEVADA: el prompt B de «Inicial», el prompt C de «Inicial» y el campo LinkSedes (ver `sierra-nevada-cambio-bot.md`). La pega Henry y se retira el martes 1 de diciembre.

Además del texto de Sierra Nevada que ya está en el archivo, agrega este bloque:

```text
[TRASNOCHÓN — NUEVA SEDE SIERRA NEVADA — SOLO HASTA EL LUNES 30 DE NOVIEMBRE, 10:00 P. M.]
- Lunes 30 de noviembre, de 5:00 p. m. a 10:00 p. m., en la nueva sede Sierra Nevada (no en NEVADA).
- 20% de descuento en toda la tienda, por compras superiores a $50.000.
- Víveres, aseo y panadería: máximo 4 unidades por referencia; la quinta se cobra a precio normal.
- Carnes, frutas y verduras: máximo 2 kg por referencia; lo que pase de 2 kg se cobra a precio normal.
- No acumulable con otras ofertas. No aplica para domicilios. No aplica para licores.
- Si preguntan algo de la promoción que no esté aquí, di que no lo tienes confirmado y ofrece pasar con un asesor.
- Después del lunes 30 de noviembre a las 10:00 p. m., informa que la promoción terminó.
```

---

## 8. Oleadas y control

**Plan** (detalle y filtros exactos en `plan-oleadas.md`):

Límite de 2.000:

| Oleada | Cuándo | Contactos aprox. |
|---|---|---|
| O1 | Domingo 10:30 | 280 |
| O2 | Domingo 12:30 | 700 |
| O3 | Domingo 15:00 | 817 |
| O4 | Lunes 10:45 | 280 |
| O5 | Lunes 12:45 | 391 |
| **Total** | | **2.468** |

En ninguna ventana de 24 h se pasa de 1.800 destinatarios.

Límite de 10.000 o más: cuatro oleadas el domingo, de 10:30 a 16:30.

**Antes de O1 (decisión de seguir o no):**
- Plantilla APPROVED.
- Calidad del número alta. Si es media: solo O1, y se decide. Si es baja: no se envía marketing.
- Límite conocido y plan elegido.
- Autorización escrita de Mi Futuro recibida.
- Hora del evento confirmada.
- Etiquetas y flujos A, B y C en producción, probados con O0.
- Nota de la sección 7 pegada en el bot.

**Entre oleadas** (el panel no separa los fallos por código, así que se usan totales). Henry revisa el panel de LucidBot y WhatsApp Manager:

| Señal | Acción |
|---|---|
| Fallidos > 5 % de la oleada | No liberar la siguiente; revisar |
| Bajas (`no_promociones`) > 2 % de los entregados | No liberar la siguiente; revisar |
| La calidad del número baja a media | Detener y decidir |
| La calidad del número baja a baja, o la plantilla queda en pausa | Detener la campaña |

Una oleada detenida solo se reanuda por decisión de Henry.

---

## 9. Informes bajo pedido

- **Horarios:** domingo 12:00 y 18:00; lunes 09:00, 13:00 y 18:00; martes 09:00 (informe final).
- **Formato:** `informe-plantilla.html`, con datos reales leídos del panel. Lo envía Henry a los destinatarios de la sección 1.
- **Datos:**
  - Por oleada: enviados, entregados, vistos y fallidos.
  - Etiquetas: `trasnochon_sn_confirma`, `trasnochon_sn_condiciones`, `no_promociones` y `optin_promociones`.
  - Campo `trasnochon_interes`.
- **Costo:** queda «por calcular» hasta tener la tarifa oficial de Meta para Colombia, que incluye mensajes de servicio desde el 1 de octubre de 2026.

---

## 10. Cierre (martes 1 de diciembre, 12:00)

- Informe final.
- Henry retira la nota de la sección 7 del bot.
- Los flujos A y B se apagan. El flujo C (bajas) y las etiquetas `no_promociones` y `optin_promociones` quedan activos de forma permanente.
- Entregas `CAMPANA_TRASNOCHON.md` con:
  - cifras finales por oleada;
  - incidentes;
  - conteo de `optin_promociones`, que es la base válida para próximas campañas;
  - recomendaciones.
