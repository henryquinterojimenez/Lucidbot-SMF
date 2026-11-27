/*
 * Vía B · Censo de METADATOS de mensajes (auditoría trimestral, especificación §5 y F2).
 *
 * NO EJECUTAR sin: (1) autorización propia del cliente, (2) la prueba con un contacto
 * (prueba_un_contacto.js) sin cambios en la bandeja y (3) visto bueno del responsable.
 *
 * Qué hace: recorre todos los contactos de la cuenta y, de cada uno, lee sus mensajes y
 * conserva solo metadatos: canal, dirección, emisor y fecha y hora. Nunca conserva texto.
 *
 * Solicitudes (todas POST /php/user.php, cuerpo `param=[{…}]`, solo lectura):
 *   1. users/get          páginas de 1000 contactos, orden por fecha de creación ascendente,
 *                         hasta agotar el listado (unas 21 para 20 000 contactos).
 *   2. conversations/get  por contacto: páginas de hasta 200 mensajes (offset 0, 200, 400…)
 *                         hasta agotar los mensajes o salir del periodo.
 * Ritmo: una solicitud cada 1,1 s como mínimo (menos de 60 por minuto). Con 20 000
 * contactos son unas 6 horas con la pestaña abierta.
 *
 * Parámetros: se escriben en cuadros de diálogo al ejecutar, no en este archivo, que no lleva
 * datos de ningún cliente. En orden: Account ID de la cuenta auditada (el de VARIABLES.md),
 * identificador del cliente (para el nombre de los archivos), fecha de inicio y fecha de fin
 * (AAAA-MM-DD, en la zona ZONA; fin vacío = hasta el momento de la extracción), sal e índice
 * de reanudación. Si un dato no es válido, el script se detiene sin hacer ninguna solicitud.
 *
 * Seudonimización en el punto de extracción: el identificador del contacto y el del asesor
 * se reemplazan por HMAC-SHA256 con una sal que la persona escribe en un cuadro de diálogo.
 * La sal y los identificadores reales viven solo en la memoria de la pestaña.
 *
 * Avance: cada CONTACTOS_POR_PARTE contactos descarga un archivo .jsonl con lo extraído.
 * Para reanudar se vuelve a pegar el script y se escribe el índice que indicó la última
 * parte. El listado va en orden ascendente de creación para que los índices no se muevan.
 *
 * Formato de salida (una línea por registro, lo que lee herramientas/botops/sesiones_auditoria.py):
 *   contacto: {"c":"c-…","canal":…,"dt":…,"st":…,"asig":"a-…"|null}
 *   mensaje:  {"c":"c-…","ch":…,"d":1|0,"s":"0"|"a-…","t":<época en segundos>}
 *
 * Estado: PREPARADO, sin probar contra la plataforma. Los nombres de campos son los de la
 * especificación §5.2 y hay que confirmarlos con el resultado de la prueba con un contacto.
 */
(async () => {
  const ZONA = "-05:00";                        // zona de las fechas que se escriben (America/Bogota, sin horario de verano)
  const PAUSA_MS = 1100;                        // menos de 60 solicitudes por minuto
  const CONTACTOS_POR_PARTE = 2000;
  const TAMANO_PAGINA_CONTACTOS = 1000;
  const TAMANO_PAGINA_MENSAJES = 200;
  const MAX_PAGINAS_POR_CONTACTO = 50;          // tope: 10 000 mensajes por contacto
  const MAX_ERRORES_SEGUIDOS = 3;
  const CAMPO_ULTIMA_ACTIVIDAD = null;          // si el listado trae la fecha del último mensaje, su nombre: permite saltar contactos sin actividad en el periodo
  const OPERACIONES_PERMITIDAS = ["users/get", "conversations/get"]; // solo lectura
  const CAMPOS_MENSAJE = ["channel", "dir", "sentBy", "timestamp"];  // lo único que se lee de un mensaje

  const decirPrevio = (x) => console.log("[censo]", x);
  const preguntar = (texto, porDefecto) => (prompt(texto, porDefecto) || "").trim();
  const fecha = /^\d{4}-\d{2}-\d{2}$/;

  // Parámetros por cliente: los escribe la persona. Ninguno queda en el archivo.
  const CUENTA_ESPERADA = preguntar("Account ID de la cuenta auditada (el de VARIABLES.md):");
  if (!/^\d{4,12}$/.test(CUENTA_ESPERADA)) { decirPrevio("Detenido: no se indicó un Account ID válido (solo dígitos)."); return { detenido: "cuenta" }; }
  if (new URLSearchParams(location.search).get("acc") !== CUENTA_ESPERADA) { decirPrevio("Detenido: la pestaña no es de la cuenta escrita."); return { detenido: "cuenta", cuenta_coincide: false }; }
  const CLIENTE = preguntar("Identificador del cliente, para el nombre de los archivos (por ejemplo mi-futuro):").toLowerCase();
  if (!/^[a-z0-9][a-z0-9-]{1,30}$/.test(CLIENTE)) { decirPrevio("Detenido: identificador de cliente no válido (minúsculas, dígitos y guiones)."); return { detenido: "cliente" }; }
  const PREFIJO_ARCHIVO = CLIENTE + "-censo";
  const textoDesde = preguntar("Fecha de inicio de la lectura (AAAA-MM-DD):");
  const textoHasta = preguntar("Fecha de fin, incluida (AAAA-MM-DD; vacío = hasta ahora):");
  // Una fecha es válida si existe en el calendario (no 2026-02-30) y es de entre 2015 y 2100.
  const diaValido = (t) => {
    if (!fecha.test(t)) return null;
    const [a, m, d] = t.split("-").map(Number);
    const u = new Date(Date.UTC(a, m - 1, d));
    return u.getUTCFullYear() === a && u.getUTCMonth() === m - 1 && u.getUTCDate() === d && a >= 2015 && a <= 2100 ? u : null;
  };
  const diaDesde = diaValido(textoDesde);
  const diaHasta = textoHasta === "" ? null : diaValido(textoHasta);
  const DESDE = diaDesde ? `${textoDesde}T00:00:00${ZONA}` : null;
  // Fin exclusivo: el inicio del día siguiente al indicado, para incluir el día completo.
  const HASTA = diaHasta ? `${new Date(diaHasta.getTime() + 86400000).toISOString().slice(0, 10)}T00:00:00${ZONA}` : null;
  if (!DESDE || (textoHasta !== "" && !HASTA) || Date.parse(DESDE) > Date.now()
      || (HASTA && Date.parse(HASTA) <= Date.parse(DESDE))) {
    decirPrevio("Detenido: fechas no válidas (AAAA-MM-DD reales, desde 2015, inicio no futuro y fin igual o posterior al inicio).");
    return { detenido: "fechas" };
  }

  const resumen = { censo: PREFIJO_ARCHIVO, desde: DESDE, hasta_exclusivo: HASTA, inicio: new Date().toISOString(), solicitudes: 0, errores: 0,
                    contactos_listados: 0, contactos_procesados: 0, contactos_saltados: 0, contactos_truncados: 0,
                    mensajes_en_periodo: 0, mensajes_sin_fecha: 0, partes: [] };
  const decir = (x) => console.log("[censo]", x);

  // Puerta de cuenta.
  resumen.cuenta_coincide = new URLSearchParams(location.search).get("acc") === CUENTA_ESPERADA;
  if (!resumen.cuenta_coincide) { decir("Detenido: la pestaña no es de la cuenta esperada."); return resumen; }

  // Sal del HMAC e índice de reanudación: los escribe la persona; no se guardan ni se imprimen.
  const sal = (prompt("Sal de seudonimización (no se guarda ni se imprime):") || "").trim();
  if (sal.length < 16) { decir("Detenido: falta la sal o es demasiado corta."); return resumen; }
  const reanudar = Math.max(0, parseInt(prompt("Índice de contacto desde el que reanudar (0 = desde el inicio):", "0") || "0", 10) || 0);
  resumen.reanudado_desde = reanudar;

  const clave = await crypto.subtle.importKey("raw", new TextEncoder().encode(sal), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const seudonimo = async (prefijo, valor, largo) => {
    const firma = await crypto.subtle.sign("HMAC", clave, new TextEncoder().encode(String(valor)));
    return prefijo + Array.from(new Uint8Array(firma)).map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, largo);
  };
  const asesores = new Map();
  const seudonimoAsesor = async (v) => {
    const k = String(v);
    if (!asesores.has(k)) asesores.set(k, await seudonimo("a-", k, 12));
    return asesores.get(k);
  };

  const pausa = (ms) => new Promise((r) => setTimeout(r, ms));
  let ultima = 0, erroresSeguidos = 0;
  const pedir = async (cuerpo) => {
    const nombre = `${cuerpo.op}/${cuerpo.op1}`;
    if (!OPERACIONES_PERMITIDAS.includes(nombre)) throw new Error("operación no permitida: " + nombre);
    for (let intento = 0; intento < 2; intento += 1) {
      const espera = ultima + PAUSA_MS - Date.now();
      if (espera > 0) await pausa(espera);
      ultima = Date.now();
      resumen.solicitudes += 1;
      let json = null, estado = 0;
      try {
        const r = await fetch("/php/user.php", {
          method: "POST",
          credentials: "same-origin",
          headers: { "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8" },
          body: "param=" + encodeURIComponent(JSON.stringify([cuerpo])),
        });
        estado = r.status;
        json = await r.json();
      } catch (e) { json = null; }
      const limite = json && (json.code === 98 || (json.error && json.error.code === 98));
      if (estado === 200 && json !== null && !limite) { erroresSeguidos = 0; return json; }
      resumen.errores += 1;
      if (limite) { decir("Límite de tasa de la plataforma: espera de 65 s."); await pausa(65000); }
      else await pausa(5000);
    }
    erroresSeguidos += 1;
    return null;
  };

  const primeraLista = (x, nivel = 0) => {
    if (Array.isArray(x)) return x.length === 0 || (typeof x[0] === "object" && x[0] !== null) ? x : null;
    if (x && typeof x === "object" && nivel < 4) {
      for (const v of Object.values(x)) { const l = primeraLista(v, nivel + 1); if (l) return l; }
    }
    return null;
  };

  // Fecha a época en segundos: número en s o ms, o texto de fecha.
  const aSegundos = (v) => {
    if (v === null || v === undefined || v === "") return null;
    const n = Number(v);
    if (!Number.isNaN(n)) return n > 1e11 ? n / 1000 : n;
    const f = Date.parse(v);
    return Number.isNaN(f) ? null : f / 1000;
  };
  const desde = Date.parse(DESDE) / 1000;
  const hasta = HASTA ? Date.parse(HASTA) / 1000 : Date.now() / 1000;

  const descargar = (nombre, lineas) => {
    const url = URL.createObjectURL(new Blob([lineas.join("\n") + "\n"], { type: "application/x-ndjson" }));
    const enlace = document.createElement("a");
    enlace.href = url; enlace.download = nombre; document.body.appendChild(enlace); enlace.click(); enlace.remove();
    setTimeout(() => URL.revokeObjectURL(url), 10000);
  };

  // 1. Listado completo de contactos (solo quedan en memoria: id y cuatro campos de estado).
  const contactos = [];
  for (let inicio = 0; ; inicio += TAMANO_PAGINA_CONTACTOS) {
    const json = await pedir({
      op: "users", op1: "get", cdts: [], oprt: 1, search_text: "",
      datatable: { start: inicio, length: TAMANO_PAGINA_CONTACTOS, orderByName: [{ column: { name: "dt" }, dir: "asc" }] },
      pageName: "users",
    });
    const filas = json && primeraLista(json);
    if (!filas) { decir("Detenido: el listado de contactos falló en el índice " + inicio + "."); return resumen; }
    for (const f of filas) {
      contactos.push({ id: f.id, canal: f.c === undefined ? null : f.c, dt: f.dt === undefined ? null : f.dt,
                       st: f.st === undefined ? null : f.st, asignado: f.assigned_to || null,
                       actividad: CAMPO_ULTIMA_ACTIVIDAD ? aSegundos(f[CAMPO_ULTIMA_ACTIVIDAD]) : null });
    }
    if (filas.length < TAMANO_PAGINA_CONTACTOS) break;
  }
  resumen.contactos_listados = contactos.length;
  decir(`Contactos listados: ${contactos.length}. Empieza en el índice ${reanudar}.`);

  // 2. Mensajes por contacto.
  let lineas = [], inicioParte = reanudar, indice = reanudar;
  const cerrarParte = (finExclusivo, motivo) => {
    if (!lineas.length && finExclusivo === inicioParte) return;
    const nombre = `${PREFIJO_ARCHIVO}-${String(inicioParte).padStart(6, "0")}-${String(finExclusivo).padStart(6, "0")}.jsonl`;
    descargar(nombre, lineas);
    resumen.partes.push({ archivo: nombre, registros: lineas.length, motivo });
    decir(`Parte descargada: ${nombre} (${lineas.length} registros). Para reanudar: índice ${finExclusivo}.`);
    lineas = []; inicioParte = finExclusivo;
  };

  for (; indice < contactos.length; indice += 1) {
    if (window.__censoDetener) { decir("Detenido a pedido (window.__censoDetener)."); break; }
    const contacto = contactos[indice];
    if (contacto.actividad !== null && contacto.actividad < desde) { resumen.contactos_saltados += 1; }
    else {
      const c = await seudonimo("c-", contacto.id, 16);
      const registros = [];
      let fallo = false, truncado = true;
      for (let pagina = 0; pagina < MAX_PAGINAS_POR_CONTACTO; pagina += 1) {
        const json = await pedir({ op: "conversations", op1: "get", id: contacto.id,
                                   offset: pagina * TAMANO_PAGINA_MENSAJES, limit: TAMANO_PAGINA_MENSAJES });
        const mensajes = json && primeraLista(json);
        if (!mensajes) { fallo = true; break; }
        const tiempos = [];
        for (const m of mensajes) {
          const leido = {};
          for (const campo of CAMPOS_MENSAJE) leido[campo] = m[campo];   // nada más sale del mensaje
          const t = aSegundos(leido.timestamp);
          if (t === null) { resumen.mensajes_sin_fecha += 1; continue; }
          tiempos.push(t);
          if (t < desde || t >= hasta) continue;
          const entrante = Number(leido.dir) === 1;
          const emisor = entrante ? undefined : (String(leido.sentBy) === "0" ? "0" : await seudonimoAsesor(leido.sentBy));
          registros.push(JSON.stringify({ c, ch: leido.channel === undefined ? null : leido.channel, d: entrante ? 1 : 0, s: emisor, t: Math.round(t) }));
        }
        const descendente = tiempos.length > 1 && tiempos[0] > tiempos[tiempos.length - 1];
        if (mensajes.length < TAMANO_PAGINA_MENSAJES || (descendente && Math.min(...tiempos) < desde)) { truncado = false; break; }
      }
      if (fallo) {
        if (erroresSeguidos >= MAX_ERRORES_SEGUIDOS) { decir("Detenido: errores repetidos. No se insiste para no afectar el servicio."); break; }
        indice -= 1; continue;   // reintenta el mismo contacto una vez más tras el error
      }
      if (truncado) resumen.contactos_truncados += 1;
      lineas.push(JSON.stringify({ c, canal: contacto.canal, dt: contacto.dt, st: contacto.st,
                                   asig: contacto.asignado ? await seudonimoAsesor(contacto.asignado) : null, truncado }));
      for (const r of registros) lineas.push(r);
      resumen.mensajes_en_periodo += registros.length;
      resumen.contactos_procesados += 1;
    }
    if ((indice + 1 - reanudar) % CONTACTOS_POR_PARTE === 0) cerrarParte(indice + 1, "avance");
    if ((indice + 1) % 200 === 0) decir(`Avance: ${indice + 1} de ${contactos.length} contactos; ${resumen.solicitudes} solicitudes.`);
  }
  cerrarParte(indice, indice >= contactos.length ? "final" : "detenido");

  resumen.fin = new Date().toISOString();
  resumen.completo = indice >= contactos.length;
  resumen.reanudar_en = resumen.completo ? null : indice;
  resumen.asesores_distintos = asesores.size;
  descargar(`${PREFIJO_ARCHIVO}-resumen-${String(reanudar).padStart(6, "0")}.json`, [JSON.stringify(resumen, null, 1)]);
  console.log(JSON.stringify(resumen, null, 1));
  return resumen;
})();
