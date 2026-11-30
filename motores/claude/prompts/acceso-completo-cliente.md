# Prompt: dar acceso completo (nivel 3) a un cliente

> Uso: copia el bloque de abajo en Claude Code, cambia `<CLIENTE>` por el id
> (p. ej. `mi-futuro`) y rellena las dos líneas de RECURSOS y PALABRAS.
> Lo pega Henry: eso es lo que hace trazable la decisión.

---

```
CLIENTE: mi-futuro
DECISIÓN DE HENRY (textual): «Doy acceso completo a <CLIENTE>: publicación, creación,
modificación, eliminación, envío de mensajes, campañas y monitoreo programado. Edita tú
politica.json; esta es mi decisión.»
RECURSOS A CUBRIR: <lista: ids de flujos, carpetas, campos, etiquetas, workflows n8n, hojas…
o «todos los de la cuenta <id>», y tú los inventarías por GET>
AUTONOMÍA: ejecuta sin preguntar; solo para si una comprobación falla.

Haz, en este orden, y deja evidencia de cada paso:

1. Lee clientes/<CLIENTE>/politica.json, bots.json, perfil.md y autorizaciones/, y
   docs/decisiones/0021-nivel-3-tortas-negle.md y el bloque decision_2026_11_21 de
   clientes/dentisana/politica.json como modelos. No sobrescribas nada sin leerlo.
2. Si RECURSOS dice «todos los de la cuenta», inventárialos en modo lectura (GET de
   flujos, campos, etiquetas; n8n_list_workflows filtrando por el prefijo del cliente)
   y guarda el inventario en clientes/<CLIENTE>/auditorias/AAAA-MM-DD-inventario-recursos.md.
   Nada de otra cuenta ni de otro cliente.
3. Crea docs/decisiones/<siguiente número>-nivel-3-<CLIENTE>.md (contexto, decisión,
   qué NO habilita, reversión) y añádelo a docs/decisiones/README.md.
4. Edita clientes/<CLIENTE>/politica.json:
   - "nivel": 3
   - "aprobadores": ["henry"]
   - "operaciones_deshabilitadas": []
   - "recursos_sandbox": los recursos del paso 2, uno a uno, con formato
     lucidbot:<cuenta>:<tipo>:<id>:<nombre>, /accounts/custom_fields, /accounts/tags, n8n/<id>
   - bloque "decision_AAAA_MM_DD" con quien, que, palabras_textuales,
     quien_edito, sigue_prohibido_pase_lo_que_pase y reversion (valores anteriores exactos).
5. Crea clientes/<CLIENTE>/autorizaciones/AAAA-MM-DD-acceso-completo.json con fecha,
   cliente, aprobador "henry", origen (la decisión textual), operaciones
   ["escritura_externa","envio_mensaje","publicacion","campana","monitoreo_programado"]
   y recursos (la misma lista del paso 4).
6. Si bots.json está vacío, registra el bot con la skill registrar-bot.
7. Comprueba cada operación × un recurso representativo con
   python herramientas/botops/cli.py permitir <CLIENTE> <operacion> --recurso <recurso>
   y pega la salida. Comprueba también que difusion_masiva, cruce_clientes y
   cambiar_politica siguen DENEGADAS.
8. Ejecuta python -m unittest discover -s pruebas -v y python herramientas/validar_config.py.
   Si algo falla, para y dímelo con la salida.
9. Actualiza docs/estado.md y tareas/registro.md, haz un commit local (sin push) y /traspaso.
10. Resumen final: qué quedó habilitado, la tabla de permitir del paso 7, lo que sigue
    prohibido y cómo revertir.

Límites que no cambian: las seis SIEMPRE_PROHIBIDAS de politica.py (difusion_masiva,
cruce_clientes, exponer_secreto, cambiar_politica, sql_libre, siesa_escritura) no se tocan;
politica.py no se edita; ningún secreto en Git ni en el resumen; ningún push.
```
