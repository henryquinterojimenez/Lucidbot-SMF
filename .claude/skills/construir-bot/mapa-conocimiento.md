# Mapa de conocimiento para diseñar un bot

Qué leer para cada decisión de diseño. Se recorre **entero** en la fase 2 de `construir-bot`; un área que el bot no usa se marca «no aplica» con el motivo, no se salta en silencio. Todas las rutas son relativas a la raíz del repositorio salvo la última fila.

| # | Área de decisión | Fuente principal | Fuentes de apoyo | Qué se extrae |
|---|---|---|---|---|
| 1 | Producto o combinación (LucidBot, LucidSales, LucidCalls, LucidVoice, n8n) | `conocimiento/lucidbot/ecosistema/criterios-seleccion.md` | `conocimiento/lucidbot/ecosistema/catalogo.md`, `conocimiento/lucidbot/ecosistema/matriz-integraciones.md` | Producto declarado por cada necesidad; si basta LucidBot, no se agrega nada |
| 2 | Canales y conexión | `conocimiento/lucidbot/procedimientos/lucidbot.md` §1 (CAN-01 a CAN-11) | `conocimiento/lucidbot/fuentes.md` | Vía de conexión, requisitos de Meta, riesgos de inhabilitación (CAN-06) |
| 3 | Estructura de flujos | `conocimiento/lucidbot/procedimientos/lucidbot.md` §2 (FLU) | `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md` | Paso inicial, condiciones, esperas, versiones y restauración (FLU-02) |
| 4 | IA: menú fijo, IA como clasificador o IA conversacional | `conocimiento/lucidbot/procedimientos/lucidbot.md` §3 (IA) | `conocimiento/lucidbot/sintesis-flujos-integraciones-ia.md` | Prioridad IA frente a flujos (IA-02), estructura del prompt (IA-04), herramientas (IA-05, IA-06), memoria (IA-09), agrupar mensajes (IA-10) |
| 5 | Disparadores y acciones | `conocimiento/lucidbot/procedimientos/lucidbot.md` §4 (DES) | — | Reglas que actúan solas: se listan todas como punto de auditoría |
| 6 | Paso a humano, equipos y asignación | `conocimiento/lucidbot/procedimientos/lucidbot.md` §5 (HUM) | `docs/guia-auditoria-gerencial-chatbot.md` §4 | Cuándo y cómo se transfiere, resumen previo (HUM-07), notificación (HUM-06), reparto (HUM-04, HUM-05) |
| 7 | Horario y respaldo | `conocimiento/lucidbot/procedimientos/lucidbot.md` §6 (HOR) | — | Fuera de horario (HOR-03), flujo de respaldo (HOR-04), copia antes de cambiar (HOR-05) |
| 8 | Campos, etiquetas, CRM y embudo | `conocimiento/lucidbot/procedimientos/lucidbot.md` §7 (CAM) | `docs/modelo-comercial.md`, `conocimiento/lucidbot/sintesis-plataforma-api-crm.md` | Campos a crear, etiquetas de estado, pipeline, campos de atribución (CAM-05) |
| 9 | WhatsApp: ventana de 24 h, plantillas, masivos | `conocimiento/lucidbot/procedimientos/lucidbot.md` §8 (WA) | — | Regla de 24 h (WA-01), plantillas y costos (WA-02, WA-09), contexto a la IA tras plantilla (WA-08) |
| 10 | Integraciones | `conocimiento/lucidbot/procedimientos/lucidbot.md` §9 (INT) | `conocimiento/lucidbot/ecosistema/matriz-integraciones.md` | Quién es dueño de cada dato, qué se sube solo, disparadores desactivables |
| 11 | API y lo comprobado | `conocimiento/lucidbot/procedimientos/lucidbot.md` §10 (API) | `conocimiento/lucidbot/capacidades.md`, `conocimiento/lucidbot/especificaciones/` | Solo rutas de la especificación leída; estado de cada capacidad |
| 12 | Reportes, trazabilidad y línea base | `conocimiento/lucidbot/procedimientos/lucidbot.md` §11 (REP) | `docs/guia-auditoria-gerencial-chatbot.md` | Qué se medirá desde el primer día y con qué campo |
| 13 | Pruebas | `conocimiento/lucidbot/procedimientos/lucidbot.md` §12 (PRU) | `conocimiento/lucidbot/ecosistema/escenarios-y-pruebas.md` | Casos mínimos y escenarios de extremo a extremo |
| 14 | Riesgos y contradicciones conocidas | Sección «Contradicciones y dudas abiertas» de cada catálogo usado | `conocimiento/lucidbot/ecosistema/afirmaciones-a-verificar.md`, `conocimiento/lucidbot/auditoria-centro-ayuda-2026-11-14.md` §5 | Cada riesgo queda mitigado, no aplica o abierto |
| 15 | LucidSales, LucidCalls o LucidVoice (si se usan) | `conocimiento/lucidbot/procedimientos/lucidsales.md`, `conocimiento/lucidbot/procedimientos/lucidcalls.md`, `conocimiento/lucidbot/procedimientos/lucidvoice.md` | Fichas del producto en `conocimiento/lucidbot/ecosistema/` | Configuración del producto y su integración con LucidBot (especificado frente a audio) |
| 16 | Casos reales del canal de video | `python herramientas/botops/consultar_conocimiento.py "<tema>"` sobre `conocimiento/lucidbot/videos/fichas/` | `conocimiento/lucidbot/videos/inventario.md` | Ejemplos y advertencias de los ponentes, con minuto |
| 17 | Material de cursos (fuera de Git) | `../material-estudio-lucidbot/procedimientos-restringidos/` | Notas de `../material-estudio-lucidbot/skool-classroom/notas/` | Solo para razonar y detectar riesgos. **No se copia** texto ni identificadores de curso a `clientes/`; la decisión se apoya en una fuente pública o queda «práctica observada, por comprobar» |

## Estados que se asignan a cada decisión

- **Comprobada**: hay evidencia en `conocimiento/lucidbot/comprobaciones/` o en las evaluaciones del cliente.
- **Documentada**: centro de ayuda, especificación o video con referencia.
- **Observada**: solo en material de cursos; necesita prueba en sandbox antes de depender de ella.
- **Por comprobar**: inferida o sin fuente. Lleva alternativa.

Una decisión sin ninguna fuente no entra en el diseño.
