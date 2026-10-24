# 0008 · Repositorio privado en GitHub

**Fecha**: 2026-10-23 · **Estado**: aceptada (repositorio **no creado**) · **Origen**: entrevista E5 (`tareas/entrevista-fase2.md`)

## Decisión
- Organización: `TIC-Digital-Services` (https://github.com/TIC-Digital-Services), plan gratuito según E3 (por comprobar).
- Repositorio: `TICDS-BotOps`, **privado**.
- Cuenta personal del operador: `henryquinterojimenez`.

## Pendiente de comprobar (al preparar la conexión, P16)
- Que `henryquinterojimenez` es **owner** de la organización (hoy sin verificar).
- Qué permite el plan de la organización: repositorios privados, protección de ramas y Environments con revisores (relevante para ADR 0007).

## Límites vigentes
- Publicar al remoto y añadir remotos siguen negados en `.claude/settings.json`. Crear el repositorio, añadir el remoto y publicar requieren autorización expresa en el momento y, si procede, un cambio de permisos hecho por una persona.
- Nunca suben a GitHub: `.env`, `clientes/*/privado/`, exportaciones ni conversaciones (`.gitignore`). Revisar el contenido antes de la primera publicación.
