// Vigía de Skool — índice de lecciones y comparación con el índice anterior.
// Se ejecuta en la página https://www.skool.com/<comunidad>/classroom con la sesión iniciada.
// Solo lee: pide las páginas de cada curso desde la propia pestaña. No pulsa nada ni marca lecciones.
//
// Uso (herramienta de JavaScript del navegador): pegar este archivo y, a continuación,
//   await vigiaSkool(null)            -> vuelca el índice actual  {curso: {leccion: huella}}
//   await vigiaSkool(<índice base>)   -> vuelca solo las diferencias con el índice base
// El resultado queda en la página dentro de <article>; se lee con la lectura de texto de página
// (la salida directa de JavaScript se corta a unos 1.000 caracteres).
const vigiaSkool = async (base) => {
  const comunidad = location.pathname.split('/')[1];
  const props = JSON.parse(document.getElementById('__NEXT_DATA__').textContent).props.pageProps;
  const cursos = (props.allCourses || []).map(c => ({ id: c.name, titulo: (c.metadata || {}).title || '' }));
  const huella = s => { let x = 5381; for (let i = 0; i < s.length; i++) x = ((x << 5) + x + s.charCodeAt(i)) >>> 0; return x.toString(36); };
  const tipoVideo = md => md.videoId ? 'skool' : (md.videoLink ? (/loom/.test(md.videoLink) ? 'loom' : (/youtu/.test(md.videoLink) ? 'youtube' : 'otro')) : 'sin-video');
  const actual = {}, detalle = {}, errores = [];
  for (const c of cursos) {
    actual[c.id] = {};
    try {
      const html = await fetch('/' + comunidad + '/classroom/' + c.id).then(r => r.text());
      const m = html.match(/<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)<\/script>/);
      const arbol = JSON.parse(m[1]).props.pageProps.course;
      const recorrer = n => {
        const u = n.course || {}, md = u.metadata || {};
        if (u.unitType === 'module') {
          const clave = u.id.slice(0, 12);
          actual[c.id][clave] = huella([md.title, md.desc, md.resources, md.videoLink, md.videoId].join('|'));
          detalle[c.id + ':' + clave] = { md: u.id, titulo: md.title || '', video: tipoVideo(md),
            texto: (md.desc || '').length, recursos: (md.resources && md.resources !== '[]') ? 1 : 0 };
        }
        (n.children || []).forEach(recorrer);
      };
      recorrer(arbol);
    } catch (e) { errores.push(c.id + ': ' + e.message); }
  }
  const total = Object.values(actual).reduce((n, l) => n + Object.keys(l).length, 0);
  let lineas;
  if (!base) {
    lineas = ['INDICE ' + JSON.stringify(actual)];
  } else {
    lineas = [];
    const fila = (marca, curso, clave) => {
      const d = detalle[curso + ':' + clave] || {};
      lineas.push([marca, curso, d.md || clave, d.video || '', 'texto=' + (d.texto || 0), 'recursos=' + (d.recursos || 0), d.titulo || ''].join(' | '));
    };
    for (const c of cursos) {
      if (!base[c.id]) lineas.push('CURSO-NUEVO | ' + c.id + ' | ' + c.titulo);
      const antes = base[c.id] || {};
      for (const [clave, h] of Object.entries(actual[c.id])) {
        if (!(clave in antes)) fila('NUEVA', c.id, clave);
        else if (antes[clave] !== h) fila('CAMBIADA', c.id, clave);
      }
    }
    for (const [curso, lecciones] of Object.entries(base)) {
      if (!actual[curso]) { lineas.push('CURSO-RETIRADO | ' + curso); continue; }
      for (const clave of Object.keys(lecciones)) if (!(clave in actual[curso])) lineas.push('RETIRADA | ' + curso + ' | ' + clave);
    }
    if (!lineas.length) lineas.push('SIN-NOVEDADES');
    lineas.push('INDICE ' + JSON.stringify(actual));
  }
  const cabecera = 'VIGIA-SKOOL cursos=' + cursos.length + ' lecciones=' + total + ' errores=' + errores.length + (errores.length ? ' ' + errores.join('; ') : '');
  document.body.innerHTML = '<article><h1>' + cabecera + '</h1>' + lineas.map(x => '<p>' + x.replace(/</g, '&lt;') + '</p>').join('') + '</article>';
  return cabecera;
};
