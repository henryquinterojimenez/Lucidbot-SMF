// Vigía de Skool — texto de una lección y subtítulo íntegro de su video nativo.
// Se ejecuta en la página de la lección (…/classroom/<curso>?md=<lección>) después de pulsar
// reproducir una vez (el reproductor no carga la lista de subtítulos hasta entonces).
// Solo lee: pide los fragmentos de subtítulo que el propio reproductor usaría. Pausa el video.
//
// Uso: pegar este archivo y, a continuación,
//   await leccionSkool()   -> vuelca texto, adjuntos y el primer bloque de subtítulo
//   leccionSkoolSigue()    -> vuelca el bloque siguiente (repetir mientras devuelva más de 0)
// El resultado queda en <article>; se lee con la lectura de texto de página.
const leccionSkool = async () => {
  const props = JSON.parse(document.getElementById('__NEXT_DATA__').textContent).props.pageProps;
  let titulo = '', texto = '', recursos = '[]', enlace = '';
  const plano = d => {
    if (!d) return '';
    let s = '';
    try {
      const r = x => {
        if (Array.isArray(x)) return x.forEach(r);
        if (!x || typeof x !== 'object') return;
        if (x.type === 'text') { s += x.text || ''; (x.marks || []).forEach(k => { if (k.type === 'link') s += ' <' + ((k.attrs || {}).href || '') + '> '; }); }
        else if (x.type === 'image') s += ' [IMAGEN] ';
        if (x.content) r(x.content);
        if (['paragraph', 'listItem', 'heading'].includes(x.type)) s += '\n';
      };
      r(JSON.parse(d.replace(/^\[v2\]/, '')));
    } catch (e) { s = d; }
    return s;
  };
  const buscar = n => {
    const u = n.course || {}, md = u.metadata || {};
    if (u.id === props.selectedModule) { titulo = md.title || ''; texto = plano(md.desc); recursos = md.resources || '[]'; enlace = md.videoLink || (md.videoId ? 'video nativo de Skool' : 'sin video'); }
    (n.children || []).forEach(buscar);
  };
  buscar(props.course);

  const parrafos = [];
  let pista = 'sin reproductor nativo', fallos = 0, duracion = null;
  const mp = document.querySelector('mux-player');
  if (mp) {
    let hls = null;
    for (let k = 0; k < 30; k++) { hls = mp._hls || (mp.media && mp.media._hls); if (hls && hls.subtitleTracks && hls.subtitleTracks.length) break; await new Promise(r => setTimeout(r, 500)); }
    let video = null;
    const entrar = r => r.querySelectorAll('*').forEach(el => { if (el.tagName === 'VIDEO') video = el; if (el.shadowRoot) entrar(el.shadowRoot); });
    entrar(document);
    if (video) { video.pause(); duracion = Math.round(video.duration); }
    const nombres = (hls && hls.subtitleTracks || []).map(t => t.name);
    pista = nombres.join(', ') || 'sin pistas de subtítulos';
    const i = Math.max(0, nombres.findIndex(n => /spanish|espa/i.test(n)));
    if (nombres.length && !(hls.subtitleTracks[i] && hls.subtitleTracks[i].details)) {
      hls.subtitleTrack = i;
      const tt = video && [...video.textTracks].find(t => t.kind === 'subtitles');
      if (tt) tt.mode = 'hidden';
      for (let k = 0; k < 30 && !(hls.subtitleTracks[i] && hls.subtitleTracks[i].details); k++) await new Promise(r => setTimeout(r, 500));
    }
    const fragmentos = nombres.length ? ((hls.subtitleTracks[i] || {}).details || {}).fragments || [] : [];
    const pedir = async u => { for (let k = 0; k < 4; k++) { try { const r = await fetch(u); if (r.ok) return await r.text(); } catch (e) {} await new Promise(r => setTimeout(r, 800)); } return null; };
    const lineas = [];
    for (const f of fragmentos) {
      const t = await pedir(f.url);
      if (t === null) { fallos++; continue; }
      for (const b of t.split(/\r?\n\r?\n/)) {
        const m = b.match(/(\d+):(\d+):(\d+)\.(\d+)\s+-->/);
        if (!m) continue;
        const s = (+m[1]) * 3600 + (+m[2]) * 60 + (+m[3]);
        const frase = b.split(/\r?\n/).filter(l => !l.includes('-->') && !/^\d+$/.test(l.trim()) && !l.startsWith('WEBVTT') && !l.startsWith('X-TIMESTAMP')).join(' ').replace(/<[^>]+>/g, '').trim();
        if (frase) lineas.push([s, frase]);
      }
    }
    lineas.sort((a, b) => a[0] - b[0]);
    let actual = '', marca = -999, anterior = '';
    for (const [s, frase] of lineas) {
      if (frase === anterior) continue;
      anterior = frase;
      if (s - marca >= 300) { if (actual) parrafos.push(actual); actual = '[' + Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0') + '] '; marca = s; }
      actual += frase + ' ';
    }
    if (actual) parrafos.push(actual);
    pista += ' · fragmentos=' + fragmentos.length + ' · fallidos=' + fallos;
  }
  window.__skoolParrafos = parrafos;
  window.__skoolIndice = 0;
  window.__skoolCabecera = 'LECCION ' + titulo + ' · video=' + enlace + ' · duracion_s=' + duracion + ' · pista=' + pista + ' · caracteres=' + parrafos.join('').length;
  const cuerpo = '<p>TEXTO: ' + (texto || '(sin texto)').replace(/</g, '&lt;').replace(/\n/g, ' / ') + '</p><p>RECURSOS: ' + recursos.replace(/</g, '&lt;') + '</p>';
  return leccionSkoolSigue(cuerpo);
};

// Vuelca el siguiente bloque (unos 48.000 caracteres) del subtítulo. Devuelve los caracteres volcados.
const leccionSkoolSigue = (previo) => {
  const p = window.__skoolParrafos || [];
  const desde = window.__skoolIndice || 0;
  let n = 0, html = '';
  while (window.__skoolIndice < p.length && (n === 0 || n + p[window.__skoolIndice].length < 48000)) {
    html += '<p>' + p[window.__skoolIndice].replace(/</g, '&lt;') + '</p>';
    n += p[window.__skoolIndice].length;
    window.__skoolIndice++;
  }
  document.body.innerHTML = '<article><h1>' + (window.__skoolCabecera || '') + ' · parrafos ' + desde + '-' + (window.__skoolIndice - 1) + ' de ' + p.length + '</h1>' + (previo || '') + html + '</article>';
  return n;
};
