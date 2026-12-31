// Base local: se guarda en el teléfono y solo se acepta si su firma, su huella y su serie son correctas.
(() => {
  const D = {}, b64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
  D.huella = async txt => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(txt)));
  D.verificarManifiesto = async (m, llave = AT.CONFIG.llave) => {
    if (!m || typeof m.cuerpo !== 'string' || typeof m.firma !== 'string') throw Error('manifiesto');
    const k = await crypto.subtle.importKey('jwk', llave, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['verify']);
    if (!await crypto.subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, k, b64(m.firma), new TextEncoder().encode(m.cuerpo))) throw Error('firma');
    const c = JSON.parse(m.cuerpo); if (!Number.isInteger(c.serie) || !c.sha256 || !/^[\w.-]+$/.test(c.archivo)) throw Error('manifiesto'); return c;
  };
  D.verificarDatos = async (c, txt) => {
    if (await D.huella(txt) !== c.sha256) throw Error('huella');
    const d = JSON.parse(txt); if (d.serie !== c.serie || !Array.isArray(d.lugares) || !d.lugares.length) throw Error('contenido'); return d;
  };
  // Almacén mínimo clave-valor; si IndexedDB no está, vive en memoria.
  const mem = new Map(); let bd;
  const abrir = () => bd ||= new Promise(r => { try { const q = indexedDB.open('acatur', 1); q.onupgradeneeded = () => q.result.createObjectStore('kv'); q.onsuccess = () => r(q.result); q.onerror = () => r(null); } catch { r(null); } });
  const op = (modo, f) => abrir().then(b => b && new Promise(r => { try { const q = f(b.transaction('kv', modo).objectStore('kv')); q.onsuccess = () => r(q.result); q.onerror = () => r(undefined); } catch { r(undefined); } }));
  D.leer = async k => { const v = await op('readonly', s => s.get(k)); return v === undefined || v === null ? mem.get(k) : v; };
  D.guardar = async (k, v) => { mem.set(k, v); await op('readwrite', s => s.put(v, k)); };
  D.traerManifiesto = async (nuevo = true) => {
    const r = await fetch(AT.CONFIG.datos + 'manifiesto.json' + (nuevo ? '?revisar=' + Date.now() : ''), nuevo ? { cache: 'no-store' } : {}); if (!r.ok) throw Error('red'); return D.verificarManifiesto(await r.json());
  };
  D.traer = async (c, nuevo = true) => {
    const r = await fetch(AT.CONFIG.datos + c.archivo + (nuevo ? '?revisar=' + c.serie : ''), nuevo ? { cache: 'no-store' } : {}); if (!r.ok) throw Error('red'); return D.verificarDatos(c, await r.text());
  };
  D.cargar = async () => { // lo guardado; si no hay, lo que vino con la app
    const g = await D.leer('datos'); if (g?.lugares?.length) return g;
    const d = await D.traer(await D.traerManifiesto(false), false); await D.guardar('datos', d); return d;
  };
  AT.Datos = D;
})();
