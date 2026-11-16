# LucidVoice (voz con IA: síntesis y clonación del ecosistema LucidBot)

- **Tarea:** T-20261028-21 (ronda R-20261028-10), cliente: comun. **Fecha de consulta:** 2026-10-28.
- **Alcance:** solo fuentes públicas, sin sesión. **No se llamó a ningún endpoint**, no se clonó ninguna voz, no se generó audio, no se consumieron créditos, no se creó cuenta. **Nada está comprobado en una cuenta real** (estado: *Leída*).
- Marcas: **[Comercial]** página de venta · **[Documentada]** ayuda, especificación, condiciones legales o video oficial (se cita la fuente) · **[Comprobada]** solo si figura en `comprobaciones/` (aquí: ninguna) · **[Sin confirmar]**.
- **Esta ficha amplía, no repite**: la lectura detallada de la especificación (8 operaciones, errores, clasificación y propuestas de política) está en `../api-voice-2026-10-27.md`; el video de la versión renovada, en `../videos/fichas/2026-10-24-82yhOAu6eNQ.md`.
- Relación con otras fichas: `catalogo.md`, `lucidcalls.md` (producto distinto), `lucidbot.md` y `lucidsales.md` (otro agente).

## Identificación

| Campo | Valor |
|---|---|
| Nombre oficial | **LucidVoice** (título del sitio y menú «Nuestras Apps» de `stage.lucidbot.co`) [Comercial]. El centro de ayuda y los videos más antiguos escriben «Lucid Voice» [Documentada, artículo 11828347 / R2-38] |
| Alias y variantes | «Lucid Voice», «Voice API» (`info.title` «Voice API Documentation»), «LucidVoice Renovado» (versión de 2026-08). «Lucid Boys», «Lucit Boys», «los boys» y similares son errores de los subtítulos automáticos [Documentada, fichas de video] |
| URL oficial | https://lucidvoice.co (sitio); https://panel.lucidvoice.co (panel y documentación) [Comercial] |
| Tipo | **Producto propio** de la marca LucidBot: sitio, cuenta, créditos y facturación independientes. El pie declara «© 2026 LucidBot». Se integra con LucidBot y LucidSales por token (no es una función interna) |
| Estado | **Disponible [Comercial]**; versión «renovada» anunciada el 2026-08-26 [Documentada, video `82yhOAu6eNQ`]. No se declara beta |
| Fecha | 2026-10-28 |

## 1. Finalidad y casos de uso

- **Sintetizar voz (texto a voz)** con voces públicas y **clonar una voz propia** a partir de una muestra de audio, para anuncios, locuciones y para que los agentes de LucidBot respondan con voz propia en WhatsApp, Instagram, Facebook, Telegram y TikTok [Comercial; Documentada en el video `82yhOAu6eNQ`, 03:06-03:22].
- Casos que lista el sitio: agentes de IA, locución de anuncios, marca, narración de YouTube, audio de videojuegos, audiolibros y pódcast, asistentes virtuales [Comercial].
- En el ecosistema se usa sobre todo como **voz de los bots** (notas de voz de LucidBot y LucidSales) [Documentada, videos `D6C1d91NX5s`, `82yhOAu6eNQ`].
- **No es el producto de llamadas telefónicas.** Las llamadas con agentes son LucidCalls (`lucidcalls.md`). LucidSales, en su propia página, rotula una «llamada de confirmación con IA» como «Lucid Voice» [Comercial]: **es una inconsistencia de nombres, no prueba de que LucidVoice haga llamadas**.

## 2. Funciones y límites

| Función | Dato | Marca |
|---|---|---|
| Voces públicas | Catálogo de voces gratuitas; «más de 129» según un short (2026-04), «200» según una ponencia; ninguna fuente escrita lo fija | [Comercial] / [Sin confirmar] |
| Clonación | Muestra de **10 s a 5 min**, MP3, WAV o M4A (sitio); 10 a 300 s según la especificación; en el video 2026-08, hasta 10 archivos con suma máxima de 5 min o grabación desde la interfaz | [Comercial]; [Documentada] (`api-voice-2026-10-27.md`; `82yhOAu6eNQ`) |
| Peso de la clonación | Especificación: «máximo 20 MB entre todos» y «20 MB cada uno» en la misma descripción (contradicción interna) | [Documentada] |
| Ajuste de voz | Velocidad, volumen, tono y estilo de entrega, con vista previa; se guardan por voz. La API no los expone (solo texto, voz e idioma) | [Comercial] / [Documentada] |
| Modelos | **LucidFlash 2.8** (rápido, 0,6 créditos por carácter) y **LucidPro 2.8** (mayor fidelidad, 1 crédito por carácter) según el sitio; el video de 2026-08 habla de «Pro» y «Flash» | [Comercial] / [Documentada] |
| Idiomas | **29** según el sitio («la misma voz en cada idioma»); la especificación solo acepta 11 nombres en inglés (Spanish, English, French, German, Italian, Portuguese, Dutch, Russian, Chinese, Japanese, Korean) | [Comercial] / [Documentada] |
| Generación | Texto a audio con URL de descarga; en el video, límite de unos **5 min y 5 000 caracteres** por audio (a ampliar) | [Documentada, `82yhOAu6eNQ`] |
| Historial | Sección «uso» con audios generados, texto, créditos, origen, voz, modelo y fecha; los audios se pueden volver a escuchar y descargar | [Documentada, `82yhOAu6eNQ`] |
| Voces públicas de otros | Se pueden **importar** a «Mis voces»; quien dejó una voz pública debía completar acento o ciudad y país o se desactivaba | [Documentada, `82yhOAu6eNQ`; spec `POST /voice/public/{id}/import`] |

- **Límites no documentados:** limitación de frecuencia, longitud máxima por llamada de API, vigencia de la URL del audio, cuántas voces por cuenta [Sin confirmar].
- Cifras de precisión («99,9 %», «realismo 0,99 frente a 0,91 de ElevenLabs») y contadores de la página son afirmaciones propias; los contadores aparecen en 0 [Comercial].

## 3. Configuración y requisitos

1. **Cuenta propia en LucidVoice** (empresa, nombre, correo, teléfono, contraseña). El video `A04AjMkTUkw` muestra un registro propio de LucidVoice y la política de privacidad lista datos de registro propios [Documentada]. **Interpretación de TICDS (no es una cita):** no se reutiliza la cuenta de LucidBot; ninguna fuente lo dice con esas palabras.
2. **Token de API y voz.** En el panel se ve el token; se pega en LucidBot (campos personalizados del bot, que crea la plantilla instaladora de la tienda) junto al identificador de la voz [Documentada, video `D6C1d91NX5s` y artículo R2-38].
3. **En LucidSales:** «Ajustes, Integraciones» y conectar el token [Documentada, video `82yhOAu6eNQ`, 02:45]. Los pasos posteriores para usar la voz en LucidSales son [Sin confirmar]. Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. Los nombres exactos de menús salen de transcripciones sin imagen: **[Sin confirmar]** en la interfaz actual.
4. **Instalador:** plantilla de la tienda de LucidBot (ficha 483521 según R2-38; contenido no leído, ver `../tienda-y-herramientas.md`) [Documentada].
5. **Créditos:** hay que tener saldo para generar o clonar; la recarga automática se activa solo tras comprar al menos un paquete [Documentada, `82yhOAu6eNQ`, 11:12].

## 4. Panel, documentación, API y autenticación

| Elemento | Dato | Marca |
|---|---|---|
| Panel | https://panel.lucidvoice.co | [Comercial] |
| Documentación | https://panel.lucidvoice.co/api/swagger (enlazada desde el sitio); la lectura de 2026-10-27 se hizo en `voice.lucidbot.co/api/swagger` | [Comercial] / [Documentada] |
| Especificación | OpenAPI 3.0.0, `info.version` 1.0.0, 8 operaciones (4 de lectura y 4 con efectos); copia en `../especificaciones/voice-openapi-2026-10-27.json` | [Documentada] |
| Autenticación | Clave en el encabezado `Authorization`, sin prefijo; el sitio muestra el ejemplo con la clave en crudo. La clave identifica al negocio. `GET /voice/public/list` la admite como opcional | [Documentada] / [Comercial] |
| Dónde se obtiene la clave | «Sección de desarrolladores» del panel y barra superior del panel (video 2025-07: el token se ve y se copia en el panel) | [Comercial] / [Documentada, `A04AjMkTUkw`] |
| **Dónde se sirve la especificación (2026-10-28)** | `https://panel.lucidvoice.co/api/swagger.json` y `https://voice.lucidbot.co/api/swagger.json` se descargaron como archivos estáticos: ambos de 14 269 bytes y **byte a byte idénticos** (SHA-256 `128deade96de99656f20fbc5d635f372f18341a7619eb440b96709257108a2e1` en los dos). Son además **equivalentes en contenido** a `../especificaciones/voice-openapi-2026-10-27.json` (copia reserializada, SHA-256 `9e0f9ed5c916070dfbaef4d1c3d03e66212605af745d229e9e8020d2d3428a98`): al comparar el JSON analizado es igual y su huella canónica coincide (`4337de77ebbe8bbf`). `panel.lucidvoice.co/api/swagger-ui-init.js` y `/api/swagger-json` dan 404. Las páginas `/api/swagger` de ambos hosts muestran hoy solo el título «API Docs» al leerlas como texto. `api.lucidvoice.co` **no existe en DNS** (NXDOMAIN/ENOTFOUND, 2 intentos): no sirve nada | [Documentada] |
| **Tres servidores distintos** | `servers[0]` = `panel.lucidvoice.co/api` («url actual»); `servers[1]` = `voice.lucidbot.co/api` («url lucidbot»); el **ejemplo del sitio** usa `api.lucidvoice.co/api/voice/text2speech` | [Documentada] + [Comercial] |

- Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. Mientras tanto, prevalece lo documentado en `../api-voice-2026-10-27.md` (sección 9), que tampoco está comprobado.
- **No se debe suponer** que la clave de LucidVoice, la de LucidBot o el JWT de LucidCalls sean intercambiables, ni que los créditos se compartan.

## 5. Entradas, salidas, eventos y webhooks

- **Entradas** de `text2speech`: `text`, `voiceId`, `language` (nombre en inglés) [Documentada]. **Salida:** `{isSuccess, url}` con la URL del audio; el sitio ilustra una URL de relleno [Documentada / Comercial].
- **Tiempo real:** `text2speech/realtime` devuelve fragmentos NDJSON con audio en base64 y un indicador final; los errores pueden llegar a mitad del flujo con HTTP 200 [Documentada].
- **Historiales:** `pays/list` (compras) y `use/list` (consumo, incluye URL del audio) [Documentada].
- **Webhooks y eventos:** **ninguno documentado** (ni en la especificación ni en el sitio). El audio se entrega por URL o por streaming [Documentada; ausencia no prueba inexistencia].
- En LucidBot, el uso típico es una acción de solicitud a API externa o la plantilla instaladora, con la URL del audio enviada como mensaje de audio [Documentada, `D6C1d91NX5s`; recorrido técnico en `api-voice-2026-10-27.md`].

## 6. Relación con contactos, pedidos, catálogo y CRM

- **Contactos:** LucidVoice **no tiene contactos ni CRM propios** documentados; solo recibe texto, identificador de voz e idioma. El vínculo con un contacto lo hace el flujo de LucidBot que guarda la URL en un campo [Documentada].
- **Pedidos y catálogo:** ninguna relación directa. En LucidSales, el video `82yhOAu6eNQ` solo documenta que se conecta el token de LucidVoice; cómo se usa esa voz allí es [Sin confirmar] (hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba). No hay lectura de pedidos ni de catálogo.
- **Voz de terceros:** ElevenLabs y OpenAI son **alternativas integradas en LucidBot** (artículo 10929000 «Integración - Elevenlabs», Leída en `../cobertura-2026-10-25.md`); LucidVoice se presenta como competidor más barato [Comercial].

## 7. Costos o créditos

| Dato | Valor | Fuente y fecha | Marca |
|---|---|---|---|
| Paquetes | 100 000 créditos por 8 USD (≈3,5 h), 500 000 por 40 USD (≈17 h), 1 000 000 por 80 USD (≈34 h); pago único, créditos sin vencimiento | `lucidvoice.co`, 2026-10-28 | [Comercial] |
| Consumo por carácter | 0,6 créditos (LucidFlash 2.8) y 1 crédito (LucidPro 2.8) | `lucidvoice.co`, 2026-10-28 | [Comercial] |
| Clonación | **20 000 créditos por clonación** (sitio y condiciones de servicio, julio 2026) | `lucidvoice.co`, 2026-10-28 | [Comercial] / [Documentada] |
| Créditos gratis | «20 000 créditos» de bienvenida; el comparativo los rotula «por mes». La versión renovada dice «20 000 créditos y una clonación gratis» por cuenta nueva | sitio 2026-10-28; video `82yhOAu6eNQ` (2026-08-26) | [Comercial] / [Documentada] |
| Facturación | Por segundo de audio; el uso se muestra en minutos | `lucidvoice.co`, 2026-10-28 | [Comercial] |
| Recarga automática | Umbral, monto y tope mensual opcional | video `82yhOAu6eNQ` | [Documentada] |
| Precio del artículo R2-38 | «Sin prueba gratuita y 44 dólares»: **antiguo y sin aclarar a qué se refiere**; contradice lo anterior | `../cobertura-2026-10-27.md`, artículo de 2025-07 | [Documentada] (obsoleto probable) |
| Cobro de pagos | Stripe (política de privacidad) | `lucidvoice.co`, 2026-10-28 | [Documentada] |

- Los créditos no son reembolsables salvo que la ley del consumidor lo exija, y la compensación máxima por un error grave es el menor entre lo pagado en 6 meses y 100 USD (condiciones de servicio, julio 2026) [Documentada]. Cuentas inactivas más de 12 meses pueden cancelarse.

## 8. Errores, diagnóstico y recuperación

- Códigos documentados por operación (400, 401, 402 créditos insuficientes, 403 sin permiso para la voz, 404 voz no encontrada, 409 ya importada, 500) y los vacíos (429, 402 en `text2speech`, formato único de error): ver `../api-voice-2026-10-27.md` sección 5.
- Diagnóstico sin gastar: `GET /voice/validate` valida la clave y devuelve el saldo (lectura; revela saldo) [Documentada]. **No se ejecutó.**
- Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. [Sin confirmar]
- Recuperación en un flujo de LucidBot: **diseño propio de TICDS, no verificado en cuenta real**. Validar el resultado de cada solicitud con los campos que ya documenta la especificación (`isSuccess` y `url`, y los códigos HTTP de la sección 5 de `../api-voice-2026-10-27.md`) y, si falla, responder en texto.

## 9. Permisos, datos tratados y aprobación de TICDS

- **Datos tratados:** texto enviado, **muestras de voz** (el aviso de privacidad las trata como datos biométricos), audios generados con su URL, historial de uso, claves de API, datos de registro (nombre, empresa, país, teléfono, correo) y de pago (Stripe) [Documentada, privacidad, julio 2026]. Datos pueden almacenarse en servidores de otros países.
- **Consentimiento:** al subir una muestra se declara que la voz es propia o que se cuenta con autorización expresa y por escrito del titular; se prohíbe clonar terceros; se puede pedir prueba del consentimiento y el incumplimiento lleva a borrar la voz y cerrar la cuenta sin reembolso [Documentada, condiciones de servicio, julio 2026]. También prohíben usarlo para llamadas automatizadas no deseadas, spam, vishing y para entrenar modelos competidores.
- **Voces públicas:** pueden importarse al negocio; la retirada posterior de una voz no invalida audios ya generados [Documentada]. Usar voces públicas de terceros para un cliente de TICDS requiere decisión humana.
- **Acciones que requieren aprobación explícita de TICDS** (nivel 3): crear cuenta; **generar audio** (consume créditos); **clonar una voz** (créditos y datos biométricos; solo con consentimiento escrito de la persona); importar voces públicas; comprar paquetes o activar recarga automática; conectar el token a un bot del cliente; cualquier consulta de `validate`, `pays/list` o `use/list` (saldo, compras y URL de audios del cliente).
- **Secretos:** la clave de LucidVoice se guarda por cliente, nunca en informes (AGENTS.md, regla 6); en LucidBot suele quedar en un campo personalizado del bot, que hay que inventariar como secreto.

## 10. Fuentes revisadas

| ID | Fuente | Tipo | Estado | Resultado (consulta 2026-10-28 salvo indicación) |
|---|---|---|---|---|
| E-LV-1 | https://lucidvoice.co | Comercial | Leída | Descargada: modelos, paquetes, clonación, 29 idiomas, ejemplo de API en `api.lucidvoice.co` |
| E-LV-2 | https://lucidvoice.co/terminos-de-servicio.html | Legal | Leída | Condiciones, julio 2026 |
| E-LV-3 | https://lucidvoice.co/politica-de-privacidad.html | Legal | Leída | Privacidad, julio 2026 |
| E-LV-4b | https://panel.lucidvoice.co/api/swagger.json y https://voice.lucidbot.co/api/swagger.json (descarga de archivo estático); `panel.lucidvoice.co/api/swagger-ui-init.js` y `/api/swagger-json` | Especificación | Leída | 2026-10-28: los dos `swagger.json` son idénticos byte a byte (14 269 bytes, SHA-256 `128deade96de99656f20fbc5d635f372f18341a7619eb440b96709257108a2e1`) y equivalentes en contenido a la copia del 2026-10-27; los otros dos: 404. Sin llamadas a operaciones ni claves |
| E-LV-4c | `api.lucidvoice.co` (`/api/swagger/swagger-ui-init.js` y `/api/swagger.json`) | Especificación | No existe (no hay dominio) | 2026-10-28: ENOTFOUND en 2 intentos; el host no resuelve en DNS, no es un acceso pendiente |
| E-LV-4d | https://voice.lucidbot.co/api/swagger/swagger-ui-init.js | Especificación | Fallo intermitente de red | 2026-10-28: un intento dio error de DNS; el `swagger.json` del mismo host respondió después (E-LV-4b). Es un fallo transitorio, no un acceso pendiente |
| E-LV-4 | https://panel.lucidvoice.co/api/swagger | Especificación | Localizada | Enlazada desde el sitio; hoy solo título «API Docs» al leer como texto; **la especificación se leyó el 2026-10-28 vía `swagger.json` (E-LV-4b)** (lectura de referencia: 2026-10-27 en `../api-voice-2026-10-27.md`, copia `../especificaciones/voice-openapi-2026-10-27.json`) |
| E-LV-5 | https://stage.lucidbot.co («Nuestras Apps») | Comercial (sitio de pruebas) | Leída | Lista LucidVoice; **no confirma disponibilidad** |
| E-LV-6 | https://lucidsales.co | Comercial | Leída | Rotula «Lucid Voice» a una llamada de confirmación con IA |
| V-LV-1 | `82yhOAu6eNQ` (2026-08-26, 13:42) | Video oficial, transcripción | Parcialmente revisada | Versión renovada, `../videos/fichas/2026-10-24-82yhOAu6eNQ.md` |
| V-LV-2 | `A04AjMkTUkw` (2025-07-11) | Video oficial, transcripción | Leída | Registro y panel, `../videos/fichas/2026-10-27-A04AjMkTUkw.md` |
| V-LV-3 | `D6C1d91NX5s` (2025-07-11) | Video oficial, transcripción | Leída | Integración con LucidBot, `../videos/fichas/2026-10-27-D6C1d91NX5s.md` |
| V-LV-4 | `wzw7vl8pnzI` (2026-03-17) y `i6TvI6M40RU` (2026-04-03) | Videos comerciales, transcripción | Leída | Clonación en minutos, comparación con ElevenLabs y oferta |
| V-LV-5 | `rryUW1rK8FU` «Lanzamiento de Lucid Voice» (directo), `WaxTeWlzZbQ` (Módulo 8) y otros 4 videos del inventario con tema de voz | Videos | Parcial: `rryUW1rK8FU` leído (transcripción, 2026-11-10, sin revisión visual; ficha `videos/fichas/2026-11-10-rryUW1rK8FU.md`); los demás, localizados | El directo da 20.000 créditos el primer mes, recarga manual, una voz clonada por cuenta (otra ≈3 USD), audio máx. 5 min y 20 MB, modelos «Flash»/«Pro»; ver contradicciones en la ficha |
| H-LV-1 | Artículo 11828347 «Integración - Lucid Voice» (R2-38) y 10929000 «Elevenlabs» | Ayuda | Parcialmente revisada / Leída | Solo encabezados y 6 videos (`../cobertura-2026-10-27.md`); artículo de 2025-07-23 |
| S-LV-1 | `../api-voice-2026-10-27.md` | Especificación (lectura previa) | Leída | Se reutiliza sin repetir |
| C-LV-1 | Skool: curso «LucidVoice» (7 lecciones en Loom) | Comunidad (restringida) | Texto leído, videos sin ver | Recuento en `../skool/inventario-classroom.md`; detalle fuera de Git |

- Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba. Detalle fuera de Git.

## 11. Dudas y contradicciones pendientes

**Contradicciones**
1. **Tres servidores** para la misma API. Quién cita cada uno: `panel.lucidvoice.co/api` = `servers[0]` «url actual» de la especificación y destino del enlace de documentación de `lucidvoice.co`; `voice.lucidbot.co/api` = `servers[1]` «url lucidbot», «Base URL» de `info.description` y host de la página de documentación leída el 2026-10-27 (`../api-voice-2026-10-27.md` §1, §3); `api.lucidvoice.co/api/voice/text2speech` = **solo el ejemplo cURL de `lucidvoice.co`** (la especificación no lo cita). Para qué: los dos primeros son documentación y servidor de la API (alias de marca); el tercero es un ejemplo comercial. Comprobado el 2026-10-28 por huella: los dos primeros sirven la misma especificación byte a byte; el tercero no existe en DNS, por lo que el ejemplo del sitio es inutilizable tal cual. Ninguna fuente dice cuál es la vigente ni si una clave sirve en más de un servidor (no se envió ninguna). Que `voice.lucidbot.co` sea un «alias de marca» de LucidVoice es **interpretación de TICDS** [Sin confirmar]. La preferencia por `panel.lucidvoice.co/api` viene **solo de la etiqueta «url actual»** de la especificación, no de otra fuente; hay que decidirlo y registrarlo antes de cualquier uso. Que los dos hosts respondan con el mismo archivo no prueba que compartan backend ni clave.
2. **Idiomas:** 29 (sitio) frente a 11 (especificación).
3. **Precio y gratuidad:** el artículo R2-38 (2025-07) dice «sin prueba gratuita, 44 dólares»; el sitio y los videos de 2026 dan 20 000 créditos gratis y paquetes desde 8 USD. Probablemente obsoleto, no confirmado.
4. **Créditos gratis:** «por mes» (comparativo del sitio) frente a bono único de bienvenida (mismo sitio y video).
5. **Peso de clonación** (20 MB total frente a cada uno) y **duración mínima** de la muestra (10 s en el sitio, 5 min recomendados en el video).
6. **Nombres:** LucidSales llama «Lucid Voice» a una llamada telefónica con IA; LucidVoice no es LucidCalls.
7. **Versiones de modelo:** «LucidFlash/LucidPro 2.8» (sitio) frente a «Pro/Flash» sin versión (video). Hay indicios en fuentes restringidas, pendientes de corroborar con una fuente pública o una prueba.

**Cinco dudas clave**
1. Cuál es el servidor efectivo de la API y si una clave sirve en más de uno.
2. Quién es el proveedor del motor de voz y dónde se almacenan muestras y audios (la privacidad habla de «proveedores en la nube» sin nombrarlos ni dar plazos).
3. Vigencia de las URL de audio y política de retención de audios generados.
4. Si la oferta gratuita es mensual o única, y si el precio de 44 dólares sigue aplicándose a algo.
5. Cómo se prueba sin gastar créditos reales (no hay entorno de pruebas documentado).
