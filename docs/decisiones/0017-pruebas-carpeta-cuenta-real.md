# 0017 · Pruebas de P-2/P-3 en una carpeta de la cuenta real de Mi Futuro

**Fecha**: 2026-11-04 · **Estado**: aceptada (Henry) · **Cliente**: mi-futuro · **Completa**: ADR 0007 y `docs/politica-autonomia.md`; no sube el nivel ni la etapa.

## Contexto
No existe una cuenta separada de pruebas de LucidBot, y Henry no autoriza contratarla. Henry autorizó crear una carpeta nueva de flujos en la cuenta SupermercadoMiFuturo (Account ID 1207246) y construir en ella los flujos nuevos de P-2/P-3, sin modificar los que atienden a clientes. `politica.py` solo permite `prueba_sandbox` sobre un recurso declarado en `recursos_sandbox`. La etapa máxima sigue siendo 2.

## Decisión
1. Se declara como recurso de prueba **solo la carpeta**, nunca la cuenta 1207246 entera, en dos pasos:
   - para crearla: `lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11`. **Autoriza exclusivamente crear la carpeta**; nada se construye dentro con esta entrada;
   - una vez creada, Henry sustituye la entrada por `lucidbot:1207246:carpeta:<id observado>:PRUEBAS-P2P3-2026-11`, con el id que muestre el panel. Solo entonces se construye el flujo mínimo.
2. **Cubre**:
   - con la entrada por id: crear flujos de prueba dentro de esa carpeta, con prefijo `PRUEBA-`. El primero es la sonda mínima: un solo texto, sin campos ni etiquetas;
   - publicar esos flujos **sin conectarlos** a palabras clave, disparadores, secuencias, respaldo ni canales;
   - enviarlos desde la bandeja **solo al contacto de prueba** que indique Henry;
   - apagar y restaurar el bot **solo para ese contacto**, según la ficha (§7 de `clientes/mi-futuro/propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md`);
   - leer, sin cambios, disparadores y secuencias.
3. **No cubre**:
   - modificar flujos existentes, el respaldo, palabras clave, disparadores, secuencias, canales ni ajustes;
   - activar Modo Desarrollo;
   - mensajes a cualquier otro contacto;
   - usar el agente de producción o sus funciones;
   - abrir Ajustes, perfil o Whitelabel;
   - **crear o usar campos personalizados, etiquetas o grupos.** Son recursos de la cuenta: la carpeta solo los ordena y cualquier flujo puede leerlos o cambiarlos (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:152`; ids de carpeta compartidos entre secciones, ficha §8). Los que necesite P-2/P-3 se piden aparte, recurso por recurso;
   - activar nada para clientes.
4. **Límite aceptado:** la entrada es una autorización registrada y comprobable con `cli.py permitir`, **no una barrera técnica**. Las acciones del navegador no pasan por `politica.py` (`pruebas/test_politica_alcance_carpeta.py`). El destino se verifica por procedimiento antes de cada modificación (skill `construir-en-sandbox`, que solo invoca una persona).

## Reversión
Se quita la entrada de `recursos_sandbox`, conservando las demás. Los flujos de la carpeta se despublican; no se borran sin una decisión de Henry. Se restaura el estado del contacto de prueba.

## Ampliación (2026-11-19, Henry)
Se autoriza crear en la cuenta 1207246 una segunda carpeta de flujos, `PRUEBAS-BVA-2026-11`, para construir en ella el bot nuevo de ventas y atención (BVA), con las mismas condiciones de esta decisión: primero la entrada `lucidbot:1207246:crear-carpeta:PRUEBAS-BVA-2026-11`, que solo autoriza crear la carpeta; una vez creada, se sustituye por `lucidbot:1207246:carpeta:<id observado>:PRUEBAS-BVA-2026-11`. Los flujos llevan el prefijo `PRUEBA-BVA-`, no se conectan a entradas, palabras clave, disparadores, secuencias ni canales, y solo se envían al contacto de prueba. Campos, etiquetas, equipos y uso de IA se piden aparte, recurso por recurso. No sube el nivel ni la etapa.

Registro: texto escrito por Claude Code a petición de Henry en la sesión del 2026-11-19 («regístrala tú»); la entrada `crear-carpeta` de `clientes/mi-futuro/politica.json` la aplicó Henry el mismo día.

## Ampliación (2026-11-20, Henry): recursos del BVA
Creada la carpeta `PRUEBAS-BVA-2026-11` (id observado 855269), su entrada pasa a `lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11`. Se autorizan, solo para construir y probar el bot nuevo de ventas y atención (BVA) en esa carpeta, los recursos de la cuenta con prefijo `PRUEBA-BVA-` listados en `clientes/mi-futuro/propuestas/2026-11-17-bot-ventas-atencion/plan-pruebas-sandbox.md` §2, fases S1 y S2, declarados uno a uno en `recursos_sandbox`: campos personalizados, campos del bot, etiquetas y el equipo `PRUEBA-BVA-ASESORES`, sin miembros ni notificaciones, que crea Henry. Son recursos compartidos de la cuenta aunque lleven prefijo. Se autoriza la acción de IA con «GPT-5.4 mini» en los flujos de la carpeta, sin la herramienta `connect_user_to_human` ni el agente de producción, con un máximo de 250 llamadas; el gasto es estimado (unos 1,2 USD; 2,5 USD en el caso desfavorable, `propuesta.md` §9 fila 7) porque LucidBot no limita los tokens de entrada, y la política solo registra esta autorización. Los interruptores `bot_lo_de_siempre_activo` y `bot_permiso_ofertas_activo` quedan en «no» salvo en los bloques de prueba que Henry autorice. Siguen excluidos: los recursos de producción, cualquier conexión a entradas, palabras clave, disparadores, secuencias o canales, los mensajes a contactos distintos del de prueba, Ajustes, y todo lo que exige nivel 3. Reversión: se quitan estas entradas; los recursos se dejan de usar y no se borran sin una decisión de Henry.

Registro: texto escrito por Claude Code a petición de Henry en la sesión del 2026-11-20 («regístrala tú»). Henry aplicó el mismo día en `clientes/mi-futuro/politica.json` las 84 entradas de la opción A de `clientes/mi-futuro/propuestas/2026-11-17-bot-ventas-atencion/intervencion-henry-2026-11-20.md` (comprobadas una a una con `politica.permitir`: todas PERMITIDO; la cuenta entera, `envio_mensaje`, `escritura_externa` y `publicacion` siguen BLOQUEADO). El equipo `PRUEBA-BVA-ASESORES` está pendiente de que Henry lo cree en Ajustes.

## Ampliación (2026-11-21, Henry): Centro de IA para el BVA v2.0
Se autoriza, solo para construir y probar el bot nuevo de ventas y atención (BVA v2.0) con la carpeta `PRUEBAS-BVA-2026-11` (id 855269), crear en el Centro de IA de la cuenta 1207246 los recursos de prueba listados en `clientes/mi-futuro/propuestas/2026-11-20-bot-ventas-atencion-v2/plan-pruebas-sandbox.md` §3 y declarados uno a uno en `recursos_sandbox`: cuatro agentes `PRUEBA-BVA-AG-*`, cinco funciones de IA `PRUEBA_BVA_*`, un archivo de base de conocimiento `PRUEBA-BVA-BASE-CONOCIMIENTO` con datos sintéticos, y los campos y la etiqueta nuevos con prefijo `PRUEBA-BVA-`. Son recursos compartidos de la cuenta aunque lleven prefijo. Condiciones: ningún agente de prueba se marca como predeterminado; no se modifica, renombra ni elimina ningún agente, función o archivo existente; la respuesta automática con IA de la cuenta no se toca; los agentes usan «GPT-5.4 mini», sin la herramienta `connect_user_to_human` ni búsqueda web, dentro del máximo de 250 llamadas ya autorizado; el archivo no lleva teléfonos, correos ni datos reales; las funciones solo desencadenan flujos de la carpeta 855269. Siguen excluidos los recursos de producción, cualquier conexión a entradas, palabras clave, disparadores, secuencias o canales, los mensajes a contactos distintos del de prueba y todo lo que exige nivel 3. Reversión: se quitan estas entradas; los recursos se dejan de usar y no se borran sin una decisión de Henry.

Registro: texto escrito por Claude Code a petición de Henry en la sesión del 2026-11-21 («regístrala tú»). Henry aplicó ese día en `clientes/mi-futuro/politica.json` las 22 entradas nuevas (106 en total, comprobadas una a una con `politica.permitir`: todas PERMITIDO; la cuenta entera, el agente predeterminado, `envio_mensaje`, `escritura_externa`, `publicacion` y `campana` siguen BLOQUEADO).

Cambios que Henry indicó en la misma sesión y que prevalecen sobre el texto de arriba y sobre la ampliación del 2026-11-20:
- **Modelo**: todo pasa a «GPT-6 Luna» (agentes y acciones de IA de prueba), en lugar de «GPT-5.4 mini». La cuenta solo usa OpenAI. Se mantiene el máximo de 250 llamadas; la estimación de gasto hecha para GPT-5.4 mini deja de valer y el coste con GPT-6 Luna **no está estimado ni verificado**.
- **Sedes que atiende el chat** (decisión 26 de la propuesta v2.0): por ahora solo Mercado.
- **Medidas de la incidencia del 2026-11-15** (`clientes/mi-futuro/informes/2026-11-15-incidencia-conversacion-ajena.md`): aprobadas por Henry; son condición de cualquier sesión en la bandeja.

**Nota (2026-11-21, nombres con guion bajo).** Al crear los primeros recursos se observó que el panel de LucidBot guarda los nombres de campos personalizados y etiquetas cambiando cada «-» por «_» (por ejemplo `PRUEBA-BVA-actividad_24h` quedó `PRUEBA_BVA_actividad_24h`). Henry sustituyó ese día en `politica.json` las 92 entradas de tipo campo, campo del bot y etiqueta por su nombre con guion bajo (`clientes/mi-futuro/propuestas/2026-11-20-bot-ventas-atencion-v2/intervencion-henry-2026-11-21-guiones.md`); son los mismos recursos ya autorizados en las ampliaciones del 2026-11-20 y 2026-11-21, con el nombre que admite la plataforma. Agentes y archivo del Centro de IA conservan `PRUEBA-BVA-` mientras no se observe lo contrario. Nota escrita por Claude Code.

**Nota (2026-11-21, Henry): mensajes de prueba desde WhatsApp Web.** Henry autorizó en la sesión del 2026-11-21 que Claude Code use su sesión abierta de WhatsApp Web (web.whatsapp.com, con la extensión de Chrome) para escribir, como cliente de prueba, los mensajes sintéticos de los casos y escenarios del BVA. Alcance que aplica Claude: solo la conversación con el número de WhatsApp de Supermercado Mi Futuro, abierta por búsqueda y comprobada antes de cada envío; solo textos sintéticos del plan de pruebas (`clientes/mi-futuro/propuestas/2026-11-20-bot-ventas-atencion-v2/plan-pruebas-sandbox.md`), sin datos reales; no se abre, lee ni captura ninguna otra conversación de Henry; si se abre otra por error, se para y se avisa (misma regla que §7.3 punto 8 del informe del incidente). No es el envío de mensajes del bot a clientes (sigue bloqueado en nivel 2). Nota escrita por Claude Code.
