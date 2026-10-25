# Formato de exportación de conversaciones (P6) — `botops-conversaciones-v1`

**Fecha**: 2026-10-24 · **Tarea**: T-20261024-50 · **Validador**: `herramientas/botops/formato_conversaciones.py` · **Ejemplo sintético**: `pruebas/datos-sinteticos/exportacion-ejemplo.json`

Sirve para que la primera muestra real llegue en un formato que la auditoría (`auditar-conversaciones`) pueda leer sin ajustes. **No se reciben ni procesan conversaciones reales hasta resolver U1-U4 y U20.** Hasta entonces, el formato solo se usa con datos sintéticos.

## Principios
- **Mínimo necesario**: no hacen falta nombres, teléfonos, correos ni documentos de identidad. El contacto se identifica con un **seudónimo estable** asignado en la exportación, como `c-0001`.
- **Los adjuntos van por referencia** (tipo, nombre o identificador y tamaño), nunca como archivo.
- **La redacción automática no garantiza anonimización.** `redactar()` cubre claves, correos y teléfonos, pero no nombres propios, direcciones ni datos escritos de forma irregular. Hay una limitación conocida: un número pegado a `$`, `COP` o `pesos` se conserva como importe. No es un riesgo aceptado para datos reales, así que una muestra real necesita revisión humana antes de su uso (U20).
- **La procedencia y las limitaciones de la exportación forman parte del archivo**, no de un correo aparte.

## Estructura
```json
{
  "formato": "botops-conversaciones-v1",
  "exportacion": { ... },
  "conversaciones": [ { ..., "mensajes": [ { ... } ] } ]
}
```

### `exportacion` (obligatoria)
| Campo | Oblig. | Descripción |
|---|---|---|
| `cliente` | sí | id del cliente en `clientes/` (p. ej. `mi-futuro`) |
| `origen` | sí | `panel-lucidbot` · `flujo-n8n` · `api` · `sintetico` · `otro` |
| `generado` | sí | fecha y hora de la exportación, ISO 8601 **con zona** (`2026-10-24T09:00:00-05:00`) |
| `zona_horaria` | sí | zona del cliente según su perfil (p. ej. `America/Bogota`) |
| `periodo` | sí | `{"desde": "AAAA-MM-DD", "hasta": "AAAA-MM-DD"}` |
| `sintetico` | sí | `true` si son datos inventados |
| `procedencia` | sí | quién exportó, cómo y con qué filtro (texto) |
| `limitaciones` | no | lista: p. ej. «sin mensajes de plantillas», «audios sin transcripción», «exportación truncada a 500» |
| `seudonimizacion` | no | cómo se asignaron los seudónimos (sin la tabla de correspondencia, que queda en `clientes/<id>/privado/`) |

### `conversaciones[]`
| Campo | Oblig. | Descripción |
|---|---|---|
| `id_conversacion` | sí | único en el archivo |
| `canal` | sí | `whatsapp` · `instagram` · `messenger` · `web` · `telegram` · `otro` |
| `contacto` | sí | seudónimo estable con forma fija: prefijo de 1 a 6 letras minúsculas, guion y número de hasta 8 dígitos (`c-0001`, `lb-12345678`). Un teléfono, que necesita 10 dígitos o más, no cabe, y tampoco un nombre. El validador rechaza cualquier otra forma. No usar el identificador de WhatsApp como seudónimo |
| `etiquetas` | no | etiquetas del CRM tal como las exporta la plataforma |
| `oportunidad` | no | lo que declare la plataforma o el CRM: `interes` · `pedido_solicitado` · `compra_verificada` |
| `evidencia_compra` | si `oportunidad` = `compra_verificada` | referencia verificable en el sistema de ventas con forma `sistema:campo=valor` (p. ej. `siesa:pedido=<n>`). Sin ella, el validador lo rechaza: un «compré» en el chat **no** es una compra verificada (`docs/modelo-comercial.md`) |
| `mensajes` | sí | lista con al menos un mensaje |

### `mensajes[]`
| Campo | Oblig. | Descripción |
|---|---|---|
| `id_mensaje` | sí | único dentro de la conversación |
| `fecha` | sí | ISO 8601 **con zona**. Si la exportación no la trae, la conversación no es válida |
| `emisor` | sí | `contacto` · `bot` · `humano` (asesor) · `sistema` (eventos) |
| `tipo` | no (por defecto `texto`) | `texto` · `audio` · `imagen` · `video` · `archivo` · `plantilla` · `ubicacion` · `evento` · `otro` (sticker, respuesta de botón…) |
| `texto` | si `tipo` = `texto` | contenido; `null` si el mensaje no tiene texto |
| `adjunto` | si `tipo` es de medio | solo `{"tipo", "referencia", "tamano_bytes"?}` con una referencia no vacía; cualquier otro campo, como el contenido codificado, es un error |
| `origen_respuesta` | no | para mensajes del bot: `ia` · `flujo` · `plantilla` · `desconocido`. Es clave para las preguntas H1 y H8 de la auditoría |

## Reglas del validador
- **Errores (el archivo no se usa)**: exportación con `sintetico` distinto de `true` (datos reales), salvo que el código se llame con `permitir_reales=True`, cosa que solo se hará cuando se resuelvan U1-U4 y U20; `periodo` inválido o con desde > hasta; `mensajes` vacío, nulo o que no sea lista; conversación o mensaje que no sea un objeto; falta un campo obligatorio; formato o versión distintos; `fecha` sin zona horaria; valor fuera de lista; `compra_verificada` sin `evidencia_compra`; `id_conversacion` repetido; un contacto con forma de teléfono o correo.
- **Avisos (se usa, pero se informa)**: `id_mensaje` repetido en una conversación (se descarta el duplicado idéntico; si el contenido es distinto, es error); mensajes desordenados (se ordenan por `fecha` y se avisa); conversación sin mensajes del contacto; texto vacío en un mensaje de tipo `texto`; `sintetico: false` con `origen: sintetico`.
- **Normalización para la auditoría**: `normalizar()` devuelve las conversaciones ordenadas y sin duplicados idénticos, con la forma de los datos sintéticos (`id`, `canal`, `contacto`, `mensajes[de, texto, t]`) más lo que la auditoría necesita: `cliente`, `oportunidad`, `evidencia_compra`, `etiquetas` y, por mensaje, `id`, `tipo` y `origen_respuesta`. Las plantillas y los eventos conservan su texto; los medios se representan como `[tipo: referencia]`.

## Cómo obtenerla (pendiente de U4)
- La vía concreta, por exportación del panel o por un flujo hacia n8n, la decide U4.
- La API documentada **no** permite leer el historial de mensajes (`conocimiento/lucidbot/api-swagger.md`).
- Cualquier vía necesita U1-U2 para acceder y U20 para tratar los datos.
