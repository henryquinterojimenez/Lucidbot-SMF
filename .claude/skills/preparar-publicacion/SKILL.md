---
name: preparar-publicacion
description: Prepara el paquete de publicación de una propuesta aprobada y verifica las seis puertas (autorización, alcance, respaldo, versión vigente, pruebas, reversión). No publica.
argument-hint: <id-cliente> <ruta-propuesta> <AUT-ID>
disable-model-invocation: true
---
# Preparar publicación (no publica)

Solo invocable por una persona. Especialista: `gestor-versiones`.

1. Carga la autorización `clientes/$0/versiones/autorizaciones/$2.json` (la crea una persona; si no existe, detente).
2. Reúne: respaldo vigente (con hash y fecha), hash actual de la configuración, `resultado.json` de la evaluación, plan de reversión.
3. Ejecuta `puede_publicar()` de `herramientas/botops/publicacion.py` con esos datos.
4. Escribe `clientes/$0/versiones/AAAA-MM-DD-<tema>/paquete.md` con: estado (LISTO o BLOQUEADO + motivo), cambios exactos, recursos, pasos de aplicación (API o manuales), pasos de reversión y verificación posterior.
5. **Etapa actual (nivel ≤ 2):** el resultado será BLOQUEADO por la etapa global; el paquete sirve como ensayo. No intentes publicar por otra vía.
