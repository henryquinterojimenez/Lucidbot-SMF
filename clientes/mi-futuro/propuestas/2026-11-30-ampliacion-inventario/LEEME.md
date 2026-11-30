# Ampliación del inventario de la autorización de nivel 3 (2026-11-30)

**Qué cierra.** La política y la autorización del ADR 0030 citaban `auditorias/2026-11-29-inventario-recursos.md`, que no existía. Además, todo lo creado después del 2026-11-29 quedaba fuera. Ya existen los dos inventarios:
- `auditorias/2026-11-29-inventario-recursos.md`: los 684 recursos que cubre hoy la autorización (208 flujos, 376 campos, 90 etiquetas y 10 equipos).
- `auditorias/2026-11-30-inventario-recursos.md`: GET del 2026-11-30 (214 flujos, 379 campos, 98 etiquetas y 10 equipos) y los **17 recursos nuevos sin cubrir**.

Los 17 son los de la campaña Trasnochón: 6 flujos, 3 campos y 8 etiquetas. Dos de ellos no los creó Claude: el flujo `[CAMPAÑA] Trasnochón SN · Espera 23 h recordatorio` (1795975879526) y la etiqueta `trasnochon_sn_recordado` (225492).

**Lo que hace Henry** (`politica.json` y la autorización solo los edita una persona):
1. Copiar `politica.json` de esta carpeta sobre `clientes/mi-futuro/politica.json`.
2. Copiar `autorizacion-2026-11-29-acceso-completo.json` de esta carpeta sobre `clientes/mi-futuro/autorizaciones/2026-11-29-acceso-completo.json`.

Los dos archivos son los vigentes con las 17 líneas de `recursos-nuevos.json` agregadas al final de `recursos_sandbox` y de `recursos`. No cambia nada más: ni el nivel, ni las operaciones, ni la vigencia, ni lo que queda fuera de alcance. La difusión masiva sigue bloqueada.

**Comprobación** (`politica.permitir(…, "escritura_externa", recurso, autorizacion)`, 2026-11-30):
- Con los archivos vigentes: 0 de 17 permitidos.
- Con los de esta carpeta: 17 de 17.
- Cuenta 9999999: sigue fuera de alcance.
- `difusion_masiva`: sigue bloqueada.

**Reversión.** Volver a copiar los archivos de `propuestas/2026-11-29-acceso-completo/`, o quitar las 17 líneas.

Cada recurso que se cree en adelante necesita una ampliación como esta. Hasta que esté aplicada, Claude no lo toca.
