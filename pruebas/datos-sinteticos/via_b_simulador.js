/*
 * Simulador del panel para probar los scripts de la vía B con node, sin red ni navegador.
 * Datos 100 % ficticios. Uso: node via_b_simulador.js <script.js> <respuestas-de-prompt-en-JSON>
 * Imprime un JSON con las solicitudes hechas, lo impreso en consola y los archivos «descargados».
 */
const fs = require("fs");

const [, , rutaScript, respuestasPrompt] = process.argv;
const respuestas = JSON.parse(respuestasPrompt || "[]");
const base = Date.parse("2026-10-05T10:00:00-05:00") / 1000;

// Tres contactos ficticios; el 102 solo tiene mensajes fuera del periodo y el 103 usa milisegundos.
const contactos = [
  { id: 101, name: "NOMBRE-SECRETO-A", phone: "573001234567", c: "whatsapp", dt: 1750000000, st: 1, assigned_to: 55, unread: 1 },
  { id: 102, name: "NOMBRE-SECRETO-B", phone: "573001234568", c: "whatsapp", dt: 1750000100, st: 0, assigned_to: null, unread: 0 },
  { id: 103, name: "NOMBRE-SECRETO-C", phone: "573001234569", c: "webchat", dt: 1750000200, st: 1, assigned_to: 56, unread: 0 },
];
const mensajes = {
  101: [
    { id: 1, channel: "whatsapp", dir: 1, sentBy: null, timestamp: base, text: "TEXTO-SECRETO-1" },
    { id: 2, channel: "whatsapp", dir: 0, sentBy: 0, timestamp: base + 5, text: "TEXTO-SECRETO-2" },
    { id: 3, channel: "whatsapp", dir: 0, sentBy: 55, timestamp: base + 1205, text: "TEXTO-SECRETO-3" },
  ],
  102: [{ id: 4, channel: "whatsapp", dir: 1, sentBy: null, timestamp: base - 400 * 86400, text: "TEXTO-SECRETO-4" }],
  103: [{ id: 5, channel: "webchat", dir: 0, sentBy: 0, timestamp: (base + 7 * 86400) * 1000, text: "TEXTO-SECRETO-5" }],
};

const salida = { solicitudes: [], consola: [], descargas: [], prompts: 0 };
const pendientes = [];

globalThis.location = { search: "?acc=1000001" };  // cuenta sintética
globalThis.window = globalThis;
globalThis.prompt = () => { salida.prompts += 1; return respuestas.shift() ?? null; };
globalThis.console = { log: (...a) => salida.consola.push(a.map((x) => (typeof x === "string" ? x : JSON.stringify(x))).join(" ")) };
globalThis.document = {
  body: { appendChild() {} },
  createElement: () => {
    const enlace = { remove() {}, click() { pendientes.push(enlace.blob.text().then((texto) => salida.descargas.push({ nombre: enlace.download, texto }))); } };
    Object.defineProperty(enlace, "href", { set(v) { enlace.blob = v; } });
    return enlace;
  },
};
URL.createObjectURL = (blob) => blob;
URL.revokeObjectURL = () => {};
globalThis.fetch = async (ruta, opciones) => {
  const cuerpo = JSON.parse(decodeURIComponent(opciones.body.replace(/^param=/, "")))[0];
  salida.solicitudes.push({ metodo: opciones.method, ruta, op: cuerpo.op, op1: cuerpo.op1 });
  let datos;
  if (cuerpo.op === "users" && cuerpo.op1 === "get") {
    const orden = cuerpo.datatable.orderByName[0].dir === "asc" ? contactos : [...contactos].reverse();
    datos = { recordsTotal: contactos.length, data: orden.slice(cuerpo.datatable.start, cuerpo.datatable.start + cuerpo.datatable.length) };
  } else if (cuerpo.op === "conversations" && cuerpo.op1 === "get") {
    datos = { data: (mensajes[cuerpo.id] || []).slice(cuerpo.offset, cuerpo.offset + cuerpo.limit) };
    // Con SIMULAR_MARCA_LEIDO=1 el panel ficticio marca el contacto como leído al consultar sus mensajes.
    if (process.env.SIMULAR_MARCA_LEIDO === "1") for (const c of contactos) if (c.id === cuerpo.id) c.unread = 0;
  } else {
    throw new Error("el simulador no conoce la operación " + cuerpo.op + "/" + cuerpo.op1);
  }
  return { status: 200, json: async () => datos };
};

(async () => {
  // Las pausas se reducen para la prueba; el resto del script corre tal cual.
  const codigo = fs.readFileSync(rutaScript, "utf-8").replace(/const (PAUSA\w*) = \d+;/g, "const $1 = 1;");
  try {
    salida.resultado = await (0, eval)(codigo);
  } catch (e) {
    salida.error = String(e && e.message);
  }
  await Promise.all(pendientes);
  process.stdout.write(JSON.stringify(salida), () => process.exit(0));
})();
