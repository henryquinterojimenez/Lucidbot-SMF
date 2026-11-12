# Autorización NEU-A02: excepción a NEU-A01 para la vía B, solo metadatos de mensajes (Ing. Henry Quintero Jiménez, 2026-11-12)

**Fuente:** mensaje de Henry Quintero Jiménez en el chat del 2026-11-12 («Decisiones para cerrar F0»). Propia de `neumocesar`; no se hereda de ningún otro cliente ni se extiende a ellos.

**Qué exceptúa:** NEU-A01 (`2026-11-10-ampliacion-informe-gerencial.md`) no autoriza «rutas no documentadas». Esta excepción permite usar los endpoints internos del panel de la especificación §5.2 (`docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md`) por la **vía B** (script de consola que ejecuta una persona en su sesión del panel), únicamente para la auditoría trimestral `auditorias/2026-11/`. Todo lo demás de NEU-A01 sigue igual.

## Autorizado
- Listado de contactos y mensajes por contacto de la cuenta `1638151`, **solo metadatos de mensajes**: identificador, canal, dirección, emisor, fecha y hora.
- Periodo aprobado: 2026-08-01 a 2026-10-31 (`America/Bogota`). Agosto es parcial para los indicadores de asignación, transferencia y archivo (eventos desde el 2026-08-24).

## Condiciones
1. **Prueba previa con un solo contacto:** comprobar que la consulta de mensajes no lo marca como leído ni cambia ningún contador de la bandeja. Si algo cambia, detenerse y avisar a Henry. El censo no se lanza hasta que Henry vea el resultado.
2. **Censo completo** del periodo, no muestra.
3. **Máximo 60 solicitudes por minuto;** avance guardado para poder reanudar.
4. **Seudonimización en el punto de extracción** (HMAC-SHA256 con la sal `NEUMOCESAR_AUDIT_HMAC_SALT`, leída con el módulo de secretos; su valor no se imprime ni se copia).

## No autorizado
- Leer o guardar el **texto** de ningún mensaje. F3 (lectura de contenido) queda sin autorizar; Henry la decide cuando vea los resultados de F2.
- La **vía A** (navegador controlado por el agente): descartada porque marca conversaciones como leídas.
- Cualquier escritura en la cuenta, envío de mensajes, Ajustes, perfil o Whitelabel.

## Tratamiento
- Datos fuera del repositorio. Henry indicó «[ruta de la carpeta]» sin diligenciar; mientras no dé otra ruta se usa la ya autorizada en NEU-A01: `DESARROLLOS_IA/neumocesar/` (`fuentes/`, `minimizado/`, `entregables/`).
- Del navegador solo salen registros seudonimizados y sin texto.
