# 0014 · Aprobación de herramientas externas y sus actualizaciones

**Fecha**: 2026-10-24 · **Estado**: aceptada · **Origen**: entrevista E13 (opción a, con precisiones) · **Cubre**: R10

## Decisión
- Se aplica a herramientas, skills, plugins y servidores MCP de terceros.
- La política completa está en `conocimiento/herramientas-externas/README.md`, que es la fuente única, y la ficha en `plantilla-ficha.md`. En resumen:
  - investigar y revisar es libre; antes de instalar o ejecutar hay una ficha;
  - Henry aprueba la primera instalación en una versión exacta;
  - cada actualización se revisa, se prueba y se aprueba; nada se actualiza solo, tampoco las dependencias;
  - conectarse a terceros no descarta una herramienta: se analiza qué datos envía, a quién y para qué, y su uso depende de la autorización de cada cliente;
  - una licencia incompatible lleva a descartar la herramienta; una licencia ambigua o ausente la deja pendiente;
  - se prueba en un entorno separado con datos sintéticos y con un procedimiento de reversión;
  - una revisión favorable no es una garantía de seguridad, y aprobar una herramienta no autoriza todas sus acciones ni su uso con todos los clientes.

## Consecuencias
- El catálogo vive en `conocimiento/herramientas-externas/`, no en `conocimiento/skills-externas/` como decía P17, porque abarca más que skills.
- `pruebas/test_catalogo.py` impide que una fila figure como `aprobada` sin un commit completo y sin el uso aprobado.
- Instalar sigue siendo un permiso nuevo para el router (ADR 0013): un pedido de instalación devuelve `preguntar`.
- **Watch** queda como «revisada — instalación pendiente de autorización». Esta decisión define el proceso y no aprueba su instalación.
- Límite: mientras no exista la aprobación verificable de ADR 0007 (P14), la aprobación es un registro escrito por la persona. Los agentes no lo escriben.
