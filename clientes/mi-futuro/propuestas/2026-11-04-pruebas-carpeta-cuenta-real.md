# Pruebas de P-2/P-3 en una carpeta de la cuenta real: comprobación previa

- **Cliente:** mi-futuro · **Tarea:** T-20261101-05 · **Fecha:** 2026-11-04
- **Autorización (Henry, 2026-11-04):**
  - crear una carpeta nueva de flujos en la cuenta SupermercadoMiFuturo (Account ID 1207246) y construir en ella los flujos nuevos de P-2/P-3;
  - no autoriza modificar los flujos que atienden a clientes, el respaldo, las palabras clave, los disparadores, las secuencias ni los ajustes;
  - tampoco Modo Desarrollo, contactos o conversaciones reales, ni abrir Ajustes, perfil o Whitelabel.
- **Estado:** **ejecución detenida antes de crear nada.**
  - La separación del contacto de prueba no se puede garantizar con lo documentado (§2).
  - La política bloquea hoy cualquier escritura (§4).
  - **No se creó ni modificó nada en la cuenta.** Todo este documento es comprobación documental; no hay pruebas ejecutadas.

## 1. Cómo iniciar solo los flujos de prueba con un contacto de prueba

| Mecanismo | Fuente | Qué inicia |
|---|---|---|
| **«Enviar flujo» desde la bandeja**, sobre la conversación de un contacto concreto | R2-15 (artículo 9524458); H-8895344; vídeo `jqKdQLHKlhI` | Solo el flujo elegido y solo para ese contacto, sin disparador. El flujo tiene que estar activo (publicado) para poder enviarse (ficha `EMP9L_6Ygs4`) |
| «Obtener enlace» del flujo | Vídeo `NEDeh3kQeHw` | Inicia el flujo a quien abra el enlace. **Cualquiera que tenga el enlace** puede iniciarlo, así que no es exclusivo de un contacto |
| «Vista previa» del editor | Vídeos `J9KE6FLc748` y `Gpuff5iKUIA` | **No documentado** qué hace ni a quién envía |

**Mecanismo elegido:** «Enviar flujo» desde la bandeja al contacto de prueba. Es el único documentado que se dirige a un solo contacto.

## 2. ¿Puede activar también flujos, disparadores o secuencias existentes?

**Sí, o no está descartado.** Una carpeta no aísla nada. Los puntos concretos son estos:

1. **Mensajes entrantes del contacto.** Todo mensaje que no capture un paso de espera de un flujo de prueba recorre la entrada de producción:
   - palabra clave «MifuturoV2» → InicialV2;
   - después la IA (Default Agent);
   - después el respaldo «Inicial» 1778196538813.

   Fuentes: `auditorias/2026-10-30-recorrido-y-confirmacion.md` §1 y `auditorias/2026-11-01-lectura-v1-v6.md` V-6. Esto incluye:
   - **el primer mensaje**, que hace falta para abrir la conversación: en WhatsApp por la ventana de 24 h, y en el chat web porque el contacto se crea al escribir;
   - cualquier mensaje que llegue después de que termine el flujo de prueba.

   Ese recorrido puede enviar la bienvenida real, asignar el grupo 4 y transferir a asesores reales.
2. **No está documentado si una palabra clave o la IA se adelantan** a un paso «Esperar respuesta» de un flujo enviado a mano.
3. **No está documentado si «Enviar flujo» funciona con el bot apagado** para ese contacto. El interruptor por conversación aparece en el vídeo `PuAodKZy2Vk` [11:42]. Esa sería la forma de impedir el punto 1.
4. **Acciones de los flujos de prueba con efecto en la cuenta.** P-2/P-3 asigna el grupo 4 y transfiere a humano, y eso pondría al contacto de prueba en la cola de asesores reales. En la réplica habría que sustituirlo por una etiqueta propia de prueba. Además:
   - las etiquetas y los campos nuevos podrían activar reglas de «Desencadenadores y acciones». Las 11 estaban inactivas el 2026-10-30 (`auditoria-tecnica.md` H8); hay que volver a mirarlas el día de la prueba, solo leyendo;
   - las 2 secuencias tienen un estado de activación que no se ve en la lista.
   - **Observado el 2026-11-04, solo leyendo** (`rules`, `sequences` y `chatgpt-triggers`, con la URL comprobada antes de cada captura):
     - la raíz de «Desencadenadores y acciones» tiene **12 reglas, todas inactivas** (las 11 de antes más «Valor cambiado»);
     - las 9 carpetas no se revisaron una por una; «Mi Futuro v3» solo contiene subcarpetas;
     - en la raíz de Secuencias hay 2, «Mensajes remarketing - LucidSales» y «Salir de UpSell - LucidSales»;
     - las Funciones de IA incluyen ASESOR y Conectar_Asesor. Por eso los flujos de prueba **no deben usar el agente de producción ni sus funciones**, sino una acción de OpenAI propia y sin funciones.
5. **Casos que dependen de producción.** Se dejan como no ejecutables en esta modalidad, o solo como aproximación:
   - G5, intervención humana durante una espera;
   - G6, cierre por un asesor con «Cerrar»;
   - G9, bienvenida tras actividad de un asesor.

   El motivo: necesitan la entrada real por el respaldo, el modo humano y mensajes de asesor desde la bandeja real. Actuar como asesor en la bandeja real significa **enviar mensajes desde los canales reales de Mi Futuro** al contacto de prueba, y eso no está autorizado de forma explícita.

## 3. Canal para los mensajes sintéticos

- Canales conectados según la lectura del 2026-10-30: WhatsApp, Messenger e Instagram. El canal web aparece «sin estado claro».
- El enlace del chat web se obtiene en *Ajustes > Canales > Chatbot Web > «Obtener enlace»* (H-9508895). Es zona prohibida para agentes (incidente §7.3), así que **lo comprueba Henry**. Si el chat web estuviera publicado en un sitio de clientes, no serviría como canal aislado.
- Sin chat web, el canal sería el **WhatsApp de Henry escribiendo al número real de Mi Futuro**. Los mensajes los envía Henry; Claude no puede escribir desde ese teléfono.

## 4. Ajuste mínimo de la política (lo aplica Henry)

Hoy `permitir mi-futuro prueba_sandbox --recurso …` da BLOQUEADO (`recursos_sandbox: []`). Crear flujos en la cuenta real es `escritura_externa`, de nivel 3, y la etapa máxima es 2 (`politica.py`), así que también está bloqueado.

**Propuesta mínima, sin registrar la cuenta entera:** declarar como recurso de prueba solo la carpeta y el contacto de prueba.

```diff
-  "recursos_sandbox": [],
+  "recursos_sandbox": ["lucidbot:1207246:carpeta:PRUEBAS-P2P3-2026-11"],
```

La decisión `docs/decisiones/0017-…` tiene que decir:

- que es una **excepción** sobre la cuenta real;
- que cubre solo:
  - crear la carpeta «PRUEBAS-P2P3-2026-11» y flujos dentro de ella;
  - publicarlos sin conectarlos a palabras clave, disparadores ni al respaldo;
  - enviarlos desde la bandeja únicamente al contacto de prueba;
  - leer, sin cambios, los disparadores y las secuencias;
- que no cubre:
  - otros flujos;
  - mensajes del bot o de asesores a cualquier otro contacto;
  - ajustes;
  - Modo Desarrollo.

**Salvedad:** así la operación pasa por `prueba_sandbox` (nivel 2) aunque el recurso esté dentro de producción. La alternativa fiel sería subir la etapa y el nivel a 3 con una autorización con alcance. Eso cambia el techo de todo el proyecto, así que no se recomienda. La elección es tuya.

`bots.json` no cambia, porque no hay una cuenta nueva.

### 4.1 Alcance real comprobado

Comprobado con pruebas locales y una política ficticia: `pruebas/test_politica_alcance_carpeta.py`, 6 pruebas OK.

| Pregunta | Respuesta comprobada |
|---|---|
| ¿Cómo interpreta la cadena? | Como una **cadena opaca**, con coincidencia exacta y sensible a mayúsculas. No extrae la cuenta ni la carpeta |
| ¿Qué operaciones permite? | Solo `prueba_sandbox` (nivel 2). `escritura_externa`, `envio_mensaje`, `publicacion` y `campana` siguen bloqueadas (nivel 3 > etapa 2) |
| ¿Comprueba la cuenta y la carpeta reales? | **No.** Nada en el código relaciona la cadena con la URL del panel, el `acc` ni el id de una carpeta |
| ¿Impide actuar sobre otra carpeta? | Solo si quien actúa consulta `permitir` con la cadena de la otra carpeta, que sale BLOQUEADO. **Las acciones con Claude in Chrome no pasan por `politica.py`**: un clic en otra carpeta no lo para el código |
| ¿Y los flujos que llaman a recursos externos? | `prueba_sandbox` no lleva detalle de lo que hace el flujo. Una solicitud a una API externa, un envío a otro contacto o una transferencia a asesores pasaría la misma comprobación |
| ¿Qué queda solo en el procedimiento? | La URL y la carpeta donde se hace clic, el contacto al que se envía, el contenido de los flujos, no usar el agente de producción ni sus funciones, no conectar los flujos a entradas y no abrir Ajustes |

**Límite que hay que conocer:** con estas comprobaciones, la entrada en `recursos_sandbox` es una **autorización registrada y comprobable**, no una barrera técnica sobre el panel. Una barrera real exigiría:

- que toda escritura en el panel pasara por un conector de código que comprobara el `acc` y la carpeta de destino, cosa que no existe para el editor de flujos;
- o un hook sobre las herramientas del navegador, que no ve la URL de cada clic (incidente §7.3).

No se elude ningún bloqueo: sin la entrada, `permitir` da BLOQUEADO y no se crea nada.

### 4.2 Creación inicial de la carpeta sin conceder la cuenta

La carpeta no existe, así que no tiene id. Se proponen **dos entradas sucesivas**, nunca la cuenta:

1. **Para crearla:**

   ```diff
   -  "recursos_sandbox": [],
   +  "recursos_sandbox": ["lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11"],
   ```

   Cubre una sola acción: crear la carpeta de flujos con ese nombre. Claude anota el id que muestre el panel (la URL con `folder=`), sin inventarlo.
2. **Después, Henry sustituye la entrada** por la de la carpeta ya identificada:

   ```diff
   -  "recursos_sandbox": ["lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11"],
   +  "recursos_sandbox": ["lucidbot:1207246:carpeta:<id observado>:PRUEBAS-P2P3-2026-11"],
   ```

   Antes de cada acción, Claude ejecuta `permitir mi-futuro prueba_sandbox --recurso <cadena>` y comprueba en `tabs_context` que la URL contiene `acc=1207246` y `folder=<id>`.

**Decisión 0017:** su texto es el de la lista anterior al §4.1, más el §4.1 como límite aceptado.

## 5. Verificación de identidad

- La cuenta 1207246 coincide con el Account ID que se observó en el panel de Mi Futuro el 2026-11-04 y con el `acc` de la URL que dio Henry.
- **User ID 1000550197:** no se ha comparado con el registrado. El User ID que muestra Ajustes es, con toda probabilidad, el del usuario administrador con la sesión abierta, no el de la cuenta [Inferido]. Por eso un valor distinto puede significar otro administrador en la misma cuenta.
  - Henry lo compara en local con un comando que solo imprima `iguales: sí/no`, como en el §1.2 del incidente.
  - No se sobrescribe ninguna credencial.

## 6. Lo que falta para ejecutar

1. **Henry:**
   - aplica el §4 (la entrada en `politica.json` y la decisión 0017);
   - comprueba en Ajustes si el chat web existe, si no está publicado para clientes y cuál es su enlace;
   - indica el contacto de prueba.
2. **Claude:**
   - comprueba con `permitir`;
   - lee los disparadores y las secuencias;
   - crea la carpeta y, tras la entrada por id, **un único flujo sonda** con un solo texto (§8.1).
3. **Prueba de aislamiento,** antes de cualquier caso:
   - se apaga el bot para el contacto de prueba;
   - se envía la sonda;
   - se responde;
   - se comprueba que no se ejecuta ningún flujo de producción y que no hay asignación a asesores.

   Si falla, se detiene la ejecución y se informa.
4. **El primer mensaje del contacto sigue pasando por producción** (§2.1). Henry decide si acepta ese único recorrido de entrada para su contacto. Sin esa aceptación no hay forma documentada de abrir la conversación.
   - **Excepción:** si su contacto ya existe en la cuenta y su ventana de 24 h sigue abierta, se puede apagar el bot para ese contacto antes de escribir. Para localizarlo se busca solo por el dato que dé Henry, sin abrir otras conversaciones.

## 7. Ficha de la prueba acotada con «Enviar flujo» (antes de ejecutarla)

| Punto | Contenido |
|---|---|
| **Contacto exclusivo de prueba** | **Pendiente: lo indica Henry.** Nunca un contacto de clientes. Se localiza buscando solo por ese dato, sin abrir otras conversaciones |
| **Qué exige «Enviar flujo»** | El contacto tiene que existir en la bandeja y el flujo tiene que estar publicado (R2-15; ficha `EMP9L_6Ygs4`). En WhatsApp, fuera de las 24 h desde el último mensaje del cliente solo se pueden enviar plantillas (`PuAodKZy2Vk` [13:59]). Por eso tu contacto tiene que haber escrito en las últimas 24 h |
| **Flujo que se enviará** | «PRUEBA-SONDA-01», en la carpeta de pruebas: un solo texto «[PRUEBA] Sonda 1» y fin (§8.1, 2026-11-05). **Sin campos, sin IA, sin agente, sin funciones, sin etiquetas, sin grupos ni transferencias, sin solicitudes externas** |
| **Usuario asesor** | No hay un usuario asesor separado en la cuenta real. Las acciones del panel quedan a nombre del administrador con la sesión abierta en Chrome. Actuar como asesor (escribir desde la bandeja) **no** forma parte de esta sonda |
| **Estado inicial del contacto** | Antes de tocar nada se registra: bot encendido o apagado, etiquetas, campos de prueba, asignación (asesor o grupo), si está archivado y la hora del último mensaje. Solo de ese contacto |
| **Qué significa apagar el bot para ese contacto** | El interruptor de la conversación (`PuAodKZy2Vk` [11:42]) detiene las respuestas automáticas **solo para ese contacto**. No es el Modo Desarrollo ni afecta a la cuenta. **No está documentado** si «Enviar flujo» y su espera funcionan con el bot apagado: eso es justo lo que comprueba la sonda |
| **Efectos posibles** | (1) Su mensaje aparece en la bandeja compartida y lo ven los asesores reales. (2) Si el bot está encendido al escribir, recorre la entrada de producción: palabra clave, IA y «Inicial» (bienvenida, y en horario posible asignación al grupo 4). (3) La sonda no escribe campos ni etiquetas. (4) Integraciones o efectos externos que no se ven en el panel |
| **Restauración** | Solo lo que cambió la prueba: el interruptor como estaba y archivado si lo estaba, salvo que un asesor lo haya cambiado después (se conserva y se registra). Una asignación inesperada se registra como incidencia; no se borran mensajes. Los flujos de la carpeta se despublican; no se borran sin tu permiso |
| **Condiciones de parada** | Cualquier mensaje de un flujo de producción; cualquier asignación a un asesor o grupo; cualquier efecto en otro contacto; una URL sin `acc=1207246` o fuera de la carpeta; `permitir` en BLOQUEADO; un disparador o una secuencia que se activen. Ante cualquiera, se para, se restaura y se informa |
| **Evidencias** | Capturas solo de la conversación de prueba, con hora; el estado del contacto antes y después; la analítica de la sonda. Se registra en `evaluaciones/2026-11-04-alternativa-sencilla/ejecuciones.json` |
| **Interferencias por revisar el día de la prueba** | Raíz de disparadores: 12 inactivos. Carpetas revisadas el 2026-11-04: «Campañas» vacía; «Flujos Mi Futuro» y «Lucid Sales (V3 Pro)» solo con subcarpetas, sin reglas en su nivel; «Mi Futuro v3» igual. **Quedan sin recorrer:** las subcarpetas y las carpetas «LucidCalls - LucidSales», «Mi Futuro Nuevo», «Mi Futuro v2» y «Sedes», y las carpetas de Secuencias. El buscador del listado no filtra entre carpetas. Se recorren justo antes de la sonda, solo leyendo |

**Decisión que se pide una sola vez:**

- **A.** Tu contacto ya existe en la cuenta. Apago el bot solo para él antes de que escribas. Tu mensaje aparece en la bandeja compartida, sin respuesta del bot.
- **B.** No existe, o prefieres no apagarlo. Tu primer mensaje recorre producción: puede recibir la bienvenida real y, en horario, quedar asignado al grupo 4, donde lo verían los asesores reales.

Sin esa decisión, la sonda no se ejecuta.

## 8. Comprobaciones previas a la ejecución (2026-11-04, solo lectura)

- **Contacto de prueba:** indicado por Henry, que autorizó la opción A. **Existe en la cuenta**: un solo resultado al buscar el número, y el identificador de la bandeja coincide con el número completo. El número y su estado previo están en el registro local fuera de Git (`DESARROLLOS_IA/evidencia-mi-futuro/pruebas-p2p3/`).
- **Estado previo:**
  - bot activo para el contacto;
  - conversación archivada;
  - sin asignar;
  - 1 etiqueta de producción (`DesactivarMenu`);
  - etapa de CRM «Cierre EXITOSO»;
  - último mensaje del 2026-08-10, así que la **ventana de 24 h de WhatsApp está cerrada**.
- **Qué implica la ventana cerrada:** fuera de las 24 h, la bandeja solo permite plantillas (`PuAodKZy2Vk` [13:59]). Para enviar la sonda, Henry tiene que escribir antes desde su WhatsApp.
  - Con la opción A, el bot se apaga **antes** solo para ese contacto. Su mensaje no recorre ningún flujo de producción y abre la ventana.
  - Efecto visible: la conversación aparece en la bandeja compartida, donde la ven los asesores, sin respuesta del bot y sin asignación.
  - No se usan funciones de asignación.
- **La etiqueta `DesactivarMenu`** es de producción. Su uso no está documentado y se conserva tal cual. Si algún flujo de producción la consulta, no afecta, porque la sonda no pasa por ellos.
- **Interferencias, recorrido completo:**
  - Disparadores: las 33 carpetas y subcarpetas están vacías. Solo la raíz tiene reglas, 12 y **todas inactivas**.
  - Secuencias: las 33 carpetas están vacías. Solo la raíz tiene 2 («Mensajes remarketing - LucidSales», «Salir de UpSell - LucidSales»), cuyo estado de activación no se ve en la lista. Solo afectan a contactos suscritos; la sonda no suscribe a nadie.
  - Las carpetas son las mismas en todas las secciones (ids compartidos).
- **Permiso:** `permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11` sigue **BLOQUEADO**. Por eso **no se ha cambiado nada**, ni siquiera el estado del contacto, aunque la opción A esté autorizada en el chat. AGENTS.md, regla 2, exige que lo permita la política.

### 8.1 Orden acordado con Henry (2026-11-05)

Sustituye al orden anterior de §7-§8 donde difieran. El contacto y la opción A ya están autorizados; no se vuelven a pedir.

1. Henry aplica los cambios 1 y 2 de `docs/propuestas/2026-11-04-intervencion-henry.md`; `permitir` debe dar PERMITIDO.
2. Claude crea **solo la carpeta**, anota su id real y entrega a Henry la sustitución de la entrada. **Se detiene** hasta que `permitir` dé PERMITIDO con la entrada por id.
3. Claude construye el flujo mínimo **sin enviarlo**: un solo texto, sin campos, etiquetas ni grupos.
3b. Claude comprueba, solo leyendo, el estado de activación de las 2 secuencias de la raíz y si el contacto tiene secuencias o seguimientos pendientes. **Si no puede comprobarlo, no se pide el mensaje ni se envía nada**; sigue el trabajo local independiente. El intento del 2026-11-05 falló por una URL mal formada (sin `/en/`, §8.2); se repite antes de pedir el mensaje.
4. Claude apaga el bot **solo** para el contacto, recarga la conversación y comprueba que el cambio persistió. Solo entonces pide a Henry el mensaje sintético.
5. Ante cualquier respuesta de producción, asignación o efecto inesperado: se detiene, se registra lo ocurrido y no se borran mensajes.
6. Al terminar se restauran **solo** los estados que cambió la prueba. Si un asesor cambió algo después, se conserva y se registra.
7. P-2/P-3 y sus casos solo si la sonda salió limpia.

**Qué está comprobado y qué no:**
- Comprobado (lectura del panel, 2026-11-04): todos los disparadores están inactivos; las carpetas de secuencias están vacías salvo la raíz.
- Documentado, **no comprobado** en esta cuenta: el bot se pausa **por conversación** desde la bandeja (artículo 9524503, R1-19, `conocimiento/lucidbot/sintesis-plataforma-api-crm.md:37`). No está documentado qué automatismos detiene exactamente ni si «Enviar flujo» funciona con el bot apagado (§1, punto 3).
- Documentado: una conversación archivada **se desarchiva sola** si el contacto escribe (artículo 8896371, `conocimiento/lucidbot/videos/sintesis-videos-2026-10-26.md:50`). El mensaje de Henry cambiará ese estado; la restauración vuelve a archivarla solo si nadie la ha tocado después.
- **No comprobado:** que apagar el bot detenga secuencias ya suscritas, disparadores por evento, solicitudes externas, integraciones (n8n, Google Sheets, MasterShop) ni las automatizaciones de CRM. La prueba solo puede observar lo visible en el panel durante la prueba (mensajes, asignaciones, etiquetas, etapa). **Que no aparezca nada no prueba** que no se ejecutaran integraciones o efectos externos (n8n, Sheets, MasterShop, solicitudes externas); solo se registra lo observado.

**Campos y etiquetas:** son recursos de la cuenta, no de la carpeta. La documentación dice que se pueden ordenar en carpetas (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:152`), pero una carpeta no impide que otro flujo los lea o los cambie. [Documentado e inferido; no comprobado en el panel]. Quedan fuera de la autorización inicial. Lo que necesitaría P-2/P-3, para pedirlo aparte:
- campos `actividad_24h`, `fecha_ultima_actividad`, `fecha_ultimo_aviso`, `tipo_mensaje` (con prefijo `PRUEBA-` en la prueba);
- etiqueta `pendiente-apertura` (y `atencion-humana` si se adopta L3);
- grupo «4. FUERA DE HORARIO» y la acción transferir a humano: **son de producción y avisan a asesores reales**. En la prueba no se usan; harían falta un grupo de prueba sin asesores o dejar esos pasos fuera de los casos;
- acción OpenAI de C y D: consume la clave y el saldo de IA de la cuenta (recurso compartido).

### 8.2 Carpeta creada (2026-11-08)

- **Configuración comprobada antes:** `politica.json` solo cambia en `recursos_sandbox`; `permitir … crear-carpeta:PRUEBAS-P2P3-2026-11` PERMITIDO; la cuenta entera y `escritura_externa` siguen BLOQUEADO; la decisión 0017 está en `docs/decisiones/` sin cambios de texto y con su fila en el índice; `validar_config.py` OK.
- **Sin duplicados:** la raíz de Flujos tenía 9 carpetas más la Papelera, ninguna con ese nombre (en el recorrido del 2026-11-04 tampoco había subcarpetas con él).
- **Acción única:** «Nueva Carpeta» en la raíz de Flujos (`/en/flows?acc=1207246`), nombre `PRUEBAS-P2P3-2026-11`.
- **Id observado:** `20150` (URL `https://panel.lucidbot.co/en/flows?acc=1207246&folder=20150`). La carpeta está vacía. Por los ids compartidos, aparece también en Disparadores (`rules?…&folder=20150`), vacía.
- **No se creó nada más**: ni flujos, ni campos, ni etiquetas; no se tocó el contacto ni se envió nada. Siguiente paso: Henry sustituye la entrada por `lucidbot:1207246:carpeta:20150:PRUEBAS-P2P3-2026-11`.
- Nota: el «File not found» del 2026-11-05 se debía a una URL sin el prefijo `/en/`; no era un fallo del panel.

### 8.3 Sonda de aislamiento ejecutada (2026-11-08)

- **Permisos:** `permitir … carpeta:20150:PRUEBAS-P2P3-2026-11` PERMITIDO; la entrada `crear-carpeta`, la cuenta y el nivel 3, BLOQUEADO.
- **Flujo:** `PRUEBA-SONDA-01` (id 1794150558452) en la carpeta 20150: un solo «Enviar mensaje» con «[PRUEBA] Sonda 1» y «Continuar» sin conectar. Publicado; Estado y «Bandeja de Entrada» activos por defecto. Sin campos, etiquetas, grupos ni acciones.
- **Antes de pedir el mensaje:** las 2 secuencias de la raíz no tienen interruptor de activación en el panel (actúan sobre suscritos); el contacto no tenía secuencias suscritas ni marca de seguimiento; su estado coincidía con §8.
- **Ejecución:** bot apagado solo para la conversación (persistió tras recargar) → Henry escribió (10:16) → «Enviar flujo» → `PRUEBA-SONDA-01` (10:18:09).
- **Observado:**
  - con el bot apagado, el mensaje entrante **no ejecutó ningún flujo** («Flujos/Pasos Ejecutados» del día: solo la sonda);
  - **«Enviar flujo» funciona con el bot apagado** (resuelve el punto 3 de §1); el mensaje figura como «Visto»;
  - el mensaje entrante **desarchivó** la conversación, como dice la documentación;
  - sin asignación, sin cambios de etiqueta ni de etapa, sin suscripciones.
- **Restauración:** archivar y después «Transferir conversación a bot». Comprobado tras recargar: bot activo, archivada, sin asignar, misma etiqueta y etapa; al reactivar el bot no se ejecutó ningún flujo en ~25 s. Ningún asesor intervino.
- **Límite:** solo se observó lo visible en el panel durante la prueba. No descarta integraciones o efectos externos.
- **Observación de producción (no causada por la prueba):** el historial del contacto muestra «FLUJO FUERA DE HORARIO – Enviar mensaje #1» 8 veces entre las 16:43 y las 16:58 del 2026-08-10. Coincide con C-3 de `auditorias/2026-10-31-consolidado-200.md` (aviso repetido).
- **Pendiente de decisión:** `PRUEBA-SONDA-01` queda publicado y aparece el primero en la lista «Enviar flujo» de los asesores. Riesgo bajo, pero un asesor podría enviarlo por error.
- **Para P-2/P-3:** la sonda permite continuar, pero sus casos necesitan campos, etiquetas, grupos e IA, que están fuera de la autorización inicial (§8.1). Hace falta la autorización recurso por recurso.
