// Revisa el repositorio publicado y pide permiso. Nada nuevo se usa hasta que la persona acepta.
(() => {
  const A = {}, { Datos } = AT;
  A.mayor = (a, b) => { const x = String(a).split('.').map(Number), y = String(b).split('.').map(Number); for (let i = 0; i < 3; i++) if ((x[i] || 0) !== (y[i] || 0)) return (x[i] || 0) > (y[i] || 0); return false; };
  A.peso = (nuevo, viejo = {}) => Object.entries(nuevo).reduce((n, [k, [h, b]]) => n + (viejo[k]?.[0] === h ? 0 : b), 0);
  A.kb = b => b < 1e6 ? Math.max(1, Math.round(b / 1024)) + ' KB' : (b / 1048576).toFixed(1) + ' MB';
  A.revisar = async serie => { // → {datos?, app?, error?}
    const R = {};
    if (!navigator.onLine) return { error: 'red' };
    try { const c = await Datos.traerManifiesto(); if (c.serie > serie) R.datos = c; } catch (e) { R.error = ['firma', 'manifiesto'].includes(e.message) ? 'mal' : 'red'; }
    if (navigator.serviceWorker?.controller) try {
      const r = await fetch('version.json?revisar=' + Date.now(), { cache: 'no-store' }); if (r.ok) { const v = await r.json(); if (A.mayor(v.app, AT.CONFIG.version)) { const mio = await (await fetch('version.json')).json().catch(() => ({})); R.app = { ...v, bytes: A.peso(v.archivos, mio.archivos) }; } }
    } catch { R.error ||= 'red'; }
    return R;
  };
  const decir = (sw, m, avance) => new Promise((ok, mal) => { const c = new MessageChannel(), x = setTimeout(() => mal(Error('tiempo')), 18e4); c.port1.onmessage = e => { if (e.data.avance != null) return avance?.(e.data.avance); clearTimeout(x); e.data.error ? mal(Error(e.data.error)) : ok(e.data); }; sw.postMessage(m, [c.port2]); });
  A.aplicarApp = async (v, avance) => {
    const r = await navigator.serviceWorker.getRegistration(); await r.update();
    for (let i = 0; i < 60; i++) { const w = r.active; if (w && !r.installing && !r.waiting && (await decir(w, { q: 'version' })).version === v.app) { await decir(w, { q: 'instalar' }, avance); return true; } await new Promise(z => setTimeout(z, 500)); }
    throw Error('red'); // el sitio aún no termina de publicar la versión
  };
  AT.Actualiza = A;
})();
