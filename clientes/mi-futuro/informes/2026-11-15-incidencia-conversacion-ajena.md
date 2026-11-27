# Incidencia: se abrió por error la conversación de otro contacto (2026-11-08)

> Cliente: `mi-futuro` · cuenta de LucidBot 1207246 · redactado el 2026-11-15 a partir del registro local del 2026-11-08. **No se ha vuelto a leer el panel para escribir este informe.**
> Origen: hallazgo de gravedad media de `evaluaciones/2026-11-08-correcciones-24h/resultado.json` («incidencia en una conversación ajena sin registro con evidencia ni aviso a Henry»). Hasta hoy solo constaba en una frase de la entrada P97 de `tareas/registro.md`.

## 1. Qué pasó

- **Cuándo:** 2026-11-08, hacia las 23:20 (America/Bogota), durante la lectura del contacto de prueba en la bandeja del panel (lectura de horas para §13.2 c de `propuestas/2026-11-08-construccion-p2p3-carpeta.md`).
- **Qué:** un clic del agente (Claude, con el navegador) sobre el panel derecho abrió la conversación de **otro contacto de la lista** (el registro dice «otro cliente»; al ser la bandeja de producción, se **infiere** que es un cliente real). La conversación pasó de no leída a leída: el contador «No leído» bajó de 7 a 6.
- **Qué se hizo:** se marcó con «Marcar como No leído» y el contador volvió a 7. No se escribió, asignó, etiquetó ni archivó nada en esa conversación.
- **Datos de ese cliente:** el registro dice que no se registró ningún dato de ese cliente. **Inferencia, no comprobada:** al abrirse, su contenido pudo quedar en pantalla y entrar en el contexto de la sesión de IA de ese día. Comprobado solo en dos archivos: ni el registro local ni este informe tienen su nombre, su número ni sus mensajes.

## 2. Evidencia

| Evidencia | Dónde | Qué prueba |
|---|---|---|
| Anotación hecha en el momento | `evidencia-mi-futuro/pruebas-p2p3/registro-contacto-prueba.md`, entrada «2026-11-08 ~23:20» (fuera de Git) | El hecho, el contador 7 → 6 → 7 y la restauración |
| Entrada P97 | `tareas/registro.md` | Mención resumida |

**No hay** captura de pantalla del antes ni del después, ni identificador de la conversación afectada. La evidencia es el relato del propio agente, escrito al momento. No hay comprobación independiente.

## 3. Qué no está demostrado

1. **Confirmación de lectura hacia el cliente.** No se sabe si abrir una conversación en la bandeja de LucidBot marca como leídos los mensajes en el WhatsApp del cliente (doble check azul). La base de conocimiento no lo documenta. Si lo hace, **es irreversible**: «Marcar como No leído» solo cambia el estado dentro del panel.
2. **Efecto sobre la atención.** Entre el clic y la restauración la conversación dejó de figurar como no leída. El registro no anota cuánto duró ni la hora exacta de cada paso. No se comprobó si algún asesor tenía la bandeja abierta.
3. **Que la conversación restaurada fuese la misma.** Se infiere del contador; no se anotó un identificador.
4. **Otros efectos del panel al abrir** (por ejemplo, marcas de «visto por» o cambios de orden en la lista): no observados y no descartados.

## 4. Alcance respecto a las reglas

- La decisión 0017 y la política limitan las pruebas a la carpeta 20150 y al contacto de prueba. Abrir otra conversación quedó **fuera de ese alcance**, aunque fuese un error y sin escritura deliberada.
- La restauración «Marcar como No leído» fue un cambio en la conversación de un cliente real, hecho sin autorización previa. Se hizo para devolver el estado; se registra como lo que es.
- No consta salida de datos: comprobado en el registro local y en este informe; no se han revisado otros archivos ni la transcripción de aquella sesión.

## 5. Medidas (aprobadas por Henry el 2026-11-21 y añadidas ese día a §7.3 del informe del incidente, puntos 7 y 8)

1. En la bandeja, el agente no hace clic en la lista de conversaciones ni en el panel derecho por referencia de elemento. Al contacto de prueba se llega por su URL directa o por la búsqueda, y antes de cualquier clic se comprueba que la conversación abierta es la suya.
2. Si se abre otra conversación, se para, se anota la hora y se avisa a Henry en ese mismo turno. La restauración la decide Henry.
3. Añadir estas dos reglas a §7.3 de `informes/2026-11-01-incidente-key-panel.md`, que es el procedimiento obligatorio antes de leer el panel, cuando Henry lo apruebe.

## 6. Para Henry

- **Aviso:** esta es la comunicación formal de la incidencia. En su día quedó solo en el registro.
- **Decisión pendiente:** aprobar las medidas de §5 (o corregirlas) antes de la próxima sesión con el navegador en la bandeja.
- **Opcional:** si quieres saber si hubo confirmación de lectura, puede comprobarse sin tocar a ningún cliente: con tu WhatsApp como cliente y la conversación del contacto de prueba, mirar si el doble check cambia cuando se abre en el panel. Es una observación más para la sesión de P-2/P-3; no se hace sin que lo indiques.
