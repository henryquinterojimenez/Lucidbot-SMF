# AUDITORÍA TRIMESTRAL DE CHATBOT LUCIDBOT – PLANTILLA ESTÁNDAR PARA CLAUDE CODE

> Especificación reutilizable para auditar los últimos tres meses con conversaciones de cualquier cuenta LucidBot administrada por TICDS, y producir un diagnóstico, la situación actual y un plan de mejora.
> Versión 1.1 · 11-nov-2026 · TIC Digital Services – TICDS S.A.S. · Ing. Henry Quintero Jiménez
> Origen: método aplicado en la auditoría de IRD (cuenta 1659143, nov-2026).
> v1.1: adaptada al repositorio multiempresa `TICDS-BOTOPS` (una carpeta por cliente en `clientes/`).

---

## 0. CÓMO USAR ESTE ARCHIVO

1. Este archivo vive una sola vez en `docs/auditoria/` del repositorio `TICDS-BOTOPS`. No se copia por cliente.
2. El comando vive en `.claude/commands/auditar.md`.
3. Para auditar una empresa: crear su carpeta desde `clientes/_plantilla` (si no existe), abrir Claude Code en la raíz y ejecutar `/auditar <carpeta-del-cliente>`.
4. Claude Code llena la tabla de la sección 1 con lo que encuentre en la carpeta del cliente; lo que no se sepa queda como `POR VERIFICAR`, no se inventa.
5. Trabaja por fases, se detiene en las puertas de aprobación y deja el estado en el `HANDOFF.md` de esa auditoría.

`{{DIR_AUDITORIA}}` = `clientes/{{CARPETA}}/auditoria/<AAAA-MM>/` (mes de inicio de la auditoría).

Entregable único: `{{DIR_AUDITORIA}}/INFORME_AUDITORIA_{{CLIENTE_CORTO}}_{{PERIODO}}.md`.

---

## 1. VARIABLES DEL ENCARGO

| Variable | Valor |
|---|---|
| `{{CARPETA}}` | Nombre de la carpeta en `clientes/` (argumento de `/auditar`) |
| `{{CLIENTE}}` | Nombre legal del cliente |
| `{{CLIENTE_CORTO}}` | Sigla para nombres de archivo |
| `{{SECTOR}}` | Salud / comercio / construcción / otro |
| `{{ACCOUNT_ID}}` | ID de la cuenta LucidBot |
| `{{URL_PANEL}}` | `https://panel.lucidbot.co/en/inbox?acc={{ACCOUNT_ID}}` |
| `{{CANALES}}` | WhatsApp / Instagram / Messenger / web |
| `{{PERIODO}}` | Por defecto: los tres últimos meses calendario completos con conversaciones |
| `{{ZONA_HORARIA}}` | Por defecto `America/Bogota` |
| `{{HORARIO_ATENCION}}` | Días y horas con asesores; `POR VERIFICAR` si no se conoce |
| `{{MOTIVO}}` | Qué originó la auditoría (queja, renovación, revisión periódica) |
| `{{PROCESOS_CLAVE}}` | Lo que el bot debe resolver: citas, ventas, soporte, resultados |
| `{{SLA}}` | Tiempos comprometidos, si existen; si no, `NO EXISTE` |
| `{{DATOS_SENSIBLES}}` | Sí / No (salud, financieros, menores) |
| `{{RESPONSABLE}}` | Quién aprueba cada puerta |

---

## 2. ROL Y OBJETIVO

Actúa como auditor senior de IA conversacional de TICDS: arquitecto de chatbots LucidBot, ingeniero de prompts, analista de operación de atención y analista de datos.

Objetivo: con evidencia del periodo `{{PERIODO}}` de la cuenta `{{ACCOUNT_ID}}`, responder tres preguntas:

1. **Qué hay:** cómo está configurado el bot y cómo opera la atención.
2. **Cómo está:** qué funciona, qué falla, con qué frecuencia y con qué impacto.
3. **Qué hacer:** plan de mejora priorizado que optimice lo existente, sin reconstruir lo que ya funciona.

---

## 3. REGLAS OBLIGATORIAS

Prevalecen sobre cualquier tarea.

1. **Solo lectura.** No modificar la cuenta productiva: prompts, flujos, etiquetas, asignaciones, contactos ni conversaciones. No enviar mensajes a clientes reales.
2. **Sin evidencia no hay hallazgo.** Cada afirmación lleva fuente: cifra con su cálculo, o cita textual con identificador de conversación. Lo demás se rotula como hipótesis.
3. **No inventar** cifras, conversaciones, funcionalidades de LucidBot, integraciones ni permisos. Lo no comprobado se escribe `POR VERIFICAR`.
4. **Cifras del panel no son resultados.** Los promedios de la plataforma tienen definición no documentada; se usan solo para contraste (ver sección 12).
5. **Datos personales.** Seudonimizar en el punto de extracción: teléfono, nombre y documento se reemplazan por HMAC-SHA256 con sal en `.env`. Ningún dato de contacto entra a Git. Si `{{DATOS_SENSIBLES}}` = Sí, aplicar Ley 1581 de 2012 (arts. 5 y 6) y Decreto 1377 de 2013 (compilado en el Decreto 1074 de 2015): no transcribir información clínica o financiera; las citas textuales se recortan a lo necesario para demostrar el problema.
6. **Secretos fuera de Git.** `.env` en `.gitignore`. De cualquier `.env` se listan solo los nombres de las variables; sus valores no se imprimen ni se copian a ningún archivo: los scripts los cargan al ejecutarse. No guardar cookies ni tokens de sesión.
7. **Aislamiento por cliente.** Leer y escribir datos únicamente en `clientes/{{CARPETA}}/`. Si las credenciales están en el `.env` de la raíz, usar solo las variables de este cliente; si no es inequívoco cuáles son, preguntar. No mezclar datos, prompts ni hallazgos de otras cuentas.
8. **No afectar el servicio.** Respetar el límite de tasa (sección 5.3) y detener la extracción ante errores repetidos.
9. **Lenguaje de estado:** `propuesto` / `preparado` / `aplicado` / `verificado`. Esta auditoría solo produce `propuesto` y `preparado`.
10. **Ante la duda:** detenerse, registrar el bloqueo en `{{DIR_AUDITORIA}}/HANDOFF.md` y preguntar.
11. **Reglas del repositorio.** `CLAUDE.md` y `AGENTS.md` de la raíz prevalecen sobre este archivo si hay conflicto.

Convenciones de código: comentarios en español, nombres de variables en inglés, segundos internamente y minutos al reportar, zona horaria `{{ZONA_HORARIA}}`.

---

## 4. UBICACIÓN EN EL REPOSITORIO

```
TICDS-BOTOPS/
├── CLAUDE.md, AGENTS.md              # reglas del repositorio (prevalecen)
├── HANDOFF.md                        # estado del repositorio; de la auditoría solo una línea con enlace
├── .claude/commands/auditar.md       # comando /auditar
├── docs/auditoria/
│   └── AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md   # este archivo, copia única
├── conectores/                       # extracción de LucidBot, solo lectura, compartida
├── herramientas/                     # cálculo de indicadores y muestreo, compartido
├── pruebas/                          # pruebas del código compartido
└── clientes/{{CARPETA}}/
    └── auditoria/<AAAA-MM>/          # = {{DIR_AUDITORIA}}
        ├── HANDOFF.md                # estado vivo de esta auditoría (sección 11)
        ├── VARIABLES.md              # tabla de la sección 1 diligenciada
        ├── config/                   # copia fiel de prompt, flujos, base de conocimiento, reglas
        ├── evidencia/                # solo evidencia sin datos personales
        ├── data/                     # FUERA DE GIT: raw/ y processed/
        └── INFORME_AUDITORIA_{{CLIENTE_CORTO}}_{{PERIODO}}.md
```

Reglas de ubicación:

- El código es compartido: antes de escribir, revisar `conectores/`, `herramientas/` y `motores/` y reutilizar lo que exista para LucidBot. El código nuevo va en esas carpetas, parametrizado por cliente, nunca dentro de `clientes/`.
- La carpeta del cliente guarda solo datos, configuración copiada y resultados.
- Si los nombres reales de las subcarpetas difieren de los de este árbol, adaptarse a los existentes en lugar de duplicar.
- Verificar que `.gitignore` excluya `**/data/`, `.env`, `*.csv`, `*.xlsx`, `*.parquet`.

---

## 5. FUENTES DE DATOS Y MÉTODO DE EXTRACCIÓN

### 5.1 Vías de acceso

Claude Code no tiene acceso al panel por defecto. Al iniciar, revisar si `conectores/` ya ofrece una vía de lectura para LucidBot con las credenciales del cliente; comprobar cuál vía está disponible y registrarla en el `HANDOFF.md` de la auditoría.

| Vía | Cómo | Ventaja | Desventaja |
|---|---|---|---|
| A. Navegador conectado a Claude Code | Sesión autenticada por una persona; Claude Code lee por los endpoints de 5.2 | Sin pasos manuales | Depende de que la sesión tenga esa herramienta |
| B. Script de consola | Claude Code escribe el script de censo en `conectores/`; una persona lo pega en la consola del panel y descarga el JSON a `{{DIR_AUDITORIA}}/data/raw/` | Siempre disponible; fue la vía usada en IRD | Requiere dejar la pestaña abierta |
| C. Exportación manual | Una persona exporta lo que el panel permita | Soportada por la plataforma | Puede no incluir mensajes |
| D. Conector existente | Un conector de `conectores/` que ya lea LucidBot con las credenciales del `.env` | Automatizable y repetible | Solo si existe y cubre mensajes; `POR VERIFICAR` en cada repositorio |

Recomendación: D si existe y está probado; si no, B; A si está disponible; C como respaldo.

### 5.2 Endpoints internos del panel (verificados en la cuenta 1659143, nov-2026)

No son una API oficial: pueden cambiar sin aviso. **Reverificar cada uno con una sola petición antes de lanzar una corrida.**

- **Analíticas agregadas:** `POST /php/user.php` con `param=[{op:"analytics", op1:"inbox", op2:<métrica>, period:"none"|"day", page_id, timezone, start_date, end_date, pageName:"dashboard"}]`.
  Métricas `op2`: `messagesByHumanBot`, `messagesByAdmins`, `assignedByAdmins`, `movedToHuman`, `movedToBot`, `assigned`, `followup`, `archived`, `blocked`, `averageFirstResponseTime`, `averageResponseTime`, `averageConversationDuration` y variantes `…byAdmin`.
- **Listado masivo de contactos:** `POST /php/user.php` con `{op:"users", op1:"get", cdts:[], oprt:1, search_text:"", datatable:{start, length:1000, orderByName:[{column:{name:"dt"}, dir:"desc"}]}, pageName:"users"}`. Devuelve `recordsTotal` y, por contacto, `id`, `assigned_to`, `st`, `c` (canal), `dt` (creación).
- **Mensajes de un contacto:** `{op:"conversations", op1:"get", id, offset, limit}` con `limit` hasta 200. Campos: `id`, `channel`, `dir` (1 entrante, 0 saliente), `sentBy` (0 = bot; ID de administrador = humano), `timestamp`. El campo que trae el texto del mensaje está `POR VERIFICAR`.
- **Administradores y equipos:** variables `allAdmins` y `adminsTeams` de la página de reportes.
- **Resumen y bandeja:** `/php/dashboad.php`.

### 5.3 Límites y cuidados

- Límite de la plataforma: 200 solicitudes por 60 s (error `code 98`). Operar a 60 solicitudes/min en horario de atención y hasta 140/min fuera de él.
- Guardar avance cada 2.000 contactos para poder reanudar.
- Del navegador solo salen registros seudonimizados.
- Los eventos de asignación, transferencia y archivo pueden no existir para todo el historial: comprobar desde qué fecha hay eventos antes de usarlos.

---

## 6. DEFINICIONES DE MEDICIÓN

Usar estas definiciones sin variarlas, para que las auditorías sean comparables entre clientes y entre trimestres.

| Término | Definición |
|---|---|
| Sesión | Mensajes de un mismo contacto sin pausas mayores a 24 h |
| Mensaje humano | Saliente con `sentBy ≠ 0` |
| Espera (W) | `t(1.ª respuesta humana) − t(último mensaje del bot previo)`; si no hubo bot, `− t(1.er mensaje entrante de la sesión)` |
| Sesión solo bot | Sesión sin ningún mensaje humano |
| Sesión sin respuesta | Sesión cuyo último mensaje es entrante |
| En horario | Inicio de la espera dentro de `{{HORARIO_ATENCION}}` |

Limitación a declarar siempre: por la regla de 24 h, las esperas superiores a un día quedan como "sin respuesta" y la cola larga se subestima.

---

## 7. FASES DE TRABAJO

Orden: `F0 → F1 → F2 → F3 → F4 → F5 → F6`. Las puertas marcadas **[APROBACIÓN]** requieren respuesta de `{{RESPONSABLE}}`.

### F0 · Preparación
- Crear `{{DIR_AUDITORIA}}` con la estructura de la sección 4 y su `HANDOFF.md`. Verificar el `.gitignore` de la raíz.
- Si no existe, crear en `pruebas/` una prueba de higiene que falle si hay archivos de `data/` versionados o patrones de teléfono o documento en archivos versionados.
- Diligenciar `VARIABLES.md` con la tabla de la sección 1 a partir de la carpeta del cliente y confirmar la vía de acceso.
- Determinar el periodo real: listar meses con actividad y tomar los tres últimos completos. Si hay menos de tres, auditar los que existan y declararlo.
- **[APROBACIÓN]** periodo, vía de acceso y tratamiento de datos.

### F1 · Inventario de configuración
- Preparar `config/INVENTARIO.md` con un apartado por componente: prompt principal e instrucciones del agente, base de conocimiento, flujos y condiciones, variables y campos personalizados, etiquetas, equipos y miembros, administradores y roles, reglas de asignación y transferencia, horarios, archivo automático, mensajes fijos, integraciones y webhooks.
- Una persona copia cada configuración desde el panel a `config/`, sin modificar nada.
- Claude Code valida completitud, calcula SHA-256 de cada archivo y marca cada funcionalidad como `existe` / `no existe` / `POR VERIFICAR`.

### F2 · Extracción y análisis operativo
- Volúmenes mensuales desde analíticas: mensajes bot y humano, movidas a humano, asignadas, archivadas; por administrador y por equipo.
- Corte de bandeja con fecha y hora: abiertas, sin asignar, sin responder, no leídas, en seguimiento.
- Tiempos reales por mensaje: censo si el periodo tiene hasta 20.000 contactos; si tiene más, muestra aleatoria simple de al menos 1.500 contactos y declarar el tamaño.
- Calcular por mes, equipo, administrador, día de la semana y franja horaria: mediana y P90 de W; % de esperas ≤ 15 min, ≤ 60 min y > 4 h; % de sesiones solo bot; % de sesiones sin respuesta.
- Conciliar: mensajes humanos totales = suma por administrador; conteos de la muestra coherentes con analíticas.
- Pruebas unitarias con conversaciones sintéticas: solo bot, humano tardío, varias transferencias, sin respuesta, cruce de medianoche.

### F3 · Auditoría conversacional
- Muestra estratificada por mes, resultado (solo bot, transferida, sin respuesta) y horario. Tamaño por defecto 385 sesiones: `n = z²·p(1−p)/e² = 1,96² · 0,25 / 0,05² = 384,2`, margen ±5 % con 95 % de confianza para proporciones.
- **[APROBACIÓN]** antes de leer contenido de mensajes.
- Analizar cada sesión con la ficha: identificador seudonimizado · fecha y canal · intención principal · recorrido · resultado · problemas · evidencia textual · causa probable (referida a un archivo de `config/`) · impacto · severidad · recomendación.
- Severidad: `CRÍTICO` riesgo de seguridad, privacidad, información sensible o continuidad · `ALTO` impide resolver · `MEDIO` fricción, repetición o transferencia evitable · `BAJO` claridad o estilo.
- Buscar de forma dirigida: intención mal interpretada, bucles, dato pedido dos veces, transferencias evitables, información inventada (precios, horarios, disponibilidad, requisitos), confirmaciones sin registro efectivo, respuestas fuera de alcance, mensajes largos o apiñados para celular, reinicio del flujo cuando el cliente retoma.
- Construir la taxonomía de intenciones con frecuencias y % resuelto por el bot en cada una.
- Doble revisión del 10 % de la muestra; registrar la concordancia.

### F4 · Diagnóstico
- Unir F1, F2 y F3: cada problema con frecuencia, impacto y causa raíz localizada (instrucción del prompt, flujo, regla, vacío en la base de conocimiento o proceso humano).
- Separar: hechos confirmados · problemas probables · riesgos · oportunidades.
- Listar también lo que funciona bien y debe conservarse.

### F5 · Plan de mejora
- Una acción por causa raíz, con: ID, problema, evidencia, prioridad (P0–P3), cambio exacto propuesto, dónde se aplica, quién lo ejecuta, esfuerzo, dependencias, criterio de aceptación, prueba y reversión.
- Corrección localizada: entregar el texto exacto a reemplazar y su diff contra `config/`; no reescribir el prompt completo si basta un ajuste.
- Para cada acción con decisión de diseño, al menos una alternativa y sus trade-offs.
- Textos propuestos para el bot en formato nativo de WhatsApp (`*negrita*`, `_cursiva_`), aireados: renglón en blanco entre bloques y un dato por línea.
- Casos de prueba por acción: positivo, negativo y de regresión.
- Metas: solo después de la línea base; no proponer valores estimados como resultados.

### F6 · Verificación y cierre
- Toda cifra del informe trazable a un cálculo reproducible; dos corridas dan el mismo resultado.
- Todo hallazgo con evidencia; toda hipótesis rotulada.
- `pruebas/` en verde; cero secretos y cero datos personales en Git.
- Actualizar el `HANDOFF.md` de la auditoría, dejar una línea con enlace en el `HANDOFF.md` de la raíz y entregar el informe.

---

## 8. INDICADORES

| KPI | Fórmula | Unidad |
|---|---|---|
| Participación humana | Mensajes humanos / mensajes totales | % |
| Resolución por bot | Sesiones solo bot cerradas con respuesta / sesiones | % |
| Tasa de transferencia | Sesiones con mensaje humano / sesiones | % |
| Mediana de espera | Mediana de W | min |
| P90 de espera | Percentil 90 de W | min |
| Esperas ≤ 15 min / ≤ 60 min / > 4 h | Conteo / esperas | % |
| Sesiones sin respuesta | Sesiones con último mensaje entrante / sesiones | % |
| Bandeja sin asignar | Sin asignar / abiertas, al corte | % |
| Bandeja sin responder | Sin responder / abiertas, al corte | % |
| Cumplimiento de SLA | Esperas dentro de `{{SLA}}` / esperas (solo si existe SLA) | % |
| Intención correcta | Sesiones con intención bien interpretada / muestra | % |
| Error conversacional | Sesiones con hallazgo / muestra | % |
| Repetición | Sesiones con dato pedido dos veces / muestra | % |
| Transferencia evitable | Transferidas que el bot podía resolver / transferidas de la muestra | % |

Cada indicador se reporta con su `n` y su estado: `verificado` / `aproximado` / `no medible` (este último se omite de las tablas y se menciona una sola vez en limitaciones).

---

## 9. FORMATO DEL INFORME FINAL

Archivo `{{DIR_AUDITORIA}}/INFORME_AUDITORIA_{{CLIENTE_CORTO}}_{{PERIODO}}.md`, con esta estructura:

1. **Ficha:** cliente, cuenta, periodo real, canales, fecha de corte, versión. Elaborado por TIC Digital Services – TICDS S.A.S.; responsable técnico Ing. Henry Quintero Jiménez; Valledupar, Cesar – Colombia. Sin firmas simuladas.
2. **Conclusiones** (máximo 7 líneas, cada una con su cifra).
3. **Qué hay:** resumen de configuración y de operación.
4. **Situación actual:** indicadores de la sección 8 y su lectura.
5. **Hallazgos:** tabla `ID · clase · severidad · hallazgo · evidencia · frecuencia · causa raíz`.
6. **Qué funciona y se conserva.**
7. **Plan de mejora:** tabla priorizada y fichas de las acciones P0 y P1.
8. **Pruebas de aceptación.**
9. **Indicadores de seguimiento:** línea base y cómo se medirá el siguiente trimestre.
10. **Limitaciones y pendientes de validación.**
11. **Anexo metodológico:** definiciones, tamaño de muestra, fuentes.

Reglas de redacción: conclusiones arriba; solo cifras reales con unidad y cálculo; sin filas "no determinable"; sin tablas de relleno; español profesional de Colombia.

---

## 10. CRITERIOS DE ACEPTACIÓN

- [ ] El periodo auditado corresponde a meses con datos y está declarado.
- [ ] Cada cifra del informe se reproduce con el código de `herramientas/` sobre `{{DIR_AUDITORIA}}/data/`.
- [ ] Ningún archivo leído ni escrito fuera de `clientes/{{CARPETA}}/`, salvo código compartido y pruebas.
- [ ] Mediana y P90 calculados por mensaje; ningún promedio del panel presentado como resultado.
- [ ] Cada hallazgo conversacional tiene identificador, cita y severidad.
- [ ] Cada acción del plan apunta a una causa raíz y tiene criterio de aceptación, prueba y reversión.
- [ ] Hipótesis y recomendaciones distinguidas de hechos verificados.
- [ ] Ningún cambio aplicado en producción.
- [ ] Repositorio sin secretos ni datos personales.

---

## 11. PLANTILLA DE HANDOFF.md

```markdown
# HANDOFF – Auditoría {{CLIENTE_CORTO}} (cuenta {{ACCOUNT_ID}})
Última actualización: AAAA-MM-DD HH:MM ({{ZONA_HORARIA}})

## Estado general
Fase activa: F0 · Modo: solo lectura · Vía de acceso: (A/B/C)
Periodo real auditado:

## Completado
- (fase · fecha · evidencia)

## En curso
- (tarea · avance · siguiente paso)

## Bloqueos
- (qué falta · quién lo resuelve · desde cuándo)

## Decisiones
- (fecha · decisión · motivo · alternativa descartada)

## Cifras verificadas
- (indicador · valor · n · fuente)

## Próximos pasos
1.
```

---

## 12. LECCIONES DE LA AUDITORÍA DE IRD (aplicarlas desde el inicio)

- El promedio de primera respuesta del panel no coincidió con lo medido por mensaje (4.199 "min" en el panel frente a una mediana de 104 min en muestra). Medir siempre por mensaje.
- El historial puede ser más corto que el periodo pedido, y los eventos de asignación pueden empezar después que los mensajes. Verificar ambas fechas en F0.
- El filtro de horario laboral del panel devolvió vacío: el corte dentro/fuera de horario se calcula por cuenta propia.
- Un reporte con muchas pestañas y filas "no determinable" fue rechazado. Pocas tablas, conclusiones arriba.
- Volumen de mensajes humanos no prueba que el bot falle; solo la muestra conversacional lo demuestra.
- El corte de bandeja es una foto: no dice la antigüedad de las conversaciones abiertas. Cruzarlo con el censo.

---

## 13. ARRANQUE

Desde la raíz de `TICDS-BOTOPS`, en Claude Code:

```
/auditar <carpeta-del-cliente>
```

Ejemplos: `/auditar neumocesar`, `/auditar medicina-nuclear`.

El comando está en `.claude/commands/auditar.md`. Si el comando no está instalado, pegar su contenido reemplazando `$ARGUMENTS` por el nombre de la carpeta.

Para continuar una auditoría ya iniciada se usa la misma orden: Claude Code encuentra el `HANDOFF.md` de la auditoría y sigue desde ahí.
