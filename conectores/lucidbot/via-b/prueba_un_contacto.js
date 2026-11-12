/*
 * Vía B · Prueba previa con UN contacto (auditoría trimestral, especificación §5).
 *
 * Qué comprueba: que consultar los mensajes de un contacto NO lo marca como leído
 * ni cambia nada en su fila del listado de contactos.
 *
 * Cómo se usa: una persona con sesión en el panel abre la consola del navegador
 * (F12) en la pestaña del panel de la cuenta auditada, cambia CUENTA_ESPERADA si
 * hace falta, pega este archivo completo y pulsa Enter. Hace 4 solicitudes de
 * lectura en total y ninguna escritura.
 *
 * Qué sale del navegador: solo el objeto `resultado` (nombres de campos, tipos,
 * recuentos y códigos HTTP). No sale ningún identificador, nombre, teléfono ni
 * texto de mensaje: los valores se comparan dentro del navegador por su huella
 * SHA-256 y se descartan.
 *
 * Estado: PREPARADO, sin probar contra la plataforma. Los endpoints son internos
 * y pueden cambiar; si la primera solicitud no devuelve JSON, el script se
 * detiene y lo informa.
 */
(async () => {
  const CUENTA_ESPERADA = "1638151";   // parámetro por cliente
  const CONTACTO_ID = null;            // opcional: id de un contacto concreto; null = el primero del listado
  const PAUSA_MS = 5000;               // espera entre lecturas para que un cambio alcance a reflejarse
  const OPERACIONES_PERMITIDAS = ["users/get", "conversations/get"]; // solo lectura
  const CAMPOS_MENSAJE = ["id", "channel", "dir", "sentBy", "timestamp"]; // lo único que se conserva de un mensaje

  const resultado = { prueba: "via-b-un-contacto", cuando: new Date().toISOString(), solicitudes: [] };
  const fin = (motivo) => { resultado.detenido = motivo; console.log(JSON.stringify(resultado, null, 1)); return resultado; };

  // Puerta de cuenta: la pestaña debe ser la de la cuenta auditada.
  const cuentaUrl = new URLSearchParams(location.search).get("acc");
  resultado.cuenta_coincide = cuentaUrl === CUENTA_ESPERADA;
  if (!resultado.cuenta_coincide) return fin("la pestaña no es de la cuenta esperada (parámetro acc)");

  const huella = async (valor) => {
    const datos = new TextEncoder().encode(JSON.stringify(valor === undefined ? null : valor));
    const hash = await crypto.subtle.digest("SHA-256", datos);
    return Array.from(new Uint8Array(hash)).map((b) => b.toString(16).padStart(2, "0")).join("");
  };
  const pausa = (ms) => new Promise((r) => setTimeout(r, ms));

  const pedir = async (cuerpo) => {
    const nombre = `${cuerpo.op}/${cuerpo.op1}`;
    if (!OPERACIONES_PERMITIDAS.includes(nombre)) throw new Error("operación no permitida: " + nombre);
    const r = await fetch("/php/user.php", {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8" },
      body: "param=" + encodeURIComponent(JSON.stringify([cuerpo])),
    });
    let json = null;
    try { json = await r.json(); } catch (e) { /* no era JSON */ }
    resultado.solicitudes.push({ op: nombre, http: r.status, json: json !== null });
    return json;
  };

  // Busca la primera lista de objetos dentro de una respuesta de forma desconocida.
  const primeraLista = (x, nivel = 0) => {
    if (Array.isArray(x) && x.length && typeof x[0] === "object" && x[0] !== null && !Array.isArray(x[0])) return x;
    if (x && typeof x === "object" && nivel < 4) {
      for (const v of Object.values(x)) { const l = primeraLista(v, nivel + 1); if (l) return l; }
    }
    return null;
  };

  const listar = async () => {
    const json = await pedir({
      op: "users", op1: "get", cdts: [], oprt: 1, search_text: "",
      datatable: { start: 0, length: 25, orderByName: [{ column: { name: "dt" }, dir: "desc" }] },
      pageName: "users",
    });
    const filas = primeraLista(json);
    if (!filas) return null;
    const mapa = new Map();
    for (const fila of filas) {
      const campos = {};
      for (const [k, v] of Object.entries(fila)) campos[k] = await huella(v);
      mapa.set(String(fila.id), campos);
    }
    return { mapa, orden: filas.map((f) => String(f.id)) };
  };

  const diferencias = (antes, despues, id) => {
    const a = antes.mapa.get(id), d = despues.mapa.get(id);
    if (!a || !d) return { contacto_en_ambos_listados: false };
    const campos = [...new Set([...Object.keys(a), ...Object.keys(d)])].filter((k) => a[k] !== d[k]).sort();
    let otros = 0;
    for (const [otro, ca] of antes.mapa) {
      if (otro === id) continue;
      const cd = despues.mapa.get(otro);
      if (!cd || Object.keys(ca).some((k) => ca[k] !== cd[k])) otros += 1;
    }
    return { contacto_en_ambos_listados: true, campos_que_cambiaron: campos, otros_contactos_con_cambios: otros,
             posicion_antes: antes.orden.indexOf(id), posicion_despues: despues.orden.indexOf(id) };
  };

  // 1. Listado inicial.
  const l0 = await listar();
  if (!l0) return fin("el listado de contactos no devolvió una lista reconocible");
  const id = CONTACTO_ID ? String(CONTACTO_ID) : l0.orden[0];
  if (!l0.mapa.has(id)) return fin("el contacto elegido no está en la primera página del listado");
  resultado.campos_fila_contacto = Object.keys(l0.mapa.get(id)).sort();
  console.log("Contacto de prueba (solo en pantalla, no se guarda):", id);

  // 2. Control: segundo listado SIN consultar mensajes. Mide los cambios que ocurren solos.
  await pausa(PAUSA_MS);
  const l1 = await listar();
  if (!l1) return fin("el segundo listado falló");
  resultado.control_sin_consulta = diferencias(l0, l1, id);

  // 3. UNA consulta de mensajes del contacto. Se conservan solo nombres de campos y tipos.
  const conv = await pedir({ op: "conversations", op1: "get", id: Number.isNaN(Number(id)) ? id : Number(id), offset: 0, limit: 5 });
  const mensajes = primeraLista(conv) || [];
  const tipos = {};
  for (const m of mensajes) for (const [k, v] of Object.entries(m)) (tipos[k] = tipos[k] || new Set()).add(v === null ? "null" : typeof v);
  resultado.mensajes = {
    devueltos: mensajes.length,
    campos_y_tipos: Object.fromEntries(Object.entries(tipos).sort().map(([k, s]) => [k, [...s].sort()])),
    campos_metadatos_presentes: CAMPOS_MENSAJE.filter((k) => k in tipos),
    campos_metadatos_ausentes: CAMPOS_MENSAJE.filter((k) => !(k in tipos)),
  };

  // 4. Listado posterior: ¿cambió algo en la fila del contacto?
  await pausa(PAUSA_MS);
  const l2 = await listar();
  if (!l2) return fin("el listado posterior falló");
  resultado.tras_consulta = diferencias(l1, l2, id);

  const cambios = resultado.tras_consulta.campos_que_cambiaron || [];
  const ruido = resultado.control_sin_consulta.campos_que_cambiaron || [];
  resultado.veredicto = !resultado.tras_consulta.contacto_en_ambos_listados ? "no concluyente: el contacto salió de la primera página"
    : cambios.length === 0 ? "sin cambios en la fila del contacto"
    : cambios.every((k) => ruido.includes(k)) ? "cambios iguales a los del control (no atribuibles a la consulta)"
    : "CAMBIÓ ALGO: no lanzar el censo";
  console.log(JSON.stringify(resultado, null, 1));
  if (typeof copy === "function") copy(JSON.stringify(resultado, null, 1));
  return resultado;
})();
