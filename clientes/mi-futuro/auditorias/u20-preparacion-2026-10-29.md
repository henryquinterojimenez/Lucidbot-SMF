# U20: preparación de la auditoría real de Mi Futuro, con la evidencia que falta

> **Actualización 2026-10-30**: los puntos (a) y (b) de la §1 quedan **sustituidos** por la autorización escrita de Henry en la sesión, que se identifica como administrador de Mi Futuro (`../autorizaciones/2026-10-30-u20-henry.md`). Henry pidió no exigir carta. La condición de la §2 sobre el respaldo de P24 quedó resuelta por **H23, opción A** (2026-10-30): guardar la muestra solo en este equipo, sin esperar a P24.

**Fecha**: 2026-10-29 · **Tarea**: T-20261029-04 · **Cliente**: mi-futuro · **Estado**: preparado. **La auditoría real no ha empezado.**

**Constancia**:
- El 2026-10-28 el hook bloqueó el registro de esta tarea, porque su texto citaba la carpeta protegida del cliente. El bloqueo fue correcto y el error fue de la sesión; no se reformuló por otra vía.
- El 2026-10-29 Henry autorizó registrarla de nuevo (H18) con otra descripción.
- Esa autorización permite preparar el pendiente. No permite acceder a datos privados ni sustituye la autorización del responsable de Mi Futuro.
- Para preparar este documento no se leyeron conversaciones reales ni la carpeta privada, y no se volvió a pedir el token.

**Base reutilizada (no se repite aquí)**:
- `clientes/mi-futuro/u20-mensaje-responsable-2026-10-27.md`: mensaje para el responsable, todavía **no enviado**.
- `clientes/mi-futuro/tratamiento-datos-pendiente.md`: lista de comprobación.
- `clientes/mi-futuro/propuestas/2026-10-25-muestra-real-procedimiento.md`: extracción, minimización y guía de la auditoría.
- `clientes/mi-futuro/propuestas/2026-10-25-credenciales-y-plan-lectura.md`.

---

## Bloque único para Henry

**1. Evidencia que falta, en orden**

| # | Evidencia | Quién la da | Estado hoy |
|---|---|---|---|
| a | Respuesta **escrita** del responsable del tratamiento de Mi Futuro, con nombre, cargo y fecha, a los dos puntos del mensaje del 2026-10-27: (1) acceso a hasta 30 conversaciones cerradas para auditar atención y ventas; (2) análisis de la muestra minimizada con Anthropic (EE. UU.) | El responsable, a petición de Henry | El mensaje está redactado, pero no consta que se haya enviado ni respondido |
| b | Dónde queda guardado ese escrito (correo o documento). U20 se registra con esa ubicación, no con una frase del chat | Henry | Pendiente |
| c | Si solo autoriza el punto 1: la muestra se extrae y se minimiza en local, a mano, y **el agente no la lee** | — | Regla ya escrita |
| d | Lista de bots, canales y números (U3), para repartir la muestra entre canales. `bots.json` está vacío | Henry | Pendiente. No bloquea la muestra, pero sin ella no se puede comprobar la mezcla de canales |

Los demás puntos de la lista (documentos, encargados, RNBD, conservación, eliminación, U10) **no bloquean esta auditoría concreta**. Se piden con el mismo mensaje y quedan abiertos.

**2. Cómo obtener la muestra (cuando a y b existan)**
- Henry la copia **a mano** desde la bandeja (Inbox) del panel, siguiendo §2 de `2026-10-25-muestra-real-procedimiento.md`:
  - hasta 30 conversaciones ya leídas y cerradas, de las últimas 2 a 4 semanas;
  - unas 10 con intención de compra o pedido, unas 10 en las que intervino un asesor o el cliente pidió a una persona, y unas 10 al azar;
  - sin datos de salud ni de menores.
- La guarda en la carpeta privada del cliente, que Git excluye, **solo cuando el respaldo cifrado de P24 esté listo**: hoy el procedimiento está probado con simulaciones y no se ha aplicado a ningún respaldo real.
- La lectura del historial por la API **no aparece en la especificación** (pregunta abierta en `conocimiento/lucidbot/api-swagger.md`), y la captura por un flujo hacia n8n cambiaría producción. Por eso hoy la vía propuesta es la copia manual. **U4** (cómo obtener las conversaciones) sigue siendo una decisión abierta de Henry, y esto es una propuesta para ella.

**3. Lecturas propuestas**
- **Para la muestra: ninguna lectura de API.** Es copia manual.
- **Opcionales, solo para contexto y U3.** Cada una necesita su autorización U2 antes de ejecutarse, de una en una, por `conector_lucidbot.py` (solo GET). Ninguna devuelve conversaciones:
  1. `GET /agents/` (nombres de los agentes de IA). La especificación no declara el prompt, pero podría devolverlo (pregunta abierta 3 de api-swagger). `created_by` identifica a un administrador, así que no se copia a informes;
  2. `GET /accounts/flows` (solo id y nombre de los flujos);
  3. `GET /accounts/tags` (etiquetas, para el campo `etiquetas` de la plantilla).
- **No se proponen** `GET /contacts/…` ni `GET /pipelines/…/opportunities`: devuelven datos de clientes y quedan bajo U20.

**4. Revisión humana antes de cualquier análisis**
1. Henry ejecuta en su terminal la minimización local sin IA (`preparar_muestra.py`, §3 del procedimiento). Solo imprime recuentos.
2. Henry revisa **toda** la muestra minimizada, mensaje por mensaje. La lista `revisar` no es exhaustiva.
3. Henry corrige con `[NOMBRE]`, `[DIRECCION]` o `[DATO]` y avisa de que está revisada.
4. Solo entonces, y únicamente si el punto (2) de la respuesta escrita lo autoriza, el agente lee la muestra y aplica la guía de §4 del procedimiento.

**Mientras tanto**: solo datos sintéticos. No se lee ninguna conversación real.
