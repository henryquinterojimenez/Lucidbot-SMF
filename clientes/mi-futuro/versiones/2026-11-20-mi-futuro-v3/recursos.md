# Recursos que usan los flujos de «Mi Futuro v3» — lectura del 2026-11-20

Tarea T-20261120-02 · cuenta 1207246 · solo lectura · **observado en la configuración**. No se leyó ningún valor de contactos.

## 1. Funciones de IA (Centro de IA > Herramientas de IA > Funciones de IA; el menú «Disparadores IA» muestra la misma lista)

37 funciones, todas activas. Aquí las 13 que usan los flujos de v3; las 37 están en `centro-ia.md`.

| Función (id) | Descripción («¿Qué hace este disparador?») | Datos que recoge | Flujo que desencadena | Mensaje que emite | La tienen conectada |
|---|---|---|---|---|---|
| ASESOR (159312) | (vacía) | — | FLUJO ASESOR (1778200476008) | `{{Respuesta2}}` | Inicial A, B y C; Division |
| Conectar_Asesor (137685) | «Conecta el usuario al asesor» | — | Espera (1778579967931) | `{{Mensaje}}` | Inicial A; FLUJO INFORMACION |
| VACANTE (155866) | (vacía) | — | FLUJO VACANTES (1778200487658) | — | Inicial A, B y C; Division |
| VENTA (145645) | (vacía) | — | FLUJO VENTAS (1778200461069) | — | Inicial B y C; Division |
| COTIZAR (149643) | (vacía) | — | FLUJO COTIZAR (1778200468055) | — | Inicial B y C; Division |
| Finalizar (999039) | «Este trigger se activa cuando la compra ya ha sido confirmada y el usuario ya no va a interactuar» | — | 0010 --- Finalizacion --- (1729548708809, fuera de v3) | — | Inicial B y C (sus prompts prohíben usarla) |
| DOMI (113845) | «Este flujo se activa cuando el usuario elige domicilio» | — | Main (1770279923989) | — | #3. DOMI O RECOGER |
| RECOGER (164131) | (vacía) | — | Recoger Pedido (1778202303120) | — | #3. DOMI O RECOGER |
| DATAFONO (179160) | (vacía) | — | **ninguno** (valor −1) | — | #4. METODO DE PAGO |
| EFECTIVO (171053) | (vacía) | — | **ninguno** (valor −1) | — | #4. METODO DE PAGO |
| TRANSFERENCIA (179898) | (vacía) | — | **ninguno** (valor −1) | — | #4. METODO DE PAGO |
| GuardarDATOSv3_A (151630) | «Este disparador guarda los datos del usuario.» | `CreatedADDRESS`, `CreatedID`, `CreatedUser` | CreateUserB (1770282177241) | — | CreateUserA (datos completos) |
| GuardarDATOSv3_B (143481) | «Este disparador guarda los datos del usuario.» | `CreatedADDRESS`, `CreatedID` | CreateUserB | — | CreateUserA (solo dirección) |

Interpretación:
- Las funciones que deciden toda la clasificación (ASESOR, VACANTE, VENTA, COTIZAR, RECOGER, DATAFONO…) **no tienen descripción**: el modelo solo dispone del nombre y de lo que diga el prompt.
- DATAFONO, EFECTIVO y TRANSFERENCIA no desencadenan ningún flujo: los flujos «Datafono», «Efectivo» y «Transferencia» (el del QR) existen pero nadie los llama.
- ASESOR emite `{{Respuesta2}}`, un campo que escriben otros flujos (Sedes, Division, FLUJO VENTAS); puede arrastrar un texto viejo. Conectar_Asesor emite `{{Mensaje}}`, que en «Inicial» es lo último que escribió el cliente.

## 2. Agentes del Centro de IA
**Ningún flujo de la carpeta usa un agente del Centro de IA.** Todas las IA de v3 son acciones «OpenAI > Generar texto» dentro de los flujos. Los 8 agentes de la cuenta están en `centro-ia.md`.

## 3. Palabras clave, disparadores y secuencias
| Recurso | Qué hay | ¿Apunta a v3? |
|---|---|---|
| Palabras clave (raíz) | «MifuturoV2» → «Flow: Inicial», **activa** · «NuevoMiFuturo» → «Flow: Inicial», inactiva. Hay dos carpetas, «Lucid Sales (V3 Pro)» y «LucidCalls - LucidSales», que no se abrieron | No consta: la lectura del 2026-11-01 identificó el destino de «MifuturoV2» como «InicialV2» (1752343184637), que no es de v3 (`../../auditorias/2026-11-01-lectura-v1-v6.md:137`). El listado solo muestra el nombre «Inicial» |
| Desencadenadores y acciones | 10 reglas, **todas inactivas**: «a», «CierreObligatorio», «Comprobante revisado - PL LucidSales», «de garantía - PL LucidSales», «Estado de pedido - LucidSales», «Pago anticipado - LucidSales», «Pendiente por confirmar - PL LucidSales», «Reprogramacion - LucidSales», «Subir pedido MasterShop», «Subir pedido PL - LucidSales» (el 2026-10-30 eran 11) | No se abrieron; por nombre, ninguna es de v3 |
| Secuencias | «Mensajes remarketing - LucidSales» (2 mensajes) y «Salir de UpSell - LucidSales» (1) | No se abrieron |
| Enlaces de punto de entrada | ninguno | — |
| Webhooks entrantes | ninguno | — |
| Flujo de respaldo de la cuenta | «Inicial» 1778196538813, según `../../auditorias/2026-10-30-recorrido-y-confirmacion.md:49` | **No se volvió a comprobar** (está en Ajustes > General, donde no se entró) |

## 4. Campos personalizados que leen o escriben los flujos (nombre, tipo; sin valores)
Tipos del panel: 0 = texto, 1 = número, 2 y 3 = fecha / fecha y hora (el panel los numera así; la etiqueta exacta de 2 y 3 no se comprobó).

| Campo (id) | Tipo | Lo escribe | Lo lee |
|---|---|---|---|
| Sede (931967) | texto | Sedes («CEDI» / «Mercado») | Sedes, Division, FLUJO VENTAS, FLUJO COTIZAR, #1, Cierre EXITOSO, Cierre PERDIDO, tarjetas del CRM |
| CEDI (254728), Mercado (844152) | texto | Sedes (rótulo abierto/cerrado con emoji) | Sedes (lista y condiciones) |
| Intentos (40236) | número | Inicial (0, +1) | Inicial |
| Respuesta (442634) | texto | OpenAI de Inicial, CreateUserA, #3, #4 · respuesta del cliente en FLUJO INFORMACION | mensajes `{{Respuesta}}` |
| Mensaje (163632) | texto | respuesta del cliente en Inicial, Division, CreateUserA, #3, #4 · OpenAI de FLUJO INFORMACION | `{{Mensaje}}`; función Conectar_Asesor |
| Respuesta2 (742522) | texto | OpenAI de Sedes, Division, FLUJO VENTAS | `{{Respuesta2}}`; función ASESOR |
| Respuesta Texto (76985) | texto | (nadie en v3) | Inicial, tras el aviso de fuera de horario |
| Tipo_Pedido (818664) | texto | OpenAI clasificador de Division | nadie en v3 |
| Now (205112) | fecha y hora | Inicial, Sedes, #2 | prompts (`{{Now}}`), comentarios del CRM |
| Mensaje 3 (255481) | texto | Sedes (aviso de sede cerrada con horario) | Sedes |
| Direccion Origen (794406) | texto | Sedes | #6 (origen del domicilio) |
| Resumen del pedido (880500) | texto | OpenAI de #1 | comentario del CRM |
| PrecioDomicilio (252073) | texto | #6 (respuesta de Citixen) | nadie en v3 |
| TOTAL PEDIDO (50668) | número | #2 (lo pone en 0) | nadie en v3 |
| INACTIVIDAD (434819) | fecha y hora | Main | nadie en v3 |
| Loader (88860), #Users (300465) | texto, número | Main, CreateUserB | Main, CreateUserB, LoadUser |
| ID CLI (84878) | texto | CreateUserB (`{{CreatedUser}}`: nombre y documento) | CreateUserA, CreateUserB |
| U1/U2/U3 Name, ADDRESS, Data, ID (12 campos) | texto | CreateUserB, Main | Main, LoadUser |
| CreatedUser (40173), CreatedADDRESS (724482), CreatedData (279648), CreatedID (906291) | texto | funciones GuardarDATOSv3_A/_B | CreateUserB, LoadUser |
| LoadedADDRESS (116776), LoadedID (100014) | texto | LoadUser | #6; los limpia Cerrar y Cierre EXITOSO |
| Nombres (118271), TelefonoFix, Documento, Correo, Politicas Vencimiento, Fecha_Nacimiento, Tipo_Compra (813191), Direccion_1, Coordenadas | texto/fecha | Inicial (Hojas de Google «Obtener fila», hoja «Clientes») | #6 (`{{Nombres}}`); `Tipo_Compra` no se usa en v3 |
| Id_CRM | (no localizado en la raíz) | — | títulos de tarjeta en FLUJO VENTAS y COTIZAR |
| Campo del embudo 237069 | (campo de «CRM VENTAS», sin nombre visible) | FLUJO VENTAS, COTIZAR, #1, PEDIDO DIA SIGUIENTE (= `{{Sede}}`) | — |

Variables de sistema usadas: `{{ai.queued.messages}}`, `{{chat_history_large}}`, `{{user_id}}`, `{{first_name}}`, `{{phone}}`, `{{admin_name}}`.

## 5. Campos del bot (9), con su valor
Valores pasados por un filtro de URL, correos, números largos y cadenas largas antes de salir de la página.

| Campo (id) | Tipo | Valor |
|---|---|---|
| Aplicar descuento Landing (925842) | 4 | `0` |
| DefaultType (442029) | texto | `Minorista` |
| Dominio_shopify (262788) | texto | (vacío) |
| **LinkSedes** (232763) | 5 (texto largo) | ver abajo |
| Mastershop_admin_name (448723) | texto | (vacío) |
| Prompt Reconocimiento de imagenes (740347) | 5 | 1.898 caracteres, plantilla genérica de tienda: identifica «producto», «dirección» o «comprobante de pago» en una imagen y devuelve «Quiero información del producto: …», «Necesito garantía sobre: …», «Quiero usar esta dirección …» o «Resumen de pago: …» (fecha, monto, banco, referencia). Ningún flujo de v3 lo usa |
| Tiempo de reintento de llamada (807119) | número | (vacío) |
| Tiempo_entrega_LucidSales (807659) | 5 | `El tiempo estimado de entrega es de 1 a 5 días habiles.` Ningún flujo de v3 lo usa |
| WooCommerce (603933) | texto | (vacío) |

### Valor de `LinkSedes` (literal; 5 enlaces `wa.me` sustituidos por `[URL:wa.me]` porque llevan un número de teléfono)

```
## Sedes Principales

MERCADO
Lunes a sábado: 6:00 AM - 4:30 PM
Domingos y festivos: 6:00 AM - 12:30 PM

CEDI
Lunes a sábado: 6:00 AM - 5:00 PM
Domingos y festivos: 6:00 AM - 1:00 PM

## Otras Sedes

GALERIA
Lunes a sábado: 7:00 AM - 8:00 PM
Domingos y festivos: 8:00 AM - 4:00 PM
LINK_GALERIA= [URL:wa.me]

NEVADA
Todos los dias: 8:00 AM - 8:00 PM 
LINK_NEVADA= [URL:wa.me]

NOVALITO
Lunes a sábado: 7:00 AM - 9:00 PM
Domingos y festivos: 8:00 AM - 9:00 PM
LINK_NOVALITO= [URL:wa.me]

SABANA
Todos los dias: 8:00 AM - 8:00 PM 
LINK_SABANA= [URL:wa.me]

POPULANDIA
Lunes a sábado: 8:00 AM - 9:00 PM
Domingos y festivos: 8:00 AM - 8:00 PM
LINK_POPULANDIA= No tiene atencion por domicilio

ESPERANZA
Todos los dias: 8:00 AM - 9:00 PM 
LINK_ESPERANZA= [URL:wa.me]

DON ALBERTO
Todos los dias: 7:00 AM - 9:00 PM 
LINK_DON_ALBERTO= No tiene atencion por domicilio

MAYALES
Todos los dias: 7:00 AM - 9:00 PM 
LINK_MAYALES= No tiene atencion por domicilio
```

Notas:
- El prompt de «Sedes» pide `{{LinksSedes}}` (con «s»); el campo del bot se llama `LinkSedes`. No se encontró un campo `LinksSedes` en la raíz de campos personalizados. Si no existe, la variable llega vacía a la IA (no comprobado en ejecución).
- `{{LINK_GALERIA}}` y `{{LINK_NEVADA}}` no son campos: son líneas dentro del texto de `LinkSedes`.
- Este campo trae 5 enlaces de WhatsApp de otras sedes con domicilio (Galería, Nevada, Novalito, Sabana y Esperanza) y declara tres sedes sin domicilio: POPULANDIA, DON ALBERTO y MAYALES.

## 6. Etiquetas usadas (solo nombres)
`PruebaLucidSales` · `DesactivarMenu` · `CEDI.SIMPLE` · `MERCADO.SIMPLE` · `CEDI` · `Festivo` · `Desarrollador` · `DOMI` · `RECOGER` · `MenuDirecto` · `Pedido Confirmado`. En «Fin Silencioso» (fuera de v3): `En Ventas`, `Compra realizada`, `FH`.

Ningún flujo de la carpeta **pone** `CEDI.SIMPLE`, `MERCADO.SIMPLE`, `CEDI`, `PruebaLucidSales` ni `Desarrollador`: se asignan a mano o desde fuera de v3. De ellas depende qué IA atiende («Inicial») y a qué equipo se deriva.

## 7. Equipos y reparto (solo nombres de equipo; no se leyeron nombres de personas)
| Equipo (id) | Lo usa |
|---|---|
| 1. PENDIENTE GENERAL (1294) | Espera, Division |
| 1A. PENDIENTE CEDI (1061) | Espera, Division |
| 1B. PENDIENTE MERCADO (1863) | Espera, Division |
| 2. CEDI (1714) | #1 CONFIRMAR PEDIDO; reparto y tarjeta en FLUJO VENTAS y COTIZAR |
| 2. MERCADO (1477) | ídem |
| 3. FINALIZADAS GENERAL (1054), 3A. FINALIZADAS CEDI (1464), 3B. FINALIZADAS MERCADO (1995) | Cierre EXITOSO, Cierre PERDIDO |
| 4. FUERA DE HORARIO (1084) | FLUJO FUERA DE HORARIO |
| Reparto «Round Robin» entre 8 administradores (ids de persona) | FLUJO ASESOR, FLUJO VACANTES, FLUJO FUERA DE HORARIO |

## 8. Embudos del CRM
| Embudo (id) | Etapas usadas (número del panel; nombres no leídos) |
|---|---|
| CRM VENTAS (713045) | 1 (entrada desde #1) · 2 (VENTAS, COTIZAR) · 3 (#1 confirmado) · 5 (#6 domicilio despachado) · 6 (#2 alistando, ganada) · 7 (Cierre EXITOSO, ganada) · 8 (Cierre PERDIDO, perdida) · 10 (#6 listo para recoger) · 11 (PEDIDO DIA SIGUIENTE) |
| CRM OTRO (207329) | 2 («Vacante») · 5 («Asesor») · 7 («Asesor», perdida, fuera de horario) · 1 (origen del traslado en #1) |

## 9. Integraciones que tocan los flujos
| Integración | Dónde | Qué se registró |
|---|---|---|
| Hojas de Google | Inicial («Obtener fila») y Sedes («Actualizar fila») | Hoja «Clientes», búsqueda por `{{user_id}}`. Ids de la hoja no copiados aquí |
| Solicitud externa | #6. PEDIDO LISTO PARA ENTREGA | POST · host `apidelivery.citixen.com.co` · pide un domiciliario y devuelve el costo. **Tiene una cabecera de autorización con un secreto escrito en el nodo: no se copió** |
| OpenAI («Generar texto») | 13 acciones en 9 flujos | modelos gpt-5.4-mini (9), gpt-5-mini (3), gpt-4.1-mini (1); ver `inventario.md` y las fichas |
| Almacén de archivos | Transferencia | una imagen (host `cdnj1.com`), supuesto QR de pago; no se abrió |
