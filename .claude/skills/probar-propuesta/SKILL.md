---
name: probar-propuesta
description: Evalúa de forma independiente una propuesta con sus casos sintéticos y las pruebas del repositorio, y escribe resultado.json (aprobado o no) en evaluaciones del cliente.
argument-hint: <id-cliente> <ruta-propuesta>
---
# Probar propuesta

Procedimiento: PROC-EVALUACION-v2

Ejecuta con el subagente `evaluador-independiente` (no con quien escribió la propuesta).

1. `python -m unittest discover -s pruebas` debe pasar completo.
2. Ejecuta cada caso de `casos-prueba.json`:
   - Prompts: simula el comportamiento con el prompt propuesto **localmente** (modelo de Claude con el prompt como sistema), sin canal real. Registra respuesta y si cumple el criterio.
   - Flujos o workflows: valida estructura y rutas con datos sintéticos.
   - Sandbox real solo si el bot está en `recursos_sandbox` y `cli.py permitir $0 prueba_sandbox --recurso <id>` lo permite.
3. Compara con la versión vigente sobre los mismos casos (no empeora).
4. Escribe `clientes/$0/evaluaciones/AAAA-MM-DD-<tema>/resultado.json`:
   `{"aprobado": bool, "recursos": [...], "casos": n, "fallidos": [...], "hallazgos": [...], "fecha": "..."}`
5. `aprobado: true` solo si pasan todas las pruebas y casos críticos.

## Ficha
- **Alcance**: evaluación independiente de una propuesta, un conector, un informe o ejecuciones registradas. Quien evalúa no implementó.
- **Entradas**: la ruta del objeto, sus criterios de aceptación y, si hay ejecuciones, `ejecuciones.json` con lo esperado, lo observado y la evidencia.
- **Herramientas**: Bash (pruebas del repositorio y `cli.py permitir`), Read, Grep, Write en `evaluaciones/`.
- **Entregables**: `resultado.json` con `aprobado`, hallazgos de gravedad alta, media o baja, y los casos fallidos.
- **Límites**:
  - una prueba documental no aprueba un comportamiento;
  - una ejecución sin evidencia no cuenta;
  - no corrige el objeto evaluado;
  - si falta una herramienta o un acceso, lo declara como no evaluado y no lo da por bueno.
