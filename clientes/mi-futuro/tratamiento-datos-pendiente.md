# Tratamiento de datos personales — lista para revisar con Mi Futuro

**Fecha**: 2026-10-23 · **Estado**: **pendiente de verificar**. No se da por hecho que la autorización o la política existan, ni que no existan. · **Origen**: entrevista E9 · **Marco**: Ley 1581 de 2012 y normas que la reglamentan (Colombia). Esto no es asesoría legal; lo confirma el responsable de Mi Futuro o su asesor.

**Actualización 2026-10-30 (U20)**: Henry, que se identifica como administrador de Mi Futuro, autorizó la auditoría de hasta 30 conversaciones, con su análisis con IA y minimización previa (`autorizaciones/2026-10-30-u20-henry.md`). La regla siguiente sigue vigente para cualquier otro uso.

**Regla mientras tanto**: solo datos sintéticos. **No** se envían conversaciones ni datos personales reales a proveedores externos (incluida la IA). Rige para los tres entornos (ADR 0010).

## Documentos que hay que pedir
1. Política de tratamiento de datos personales vigente (texto y dónde está publicada).
2. Aviso de privacidad y mecanismo de autorización de los clientes en cada canal (WhatsApp, Instagram, Facebook, web), con la evidencia de cómo se obtiene y se guarda.
3. Contratos o acuerdos con encargados del tratamiento: LucidBot, n8n o hosting, SIESA, y el que se firmaría con TICDS.
4. Registro de bases de datos ante la SIC (RNBD), si le aplica.
5. Procedimiento para atender consultas y reclamos de los titulares (acceso, corrección, supresión).

## Aspectos que hay que confirmar
| Tema | Pregunta concreta |
|---|---|
| **Finalidades autorizadas** | ¿Cubren atención, ventas, análisis de calidad y sentimiento, segmentación, recompra y campañas? ¿Cuáles faltan? |
| **Proveedores externos** | ¿Se autoriza transmitir o transferir datos a encargados como TICDS y a proveedores de IA (Anthropic, en EE. UU.)? ¿Hace falta contrato de transmisión o cláusulas de transferencia internacional? |
| **Datos necesarios** | ¿Qué campos son imprescindibles para cada frente? (Minimizar; seudonimizar teléfono y nombre cuando el análisis no los necesite) |
| **Datos sensibles y menores** | ¿Las conversaciones pueden incluir datos sensibles (salud, etc.) o de menores? ¿Cómo se excluyen? |
| **Conservación** | ¿Cuánto tiempo se guardan las conversaciones, exportaciones, informes y respaldos? |
| **Eliminación** | ¿Quién la ordena, cómo se ejecuta y cómo se demuestra? ¿Incluye copias en el computador principal y en los proveedores? |
| **Seguridad y acceso** | ¿Quién de TICDS puede ver datos reales? ¿En qué equipos? (Hoy: solo el computador principal, ADR 0009) |
| **Incidentes** | ¿A quién se avisa y en qué plazo si hay una fuga? |
| **Contacto y campañas** | Permisos de contacto y opt-in por canal (U10) |

## Qué se desbloquea cuando esté resuelto
Auditorías con conversaciones reales, línea base (P8), sentimiento (frente 10), casos reales anonimizados para evaluar modelos, e IA en automatizaciones con datos de Mi Futuro.
