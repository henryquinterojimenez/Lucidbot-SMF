# Flujo «Main» (Mi Futuro v3 / ADDRESS)

- **Id**: 1770279923989 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-12 · **Nodos**: 20
- **Lo inicia**: ningún flujo de la carpeta; se espera la función de IA DOMI (ver `../recursos.md`), que usa «#3. DOMI O RECOGER».
- **Inicia**: «LoadUser» (1770280639554) y «CreateUserA» (1770280816312).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración. Libreta de hasta 3 direcciones por contacto.

## Nodos

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #4 (1778202471787) — paso inicial | Acciones | Añadir etiqueta `DOMI` · Pipelines «Add comment» en el embudo 713045 («CRM VENTAS»): «PEDIDO PARA DOMICILIO» | → Condition #2 |
| Condition #2 (1778595641734) | Condición | Etiquetas **es** `CEDI.SIMPLE`, `MERCADO.SIMPLE` (una sola regla con dos valores; no se comprobó en pantalla si exige ambas o cualquiera; en «Inicial» la misma regla se leyó como «cualquiera») | Sí: **sin salida** · No → Condition #1 |
| Condition #1 (1770279890830) | Condición, 4 ramas | `#Users` es 0 o sin valor → Send Message #2 · es 1 → lista de 1 dirección · es 2 → lista de 2 · es 3 → lista de 3 · otro → Send Message #2 | |
| Send Message #2 (1770280736807) | Mensaje | Campo `INACTIVIDAD` = ahora · «Por favor indiqueme los siguientes datos:» | → Start Flow #2 |
| Start Flow #2 (1770280756931) | Iniciar flujo | «CreateUserA» | — |
| Send Message #1 (1770280420187) | Lista de WhatsApp | `INACTIVIDAD` = ahora · etiqueta `MenuDirecto` · «Por favor elige a que direccion deseas recibir tu pedido.» · botón «DIRECCION» · filas: `{{U1 ID}}` / `{{U1 ADDRESS}}` → U1 · «Registrar» «Nueva direccion ➕» → CreateUserA · «Direccion temporal» «No se guarda» → Temp | |
| Send Message #1 (1770280614767) | Lista de WhatsApp | Igual, botón «Usuarios», con U1, U2, «Registrar», «Direccion Temporal» y «Borrar» «Borrar Direccion ❌» → lista de borrado de 2 | |
| Send Message #1 (1770280639777) | Lista de WhatsApp | Igual, botón «DIRECCION», con U1, U2, U3, «Direccion Temporal» y «Borrar» → lista de borrado de 3 (sin «Registrar»: máximo 3 direcciones) | |
| Actions #1 (1770280666129 / …690201 / …698235) | Acciones | Campo `Loader` = «U1» / «U2» / «U3» · quitar etiqueta `MenuDirecto` | → Start Flow #1 (LoadUser) |
| Actions #1 (1770280964496) | Acciones | `Loader` = «Temp» · quitar `MenuDirecto` | → Start Flow #2 (CreateUserA) |
| Start Flow #1 (1770280015128) | Iniciar flujo | «LoadUser» | — |
| Send Message #1 (1770284161282 / 1770284035671) | Lista de WhatsApp | «Por favor elige la direccion a borrar» · filas `{{U1 ID}}❌`, `{{U2 ID}} ❌` (y `{{U3 ID}} ❌` en la de 3) | → Actions #2 de cada una |
| Actions #2 (1770284230708) | Acciones | Limpiar `U1 Name`, `U1 ADDRESS`, `U1 Data`, `U1 ID` | → Actions #3 (…488123) |
| Actions #3 (1770284488123) | Acciones | Copiar U2 → U1 (`Name`, `ADDRESS`, `Data`, `ID`) | → Actions #2 (…413681) |
| Actions #2 (1770284413681) | Acciones | Limpiar los cuatro campos de U2 | → Actions #3 (…577302) |
| Actions #3 (1770284577302) | Acciones | Copiar U3 → U2 | → Actions #2 (…464690) |
| Actions #2 (1770284464690) | Acciones | Limpiar los cuatro campos de U3 · `#Users` − 1 | → Condition #1 |

## Observaciones (interpretación)
- Con etiqueta `CEDI.SIMPLE` o `MERCADO.SIMPLE` el flujo se detiene tras marcar `DOMI` y comentar la tarjeta: **no pide dirección ni pasa a medio de pago**. Parece el «modo simple»: el asesor sigue a mano. Sin esas etiquetas se usa la libreta de direcciones.
- Al borrar con solo 2 direcciones se ejecuta la misma cadena de 3 (copia U3 vacío a U2 y resta 1).
- Guarda direcciones de entrega en campos del contacto (`U1`–`U3`): son datos personales; aquí solo constan los nombres de los campos.
