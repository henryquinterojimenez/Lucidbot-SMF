# Guía: auditoría gerencial de un chatbot de LucidBot

Procedimiento repetible para producir, en una jornada, un **informe ejecutivo preliminar en PDF** con datos reales de un bot existente, y preparar después la auditoría de conversaciones y el plan de mejora. Sale de la primera auditoría hecha así (2026-11-10). No contiene datos de ningún cliente.

Reglas que no se repiten aquí: [AGENTS.md §2](../AGENTS.md), [politica-autonomia.md](politica-autonomia.md), [aislamiento-clientes.md](aislamiento-clientes.md), [playbooks.md](playbooks.md).

## 0. Qué pedir al responsable antes de empezar
Pedir todo en un solo mensaje:
1. **Nombre del cliente, id y Account ID** de LucidBot. El Account ID es el `acc=` de la URL del panel.
2. **Autorización escrita del alcance**: configuración, reportes, métricas y exportaciones; periodo; si incluye conversaciones.
3. **Credenciales en el archivo de variables local**, con el prefijo del cliente: `<PREFIJO>_LUCIDBOT_TOKEN`. El token y la «Key» de Ajustes no son intercambiables; el conector usa el token. No se escriben en el chat.
4. **`clientes/<id>/politica.json`**: lo crea la persona, porque `.claude/settings.json` y el hook impiden que lo haga un agente. Se le entrega el contenido exacto en el mismo mensaje, nunca «ver documento anterior». Para lectura basta:
   ```json
   {"cliente": "<id>", "nivel": 1, "prefijo_entorno": "<PREFIJO>_", "recursos_sandbox": [],
    "operaciones_deshabilitadas": ["prueba_sandbox", "escritura_externa", "envio_mensaje", "publicacion", "campana", "monitoreo_programado"],
    "aprobadores": [], "notas": "Nivel 1, solo lectura: <alcance autorizado>. Editar solo por una persona."}
   ```
   - Validación: `python herramientas/botops/cli.py permitir <id> lectura_datos` debe responder PERMITIDO.
   - Sin el archivo fallan tanto `permitir` como el cargador de credenciales. No se intenta rodearlo.
5. **Horario de atención real y flujo de respaldo**, que están en Ajustes y la persona los dicta. Sin el horario, los tiempos van en tiempo calendario.

Se registra con la skill `registrar-cliente`. Si la persona entrega datos que se contradicen, como dos Account ID, se registra la discrepancia y no se mezclan cuentas.

## 1. Verificar la identidad (una llamada)
- `GET /accounts/me` con `ConectorLucidBot(cargar_politica("<id>")).llamar("GET", "/accounts/me")`.
- Se imprime **solo** `name` y `page_id`, que debe coincidir con el Account ID.
- Si no coincide, se para y se informa del resultado.

## 2. Configuración por API (solo GET documentados)
Lecturas útiles y lo que aportan:

| GET | Para qué |
|---|---|
| `/accounts/flows` | Nombres de flujos: qué solicitudes gestiona el bot |
| `/agents/functions` | Funciones de IA y a qué flujo llevan |
| `/accounts/teams` | Equipos de derivación (también «fuera de horario») |
| `/accounts/integrations` | Proveedores de IA y otras integraciones activas (solo `active`) |
| `/accounts/custom_fields` | Datos que pide el bot, para buscar datos sensibles |
| `/accounts/tags`, `/pipelines` | Etiquetas de estado y tableros CRM |
| `/accounts/admins` | **Solo el recuento**: nombres y correos son datos personales |
| `/calendars`, `/broadcasts` | Agenda nativa y difusiones |

Reglas:
- Respuestas completas fuera de Git: `DESARROLLOS_IA/<id>/fuentes/api-AAAA-MM-DD/`.
- Por pantalla solo recuentos y campos no personales.
- Algunas respuestas vienen envueltas en `{"data": [...]}`.
- `/agents/` puede devolver 404: se declara como no leído.
- La API documentada **no** da historial de mensajes ni estadísticas.

## 3. Métricas: Reportes del panel
Protocolo:
- Pestaña nueva en `https://panel.lucidbot.co/en/dashboard?acc=<acc>`. **No** se entra por el Inbox.
- Antes de leer se comprueba que la URL lleva `acc` y que el selector muestra el nombre del cliente.
- Nunca se abren Ajustes, perfil ni Whitelabel.

Pasos:
1. **Rango**: «Todo el tiempo» muestra el historial real disponible. En la primera auditoría empezaba unos 12 meses antes de la extracción.
2. **Tarjetas superiores**: Contactos, Nuevos contactos, Contactos activos, Tiempo de respuesta y Primera respuesta. Se anotan con su rango.
3. **Botón «Exportar» de cada gráfica**: descarga un CSV en la carpeta Descargas. Se mueven todos a `DESARROLLOS_IA/<id>/fuentes/panel-AAAA-MM-DD/`. Archivos obtenidos:

| CSV | Contenido |
|---|---|
| `new_contacts_per_day`, `contacts_per_day` | Contactos nuevos y acumulados por día |
| `response_time_per_day` | Tiempo de respuesta y de primera respuesta, promedio diario en minutos según el panel |
| `average_conversation_duration` | Duración media por día; el valor útil está en `total_text` (p. ej. «4h 45m») |
| `move_bot_human_day` | Conversaciones movidas a humano y a bot por día |
| `assigned_per_day`, `followup_per_day`, `archived_per_day`, `blocked_per_day` | Eventos de conversación por día |
| `admins`, `messages_by_admins`, `unique_contacts_by_admins`, `assigned_by_admins`, `average_*_by_admin` | Por asesor, con **nombres**: hay que seudonimizar |
| `messages_by_human_bot`, `contact_by_channel`, `new_contact_by_channel`, `contact_by_source` | Totales del rango |

4. La tabla «Administradores» y varias gráficas muestran nombres de empleados: no se copian a ningún informe.

## 4. Trampas de los datos (comprobadas)
- **Mes inicial parcial.** El historial puede empezar a mitad de mes: ese mes se rotula como parcial y no se extrapola.
- **Series que empiezan tarde.** Las de conversación (movidas, asignadas, seguimiento, archivadas, duración) pueden existir solo desde una fecha posterior. Antes de esa fecha es «sin dato», no 0.
- **Ceros por fallo de registro.** Los tiempos diarios pueden quedar en 0 desde una fecha aunque siga habiendo actividad. Se tratan como sin dato y se reportan como problema.
- **Unidades de los asesores.** En `admins.csv` el número de `first_response_time` no coincide con el texto como minutos (p. ej. 1663 frente a «5d 3h»). Se usa el texto que muestra el panel y se declara la discrepancia.
- **Promedios del panel.** Los tiempos son promedios en **tiempo calendario**. Para el mes se usa la mediana de los promedios diarios mayores que 0, no un promedio por conversación. Sin horario confirmado no se calcula tiempo hábil.
- **Totales sin desglose mensual.** Las gráficas de torta (canales, bot/humano, asesores) dan el total del rango elegido. Para un desglose mensual habría que exportar mes a mes con «Rango personalizado».
- **Archivada no es resuelta.** Tampoco «sin asesor» equivale a «resuelta por el bot», ni una solicitud de cita a una cita confirmada.
- **Conciliación.** La suma mensual de contactos nuevos debe coincidir con la tarjeta del panel; en la primera auditoría coincidió exactamente.

## 5. Agregación y PDF
- **Agregar por mes**, con un script local sin IA: sumas mensuales, contactos acumulados a fin de mes y mediana mensual de los tiempos diarios. Los asesores se seudonimizan como A01… por volumen de mensajes.
- **Salida a `DESARROLLOS_IA/<id>/entregables/`**, fuera de Git: CSV mensual, CSV de asesores seudonimizados y JSON. Sirven de **línea base**.
- **Scripts de referencia de la primera auditoría** (fuera de Git, contienen texto de ese cliente): `DESARROLLOS_IA/neumocesar/scripts/` (`*_identidad`, `*_config`, `*_agregar`, `*_pdf_v2`). Se copian y se adaptan; no se ejecutan contra otro cliente sin cambiar rutas, id y textos.
- **Impresión del PDF**: HTML con SVG en línea, impreso con `imprimir()` de `herramientas/informe_gerencial_pdf.py` (Chrome o Edge sin interfaz; no hay que instalar nada).

**Estructura que funcionó con gerencia (versión 2):**
1. **Página 1 = resumen de todo**:
   - banda con nombre, cuenta, periodo y fecha de extracción;
   - 4 cifras grandes: demanda, crecimiento, porcentaje que atiende el bot y espera por una persona;
   - «Lo más importante» en 5 viñetas con cifra;
   - «Qué hacer ahora» en 5 acciones;
   - pie con el estado (preliminar, sin datos de pacientes).
2. **Qué hace el bot**: recorrido en «píldoras» y una tabla en lenguaje llano. Solo la configuración observada; se aclara que existir no es usarse.
3. **Gráficos con el titular como pregunta** («¿Cuántos pacientes nuevos escriben cada mes?») y una frase de conclusión:
   - barras con el valor rotulado encima;
   - el mes parcial en gris;
   - barras 100 % para canal y para bot frente a personas;
   - barras horizontales para la carga por asesor.
4. **Espera por una persona**, en horas, con nota de tiempo calendario.
5. **Carga del equipo**, por seudónimo, con la advertencia de que no es una evaluación individual.
6. **Cinco problemas de mayor impacto**: evidencia, qué hacer, responsable propuesto, cómo medirlo y cuándo queda listo.
7. **Línea base**, y un **anexo** con la tabla mensual y «cómo leer este informe» (limitaciones y no disponibles).

**Antes de entregar:**
- Marca fija en cada página: «INFORME PRELIMINAR — validación pendiente», hasta que una evaluación independiente valide las cifras.
- Pasar el texto por `redactar()`. Con tablas de cifras salen falsos positivos (números largos y fechas): se revisan uno a uno, no se ignoran en bloque.
- Revisar la vista con una captura de Chrome sin interfaz (`--screenshot`, ancho ~740 px, que se parece a A4) y comprobar que la página 1 cabe entera.
- **Contar de nuevo cada cifra del texto contra la tabla.** En la primera versión se escribió «9 de 14» donde la tabla daba «7 de 12».
- Abrir el PDF y comprobar que empieza por `%PDF-` y cuántas páginas tiene.

## 6. Auditoría de conversaciones (segunda fase)
- **El problema:** abrir una conversación en el Inbox la marca como leída, y puede notificar al paciente. La opción «Exportar» está dentro de cada conversación. «Contactos → Acciones → Exportar datos» exporta fichas, no mensajes.
- **Vías posibles, ambas las decide la persona:**
  - pedir a LucidBot una exportación masiva que no cambie el estado;
  - que la persona exporte desde el Inbox, aceptando que eso marca las conversaciones como leídas en su sesión.
- **Con los archivos:** minimización local antes de que nada llegue al modelo (`preparar_muestra.py`, [formato-conversaciones.md](formato-conversaciones.md)). Después:
  - muestra distribuida de al menos 200 conversaciones, por mes, canal, horario y tipo de atención;
  - conjunto aparte de incidentes, sin mezclarlo en los porcentajes;
  - rúbrica reproducible en la que «no evaluable» no cuenta como 0;
  - causas respaldadas con eventos y horas, comprobando asignación, horario y visibilidad antes de atribuir una demora a una persona.
- **Entregables:** PDF de calidad y experiencia, y PDF del plan de mejora (inmediato, 30 días, 60–90 días). Cada mejora con problema, evidencia, causa, cambio, responsable, indicador, prueba de aceptación, riesgo y reversión.

## 7. Lista de cierre
- [ ] Identidad verificada (nombre y `page_id`), sin mostrar credenciales.
- [ ] Ninguna conversación abierta, ningún adjunto clínico, ningún cambio en el bot.
- [ ] Fuentes y entregables con datos fuera de Git; en Git solo metodología y lo que no identifique a nadie.
- [ ] Cada cifra del PDF con su periodo y su fuente; los «no disponible» explicados.
- [ ] Asesores seudonimizados y sin conclusiones disciplinarias.
- [ ] Marca de preliminar mientras no haya validación independiente de cifras.
- [ ] Pestañas del navegador cerradas y descargas movidas fuera de la carpeta Descargas.
