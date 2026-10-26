# Arquitectura inicial

Estado: **diseño** (2026-10-23). Nada conectado a sistemas reales todavía.

## Capas

```
┌─────────────────────────────────────────────────────────────────────┐
│ MOTORES          Claude Code (activo)  ·  Codex (futuro, desactivado)│
│                  .claude/agents, .claude/skills · motores/<motor>/   │
├─────────────────────────────────────────────────────────────────────┤
│ PROCEDIMIENTOS   AGENTS.md · docs/ · skills (registrar, auditar,     │
│ COMUNES          proponer, probar, publicar, revertir, informar)     │
├─────────────────────────────────────────────────────────────────────┤
│ CONOCIMIENTO     conocimiento/lucidbot (fuentes, capacidades, API)   │
├─────────────────────────────────────────────────────────────────────┤
│ CONTROL          herramientas/botops: politica · aislamiento ·       │
│ (en código)      redaccion · siesa_guard · CLI  + hook proteger.py   │
├─────────────────────────────────────────────────────────────────────┤
│ CONECTORES       lucidbot (plataforma/herramientas) · n8n · siesa    │
│                  todos pasan por CONTROL antes de tocar la red       │
├─────────────────────────────────────────────────────────────────────┤
│ CLIENTES         clientes/<id>/ perfil · politica.json · bots.json · │
│ (aislados)       reglas · auditorias · propuestas · evaluaciones ·   │
│                  versiones · informes · privado/ (fuera de Git)      │
└─────────────────────────────────────────────────────────────────────┘
```

## Principios
1. **Aislamiento por directorio y por credencial.** Cada cliente tiene su carpeta y sus variables de entorno con prefijo (`MIFUTURO_LUCIDBOT_TOKEN`). `aislamiento.ruta_cliente()` rechaza las rutas que salen de la carpeta del cliente para el código que la usa, y el hook de Claude bloquea escrituras cruzadas cuando hay un cliente activo. No es un aislamiento suficiente: el registro de tareas no valida rutas por cliente y hay hallazgos altos abiertos (`docs/aislamiento-clientes.md`).
2. **Política en código.** Toda operación externa se clasifica (`lectura`, `escritura`, `envio`, `publicacion`, `sql`) y pasa por `politica.permitir()`. Lista blanca de operaciones, no lista negra.
3. **Solo lectura por defecto.** Los conectores nacen sin métodos de escritura; se añaden solo cuando un nivel 3 autorizado lo requiera.
4. **Versionado propio.** LucidBot puede no exponer respaldo/restauración por API (ver `conocimiento/lucidbot/capacidades.md`). Por eso guardamos instantáneas propias en `clientes/<id>/versiones/` (fuera de Git si contienen datos privados) con hash.
5. **Separación de motores.** Lo común (docs, código, pruebas) no depende de Claude ni de Codex.

## Flujo de datos previsto (cuando haya acceso)

```
LucidBot API (lectura) ─┐
n8n (webhooks salientes)┼─► ingesta (dedupe por id+hash) ─► clientes/<id>/privado/eventos/
SIESA (consultas perm.) ┘                                     │
                                                              ▼
                     auditoría / segmentación / sentimiento ─► informes (redactados)
                                                              │
                     propuestas ─► evaluación ─► [autorización] ─► publicación ─► medición
```

## Integraciones por cliente (Mi Futuro)
- **LucidBot**: API de plataforma (datos) y API de herramientas (por confirmar alcance), ambas con token por cliente.
- **n8n**: orquestador de eventos y alertas; preferido para el servicio persistente (ver `docs/monitoreo.md`).
- **SIESA**: solo lectura, consultas con nombre (`conectores/siesa/`).
- **CRM**: decisión pendiente (CRM de LucidBot vs. externo) — `tareas/registro.md`.

## Despliegue en tres entornos (ADR 0010, diseño 2026-10-23 — nada instalado)

```
┌──────────────────────────┐   Git (código, tareas, handoff)   ┌──────────────────────────────┐
│ 1. COMPUTADOR DE HENRY   │ ────────────────────────────────► │ 2. OPERACIÓN TICDS            │
│ Claude Code (Max,        │                                    │ (ubicación pendiente, aislada │
│ interactivo): desarrollo,│ ◄── informes/alertas internas ──── │ del n8n de producción)        │
│ investigación, pruebas,  │                                    │ monitoreo + automatizaciones  │
│ revisión de propuestas   │                                    │ permanentes · ejecutor de     │
│ NO necesario para que el │                                    │ cambios reales (verifica      │
│ monitoreo funcione       │                                    │ aprobación antes de actuar)   │
└──────────────────────────┘                                    └──────────────┬───────────────┘
                                                                               │ saliente, cifrado,
                                                                               │ solo lectura
                                                                ┌──────────────▼───────────────┐
                                                                │ 3. SERVIDOR DE MI FUTURO      │
                                                                │ (Windows, 24 h) solo conector │
                                                                │ local mínimo: SIESA y recursos│
                                                                │ internos; BD nunca expuesta a │
                                                                │ Internet; requiere autorización│
                                                                │ del cliente                   │
                                                                └───────────────────────────────┘
```

| Entorno | Hace | No hace | IA que usa |
|---|---|---|---|
| 1. Computador | Desarrollo, investigación, pruebas locales/sintéticas, revisión | Mantener el monitoreo; publicar sin aprobación verificada | Claude Code con **suscripción Max** (uso interactivo de Henry) |
| 2. Operación TICDS | Monitoreo, captura, alertas internas, y en el futuro **ejecutar** cambios aprobados | Compartir instancia, credenciales o datos con el n8n de producción actual | **API de Anthropic con clave de la Consola** (facturación por consumo), nunca el token de Max |
| 3. Servidor Mi Futuro | Conector local de solo lectura (consultas con nombre, `conectores/siesa/`) | Exponer la BD; escribir; alojar lógica de otros clientes | Ninguna (no necesita IA) |

Reglas:
1. **Quien ejecuta un cambio real verifica la aprobación** (ADR 0007) justo antes de actuar: cliente + acción + hash + un solo uso. El computador de Henry no es ejecutor de producción.
2. **Conexión 2 ↔ 3**: el conector de Mi Futuro **inicia** la conexión hacia afuera (sin puertos entrantes), con TLS y credencial propia del cliente; devuelve solo resultados de consultas permitidas.
3. **Aislamiento del entorno 2** frente al n8n actual: decisión pendiente tras revisar recursos del VPS (`conectores/n8n/propuesta-entorno-pruebas.md`, opciones B/C).
4. **IA en automatizaciones**: clave de API propia del entorno de operación, con límite de gasto y espacio de trabajo separado; el modelo se elige con `docs/propuestas/modelos-por-tarea.md`.
