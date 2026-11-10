# Informe gerencial de Neumocesar: estado y lo que necesito de Henry (2026-11-10)

## Estado
| Pieza | Estado |
|---|---|
| Autorización de alcance NEU-A01 | Registrada (`../../autorizaciones/2026-11-10-ampliacion-informe-gerencial.md`) |
| `politica.json` | **Falta** (la crea Henry). Sin ella no se lee nada del panel |
| Metodología y definiciones | Preparadas (`metodologia.md`) |
| Matriz de indicadores | Preparada; **ningún indicador calculado** (`matriz-indicadores.md`) |
| Cálculo reproducible | `herramientas/botops/metricas_atencion.py`, con 36 pruebas sintéticas (`pruebas/test_metricas_atencion.py`) |
| Generador del PDF | `herramientas/informe_gerencial_pdf.py`, con 9 pruebas sin navegador (`pruebas/test_informe_gerencial_pdf.py`) y una vista HTML de prueba revisada en captura (datos sintéticos; el PDF impreso no se inspeccionó página a página); marca de borrador obligatoria hasta validar cifras |
| Descripción de qué hace el bot | **Sin observar** |
| Fuentes, exportaciones, cifras, PDF | **Ninguno**. No hay informe: no se presenta un documento vacío ni con cifras de ejemplo |

## Lo que necesito, agrupado
1. **Crear `politica.json` y `privado/`** (`../../autorizaciones/2026-11-10-politica-inicial-pendiente.md` §2). Con eso:
   - observo la configuración del bot;
   - identifico en Analíticas los reportes, el historial que permiten consultar y las exportaciones que ofrecen;
   - descargo las que no exijan abrir conversaciones.
   Los pasos exactos de una exportación manual solo puedo darlos después de ver esa pantalla: no invento rutas.
2. **Opcional, para los tiempos de respuesta humana por asesor** (A03, E02): un token de API de la cuenta. Se genera en Ajustes, que está prohibido para mí.
   - Guárdalo como `NEUMOCESAR_LUCIDBOT_TOKEN` en el archivo de variables local.
   - No lo escribas en el chat.
   - Sin token, esos indicadores quedan «No disponible».
3. **Dictarme desde Ajustes, sin capturas:**
   - el horario laboral configurado (días y franjas) y si es el horario real de atención;
   - el nombre del flujo de respaldo;
   - los equipos de bandeja (nombre y número de miembros, sin nombres de personas).
4. **Confirmar** el sector y si el bot gestiona citas. Si las gestiona, indica qué sistema de agenda las registra: sin ese registro, las citas confirmadas quedan «No disponible».
5. **Durante la sesión de lectura,** no uses otra cuenta de LucidBot en el navegador.
