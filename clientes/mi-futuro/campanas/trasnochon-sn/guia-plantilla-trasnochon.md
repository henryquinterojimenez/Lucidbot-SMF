# Guía: crear la plantilla `trasnochon_sierra_nevada_30nov` en LucidBot

Para Henry. Formulario leído en el panel el 2026-11-29, ~01:30 (se abrió y se canceló sin guardar). La plantilla la crea y la envía a revisión Henry; Claude no la guarda.

## Antes de empezar
- Imagen: `clientes/mi-futuro/campanas/trasnochon-sn/trasnochon.jpeg` (900×1600, 354 KB; Meta acepta hasta 5 MB).
- Los botones de la plantilla **no** se atan a un flujo en este formulario. Se atan en el flujo que envía la plantilla (cada botón abre una rama). Por eso la plantilla se puede crear ya, antes de los flujos de producción.

## Paso a paso

1. **Ajustes → Canales → WhatsApp → Gestionar**. Si Ajustes abre en «General», pase directo a «Canales».
2. Pestaña **«Plantilla de Mensaje»** → botón **«Añadir»**.
3. Tipo: **«Imagen»**.
4. **Nombre**: `trasnochon_sierra_nevada_30nov`. Todo en minúsculas, sin tildes ni espacios.
5. **Idioma**: **«Spanish»**, que es el código `es`. No elija «Spanish (ARG)», «(SPA)» ni «(MEX)».
6. **Categoría**: **«Marketing»**.
7. En la vista previa, a la derecha, haga clic en **«Subir Imagen»** y suba `trasnochon.jpeg`.
8. Haga clic en **«---- Editar ----»** y pegue el cuerpo exacto (bloque de abajo).
9. Marque **«Pie de página de la plantilla»** y escriba: `No aplica domicilios ni licores. Aplican TyC.`
10. **«+ Añadir Botón»** tres veces. En cada botón:
    - **Título del Botón**: el título de la tabla, exacto.
    - **Cuando se pulsa este botón**: **«Enviar Flujo»**. Es la respuesta rápida; no elija «Abrir enlace», «Call» ni «Flujo de WhatsApp».
    - **«Continuar»**.

    | Orden | Título del Botón | Caracteres |
    |---|---|---|
    | 1 | `Ahí estaré` | 10 |
    | 2 | `Ver condiciones` | 15 |
    | 3 | `No recibir promos` | 17 |

11. Revise la vista previa: imagen, cuerpo, pie y tres botones en ese orden.
12. **«Guardar»**. LucidBot la envía a Meta.
13. Cuando Meta responda, vuelva a la lista de plantillas y pulse **«Sincronizar»**. Debe quedar `MARKETING` y `APPROVED`. Avíseme y lo compruebo en modo lectura.

## Cuerpo (pegar tal cual)

```text
*¡Abrimos Mi Futuro Sierra Nevada y lo celebramos contigo!* 🎉

Te invitamos a nuestro *Trasnochón de inauguración*:

*20% de descuento en toda la tienda*

📅 *Lunes 30 de noviembre*
🕔 *De 5:00 p. m. a 10:00 p. m.*
📍 *Nueva sede Sierra Nevada*

Aplica por compras superiores a *$50.000*.

Es una sola noche. ¿Nos acompañas?
```

Sin variables: no hay que dar ejemplos a Meta.

> Versión 2 del prompt (2026-11-29, 02:15): la línea de la sede es `📍 *Nueva sede Sierra Nevada*`. Si ya creó la plantilla con «Sede Sierra Nevada», avíseme. No he comprobado si LucidBot deja editar una plantilla ya enviada a Meta. La salida segura es crear otra con un nombre nuevo (por ejemplo `trasnochon_sierra_nevada_30nov_v2`), que vuelve a pasar por la revisión de Meta.

## Si Meta la rechaza o la cambia
- Si la rechaza, cópieme el motivo que muestra la lista y le propongo el ajuste.
- Si aparece en otra categoría, avíseme antes de usarla.
