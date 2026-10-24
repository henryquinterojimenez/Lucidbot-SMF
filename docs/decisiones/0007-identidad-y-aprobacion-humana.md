# 0007 · Identidad, roles y aprobación humana verificable

**Fecha**: 2026-10-23 · **Estado**: aceptada (principios) · mecanismo de aprobación **provisional/pendiente** (E2) · **Origen**: entrevista E1 (`tareas/entrevista-fase2.md`)

## Contexto
`publicacion.puede_publicar()` exige un JSON en `clientes/<id>/versiones/autorizaciones/`, pero un agente con permiso de escritura podría crearlo. Un archivo que el agente puede editar no prueba que una persona aprobó.

## Decisión
1. **Personas hoy**: un único operador y aprobador, Henry Jose Quintero Jimenez (TICDS). Es el único que aprueba cambios en bots reales y envíos a clientes, para todos los clientes.
2. **Agentes**: pueden investigar, analizar, proponer, desarrollar y probar **localmente** dentro de AGENTS.md. No aprueban nada.
3. **Qué se aprueba**: cada aprobación queda ligada a la vez a **cliente + acción + versión exacta del cambio** (hash del paquete). Si cambia cualquier byte del paquete, la aprobación deja de valer.
4. **Prueba de aprobación**: debe provenir de un control de identidad que el agente no pueda usar por su cuenta, y verificarse en código antes de cualquier publicación o envío. Un JSON sin esa prueba = sin aprobación. Mecanismo: ver sección siguiente.
5. **Misma identidad en varios computadores**: una sola identidad (cuenta GitHub + identidad de firma). En cada equipo hay su propia clave registrada a nombre de la misma persona; las claves autorizadas se listan en un archivo público del repositorio, sin secretos.

## Mecanismo de aprobación — preferencia provisional (E2, 2026-10-23)
- **No** se implementan llaves físicas ni claves de firma locales por ahora.
- Preferencia: aprobación sencilla **desde el celular** mediante un servicio autenticado. Se evaluará GitHub al diseñar esa integración (comprobando capacidades y requisitos); la decisión definitiva espera a definir GitHub y **dónde se ejecutan las acciones sobre sistemas reales**.
- Requisitos obligatorios del mecanismo:
  1. Muestra a la persona el **cliente, la acción y el cambio exacto** (diff/paquete) que aprueba.
  2. Liga la aprobación a esa versión (hash); cualquier cambio exige **nueva** aprobación.
  3. Verifica la identidad con un control que **los agentes no pueden usar** para aprobarse solos (p. ej., la credencial que aprueba no está disponible en la máquina donde corren los agentes, o exige un factor en el celular).
  4. Registra la aprobación y es de **un solo uso**: no se reutiliza para otra ejecución.
- **No valen**: respuesta a un correo, JSON editable, ni firma que el agente pueda generar con las credenciales de la persona (incluido un token de GitHub/`gh` disponible en la sesión).
- **Mientras no esté implementado y comprobado**: publicaciones y envíos automáticos **bloqueados** (hoy los bloquea `ETAPA_NIVEL_MAXIMO = 2`, ADR 0003). El desarrollo y las pruebas locales continúan.

## Estructura prevista (para después, sin activar hoy)
| Pieza | Contenido | Quién la edita |
|---|---|---|
| `gobierno/personas.json` | Personas, rol (`propietario`, `colaborador-ticds`, `responsable-cliente`), claves públicas autorizadas | Solo una persona (hook + firma) |
| `clientes/<id>/aprobadores.json` | Por cliente y **tipo de acción** (`publicacion`, `envio`, `campana`…): quién puede aprobar y cuántas firmas hacen falta | Solo una persona |
| `clientes/<id>/versiones/autorizaciones/` | Solicitud (la genera el agente) + firma separada (solo la persona) | Agente escribe la solicitud; nunca la firma |

Regla de alcance: un `responsable-cliente` solo ve y aprueba lo de su propio cliente. Un `colaborador-ticds` tiene los permisos que le asigne el propietario. Hoy solo existe el rol `propietario`.

## Consecuencias
- P14 se implementa como **verificación de la prueba de aprobación en `publicacion.py`** (no basta con proteger carpetas), con pruebas que demuestren el rechazo de: JSON sin prueba, aprobación de otra versión, de otro cliente o acción, de una identidad no autorizada, y aprobación ya usada.
- El hook además bloqueará escrituras de agentes en `gobierno/`, `aprobadores.json` y en los archivos de firma (segunda capa).
- Límite honesto: los agentes corren con el mismo usuario de Windows; cualquier credencial guardada en este equipo y usable sin intervención humana podría usarla un agente. Por eso el control de aprobación debe vivir fuera de su alcance.
- Resuelve U9 para Mi Futuro (aprobador: Henry).
