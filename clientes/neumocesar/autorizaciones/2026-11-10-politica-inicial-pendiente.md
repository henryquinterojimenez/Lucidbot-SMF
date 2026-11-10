# Política inicial de Neumocesar: paso reservado a Henry (2026-11-10)

**Estado:** preparada, **no aplicada**. La configuración de permisos y el hook impiden a los agentes crear o editar cualquier `politica.json`. Hasta que exista, `python herramientas/botops/cli.py permitir neumocesar <operacion>` responde «BLOQUEADO: el cliente 'neumocesar' no tiene politica.json» (comprobado el 2026-11-10 con `lectura_datos` y `escritura_local`) y no se lee el panel.

No hereda nada de otro cliente: sin sandbox, sin aprobadores, sin autorizaciones previas.

## 1. Contenido exacto de `clientes/neumocesar/politica.json`

```json
{
  "cliente": "neumocesar",
  "nivel": 1,
  "prefijo_entorno": "NEUMOCESAR_",
  "recursos_sandbox": [],
  "operaciones_deshabilitadas": [
    "prueba_sandbox",
    "escritura_externa",
    "envio_mensaje",
    "publicacion",
    "campana",
    "monitoreo_programado"
  ],
  "aprobadores": [],
  "notas": "Nivel 1 (observacion). lectura_datos queda limitada por procedimiento a la configuracion tecnica del bot (auditorias/2026-11-10-alcance-inicial.md) y a reportes, metricas y exportaciones de metadatos (autorizaciones/2026-11-10-ampliacion-informe-gerencial.md, NEU-A01): sin abrir conversaciones, sin historias clinicas, diagnosticos ni adjuntos, sin Ajustes, perfil ni Whitelabel. Editar solo por una persona, con decision registrada en docs/decisiones/. El hook de Claude bloquea su edicion automatica."
}
```

Qué permite (comprobado con `politica.permitir` sobre este contenido en memoria, sin crear el archivo):
- **Permitido:** `lectura_documentacion`, `lectura_datos`, `escritura_local`.
- **Bloqueado:** `prueba_sintetica` y `prueba_sandbox` (nivel 1 y lista), `escritura_externa`, `envio_mensaje`, `publicacion`, `campana`, `monitoreo_programado`, y las siempre prohibidas.
- `lectura_datos` no distingue configuración de conversaciones: el límite a la configuración es de procedimiento (alcance, §2-§3 de la auditoría). Si quieres una barrera más estricta, quita `lectura_datos` hasta la sesión de lectura y añádelo entonces.

## 2. Pasos exactos (Henry, en PowerShell desde la raíz del repositorio)

1. Crea el archivo con el contenido de §1, sin BOM:
   ```powershell
   notepad clientes\neumocesar\politica.json
   ```
   Pega el JSON de §1 y guarda con codificación UTF-8.
2. Crea la carpeta privada (el hook impide a los agentes nombrarla desde la shell) y confirma que Git la ignora:
   ```powershell
   New-Item -ItemType Directory clientes\neumocesar\privado
   git check-ignore -v clientes/neumocesar/privado/x
   ```
   Debe responder con la regla `clientes/*/privado/` de `.gitignore`.
3. Comprueba:
   ```powershell
   python herramientas/botops/cli.py permitir neumocesar lectura_datos      # PERMITIDO
   python herramientas/botops/cli.py permitir neumocesar envio_mensaje      # BLOQUEADO
   ```
4. Dímelo en el chat. Haré el commit de `politica.json` con su propio mensaje si lo autorizas, o lo haces tú.

## 3. Entrada preparada para `bots.json` (se añade con `registrar-bot` cuando exista la política)

```json
{"id": "lucidbot-1638151", "nombre": "Neumocesar", "canales": [], "entorno": "produccion",
 "proposito": "pendiente de observar",
 "acceso": {"api": "pendiente", "panel": "pendiente"},
 "registrado": "2026-11-10", "fuente": "usuario"}
```
