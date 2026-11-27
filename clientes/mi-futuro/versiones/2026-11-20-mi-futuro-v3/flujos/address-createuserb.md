# Flujo «CreateUserB» (Mi Futuro v3 / ADDRESS)

- **Id**: 1770282177241 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-07 · **Nodos**: 10
- **Lo inicia**: ningún flujo directamente; se espera que lo disparen las funciones de IA de «CreateUserA» (GuardarDATOSv3_A / GuardarDATOSv3_B; ver `../recursos.md`).
- **Inicia**: «LoadUser» (1770280639554).
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #2 (1778199258526) — primero | Condición | `ID CLI` tiene algún valor | Sí → Condition #1 (…911149) · No → Actions #4 |
| Actions #4 (1778199228622) | Acciones | `ID CLI` = `{{CreatedUser}}` | → Condition #1 (…911149) |
| Condition #1 (1770282911149) | Condición | `Loader` es «Temp» | Sí → Actions #3 (no guarda) · No → Condition #1 (…99522) |
| Condition #1 (177028299522) | Condición, 3 ramas | `#Users` es 0 **y** sin valor (`global_oprt` 0) → U1 · es 1 → U2 · es 2 → U3 · ninguna → U1 | |
| Actions #2 (1770282982764 / 1770283054782 / 1770283056198) | Acciones | `Un ADDRESS` = `{{CreatedADDRESS}}` · `Un ID` = `{{CreatedID}}` · `Loader` = «Un» · `#Users` = n | → Actions #1 |
| Actions #1 (177028323678) | Acciones | Limpiar `CreatedUser`, `CreatedADDRESS`, `CreatedData`, `CreatedID` | → Actions #3 |
| Actions #3 (1770283812841) | Acciones | Quitar etiqueta `MenuDirecto` | → Start Flow #1 |
| Start Flow #1 (1770282966580) | Iniciar flujo | «LoadUser» | — |

Interpretación:
- Con `Loader` = «Temp», la dirección temporal no se guarda en la libreta, pero «LoadUser» sí la copia a `LoadedADDRESS`.
- La primera rama de `#Users` exige «es 0» **y** «sin valor» a la vez (imposible); el caso cae en la salida negativa, que apunta al mismo destino, así que el resultado es el esperado por casualidad.
- `ID CLI` guarda «nombre e ID de cliente» en un solo campo de texto.
