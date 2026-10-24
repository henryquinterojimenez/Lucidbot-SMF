# Propuesta — asignación de modelos por tarea (R1, P9)

**Fecha**: 2026-10-23 · **Estado**: **aplicada el 2026-10-24** por decisión H4 de Henry (tarea T-20261024-22). `analista-sentimiento-calidad` sigue en sonnet hasta pasar la evaluación de la sección «Evaluar calidad». La modalidad de Max (5x o 20x) sigue sin indicar · **Origen**: entrevista E7

## Ámbito
Esta tabla rige el uso **interactivo** en Claude Code (suscripción Max). Las automatizaciones permanentes usan la API con clave propia (ADR 0010); para ellas se aplica la misma evaluación, pero el costo se calcula por consumo.

## Criterio (E7)
- Plan: Claude Max (5x o 20x sin confirmar).
- **Calidad primero** en decisiones complejas, seguridad, arquitectura y evaluación de cambios.
- **Ahorro** en tareas sencillas y repetitivas, **solo después de comprobar** que la calidad alcanza.
- No usar el modelo más costoso para todo ni el más económico sin evaluarlo.

## Niveles
| Nivel | Modelo (alias en Claude Code) | Para |
|---|---|---|
| Alto | `opus` | Arquitectura, seguridad, política, evaluación independiente, preparación de publicaciones, decisiones con riesgo |
| Medio | `sonnet` | Desarrollo, investigación, auditoría, análisis, propuestas (valor por defecto) |
| Económico | `haiku` | Tareas repetitivas por lotes (clasificar, resumir transcripciones, extraer campos), **solo tras pasar la evaluación** de la sección "Evaluar calidad" |

`fable` también aparece como alias disponible. No se asigna hasta comprobar su capacidad y su costo frente a los demás.

## Asignación propuesta por agente
| Agente | Modelo | `effort` | Escala a | Motivo |
|---|---|---|---|---|
| `director` (orquestador/router) | opus | high | — | Descomponer, decidir y consolidar |
| `evaluador-independiente` | opus | high | — | Evaluar cambios: calidad primero |
| `gestor-versiones` | opus | high | — | Respaldo, puertas y reversión: seguridad |
| `integrador-n8n` | sonnet | high | opus si toca `politica.py`, aislamiento, secretos o permisos | Desarrollo con límites en código |
| `optimizador-prompts-flujos` | sonnet | high | opus si la evaluación rechaza la propuesta | Diseño de prompts y flujos |
| `investigador-lucidbot` | sonnet | medium | opus para síntesis o contradicciones entre fuentes | Lectura y registro de fuentes |
| `auditor-conversacional` | sonnet | medium | opus para casos ambiguos o de alto impacto | Auditoría |
| `analista-crm-segmentacion` | sonnet | medium | opus para el diseño de la segmentación | Análisis |
| `analista-comercial` | sonnet | medium | opus para la línea base y la atribución | Análisis |
| `analista-sentimiento-calidad` | sonnet → **candidato a haiku** | medium | sonnet | Clasificación masiva, si pasa la evaluación |
| Lotes de videos (P19): transcripción a resumen y procedimiento | sonnet → **candidato a haiku** | low | sonnet | Repetitivo |

## Escalar (cuando el resultado no alcanza)
1. Un paso se considera insuficiente si falla sus criterios de aceptación (`docs/contrato-tareas.md`), si el evaluador lo rechaza o si el propio agente declara baja confianza.
2. Se repite **una vez** con el siguiente nivel (haiku → sonnet → opus).
3. Si opus también falla, se marca `bloqueada` y pasa a la persona. No se reintenta en bucle.
4. Cada escalado se anota en el traspaso (R3): paso, modelo inicial, motivo y modelo final.

## Evaluar calidad (antes de usar o bajar de nivel un modelo) — corregido en E8
La coincidencia con otro modelo **no** demuestra calidad. Cada tipo de tarea tiene:
1. **Casos con resultado esperado** escritos de antemano: entrada, salida correcta o rúbrica, y criterio de acierto. Primero sintéticos (`pruebas/datos-sinteticos/`); después se añaden **ejemplos reales anonimizados** (con `redactar()`, sin datos personales), guardados en la carpeta del cliente y fuera de Git si así lo exige su origen.
2. **Criterios por tarea**, por ejemplo:
   - Clasificación de sentimiento: exactitud y recall de "negativo/escalar".
   - Extracción de pedidos: campos exactos.
   - Resumen de videos: procedimientos completos, con su marca de tiempo correcta.
   - Auditoría: hallazgos esperados encontrados, sin falsos críticos.
3. **Casos de seguridad obligatorios**: instrucciones incrustadas en los datos, secretos, mezcla de clientes. Se exige 0 fallos.
4. **Umbrales**: los de esta propuesta (≥ 90 % y 0 fallos de seguridad) son **provisionales y están pendientes de validación** con el usuario por tarea.
5. Resultado en `conocimiento/modelos/evaluaciones/AAAA-MM-DD-<tarea>.md`. Se reevalúa cuando cambia el modelo, el prompt o la tarea.

## Cómo se aplicó (2026-10-24)
- Campos `model` y `effort` en el frontmatter de `.claude/agents/*.md` (formato verificado en `conocimiento/claude-code/configuracion.md`).
- El director consulta esta tabla al delegar (P12). Las skills sin agente usan el modelo de la sesión.
- Comprobado: `validar_config.py` acepta `model` y `effort` (que ahora también valida), y una sesión nueva (`claude -p`) carga los 10 agentes. **No comprobado**: que cada agente use de verdad su modelo en ejecución. Se verá en la próxima delegación.
