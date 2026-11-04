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

## 5. Regla de bienvenida y correcciones del cambio mínimo (Henry, 2026-11-03)
Responde a la pregunta «¿cuántas horas sin actividad deben pasar para repetir la bienvenida?»:
1. Umbral: **24 horas sin mensajes del cliente ni del asesor**.
2. Los avisos automáticos del bot no reinician ese contador.
3. No se repite la bienvenida si hay una solicitud pendiente o atención humana en curso, aunque hayan pasado 24 horas.
4. Si el nuevo mensaje trae una petición concreta, se responde directamente; se puede saludar brevemente sin volver a preguntar qué necesita.
5. Es una regla interna de atención: no autoriza envíos ni define la ventana de WhatsApp.

**Correcciones pedidas antes de la segunda evaluación**
1. P2-01, P2-02 y P2-03: sin prometer hora, sin pedir medios de pago en esta etapa y conservando los datos aportados.
2. Añadir el caso sin domicilio ni recogida y los casos de bienvenida.
3. Precisar las salidas de cada espera (respuesta del cliente, vencimiento, atención humana). No activar la continuación automática sin definir qué ocurre.
4. Toda respuesta tardía comprueba el horario vigente antes de emitir un aviso de fuera de horario.
5. No copiar plantillas ni crear flujos en producción; procedimiento para un entorno de pruebas separado.
6. Comprobar que propuesta, casos y validaciones coinciden; no presentar pruebas documentales como pruebas del bot.
7. Mantener separadas las causas verificadas en configuración de las hipótesis compatibles con la muestra.

**No autoriza cambios en producción ni rotar claves.**

## 6. H28 A: alternativa sencilla y pruebas aisladas (Henry, 2026-11-04)
Henry adopta la alternativa sencilla y autoriza avanzar a pruebas aisladas. Se conservan las tres evaluaciones anteriores.
- **No declara aprobado el diseño.**
- **No reinicia la tarea bloqueada para recuperar intentos.**

1. **Fuera de horario**:
   - sin las esperas de 12 h y 11 h, sin reparto automático y sin cierre automático;
   - toda petición, incluidas las consultas, queda pendiente para atención humana;
   - se conserva lo aportado desde el primer mensaje y se pregunta solo lo que falta;
   - un agradecimiento sin petición nueva no crea otra solicitud pendiente;
   - si un asesor ya atiende, el bot no envía mensajes ni cambia la asignación.
2. **Bienvenida y actividad**:
   - se mantiene la regla de §5;
   - la bienvenida se evalúa con la actividad anterior y después se registra la nueva;
   - también se comprueban los mensajes que llegan durante la atención humana o que reanudan una espera, sin suponer que pasan por «Inicial»;
   - una solicitud pendiente impide repetir la bienvenida, pero nunca recibir un pedido nuevo;
   - lo que LucidBot no permita se documenta con una alternativa concreta.
3. **Entorno de pruebas**:
   - verificar primero si existe una cuenta separada y si hay acceso autorizado;
   - si no existe, dar solo los pasos y datos imprescindibles, sin crear cuentas, contratar servicios ni usar producción;
   - con el entorno disponible: primero las capacidades, con mensajes sintéticos, y después la alternativa mínima, sin datos reales ni cambios en la cuenta de Mi Futuro.
4. **Validación**:
   - casos prioritarios con lo esperado, lo observado y la evidencia;
   - la evaluación independiente revisa las ejecuciones, no solo los documentos.

Se corrigen O4–O8 dentro de este alcance, sin otra ronda general de documentación.

**No autoriza cambios en producción, push ni rotar claves.**
