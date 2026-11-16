# VARIABLES – Auditoría trimestral de Mi Futuro (2026-11)

Especificación: `docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md` §1. Diligenciado el 2026-11-15 solo con lo que ya consta en `clientes/mi-futuro/`. Para F0 **no se leyó el panel ni la API**. Lo no comprobado va como `POR VERIFICAR`.

| Variable | Valor | Fuente / estado |
|---|---|---|
| `{{CARPETA}}` | `mi-futuro` | — |
| `{{CLIENTE}}` | Supermercado Mi Futuro. Razón social y NIT: `POR VERIFICAR` | `perfil.md` |
| `{{CLIENTE_CORTO}}` | `MF` | propuesto |
| `{{SECTOR}}` | Comercio (supermercado con varias sedes) | `perfil.md`, auditoría técnica del 2026-10-30 |
| `{{ACCOUNT_ID}}` | `1207246` | decisión 0017; Reportes leído el 2026-11-08 |
| `{{URL_PANEL}}` | `https://panel.lucidbot.co/en/inbox?acc=1207246` | derivada |
| `{{CANALES}}` | WhatsApp (6.331 contactos), Messenger (239), Instagram (171) y Webchat (1), en todo el historial. Estado de conexión de cada canal: `POR VERIFICAR` | Reportes, exportación del 2026-11-15 (`evidencia/F0-periodo-2026-11-15.md`) |
| `{{PERIODO}}` | **Propuesto: 2026-08-01 a 2026-10-31**, pendiente de aprobación. Los tres meses tienen actividad; los eventos de asignación, transferencia, archivo y seguimiento existen solo desde el 2026-08-23/24 | `evidencia/F0-periodo-2026-11-15.md` |
| `{{ZONA_HORARIA}}` | `America/Bogota` (en el perfil figura «confirmar») | `perfil.md` |
| `{{HORARIO_ATENCION}}` | Configurado en el flujo «Inicial»: lun-sáb 06:00-16:30; domingos y festivos 06:00-12:30. Horario real con asesores, por sede: `POR VERIFICAR` | `propuestas/2026-10-31-p1-p3-horarios-fuera-horario-respuestas.md` P-1 |
| `{{MOTIVO}}` | Revisión periódica, a pedido de Henry el 2026-11-15 («la auditoría trimestral nueva, como la de Neumocesar») | sesión del 2026-11-15 |
| `{{PROCESOS_CLAVE}}` | Pedidos a domicilio y para recoger; horarios y sedes; atención fuera de horario; paso a asesor. Lista por confirmar con el cliente | `perfil.md`, consolidado de 200 |
| `{{SLA}}` | `POR VERIFICAR` (no consta ninguno) | — |
| `{{DATOS_SENSIBLES}}` | `POR VERIFICAR`. Por sector, no. Las conversaciones llevan direcciones, teléfonos y medios de pago; la pregunta sobre datos sensibles y menores sigue abierta | `tratamiento-datos-pendiente.md` |
| `{{RESPONSABLE}}` | Henry Quintero Jiménez | ADR 0007 |

## Periodo

- Por defecto, los tres últimos meses completos antes de hoy: **agosto, septiembre y octubre de 2026**.
- Lo único que consta: la muestra de 200 conversaciones tiene actividad del 2 al 30 de octubre de 2026 y la cuenta tenía 6.693 contactos el 2026-11-08. Eso **no prueba** que haya conversaciones en agosto y septiembre.
- **Verificado el 2026-11-15** con las exportaciones por día de Reportes («Todo el tiempo»): el historial empieza el 2025-11-20 y hay contactos nuevos y tiempos de respuesta en agosto, septiembre y octubre de 2026. Las series de eventos empiezan el 23-24 de agosto: en agosto cubren 8 o 9 días.
- Falta saber desde qué fecha hay mensajes por contacto: lo dirá la vía B.

## Vía de acceso (§5.1)

| Vía | Estado en este repositorio | Para Mi Futuro |
|---|---|---|
| D. Conector | `herramientas/botops/conector_lucidbot.py`: solo GET de la API documentada. `permitir mi-futuro lectura_datos` → PERMITIDO; token presente y con formato correcto | Sirve para parte de F1. **No da mensajes ni estadísticas** |
| B. Script de consola | `conectores/lucidbot/via-b/`: `prueba_un_contacto.js` y `censo_metadatos.js`. Su README los declara preparados y **sin probar contra la plataforma** | **Propuesta para F2.** La ejecuta Henry en su sesión. Antes, la prueba con un contacto (existe el contacto de prueba) |
| A. Navegador del agente | Claude in Chrome, solo observación y con autorización; Ajustes prohibido | Reportes y exportaciones de volúmenes. No se usa para endpoints internos |
| C. Exportación manual | Botón «Exportar» de cada gráfica de Reportes | Volúmenes por día (contraste) |

Con 6.693 contactos (menos de 20.000) corresponde **censo**, no muestra.

## Tratamiento de datos

- La autorización U20 (`autorizaciones/2026-10-30-u20-henry.md`) cubre hasta 200 conversaciones para la auditoría de octubre. **No cubre** el censo de metadatos de todos los contactos ni una muestra nueva de 385 sesiones.
- Censo (F2): solo canal, dirección, emisor y fecha y hora; contacto y asesor seudonimizados con HMAC-SHA256 antes de salir del navegador; sin texto. Los archivos van a `data/`, fuera de Git.
- La sal del HMAC no está entre las variables esperadas del cliente: la crea Henry en el archivo de variables local. El agente no la ve.
- F3 (leer contenido) tiene su propia puerta de aprobación y no se decide ahora.

## Lo que ya existe y se reutiliza (con su fecha; no sustituye a las fases)

- F1: `auditorias/2026-10-30-auditoria-tecnica.md` y `2026-11-01-lectura-v1-v6.md` (configuración leída entonces).
- F3: las 200 conversaciones de octubre (`2026-10-31-consolidado-200.md`). Selección variada, **no** estratificada ni representativa: sirve de contraste, no de muestra.
