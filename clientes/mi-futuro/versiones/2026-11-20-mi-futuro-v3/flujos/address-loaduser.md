# Flujo «LoadUser» (Mi Futuro v3 / ADDRESS)

- **Id**: 1770280639554 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-07 · **Nodos**: 7
- **Lo inicia**: «Main» y «CreateUserB» (ADDRESS).
- **Inicia**: «#4. METODO DE PAGO» (1778197587724).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1770280856774) — primero | Condición, 4 ramas | `Loader` es «U1» / «U2» / «U3» / «Temp» | → la acción de cada caso · ninguna: sin salida |
| Actions #1 (1770281080484 / …129229 / …148549) | Acciones | `LoadedADDRESS` = `{{Un ADDRESS}}` · `LoadedID` = `{{Un ID}}` (n = 1, 2, 3) | → Start Flow #1 |
| Actions #1 (1770282410773) | Acciones | `LoadedADDRESS` = `{{CreatedADDRESS}}` · `LoadedID` = `{{CreatedID}}` | → Actions #1 (limpieza) |
| Actions #1 (1770282775783) | Acciones | Limpiar `CreatedUser`, `CreatedADDRESS`, `CreatedData`, `CreatedID` | → Start Flow #1 |
| Start Flow #1 (1778205622349) | Iniciar flujo | «#4. METODO DE PAGO» | — |

Deja la dirección elegida en `LoadedADDRESS` (la que luego usa «#6. PEDIDO LISTO PARA ENTREGA» como destino del domicilio) y pasa al medio de pago.
