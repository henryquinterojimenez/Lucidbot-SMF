# TICDS BotOps

Cerebro reutilizable de **TIC Digital Services** para auditar, monitorear y mejorar chatbots de **LucidBot** en múltiples clientes.

- Reglas para agentes: [AGENTS.md](AGENTS.md) · Claude Code: [CLAUDE.md](CLAUDE.md)
- Estado actual: [docs/estado.md](docs/estado.md) · Pendientes: [tareas/registro.md](tareas/registro.md)
- Conocimiento LucidBot: [conocimiento/lucidbot/](conocimiento/lucidbot/) · Primer cliente: [clientes/mi-futuro/](clientes/mi-futuro/)

## Comandos útiles (desde esta carpeta)
```
python -m unittest discover -s pruebas -v          # pruebas sintéticas
python herramientas/validar_config.py              # valida agentes, skills y settings
python herramientas/botops/cli.py permitir mi-futuro envio_mensaje   # consulta la política
```
