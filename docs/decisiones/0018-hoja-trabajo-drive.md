# 0018 · Hoja de cálculo de trabajo en Google Drive

**Fecha**: 2026-11-24 · **Estado**: aceptada (Henry) · **Cliente**: mi-futuro (aplicable a otros clientes con su propia entrada) · **Completa**: `docs/politica-autonomia.md`; no sube el nivel ni la etapa.

## Contexto
Henry pidió una hoja de cálculo con varias pestañas para consultar los datos del proceso de pedido (clientes corporativos, equipo, sedes, etapas, pedidos y novedades): «crea tu el sheet, crealo y compartelo y de ahora en adelante se usa» (sesión del 2026-11-24). Crear un archivo en Drive era `escritura_externa`, de nivel 3, bloqueada en la etapa 2.

## Decisión
1. Nueva operación `hoja_trabajo` de nivel 2 en `herramientas/botops/politica.py`. Solo se permite si el recurso coincide exactamente con una entrada de `recursos_hojas` en `clientes/<id>/politica.json`. Pruebas: `pruebas/test_politica_hoja_trabajo.py`.
2. **Cubre**: crear la hoja declarada en el Drive conectado a Claude Code, darle estructura (pestañas, encabezados, listas), editarla y compartirla con las personas que Henry indique en el chat.
3. **No cubre**:
   - otras hojas o archivos de Drive;
   - cargar en la hoja datos reales de clientes extraídos por Claude de LucidBot, conversaciones u otros sistemas sin la decisión de tratamiento de datos (decisión 6 / U20). La lista de corporativos la carga Henry o su equipo;
   - que el bot o n8n lean la hoja (sigue en nivel 3);
   - compartirla con enlace público o con personas que no indique Henry;
   - escribir secretos (claves, contraseñas, la Key de LucidBot).
4. **Límite aceptado**: como en la ADR 0017, la entrada es una autorización registrada y comprobable con `cli.py permitir`, no una barrera técnica sobre lo que se hace en Drive.

## Ampliación (2026-11-24, Henry): lista de corporativos y Google Sheets como herramienta
- Henry: «si o si debemos trabajar con Google Sheet». La hoja de trabajo es la herramienta de consulta del equipo de ahora en adelante.
- Henry pidió pasar a la hoja los clientes corporativos de sus listas: «Lista Clientes» (los marcados «Mayorista», que son los corporativos) y «BASE DATOS CLIENTES.xlsx». Esta autorización es la decisión de tratamiento de datos **solo para esa lista y esa hoja**, y sustituye para ese caso la exclusión del punto 3. Campos mínimos: nombre, negocio, teléfonos, sede, id de LucidBot y fecha de aceptación de políticas. **No** se pasan identificación, correo, fecha de nacimiento ni dirección. La unión se hizo en `clientes/mi-futuro/privado/` (fuera de Git); en Git no queda ningún dato.
- Siguen sin cubrir que el bot o n8n lean la hoja y la carga de los corporativos en LucidBot (importación o marca), que son decisiones aparte.

## Reversión
Henry quita la entrada de `recursos_hojas`. La hoja se deja de editar y no se borra sin su decisión.

Registro: texto escrito por Claude Code a petición de Henry el 2026-11-24. La entrada de `politica.json` la aplica Henry.

## Aplicación (2026-11-24, ~13:05 Bogotá)
- Henry cambió el `matcher` de PreToolUse en `.claude/settings.json` a `mcp__claude_ai_Gmail__.*`: Drive y Sheets ya no pasan por `proteger.py`; Gmail sigue protegido (solo lectura y aviso de ronda). El límite de Drive/Sheets queda en `cli.py permitir … hoja_trabajo` y en esta decisión.
- Hoja creada: «TICDS-MiFuturo-Datos», Google Sheets id `1JHZCsB-IdMRX2ak2EX83GU9pkCFCA1gMtQOpt8S44N0`, dueña la cuenta del supermercado conectada a Claude. 9 pestañas (LEEME, Corporativos, Equipo, Sedes, Etapas, Pedidos, Promociones, Novedades, Listas); 86 corporativos en Corporativos (comprobado por lectura). Compartida como editor solo con el correo que indicó Henry (permisos comprobados).
