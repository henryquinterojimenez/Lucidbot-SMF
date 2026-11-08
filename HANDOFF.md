# HANDOFF — punto de entrada para retomar

> **Vigente: 2026-11-08.** La fuente del estado es **`docs/estado-maestro.md` §0**: correcciones, estado por frente, agentes y skills, Mi Futuro y pendientes humanos. Este archivo solo orienta. Al iniciar: `python herramientas/botops/cli.py traspaso inicio`, luego `git status`, y después el §0.

## Al retomar, en este orden
1. **Estado:** `docs/estado-maestro.md` §0.0, con las correcciones de lo que estaba desfasado, y §0.2, estado por frente.
2. **Mi Futuro, nuevo chatbot P-2/P-3** (encargo en 6 fases de Henry, 2026-11-08: conocimiento → P-2/P-3 → n8n/SIESA → agentes en sesión nueva → otro computador → publicación):
   - Carpeta 20150 creada; sonda de aislamiento limpia y retirada (`clientes/mi-futuro/propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md` §8.2-§8.3).
   - Recursos, presupuesto de IA (estimado: LucidBot solo limita la salida), bloques, casos pendientes y criterio de cierre: `clientes/mi-futuro/propuestas/2026-11-08-construccion-p2p3-carpeta.md`.
   - **Espera a Henry:** decisión de gasto estimado; nuevas entradas en `recursos_sandbox`; ampliación de 0017; equipo vacío en Ajustes. Opcional: palabra clave de prueba (§9.2) y Henry como asesor (§9.1).
   - Sin esas decisiones, P-2/P-3 **no** se declara terminado.
   - Fase 1 (conocimiento), 2026-11-08: 45 fichas nuevas aprobadas; revisión visual **parcial** de 15 videos; inventario con 255 analizados, 14 parciales, 1 bloqueado y 46 pendientes (P93).
     - YouTube parado por la marca `PARAR-YOUTUBE`, que puso un video sin subtítulos. La aparta Henry; la cola preparada es `scripts/lotes_20261108.sh`.
     - Skool: los subtítulos en español funcionan, pero solo se leen en tiempo real. La Comunidad (392 publicaciones) se puede leer por la interfaz normal.
   - IA: **no aprobada** por Henry (2026-11-08), porque no hay un máximo monetario garantizado. Henry hará de asesor de prueba.
3. **Auditoría de Mi Futuro:** 200 conversaciones, aprobada (`clientes/mi-futuro/auditorias/2026-10-31-consolidado-200.md`). No se vuelve a pedir U20 ni la ampliación.
4. **Agentes y skills:** catálogo en `motores/claude/README.md`, distribución en `docs/equipo.md` y prueba funcional con el cliente ficticio `demo-ficticio`. La precarga de skills está comprobada de forma observable (estado maestro §0.6).
5. **Incidente de la Key:** `clientes/mi-futuro/informes/2026-11-01-incidente-key-panel.md`. El §7.3 es obligatorio antes de leer el panel. La rotación la hace Henry.
6. **Git:** remoto `de8faab`; todo lo posterior es local. El push lo hace Henry.

---

## Historial: corte del 2026-10-31 (sustituido; no usar como estado)

> Resumen corto que pidió Henry. La fuente completa son los traspasos de `tareas/traspasos/` (ADR 0011). Al iniciar: `python herramientas/botops/cli.py traspaso inicio`.
> Última actualización: 2026-10-31 (P75): solo se añadió el bloque «Mi Futuro, 2026-10-31»; el resto sigue como el 2026-10-30, ronda R-20261030-05 (P72).

## Resultados verificados
- **Git**: publicado `de8faab88eb242de0d4f11724934047cc2638f72`, comprobado con `git ls-remote origin refs/heads/main`. El commit de registros de esta ronda está sin publicar; el último traspaso indica su hash.
- **Inventario de estudio** (fuera de Git): hay un conteo reproducible en `material-estudio-lucidbot/conteo-reproducible-2026-10-29/` y el resumen está en `inventario-consolidado-2026-10-29-v2.md`. Lo aprobó una evaluación independiente.
  - 1.823 elementos localizados, que son 1.673 contenidos únicos.
  - Por estado: 332 completos con evidencia, 27 parciales, 487 pendientes de comprobación, 753 pendientes de obtener y 74 descartados.
  - Trabajo abierto: 1.267.
- **YouTube**: la prueba está preparada en `estudio-videos/scripts/prueba_reanudacion_20261030.sh`. Usa solo Node con yt-dlp-ejs 0.8.0, no arranca antes del 2026-10-30 a las 11:30 de Colombia (16:30 UTC) y hace una sola solicitud con fhrcXXl7FTo. Evaluación aprobada. Todavía no se ha hecho ninguna solicitud.
- **Registro de efectos** (`errores_integracion.py`): la versión publicada en `de8faab` está aprobada. **Probado solo en local y con simulaciones.**

- **Mi Futuro, auditoría técnica** (2026-10-30, aprobada): `clientes/mi-futuro/auditorias/2026-10-30-auditoria-tecnica.md`. Solo configuración; sin conversaciones (U20). Hallazgo principal: el agente de ventas es una plantilla de tienda en línea con transportadora aplicada a un supermercado con sedes.

- **Mi Futuro, parte 2** (aprobada como informe parcial): `clientes/mi-futuro/auditorias/2026-10-30-recorrido-y-confirmacion.md`. Propuesta del agente (borrador sujeto a validación) y 20 casos (revisados, no ejecutados) en `propuestas/2026-10-30-*`. n8n por exportaciones saneadas con `herramientas/extraer_estructura_n8n.py --sin-nombres`; falta la lista de workflows.

- **Mi Futuro, corrección (P72)**: usa **solo LucidBot**; los nombres «LucidSales» son de una plantilla instalada en LucidBot. Acciones humanas (datos A/B, guía de n8n, mensaje al proveedor, U20) en `clientes/mi-futuro/auditorias/2026-10-30-acciones-humanas.md`, sin enviar.
- **YouTube**: prueba OK y 26 videos más el 2026-10-30. Paró la guarda de memoria (no YouTube) antes de RQg6osrjBCw; reanudar con `scripts/lotes_20261030.sh` cuando haya memoria (quedan 63).
- **Flujos protegidos**: Henry administra la plantilla y autorizó leerlos en observación; pendiente de reconectar la extensión de Chrome. ycYLwQCq6E4 se intenta una sola vez al final.

- **Mi Futuro, 2026-10-31** (P73-P75):
  - **Muestra**: 20 conversaciones analizadas (`clientes/mi-futuro/auditorias/2026-10-30-muestra-real.md`). La muestra está fuera de Git.
  - **U20 y H26**: autorizadas por Henry, no se vuelven a pedir.
  - **Completar a 30 (T-20261031-03)**: bloqueada técnicamente. La regla `Read(privado/**)` de `.claude/settings.json` deniega leer y editar el archivo de la muestra. Comprobado otra vez el 2026-10-31: la regla sigue igual y Chrome está conectado. No se leen conversaciones nuevas mientras no se puedan guardar.
  - **Propuestas P-1 a P-3**: aprobadas y no aplicadas (`clientes/mi-futuro/propuestas/2026-10-31-p1-p3-horarios-fuera-horario-respuestas.md`). Sus 13 pruebas no se han ejecutado porque no hay sandbox.

## Bloqueos
- **T-26, servicio de registro**: **cancelada** al agotar sus correcciones (H21, opción A). Su trabajo no aprobado está guardado, sin activar, en el stash `2404ee2a` (5 archivos). Hallazgos abiertos: carpetas de ProgramData que se pueden crear de antemano o como junction, `export-subst`, el cálculo del manifiesto que ejecuta un `.pyc` y la carrera entre validar e importar.
- **T-21**: aprobada sobre la versión de `de8faab` (huella `6e8688598a6bb744`).
- **Aislamiento**: no hay aislamiento efectivo mientras todo corra con el mismo usuario de Windows.
- **Push**: lo hace Henry (`.claude/settings.json` y el hook).
- **Servidor**: sin contratar. El verificador está sin desplegar. P14 sigue abierto.

## Pendientes humanos (siguen abiertos)
- Borrar `C:\b.txt` (4 bytes). Lo creó un evaluador por error; no se vuelve a intentar.
- **H16** (Skool) y **U20** (Mi Futuro). No se contacta a nadie.
- §15 de la ruta A y comprobaciones del inventario de conectores.
- El aviso de R-20261029-01 sigue sin enviar. Los avisos posteriores constan como «aceptado por el servidor», no como entregados.

## Siguiente paso
1. YouTube: revisar el log de los lotes; si terminó la cola, un único intento con ycYLwQCq6E4.
2. H21 resuelta (opción A, 2026-10-30). Siguiente trabajo de conocimiento con el material disponible: está la ficha de pLRhzY_WRuc; 210 videos analizados y 92 pendientes.
3. Inventario (T-31, aprobado): el análisis y la cobertura se cuentan por separado (`inventario-consolidado-2026-10-29-v3.md`). Hay 842 contenidos analizados. Los 1.267 abiertos son 593 videos y 674 elementos de otros tipos.
