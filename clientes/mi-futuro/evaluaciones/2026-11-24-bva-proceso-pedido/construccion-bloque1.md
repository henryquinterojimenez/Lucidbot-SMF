# Construcción del bloque 1 — proceso de pedido y corporativos (2026-11-24)

> Cliente mi-futuro · cuenta 1207246 · carpeta de prueba PRUEBAS-BVA-2026-11 (855269) · tarea T-20261120-01.
> Diseño: `propuestas/2026-11-24-bva-proceso-pedido/` (propuesta.md §6 bloque 1, §13 C-1..C-6; diseno/flujos.json; diseno/mensajes.md; diseno/cambios-agente-postventa.md).
> Política: `cli.py permitir mi-futuro prueba_sandbox --recurso lucidbot:1207246:carpeta:855269:PRUEBAS-BVA-2026-11` → PERMITIDO. Nada se envió a nadie; ningún flujo quedó encendido.

## 1. Flujos nuevos (8)

| Flujo | Id | Qué hace (resumen) |
|---|---|---|
| PRUEBA-BVA-CORPORATIVO | 1795538970045 | Cliente corporativo: pasa directo a asesor (M-CORP-DENTRO / M-CORP-FUERA / M-CORP-FUERA-CORTO), nota interna, Continuación y aviso solo a «Admin TICDS» |
| PRUEBA-BVA-MARCAR-CORPORATIVO | 1795538993326 | Marca el contacto de prueba: etiqueta `PRUEBA_BVA_cliente_negocio` + `decl_tipo_cliente = corporativo` |
| PRUEBA-BVA-DESMARCAR-CORPORATIVO | 1795539016400 | Quita la marca anterior |
| PRUEBA-BVA-CARGAR-PEDIDO-SINTETICO | 1795539057160 | Llena los campos del pedido con datos sintéticos para las pruebas |
| PRUEBA-BVA-ALISTADO | 1795539068172 | El alistador termina: etapa `alistado` |
| PRUEBA-BVA-PREFACTURA | 1795539079694 | Etapa `prefactura_enviada` + M-PREFACTURA (ventana de 24 h) |
| PRUEBA-BVA-PREFACTURA-OK | 1795539102455 | Etapa `prefactura_aceptada` + fecha; si «Interactuado en las últimas 24h» → M-PREFACTURA-OK; en todo caso nota N-PREFACTURA-OK |
| PRUEBA-BVA-ORDEN-DOMICILIO | 1795539113298 | Si `bva_modalidad` no es «domicilio» → nota N-ORDEN-NO-DOMI. Si es domicilio → etapa `listo_despacho`, fecha, nota N-ORDEN-DOMICILIO (orden para copiar al domiciliario; **el bot no la envía**), Continuación y aviso a «Admin TICDS» |

## 2. Cambios en flujos construidos (releídos tras recargar)

| Flujo | Cambio |
|---|---|
| PRUEBA-BVA-ENTRADA (1795412176129) | Nueva **Condición #5** entre «modo dentro/fuera» y la Condición #3 (multimedia): rama 1 = etiqueta `PRUEBA_BVA_cliente_negocio` **y** `decl_tipo_cliente Es corporativo` → Iniciar Flujo PRUEBA-BVA-CORPORATIVO; si no → Condición #3 (como antes). Las dos Acciones de modo (dentro y fuera) apuntan ahora a la #5. Grafo comprobado con el editor tras recargar |
| PRUEBA-BVA-ETAPA-ALISTANDO (1795412549772) | En Acciones #1, antes del mensaje: nota N-ALISTAR (sin la mención del bloque 2 a `bva_novedad_txt`), Marcar Conversación como Continuación y Notificar a Administradores solo a «Admin TICDS» |
| PRUEBA-BVA-ETAPA-LISTO (1795412606338) | Rama recoger: nueva condición `bva_sede` «Tiene algún valor» → mensaje actual («… en la sede {{sede}}.»); si no → M-ETAPA-LISTO-RECOGER-SIN-SEDE. Rama domicilio sin cambios |
| PRUEBA-BVA-AG-POSTVENTA (agente 894346) | CONTEXTO con las 4 etapas nuevas; regla 1 con las frases de alistado, prefactura_enviada (aceptación → motivo `estado_pedido`, C-4), prefactura_aceptada y listo_despacho; ejemplo §3 añadido. 2352 → 2971 caracteres, releído tras recargar. Copia previa: `copia-prompt-ag-postventa-antes-1.10.md` |

## 3. Correcciones C-1..C-6 comprobadas en el editor

- C-1: existen «Marcar Conversación como Continuación», «Asignar conversación a un administrador» y el criterio «Etiquetas» en Condición (la etiqueta PRUEBA_BVA_cliente_negocio aparece en la lista). No hizo falta ninguna sustitución.
- «Notificar a Administradores» permite elegir destinatarios y texto (H-30): se usó solo «Admin TICDS».

## 4. Desviaciones y límites (honestos)

- **Paso 1.6 incompleto**: no se anotaron las versiones vigentes de ENTRADA, ETAPA-ALISTANDO y ETAPA-LISTO antes de cambiarlas. Reversión por la vía manual: quitar los pasos listados en §2 (son pocos y están descritos arriba) o usar «Versiones del Flujo» eligiendo la versión anterior al 2026-11-24 ~12:15.
- La nota N-ALISTAR quedó sin la frase del bloque 2 (campo `bva_novedad_txt` y flujo NOVEDAD), que aún no existen.
- Nada probado con mensajes todavía: la sesión 1.13 queda para después de las 16:30 (hora de Bogotá) y después de resolver V2-PP-01..03.

## 5. Estado final comprobado

- 37 flujos en la carpeta 855269, **todos apagados** (Estado y Bandeja de Entrada), leído en las 4 páginas de la lista a las 12:35 (Bogotá).
- Publicaciones con aviso «Éxito» y relectura tras recargar en: PREFACTURA-OK, ORDEN-DOMICILIO, ENTRADA, ETAPA-ALISTANDO, ETAPA-LISTO; agente guardado y releído.
