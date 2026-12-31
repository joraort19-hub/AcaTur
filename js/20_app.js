// Estado, navegación y acciones.
(() => {
  const { U, E, V, Datos, Vivo, Guia, Mapa, Actualiza, $ } = AT, { esc, i } = E, t = (k, v) => esc(AT.t(k, v)), html = document.documentElement;
  const app = AT.app = { charla: [], guardados: new Set(), pos: null, tema: 'auto', ia: true, vista: 'ahora', sellos: {}, verif: [], sub: '' };
  app.cerca = () => U.enAcapulco(app.pos) && app.pos !== 'no'; app.origen = () => app.cerca() ? app.pos : U.ZOCALO; app.lugar = id => app.datos.lugares.find(l => l.id === id);
  app.instalada = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const VISTAS = ['ahora', 'mapa', 'guia', 'crucero', 'util', 'paseos'], MENU = ['ahora', 'mapa', 'guia', 'paseos', 'util'], Mas = AT.Mas;
  const barra = () => { const r = navigator.onLine; $('#barra').innerHTML = `<a class="marca" href="#ahora" aria-label="AcaTur"><span class="nombre">${AT.Arte.marca()}caTur</span><small class="${r ? '' : 'no'}">${t(r ? 'con_senal' : 'sin_senal')}</small></a><button class="b" data-a="idiomas" aria-label="${t('idioma')}">${i('idioma')}${AT.idioma.toUpperCase()}</button><button class="b sos" data-a="sos">${i('tel')}${t('ayuda')}</button>`; $('#menu').innerHTML = MENU.map(v => `<a href="#${v}" ${v === (app.vista === 'crucero' ? 'paseos' : app.vista) ? 'aria-current="page"' : ''}>${i(v)}<span>${t(v)}</span></a>`).join(''); $('#menu').setAttribute('aria-label', 'AcaTur'); };
  const pintar = (foco) => {
    if (app.vista !== 'mapa' || !$('#mapa')) Mapa.cerrar(); const v = $('#vista'); v.innerHTML = V[app.vista](); barra();
    if (app.vista === 'mapa') { Mapa.abrir($('#lienzo'), foco); app.modoLista(false); Mas.panel(); } if (app.vista === 'guia') scrollTo(0, 1e6); if (app.vista === 'util') convierte();
  };
  app.pintar = pintar;
  const ruta = () => {
    const h = decodeURIComponent(location.hash.slice(1)); let foco;
    if (h.startsWith('lugar-')) { const l = app.lugar(h.slice(6)); app.vista = 'ahora'; pintar(); if (l) app.ficha(l.id); return; }
    if (h.startsWith('mapa-')) { foco = app.lugar(h.slice(5)); app.vista = 'mapa'; if (foco) { Mapa.q = ''; Mapa.sub = ''; Mapa.cat = foco.top ? 'todos' : foco.cat; } }
    else if (h.startsWith('paseos')) { app.vista = 'paseos'; app.sub = h.slice(7); if (app.sub === 'frente' && !app.cerca()) app.ubicar(true).then(() => app.sub === 'frente' && app.vista === 'paseos' && app.cerca() && pintar()); } else if (h === 'verificar') { app.vista = 'paseos'; app.sub = 'verificar'; }
    else if (h.startsWith('seguir-')) { app.vista = 'ahora'; pintar(); Mas.seguir(h.slice(7)); return; }
    else if (h.startsWith('util-')) { app.vista = 'util'; app.abierto = h.slice(5); } else { app.vista = VISTAS.includes(h) ? h : 'ahora'; app.abierto = ''; }
    E.cerrar(); pintar(foco); if (app.vista === 'util' && app.abierto) $('#util-' + CSS.escape(app.abierto))?.scrollIntoView({ block: 'start' }); else if (app.vista !== 'guia') scrollTo(0, 0);
  };
  const hueco = () => { const l = $('#listado'), s = $('.sobre'); if (l && s) l.style.paddingTop = s.offsetHeight + 12 + 'px'; }; addEventListener('resize', hueco); // la lista empieza justo debajo de los filtros
  app.modoLista = (si) => { app.lista = si; const l = $('#listado'); if (!l) return; l.hidden = !si; if (si) { l.innerHTML = V.listado(); hueco(); } const b = $('#b-lista'); b.innerHTML = i(si ? 'mapa' : 'lista') + `<span>${t(si ? 'mapa' : 'lista')}</span>`; };
  const filtro = (ajustar) => { document.querySelectorAll('.chips button').forEach(b => b.setAttribute('aria-pressed', b.dataset.c === Mapa.cat && !Mapa.q)); const x = $('[data-a=limpiar]'); if (x) x.hidden = !Mapa.q; const s = $('#sub'); if (s) s.innerHTML = V.sub(); hueco(); if (app.lista) $('#listado').innerHTML = V.listado(); Mapa.pintar(ajustar); };
  app.ficha = id => { const l = app.lugar(id); if (l) E.hoja(U.nombre(l, AT.idioma), V.ficha(l), E.ic(l.cat)); };
  const convierte = () => { const k = Vivo.v.cambio, r = $('#res'); if (!k || !r) return; const n = Math.max(0, +$('#monto').value || 0), m = $('#mon').value; r.textContent = `${n.toLocaleString(AT.LOCAL[AT.idioma])} ${m} = ${(n / k.v[m] * k.v.MXN).toLocaleString(AT.LOCAL[AT.idioma], { maximumFractionDigits: 2 })} MXN`; };
  // Ubicación
  let vigila; app.ubicar = (callado) => new Promise(ok => {
    if (!navigator.geolocation) { app.pos = 'no'; if (!callado) E.aviso(AT.t('ubi_no')); return ok(); } let uno;
    const pon = p => { app.pos = { lat: p.coords.latitude, lon: p.coords.longitude, pre: p.coords.accuracy }; Mas.au.cerca(); Mas.llega(); Mapa.ubicar(!uno && !callado); if (!uno) { uno = 1; Datos.guardar('ubica', true); if (!callado && !app.cerca()) E.aviso(AT.t('ubi_lejos')); ok(); } };
    if (vigila != null) navigator.geolocation.clearWatch(vigila); vigila = navigator.geolocation.watchPosition(pon, () => { if (!uno) { uno = 1; if (!app.cerca()) app.pos = 'no'; if (!callado) E.aviso(AT.t('ubi_no')); ok(); } }, { enableHighAccuracy: true, maximumAge: 15000, timeout: 15000 });
  });
  // Guía
  app.preguntar = async (texto) => {
    texto = texto.trim().slice(0, 400); if (!texto) return; const antes = app.charla.filter(m => !m.inicio).map(m => ({ de: m.de, texto: m.texto })); app.charla.push({ de: 'persona', texto }); const ctx = { idioma: AT.idioma, datos: app.datos, pos: app.pos, vivo: Vivo.v, ahora: Date.now() };
    const local = Guia.responder(texto, ctx), espera = { espera: 1, idioma: local.idioma }; let r = local; app.charla.push(espera); if (app.vista !== 'guia') location.hash = 'guia'; else pintar();
    if (AT.CONFIG.asistente && app.ia && navigator.onLine && local.intencion !== 'emergencia') try { r = await Guia.nube(texto, antes, ctx); } catch { /* contesta el guía local */ }
    app.charla[app.charla.indexOf(espera)] = { de: 'guia', ...r }; if (app.charla.length > 60) app.charla.splice(1, 2); if (app.vista === 'guia') { pintar(); if (matchMedia('(pointer:fine)').matches) $('#di').focus({ preventScroll: true }); }
  };
  // Actualizaciones: un solo mensaje para datos y aplicación
  let hallado; app.revisar = async (manual) => {
    const r = await Actualiza.revisar(app.datos.serie); if (!r.datos && !r.app) { if (r.error === 'mal') E.aviso(AT.t('act_mal')); else if (manual) E.aviso(AT.t(r.error ? 'act_sinred' : 'act_aldia')); return; }
    const clave = (r.app?.app || '') + '/' + (r.datos?.serie || ''), no = await Datos.leer('luego'); if (!manual && (no?.clave === clave && Date.now() - no.h < 864e5 || $('#hoja').open || $('#lookout').open)) return;
    hallado = { ...r, clave }; const nov = [...(r.datos?.novedades?.[AT.idioma] || []), ...(r.app?.novedades?.[AT.idioma] || [])], bytes = (r.datos?.bytes || 0) + (r.app?.bytes || 0);
    E.hoja(AT.t('act_hay'), `<ul style="margin:0;padding-left:20px">${nov.map(n => `<li>${esc(n)}</li>`).join('')}</ul><p class="chico">${[r.datos && AT.t('act_datos'), r.app && AT.t('act_app', { v: r.app.app })].filter(Boolean).map(esc).join(', ')}. ${t('act_pesa', { p: Actualiza.kb(bytes) })}</p><div id="act-pie" class="fila"><button class="b uno" data-a="act-si">${t('act_si')}</button><button class="b" data-a="act-no">${t('act_no')}</button></div>`);
  };
  const actualizar = async () => {
    const r = hallado; $('#act-pie').innerHTML = `<progress max="100" value="2"></progress><p class="chico" id="act-n">${t('cargando')}</p>`;
    try {
      if (r.datos) { const d = await Datos.traer(r.datos); await Datos.guardar('datos', d); app.datos = d; navigator.serviceWorker?.controller?.postMessage({ q: 'datos', serie: d.serie, archivo: r.datos.archivo }); }
      if (r.app) { await Actualiza.aplicarApp(r.app, n => { const p = $('#act-pie progress'); if (p) { p.value = n; $('#act-n').textContent = AT.t('act_bajando', { n }); } }); await Datos.guardar('recien', 1); location.reload(); return; }
      E.cerrar(); pintar(); E.vibra(40); E.aviso(AT.t('act_lista'));
    } catch (e) { E.cerrar(); pintar(); E.aviso(AT.t(['huella', 'contenido', 'firma', 'integridad'].includes(e.message) ? 'act_mal' : 'act_sinred')); }
  };
  let instala; addEventListener('beforeinstallprompt', e => { e.preventDefault(); instala = e; });
  const idiomas = () => { const h = E.hoja(AT.t('elige'), `<div class="idiomas-t flores"><span class="nombre">${AT.Arte.marca()}caTur</span><p class="lema">${t('lema')}</p></div><div class="idiomas">${Object.entries(AT.IDIOMAS).map(([k, n]) => `<button class="b" lang="${k}" data-a="pon-idioma" data-v="${k}" aria-pressed="${k === AT.idioma}">${n}</button>`).join('')}</div>`); return h; };
  const ponIdioma = async v => { AT.idioma = v; html.lang = v === 'zh' ? 'zh-Hans' : v; await Datos.guardar('idioma', v); if (app.charla.length <= 1) saluda(); marca(); };
  const saluda = () => { app.charla = [{ de: 'guia', inicio: 1, idioma: AT.idioma, texto: AT.t('saludo'), acciones: ['ej1', 'ej2', 'ej3', 'ej4', 'ej5'].map(k => ({ pregunta: AT.t(k) })) }]; };
  const ponTema = v => { app.tema = v; const o = v === 'oscuro' || (v === 'auto' && matchMedia('(prefers-color-scheme:dark)').matches); html.dataset.tema = o ? 'oscuro' : 'claro'; $('meta[name=theme-color]').content = o ? '#0e1c2e' : '#0b5e73'; };
  matchMedia('(prefers-color-scheme:dark)').addEventListener('change', () => { if (app.tema === 'auto') { ponTema('auto'); if (app.vista === 'mapa') pintar(); } });
  const marca = () => navigator.serviceWorker?.ready.then(r => r.active?.postMessage({ q: 'marca', serie: app.datos.serie, titulo: 'AcaTur', cuerpo: AT.t('act_hay') })).catch(() => { });
  const guardaPlan = p => { app.plan = p; Datos.guardar('plan', p); };
  const X = {
    ...Mas.X, acc: () => { Mapa.acc = !Mapa.acc; $('[data-a=acc]').setAttribute('aria-pressed', Mapa.acc); filtro(true); },
    cerrar: E.cerrar, sos: () => { E.hoja(AT.t('sos_titulo'), V.sos()); }, idiomas, revisar: () => app.revisar(true), 'act-si': actualizar, mirador: () => AT.Mirador.abrir(),
    'act-no': () => { Datos.guardar('luego', { clave: hallado.clave, h: Date.now() }); E.cerrar(); }, ficha: b => app.ficha(b.dataset.id), rutas: b => { const l = app.lugar(b.dataset.id); E.hoja(U.nombre(l, AT.idioma), V.rutas(l), E.ic(l.cat)); },
    'en-mapa': b => { E.cerrar(); const h = '#mapa-' + b.dataset.id; if (location.hash === h) ruta(); else location.hash = h; }, 'pon-idioma': async b => { await ponIdioma(b.dataset.v); E.cerrar(); pintar(); },
    guardar: b => { const k = b.dataset.id, g = app.guardados, si = !g.has(k); si ? g.add(k) : g.delete(k); Datos.guardar('guardados', [...g]); b.setAttribute('aria-pressed', si); b.querySelector('span').textContent = AT.t(si ? 'guardado' : 'guardar'); E.vibra(15); if (app.vista === 'ahora') pintar(); },
    compartir: async b => { const l = app.lugar(b.dataset.id), n = U.nombre(l, AT.idioma), url = AT.CONFIG.sitio + '#lugar-' + l.id; try { if (navigator.share) await navigator.share({ title: n, text: n + ', Acapulco', url }); else { await navigator.clipboard.writeText(n + ' ' + url); E.aviso(AT.t('copiado')); } } catch { } },
    oir: b => { if (!E.di(b.dataset.t, b.dataset.l)) E.aviso(b.dataset.t); }, preguntar: b => app.preguntar(b.dataset.q),
    mic: b => { if (app.oido) { app.oido.stop(); return; } app.oido = E.oye(AT.idioma, s => { app.oido = null; const m = $('#mic'); m?.classList.remove('oye'); if ($('#di')) $('#di').placeholder = AT.t('pregunta'); if (s) app.preguntar(s); }); if (!app.oido) return E.aviso(AT.t('voz_no')); b.classList.add('oye'); $('#di').placeholder = AT.t('oyendo'); E.vibra(20); },
    ubicar: async () => { const s = $('#hoja').open; await app.ubicar(); if (s) X.sos(); if (app.vista !== 'mapa') pintar(); }, yo: async () => { await app.ubicar(); if (app.cerca()) Mapa.ubicar(true); filtro(); },
    sub: b => { Mapa.sub = b.dataset.s; filtro(true); }, 'ver-cat': b => { Mapa.cat = b.dataset.c; Mapa.sub = ''; Mapa.q = ''; location.hash = 'mapa'; },
    cat: b => { Mapa.cat = b.dataset.c; Mapa.sub = ''; Mapa.q = ''; $('#q').value = ''; filtro(true); }, limpiar: () => { Mapa.q = ''; $('#q').value = ''; filtro(true); $('#q').focus(); }, lista: () => app.modoLista(!app.lista),
    cr: b => { leeCrucero(); app.formCrucero[b.dataset.k] = b.dataset.k === 'taxi' ? b.dataset.v === '1' : b.dataset.v; b.parentNode.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); }, 'cr-borrar': () => { guardaPlan(null); pintar(); scrollTo(0, 0); },
    ics: () => E.archivo('AcaTur-regreso.ics', 'text/calendar', AT.ics(app.plan.fecha, app.plan.limite, AT.t('cr_alarma') + (app.plan.barco ? ' ' + app.plan.barco : ''), 'Terminal Marítima de Acapulco')),
    instalar: async () => { if (instala) { instala.prompt(); instala = null; } else E.hoja(AT.t('instalar'), `<p>${t(/iP(hone|ad|od)|Macintosh.*Mobile/.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Mac/.test(navigator.platform)) ? 'instalar_ios' : 'instalar_menu')}</p>`); },
    avisar: async () => { try { if (await Notification.requestPermission() !== 'granted') throw 0; const r = await navigator.serviceWorker.ready; await r.periodicSync.register('revisar', { minInterval: 864e5 }); E.aviso(AT.t('act_lista')); } catch { E.aviso(AT.t('error')); } },
  };
  const leeCrucero = () => { const f = app.formCrucero; if ($('#desde')) { f.desde = $('#desde').value; f.limite = $('#limite').value; f.barco = $('#barco').value; f.dia = $('#dia').value; } return f; };
  addEventListener('click', async e => { const b = e.target.closest('[data-a]'); if (b) { try { await X[b.dataset.a]?.(b); } catch (x) { console.error(x); E.aviso(AT.t('error')); } } else if (e.target === $('#hoja')) E.cerrar(); });
  addEventListener('click', e => { const a = e.target.closest('a[href*="google.com/maps/search"]'); if (a && !navigator.onLine) { e.preventDefault(); E.aviso(AT.t('google_red')); } });
  addEventListener('submit', e => {
    e.preventDefault(); const f = e.target.dataset.f; if (f === 'guia') { const v = $('#di').value; $('#di').value = ''; app.preguntar(v); }
    if (f === 'viaje') { Mas.viaje(); scrollTo(0, 420); } if (['medica', 'opinion', 'negocio'].includes(f)) Mas[f]();
    if (f === 'crucero') { const c = leeCrucero(), fecha = c.dia, B = c.barco.split('|'), barco = B[0] === fecha ? B[1] : ''; const desde = U.aMin(c.desde), limite = U.aMin(c.limite); guardaPlan({ fecha, barco, desde, limite, r: AT.planear({ lugares: app.datos.lugares, desde, limite, taxi: c.taxi, gusto: c.gusto, dia: U.diaLocal(U.instante(fecha, 720)) }) }); pintar(); scrollTo(0, 0); }
  });
  let q; addEventListener('input', e => { if (e.target.id === 'q') { Mapa.q = e.target.value; clearTimeout(q); q = setTimeout(() => { filtro(true); clearTimeout(app.tUso); const v = Mapa.q; app.tUso = setTimeout(() => Mas.uso(v, Mapa.filtrar().length), 2500); }, 220); } if (e.target.id === 'me-q') $('#me-l').innerHTML = Mas.menu(e.target.value); if (e.target.matches('[data-compara]')) e.target.parentNode.style.setProperty('--x', e.target.value + '%'); if (['monto', 'mon'].includes(e.target.id)) convierte(); });
  addEventListener('change', async e => {
    const k = e.target.id, v = e.target.value; if (k === 'idioma') { app.abierto = 'ajustes'; await ponIdioma(v); pintar(); } if (k === 'tema') { ponTema(v); Datos.guardar('tema', v); } if (e.target.dataset.foto) { Mas.foto(e.target); return; } if (k === 'rt-facil') { app.facil = e.target.checked; Datos.guardar('facil', app.facil); X.trazar(app.ruta.b, app.facil); } if (k === 'au-auto') { app.autoAudio = e.target.checked; Datos.guardar('autoAudio', app.autoAudio); if (app.autoAudio && !app.cerca()) app.ubicar(); } if (k === 'stats') { app.stats = e.target.checked; Datos.guardar('stats', app.stats); }
    if (k === 'ia') { app.ia = e.target.checked; Datos.guardar('ia', app.ia); }
    if (k === 'barco' && v) { const [d, , a, b] = v.split('|'); $('#dia').value = d; $('#desde').value = U.hora(U.aMin(a) + 60); $('#limite').value = U.hora(U.aMin(b) - 60); }
  });
  addEventListener('hashchange', ruta);
  const red = async () => { barra(); if (navigator.onLine) { if (await Vivo.refrescar() && ['ahora', 'util'].includes(app.vista) && !$('#hoja').open) refresca(); app.revisar(); Mas.vacia(); } };
  const refresca = () => { if (app.vista === 'util') app.abierto = [...document.querySelectorAll('#vista details[open]')].pop()?.id.slice(5); const y = scrollY; if (document.activeElement?.matches('input,select')) return; pintar(); scrollTo(0, y); };
  addEventListener('online', red); addEventListener('offline', barra); let vista = Date.now(); addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - vista > 6e5) { vista = Date.now(); if (app.vista === 'ahora' && !$('#hoja').open) refresca(); red(); } });
  setInterval(Mas.minuto, 30000);
  let avisado; setInterval(() => { const p = app.plan; if (!p) return; const { m, txt } = V.falta(p), r = $('#reloj'); if (r) { r.querySelector('b').textContent = txt; if (m <= 60 !== r.classList.contains('pronto')) pintar(); } for (const k of [60, 30, 15]) if (m === k && avisado !== k) { avisado = k; E.vibra([300, 120, 300]); E.aviso(AT.t('cr_vuelve')); } }, 15000);
  // Arranque
  (async () => {
    const guardado = await Datos.leer('idioma'), nav = (navigator.languages || []).map(l => l.slice(0, 2)).find(l => AT.IDIOMAS[l]); AT.idioma = guardado || nav || 'es'; html.lang = AT.idioma === 'zh' ? 'zh-Hans' : AT.idioma; app.tema = await Datos.leer('tema') || 'auto'; ponTema(app.tema);
    try { app.datos = await Datos.cargar(); } catch (e) { console.error(e); $('#vista').innerHTML = `<section><h1>AcaTur</h1><p>${t('error')}</p><p style="margin-top:14px"><a class="b sos" href="tel:911">911</a></p></section>`; return; }
    app.guardados = new Set(await Datos.leer('guardados') || []); app.ia = await Datos.leer('ia') !== false; app.plan = await Datos.leer('plan') || null; if (app.plan && U.instante(app.plan.fecha, app.plan.limite) < Date.now() - 432e5) app.plan = null;
    for (const [k, v] of [['sellos', {}], ['verif', []], ['viaje', null], ['medica', null], ['famCada', 0], ['facil', false], ['autoAudio', false], ['stats', false], ['insignias', {}], ['probados', {}], ['escuchadas', {}]]) app[k] = await Datos.leer(k) || v;
    await Vivo.iniciar(); saluda(); ruta(); if (!guardado) { const h = idiomas(); h.addEventListener('close', () => Datos.guardar('idioma', AT.idioma), { once: true }); }
    if (await Datos.leer('recien')) { Datos.guardar('recien', 0); E.aviso(AT.t('act_lista')); }
    if (await Datos.leer('ubica')) app.ubicar(true).then(() => { if (app.vista === 'ahora' && !$('#hoja').open) refresca(); });
    html.dataset.app = 'lista'; navigator.storage?.persist?.().catch(() => { });
    if ('serviceWorker' in navigator && location.protocol !== 'file:') try { const nuevo = !navigator.serviceWorker.controller; await navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }); navigator.serviceWorker.ready.then(async () => { marca(); html.dataset.offline = 'listo'; if (nuevo && !await Datos.leer('dicho')) { Datos.guardar('dicho', 1); E.aviso(AT.t('listo_offline')); } }); } catch (e) { console.warn('sw', e); }
    await red();
  })();
})();
