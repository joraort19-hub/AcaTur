// Guarda la app completa en el teléfono. Una versión nueva solo entra en uso cuando la persona acepta:
// lo que se sirve depende del puntero «activa», no de qué service worker esté instalado.
const VERSION = '__VERSION__', ARCHIVOS = __ARCHIVOS__, DATOS = __DATOS__;
const META = 'acatur-meta', CD = 'acatur-datos', nombre = v => 'acatur-app-' + v, clave = p => new URL(p, registration.scope).href;
const lee = async k => (await (await caches.open(META)).match(clave('__' + k)))?.json(), pon = async (k, v) => (await caches.open(META)).put(clave('__' + k), new Response(JSON.stringify(v)));
const b64 = b => btoa(String.fromCharCode(...new Uint8Array(b)));
async function instalar(avance) {
  const antes = await lee('activa'), nueva = await caches.open(nombre(VERSION)), vieja = antes && antes !== VERSION ? await caches.open(nombre(antes)) : null, H = vieja ? (await (await vieja.match(clave('version.json')))?.json())?.archivos || {} : {};
  const L = Object.entries(ARCHIVOS), total = L.reduce((n, [p, [h, b]]) => n + (H[p]?.[0] === h ? 0 : b), 0) || 1; let hecho = 0;
  const uno = async ([p, [h, b]]) => {
    if (await nueva.match(clave(p))) return; const c = H[p]?.[0] === h && await vieja.match(clave(p)); if (c) return nueva.put(clave(p), c);
    const r = await fetch(clave(p) + '?v=' + h.slice(0, 8).replace(/\W/g, '_'), { cache: 'reload' }); if (!r.ok) throw Error('red'); const d = await r.arrayBuffer(); if (b64(await crypto.subtle.digest('SHA-256', d)) !== h) throw Error('integridad');
    await nueva.put(clave(p), new Response(d, { headers: { 'content-type': r.headers.get('content-type') || 'application/octet-stream' } })); hecho += b; avance?.(Math.min(99, Math.round(hecho / total * 100)));
  };
  for (let i = 0; i < L.length; i += 5) await Promise.all(L.slice(i, i + 5).map(uno));
  await nueva.put(clave('version.json'), new Response(JSON.stringify({ app: VERSION, archivos: ARCHIVOS }), { headers: { 'content-type': 'application/json' } })); await pon('activa', VERSION);
  for (const k of await caches.keys()) if (k.startsWith('acatur-app-') && k !== nombre(VERSION)) await caches.delete(k);
}
addEventListener('install', e => e.waitUntil((async () => { if (!await lee('activa')) { await (await caches.open(CD)).addAll(DATOS.map(clave)); await instalar(); } await skipWaiting(); })()));
addEventListener('activate', e => e.waitUntil(clients.claim()));
addEventListener('message', e => {
  const m = e.data, p = e.ports[0];
  if (m.q === 'version') p.postMessage({ version: VERSION });
  if (m.q === 'instalar') e.waitUntil(instalar(n => p.postMessage({ avance: n })).then(() => p.postMessage({ ok: 1 }), x => p.postMessage({ error: x.message })));
  if (m.q === 'marca') e.waitUntil(pon('marca', m));
  if (m.q === 'datos') e.waitUntil((async () => { const c = await caches.open(CD); for (const k of await c.keys()) await c.delete(k); await c.addAll([clave('datos/manifiesto.json'), clave('datos/' + m.archivo)]); await pon('marca', { ...await lee('marca'), serie: m.serie }); })().catch(() => { }));
});
addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || u.origin !== location.origin || !u.href.startsWith(registration.scope) || u.searchParams.has('revisar')) return;
  e.respondWith((async () => {
    u.search = u.hash = ''; const datos = u.href.startsWith(clave('datos/')), a = await lee('activa'), c = datos ? CD : a && nombre(a);
    const r = c && await (await caches.open(c)).match(e.request.mode === 'navigate' ? clave('index.html') : u.href); return r || fetch(e.request);
  })());
});
addEventListener('periodicsync', e => { if (e.tag === 'revisar') e.waitUntil((async () => {
  const x = '?revisar=' + Date.now(), [v, d, m, a] = await Promise.all([fetch(clave('version.json') + x).then(r => r.json()), fetch(clave('datos/manifiesto.json') + x).then(r => r.json()), lee('marca'), lee('activa')]);
  if (m && (v.app !== a || JSON.parse(d.cuerpo).serie > m.serie)) await registration.showNotification(m.titulo, { body: m.cuerpo, icon: clave('iconos/icono-192.png'), tag: 'actualiza' });
})()); });
addEventListener('notificationclick', e => { e.notification.close(); e.waitUntil(clients.matchAll({ type: 'window' }).then(L => L[0] ? L[0].focus() : clients.openWindow(registration.scope))); });
