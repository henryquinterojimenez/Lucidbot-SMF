# ¿La política de datos de Mi Futuro cubre promociones por WhatsApp? (2026-11-29)

Lectura de hechos, no concepto jurídico. La decisión legal la debe validar quien lleve la protección de datos de REYES LOPEZ SAS.

## 1. El enlace del bot no abre

«001_Mensaje Inicial» (paso «Send Message #9») muestra `https://politicas.mifuturo.com.co/politicas_datos.pdf`. El dominio `politicas.mifuturo.com.co` **no resuelve en el DNS público** (consultado con 8.8.8.8; `curl` sale con el error 6, «no se pudo resolver el host»). **El cliente que toca el enlace no ve ninguna política.**

## 2. Lo que sí está publicado (pie de https://mifuturo.com.co, «Información legal»)

Se leyeron los cinco PDF enlazados, todos de 2024 (versión 1):

| Documento | Finalidad, texto exacto | ¿Nombra WhatsApp? |
|---|---|---|
| PDP-001 «Manual de políticas web» (Tabla I) | «Objeto social de REYES LOPEZ SAS y las actividades directas o a través de terceros derivadas de ello» | No |
| PDP-017 «Aviso de privacidad» | «los datos personales recaudados serán tratados con las siguientes finalidades: las del objeto social de REYES LOPEZ SAS y las actividades derivadas de ello.» | No |
| PDP-016 «Aviso de privacidad para comunicaciones electrónicas» (pie de correos) | «cuyas finalidades son las del objeto social de REYES LOPEZ SAS y las actividades derivadas de ello.» | No |
| PDP-014 «Cláusula de autorización página web» | «siendo tratados con la finalidad del objeto social de REYES LOPEZ SAS y las actividades derivadas de ello.» | No |
| PDP-021 «Cláusula informativa» | «los cuales serán tratados con la finalidad del objeto social de REYES LOPEZ SAS y las actividades derivadas de ello.» | No |

Revocación (PDP-017): «El titular puede ejercitar los derechos de acceso, corrección, supresión, revocación o reclamo por infracción sobre sus datos con un escrito dirigido a REYES LOPEZ SAS a la dirección de correo electrónico TRATAMIENTODEDATOS@MIFUTURO.COM.CO».

## 3. Respuesta

**No.** Ninguno de los documentos menciona promociones, publicidad, mercadeo, ofertas ni WhatsApp entre sus finalidades. Todos dicen solo «el objeto social de REYES LOPEZ SAS y las actividades derivadas de ello». El aviso que ve el cliente en el bot habla de usar los datos «únicamente para atender tu solicitud», y su enlace no abre.

Consecuencias para la campaña:
- **Meta:** exige opt-in para los mensajes que inicia la empresa (lo dice el prompt de la campaña). En la cuenta no hay ningún opt-in a promociones (ver `segmentos-2026-11-29.md`).
- **Ley 1581:** si «objeto social» basta para enviar publicidad es una decisión legal que no me corresponde. Hay que consultarla antes de la O1.
- **Mitigación ya incluida en el diseño:**
  - solo contactos que escribieron en el último año;
  - un único mensaje por contacto;
  - botón «No recibir promos» con etiqueta permanente;
  - exclusión de quien ya falló en difusiones anteriores.

Recomendaciones (no son para esta campaña):
- Arreglar el enlace del bot o cambiarlo por `https://mifuturo.com.co/politicas/PDP-017-FT202_v0_-Aviso%20Privacidad%20REYES%20LOPEZ%20SAS.pdf`.
- Añadir una finalidad explícita de envío de promociones por WhatsApp y un opt-in en el bot (el campo de permiso de ofertas ya está diseñado en el BVA v2).
