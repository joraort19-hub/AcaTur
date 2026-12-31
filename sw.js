// Guarda la app completa en el teléfono. Una versión nueva solo entra en uso cuando la persona acepta:
// lo que se sirve depende del puntero «activa», no de qué service worker esté instalado.
const VERSION = '1.1.0', ARCHIVOS = {"index.html":["wR98Vy5SUPQUKrvHyzvYI4gPNgS9IwzGpoK5wz6rLjg=",2253],"manifest.webmanifest":["IMTBSWpcRAMNgJsHdKnkpswfr+TDFL4l62h3GX9GZdw=",646],"css/app.css":["Fj3gS9axkOzZbnaGFxwqnwJzNMgRzL+KYvINHmwouLw=",15075],"fuentes-mapa/Noto%20Sans%20Italic/0-255.pbf":["Q+38qRwoW6EibwnV501o4Uc6CIxRfwKlIS/2zLEAN9w=",79344],"fuentes-mapa/Noto%20Sans%20Italic/256-511.pbf":["pvn2V0yGpKKKumMMoQF4V86t0jcO0yoSk8NfgZq5vWA=",132976],"fuentes-mapa/Noto%20Sans%20Italic/8192-8447.pbf":["XcTmaAEW/vAb4CTicoWdEwJiYTx+Y0QJpZDl1QrRJK4=",52891],"fuentes-mapa/Noto%20Sans%20Medium/0-255.pbf":["ui8BGN0CTjBBsVjl+etJvAplgBn1P0WOn1wLjvzXm5E=",77628],"fuentes-mapa/Noto%20Sans%20Medium/256-511.pbf":["1egBoaWx1AnTKYw6HhynYyjiMUp1EHiDOmGGIOjmbk0=",129635],"fuentes-mapa/Noto%20Sans%20Medium/8192-8447.pbf":["zDjklWIH8O26Gq90m2Ho9vFnjvGtRD0y7ihbIdDrZ6o=",65101],"fuentes-mapa/Noto%20Sans%20Regular/0-255.pbf":["YsbUmxX6g262qkXiWcfKZ2L0SwEbCeR3du++Sm2xs5c=",76044],"fuentes-mapa/Noto%20Sans%20Regular/256-511.pbf":["Lsp1Yfn1Zrys/aXdBPtYgLrsEyjsD1SEZ4KJoTmU3oo=",127726],"fuentes-mapa/Noto%20Sans%20Regular/8192-8447.pbf":["jql3pYc1L+MbQVn/28mkC+eQVvJHIBfHQuoeSpMYZLk=",64220],"iconos/icono-180.png":["h7gY1EfjnlDavkinzRsips1A3uIdsawKcAnw2KWOTGg=",5713],"iconos/icono-192.png":["LPtAoTO6PX7MV9VR78f1paRsMfk09fWc9gR+GiGAjaY=",9020],"iconos/icono-512.png":["x3VH6dFuISrikJQEu8KkslQkmTenTDHse+hkizlG55M=",35384],"iconos/icono-m.png":["1UnZ5+8179M9nb/wsO2EFiSE9hW8tWdh8qchH/js4yA=",22736],"js/00_config.js":["UFDoXMwJZrtYfzH4EMGXnmnDlyDU6/skEsenXUfk78c=",1050],"js/01_util.js":["RQ+rorR7HnGsQ5I8PccjJbXmfqJLiqJGbdck7vzCf/o=",4828],"js/02_textos.js":["cUTKzp0co1bKLuLki/lO4uiRJmBnW6S5gphMBKAWyI0=",41121],"js/03_datos.js":["fvENSmj4M3hSNejuJ11kplFN6coe52fesj42xe9gzrc=",2828],"js/04_guia.js":["M66WI1crG9myBEuWXxvM2JhG9WKntEk7TySnTVFYXoI=",16654],"js/05_crucero.js":["ZXZpc1NeCsIkEx4dPEb3zYciKEXvxFGj0YkJrWZsvQc=",3384],"js/06_vivo.js":["0AjSj5DuuxGaGoBM/92LrN8w69n4vpNuvt1kZtL3ipQ=",3309],"js/07_actualiza.js":["A2epiKx9QMbY8kRnv2JZp9mc0RNhP12eC9lFRjP38mw=",2116],"js/10_ui.js":["bNfvc+Q4ud3PVyDUta0kg9DoT4XbU1WOGcqiwQUwLc0=",5581],"js/11_mapa.js":["8Gv8TX3v9AndXuBOjrsJp629Wg6rAX369CoVhI0vwOk=",6795],"js/12_vistas.js":["X5eT5K8GteUb4zPFYY67RNLzWLwev0I4k0lWecvaPzk=",25809],"js/13_mirador.js":["37yBjW0EvzfwivFBFnqTrvkaMDcPTuWJwrqetYCD/dU=",4904],"js/20_app.js":["L6yzAeNqJcZ3/vx9ARPU+zz/i0iuYfpl7ZVrj0T/mSI=",16957],"letras/gabarito.woff2":["1HwV0HNujYnreWe4GyA2w0Ez879N/W582WLLKSgH4Ng=",32764],"letras/instrument.woff2":["ucu50fjNKp5Vzp5pcqCEEQL5p0i5lUQQWDUBQCyzdYw=",29248],"mapa/acapulco.pmtiles":["XQAJX5NfRkBLpvAJJnTKdqLXWR7frhlr3yOnETWEYq8=",4033755],"vendor/basemaps.js":["W+6rDg0iCPa2My38e1GL+doDSaS0V2WfS33zcKHSlpU=",38644],"vendor/maplibre-gl.css":["qx5w1Z7EBGW65+cDDaLzzPKBM/1QLmK9WY7vut/XpzI=",70024],"vendor/maplibre-gl.js":["t5Q7pCNJJS8Qs9e4/+Ax38IEzMaR2nX46nZ/N7cgKI0=",1060696],"vendor/pmtiles.js":["yhaHkYLxgL0YZIRXcB7HEG0hWZRNyhB/0Xr8QRDHkFY=",20194]}, DATOS = ["datos/manifiesto.json","datos/datos-2.json"];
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
