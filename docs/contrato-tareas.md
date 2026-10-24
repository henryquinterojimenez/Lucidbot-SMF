# Contrato común de tareas

Formato neutral para delegar trabajo a un subagente de Claude, a otro motor (Codex, futuro) o a una persona. Plantilla: `tareas/plantilla-tarea.md`. Las tareas viven en `tareas/` y se indexan en `tareas/registro.md`.

| Campo | Obligatorio | Descripción |
|---|---|---|
| `id` | sí | `T-AAAAMMDD-NN` |
| `cliente` | sí | Un único id de `clientes/` o `comun` |
| `objetivo` | sí | Resultado esperado en una frase |
| `contexto_minimo` | sí | Archivos y hechos imprescindibles (rutas, no copias) |
| `archivos_autorizados` | sí | Rutas/globs que se pueden **escribir**. Todo lo demás es solo lectura |
| `nivel_maximo` | sí | 1, 2 o 3 (nunca mayor que el de la política del cliente) |
| `criterios_aceptacion` | sí | Lista verificable |
| `pruebas` | sí | Comandos o evaluaciones que deben pasar |
| `resultado` | al cerrar | Resumen + rutas de artefactos |
| `estado` | sí | `pendiente · en_curso · bloqueada · en_revision · hecha · descartada` |
| `motor` | no | `claude` (por defecto) · `codex` (desactivado) · `humano` |
| `revisor` | no | Quién evalúa de forma independiente |

Reglas:
- El ejecutor no amplía `archivos_autorizados` ni `nivel_maximo`; si los necesita, marca `bloqueada` y explica.
- La evaluación independiente la hace un agente o motor distinto del que implementó.
