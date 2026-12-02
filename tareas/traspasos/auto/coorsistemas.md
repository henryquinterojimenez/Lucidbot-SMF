# Traspaso automático · T-20261120-01 · mi-futuro

**Fecha**: 2026-12-01T12:38:37-05:00 · **Equipo**: coorsistemas · **Origen**: auto:session_end · **Estado**: en_curso

**Objetivo**: Mi Futuro: construir y corregir el BVA v2 en la carpeta de pruebas (855269), monitoreo de 72 h y diseño de gustos, datos, tablero y BI

> Guardado automático: hereda el último traspaso manual (tareas/traspasos/2026-12-01T123610-coorsistemas-T-20261120-01.md) y actualiza el estado de Git.

## Terminado
- PA-01 en BVA-PEDIDO-LISTO publicado: acción vacía eliminada y copias a decl_sede_preferida, decl_modalidad, decl_zona y obs_fecha_ultimo_pedido (fecha/hora de la acción). Releído: 9 acciones, has_draft 0
- C-03 (ventana de 24 h) publicado y releído en BVA-TOMAR, ETAPA-LISTO, ETAPA-ALISTANDO, ETAPA-PAGO y ETAPA-ENTREGA, con nota interna al asesor fuera de ventana. Todos apagados
- Monitoreo: procedimiento ajustado. No se carga la bandeja (MON-05: abre sola la conversación más reciente); métricas desde Reportes y el Registro de errores. Hallazgos MON-01 a MON-08 en el registro
- Diseño de gustos y ofertas (3 capas) aprobado por Henry y escrito
- Diseño de la fase 2 (Postgres, escritura y lectura en tiempo real, SIESA de solo lectura, tablero con indicadores en tiempo real, BI de facturas) escrito
- Editor de plantillas de WhatsApp cerrado sin guardar; siguen las mismas 15 plantillas

## Propuesto
- Cambio de autorización con los nombres finales sin PRUEBA (106 recursos) y 15 recursos de gustos, comprobado con politica.permitir (121 de 121 nuevos permitidos con los archivos propuestos)
- 3 plantillas de utilidad: bva_retoma_pedido, bva_estado_pedido, bva_aviso_equipo (textos en correcciones-2026-11-30.md)
- Batería de pruebas de la tarde en sesion-pruebas-2026-12-01.md

## Pendiente
- Henry: copiar politica.json y autorizacion-2026-11-29-acceso-completo.json desde propuestas/2026-12-01-nombres-finales-bva/; después Claude renombra en el panel y reescribe las referencias PRUEBA_BVA
- Henry: confirmar los textos de las 3 plantillas; Claude las crea cuando las capturas de Chrome respondan
- Claude: C-03 en ETAPA-PERDIDO, FINALIZADO, PAGO-VERIFICADO, DIA-SIGUIENTE y REVISADO
- Claude: borrar el nodo vacío «Acciones #3» de ETAPA-LISTO (limpieza PA-02)
- Claude: copia del pago a decl_pago_habitual con condición (sin crédito); C-04; F-01, F-02 y F-03; reasignación si el asesor no responde (MON-07)
- Claude con Henry: batería de pruebas después de las 16:30 con su WhatsApp Web y evaluación independiente
- Henry: decisiones de la fase 2 (alojamiento, promociones, acceso a SIESA, datos personales, prioridad) y de §8 de la autoauditoría
- Henry: quiénes son los 3 usuarios con conversaciones asignadas y 0 mensajes (MON-07)
- Claude, si Henry lo aprueba: endurecer politica.py (difusion_masiva en SIEMPRE_PROHIBIDAS; operaciones propias para SIESA y la base de datos)

## Decisiones
- Henry 2026-12-01: elegir conversaciones solo del filtro de cerradas (luego en pausa por MON-05)
- Henry 2026-12-01: aplicar las tres capas de gustos y ofertas
- Henry 2026-12-01: fase 2 con Postgres, n8n o solicitud externa, SIESA de solo lectura, tablero con indicadores en tiempo real y BI de facturas
- Henry 2026-12-01: los nombres no deben decir prueba
- Henry 2026-12-01: crear ya plantillas de utilidad o servicio en Meta

## Evidencias
- `clientes/mi-futuro/propuestas/[SECRETO]/correcciones-2026-11-30.md`
- `clientes/mi-futuro/propuestas/[SECRETO]/sesion-pruebas-2026-12-01.md`
- `clientes/mi-futuro/propuestas/[SECRETO]/diseno/gustos-y-ofertas.md`
- `clientes/mi-futuro/propuestas/2026-12-01-nombres-finales-bva/LEEME.md`
- `clientes/mi-futuro/propuestas/2026-12-01-datos-tablero-bi/diseno.md`
- `clientes/mi-futuro/monitoreo/2026-11-30-72h/registro.md`

## Pruebas
- python -m unittest discover -s pruebas: 903 pruebas, 1 falla (test_comprobar_h8_h5a, pendiente de Henry en .claude/settings.json), 1 omitida
- politica.permitir con los archivos propuestos: 106 de 106 nombres finales y 15 de 15 recursos de gustos permitidos; con los vigentes, 0; difusion_masiva sigue bloqueada

## Bloqueos
- Las capturas de Chrome se cuelgan a ratos en el editor de flujos y de plantillas (timeout de CDP); sin captura no se edita

## Siguiente acción
Terminar C-03 en las 5 ETAPA que faltan y, después de las 16:30, correr la batería de pruebas con Henry

## Estado de Git (local)
- Rama: main · HEAD: 2c86a0f
- Sincronización: 0 commit(s) sin subir, 0 sin bajar (según el último fetch); 1 archivo(s) con cambios sin commit
- Cambios sin commit: `areas/traspasos/auto/coorsistemas.md`
- Guardar este archivo **no** significa que esté en GitHub.

<!-- traspaso-json
{
 "tarea_id": "T-20261120-01",
 "objetivo": "Mi Futuro: construir y corregir el BVA v2 en la carpeta de pruebas (855269), monitoreo de 72 h y diseño de gustos, datos, tablero y BI",
 "cliente": "mi-futuro",
 "estado": "en_curso",
 "siguiente_accion": "Terminar C-03 en las 5 ETAPA que faltan y, después de las 16:30, correr la batería de pruebas con Henry",
 "terminado": [
  "PA-01 en BVA-PEDIDO-LISTO publicado: acción vacía eliminada y copias a decl_sede_preferida, decl_modalidad, decl_zona y obs_fecha_ultimo_pedido (fecha/hora de la acción). Releído: 9 acciones, has_draft 0",
  "C-03 (ventana de 24 h) publicado y releído en BVA-TOMAR, ETAPA-LISTO, ETAPA-ALISTANDO, ETAPA-PAGO y ETAPA-ENTREGA, con nota interna al asesor fuera de ventana. Todos apagados",
  "Monitoreo: procedimiento ajustado. No se carga la bandeja (MON-05: abre sola la conversación más reciente); métricas desde Reportes y el Registro de errores. Hallazgos MON-01 a MON-08 en el registro",
  "Diseño de gustos y ofertas (3 capas) aprobado por Henry y escrito",
  "Diseño de la fase 2 (Postgres, escritura y lectura en tiempo real, SIESA de solo lectura, tablero con indicadores en tiempo real, BI de facturas) escrito",
  "Editor de plantillas de WhatsApp cerrado sin guardar; siguen las mismas 15 plantillas"
 ],
 "propuesto": [
  "Cambio de autorización con los nombres finales sin PRUEBA (106 recursos) y 15 recursos de gustos, comprobado con politica.permitir (121 de 121 nuevos permitidos con los archivos propuestos)",
  "3 plantillas de utilidad: bva_retoma_pedido, bva_estado_pedido, bva_aviso_equipo (textos en correcciones-2026-11-30.md)",
  "Batería de pruebas de la tarde en sesion-pruebas-2026-12-01.md"
 ],
 "pendiente": [
  "Henry: copiar politica.json y autorizacion-2026-11-29-acceso-completo.json desde propuestas/2026-12-01-nombres-finales-bva/; después Claude renombra en el panel y reescribe las referencias PRUEBA_BVA",
  "Henry: confirmar los textos de las 3 plantillas; Claude las crea cuando las capturas de Chrome respondan",
  "Claude: C-03 en ETAPA-PERDIDO, FINALIZADO, PAGO-VERIFICADO, DIA-SIGUIENTE y REVISADO",
  "Claude: borrar el nodo vacío «Acciones #3» de ETAPA-LISTO (limpieza PA-02)",
  "Claude: copia del pago a decl_pago_habitual con condición (sin crédito); C-04; F-01, F-02 y F-03; reasignación si el asesor no responde (MON-07)",
  "Claude con Henry: batería de pruebas después de las 16:30 con su WhatsApp Web y evaluación independiente",
  "Henry: decisiones de la fase 2 (alojamiento, promociones, acceso a SIESA, datos personales, prioridad) y de §8 de la autoauditoría",
  "Henry: quiénes son los 3 usuarios con conversaciones asignadas y 0 mensajes (MON-07)",
  "Claude, si Henry lo aprueba: endurecer politica.py (difusion_masiva en SIEMPRE_PROHIBIDAS; operaciones propias para SIESA y la base de datos)"
 ],
 "decisiones": [
  "Henry 2026-12-01: elegir conversaciones solo del filtro de cerradas (luego en pausa por MON-05)",
  "Henry 2026-12-01: aplicar las tres capas de gustos y ofertas",
  "Henry 2026-12-01: fase 2 con Postgres, n8n o solicitud externa, SIESA de solo lectura, tablero con indicadores en tiempo real y BI de facturas",
  "Henry 2026-12-01: los nombres no deben decir prueba",
  "Henry 2026-12-01: crear ya plantillas de utilidad o servicio en Meta"
 ],
 "evidencias": [
  "`clientes/mi-futuro/propuestas/[SECRETO]/correcciones-2026-11-30.md`",
  "`clientes/mi-futuro/propuestas/[SECRETO]/sesion-pruebas-2026-12-01.md`",
  "`clientes/mi-futuro/propuestas/[SECRETO]/diseno/gustos-y-ofertas.md`",
  "`clientes/mi-futuro/propuestas/2026-12-01-nombres-finales-bva/LEEME.md`",
  "`clientes/mi-futuro/propuestas/2026-12-01-datos-tablero-bi/diseno.md`",
  "`clientes/mi-futuro/monitoreo/2026-11-30-72h/registro.md`"
 ],
 "pruebas": [
  "python -m unittest discover -s pruebas: 903 pruebas, 1 falla (test_comprobar_h8_h5a, pendiente de Henry en .claude/settings.json), 1 omitida",
  "politica.permitir con los archivos propuestos: 106 de 106 nombres finales y 15 de 15 recursos de gustos permitidos; con los vigentes, 0; difusion_masiva sigue bloqueada"
 ],
 "bloqueos": [
  "Las capturas de Chrome se cuelgan a ratos en el editor de flujos y de plantillas (timeout de CDP); sin captura no se edita"
 ],
 "fecha": "2026-12-01T12:38:37-05:00",
 "equipo": "coorsistemas",
 "origen": "auto:session_end",
 "git": {
  "rama": "main",
  "head": "2c86a0f",
  "upstream": "origin/main",
  "cambios": [
   "areas/traspasos/auto/coorsistemas.md"
  ],
  "sincronizacion": "0 commit(s) sin subir, 0 sin bajar (según el último fetch); 1 archivo(s) con cambios sin commit",
  "sincronizado": false
 },
 "heredado_de": "tareas/traspasos/2026-12-01T123610-coorsistemas-T-20261120-01.md",
 "huella": "33e5c4cf8a9f3537"
}
-->
