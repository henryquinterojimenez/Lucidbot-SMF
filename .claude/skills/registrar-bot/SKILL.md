---
name: registrar-bot
description: Registra un bot de LucidBot de un cliente en clientes/<id>/bots.json (canal, propósito, cuenta, sandbox o producción, estado de acceso) sin tocar la plataforma.
argument-hint: <id-cliente> <id-bot-o-nombre>
---
# Registrar bot

Cliente: `$0`. Solo escribes en `clientes/$0/bots.json`.

1. Carga la política: `python herramientas/botops/cli.py permitir $0 escritura_local`.
2. Pide o toma del usuario: nombre, canal(es) (WhatsApp, Instagram, Messenger…), número o cuenta (redactado en la salida), propósito (ventas, pedidos, soporte), entorno (`produccion` | `sandbox`), responsable del cliente.
3. Añade una entrada a `bots`:
   ```json
   {"id": "...", "nombre": "...", "canales": [], "entorno": "produccion",
    "proposito": "...", "acceso": {"api": "pendiente", "panel": "pendiente"},
    "registrado": "AAAA-MM-DD", "fuente": "usuario"}
   ```
4. Si el entorno es `sandbox`, recuerda al usuario que para pruebas debe añadirse a `recursos_sandbox` de `politica.json` **manualmente** (el agente no puede editar la política).
5. Si hay acceso de lectura autorizado, ejecuta después `/inspeccionar-capacidades $0`.
