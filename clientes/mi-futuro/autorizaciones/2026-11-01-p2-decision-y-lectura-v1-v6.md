# Mi Futuro: decisión comercial de P-2 y lectura V-1 a V-6 (Henry, 2026-11-01)

**Quién decide**: Henry, administrador de Mi Futuro, en un mensaje en la sesión de Claude Code del 2026-11-01 (equipo coorsistemas).
**Responde a**: la pregunta única de P-1/P-2 planteada al cerrar R-20261101-01.

## 1. Decisión comercial para P-2 (fuera de horario)
**Sí**: fuera de horario, el bot recoge la solicitud y la deja pendiente para que un asesor la atienda al abrir. Es la variante A de la pregunta A-6.

Reglas que fija Henry:
1. Conservar los productos, cantidades y preferencias que el cliente ya indicó, sin preguntarlos otra vez.
2. Pedir únicamente los datos mínimos que falten.
3. Aclarar que la solicitud está pendiente de revisión. No confirmar existencias, precio final, pago, pedido ni entrega.
4. No prometer una hora de respuesta mientras no se validen los horarios de atención humana.
5. No archivar automáticamente una solicitud pendiente de atención.
6. Un «Gracias» o una despedida sin una solicitud nueva no reinicia el aviso de fuera de horario.

**No autoriza cambios en producción.**

## 2. Autorización de lectura V-1 a V-6
- Henry autoriza las comprobaciones V-1 a V-6 de `propuestas/2026-11-01-p3-implementacion.md` §2.2, **solo en modo lectura**, para identificar los componentes reales de P-3.
- Hay que respetar los flujos protegidos. Si alguno no se puede leer, se documenta qué cambio concreto queda bloqueado, sin eludir permisos.
- Después se presenta el cambio mínimo que corresponda a lo comprobado y una propuesta concreta de entorno de pruebas.
- **Prohibido por ahora**: crear copias o activar flujos en la cuenta real, guardar, publicar o enviar mensajes.
- La verificación de la política da `permitir mi-futuro lectura_datos`: PERMITIDO (nivel 2).

## 3. Otras indicaciones
- Revisar solo las correcciones posteriores a las aprobaciones (T-20261101-01 y 02) para cerrar la versión final, sin repetir la auditoría.
- Las decisiones ajenas a esta tarea (H13, H14, H16) no bloquean estas lecturas ni la preparación de P-2 y P-3.
- Al terminar, hacer la siguiente pregunta comercial necesaria.

## 4. Datos mínimos fuera de horario (Henry, 2026-11-01, segundo mensaje)
Responde a la pregunta «¿qué datos mínimos debe pedir el bot fuera de horario?»:
1. Conservar los productos y cantidades que el cliente ya indicó.
2. Preguntar si quiere domicilio o recogida.
3. Si es recogida, preguntar la sede si falta.
4. Si es domicilio, preguntar al principio el barrio, sin exigir la dirección exacta.
5. Si el cliente no sabe qué sede elegir, dejar esa asignación pendiente, sin bloquear la solicitud.
6. No volver a pedir datos ya disponibles. No confirmar cobertura, existencias, precio final ni entrega.

**Otras indicaciones del mismo mensaje**
- Continuar con la lectura pendiente (revisar InicialV2 y MifuturoV2, las esperas que reciben respuesta horas después, conv-0036 y si la asignación a un asesor silencia el bot).
- Separar origen del texto, ruta configurada y ejecución demostrada.
- La fecha de modificación es solo un indicio.
- No dar por buena la agrupación de 30 s: compararla en pruebas con la actual, teniendo en cuenta tanto la fragmentación como la demora.
- **Key expuesta**:
  - no volver a mostrarla, copiarla ni usarla;
  - identificar por documentación y referencias qué clave es y de qué depende, sin leer su valor;
  - preparar el procedimiento de sustitución para que lo ejecute Henry, sin rotar ni revocar nada por cuenta propia;
  - en las próximas lecturas, no recuperar campos sensibles desde el origen.
- Sin modificar producción.
