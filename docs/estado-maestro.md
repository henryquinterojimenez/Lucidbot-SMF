# Estado maestro conciliado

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
| Conocimiento de LucidBot (R11, R12) | Parcial | Ayuda: 196 artículos; tras la lectura del 2026-10-27 (P47, evaluada): 188 leídos (texto), 4 parciales, 0 localizados, 4 sin acceso. Videos (2026-10-28, tras P54): 316 **inventariados**, 208 estudiados por transcripción, 14 parciales, **0 con revisión visual**, 0 bloqueados, 94 pendientes (429 el 2026-10-28 10:55); descargador detenido por Claude Code (memoria baja, parada limpia) y sin relanzar (P54); Lucid Academy 20/20 obtenidas (3 parciales), Skool Classroom leído (texto) y notebook 36/134, con notas del curso fuera de Git; P50 corregido: no hubo 429 real después del de las 11:57 (P49). Capacidades comprobadas en cuenta: 1 (`GET /accounts/me`) | Etapa A | 429 de YouTube; revisión visual (plan en `conocimiento/lucidbot/videos/revision-visual-plan.md`) · agente y Henry | Ver etapa A |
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
