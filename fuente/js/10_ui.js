// Piezas comunes de interfaz.
(() => {
  const E = {}, $ = s => document.querySelector(s); AT.$ = $; AT.E = E;
  E.esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const P = E.P = {
    ahora: 'M12 3v2M5.6 5.6 7 7M3 12h2M18.4 5.6 17 7M21 12h-2M7.5 14a4.5 4.5 0 1 1 9 0M2 18h20M6 21.5h12', mapa: 'M9 4 3 6.5v13L9 17l6 3 6-2.500v-13L15 7 9 4ZM9 4v13M15 7v13', guia: 'M4 5h16v11H10l-5 4v-4H4zM8 9h8M8 12.500h5', crucero: 'M4 14h16l-2 5H6zM7 14V9h10v5M10 9V5h4v4M2 21.500c2 0 2-1 4-1s2 1 4 1 2-1 4-1 2 1 4 1 2-1 4-1', util: 'M4 7h10M18 7h2M4 17h2M10 17h10M16 4.500v5M8 14.500v5',
    ver: 'M12 3l2.600 5.600 6.100.700-4.500 4.200 1.200 6L12 16.500l-5.400 3 1.200-6L3.300 9.300l6.100-.7z', playa: 'M12 5v15M3 12a9 8 0 0 1 18 0zM3 21h18', cultura: 'M3 9l9-5 9 5zM5 9v9M10 9v9M14 9v9M19 9v9M3 20.500h18', mirador: 'M2 12s4-6.500 10-6.500S22 12 22 12s-4 6.500-10 6.500S2 12 2 12ZM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6', naturaleza: 'M12 21v-8M12 13C6 13 4 9 4 4c5 0 8 3 8 9ZM12 16c0-5 3-7 8-7 0 5-3 7-8 7', compras: 'M5 8h14l1 12H4zM9 8a3 3 0 0 1 6 0', comer: 'M7 3v7a2.500 2.500 0 0 1-5 0V3M4.500 12.500V21M17 3c-3 2-3 8 0 9.500V21M17 3v9.500', noche: 'M4 4h16l-8 9zM12 13v7M8 20.500h8', dormir: 'M3 19V6M3 15h18v4M21 15v-2a4 4 0 0 0-4-4h-7v6M6.500 9.500v3', transporte: 'M5 4h14v13H5zM5 11h14M8 20v-3M16 20v-3M8 14h.010M16 14h.010', salud: 'M9 3h6v6h6v6h-6v6H9v-6H3V9h6z', farmacia: 'M5 5l14 14M8.500 3.500a5 5 0 0 0-5 5c0 1.500.600 2.600 1.500 3.500l7 7a5 5 0 0 0 7-7l-7-7c-.900-.900-2-1.500-3.500-1.500', banco: 'M3 7h18v11H3zM12 10a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5', super: 'M3 4h3l2 11h10l2-8H7M9 19.500h.010M17 19.500h.010', gasolina: 'M5 21V4h9v17M3 21h13M14 10h2.500v6a1.800 1.800 0 0 0 3.500 0V8l-3-3M7.500 7.500h4v3h-4z',
    x: 'M6 6l12 12M18 6 6 18', busca: 'M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13M15.500 15.500 21 21', tel: 'M6 3h4l1.500 5L9 10a12 12 0 0 0 5 5l2-2.500 5 1.500v4a2.500 2.500 0 0 1-2.500 2.500C10.500 20.500 3.500 13.500 3.500 5.500A2.500 2.500 0 0 1 6 3', voz: 'M4 9.500v5h4l5 4v-13l-5 4zM16.500 9a4 4 0 0 1 0 6M19 6.500a8 8 0 0 1 0 11', mic: 'M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3M5.500 11a6.500 6.500 0 0 0 13 0M12 17.500V21', envia: 'M4 12 20 4l-5 16-3.500-6.500z', ruta: 'M12 2.500 21.500 12 12 21.500 2.500 12zM9 15v-4h6M12.500 8.500 15 11l-2.500 2.500', hora: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M12 7v5l3.500 2', precio: 'M12 3v18M16.500 7c-1-1.500-2.500-2-4.500-2-2.500 0-4 1.300-4 3 0 4.500 9 2.500 9 7.500 0 2-2 3.500-5 3.500-2.500 0-4-.800-5-2.500', olas: 'M2 8c3 0 3-2 5-2s3 2 5 2 3-2 5-2 3 2 5 2M2 13c3 0 3-2 5-2s3 2 5 2 3-2 5-2 3 2 5 2M2 18c3 0 3-2 5-2s3 2 5 2 3-2 5-2 3 2 5 2', cam: 'M3 7h12v10H3zM15 11l6-3.500v9L15 13', yo: 'M12 2v3M12 19v3M2 12h3M19 12h3M12 6a6 6 0 1 0 0 12 6 6 0 0 0 0-12', lista: 'M8 6h13M8 12h13M8 18h13M3.500 6h.010M3.500 12h.010M3.500 18h.010', comparte: 'M12 15V3M8 6.500 12 3l4 3.500M5 11v10h14V11', corazon: 'M12 20.500 4 12.500a5 5 0 0 1 8-6 5 5 0 0 1 8 6z', alerta: 'M12 3 2 20.500h20zM12 10v4.500M12 17.500h.010', idioma: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M3 12h18M12 3c-5 5-5 13 0 18M12 3c5 5 5 13 0 18', baja: 'M12 3v12M7.500 11l4.500 4.500 4.500-4.500M4 20.500h16', info: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M12 11v5.500M12 7.500h.010', frase: 'M4 5h16v11H10l-5 4v-4H4z',
  };
  E.i = k => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${P[k] || P.ver}"/></svg>`;
  E.COLOR = { ver: '#a3586d', playa: '#17677f', cultura: '#5c4a72', mirador: '#b4532f', naturaleza: '#3f7048', compras: '#8a4a7d', comer: '#b3492f', noche: '#3d3563', dormir: '#4f6187', transporte: '#3a5f6b', salud: '#c02a2f', farmacia: '#2d7a5a', banco: '#5f6a3a', super: '#86601f', gasolina: '#6b5648' };
  E.ic = c => `<span class="ic" style="--c:${E.COLOR[c]}">${E.i(c)}</span>`;
  let x; E.aviso = s => { const a = $('#aviso'); a.textContent = s; a.className = 'si'; clearTimeout(x); x = setTimeout(() => a.className = '', 4200); };
  E.hoja = (titulo, cuerpo, ic = '') => {
    const h = $('#hoja'); h.innerHTML = `<div class="tapa">${ic}<h2 id="hoja-t">${E.esc(titulo)}</h2><button class="x" data-a="cerrar" aria-label="${E.esc(AT.t('cerrar'))}">${E.i('x')}</button></div><div class="cuerpo">${cuerpo}</div>`;
    h.setAttribute('aria-labelledby', 'hoja-t'); if (!h.open) h.showModal(); h.scrollTop = 0; return h;
  };
  E.cerrar = () => $('#hoja').open && $('#hoja').close();
  E.vibra = p => { try { navigator.vibrate?.(p); } catch { } };
  E.archivo = (nombre, tipo, txt) => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([txt], { type: tipo })); a.download = nombre; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); };
  E.di = (txt, id) => { // voz del teléfono, funciona sin red si la voz está instalada
    const s = window.speechSynthesis; if (!s) return false; s.cancel(); const u = new SpeechSynthesisUtterance(txt); u.lang = AT.LOCAL[id]; const v = s.getVoices().find(v => v.lang.replace('_', '-') === u.lang) || s.getVoices().find(v => v.lang.startsWith(id)); if (v) u.voice = v; u.rate = .95; s.speak(u); return true;
  };
  E.oye = (id, alFin) => { // reconocimiento de voz; en la mayoría de los teléfonos necesita red
    const R = window.SpeechRecognition || window.webkitSpeechRecognition; if (!R) return null; const r = new R(); r.lang = AT.LOCAL[id]; r.interimResults = false; let ok;
    r.onresult = e => { ok = e.results[0][0].transcript; }; r.onerror = () => { }; r.onend = () => alFin(ok); r.start(); return r;
  };
})();
