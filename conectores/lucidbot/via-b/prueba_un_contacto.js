/*
 * Vía B · Prueba previa con UN contacto (auditoría trimestral, especificación §5).
 *
 * Qué comprueba: que consultar los mensajes de un contacto NO lo marca como leído
 * ni cambia nada en su fila del listado de contactos.
 *
 * Cómo se usa: una persona con sesión en el panel abre la consola del navegador
 * (F12) en la pestaña del panel de la cuenta auditada, pega este archivo completo
 * y pulsa Enter. El navegador pide dos datos en cuadros de diálogo, que se escriben
 * ahí y no en este archivo: el Account ID de la cuenta auditada (tal como figura en
 * VARIABLES.md de la auditoría, no copiado de la pestaña) y el identificador del
 * contacto de prueba. El archivo no lleva datos de ningún cliente.
 *
 * El identificador del contacto vive solo en la memoria de la pestaña mientras
 * corre el script: no se imprime, no se copia y no entra en `resultado`.
 *
 * Solicitudes (todas POST /php/user.php, cuerpo `param=[{…}]`, solo lectura):
 *   A. users/get         de 1 a MAX_PAGINAS veces: páginas de 1000 contactos hasta
 *                        encontrar el contacto indicado.
 *   B. users/get         1 vez: la misma página, sin haber consultado mensajes (control).
 *   C. conversations/get 1 vez: hasta 5 mensajes del contacto indicado.
 *   D. users/get         1 vez: la misma página, después de la consulta.
 *
 * Qué sale del navegador: solo el objeto `resultado` (nombres de campos, tipos,
 * recuentos y códigos HTTP). Ningún identificador, nombre, teléfono ni texto de
 * mensaje: los valores se comparan dentro del navegador por su huella SHA-256.
 *
 * Estado: PREPARADO, sin probar contra la plataforma. Los endpoints son internos
 * y pueden cambiar; si una respuesta no es la esperada, el script se detiene y lo dice.
 */
(async () => {
  const PAUSA_MS = 5000;               // espera entre B, C y D para que un cambio alcance a reflejarse
  const PAUSA_PAGINA_MS = 1100;        // menos de 60 solicitudes por minuto durante la búsqueda
  const MAX_PAGINAS = 25;              // tope de la búsqueda: 25 000 contactos
  const TAMANO_PAGINA = 1000;
  const OPERACIONES_PERMITIDAS = ["users/get", "conversations/get"]; // solo lectura
  const CAMPOS_MENSAJE = ["id", "channel", "dir", "sentBy", "timestamp"]; // lo único que se conserva de un mensaje

  const resultado = { prueba: "via-b-un-contacto", cuando: new Date().toISOString(), solicitudes: [] };
  const fin = (motivo) => { resultado.detenido = motivo; console.log(JSON.stringify(resultado, null, 1)); return resultado; };

  // Puerta de cuenta: la pestaña debe ser la de la cuenta auditada. La cuenta la escribe la persona.
  const CUENTA_ESPERADA = (prompt("Account ID de la cuenta auditada (el de VARIABLES.md):") || "").trim();
  if (!/^\d{4,12}$/.test(CUENTA_ESPERADA)) return fin("no se indicó un Account ID válido (solo dígitos)");
  resultado.cuenta_coincide = new URLSearchParams(location.search).get("acc") === CUENTA_ESPERADA;
  if (!resultado.cuenta_coincide) return fin("la pestaña no es de la cuenta esperada (parámetro acc)");

  // El contacto lo indica la persona al ejecutar. No se guarda ni se muestra.
  const buscado = (prompt("Identificador del contacto de prueba (no se guarda ni se imprime):") || "").trim();
  if (!buscado) return fin("no se indicó un contacto de prueba");
  const soloDigitos = (x) => String(x).replace(/\D/g, "");

  const huella = async (valor) => {
    const datos = new TextEncoder().encode(JSON.stringify(valor === undefined ? null : valor));
    const hash = await crypto.subtle.digest("SHA-256", datos);
    return Array.from(new Uint8Array(hash)).map((b) => b.toString(16).padStart(2, "0")).join("");
  };
  const pausa = (ms) => new Promise((r) => setTimeout(r, ms));

  const pedir = async (cuerpo, etiqueta) => {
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
    resultado.solicitudes.push({ paso: etiqueta, op: nombre, http: r.status, json: json !== null });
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

  const pagina = async (inicio, etiqueta) => primeraLista(await pedir({
    op: "users", op1: "get", cdts: [], oprt: 1, search_text: "",
    datatable: { start: inicio, length: TAMANO_PAGINA, orderByName: [{ column: { name: "dt" }, dir: "desc" }] },
    pageName: "users",
  }, etiqueta));

  // La fila del contacto: coincide el campo `id` o, si no, un campo simple con los mismos dígitos.
  const filaDe = (filas) => {
    for (const fila of filas) if (String(fila.id) === buscado) return { fila, campo: "id" };
    if (soloDigitos(buscado).length >= 7) {
      for (const fila of filas) {
        for (const [k, v] of Object.entries(fila)) {
          if ((typeof v === "string" || typeof v === "number") && soloDigitos(v) === soloDigitos(buscado)) return { fila, campo: k };
        }
      }
    }
    return null;
  };
  const huellas = async (fila) => {
    const campos = {};
    for (const [k, v] of Object.entries(fila)) campos[k] = await huella(v);
    return campos;
  };
  const cambios = (a, d) => [...new Set([...Object.keys(a), ...Object.keys(d)])].filter((k) => a[k] !== d[k]).sort();

  // A. Buscar el contacto, página por página.
  let inicio = 0, hallado = null;
  for (let n = 0; n < MAX_PAGINAS && !hallado; n += 1) {
    const filas = await pagina(inicio, "A-buscar");
    if (!filas) return fin(n === 0 ? "el listado de contactos no devolvió una lista reconocible" : "el contacto no está en el listado");
    hallado = filaDe(filas);
    if (!hallado) { if (filas.length < TAMANO_PAGINA) return fin("el contacto no está en el listado"); inicio += TAMANO_PAGINA; await pausa(PAUSA_PAGINA_MS); }
  }
  if (!hallado) return fin("no se encontró el contacto dentro del tope de páginas");
  const idContacto = hallado.fila.id;              // solo en memoria
  resultado.contacto_hallado_por_campo = hallado.campo;
  resultado.campos_fila_contacto = Object.keys(hallado.fila).sort();
  const h0 = await huellas(hallado.fila);

  const releer = async (etiqueta) => {
    const filas = await pagina(inicio, etiqueta);
    const fila = filas && filas.find((f) => String(f.id) === String(idContacto));
    return fila ? huellas(fila) : null;
  };

  // B. Control: la misma página SIN consultar mensajes. Mide los cambios que ocurren solos.
  await pausa(PAUSA_MS);
  const h1 = await releer("B-control");
  if (!h1) return fin("el contacto salió de su página antes de la consulta (no concluyente)");
  resultado.control_sin_consulta = { campos_que_cambiaron: cambios(h0, h1) };

  // C. UNA consulta de mensajes. Se conservan solo nombres de campos y tipos; los valores se descartan.
  const conv = await pedir({ op: "conversations", op1: "get", id: idContacto, offset: 0, limit: 5 }, "C-mensajes");
  const mensajes = primeraLista(conv) || [];
  const tipos = {};
  for (const m of mensajes) for (const [k, v] of Object.entries(m)) (tipos[k] = tipos[k] || new Set()).add(v === null ? "null" : typeof v);
  resultado.mensajes = {
    devueltos: mensajes.length,
    campos_y_tipos: Object.fromEntries(Object.entries(tipos).sort().map(([k, s]) => [k, [...s].sort()])),
    campos_metadatos_presentes: CAMPOS_MENSAJE.filter((k) => k in tipos),
    campos_metadatos_ausentes: CAMPOS_MENSAJE.filter((k) => !(k in tipos)),
  };

  // D. La misma página después de la consulta: ¿cambió algo en la fila del contacto?
  await pausa(PAUSA_MS);
  const h2 = await releer("D-posterior");
  if (!h2) return fin("el contacto salió de su página después de la consulta (no concluyente)");
  resultado.tras_consulta = { campos_que_cambiaron: cambios(h1, h2) };

  const tras = resultado.tras_consulta.campos_que_cambiaron, ruido = resultado.control_sin_consulta.campos_que_cambiaron;
  resultado.veredicto = mensajes.length === 0 ? "no concluyente: la consulta no devolvió mensajes"
    : tras.length === 0 ? "sin cambios en la fila del contacto"
    : tras.every((k) => ruido.includes(k)) ? "cambios iguales a los del control (no atribuibles a la consulta)"
    : "CAMBIÓ ALGO: no lanzar el censo";
  console.log(JSON.stringify(resultado, null, 1));
  if (typeof copy === "function") copy(JSON.stringify(resultado, null, 1));
  return resultado;
})();
