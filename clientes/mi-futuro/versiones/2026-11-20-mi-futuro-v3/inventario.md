# Inventario de la carpeta «Mi Futuro v3» (cuenta 1207246) — lectura del 2026-11-20

Tarea T-20261120-02 · solo lectura · evidencia: **observado en la configuración** (no es confirmación del negocio ni prueba de ejecución).

Carpetas: `Mi Futuro v3` (136283) → `ADDRESS` (375566), `DIVISION` (857353), `MANUALES` (127075) → `DOMI O RECOGER` (345962), `Finalizados` (360136), `METODO DE PAGO` (717685). **30 flujos.**

Otras carpetas vistas: la carpeta raíz «Sedes» (468428) está **vacía**. «Flujos Mi Futuro» no se abrió: ningún flujo de v3 inicia flujos de ella.

## Tabla

«Estado» y «Bandeja» son los interruptores del listado. «Borrador» = el panel marca que el flujo tiene cambios sin publicar (`has_draft`); en esos casos el editor puede mostrar el borrador y no lo publicado. «Modificado» en UTC.

| # | Flujo | Carpeta | Id | Estado | Bandeja | Borrador | Modificado | Nodos | Inicia a | Lo inicia |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Inicial | v3 | 1778196538813 | activo | no | no | 2026-08-09 22:48 | 27 | Flujo Principal - LucidSales (fuera), Espera, Cerrar, FLUJO FUERA DE HORARIO; por IA: ASESOR, VACANTE, Conectar_Asesor (rama A) y además COTIZAR, VENTA, Finalizar (rama B) | Respaldo de la cuenta |
| 2 | Sedes | v3 | 1778199663089 | activo | no | **sí** | 2026-06-04 07:42 | 23 | Division, Cerrar, Fin Silencioso (fuera) | **Nadie** entre lo leído |
| 3 | Division | v3 | 1778200043494 | activo | no | no | 2026-05-22 21:24 | 8 | por IA: ASESOR, COTIZAR, VACANTE, VENTA | Sedes |
| 4 | Espera | v3 | 1778579967931 | activo | no | no | 2026-05-12 13:03 | 5 | — | Inicial (Intentos > 1); función Conectar_Asesor |
| 5 | Main | ADDRESS | 1770279923989 | activo | no | no | 2026-05-12 14:21 | 20 | LoadUser, CreateUserA | función DOMI |
| 6 | CreateUserA | ADDRESS | 1770280816312 | activo | no | no | 2026-05-11 21:31 | 5 | por IA: GuardarDATOSv3_A, GuardarDATOSv3_B | Main |
| 7 | LoadUser | ADDRESS | 1770280639554 | activo | no | no | 2026-05-08 02:00 | 7 | #4. METODO DE PAGO | Main, CreateUserB |
| 8 | CreateUserB | ADDRESS | 1770282177241 | activo | no | no | 2026-05-08 00:15 | 10 | LoadUser | funciones GuardarDATOSv3_A y _B |
| 9 | FLUJO FUERA DE HORARIO | DIVISION | 1786314177338 | activo | no | no | 2026-08-09 22:45 | 5 | Cerrar | Inicial |
| 10 | FLUJO ASESOR | DIVISION | 1778200476008 | activo | no | **sí** | 2026-08-09 22:22 | 3 | — | función ASESOR |
| 11 | FLUJO VENTAS | DIVISION | 1778200461069 | activo | no | **sí** | 2026-08-09 22:08 | 8 | — | función VENTA |
| 12 | FLUJO VACANTES | DIVISION | 1778200487658 | activo | no | no | 2026-06-19 20:48 | 6 | Cerrar | función VACANTE |
| 13 | FLUJO INFORMACION | DIVISION | 1779250951088 | activo | no | no | 2026-05-22 15:48 | 2 | por IA: Conectar_Asesor | **Nadie** entre lo leído |
| 14 | FLUJO COTIZAR | DIVISION | 1778200468055 | activo | no | no | 2026-05-12 09:51 | 7 | — | función COTIZAR |
| 15 | #1. CONFIRMAR PEDIDO | MANUALES | 1778197264633 | activo | **sí** | no | 2026-05-21 17:39 | 9 | — | asesor (bandeja) |
| 16 | #2. PEDIDO ALISTANDO | MANUALES | 1778197279610 | activo | **sí** | no | 2026-05-21 17:39 | 3 | — | asesor (bandeja) |
| 17 | #3. DOMI O RECOGER | MANUALES | 1778201922345 | activo | **sí** | no | 2026-05-21 | 3 | por IA: RECOGER, DOMI | asesor (bandeja) |
| 18 | #4. METODO DE PAGO | MANUALES | 1778197587724 | activo | **sí** | no | 2026-05-21 | 2 | por IA: DATAFONO, EFECTIVO, TRANSFERENCIA (**las tres sin flujo**) | LoadUser; asesor (bandeja) |
| 19 | #5. TRANSFERENCIA CONFIRMADA -- SOLO DOMI | MANUALES | 1778197560292 | activo | **sí** | no | 2026-05-21 | 2 | #6. PEDIDO LISTO PARA ENTREGA | asesor (bandeja) |
| 20 | #6. PEDIDO LISTO PARA ENTREGA | MANUALES | 1778197660550 | activo | **sí** | no | 2026-05-21 | 8 | — (solicitud externa a Citixen) | #5; asesor (bandeja) |
| 21 | #7. PEDIDO FINALIZADO | MANUALES | 1778197678556 | activo | **sí** | **sí** | 2026-08-09 15:08 | 3 | Cierre EXITOSO | asesor (bandeja) |
| 22 | PEDIDO DIA SIGUIENTE | MANUALES | 1779400899077 | activo | **sí** | no | 2026-05-21 22:03 | 3 | — | asesor (bandeja) |
| 23 | Recoger Pedido | DOMI O RECOGER | 1778202303120 | activo | no | no | 2026-05-11 | 2 | — | función RECOGER |
| 24 | Cerrar | Finalizados | 1778199416107 | activo | no | no | 2026-08-09 | 2 | — | Inicial, Sedes, FLUJO FUERA DE HORARIO, FLUJO VACANTES, Cierre PERDIDO |
| 25 | Cierre EXITOSO | Finalizados | 1778197699797 | activo | **sí** | no | 2026-08-09 | 7 | — | #7; asesor (bandeja) |
| 26 | Cierre OTRO | Finalizados | 1781900853599 | **inactivo** | no | **sí** | 2026-06-19 | 1 (vacío) | — | nadie |
| 27 | Cierre PERDIDO | Finalizados | 1778197710721 | activo | **sí** | no | 2026-06-19 | 6 | Cerrar | asesor (bandeja) |
| 28 | Transferencia | METODO DE PAGO | 1778202942594 | activo | no | no | 2026-05-07 | 3 | — | **Nadie** (la función TRANSFERENCIA no tiene flujo) |
| 29 | Datafono | METODO DE PAGO | 1778202949350 | activo | no | no | 2026-05-07 | 4 | — | **Nadie** (la función DATAFONO no tiene flujo) |
| 30 | Efectivo | METODO DE PAGO | 1778202959705 | activo | no | no | 2026-05-07 | 4 | — | **Nadie** (la función EFECTIVO no tiene flujo) |

Fichas: `flujos/` (una por flujo; los de ADDRESS llevan prefijo `address-` y los de MANUALES `manuales-`). Prompts: `prompts/`. Funciones, campos, etiquetas y equipos: `recursos.md`.

## Flujos de fuera de la carpeta alcanzados desde v3

| Flujo | Id | Desde | Lectura |
|---|---|---|---|
| Flujo Principal - LucidSales | 1755735819495 | Inicial (solo con etiqueta `PruebaLucidSales`) | **No legible**: el panel lo marca como no editable para esta cuenta (protegido). No se intentó abrir |
| Fin Silencioso | 1750826118649 | Sedes («❌ Finalizar») | Leído por encima: 1 nodo. Quita las etiquetas `En Ventas`, `Compra realizada`, `FH`, `Pedido Confirmado`; quita la continuación; limpia 8 campos (`JSON RESUMEN PEDIDO`, `JSON pedido api`, `MetodoPago`…); transfiere a bot. No envía mensaje ni archiva |
| 0010 --- Finalizacion --- | 1729548708809 | Función `Finalizar`, conectada como herramienta a OpenAI B y C de «Inicial» (los prompts prohíben usarla) | Leído por encima: 3 nodos. Mensajes «✅ ¡Gracias por preferirnos, {{Nombres}}!⏎⏎🛒 Supermercado Mi Futuro y Don Campo siempre a tu servicio 😊» y «Este chat ha sido finalizado. 😊Si tienes alguna duda no dudes en escribirnos. 🛒»; limpia etiquetas y campos; quita tarea, pasa a bot y archiva |

## Cómo se encadenan (texto)

```
ENTRADA (mensaje libre) ──► respaldo de la cuenta ──► INICIAL
  ¿etiqueta PruebaLucidSales? ─ sí ─► Flujo Principal - LucidSales (protegido, fuera de v3)
  no ─► acciones (modo bot, etiqueta DesactivarMenu, Intentos=0, Hojas de Google) ─► BIENVENIDA
       ─► festivos/horario (lun–sáb 06:00–16:30; dom y festivos 06:00–12:30; 1-ene: mensaje y Cerrar)
       ├─ FUERA ─► aviso 🌙 ─► espera ─► «seguimos fuera» ─► FLUJO FUERA DE HORARIO
       │            (equipo 4. FUERA DE HORARIO, 12 h en bot ─► humano por reparto ─► 11 h ─► Cerrar)
       └─ DENTRO
            ├─ etiqueta CEDI.SIMPLE o MERCADO.SIMPLE ─► IA A (horarios / saludo / deriva)
            │     ├─ Conectar_Asesor ─► ESPERA (equipos 1A CEDI / 1B MERCADO / 1 GENERAL, a humano, sin mensaje)
            │     ├─ ASESOR ─► FLUJO ASESOR («Uno de nuestros asesores…», CRM OTRO, reparto entre 8)
            │     ├─ VACANTE ─► FLUJO VACANTES (correo de hojas de vida, CRM OTRO, Cerrar a los 2 min)
            │     └─ 2.ª respuesta de texto (Intentos > 1) ─► ESPERA
            └─ sin etiqueta de sede ─► IA B (horarios de 11 sedes / saludo / deriva; sin contador)
                  ├─ VENTA ─► FLUJO VENTAS (IA «un asesor le confirma», CRM VENTAS etapa 2, equipo 2. MERCADO / 2. CEDI según Sede)
                  ├─ COTIZAR ─► FLUJO COTIZAR («En unos momentos alguien te ayudara…», misma tarjeta y equipos)
                  ├─ VACANTE ─► FLUJO VACANTES
                  ├─ ASESOR ─► FLUJO ASESOR
                  └─ Finalizar ─► 0010 --- Finalizacion --- (fuera de v3; prohibida por el prompt)

A MANO, por el asesor, desde la bandeja (carpeta MANUALES):
  #1 CONFIRMAR PEDIDO (IA resume pedido y precios del historial; CRM etapa 3; equipo 2. CEDI / 2. MERCADO)
  #2 PEDIDO ALISTANDO («Soy {{admin_name}}…», «🔔 Quédate pendiente…»; CRM etapa 6, ganada)
  #3 DOMI O RECOGER (IA pregunta) ─ RECOGER ─► Recoger Pedido (etiqueta RECOGER)
                                  └ DOMI ─► ADDRESS/Main ─► CreateUserA ─► (GuardarDATOSv3_A/_B) ─► CreateUserB ─► LoadUser ─► #4
  #4 METODO DE PAGO (IA pregunta) ─ DATAFONO / EFECTIVO / TRANSFERENCIA ─► (funciones sin flujo: aquí se corta)
  #5 TRANSFERENCIA CONFIRMADA ─► #6 PEDIDO LISTO PARA ENTREGA
        DOMI ─► solicitud a Citixen ─► «ya salió con tu mercado» ─► humano, CRM etapa 5
        RECOGER ─► «Tu pedido ya está listo para recoger» ─► CRM etapa 10
  #7 PEDIDO FINALIZADO («Gracias por su compra…») ─► Cierre EXITOSO (equipo 3A/3B/3, CRM etapa 7 ganada, archiva)
  Cierre PERDIDO (CRM etapa 8 perdida) ─► Cerrar
  PEDIDO DIA SIGUIENTE (CRM etapa 11)

SIN ENTRADA CONOCIDA: Sedes ─► Division ─► (ASESOR, COTIZAR, VACANTE, VENTA); FLUJO INFORMACION («Don Campo»);
                      Transferencia, Datafono, Efectivo; Cierre OTRO (vacío e inactivo).
```

«Sin entrada conocida» quiere decir: no lo inicia ningún flujo de la carpeta, ninguna de las 37 funciones de IA, ninguna de las 2 palabras clave de la raíz, ninguna de las 10 reglas (todas inactivas) ni de las 2 secuencias. No se revisaron los otros 169 flujos de la cuenta ni las carpetas de palabras clave «Lucid Sales (V3 Pro)» y «LucidCalls - LucidSales».
