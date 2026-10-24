---
name: registrar-cliente
description: Crea la carpeta y configuración aislada de un nuevo cliente de TICDS BotOps a partir de clientes/_plantilla (perfil, reglas comerciales, política en nivel 1, bots.json).
argument-hint: <id-cliente> "<Nombre comercial>"
---
# Registrar cliente

1. Valida que `$0` cumpla `^[a-z0-9]+(-[a-z0-9]+)*$` y que `clientes/$0/` **no exista** (si existe, detente: no sobrescribas).
2. Copia `clientes/_plantilla/` a `clientes/$0/` y reemplaza `CLIENTE_ID` por `$0`. Define `prefijo_entorno` como el id sin guiones en mayúsculas + `_`.
3. Crea `perfil.md` siguiendo la estructura de `clientes/mi-futuro/perfil.md`, con todo lo desconocido marcado *pendiente*. No copies datos de otro cliente.
4. La política queda en **nivel 1**. No la subas: es decisión humana.
5. Crea `clientes/$0/privado/` vacía y confirma con `git check-ignore clientes/$0/privado/x` que Git la ignora.
6. Añade una fila en `tareas/registro.md` con los accesos e información pendientes.
