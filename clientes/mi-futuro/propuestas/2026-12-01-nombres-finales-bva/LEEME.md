# Nombres finales del BVA sin «prueba» (2026-12-01)

**Pedido de Henry (2026-12-01):** «no me gustan que los flujos digan prueba». Los 37 flujos ya se llaman `BVA-*` desde el 2026-11-30. Lo que sigue diciendo prueba son los recursos que usan: la carpeta, los campos, las etiquetas, los agentes, las funciones de IA y el embudo.

**Por qué hace falta que Henry aplique un cambio:** la política reconoce cada recurso por su nombre exacto (`politica.permitir` compara el texto completo). Si Claude renombra en el panel sin este cambio, los recursos renombrados quedan fuera de la autorización y Claude ya no puede tocarlos.

## Qué cambia de nombre (106 recursos, `mapa-nombres.json`)

| Tipo | Cuántos | Antes → después |
|---|---|---|
| Campos de contacto | 73 | `PRUEBA_BVA_bva_sede` → `bva_sede` (nombre lógico del diseño) |
| Campos del bot | 13 | `PRUEBA_BVA_bot_horario_chat` → `bot_horario_chat` |
| Etiquetas | 9 | `PRUEBA_BVA_pedido_solicitado` → `pedido_solicitado` |
| Agentes de IA | 4 | `PRUEBA-BVA-AG-PEDIDOS` → `BVA-AG-PEDIDOS` |
| Funciones de IA | 5 | `PRUEBA_BVA_CONTINUAR` → `BVA_CONTINUAR` |
| Embudo | 1 | `PRUEBA-BVA-PEDIDOS` → `BVA-PEDIDOS` |
| Carpeta 855269 | 1 | `PRUEBAS-BVA-2026-11` → `BVA-V2` |

Comprobado en el panel el 2026-12-01 (lectura por JavaScript): ningún nombre final existe ya en la cuenta (377 campos, etiquetas y agentes revisados). No hay choques.

**Además, 15 recursos nuevos de la memoria de gustos** (`recursos-gustos.json`, diseño en `../2026-11-20-bot-ventas-atencion-v2/diseno/gustos-y-ofertas.md`, aprobado por Henry el 2026-12-01: «aplica lo que propongo, en tres capas»): 6 campos (`obs_productos_frecuentes`, `bva_frecuentes_salida`, `bva_frecuentes_ctx`, `bva_sugerencia_hecha`, `obs_sugerencias_hechas`, `permiso_guardar_fecha`), 1 campo del bot (`bot_gustos_activo`) y 8 etiquetas `gusta_*`. Comprobado: 0 de 15 permitidos con los archivos vigentes y 15 de 15 con los de esta carpeta. Total de recursos en la autorización propuesta: 959.

**No cambian, a propósito:**
- El equipo `PRUEBA-BVA-ASESORES` (con «Admin TICDS») y el archivo de conocimiento `PRUEBA-BVA-BASE-CONOCIMIENTO` (sintético). Sí son de prueba: se **reemplazan** por el equipo real y el archivo real (R-01), no se renombran.
- La carpeta 20150 (P2/P3).

## Lo que hace Henry

1. Copiar `politica.json` de esta carpeta sobre `clientes/mi-futuro/politica.json`.
2. Copiar `autorizacion-2026-11-29-acceso-completo.json` de esta carpeta sobre `clientes/mi-futuro/autorizaciones/2026-11-29-acceso-completo.json`.

Los dos archivos son los vigentes con los 106 nombres finales **agregados** al final de `recursos_sandbox` y de `recursos`. Los nombres actuales se quedan mientras dura el cambio en el panel. No cambia nada más: ni el nivel, ni las operaciones, ni la vigencia, ni lo que queda fuera de alcance.

## Comprobación (`politica.permitir`, 2026-12-01)

- Nombres finales con los archivos vigentes: 0 de 106 permitidos. Con los de esta carpeta: 106 de 106.
- Nombres actuales con los de esta carpeta: siguen permitidos (106 de 106).
- `prueba_sandbox` sobre `carpeta:855269:BVA-V2`: permitido.
- Otra cuenta (9999999): fuera de alcance. `difusion_masiva`: sigue bloqueada.

## Lo que hace Claude después (con los flujos apagados y fuera del horario de chat si hay que encender algo)

1. Instantánea: los textos de los 4 agentes, los mensajes y acciones de IA de los 37 flujos que citan `{{PRUEBA_BVA_…}}`.
2. Renombrar en el panel: campos, etiquetas, agentes, funciones, embudo y carpeta. Los flujos usan los campos por id, así que esas acciones no se rompen.
3. Reescribir cada `{{PRUEBA_BVA_x}}` como `{{x}}` en los prompts de los agentes y en los mensajes y acciones de IA de los flujos. **Por comprobar**: si LucidBot actualiza solo esas referencias al renombrar un campo; se mira con el primer campo antes de seguir.
4. Releer tras recargar: 0 apariciones de `PRUEBA_BVA` en los 37 flujos y en los 4 agentes, y repetir la batería de clasificación.
5. Cuando esté hecho, una segunda propuesta quita los 106 nombres viejos de la autorización.

**Reversión:** volver a copiar los archivos vigentes (o quitar las 106 líneas añadidas). En el panel, renombrar al revés con `mapa-nombres.json`.
