// Rutas a pie sin internet: calles de OpenStreetMap con relieve, buscadas en el teléfono.
(() => {
  const { U } = AT, R = {}; let g = null;
  const KM = 106.52, KL = 110.6, metros = (a, b) => Math.hypot((g.lon[b] - g.lon[a]) * KM, (g.lat[b] - g.lat[a]) * KL) / 100;
  R.leer = buf => { // formato descrito en fuente/datos/grafo.py
    const d = new DataView(buf), c = d.getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, c))); let o = 4 + c;
    const t = (A, n) => { const x = new A(buf, o, n); o += Math.ceil(n * A.BYTES_PER_ELEMENT / 4) * 4; return x; };
    const q = { ...h, lat: t(Int32Array, h.n), lon: t(Int32Array, h.n), alt: t(Int16Array, h.n), a: t(Uint32Array, h.e), b: t(Uint32Array, h.e), m: t(Uint16Array, h.e), tipo: t(Uint8Array, h.e), calle: t(Uint16Array, h.e), ini: t(Uint32Array, h.e + 1), geo: t(Int16Array, h.g * 2) };
    q.pri = new Uint32Array(h.n + 1); for (let i = 0; i < h.e; i++) { q.pri[q.a[i] + 1]++; q.pri[q.b[i] + 1]++; } for (let i = 0; i < h.n; i++) q.pri[i + 1] += q.pri[i];
    q.ady = new Uint32Array(h.e * 2); const p = q.pri.slice(); for (let i = 0; i < h.e; i++) { q.ady[p[q.a[i]]++] = i; q.ady[p[q.b[i]]++] = i; } return g = q;
  };
  R.abrir = async (traer = fetch) => g || R.leer(await (await traer('mapa/calles.bin')).arrayBuffer());
  const nodo = p => { const la = p.lat * 1e5, lo = p.lon * 1e5; let k = -1, d = 1e18; for (let i = 0; i < g.n; i++) { const y = (g.lat[i] - la) * KL, x = (g.lon[i] - lo) * KM, q = x * x + y * y; if (q < d) { d = q; k = i; } } return { k, m: Math.sqrt(d) / 100 }; };
  const camina = (ini, fin, op) => { // A*; si «fin» es función, el nodo más cercano que la cumpla
    const T = new Float64Array(g.n).fill(Infinity), de = new Int32Array(g.n).fill(-1), listo = new Uint8Array(g.n), H = [[0, ini]], f = typeof fin === 'function', h = f ? () => 0 : n => metros(n, fin);
    const mete = x => { let i = H.push(x) - 1; while (i) { const p = (i - 1) >> 1; if (H[p][0] <= x[0]) break; H[i] = H[p]; i = p; } H[i] = x; };
    const saca = () => { const r = H[0], x = H.pop(); if (H.length) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= H.length) break; if (c + 1 < H.length && H[c + 1][0] < H[c][0]) c++; if (H[c][0] >= x[0]) break; H[i] = H[c]; i = c; } H[i] = x; } return r; };
    T[ini] = 0; while (H.length) {
      const n = saca()[1]; if (listo[n]) continue; listo[n] = 1; if (f ? fin(n) : n === fin) { const E = []; for (let x = n; x !== ini;) { const e = de[x], v = g.a[e] === x ? g.b[e] : g.a[e]; E.push([e, v]); x = v; } return E.reverse(); }
      for (let i = g.pri[n]; i < g.pri[n + 1]; i++) {
        const e = g.ady[i], v = g.a[e] === n ? g.b[e] : g.a[e]; if (listo[v]) continue; const m = g.m[e], s = (g.alt[v] - g.alt[n]) / m; let c = m;
        if (m > 25) c *= 1 + Math.min(1.5, Math.abs(s) * 3); if (g.tipo[e] === 1) c *= 1.3; if (op.facil) { if (g.tipo[e] === 1) continue; if (m > 25 && Math.abs(s) > .08) c *= 6; }
        if (T[n] + c < T[v]) { T[v] = T[n] + c; de[v] = e; mete([T[v] + h(v), v]); }
      }
    } return null;
  };
  const arma = (E, desde, hasta, ini) => {
    const L = [[desde.lon, desde.lat], [g.lon[ini] / 1e5, g.lat[ini] / 1e5]], P = []; let m = 0, sube = 0, baja = 0, gradas = 0, ult = g.alt[ini], fin = ini, rumbo = null;
    for (const [e, n] of E) {
      const ida = g.a[e] === n, v = ida ? g.b[e] : g.a[e], G = []; for (let i = g.ini[e]; i < g.ini[e + 1]; i++) G.push([(g.lon[g.a[e]] + g.geo[2 * i + 1]) / 1e5, (g.lat[g.a[e]] + g.geo[2 * i]) / 1e5]); if (!ida) G.reverse(); G.push([g.lon[v] / 1e5, g.lat[v] / 1e5]);
      const p = L.at(-1), a = U.rumbo({ lon: p[0], lat: p[1] }, { lon: G[0][0], lat: G[0][1] }), giro = rumbo === null ? 0 : ((a - rumbo + 540) % 360) - 180, z = g.nombres[g.calle[e]], u = P.at(-1), gr = g.tipo[e] === 1;
      if (!u || (z !== u.calle && (Math.abs(giro) > 32 || (z && u.m > 60))) || gr !== !!u.gradas) P.push({ giro: !u ? 'sal' : gr ? 'gradas' : giro > 32 ? 'der' : giro < -32 ? 'izq' : 'sigue', calle: z, m: 0, gradas: gr, p: { lon: p[0], lat: p[1] } });
      P.at(-1).m += g.m[e]; m += g.m[e]; if (gr) gradas += g.m[e]; L.push(...G); const q = L.at(-2), w = L.at(-1); rumbo = U.rumbo({ lon: q[0], lat: q[1] }, { lon: w[0], lat: w[1] }); fin = v; const d = g.alt[v] - ult; if (Math.abs(d) >= 4) { if (d > 0) sube += d; else baja -= d; ult = g.alt[v]; }
    }
    if (hasta) L.push([hasta.lon, hasta.lat]); m += U.dist(desde, { lon: L[1][0], lat: L[1][1] }) + (hasta ? U.dist(hasta, { lon: L.at(-2)[0], lat: L.at(-2)[1] }) : 0);
    return { m: Math.round(m), min: Math.max(1, Math.round(m / 75 + sube / 10)), sube: Math.round(sube), baja: Math.round(baja), gradas: Math.round(gradas), pasos: P.filter(p => p.m > 12), linea: L, alto: g.alt[fin], fin: { lon: L.at(-1)[0], lat: L.at(-1)[1] } };
  };
  R.buscar = (a, b, op = {}) => { if (!g) return null; const x = nodo(a), y = nodo(b); if (x.m > 500 || y.m > 500) return null; const E = camina(x.k, y.k, op); return E && arma(E, a, b, x.k); };
  // Terreno alto más cercano: 40 m o más sobre el mar, y que siga alto alrededor. El relieve es un modelo: no sustituye la señalización.
  R.alto = (a, min = 40) => { if (!g) return null; const x = nodo(a); if (x.m > 500) return null; const firme = n => { if (g.alt[n] < min) return false; for (let i = g.pri[n]; i < g.pri[n + 1]; i++) { const e = g.ady[i]; if (g.alt[g.a[e] === n ? g.b[e] : g.a[e]] < min - 8) return false; } return true; }; const E = camina(x.k, firme, {}); return E && arma(E, a, null, x.k); };
  AT.Ruta = R;
})();
