---
name: revertir
description: Prepara y documenta la reversión de un cambio publicado en un bot de un cliente a una versión anterior registrada. En la etapa actual solo produce el plan.
argument-hint: <id-cliente> <ruta-version-objetivo>
disable-model-invocation: true
---
# Revertir

Solo invocable por una persona. Especialista: `gestor-versiones`.

1. Identifica la versión objetivo en `clientes/$0/versiones/` y verifica su hash.
2. Compara con la configuración vigente (lectura) y lista las diferencias.
3. Determina el mecanismo según `conocimiento/lucidbot/capacidades.md`: API (si existe y está comprobada) o manual en el panel (con responsable).
4. Escribe `clientes/$0/versiones/AAAA-MM-DD-reversion-<tema>.md` con pasos, verificación posterior y registro.
5. **Etapa actual:** ejecutar la reversión en la plataforma está bloqueado (`escritura_externa` requiere nivel 3, igual que `publicacion`). Entrega el plan al usuario.
