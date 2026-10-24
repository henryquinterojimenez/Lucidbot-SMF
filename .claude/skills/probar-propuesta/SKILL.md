---
name: probar-propuesta
description: Evalúa de forma independiente una propuesta con sus casos sintéticos y las pruebas del repositorio, y escribe resultado.json (aprobado o no) en evaluaciones del cliente.
argument-hint: <id-cliente> <ruta-propuesta>
---
# Probar propuesta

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
