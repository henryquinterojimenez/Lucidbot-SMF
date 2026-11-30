# Inventario de recursos de la cuenta LucidBot 1207246 (2026-11-29)

Base de la autorización `autorizaciones/2026-11-29-acceso-completo.json` y de `politica.json` (ADR 0030).
Los ids salen de esa autorización, armada por GET el 2026-11-29. Este archivo se escribió el 2026-11-30: la política lo citaba y no existía.
Los nombres son los que devolvió la API el 2026-11-30 (`GET /accounts/flows`, `/accounts/custom_fields`, `/accounts/tags`, `/accounts/teams`).

Total: **684** recursos. La autorización además cubre la cuenta, las 2 carpetas de pruebas, los recursos `PRUEBA_BVA_*` por nombre y las 26 plantillas de escritura de la API.

## Flujos (208)

| Id | Nombre |
|---|---|
| 15 | SYSTEM - List of frequently asked questions  |
| 1724102086252 | 0X2_Bienvenido [Version antigua] |
| 1724694467118 | ROBOT - 005_Confirmacion Pedido |
| 1724891358345 | Disparador cuando falla la confirmacion |
| 1725489368342 | Obtener Datos Pedido JSON |
| 1728576602212 | 001_Mensaje Inicial |
| 1729495808634 | 011_Suscripcion Lista |
| 1729548708809 | 0010 --- Finalizacion --- |
| 1730579569039 | Alistador - Empacado mi futuro |
| 1731387304845 | ROBOT - 008_PEDIDO LISTO |
| 1731766208350 | Domicilio - Seleccion Alistador |
| 1731904169806 | Alistador - Empacado domicilio |
| 1732045870843 | Divisor Sedes |
| 1732049245462 | Vendedor Galeria |
| 1732049559792 | Vendedor Nevada |
| 1732049589687 | Vendedor Novalito |
| 1732049659486 | Vendedor Fundadores |
| 1732049692756 | Vendedor Sabanas |
| 1732055317554 | Recoger |
| 1732230175306 | Mensajes de pago |
| 1732295527203 | Registro |
| 1732560436594 | Flujo Post Venta |
| 1732909589911 | 002_Bienvenido |
| 1741780880324 | QR_CEDI_SMF |
| 1741810631242 | Recordatorio |
| 1748047727325 | Mensaje guia generada - LucidSales |
| 1748047763514 | Mensaje novedad - LucidSales |
| 1748047773115 | Mensaje oficina 1 - LucidSales |
| 1748047781379 | Mensaje reparto - LucidSales |
| 1749826270315 | No_USAR_EliminarCliente_Conversacion |
| 1749909683324 | Inicial |
| 1749910397999 | Bienvenido |
| 1750812514429 | Prueba Lista dinamica |
| 1750826118649 | Fin Silencioso |
| 1752338309265 | Mi Futuro V2 |
| 1752338457672 | PoliticasV2 |
| 1752338505297 | DivisionV2 |
| 1752338514958 | SedesV2 |
| 1752338560100 | Espera AsesorV2 |
| 1752338616347 | 0005 --- METODOS DE PAGOS --- |
| 1752338651611 | 0004 --- DOMI O RECOGER --- |
| 1752338689921 | -- PEDIDO LISTO -- |
| 1752339002612 | -- SOLICITUD DOCUMENTO -- |
| 1752343184637 | InicialV2 |
| 1752538518379 | 0001---SOY TU ASESOR HUMANO--- |
| 1752539847243 | 0002 --- PEDIDO TOMADO VENDEDOR --- |
| 1752540563116 | 0003 --- ALISTAR PEDIDO --- |
| 1752541639491 | 0008 ---PEDIDO ALISTADO COMPLETO --- |
| 1752542111927 | 0007 --- PAGO VERIFICADO TRANSFERENCIA --- |
| 1752543063092 | Domicilio - Seleccion Alistador - Manual |
| 1752543212237 | Recoger - Manual |
| 1752544758371 | 0009 --- ENTREGADO --- |
| 1752544885547 | 000X --- PERDIDO O ANULADO --- |
| 1752545447382 | CIERRE DE CONVERSACION |
| 1752546079631 | Encuesta |
| 1752586584654 | CIERRE SILENCIOSO |
| 1752644372087 | 0006 --- DATOS DEL CLIENTE |
| 1753286864407 | Mensaje administrador - LucidSales |
| 1753286870048 | Confirmacion de reprogramacion - LucidSales |
| 1753286882198 | Mensaje reprogramacion - LucidSales |
| 1753286899231 | Mensaje de inactividad 1 - LucidSales |
| 1753286908153 | Respuesta comentarios - LucidSales |
| 1753286919841 | CB-GPT - LucidSales |
| 1753316260402 | CIU COGPT - LucidSales |
| 1753720967410 | Imagenes GPT - LucidSales |
| 1753720983976 | Testimonios GPT - LucidSales |
| 1753721012069 | Videos GPT - LucidSales |
| 1753721030681 | Mensajes Iniciales-GPT - LucidSales |
| 1753815621481 | AD-GPT - LucidSales |
| 1753911581381 | CHD-GPT - LucidSales |
| 1755041054541 | Guardar Datos - LucidSales |
| 1755708982510 | PR - LucidSales |
| 1755721664488 | CJLS-GPT - LucidSales |
| 1755735819495 | Flujo Principal - LucidSales |
| 1755737760942 | Act WP - LucidSales |
| 1755737901581 | Lucid Voice-GPT - LucidSales |
| 1755737956506 | Reprogramacion-GPT - LucidSales |
| 1755738126733 | Comprobante de pago - LucidSales |
| 1755738134436 | Otra compra-GPT - LucidSales |
| 1755738143596 | Modificar pedido-GPT - LucidSales |
| 1755738162561 | Sin interes - LucidSales |
| 1755741111216 | ElevenLabs - LucidSales |
| 1755751504341 | Cancelar GPT - LucidSales |
| 1755751516839 | Garantias - LucidSales |
| 1755812613770 | Mensaje de inactividad 2 - LucidSales |
| 1755812656077 | Mensaje de inactividad 3 - LucidSales |
| 1755835360434 | EP - LucidSales |
| 1755835693544 | Subir pedido Google Sheet - LucidSales |
| 1755835759446 | Actualizar pedido Google Sheet - LucidSales |
| 1755838103427 | Mensaje entregado - LucidSales |
| 1755838951106 | Mensaje devuelto - LucidSales |
| 1755844547647 | Confirmacion landing - LucidSales/Shopify/LandingPage |
| 1755844550889 | Carrito landing - LucidSales/Shopify/LandingPage |
| 1756835473943 | Subir manual - LucidSales |
| 1757083014789 | Redes Sociales |
| 1757105775854 | Voz OpenAI - Lucid Sales |
| 1757382657117 | Mensaje otros estados - LucidSales |
| 1757403784593 | Mensaje Aviso de compra |
| 1757978152437 | Calificacion lead Beta - LucidSales |
| 1758038664382 | --- PEDIDO PARA DIA SIGUIENTE --- |
| 1759000249223 | CL - LucidSales |
| 1759264302732 | 0001B ---CARRITO EN PROCESO--- |
| 1759811661114 | Agentes CO - LucidSales |
| 1759986901343 | CIU COGROK - LucidSales |
| 1760155518959 | Saludo en audio personalizado - LucidSales |
| 1760230935532 | CB-Grok - LucidSales |
| 1760231075723 | CHD-Grok - LucidSales |
| 1760231225667 | Reprogramacion-Grok - LucidSales |
| 1760231311859 | Modificar pedido-Grok - LucidSales |
| 1760231480043 | Lucid Voice-Grok - LucidSales |
| 1760231683460 | AD-Grok - LucidSales |
| 1760231775855 | Mensajes Iniciales-Grok - LucidSales |
| 1760231900859 | CJLS-Grok - LucidSales |
| 1760232410216 | PR-Grok - LucidSales |
| 1760232826437 | Otra compra-Grok - LucidSales |
| 1760340128817 | Imagenes Grok - LucidSales |
| 1760340254402 | Videos Grok - LucidSales |
| 1760340568547 | Testimonios Grok - LucidSales |
| 1760341219871 | Cancelar Grok - LucidSales |
| 1761928296952 | gran_50tazo_fruver |
| 1762272186276 | ruteo_sedes_compra |
| 1762794655981 | Realizar llamada - LucidSales |
| 1763571020859 | VD - LucidSales |
| 1763758162991 | UpSell - LucidSales |
| 1763769027310 | Pendientes por confirmar - LucidSales |
| 1764122779973 | Subida landing - LucidSales |
| 1765251428975 | Plantilla 1 Landing - LucidSales |
| 1765308900221 | Mensaje oficina 2 - LucidSales |
| 1765308925425 | Mensaje oficina 3 - LucidSales |
| 1765323919586 | Plantilla 3 Landing - LucidSales |
| 1765325395918 | Respuesta DM Comentario - LucidSales |
| 1765336776226 | MPL - LucidSales |
| 1768156737654 | Respuesta masiva -LucidSales |
| 1768318753962 | WooCommerce - LucidSales |
| 1768519866020 | Mensaje dirección errornea - LucidSales |
| 1769033438648 | Versión Bot V3-26.05.11 |
| 1769623050293 | CP CIU GROK - LucidSales |
| 1769623140510 | CP CIU GPT - LucidSales |
| 1770251370357 | SU - LucidSales |
| 1770251460327 | UC - LucidSales |
| 1770279923989 | Main |
| 1770280639554 | LoadUser |
| 1770280816312 | CreateUserA |
| 1770282177241 | CreateUserB |
| 1770339481166 | ESP - LucidSales |
| 1770345564739 | Plantilla 2 Landing - LucidSales |
| 1771360104605 | Creación de llamada - LucidSales |
| 1771515371187 | ARCHIVAR CONVERSACION |
| 1772481155932 | PP - LucidSales |
| 1773882547097 | Subir nuevamente - LucidSales |
| 1775079294901 | Calls CP - LucidSales |
| 1775261287473 | Calls CA - LucidSales |
| 1775270737052 | Calls DE - LucidSales |
| 1775279071032 | Calls OF - LucidSales |
| 1775283496315 | Calls RP - LucidSales |
| 1776461042175 | Verificación de reintento - LucidSales |
| 1776990481770 | Versión Calls V3-26.05.08 |
| 1777933860065 | Mensaje oficina 4 - LucidSales |
| 1777933875838 | Mensaje oficina 5 - LucidSales |
| 1778084090550 | Llamada Confimación de pedido - LucidSales |
| 1778084100283 | Llamada Carrito abandonado - LucidSales |
| 1778084187297 | Llamada Dirección errónea - LucidSales |
| 1778084240320 | Llamada Reparto - LucidSales |
| 1778084264942 | Llamada Oficina día 1 - LucidSales |
| 1778084285694 | Llamada Oficina día 2 - LucidSales |
| 1778084510665 | Llamada Oficina día 3 - LucidSales |
| 1778084521775 | Llamada Oficina día 4 - LucidSales |
| 1778084535546 | Llamada Oficina día 5 - LucidSales |
| 1778196517526 | Mi Futuro V3 |
| 1778196538813 | Inicial |
| 1778197264633 | #1. CONFIRMAR PEDIDO |
| 1778197279610 | #2. PEDIDO ALISTANDO |
| 1778197560292 | #5. TRANSFERENCIA CONFIRMADA -- SOLO DOMI |
| 1778197587724 | #4. METODO DE PAGO |
| 1778197660550 | #6. PEDIDO LISTO PARA ENTREGA |
| 1778197678556 | #7. PEDIDO FINALIZADO |
| 1778197699797 | Cierre EXITOSO |
| 1778197710721 | Cierre PERDIDO |
| 1778199416107 | Cerrar |
| 1778199622624 | Sedes |
| 1778199663089 | Sedes |
| 1778199790537 | Espera Asesor |
| 1778200043494 | Division |
| 1778200461069 | FLUJO VENTAS |
| 1778200468055 | FLUJO COTIZAR |
| 1778200476008 | FLUJO ASESOR |
| 1778200487658 | FLUJO VACANTES |
| 1778201922345 | #3. DOMI O RECOGER |
| 1778202303120 | Recoger Pedido |
| 1778202942594 | Transferencia |
| 1778202949350 | Datafono |
| 1778202959705 | Efectivo |
| 1778579967931 | Espera |
| 1778580679020 | #0. SOY TU ASESOR |
| 1778871958804 | Encuesta_Universitaria |
| 1778880222650 | Desarchivar |
| 1779250951088 | FLUJO INFORMACION |
| 1779400899077 | PEDIDO DIA SIGUIENTE |
| 1786314177338 | FLUJO FUERA DE HORARIO |
| 1795054907603 | Tempo · prueba aviso |
| 1795712781568 | Tempo · pedido para revisar |
| 1795718713566 | Tempo · listo para aprobar |
| 1795718816187 | Tempo · pedido aprobado |
| 1795718904882 | Tempo · pedido devuelto |
| 1795718993004 | Tempo · plazo vencido |
| 1795719128014 | Tempo · aprobado mercaderista |
| 1795719231822 | Tempo · recibido con faltantes |
| 1795719321550 | Tempo · mercancia en camino |

## Campos personalizados (376)

| Id | Nombre |
|---|---|
| -12 | Email |
| -8 | Phone Number |
| 11165 | producto_upsell |
| 14611 | PRUEBA_BVA_pref_contacto |
| 17149 | Division texto |
| 18848 | Id_lucidsales |
| 20314 | Resumen_recogida_oficina |
| 29618 | PRUEBA_BVA_bva_pago |
| 31969 | tempo_v4 |
| 38084 | PRUEBA_BVA_bva_fecha_hoy |
| 40173 | CreatedUser |
| 40236 | Intentos |
| 43625 | Resumen_direccion_erronea |
| 44742 | transportadora |
| 47487 | Respuesta Audio |
| 47764 | PRUEBA_BVA_bva_hubo_avance |
| 50668 | TOTAL PEDIDO |
| 55820 | Ciudad |
| 61855 | Cantidad de entregas |
| 65087 | Apellidos |
| 72933 | Agrupar mensajes |
| 74307 | Reglas adicionales agente calls confirmacion de pedido |
| 74889 | PRUEBA_BVA_obs_pedidos_solicitados |
| 76683 | NombreComp |
| 76985 | Respuesta Texto |
| 77020 | PRUEBA_BVA_bva_in_estilo |
| 83079 | Objetivo del agente |
| 83836 | PaisLucidSales |
| 84725 | Confirmacion_pedido_lograda |
| 84878 | ID CLI |
| 86764 | PRUEBA_BVA_bva_sin_ofertas |
| 87539 | FechaFlujo |
| 88643 | Precio_1 |
| 88860 | Loader |
| 89414 | Backup Agrupar Mensajes |
| 94408 | Retry |
| 95659 | ID_Pedido_LucidBot |
| 100014 | LoadedID |
| 105048 | PRUEBA_BVA_bva_modalidad |
| 105173 | Preguntas_frecuentes_posventa_LucidSales |
| 106014 | fecha_confirmacion_pedido |
| 114210 | Id_pedido |
| 116501 | Producto Interesado _ Ad ID |
| 116776 | LoadedADDRESS |
| 117867 | Total a pagar |
| 118271 | Nombres |
| 119448 | LoadedUser |
| 119883 | Id_variable4 |
| 121015 | MatchID |
| 124023 | PRUEBA_BVA_permiso_guardar_pedido |
| 127154 | JSON RESUMEN PEDIDO |
| 134840 | PRUEBA_BVA_bva_intentos_sin_avance |
| 135336 | PRUEBA_BVA_bva_json |
| 136790 | U2 Name |
| 143494 | Reglas adicionales agente calls direccion erronea |
| 155034 | Guia_PDF |
| 155849 | Descripcion_empresa_LucidSales |
| 156643 | PRUEBA_BVA_bva_in_sede |
| 157148 | PRUEBA_BVA_bva_pregunta |
| 163632 | Mensaje |
| 164619 | Celular |
| 166628 | Tipo_voz_LucidSales |
| 167241 | Id_variable2 |
| 168131 | HoraLimite |
| 169600 | PRUEBA_BVA_bot_categorias_sensibles |
| 169820 | Tipo_notificacion |
| 178131 | PRUEBA_BVA_bva_estado_conv |
| 179693 | Don Alberto |
| 185647 | PRUEBA_BVA_bva_tipo_cliente_dicho |
| 186939 | Id_CRM |
| 190007 | tempo_v1 |
| 190218 | PRUEBA_BVA_bot_festivos |
| 193361 | Error LucidCalls |
| 196532 | PRUEBA_BVA_permiso_ofertas |
| 198260 | Resumen_confirmacion_pedido |
| 199874 | imagen |
| 200552 | U1 ADDRESS |
| 203765 | TipoDoc |
| 204481 | PRUEBA_BVA_actividad_24h |
| 205112 | Now |
| 209137 | Numero _ LucidCalls |
| 212592 | Municipio |
| 224816 | mensaje_inicial_upsell |
| 229827 | discount_percentage |
| 230129 | tempo_v5 |
| 231812 | PRUEBA_BVA_bva_respuesta_libre |
| 232763 | LinkSedes |
| 235170 | PRUEBA_BVA_obs_ultimo_pedido |
| 235986 | Precio_3 |
| 240940 | Mensaje_Organico_LucidSales |
| 245569 | PRUEBA_BVA_bva_productos_txt |
| 246345 | Valor total |
| 247898 | PRUEBA_BVA_bva_sede |
| 249618 | Resp_Fullfilment |
| 250302 | Respuesta API _ LucidCalls |
| 251433 | Con_Recaudo_LucidSales |
| 252073 | PrecioDomicilio |
| 252713 | Precio_2 |
| 254728 | CEDI |
| 255481 | Mensaje 3 |
| 255861 | Nota |
| 258152 | Recogida en oficina 2 calls |
| 260036 | Id_variable3 |
| 262788 | Dominio_shopify |
| 265287 | Recogida en oficina 4 calls |
| 266914 | Nombre Agente |
| 270618 | Producto_3 |
| 276603 | Titulo notificacion |
| 278110 | Agrupar_mensajes_LucidSales |
| 278861 | Comprobante |
| 279385 | Descuento_6 |
| 279648 | CreatedData |
| 284442 | PRUEBA_BVA_pref_trato |
| 289158 | Dividir_texto_LucidSales |
| 292506 | Cantidad_4 |
| 293011 | Productos |
| 300465 | #Users |
| 301444 | Reintento de API LucidCalls por fallo |
| 306275 | U3 Name |
| 306713 | Estado de llamada _ LucidCalls |
| 308819 | PRUEBA_BVA_bva_ultimo_pedido_ctx |
| 310095 | Descuento_1 |
| 312704 | Catalogo_productos_LucidSales |
| 316460 | PRUEBA_BVA_bva_tema |
| 322119 | PRUEBA_BVA_decl_pago_habitual |
| 323003 | U2 ID |
| 325614 | U2 Data |
| 329923 | TelefonoFix |
| 330538 | Preguntas_frecuentes_LucidSales |
| 331086 | json_upsell_lucidsales |
| 332832 | mensajes_iniciales_lucidsales |
| 333373 | Nombre agente calls confirmacion de pedido |
| 334747 | Carritos abandonados calls |
| 336692 | Descuento_5 |
| 338655 | Recogida en oficina 3 calls |
| 339249 | PRUEBA_BVA_decl_tipo_cliente |
| 344405 | Costos adicionales |
| 361399 | Id_Producto4 |
| 363823 | PRUEBA_BVA_bva_modo |
| 366946 | ImagenDesc |
| 367391 | Codigo postal |
| 368397 | PRUEBA_BVA_bva_perfil_json |
| 372768 | U1 Name |
| 375721 | Direccion_1 |
| 382018 | Diana martinez |
| 386920 | Mensaje_lucidsales |
| 388821 | U3 ID |
| 389073 | PRUEBA_BVA_bva_adjunto_texto |
| 392809 | Nombre agente calls carrito abandonado |
| 393934 | Reglas adicionales agente calls reparto |
| 397454 | EncuestaVentas |
| 400337 | Direccion_2 |
| 403136 | fulfillment_order_id |
| 404021 | Modelo_OpenAI_LucidSales |
| 407930 | Id_Producto1 |
| 409105 | PRUEBA_BVA_permiso_origen |
| 409378 | tempo_v3 |
| 409825 | LoadedData |
| 410577 | PRUEBA_BVA_bva_falta |
| 413977 | baru |
| 414263 | Descuentos totales |
| 419566 | PRUEBA_BVA_bva_intencion |
| 421732 | Id_variable1 |
| 421835 | Tiempo de espera |
| 422312 | discount_value |
| 432443 | PRUEBA_BVA_bva_ya_dijo_de_nada |
| 434184 | Galeria |
| 434819 | INACTIVIDAD |
| 435773 | Populandia |
| 437334 | Producto de interes |
| 440822 | PRUEBA_BVA_bva_tiene_pedido_anterior |
| 441616 | PRUEBA_BVA_bva_sede_mencionada |
| 442029 | DefaultType |
| 442390 | Revision de proceso |
| 442634 | Respuesta |
| 448359 | shopify_order_id |
| 448723 | Mastershop_admin_name |
| 449280 | MetodoPago |
| 449372 | Multimedia_productos_LucidSales |
| 452158 | Confirmacion calls de pedido por landing |
| 455962 | Id_Producto2 |
| 456149 | JSON Notificacion |
| 456432 | Reglas_adicionales2_LucidSales |
| 457142 | Estado TiendaNube |
| 458681 | PRUEBA_BVA_bot_texto_vacantes_tu |
| 464251 | PRUEBA_BVA_bva_productos_ultimo |
| 464449 | Errores_OpenAI_LucidSales |
| 467947 | PRUEBA_BVA_decl_zona |
| 470472 | Resumen notificacion |
| 471482 | Resumen_recuperacion_carrito |
| 471526 | Descuento_4 |
| 473835 | PRUEBA_BVA_bva_dia_semana |
| 474509 | Resp_tag |
| 476047 | PRUEBA_BVA_fecha_ultimo_aviso |
| 478328 | PRUEBA_BVA_bva_categorias_ctx |
| 479343 | JSON pedido api |
| 482315 | Nombre agente calls recogida en oficina |
| 484001 | Reprogramacion |
| 484767 | Imagen Recibida |
| 488193 | Producto_2 |
| 490341 | PRUEBA_BVA_bva_respuesta_txt |
| 493212 | Reglas adicionales agente calls carrito abandonado |
| 494229 | Suscrito |
| 497586 | json_producto_multimedia |
| 502074 | Novalito |
| 502908 | PRUEBA_BVA_bot_horarios_sedes |
| 503700 | Documento |
| 506778 | Fecha_Nacimiento |
| 512517 | Enviar saludo en audio personalizado |
| 518707 | Fecha_Confirmacion_Orden |
| 520960 | PRUEBA_BVA_fecha_ultima_actividad |
| 532294 | Direccion erronea calls |
| 533256 | Voice_response |
| 534041 | Nevada |
| 539781 | Precio_4 |
| 540937 | Cantidad_3 |
| 540951 | U2 ADDRESS |
| 542976 | Alistador |
| 545777 | Promociones |
| 547884 | Omitir |
| 547901 | PRUEBA_BVA_pref_estilo |
| 551575 | Notificaciones_admin_LucidSales |
| 553669 | EnvioLista |
| 554025 | PRUEBA_BVA_obs_fecha_ultimo_pedido |
| 556566 | Sin_Recaudo_LucidSales |
| 558448 | deseado |
| 558737 | PRUEBA_BVA_pref_formato_entrada |
| 563206 | Descuento_3 |
| 564030 | NumeroNotificacion |
| 567071 | PRUEBA_BVA_decl_modalidad |
| 568392 | Colonia |
| 569139 | Nombre Open |
| 572147 | Ver |
| 572498 | Pais_LucidSales |
| 576360 | Audio |
| 585550 | JSON para llamada |
| 586392 | Resumen |
| 590675 | PRUEBA_BVA_bva_barrio |
| 590911 | PRUEBA_BVA_decl_sede_preferida |
| 592916 | SEDE BODEGA |
| 593808 | Direccion |
| 597233 | PRUEBA_BVA_bva_cuando |
| 598970 | Sabanas |
| 600308 | PRUEBA_BVA_decl_acepta_sustitutos |
| 603933 | WooCommerce |
| 607493 | Producto_Interesado_Multimedia |
| 617263 | Correcion Lucid Voice |
| 619848 | Descuento_2 |
| 622092 | Respuesta comentario |
| 624150 | Producto_Ordenados |
| 624797 | Provincia |
| 626208 | FVencimiento |
| 627228 | PRUEBA_BVA_bva_pregunta_hecha |
| 633010 | PRUEBA_BVA_bot_promociones_por_categoria |
| 633970 | IdCliente |
| 635348 | NumDoc |
| 635469 | PRUEBA_BVA_bot_texto_vacantes_usted |
| 638398 | Nombre_empresa_LucidSales |
| 644656 | Nombre_asistente_LucidSales |
| 646110 | Departamento |
| 647156 | PRUEBA_BVA_bva_adjunto_txt |
| 647211 | Estado Droppage |
| 649137 | Esperanza |
| 652098 | PRUEBA_BVA_bva_origen |
| 654962 | PRUEBA_BVA_bot_promocion_vigente |
| 663869 | Integracion_LucidSales |
| 664555 | valor |
| 671658 | Preguntas_Postventa_Productos_LucidSales |
| 674804 | PRUEBA_BVA_bot_lo_de_siempre_activo |
| 677316 | Reglas_adicionales_LucidSales |
| 683801 | Fecha_Suscripcion |
| 687935 | PRUEBA_BVA_bva_aviso_toca |
| 689149 | PRUEBA_BVA_bot_horario_chat |
| 692670 | U3 Data |
| 693181 | Cuentas_bancarias_LucidSales |
| 693346 | U1 Data |
| 702146 | PRUEBA_BVA_bot_sedes_lista |
| 702960 | Fecha mensaje inicial enviado |
| 704482 | Estado Shopify |
| 706204 | ClienteNotificacion |
| 707519 | Recogida en oficina 5 calls |
| 714714 | PRUEBA_BVA_bva_intencion_anterior |
| 717515 | FechaHoy |
| 720392 | Tiempo_recepcion_mensajes_LucidSales |
| 724482 | CreatedADDRESS |
| 728414 | PRUEBA_BVA_bva_productos |
| 728462 | Anuncio Facebook |
| 731835 | Recuperacion_carrito_lograda |
| 734146 | PRUEBA_BVA_bva_motivo_paso |
| 739664 | URLNotificacion |
| 740347 | Prompt Reconocimiento de imagenes |
| 741990 | Resumen_reparto |
| 742522 | Respuesta2 |
| 743912 | Calificacion_LucidSales |
| 748006 | PRUEBA_BVA_bva_respuesta |
| 751385 | PRUEBA_BVA_bva_entrega_texto |
| 753560 | Agentes _ LucidCalls |
| 761953 | Reparto calls |
| 764100 | PRUEBA_BVA_bot_contacto_proveedores |
| 764680 | Politicas_empresa_LucidSales |
| 764700 | json_lucid_sales |
| 768358 | PRUEBA_BVA_bva_hubo_pedido |
| 775233 | PRUEBA_BVA_bva_resumen_pedido |
| 777897 | Metodo_Pago |
| 778812 | PRUEBA_BVA_bva_etapa_pedido |
| 782573 | Cantidad_1 |
| 782825 | Horario de llamadas |
| 785456 | Estado_LucidSales |
| 786263 | La Paz |
| 792768 | Cantidad de devoluciones |
| 794406 | Direccion Origen |
| 798302 | Correo |
| 798852 | novedad_transportadora |
| 800234 | PRUEBA_BVA_bot_categorias |
| 802519 | Nombre agente calls reparto |
| 805777 | Producto_1 |
| 807119 | Tiempo de reintento de llamada |
| 807659 | Tiempo_entrega_LucidSales |
| 810992 | RespuestaImagen |
| 811077 | PRUEBA_BVA_bva_etapa_fecha |
| 813191 | Tipo_Compra |
| 813444 | Grupo Sanguineo |
| 818664 | Tipo_Pedido |
| 819303 | Objetivo de la llamada formateado |
| 819865 | PDF_IMAGEN |
| 822529 | Aceptacion politicas |
| 841476 | tempo_v2 |
| 844152 | Mercado |
| 846333 | PRUEBA_BVA_bva_funcion_ok |
| 851757 | Recogida en oficina 1 calls |
| 855241 | PRUEBA_BVA_bva_in_sede_por_confirmar |
| 859800 | PRUEBA_BVA_bva_sede_por_confirmar |
| 862923 | LucidVoice_Token |
| 863687 | producto_json_upsell |
| 868425 | PRUEBA_BVA_obs_categorias |
| 879019 | Nombre agente direccion erronea |
| 880500 | Resumen del pedido |
| 884189 | LucidVoice_ID |
| 887165 | Numero de reintentos |
| 892889 | ad_id_lucidsales |
| 899708 | DocClient |
| 899942 | Metodos de pago |
| 900015 | Fecha de reprogramacion |
| 900937 | Deseado 2 |
| 905740 | Tags_Shopify |
| 906291 | CreatedID |
| 906307 | PRUEBA_BVA_bva_acepta_sustitutos |
| 909734 | U1 ID |
| 911551 | Coordenadas |
| 919901 | Fecha datos guardados |
| 920690 | guia_transportadora |
| 921741 | Contexto para el agente |
| 922884 | PRUEBA_BVA_bva_accion |
| 925842 | Aplicar descuento Landing |
| 926799 | Estado_pedido |
| 930544 | Id_Producto3 |
| 931599 | NOMBRE CLI |
| 931967 | Sede |
| 945903 | Descripcion de imagen |
| 949063 | Cantidad_2 |
| 949352 | Reglas adicionales agente calls recogida oficina |
| 953613 | PRUEBA_BVA_fecha_ultimo_msg_cliente |
| 955476 | MonedaLucidSales |
| 956652 | ConsecutivoCRM |
| 957315 | Numero_cedula |
| 964143 | ID Unico |
| 967398 | PRUEBA_BVA_bva_es_festivo |
| 968337 | PRUEBA_BVA_bot_permiso_ofertas_activo |
| 968690 | Politicas Vencimiento |
| 969258 | PRUEBA_BVA_permiso_fecha |
| 983035 | JSON Guardar Tabla |
| 985279 | Numero Open |
| 985905 | FechaNac |
| 997454 | Productos recurrentes |
| 1007516 | U3 ADDRESS |
| 1009189 | PRUEBA_BVA_bva_pregunta_pendiente |

## Etiquetas (90)

| Id | Nombre |
|---|---|
| 102617 | PRUEBA_BVA_revisar_mensaje |
| 122553 | En Ventas |
| 125235 | Desarrollador |
| 128774 | Subido a Google Sheet |
| 132608 | CEDI.SIMPLE |
| 138723 | Novedad |
| 138829 | Devolucion realizada |
| 147661 | Registro |
| 163593 | Inactividad 2 |
| 192888 | RECOGER |
| 205094 | DesactivarMenu |
| 224148 | Fallo mensaje de confirmacion landing |
| 229536 | Marketing0001 |
| 246467 | PRUEBA_BVA_pedido_solicitado |
| 250283 | Shopify |
| 253919 | Guia generada |
| 282172 | Pedido modificado LucidSales |
| 309643 | MigracionContactos |
| 313989 | Inactividad 3 |
| 315406 | Marketing3 |
| 321668 | MenuDirecto |
| 330640 | Oficina |
| 364874 | NoSede |
| 366242 | Festivo |
| 366885 | MERCADO.SIMPLE |
| 376019 | Fallo al modificar pedido LucidSales |
| 389940 | EncuestaInvestigacion10 |
| 395077 | Carrito Landing |
| 403505 | Gerentes |
| 423273 | Bienvenida Enviada |
| 427827 | Compra realizada |
| 453705 | Entrega realizada |
| 463978 | Carmillion |
| 478331 | Contacto Secundario |
| 495855 | PRUEBA_BVA_atendido |
| 534648 | PRUEBA_BVA_entro_modo_humano |
| 542829 | Inactividad 1 |
| 550367 | PRUEBA_BVA_no_contactar |
| 564223 | Fallo al subir pedido LucidSales |
| 580233 | Marketing2 |
| 595838 | Marketing1 |
| 603134 | EncuestaInvestigacion1 |
| 605170 | Marketing0 |
| 623705 | Novedad solucionada |
| 632032 | Cliente |
| 634206 | Error al responder |
| 650229 | Mensaje politicas |
| 655207 | Pedido subido LucidSales |
| 673891 | PRUEBA_BVA_pedido_revisado |
| 680666 | Devuelto |
| 682954 | Pedido Confirmado |
| 688937 | CEDI |
| 689672 | LUCIDSALES |
| 695781 | EncuestaInvestigacionPro |
| 703475 | Not found |
| 721771 | PRUEBA_BVA_cliente_negocio |
| 725251 | Contacto reprogramado |
| 730676 | Prueba001 |
| 762468 | ced |
| 763466 | PRUEBA_BVA_queja |
| 791675 | Suscrito |
| 800008 | Reparto |
| 803289 | Pedido Subido a MasterShop |
| 810256 | CliGenerico |
| 822918 | PruebaLucidSales |
| 851410 | Subido Shopify |
| 857153 | Aceptadas |
| 865666 | Cl |
| 891101 | DOPM |
| 896589 | Contacto |
| 902773 | FH |
| 951332 | Agregado a Pedidos |
| 975731 | tempo |
| 1018144 | Mensaje_Inicial_Enviado_Ecommerce |
| 1025442 | Para subir a Mastershop |
| 1031981 | saludo |
| 1046573 | DOMI |
| 1070343 | Cliente no interesado |
| 1075745 | PRUEBA_BVA_pendiente_apertura |
| 1084246 | Compra Realizada Lucid Sales |
| 1089200 | Espera01 |
| 1093339 | Pendiente UpSell |
| 1094844 | PoliticasAceptadas |
| 1094974 | Entregado |
| 548897454547919 | Pedido |
| 768691683935982 | messenger_ads |
| 822101960303444 | ad_id.120236438683150104 |
| 1111212464455683 | ad_id.120234019679620104 |
| 1592795298770622 | ad_id.120232857830150104 |
| 6363241930446287 | Ad response |

## Equipos (10)

| Id | Nombre |
|---|---|
| 1054 | 3. FINALIZADAS GENERAL |
| 1061 | 1A. PENDIENTE CEDI |
| 1084 | 4. FUERA DE HORARIO |
| 1294 | 1. PENDIENTE GENERAL |
| 1464 | 3A. FINALIZADAS CEDI |
| 1477 | 2. MERCADO |
| 1714 | 2. CEDI |
| 1863 | 1B. PENDIENTE MERCADO |
| 1944 |  PRUEBA-BVA-ASESORES |
| 1995 | 3B. FINALIZADAS MERCADO |
