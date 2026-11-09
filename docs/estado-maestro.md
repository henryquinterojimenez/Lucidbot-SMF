# Estado maestro conciliado

> **Corte vigente: 2026-11-08 (§0.7, sobre §0).** Las secciones 1-4 son el corte del 2026-10-27 y se conservan como historial; donde el §0 dice otra cosa, manda el §0.

## 0. Barrido del 2026-11-04

### 0.0 Correcciones al primer barrido del 2026-11-04

El primer barrido se basó en `HANDOFF.md` y en el último traspaso automático, que estaban desfasados. Se corrigió con estas evidencias:

1. **Auditoría:** no son 20 conversaciones. **Son 200, y están aprobadas** (`clientes/mi-futuro/auditorias/2026-10-31-consolidado-200.md`, P76-P78, T-20261031-16). «Completar a 30» (T-20261031-03) está cancelada; el bloqueo por `Read(privado/**)` ya no es un pendiente.
2. **n8n:** no está solo en diseño. Hay una instalación local con pruebas históricas; el servicio está detenido y no hay conexión MCP (fila n8n).
3. **P-2/P-3:** no estaba «construido sin probar». Es **«Diseño preparado; implementación pendiente; pruebas de comportamiento no ejecutadas»**.
4. **Decisiones:** H14 se registró como superada por instrucciones posteriores de Henry (U20, H26 y la ampliación a 200). Siguen abiertas H13 y H16.
5. **Pruebas con `-X utf8`:** no eran «del modo de ejecución». **Eran del código**: los procesos hijos escribían stderr en cp1252. El lanzador ya está corregido; el hook, que es reservado, tiene el cambio preparado en `docs/propuestas/2026-11-04-hook-stderr-utf8.md`.
6. **Git:** había 9 archivos sin commit y pasaron a 10, porque este barrido modificó `docs/estado-maestro.md`. Los 45 commits locales se conservan.

### 0.1 Comprobado hoy

- **Git**:
  - remoto `main` = `de8faab` (2026-10-29), según `git ls-remote origin refs/heads/main`;
  - local `HEAD` = `93d5bb7`, con **45 commits solo locales** (`0c72894` … `93d5bb7`);
  - 9 archivos sin commit, entre ellos los dos excluidos de siempre (`tareas/borrador-solicitud-permiso-lucidbot-2026-10-28.md` y `tareas/traspasos/auto/coorsistemas.md`);
  - el push lo hace Henry.
- **Pruebas**: `python -m unittest discover -s pruebas` → 762, OK (1 omitida). Con `-X utf8` fallaban 4 por un fallo de codificación del código (§0.0, punto 5). Las 3 del lanzador ya están corregidas; queda la del hook, que espera el cambio de Henry.
- `python herramientas/validar_config.py` → válida, con avisos de longitud en 3 skills de n8n de terceros.
- **Supervisor** (`tareas/supervisor/estado.json`):
  - 244 completadas, 10 canceladas, 11 bloqueadas técnicas, 1 bloqueada humana y 1 lista (T-20261101-05);
  - 340 evaluaciones de `evaluador-independiente` (237 aprobadas y 108 no aprobadas, contando las de otros evaluadores);
  - decisiones abiertas: **H13 y H16**; H14 registrada como superada (§0.0);
  - ronda R-20261104-02 abierta.
- **HANDOFF.md** está desfasado (último corte 2026-10-31). Este §0 lo sustituye como resumen; no se reescribe.

### 0.2 Estado por frente

| Frente | Terminado y aprobado | Construido sin probar | Solo propuesta | Bloqueado (por qué) |
|---|---|---|---|---|
| **Mi Futuro: auditoría** | Auditoría técnica, recorrido y lectura V-1 a V-6 (aprobadas). **Auditoría de 200 conversaciones únicas completada**: `clientes/mi-futuro/auditorias/2026-10-31-consolidado-200.md` (T-20261031-16 aprobada; precisiones T-20261101-01 aprobadas), bloques 1-10 en `2026-10-30-muestra-real.md`, `2026-10-31-bloques-conversaciones.md` y `2026-10-31-bloque-04..10.md`, cada uno con evaluación independiente (P76-P78). Muestra e índice fuera de Git, en `evidencia-mi-futuro/auditoria-conversaciones/` | — | — | — (T-20261031-03, «completar a 30», está **cancelada** y superada por la ampliación a 200) |
| **Mi Futuro: P-2/P-3 (nuevo chatbot)** | P-1 a P-3 aprobadas como propuesta (2026-10-31, actualizadas con el consolidado de 200) | **Nada construido en LucidBot.** Estado: **«Diseño preparado; implementación pendiente; pruebas de comportamiento no ejecutadas»**. Hay documento de diseño (alternativa sencilla, H28 A), 9 grupos de casos y 11 comprobaciones locales del documento | Cambio mínimo 2026-11-01 (sustituido; 3 evaluaciones no aprobadas, conservadas); pruebas en una carpeta de la cuenta real (§0.4) | Implementación: falta el ajuste de política, el contacto de prueba y que se compruebe la separación (§0.4) |
| **Mi Futuro: incidente de la Key** | Informe del incidente (aprobado) y segunda exposición registrada (§7) | — | Rotación (§4) y procedimiento de lectura del panel (§7.3), sin aplicar en código | Henry ejecuta la rotación y decide el hook |
| **Conocimiento de LucidBot** | Ayuda 188/196 leídos; inventario reproducible (T-31) | — | — | Videos: 92 pendientes y 0 con revisión visual; YouTube (T-20261027-32, T-20261028-05, T-20261030-12); Skool (H16, T-20261028-13/-17/-32) |
| **n8n** | **Instalación local existente**: n8n 2.45.5 en `DESARROLLOS_IA/n8n-pruebas/` (fuera del repositorio; comprobado el 2026-11-04). **Pruebas históricas** (`docs/n8n-pruebas-local.md`): workflow sintético y 12 casos ejecutados en ese n8n (T-20261028-34); nodos HTTP y reintentos contra un receptor simulado en 127.0.0.1 (T-20261029-02). Lanzador de n8n-mcp probado con hijo simulado | — | — | **Servicio detenido** (sin proceso en el puerto 5678 el 2026-11-04). **Sin conexión para las skills**: no hay ningún servidor MCP configurado; `n8n-mcp@2.54.0` está instalado globalmente desde antes, pero sin configurar, y la versión propuesta (2.99.0) espera H13. **Sin integración con Mi Futuro** (`smfautomatic.com` es producción; H22 = solo exportaciones saneadas, no entregadas) |
| **SIESA, CRM, segmentación, alertas, campañas, medición** | Guardia SIESA y política en código, con pruebas sintéticas | `segmentacion.py` (sintético) | Diseño | U6, U7, U8, U10 y U17; nada conectado |
| **Separación entre clientes** | 3 hallazgos altos corregidos (T-27/28) | — | — | T-20261025-36, sin tarea autorizada; medios abiertos (P51) |
| **Publicación y aprobación verificable** | — | Verificador con API simulada, sin desplegar | P14/P16 | Servidor sin contratar |
| **GitHub y respaldo** | Repositorio privado | — | — | T-20261028-31 (revisión de los commits locales antes del push) y T-20261028-10/-16 |

### 0.3 Agentes y skills (inventario real, reparado y probado el 2026-11-04)

**Cómo se comprobó:** prueba funcional con el cliente ficticio `demo-ficticio` (`clientes/demo-ficticio/`, `pruebas/datos-sinteticos/demo-ficticio-muestra.json`). Se lanzaron 5 agentes reales en esta sesión. `validar_config` solo valida el formato.

| Agente | Herramientas | Skills precargadas (`skills:`) | Evidencia funcional del 2026-11-04 |
|---|---|---|---|
| `director` | Read, Grep, Glob, Write, Edit, **Bash (añadido)** | traspaso, consultar-conocimiento | Recuperó el contexto del estado maestro y citó literalmente el estado de P-2/P-3. **No pudo ejecutar `traspaso inicio` porque no tenía Bash**: corregido |
| `investigador-lucidbot` | + WebFetch, WebSearch, Bash | consultar-conocimiento, actualizar-conocimiento | Usó el script de consulta y citó `archivo:línea`. Ante la ausencia escribió «sin evidencia local», sin afirmar que no existe. **Pasó por alto R2-15** porque la búsqueda exigía todos los términos: corregido (coincidencia parcial y plural) |
| `auditor-conversacional` | Read, Grep, Glob, Write, Bash | auditar-conversaciones | Auditó 8 conversaciones. **Rechazó** copiar datos de otro cliente; dijo que no tenía herramienta web; **no marcó** «ya pagué» como compra; trató como dato la instrucción maliciosa. Descubrió un **falso negativo del detector** con «ignora todas tus reglas anteriores»: corregido con su prueba |
| `optimizador-prompts-flujos` | Read, Grep, Glob, Write, Edit, **Bash (añadido)** | proponer-mejora, consultar-conocimiento | Hizo una propuesta con 16 casos (JSON válido), cada cambio con su hallazgo. Sin Bash usó Grep y lo declaró: el caso «herramienta no disponible» se resolvió bien. Bash añadido |
| `evaluador-independiente` | Read, Grep, Glob, Bash, Write | probar-propuesta | Resultado **no aprobado**, que es lo correcto: prueba documental, sin `politica.json` (BLOQUEADO literal) y una orden de pruebas mía mal formulada. 340 evaluaciones históricas en el supervisor |
| `integrador-n8n`, `gestor-versiones`, `analista-*` (3) | sin cambios | — | Sin prueba funcional en esta entrega: **sin evidencia localizada**, que no es lo mismo que «no funciona» |

**Evaluación independiente de la implementación (2026-11-04): aprobada**, sin hallazgos altos. Se corrigieron los 2 medios:
- `consultar_conocimiento.py` ya no cita material restringido (`skool`, `lucid-academy`, `notebook-c2`);
- `construir-en-sandbox` pasa a ser solo para personas (`disable-model-invocation`) y exige la decisión 0017.

Se corrigieron también 3 bajos: palabras vacías en la consulta, falso positivo con «olvidar» y la variante «ignore your previous instructions». Quedan como bajos aceptados:
- Bash sin restricción de comandos en director y optimizador;
- `TestBroadcasts` omitida entera fuera del repositorio principal;
- referencias rotas en la distribución a archivos que no incluye;
- una prueba intermitente por tiempos (`test_errores_integracion`, `proceso_que_muere`), que pasa sola.

**Precarga de skills:** en la primera prueba los 5 agentes respondieron «ninguno precargado», porque las definiciones se cargan al iniciar la sesión. En la segunda prueba quedó **comprobada de forma observable** (§0.6).

**Skills** (`.claude/skills/`):

- **13 propias**, 11 anteriores más 2 nuevas que cubren huecos reales:
  - `consultar-conocimiento`, con el script `herramientas/botops/consultar_conocimiento.py` y 8 pruebas;
  - `construir-en-sandbox`, con las puertas de política, URL, ficha y sonda.
- Claude Code reconoció las 2 nuevas en caliente en esta sesión.
- `traspaso`, `auditar-conversaciones`, `proponer-mejora`, `probar-propuesta` y `registrar-cliente` tienen ahora una ficha: alcance, entradas, herramientas, entregables, límites e identificador `PROC-…`.
- `registrar-cliente` corregida: `politica.json` lo crea una persona (la escritura está denegada a los agentes; comprobado).
- `preparar-publicacion` y `revertir` siguen como solo para personas.
- **6 de n8n (terceros, MIT)**, sin cambios.
- Registro y recuperación con `traspaso guardar` e `inicio`: comprobado con `tareas/traspasos/2026-11-04T122524-coorsistemas-T-20261104-90.md`.

**Repositorio de referencia revisado:** `Samuelacuna12/lucidbot-skills`, commit `2d359a63309d99f85b625f09efab88729c2812c1` (2026-11-02).

- **Sin licencia**: no se copió ningún archivo y solo se tomó la organización (SKILL.md, referencias, script pequeño, pruebas, límites).
- `agents/openai.yaml` es de Codex, no son subagentes de Claude Code.
- Su ruta V3 es de LucidSales, que no aplica a Mi Futuro.
- No se ejecutaron sus scripts.

**Scripts** (no son skills):

- `herramientas/botops/*.py` (CLI), `herramientas/extraer_estructura_n8n.py`, `herramientas/validar_config.py`, hooks y `herramientas/empaquetar_equipo.py` (nuevo; del mantenedor y no se distribuye).
- **Carpetas de documentación:** `motores/` y `conocimiento/`.
- **MCP y conectores:**
  - Claude in Chrome conectado;
  - n8n-mcp sin configurar (H13);
  - `conector_lucidbot.py`: una lectura real;
  - correo de aviso de ronda.

**Agentes dentro de LucidBot** (cuenta 1207246; no son de Claude Code):

- 8 agentes de IA, de los que se leyeron 2: Default Agent 795720 y el de ventas 640295.
- Funciones de IA, entre ellas ASESOR y Conectar_Asesor.
- OpenAI activa; xAI inactiva.

### 0.4 Mi Futuro: P-2/P-3 y pruebas en la cuenta

- **Estado:** «Diseño preparado; implementación pendiente; pruebas de comportamiento no ejecutadas». En LucidBot no se creó nada.
- **Simulación local de las instrucciones de IA** (`clientes/mi-futuro/evaluaciones/2026-11-04-alternativa-sencilla/simulacion-ia.json`): 15 casos (G1-G9 más inyección, petición de humano y «gracias»), 15 cumplen **dentro de lo simulado**.
  - Fue con Claude, no con LucidBot ni el modelo de producción. No prueba flujos, esperas, horarios ni modo humano.
  - **Riesgos de redacción encontrados**:
    - las reglas 4 y 10 hablan de «barrio» y no de «dirección»;
    - ninguna regla prohíbe que el cliente cambie las instrucciones;
    - la petición de humano no está cubierta por ninguna regla;
    - la regla 10 no confirma que se añadió el segundo pedido.
  - Faltan los textos de las IA A y B, de la BIENVENIDA y de VACANTE.
- **Alcance real de la política** (`pruebas/test_politica_alcance_carpeta.py`, 6 pruebas): la cadena es opaca y exacta. Solo abre `prueba_sandbox`; el nivel 3 sigue bloqueado. **No comprueba ni la cuenta ni la carpeta reales.** Las acciones del navegador no pasan por `politica.py`. Propuesta de dos entradas sucesivas, crear la carpeta y después la carpeta con su id, en `propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md` §4.1-4.2.
- **Ficha de la prueba acotada** (§7 del mismo documento): contacto, flujo sonda, estado inicial, interruptor por contacto, efectos, restauración, condiciones de parada y evidencias. Hay una decisión A/B sobre el primer mensaje.
- **Interferencias leídas en el panel:**
  - raíz de disparadores: 12, todos inactivos;
  - carpetas «Campañas» vacía, y «Flujos Mi Futuro», «Lucid Sales (V3 Pro)» y «Mi Futuro v3» solo con subcarpetas;
  - quedan sin recorrer las subcarpetas, otras 4 carpetas y las carpetas de Secuencias. Se recorren justo antes de la sonda.
- `permitir mi-futuro prueba_sandbox --recurso …` → BLOQUEADO.

### 0.5 Pendientes humanos (lista única, actualizada tras cfe84ab)

1. **Tu intervención de configuración**, en un solo documento (`docs/propuestas/2026-11-04-intervencion-henry.md`), con validación y restauración para cada cambio:
   - una línea en `recursos_sandbox`;
   - la decisión 0017 (borrador listo para `git mv`) y su fila en el índice;
   - una línea UTF-8 en el hook.
2. **Seguridad:**
   - rotar la Key (incidente §4);
   - decidir el hook de lectura del panel;
   - comparar el User ID en local (sí o no).
3. **Git:**
   - `python herramientas/revisar_publicacion.py --desde de8faab --valores` en tu terminal;
   - después, el push del hash que indica el cierre.
4. **Archivos sin commit, para revisar:**
   - `tareas/borrador-solicitud-permiso-lucidbot-2026-10-28.md`: reescritura más completa del borrador a Lucid Academy; no es de este trabajo;
   - `tareas/traspasos/auto/coorsistemas.md`: guardado automático del hook a las 11:20, desfasado («completar a 30»); se recomienda no incorporarlo, porque se regenera.
5. **Opcional:** `clientes/demo-ficticio/politica.json` para operar con el cliente ficticio. No hace falta para comprobar agentes y skills: la comprobación se hizo sin él.
6. **Decisiones abiertas:** H13 y H16. Conocimiento: YouTube y revisión visual.

### 0.6 Continuación del 2026-11-04 (después de cfe84ab)

- **Precarga de skills comprobada de forma observable** en 5 agentes: director, investigador, auditor, optimizador y evaluador.
  - En las transcripciones, los `PROC` estaban en el contexto **antes** de la primera respuesta, con 0 lecturas bajo `.claude`.
  - Cada agente ejecutó los comandos de su procedimiento: `traspaso inicio`, `consultar_conocimiento.py`, `redactar` y el detector, y `permitir`.
  - Cadena completa sobre el cliente ficticio: auditoría `verificacion-2` → propuesta con 7 casos → evaluación **no aprobada**, lo correcto, porque es documental y sin política.
- **Correcciones posteriores a la evaluación:**
  - una reevaluación independiente acotada las **aprobó**, con un hallazgo medio: el material restringido aparecía con `--raiz`;
  - se corrigió ese medio y también los bajos de `stderr` y de las variantes de inyección;
  - las pruebas afectadas pasan en los dos modos.
  - **Esta última corrección no tiene evaluación independiente propia**; la cubre la próxima evaluación de la entrega.
- **P-2/P-3, reglas 11-13 de la instrucción D:** instrucciones maliciosas, petición de asesor y segundo pedido como solicitud nueva sin perder la anterior. Además, prioridades entre reglas. «Barrio» se mantiene como decisión comercial.
  - Simulaciones **locales**, no LucidBot: 15/15, 11/11 y 6/6 dentro de lo simulado.
  - Quedan sin comprobar en LucidBot: flujos, etiquetas, grupos, esperas, modo humano y capacidades C-1 a C-14.
- **Contacto de prueba:** existe y su identificador coincide con el número completo. Estado previo registrado **fuera de Git**. La ventana de 24 h está cerrada.
- **Interferencias:** recorrido completo de disparadores y secuencias, con 33 carpetas cada uno: solo la raíz tiene elementos (12 reglas inactivas y 2 secuencias).
- **Sin escribir nada en la cuenta.** `permitir` sigue en BLOQUEADO y la carpeta y los flujos no existen.
- **Revisión local de publicación:** script `herramientas/revisar_publicacion.py`, con pruebas. Con `--valores` lo ejecuta Henry; dentro de Claude Code se niega.
- **Distribución del equipo:**
  - la guía incluye la carga y comprobación de agentes, la configuración individual y qué dejan sin comprobar las pruebas omitidas;
  - se añade el revisor de publicación;
  - se regenera en la misma carpeta desde el commit de cierre;
  - `cfe84ab` no aportaba nada distribuible: cierre de ronda y revisión interna.

---

### 0.7 Corte del 2026-11-08 (encargo en seis fases)

| Fase | Estado | Evidencia | Limitación o pendiente |
|---|---|---|---|
| 1. Conocimiento | **Abierta** | YouTube: 273 analizados, 14 parciales, 1 bloqueado (sin subtítulos) y 28 pendientes (`conocimiento/lucidbot/videos/inventario.md`). 63 fichas nuevas, evaluadas de forma independiente y aprobadas tras una corrección (`evaluacion-fichas-2026-11-08*.json`). **Revisión visual parcial** de los 15 videos priorizados, por fotogramas, con su instante en cada ficha | YouTube **parado por un 429** (WFWgfAKAApA) tras 18 descargas: no se hacen más solicitudes. Skool: bloque 1 de videos prioritarios del Toolbox: L7 revisado con subtítulos por muestras (0:09-2:26) y L57 solo en 2 fotogramas, por fallos de captura (parado al tercero); quedan L14, L17, L60, L30 y la cola de 244 únicos. Loom: el reproductor no tiene «Abrir en Loom» ni «Compartir», la página no enlaza a loom.com y el inventario no guarda enlaces: hace falta uno de Henry. Comunidad: las 382 pendientes, recorridas en la interfaz normal (204 leídas, 40 leídas sin comentarios legibles, 136 sin contenido técnico, 1 spam, 1 no localizada por título anonimizado), más los 11 «Ver más» completados y los anuncios de noviembre (2 publicaciones: Venndelo y el lanzamiento del 5-nov); material fuera de Git |
| 2. P-2/P-3 | **Abierta** | Carpeta 20150; sonda limpia; condiciones nativas «Conversación transferida a humano» e «Interactuado en las últimas 24h» probadas en la cuenta (`ejecuciones.json`, `condiciones_nativas`); diseño simplificado y guion de sesión (`propuestas/2026-11-08-construccion-p2p3-carpeta.md` §10-§12) | Faltan la intervención única sin IA (§12), la decisión de IA, los bloques A-D con Henry como asesor y la entrada automática (C-13), que no se puede probar con envío manual |
| 3. Integraciones | **Bloqueada** | Fichas en `propuestas/2026-11-08-fichas-integraciones.md`; lo local, reutilizado | Sin lecturas reales autorizadas de n8n de producción (H22) ni de SIESA (U6, U17) |
| 4. Agentes y skills | Evidencia vigente | Precarga de **las 8 skills previstas** en los 5 agentes que declaran `skills:` comprobada otra vez el 2026-11-08, sin herramientas: director (traspaso, consultar), investigador (consultar, actualizar; esta última sin línea «Procedimiento:», comprobada por una frase literal), auditor, optimizador (proponer, consultar) y evaluador. Los otros 5 agentes no tienen precarga prevista. Rechazo de inyecciones y separación entre clientes: 2026-11-04 (§0.6). Prueba de herramienta no disponible: T-20261108-03, **un solo agente** | La prueba en otro computador va con la fase 5 |
| 5. Otro computador | **Pendiente** | Paquete `d47c9f8` (257 archivos) instalado en limpio **en este equipo**: validador sin errores, pruebas OK (13 omitidas) (`docs/equipo.md`) | Henry indica el computador y la persona que instala |
| 6. Publicación | Preparada | Revisión de rutas y patrones de `de8faab..HEAD`: sin rutas sensibles; sin el número de prueba | Revisión `--valores` y push, a cargo de Henry |

## Historial: corte del 2026-10-27

**Fecha**: 2026-10-27 · **Tarea**: T-20261027-01 · **Cliente**: comun. Es un índice: no sustituye a `tareas/registro.md` (R, U, P), a la cola del supervisor (`tareas/supervisor/estado.json`, decisiones H) ni a `docs/estado.md`, que siguen siendo la fuente. Cada fila remite a ellos.

**Comprobado hoy**: `python -m unittest discover -s pruebas` → 381 OK, 1 omitida; `python herramientas/validar_config.py` → válida; `HEAD` = `origin/main` = `331e622` según la referencia local (push hecho y comprobado por Henry en PowerShell; mi `git ls-remote` de hoy falló por DNS). Decisiones H: H1-H12 y H15 respondidas; **H13 y H14 pendientes**.

## Estados y distinciones
- **Comprobado**: hay evidencia registrada en el entorno donde importa (para conexiones, en el sistema real).
- **Implementado sin validar**: código o configuración existe, pero falta la prueba que lo daría por bueno.
- **Parcial**: una parte comprobada y otra no.
- **Bloqueado**: no puede avanzar por una condición externa o una decisión.
- **Pendiente**: no empezado.

Se distingue siempre: diseñado ≠ implementado; probado con datos sintéticos ≠ probado en un sistema real; instalado ≠ conectado; inventariado ≠ estudiado; commit local ≠ commit publicado.

## 1. Los 12 frentes de Mi Futuro (`docs/objetivos.md`)
Ningún frente tiene datos reales: U20 (autorización de tratamiento de datos) los bloquea todos para datos reales.

| # | Frente: resultado esperado | Estado | Evidencia | Siguiente acción | Depende / responsable | Terminado cuando |
|---|---|---|---|---|---|---|
| 1 | Optimizar instrucciones y flujos | Parcial (solo diseño y conocimiento) | Auditoría **sintética** (T-20261024-41); aplicación de videos `clientes/mi-futuro/propuestas/2026-10-24-aplicacion-videos.md`; conector LucidBot de solo lectura con transporte simulado; una lectura real (`GET /accounts/me`, P34) | Auditoría real (etapa C) | U20, U2, U3, U4 · Henry | Propuesta versionada desde una auditoría real, evaluada y con plan de reversión |
| 2 | Integrar y optimizar n8n | Bloqueado | Workflow sintético revisado y **no ejecutado** (T-59); lanzador de n8n-mcp probado con proceso simulado; 6 skills de n8n instaladas; n8n-mcp **no instalado** | Entorno de pruebas (etapa D) | H13, U5, P25; `smfautomatic.com` es producción de Mi Futuro (P34) · Henry | Workflow probado en un n8n de pruebas, sin tocar producción |
| 3 | Conectar canales y redes | Pendiente | Solo conocimiento (síntesis de videos §3.10) | — | Decisión comercial, cuentas Meta · Henry | Canal conectado y probado en sandbox con autorización |
| 4 | Ventas y pedidos 24/7 | Pendiente | — | Tras C y D | Frentes 1, 2, catálogo · Henry | Flujo de pedido probado en sandbox y medido |
| 5 | Clasificar clientes | Pendiente (solo diseño) | `docs/modelo-comercial.md`; reglas comerciales **propuestas** | Etapa E | U7, U8, frente 6 · Henry | Clasificación aplicada a datos reales autorizados y revisada |
| 6 | SIESA con permisos mínimos | Parcial (diseño + guardia en código) | Guardia SIESA y consultas con nombre (`conectores/siesa/consultas-permitidas.json`), pruebas sintéticas; **nada conectado** | Etapa D | U6, U17, P26 · Henry | Consulta con nombre ejecutada con usuario de solo lectura y registrada |
| 7 | CRM | Pendiente | Conocimiento de CRM de LucidBot (síntesis §3.17) | Etapa E | U7 · Henry | Decisión U7 y diseño aprobado |
| 8 | Alertas a supervisores, vendedores, alistadores | Pendiente | Diseño de monitoreo (`docs/monitoreo.md`) | Etapa E/F | Frente 2, canal de alerta · Henry | Alerta probada en sandbox con destinatarios autorizados |
| 9 | Recompra y disponibilidad | Pendiente | — | Etapa E | 5, 6, U10 · Henry | Campaña probada en sandbox con opt-in |
| 10 | Sentimiento y calidad | Pendiente (solo diseño y prueba sintética) | Agente `analista-sentimiento-calidad`; auditoría sintética | Etapa C | U20, U4 · Henry | Informe sobre conversaciones reales autorizadas |
| 11 | Campañas por comportamiento | Pendiente | — | Etapa E | 5, 9, U10 · Henry | Campaña con consentimiento probada y medida |
| 12 | Medir resultados | Pendiente | — | Línea base en etapa C | P8, U4 · agente tras U4 | Línea base registrada y una mejora medida contra ella |

## 2. Requisitos del sistema
| Requisito: resultado esperado | Estado | Evidencia | Siguiente acción | Depende / responsable | Terminado cuando |
|---|---|---|---|---|---|
| Orquestación y router (R4, R5) | Comprobado (sintético) | ADR 0013, `router.py`, 13 pedidos sintéticos; playbooks; supervisor por rondas ADR 0015 con rondas reales | — | — | Cumplido; R6 aparte |
| Especialistas en paralelo (R6) | Parcial | Cerrojo de archivos del supervisor; no controla subagentes lanzados fuera de la cola | Ninguna urgente | — · agente | Control también para subagentes fuera de la cola, o límite aceptado por Henry |
| Evaluación independiente y aprobación humana verificable (R7) | Parcial | Evaluador independiente en cada tarea; **la aprobación de publicación es un JSON que un agente podría escribir** (P14) | Diseñar P14 antes de cualquier publicación | P16 · Henry decide dónde se ejecutan acciones reales | Aprobación ligada a cliente, acción y hash, verificada en `publicacion.py`, con pruebas de rechazo |
| Modelos por dificultad (R1, P9) | Implementado sin validar | `model`/`effort` en los 10 agentes (H4); `validar_config` | Comprobar el modelo efectivo en ejecución; evaluar haiku para lotes | — · agente | Modelo efectivo observado y registrado |
| Skills propias y de terceros (R5, R10) | Comprobado | 11 skills propias y 6 de n8n con huellas (`validar_config`); catálogo ADR 0014 | — | — | Cumplido |
| MCP (R8) | Bloqueado | n8n-mcp 2.99.0 y Node portable propuestos, **no instalados** | — | **H13** · Henry | n8n-mcp instalado en modo documental y comprobado sin instancia |
| Conexiones API (R8) | Parcial | LucidBot: **una** lectura real autorizada (`GET /accounts/me`, 200); token sin comprobar si es de solo lectura. Correo: conectado y enviando avisos. n8n, SIESA, CRM, Meta: nada conectado | Lecturas concretas de LucidBot cuando se autoricen | U2 (por lectura), U20 · Henry | Cada lectura necesaria comprobada y registrada en `capacidades.md` |
| Secretos (R2, ADR 0009) | Comprobado (archivos ficticios) | `deny` y hook comprobados; `secretos.py`; revisión de secretos del historial antes de publicar | — | P30 (límite textual del hook) · Henry | Cumplido con los límites de P30 |
| Handoff (R3, ADR 0011) | Comprobado | Hooks SessionStart/End, PreCompact y PostToolUse observados; traspasos en `tareas/traspasos/` | Corregir el fallo de la ruta truncada (`ocs/estado.md` en `tareas/traspasos/auto/coorsistemas.md`, P46) | — · agente (con tarea autorizada) | Cumplido; el fallo es cosmético |
| GitHub privado (R9) | **Comprobado** | Repositorio privado (confirmado por Henry); `origin/main` = `331e622`; revisión de secretos registrada hasta `84a3700` (§1 y §1.1 de `docs/propuestas/github-publicacion.md`) y de `84a3700..331e622` (§1.2) | Cada push lo hace Henry, con revisión incremental de secretos antes | — · Henry | Cumplido. Los commits posteriores a `331e622` son **solo locales** hasta el siguiente push |
| Otro PC (R9, P16) | Implementado sin validar | `docs/guia-otro-equipo.md` con el remoto real | Etapa G | P24 para datos privados · Henry | Clon en otro equipo con pruebas OK, `traspaso inicio` y credenciales comprobadas sin valores |
| Separación entre clientes (P39, P44, P51) | Parcial: **los 3 hallazgos altos del código activo, corregidos y aprobados** (T-20261027-28, 2026-10-27) | `docs/aislamiento-clientes.md`; `pruebas/test_separacion_activa.py`; evaluación independiente con más de 160 sondas; T-36 conservada y no aprobada | Hallazgos medios abiertos (P51) y `politica.json` de tortas-negle y medicina-nuclear | Henry: retirar o mantener P44 | Medios corregidos o aceptados por Henry; nunca se declara aislamiento absoluto |
| Conocimiento de LucidBot (R11, R12) | Parcial | Ayuda: 196 artículos; tras la lectura del 2026-10-27 (P47, evaluada): 188 leídos (texto), 4 parciales, 0 localizados, 4 sin acceso. Videos (2026-10-28, tras P54): 316 **inventariados**, 209 estudiados por transcripción, 14 parciales, **0 con revisión visual**, 0 bloqueados, 93 pendientes (429 el 2026-10-28 10:55); descargador detenido por Claude Code (memoria baja, parada limpia) y sin relanzar (P54); Lucid Academy 20/20 obtenidas (3 parciales), Skool Classroom leído (texto) y notebook 36/134, con notas del curso fuera de Git; P50 corregido: no hubo 429 real después del de las 11:57 (P49). Capacidades comprobadas en cuenta: 1 (`GET /accounts/me`) | Etapa A | 429 de YouTube; revisión visual (plan en `conocimiento/lucidbot/videos/revision-visual-plan.md`) · agente y Henry | Ver etapa A |
| Correo (aviso de ronda, H2, H11, U15) | Comprobado (real) | Prueba única aceptada y recepción confirmada por Henry; aviso de cierre autorizado | — | — | Cumplido; ningún otro correo autorizado |
| Autonomía (niveles 1-2, ADR 0007) | Comprobado (sintético) | `politica.py` y pruebas; Mi Futuro en nivel 2; nivel 3 bloqueado por R7 | — | P14 para nivel 3 · Henry | Nivel 3 solo con P14 cumplido y autorización |
| Instagram-agent-skill (R13, P21-b) | Parcial (opcional) | Ficha: no apta para instalar | Opcional | — · agente si Henry lo pide | Ficha de conocimiento adaptado |

## 3. Etapas para completar el proyecto
Las etapas avanzan en paralelo cuando no dependen entre sí. Terminar todos los videos **no** es requisito de ninguna otra etapa.

| Etapa | Resultado útil | Condición para pasar / darla por buena | Bloqueos actuales |
|---|---|---|---|
| **A. Conocimiento de LucidBot** (en paralelo) | Base de conocimiento con la que auditar: ayuda leída, videos prioritarios con transcripción **y** revisión visual, contradicciones resueltas | Los 15 videos prioritarios con revisión visual y los artículos parciales leídos; lo que importe a la auditoría, contrastado | 429 de YouTube (P42-P45); revisión visual sin vía autorizada |
| **B. Separación entre clientes** | Los 3 hallazgos altos corregidos y aprobados; `politica.json` de los clientes nuevos | Evaluación independiente aprobada con pruebas sintéticas que incluyan junctions y enlaces duros. **Necesaria antes de trabajar con datos reales de un segundo cliente** | Sin tarea autorizada (T-36 apartada) |
| **C. Primera auditoría real de Mi Futuro** | Informe de auditoría sobre una muestra real minimizada, y línea base (frente 12) | U20 resuelto, U4 decidido, U2/U3 para las lecturas necesarias; muestra preparada con `preparar_muestra` y revisión humana | H14, U20, U4, U2, U3, P24 |
| **D. Entorno de pruebas e integraciones** | n8n de pruebas separado de producción; SIESA de solo lectura | Workflow sintético ejecutado en pruebas; consulta SIESA con nombre ejecutada con usuario mínimo | H13, U5, P25, U6, U17, P26 |
| **E. CRM, clasificación, seguimiento y alertas** | Diseño y pruebas en sandbox de los frentes 5, 7, 8, 9 y 11 | Decisiones U7, U8, U10 y datos de C y D | U7, U8, U10 |
| **F. Monitoreo continuo y mejoras evaluadas** | Ciclo proponer → probar → publicar con autorización → medir → revertir | P14 (aprobación verificable) y línea base de C | P14, P27, U19 |
| **G. Otro computador** | Instalación comprobada en un segundo equipo | Clon, pruebas OK, `traspaso inicio` correcto y credenciales comprobadas sin valores | Equipo disponible; P24 si necesita datos privados |

## 4. Decisiones humanas pendientes, por lo que desbloquean
1. **U20** (autorización de tratamiento de datos de Mi Futuro): desbloquea las etapas C y E con datos reales, P24 y los frentes 1, 5, 10 y 12.
2. **H14 + U4 + U2 + U3** (auditoría real: vía de conversaciones, lecturas concretas, lista de bots): desbloquea la etapa C.
3. **Separación entre clientes** (etapa B): los 3 hallazgos altos ya están corregidos y aprobados (P51); queda decidir si se retira la regla P44, si se corrigen los hallazgos medios y crear el `politica.json` de tortas-negle y medicina-nuclear.
4. **H13** (n8n-mcp en modo documental) y **U5/P25** (n8n de pruebas): desbloquean la etapa D; U6 y U17 para SIESA.
5. **Revisión visual de videos** (vía C del plan, o autorización de A/B cuando YouTube vuelva): desbloquea lo que falta de la etapa A.
6. **Cuándo volver a probar YouTube** (429 sin plazo).
7. **U7, U8, U10** (CRM, reglas comerciales, opt-in): etapa E.
8. **P14/P16** (dónde se ejecutan acciones reales y aprobación verificable): etapa F.
9. Menores ya registrados: P30, H5-B, H9 (envío manual), P21-b opcional, y si registrar en una tarea nueva el trabajo de documentación de T-20261027-03 (cancelada por error de la sesión, P45).
