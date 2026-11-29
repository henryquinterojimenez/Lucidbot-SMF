# Trasnochón: flujos de LucidBot (prueba construida + guía para producción)

Fecha: 2026-11-29, entre las 01:28 y las 01:51 (hora de Bogotá, Get-Date). Ruta C, nivel 2. Claude construyó en la carpeta de pruebas; lo de producción lo hace Henry con esta guía.

## 1. Lo construido en la carpeta de pruebas `PRUEBAS-BVA-2026-11` (855269)

Los cuatro flujos están **apagados** (Estado y Bandeja; comprobado tras recargar). Nacieron encendidos y se apagaron a los pocos minutos de crearlos; no tienen disparador, así que ningún cliente pudo entrar.

| Flujo | Id | Contenido |
|---|---|---|
| `PRUEBA-TSN-ENVIO` | 1795934873542 | Mensaje con el cuerpo de la plantilla y tres botones: «Ahí estaré» → flujo A, «Ver condiciones» → B, «No recibir promos» → C. En producción este mensaje lo reemplaza la plantilla |
| `PRUEBA-TSN-A-AHI-ESTARE` | 1795934789487 | Etiqueta de confirmación y fecha de respuesta = ahora → Mensaje 1 con tres botones (Mercado completo / Carnes y fruver / Aseo y panadería) → cada uno guarda el interés → Mensaje 2 con los topes |
| `PRUEBA-TSN-B-VER-CONDICIONES` | 1795934827501 | Etiqueta «vio condiciones» → mensaje de condiciones con dos botones: «Ahí estaré» abre el flujo A; «Cómo llegar» muestra la dirección |
| `PRUEBA-TSN-C-NO-RECIBIR-PROMOS` | 1795934622904 | Etiqueta de baja → «Listo. No te enviaremos más promociones. ✅ …» |

Los textos son los de la sección 5 del prompt, en formato de WhatsApp.

**Sustitutos de prueba.** Las etiquetas y campos nuevos no se pueden crear en nivel 2: no están declarados como recursos de prueba en `politica.json`. En la prueba se usan los ya declarados:

| En producción | En la prueba |
|---|---|
| etiqueta `trasnochon_sn_confirma` | `PRUEBA_BVA_pedido_solicitado` |
| etiqueta `trasnochon_sn_condiciones` | `PRUEBA_BVA_revisar_mensaje` |
| etiqueta `no_promociones` | `PRUEBA_BVA_no_contactar` |
| campo `trasnochon_interes` (texto) | `PRUEBA_BVA_permiso_origen` |
| campo `trasnochon_respuesta_at` (fecha y hora) | `PRUEBA_BVA_permiso_fecha` («Asignar … a Ahora») |
| etiqueta `optin_promociones` | `PRUEBA_BVA_atendido` |
| campo `optin_promociones_at` (fecha y hora) | `PRUEBA_BVA_fecha_ultimo_aviso` («Asignar … a Ahora») |

**Cambios de la versión 2 (2026-11-29, ~02:18, comprobados tras recargar; los 41 flujos de la carpeta siguen apagados):**
- **A:** Mensaje 1 con `📍 *Nueva sede Sierra Nevada*`. Después del Mensaje 2 va el **Mensaje 3 (opt-in)** «Una última cosa: ¿Quieres recibir las promociones de *Mi Futuro* por este WhatsApp?», con dos botones:
  - «Sí, quiero» → etiqueta opt-in + fecha = Ahora → «¡Listo! Te avisaremos de nuestras promociones. ✅»
  - «No, gracias» → etiqueta de baja (`PRUEBA_BVA_no_contactar`, la misma que C) → «Entendido, no te enviaremos promociones.»
- **ENVÍO:** línea de la sede = `📍 *Nueva sede Sierra Nevada*`, igual que la plantilla.
- **B:** se quitó «Te dejo el documento completo 👇» mientras no exista el PDF corregido. Cuando exista, se vuelve a poner esa línea y el paso Archivo.

**Falta en la prueba** (pendiente de datos):
- `[DIRECCIÓN]`: el texto está, pero falta la dirección.
- Pin de ubicación.
- PDF de condiciones (versión corregida).
- La imagen del flyer en ENVÍO, porque en producción va en la plantilla.

**Sin probar con mensajes.** No se envió nada: es domingo de madrugada y no se pidió. La prueba O0 con su número es la Fase 7.

## 2. Guía para producción (Henry)

Orden recomendado: etiquetas y campos → flujos C, A y B → flujo de envío cuando la plantilla esté aprobada.

### 2.1 Etiquetas (Contactos → Etiquetas, en la raíz, no en la carpeta de pruebas)
Crear: `trasnochon_sn_confirma`, `trasnochon_sn_condiciones`, `no_promociones` y `optin_promociones`. Las dos últimas son permanentes y sirven para toda campaña futura.

### 2.2 Campos personalizados (Campos Personalizados, en la raíz)
- `trasnochon_interes`: tipo **Texto**.
- `trasnochon_respuesta_at`: tipo **Fecha y hora**.
- `optin_promociones_at`: tipo **Fecha y hora**.

### 2.3 Flujos C, A y B (copiar los de prueba)
Para cada uno, en el orden C → A → B:

1. En la carpeta de pruebas, menú «⋯» de la fila → **«Duplicar»**.
2. **Renombrar** la copia:
   - C → `[CAMPAÑA] Trasnochón SN · C No recibir promos`
   - A → `[CAMPAÑA] Trasnochón SN · A Ahí estaré`
   - B → `[CAMPAÑA] Trasnochón SN · B Ver condiciones`

   Muévala a una carpeta `[CAMPAÑA] Trasnochón SN` (créela si no existe).
3. En el editor, cambie cada sustituto por el recurso real (tabla del §1):
   - **C**: «Añadir Etiqueta» → `no_promociones`.
   - **A**:
     - «Añadir Etiqueta» → `trasnochon_sn_confirma`.
     - «Establecer campo» de la fecha → `trasnochon_respuesta_at` = «Ahora».
     - En los tres pasos «Interés · …», el campo → `trasnochon_interes`.
     - «Opt-in · sí»: etiqueta → `optin_promociones`; campo de fecha → `optin_promociones_at` = «Ahora».
     - «Opt-in · no»: etiqueta → `no_promociones`.
   - **B**:
     - «Añadir Etiqueta» → `trasnochon_sn_condiciones`.
     - En «Ir al flujo A», el flujo → `[CAMPAÑA] Trasnochón SN · A Ahí estaré`, no el de prueba.
4. Reemplace `[DIRECCIÓN]` en A (Mensaje 1) y en B (Cómo llegar) por la dirección real.
5. Solo en B: después del mensaje de condiciones, añada un paso **Archivo** con el PDF corregido. **No use** la URL actual (`https://mifuturo.com.co/politicas/Propuesta_Trasnchon_MiFuturo%20Sierra%20Nevada.pdf`): es idéntica al archivo local, dice «6:00 P. M. A 10:00 P. M.» en la página 5 y «MADRUGÓN DE APERTURA» en la página 2. Cuando Mi Futuro suba la versión nueva, Claude comprueba antes de usarla que todas las páginas digan 5:00 p. m. a 10:00 p. m. y que no aparezcan «6:00» ni «Madrugón».
6. Si tiene la ubicación, añada en A (después del Mensaje 2) y en B (Cómo llegar) un contenido **«Ubicación»** con el pin.
7. **Publicar**. En la lista: **Estado encendido** (si está apagado, «Iniciar Flujo» no lo ejecuta) y **Bandeja apagada**, para que no aparezca en «Enviar Flujo» de las asesoras.

> Si «Duplicar» no copia bien algún paso, los cuatro flujos de prueba sirven de plano: mismo orden, mismos textos y mismos botones.

### 2.4 Flujo de envío (cuando la plantilla esté APPROVED)
1. Crear `[CAMPAÑA] Trasnochón SN · Envío` en la misma carpeta.
2. En el paso inicial «Enviar mensaje», añadir contenido **WhatsApp → «Plantilla de Mensaje»** y elegir `trasnochon_sierra_nevada_30nov`. Si no aparece, Ajustes → Canales → WhatsApp → Plantillas → «Sincronizar».
3. Cada botón de la plantilla debe mostrar su salida (rama). Conectar cada una a un paso de **Acciones → «Iniciar Flujo»**:
   - «Ahí estaré» → flujo A
   - «Ver condiciones» → flujo B
   - «No recibir promos» → flujo C

   **Por comprobar:** cómo dibuja el editor las salidas de los botones de la plantilla. Avíseme cuando esté aprobada y lo reviso en lectura.
4. Publicar. Estado encendido y Bandeja apagada.
5. Ese flujo es el que se elige en «Mensajes masivos → WhatsApp → Plantilla de Mensaje → Mensaje a enviar».

### 2.5 Opcionales
- **Ahorro en la ventana de 24 h** (curso, H-9509022): antes de la plantilla, una condición «Interactuado en las últimas 24h». Si es sí, se envía el mensaje normal (como `PRUEBA-TSN-ENVIO`), que no se cobra como plantilla. Si es no, la plantilla. Solo vale la pena si muchos destinatarios escribieron hoy; con S1 = 280, el ahorro es pequeño.
- **Secuencias**: la cuenta tiene 2. Si alguna está activa, añada en C la acción de **desuscribir de la secuencia**.

## 3. Riesgos por comprobar en la O0 (Fase 7)
1. Que el toque de un botón lo atienda la rama de la plantilla y no además el flujo principal del bot («Inicial»). Con su número de prueba se ve enseguida.
2. Que el campo de fecha «Ahora» se guarde con la hora correcta.
3. Que la etiqueta `no_promociones` quede puesta y que la difusión la pueda excluir.
