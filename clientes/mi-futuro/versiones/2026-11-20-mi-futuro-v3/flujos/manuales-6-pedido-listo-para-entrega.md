# Flujo «#6. PEDIDO LISTO PARA ENTREGA» (Mi Futuro v3 / MANUALES)

- **Id**: 1778197660550 · **Estado**: activo · **Bandeja de entrada**: sí · **Modificado**: 2026-05-21 · **Nodos**: 8
- **Lo inicia**: «#5. TRANSFERENCIA CONFIRMADA -- SOLO DOMI» y un asesor desde la bandeja. · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1778203557751) — primero | Condición, 2 ramas | etiqueta `DOMI` · etiqueta `RECOGER` | DOMI → solicitud externa · RECOGER → Send Message #1 · ninguna → paso 177820365400, **que no existe** |
| Send Message #2 (177820358019) | **Solicitud externa** | Método **POST** · host `apidelivery.citixen.com.co` · sirve para **pedir un domiciliario a un servicio externo (Citixen)** y recibir el costo: guarda `calculated_cost` en el campo `PrecioDomicilio`. Envía en el cuerpo: `{{first_name}}`, `{{phone}}`, origen = `{{Direccion Origen}}` con coordenadas fijas, descripción «Recoger pedido para {{first_name}}, telefono {{phone}}», destino = `{{LoadedADDRESS}}` sin coordenadas. **Lleva una cabecera de autorización con un secreto: no se registró** (ruta, cabeceras y valor omitidos) | Éxito → Enviar mensaje #1 · Fallo → Actions #2 |
| Actions #2 (177820358020) | Acciones | Nota interna en la bandeja: «Falla en API CITIXEN, notificar a desarrolladores y realizar pedido del domicilio manual.» | → Actions #1 |
| Enviar mensaje #1 (177820358021) | Mensaje | «Uno de nuestros domiciliarios ya salió con tu mercado desde la sede.⏎⏎📍 Estará llegando pronto a la dirección que nos diste.» | → Actions #1 |
| Actions #1 (177820358022) | Acciones | Transferir a humano (notifica) | → Actions #3 (…809340) |
| Actions #3 (1778204809340) | Acciones | Pipelines: mover a etapa 5 de «CRM VENTAS» | — |
| Send Message #1 (177820365401) | Mensaje | «🛍️ ¡{{Nombres}}!⏎Tu pedido ya está listo para recoger 😊⏎⏎Puedes acercarte a la sede para entregartelo. Estaremos atentos.» | → Actions #3 (…796914) |
| Actions #3 (1778204796914) | Acciones | Pipelines: mover a etapa 10 de «CRM VENTAS» | — |

## Observaciones (interpretación)
- **El domicilio lo hace un tercero (Citixen)** llamado por API desde LucidBot; no pasa por n8n. Se le envían nombre y teléfono del cliente y la dirección de entrega: es una cesión de datos personales a un proveedor que debe constar en el tratamiento de datos.
- El campo `PrecioDomicilio` recibe el costo calculado, pero **ningún mensaje se lo comunica al cliente** ni se suma a `TOTAL PEDIDO`.
- El mensaje «ya salió» se envía al aceptar el servicio la solicitud, no cuando el domiciliario sale realmente.
- **Secreto en la configuración**: la cabecera de autorización está escrita en el nodo (no en una integración). Cualquiera con acceso de edición al flujo la ve. Se reporta sin el valor.
