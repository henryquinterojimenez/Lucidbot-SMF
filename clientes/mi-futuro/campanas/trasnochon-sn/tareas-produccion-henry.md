# Trasnochón: tareas de producción de Henry (en orden)

Actualizada con la versión 2 del prompt (2026-11-29, 02:15).

Tiempos estimados para una persona que ya conoce el panel. El detalle de cada paso está en la guía que se indica.

| # | Tarea | Guía | Tiempo | Depende de |
|---|---|---|---|---|
| 1 | Crear la plantilla `trasnochon_sierra_nevada_30nov` (con `📍 *Nueva sede Sierra Nevada*`) y enviarla a Meta | `guia-plantilla-trasnochon.md` | 10 min (+ aprobación de Meta: suele ser de minutos, puede tardar horas) | Hora confirmada |
| 2 | Enviar el correo de autorización a Jaime y Mayra y guardar su respuesta en la carpeta | `autorizacion-mifuturo.md` | 5 min | Correos de Jaime y Mayra |
| 3 | Crear las etiquetas `trasnochon_sn_confirma`, `trasnochon_sn_condiciones`, `no_promociones` y **`optin_promociones`** | `LUCIDBOT_FLUJOS.md` §2.1 | 5 min | — |
| 4 | Crear los campos `trasnochon_interes` (Texto), `trasnochon_respuesta_at` (Fecha y hora) y **`optin_promociones_at` (Fecha y hora)** | §2.2 | 5 min | — |
| 5 | Duplicar los flujos de prueba C, A y B, renombrarlos y moverlos a `[CAMPAÑA] Trasnochón SN` | §2.3, pasos 1-2 | 10 min | — |
| 6 | Cambiar los sustitutos por los recursos reales: C (1 cambio), A (7 cambios, incluido el opt-in), B (2 cambios, incluido «Ir al flujo A») | §2.3, paso 3 | 20 min | 3, 4, 5 |
| 7 | Poner la dirección de Sierra Nevada en A y B, el pin y el PDF corregido en B | §2.3, pasos 4-6 | 10 min | Dirección y PDF corregido (verificado por Claude) |
| 8 | Publicar C, A y B: Estado encendido, Bandeja apagada | §2.3, paso 7 | 5 min | 6 |
| 9 | Agregar SIERRA NEVADA y la nota del Trasnochón al bot (prompt B, prompt C y `LinkSedes`) y publicar «Inicial» | `sierra-nevada-cambio-bot.md` | 15 min | Dirección; hora confirmada |
| 10 | **Reemplazar el enlace roto de la política de datos** (abajo) | Esta página | 10 min | — |
| 11 | Crear el flujo `[CAMPAÑA] Trasnochón SN · Envío` con la plantilla y conectar sus 3 botones a A, B y C; publicar | §2.4 | 15 min (+10 min de revisión de Claude en lectura) | 1 aprobada, 8 |
| 12 | **Prueba O0**: difusión con la plantilla solo a los números de prueba («Número de Teléfono» Es …), con los filtros comunes | `plan-oleadas.md` | 10 min | 11 |
| 13 | En cada teléfono de prueba, comprobar (Claude revisa en el panel en paralelo): | — | 25 min | 12 |
| | a) llegan la imagen, el texto, el pie y los 3 botones; | | | |
| | b) «Ahí estaré» → mensaje 1 → elegir interés → topes → pregunta de opt-in; «Sí, quiero» pone `optin_promociones` y `optin_promociones_at`; «No, gracias» pone `no_promociones`; | | | |
| | c) «Ver condiciones» → condiciones (y el PDF si ya existe); «Cómo llegar» → dirección; | | | |
| | d) «No recibir promos» → confirmación y etiqueta `no_promociones`; | | | |
| | e) el flujo principal del bot no responde además a los botones; | | | |
| | f) preguntas a mano (lista en `sierra-nevada-cambio-bot.md`, «Después») | | | |
| 14 | Leer en el WhatsApp Manager la calidad y el límite y pasármelos para elegir la versión de oleadas | `plan-oleadas.md` | 5 min | — |

**Total de trabajo en el panel: ~2 h 30 min**, más la espera de Meta y la respuesta de Mi Futuro.

Sin la autorización escrita de Mi Futuro (paso 2) no se lanza la O1. Para llegar a la O1 del domingo a las 10:30 (versión A del plan), conviene tener del 1 al 13 listos antes de las 10:00.

## Paso 10: enlace roto de la política de datos

El enlace `https://politicas.mifuturo.com.co/politicas_datos.pdf` no abre: el dominio no existe en el DNS público. Aparece **4 veces en 3 flujos** (búsqueda en los 247 flujos de la cuenta el 2026-11-29 a las 02:20; 10 flujos no se pudieron leer):

| Flujo | Id | Paso | Texto actual alrededor del enlace |
|---|---|---|---|
| «Inicial» (no es el de v3) | 1749909683324 | Send Message #1 | «📄 Al usar este canal aceptas nuestra política de datos personales: 🔗 [enlace] 🔒 Tu información…» |
| «PoliticasV2» | 1752338457672 | Send Message #1 | El mismo texto |
| «001_Mensaje Inicial» | 1728576602212 | Send Message #1 | «…política de tratamiento de datos personales. 📄 Puedes consultarla aquí: 🔗 [enlace] 🔒 …» |
| «001_Mensaje Inicial» | 1728576602212 | Send Message #9 | Igual, con «🔗 Puedes consultarla aquí:» |

**Cambio exacto** en los cuatro textos. Solo se reemplaza la dirección; el resto del mensaje se deja igual:

- Quitar: `https://politicas.mifuturo.com.co/politicas_datos.pdf`
- Poner: `https://mifuturo.com.co/politicas/PDP-001-AMN202_v0_politicas%20web.pdf`

Esa URL abre: HTTP 200, PDF de 15 páginas, «PDP – Manual de políticas web», comprobado a las 02:14. Alternativa más corta, también comprobada: `https://mifuturo.com.co/politicas/PDP-017-FT202_v0_-Aviso%20Privacidad%20REYES%20LOPEZ%20SAS.pdf` (aviso de privacidad de una página).

Publicar cada flujo. Después, tocar el enlace desde el teléfono de prueba para comprobar que abre.

Pendientes de datos: hora confirmada, dirección de Sierra Nevada, PDF corregido, números de prueba, correos de Jaime y Mayra, límite y calidad.
