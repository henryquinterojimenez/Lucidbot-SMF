# Cambios en producción: campaña Trasnochón (2026-11-29, 02:30-03:10, hora de Bogotá)

Autorización: `autorizaciones/2026-11-29-acceso-completo.json` (ADR 0030). Cada escritura se comprobó con `politica.permitir(…, autorizacion)`. Las de la API pasaron por el conector, con la autorización cargada.

Puerta de cuenta: `GET /accounts/me` → SupermercadoMiFuturo (1207246).
Línea de protección: `linea-base.json` (208 flujos). Antes: ok. Después: 208 intactos, 212 en total (los 4 de campaña).

| # | Qué | Cómo | Antes / reversión | Verificado |
|---|---|---|---|---|
| 1 | Etiquetas `no_promociones` 854813, `trasnochon_sn_confirma` 582654, `trasnochon_sn_condiciones` 1030797, `optin_promociones` 829854, `trasnochon_sn_enviado` 344492 | API `POST /accounts/tags` (formulario) | No existían. Reversión: borrarlas en el panel | `GET /accounts/tags` |
| 2 | Campos `trasnochon_interes` 1006316 (texto), `trasnochon_respuesta_at` 179651 y `optin_promociones_at` 554707 (fecha y hora) | API `POST /accounts/custom_fields` | No existían | `GET /accounts/custom_fields` |
| 3 | Flujos `[CAMPAÑA] Trasnochón SN · C` 1795937433677, `· A` 1795937456664, `· B` 1795937475693, `· Envío` 1795937491058, en la carpeta 855269 | Panel: crear + publicar; plantilla e imagen en el editor | Nuevos. Reversión: apagar el Estado | Recargados; Estado encendido y Bandeja apagada |
| 4 | «Inicial» v3 (1778196538813): SIERRA NEVADA + nota del Trasnochón en los prompts B (paso 1781108304370) y C (paso 1785478053295) | Panel, `publich_draft` sobre el borrador igual al publicado | Versión anterior **1786315682** (restaurable en «Versiones del Flujo»). Nueva: 1795937737 | Releído: NEVADA 8:00-8:00 intacta |
| 5 | Campo de bot `LinkSedes` (232763): bloque SIERRA NEVADA + nota | API `POST /accounts/bot_fields/232763` | Valor anterior en `privado/instantaneas-2026-11-29/LinkSedes-antes.txt` (fuera de Git: tiene enlaces con teléfonos) | `GET` igual al valor nuevo |
| 6 | Enlace de la política `politicas.mifuturo.com.co/politicas_datos.pdf` → `mifuturo.com.co/politicas/PDP-001-AMN202_v0_politicas%20web.pdf` en «Inicial» (1749909683324), «PoliticasV2» (1752338457672) y «001_Mensaje Inicial» (1728576602212, 2 pasos) | Panel, borrador igual al publicado | Textos anteriores: los mismos, con la URL vieja (registrados en la sesión) | Publicado: 0 viejos y 4 nuevos |
| 7 | 5 conversaciones archivadas en modo humano → modo bot (pedido de Henry) | Bandeja → «Transferir conversación a bot» | Lista en `privado/instantaneas-2026-11-29/humano-archivadas-a-bot.json` | API: `live_chat` falso, siguen archivadas |
| 8 | Etiqueta `trasnochon_sn_enviado` a Jaime ([TEL…2501]), pedido de Henry | API `POST /contacts/{id}/tags/{tag_id}` | — | `GET` etiquetas |
| 9 | Prueba O0: flujo Envío a [TEL…0193] (contacto de prueba), sin difusión | API `POST /contacts/{id}/send/{flow_id}` | — | WhatsApp Web y API |

| 10 | Etiqueta `trasnochon_sn_no_archivar` 1091106 | API `POST /accounts/tags` | Nueva | `GET` |
| 11 | Archivado (02:57-03:00). **Envío**: inicio = «¿Modo humano?» (`live_chat` Es Sí) → si no, «¿Asignada y con mensaje en 24 h?». Si alguna se cumple, se pone `no_archivar`. Luego plantilla → `trasnochon_sn_enviado` → «¿Archivar?» (sin `no_archivar` y `live_chat` Es No) → Archivar. **A** (Mensaje 1, Mensaje 3, opt-in sí/no), **B** (condiciones, cómo llegar) y **C** (baja): misma comprobación «¿Archivar?» al final | Panel, `publich_draft` + `setStartStep` | Versiones anteriores en «Versiones del Flujo» de cada flujo | Recargados; O0 a-f |
| 12 | Envío: **Bandeja de Entrada encendida**. Es la condición para que aparezca en «Mensajes masivos → Plantilla de Mensaje → Mensaje a enviar», que lista los flujos con Bandeja encendida (`inbox: 1`) | Lista de flujos | Antes apagada | Aparece en el selector (22 flujos) |

| 13 | Etiqueta `trasnochon_sn_era_humano` 1076740. **Envío**: si está en modo humano → «Marcar no archivar y era humano» (no_archivar + era_humano). Si está asignado con mensaje en 24 h → solo no_archivar. **A, B y C**: antes de «¿Archivar?», «¿Era humano al enviar?» → «Devolver a modo humano (sin notificar)» (`enable-live-chat`, `ntfAdmins: 0`) | API + panel (03:15-03:20) | Versiones en «Versiones del Flujo» | Probado con [TEL…0193]: modo humano → envío → botón → vuelve a modo humano, sin archivar |
| 14 | Flujo `[CAMPAÑA] Trasnochón SN · Recordatorio` 1795940319695 (carpeta 855269): mensaje de sesión → misma regla (era_humano → humano; si no, ¿Archivar?) | Panel | Nuevo. Estado y Bandeja encendidos | Recargado; **no se envió** |
| 15 | Contacto de prueba restaurado: bot activo, sin asignar (el flujo de fuera de horario de producción lo había asignado a «4. FUERA DE HORARIO» en las pruebas c-e), sin era_humano ni no_archivar | Bandeja + API | — | API |

No se lanzó ninguna difusión. El conector bloquea las escrituras en `/broadcasts` en cualquier nivel.
