# F3 · Diseño de la muestra conversacional — Neumocesar

**Estado: `propuesto`. F3 NO está autorizada.** Nadie lee texto de mensajes hasta que Henry confirme el permiso. Este diseño depende del censo de metadatos (F2), que tampoco se ha ejecutado: los tamaños de cada estrato se fijan cuando se conozca cuántas sesiones hay.

Especificación: `docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md` §7 F3. Datos sensibles: Sí (IPS); aplica la regla 5 completa.

## 1. Pregunta que debe responder

Por qué la gerencia detuvo el bot: qué hacía mal, con qué frecuencia y desde cuándo. Las fallas concretas que reportó la gerencia están `POR VERIFICAR`; cuando Henry las indique, se convierten en búsquedas dirigidas (§5) y en criterios de la ficha.

## 2. Población y unidad

- **Unidad:** sesión (mensajes de un contacto sin pausas mayores a 24 h), según §6 de la especificación.
- **Población principal:** sesiones **iniciadas por el paciente** en el tramo A (bot activo), 2026-07-01 a 2026-10-05, con al menos un mensaje del bot. Rango sujeto a la aprobación del periodo.
- **Fuera de la población principal:** sesiones iniciadas por el bot (recordatorios) y sesiones del tramo B. Se muestrean aparte (§4) y nunca se mezclan en los indicadores.
- **Fecha de detención:** ESTIMADA 2026-10-06. Si el censo o la gerencia dan otra, los cortes de este diseño se mueven con ella.

## 3. Tamaño y reparto

Tamaño base: 385 sesiones, `n = z²·p(1−p)/e² = 1,96² · 0,25 / 0,05² = 384,2` (±5 % con 95 % de confianza para una proporción sobre la población principal).

El reparto es **desproporcionado a propósito**: se concentra en las semanas previas a la detención, donde debería verse la falla, y conserva una base anterior para saber si el problema era nuevo o venía de antes.

| Bloque | Ventana | Sesiones | Para qué |
|---|---|---|---|
| Previo a la detención | 2026-09-08 a 2026-10-05 (cuatro semanas) | 231 (60 %) | Ver la falla en su punto más reciente; margen aproximado ±6,4 % dentro del bloque |
| Base anterior | 2026-07-01 a 2026-09-07 | 154 (40 %) | Comparar: ¿la falla ya existía? Margen aproximado ±7,9 % dentro del bloque |

Dentro de cada bloque, estratos con reparto proporcional al número de sesiones del censo, con un mínimo de 15 por estrato:

- **Resultado:** solo bot con respuesta · con asesor (transferida) · sin respuesta.
- **Franja:** lunes a viernes de día · lunes a viernes de noche · fin de semana. Franjas fijas de reloj (día = 07:00 a 18:00) mientras el horario de atención siga `POR VERIFICAR`; cuando Henry lo confirme se reemplazan por dentro y fuera de horario.

Como el reparto no es proporcional, toda proporción global se calcula **ponderando** cada sesión por el inverso de su probabilidad de selección; las proporciones sin ponderar solo se informan por bloque.

Si un estrato tiene menos sesiones que su cuota, se toman todas y se declara. Si la población principal tiene menos de 385 sesiones, se leen todas (censo conversacional).

## 4. Muestras complementarias (se informan aparte)

| Muestra | Población | Tamaño propuesto | Para qué |
|---|---|---|---|
| Recordatorios | Sesiones iniciadas por el bot, antes y después de la detención | 60 (30 y 30) | Comprobar que el recordatorio y la cancelación funcionan y que la cancelación queda registrada. Va a «lo que funciona y se conserva» |
| Después de la detención | Sesiones iniciadas por el paciente en el tramo B | 60 | Qué recibe hoy un paciente que escribe: quién responde, cuánto tarda, si queda sin respuesta |
| Casos señalados por la gerencia | Los que entregue Henry con fecha | Todos | Contrastar cada queja con su conversación |

## 5. Búsqueda dirigida por metadatos (sin leer texto)

Además de la muestra aleatoria, el censo permite señalar sesiones anómalas **solo con metadatos**. Se listan todas y se lee una selección; lo que se encuentre ahí no se extrapola como frecuencia.

| Señal en metadatos | Qué podría indicar (hipótesis) |
|---|---|
| Muchos mensajes del bot seguidos sin entrante en medio | Bucle o respuesta repetida |
| Número de mensajes del bot por sesión por encima del percentil 95 | Conversación que no cierra, reinicios del flujo |
| Varios mensajes del bot en menos de 10 segundos | Mensajes apiñados o disparos duplicados |
| Sesión que termina en entrante después de mensajes del bot | El bot dejó al paciente sin respuesta |
| Sesión con asesor y espera mayor a 4 horas | Transferencia que nadie atendió |
| Mensajes del bot de madrugada en sesiones que no inició el paciente | Envíos automáticos fuera de hora |
| Mismo contacto con muchas sesiones en pocos días | Paciente que insiste porque no se le resolvió |
| Días con salto brusco de sesiones sin respuesta | Incidente puntual (por ejemplo, caída de una integración) |

Umbrales exactos: se fijan con la distribución real del censo, no antes.

## 6. Selección y acceso al texto

1. La selección se hace sobre los seudónimos del censo, con semilla fija y registrada, para que sea reproducible.
2. Para leer una sesión hay que volver del seudónimo al contacto. **No se crea tabla de correspondencias:** el script de lectura recorre el listado en el navegador, recalcula el HMAC de cada contacto con la misma sal y se queda solo con los seleccionados.
3. La lectura debe usar la misma consulta que la prueba con un contacto demuestre inocua (que no marque como leído).
4. El texto se **redacta en el navegador antes de salir**: se enmascaran números de documento, teléfonos, correos, direcciones y fechas de nacimiento. No se transcriben diagnósticos, resultados ni información clínica; las citas se recortan a lo necesario para demostrar el problema (Ley 1581 de 2012, arts. 5 y 6; Decreto 1377 de 2013).
5. El texto redactado queda fuera de Git, en la carpeta de datos del cliente. Al repositorio solo van fichas con citas mínimas.

Lo anterior es diseño: el script de lectura no se escribe mientras F3 no esté autorizada.

## 7. Ficha por sesión

Identificador seudonimizado · fecha y canal · quién inicia · intención principal · recorrido (flujos y funciones que se reconocen) · resultado · problemas · evidencia textual mínima · causa probable referida a un archivo de `config/` · impacto · severidad · recomendación.

Severidad: `CRÍTICO` riesgo de seguridad, privacidad, información sensible o continuidad · `ALTO` impide resolver · `MEDIO` fricción, repetición o transferencia evitable · `BAJO` claridad o estilo.

Búsquedas obligatorias en cada sesión: intención mal interpretada · bucles · dato pedido dos veces · transferencia evitable · información inventada (precios, horarios, disponibilidad, requisitos, preparación de exámenes) · confirmación sin registro efectivo (cita agendada o cancelada que no quedó) · respuesta fuera de alcance (orientación clínica, interpretación de resultados) · mensajes largos o apiñados · reinicio del flujo cuando el paciente retoma · exposición de datos de otro paciente.

En una IPS, dos tipos son `CRÍTICO` por definición: orientación clínica dada por el bot y datos de un paciente mostrados a otro.

## 8. Control de calidad

- Doble revisión del 10 % de la muestra (39 sesiones), elegidas al azar; se registra la concordancia por severidad y por tipo de problema.
- Taxonomía de intenciones con frecuencia y porcentaje resuelto por el bot en cada una.
- Cada hallazgo lleva identificador, cita y severidad. Lo que no tenga evidencia se rotula hipótesis.

## 9. Lo que falta para ejecutar

1. Censo de metadatos (F2) y aprobación del periodo.
2. Permiso de Henry para leer texto.
3. Fallas que reportó la gerencia y, si existen, casos con fecha.
4. Horario de atención confirmado.
5. Archivos de `config/` (para poder atribuir cada problema a una instrucción, un flujo o una regla).
