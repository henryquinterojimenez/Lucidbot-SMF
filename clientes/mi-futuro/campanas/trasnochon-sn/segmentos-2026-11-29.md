# Trasnochón: segmentos y etiquetas de consentimiento (2026-11-29, entre las 01:28 y las 01:51, hora de Bogotá)

Fuente: contador «Receptores» del formulario de difusión (WhatsApp → Plantilla de Mensaje), con filtros de prueba. El formulario se canceló siempre, sin enviar; la cuenta sigue con 18 difusiones. El origen de las etiquetas sale de leer los 208 flujos con la función de lectura del editor (`op: flows, get`), sin abrir ni guardar ninguno.

## 1. Conteos por última interacción

Filtro: «Última interacción (hace unos minutos)» con «Mayor que» y «Menor o Igual A». «En el Intervalo» no filtra en el contador: devuelve el total.

| Tramo | Sin exclusión | Excluyendo «Retransmisiones falló» (cualquiera de las 16 difusiones) |
|---|---|---|
| ≤ 30 días (≤ 43.200 min) | 333 | **280** |
| 31-90 días | 451 | **394** |
| 91-365 días | 2.794 | **1.794** |
| > 365 días | 2.607 | **974** |
| **Total** | **6.185** | **3.442** |

- Los tramos suman exacto: todos los contactos tienen fecha de última interacción.
- La cuenta tiene 6.827 contactos, pero el contador de WhatsApp parte de 6.185. Los 642 restantes no entran en una difusión de WhatsApp.
- **2.743 contactos fallaron en alguna difusión anterior.** Es la exclusión más útil: son números que Meta ya rechazó.

## 2. Exclusiones del punto 4c

| Exclusión | Resultado |
|---|---|
| Bloqueados («Blocked = Sí») | **0 contactos**. El filtro funciona, pero no hay a quién excluir |
| «Error en el último mensaje enviado» | **El contador no lo calcula**: con «Sí» o «No» muestra «Receptores: null». No se sabe si la difusión lo aplicaría bien. Recomiendo no usarlo y usar en su lugar «Retransmisiones falló No Es» con las 16 difusiones marcadas |
| «Suscrito al bot = No» | 0 |

## 3. Etiquetas y campos que parecían consentimiento

| Nombre | Contactos | Qué flujo lo asigna | Qué ve el cliente | ¿Sirve como opt-in a promociones? |
|---|---|---|---|---|
| `PoliticasAceptadas` (etiqueta) | 0 | Ningún flujo leído la pone. «CIERRE DE CONVERSACION» y «No_USAR_EliminarCliente_Conversacion» la **quitan** | — | No |
| `Aceptadas` (etiqueta) | 0 | Igual que la anterior | — | No |
| `Marketing0` (etiqueta) | 3 | **Ningún flujo leído la usa** | — | No se sabe |
| `Marketing0001` | 315 | Ningún flujo leído | — | No se sabe |
| `Marketing1` | 818 | Ningún flujo leído | — | No se sabe |
| `Marketing2` | 196 | Ningún flujo leído | — | No se sabe |
| `Marketing3` | 49 | Ningún flujo leído | — | No se sabe |
| `Aceptacion politicas` (campo) | 83 | «001_Mensaje Inicial», «002_Bienvenido» y «Registro»: lo leen o lo escriben en la hoja de Google «Clientes» | Aviso de tratamiento de datos (abajo) | **No**: es aceptación de la política de datos, no de promociones |
| `Promociones` (campo) | 82 | «002_Bienvenido»: lo **lee** de la pestaña «Promociones» de una hoja de Google | Nada: guarda el texto de la promoción vigente | **No**: es contenido, no permiso |
| `Suscrito` (campo) | 32 | «002_Bienvenido» y «Bienvenido»: lo leen de la hoja «Clientes» (registro por documento) | — | No como opt-in de marketing |
| `Fecha_Suscripcion` (campo) | 36 | «002_Bienvenido», «Bienvenido» y «011_Suscripcion Lista» (hoja «Clientes») | — | No |

Texto del aviso de datos («001_Mensaje Inicial», paso «Send Message #9»):

> 👋 ¡Hola! Gracias por escribirnos. 📄 Antes de continuar, te informamos que al usar este chat aceptas nuestra política de tratamiento de datos personales. 🔗 Puedes consultarla aquí: https://politicas.mifuturo.com.co/politicas_datos.pdf 🔒 Tu información está protegida y se usa únicamente para atender tu solicitud de forma segura y confidencial.

Conclusión: **no hay en la cuenta un opt-in explícito a promociones (S0 vacío).** Las etiquetas `Marketing*` no las pone ningún flujo legible. Pueden venir de una importación, de difusiones o de la API. Su significado solo lo puede confirmar quien las creó.

Flujos que no se pudieron leer (la lectura devuelve ERROR): «SYSTEM - List of frequently asked questions», «-- PEDIDO LISTO --», «-- SOLICITUD DOCUMENTO --», «#0. SOY TU ASESOR», «CIERRE SILENCIOSO», «Espera Asesor», «Flujo Post Venta», «Mi Futuro V2», «Mi Futuro V3», «Prueba Lista dinamica» y «Sedes». En ellos no se puede descartar que aparezcan las etiquetas `Marketing*`.

## 4. Lectura para el plan de oleadas (Fase 2; los tamaños se fijan con el límite del número)

| Segmento | Con exclusión de fallidos |
|---|---|
| S1 (≤ 30 d) | 280 |
| S2 (31-90 d) | 394 |
| S3 (91-365 d) | 1.794 |
| S4 (> 365 d, excluido por defecto) | 974 |
| **Alcanzable S1+S2+S3** | **2.468** |

Para armar cada oleada en la difusión no hace falta escribir etiquetas en los contactos:
- «Retransmisiones falló» **No Es** (marcar las 16) +
- «Última interacción (hace unos minutos)» con «Mayor que» y «Menor o Igual A» +
- desde la segunda oleada, «Retransmisiones enviada» **No Es** la difusión del Trasnochón, para no repetir a nadie.
