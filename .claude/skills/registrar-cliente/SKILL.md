---
name: registrar-cliente
description: Crea la carpeta y configuración aislada de un nuevo cliente de TICDS BotOps a partir de clientes/_plantilla (perfil, reglas comerciales, política en nivel 1, bots.json).
argument-hint: <id-cliente> "<Nombre comercial>"
---
# Registrar cliente

Procedimiento: PROC-ALTA-CLIENTE-v2

1. Valida que `$0` cumpla `^[a-z0-9]+(-[a-z0-9]+)*$` y que `clientes/$0/` **no exista** (si existe, detente: no sobrescribas).
2. Copia `clientes/_plantilla/` a `clientes/$0/` y reemplaza `CLIENTE_ID` por `$0`. Define `prefijo_entorno` como el id sin guiones en mayúsculas + `_`.
3. Crea `perfil.md` siguiendo la estructura de `clientes/mi-futuro/perfil.md`, con todo lo desconocido marcado *pendiente*. No copies datos de otro cliente.
4. La política queda en **nivel 1**. No la subas: es decisión humana. **`politica.json` lo crea una persona**: la configuración de permisos deniega a los agentes escribir ese archivo, también en un cliente nuevo (comprobado el 2026-11-04 con `demo-ficticio`). Entrega su contenido exacto, copiado de la plantilla con el id reemplazado, y no intentes otra vía. Mientras no exista, toda operación del cliente queda bloqueada.
5. Crea `clientes/$0/privado/` vacía y confirma con `git check-ignore clientes/$0/privado/x` que Git la ignora.
6. Añade una fila en `tareas/registro.md` con los accesos e información pendientes.

## Ficha
- **Alcance**: alta aislada de un cliente desde `clientes/_plantilla/`.
- **Entradas**: el id del cliente (minúsculas y guiones).
- **Herramientas**: Read, Write, Bash (`git check-ignore`).
- **Entregables**: `clientes/<id>/` con política en nivel 1, `bots.json` vacío, `perfil.md` con lo pendiente marcado y `privado/` ignorada por Git.
- **Límites**:
  - no se sobrescribe un cliente existente;
  - no se copian datos de otro cliente;
  - no se sube el nivel;
  - las credenciales son de cada colaborador y van en su entorno, nunca en el repositorio.
