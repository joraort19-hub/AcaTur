// Cálculos sin red: distancias, rumbo, sol, formato.
(() => {
  const R = Math.PI / 180, U = {};
  U.ZOCALO = { lat: 16.84869, lon: -99.90851 };
  U.TZ = 'America/Mexico_City';
  U.dist = (a, b) => {
    const p = (b.lat - a.lat) * R, q = (b.lon - a.lon) * R;
    const h = Math.sin(p / 2) ** 2 + Math.cos(a.lat * R) * Math.cos(b.lat * R) * Math.sin(q / 2) ** 2;
    return 12742000 * Math.asin(Math.sqrt(h));
  };
  U.rumbo = (a, b) => {
    const q = (b.lon - a.lon) * R, y = Math.sin(q) * Math.cos(b.lat * R);
    const x = Math.cos(a.lat * R) * Math.sin(b.lat * R) - Math.sin(a.lat * R) * Math.cos(b.lat * R) * Math.cos(q);
    return (Math.atan2(y, x) / R + 360) % 360;
  };
  // La calle nunca es línea recta: se añade un 35 %. A pie 4.2 km/h; en taxi 18 km/h más 6 min de espera.
  U.aPie = m => Math.max(1, Math.round(m * 1.35 / 70));
  U.enTaxi = m => Math.round(m * 1.35 / 300) + 6;
  U.enAcapulco = p => !!p && U.dist(p, { lat: 16.83, lon: -99.85 }) < 40000;
  U.metros = (m, id) => m < 950 ? Math.max(10, Math.round(m / 10) * 10) + ' m' : (m / 1000).toLocaleString(AT.LOCAL[id], { maximumFractionDigits: 1 }) + ' km';
  // Altura del sol en grados (error menor a medio grado).
  U.sol = (f, p = U.ZOCALO) => {
    const d = f / 864e5 - 10957.5, g = (357.529 + .98560028 * d) * R, q = 280.459 + .98564736 * d;
    const L = (q + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g)) * R, e = 23.439 * R;
    const dec = Math.asin(Math.sin(e) * Math.sin(L)), ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L));
    const H = ((18.697374558 + 24.06570982441908 * d) * 15 + p.lon) * R - ra;
    return Math.asin(Math.sin(p.lat * R) * Math.sin(dec) + Math.cos(p.lat * R) * Math.cos(dec) * Math.cos(H)) / R;
  };
  U.fechaLocal = (f = Date.now()) => new Intl.DateTimeFormat('en-CA', { timeZone: U.TZ }).format(f);
  U.minutosLocal = (f = Date.now()) => { const [h, m] = new Intl.DateTimeFormat('en-GB', { timeZone: U.TZ, hour: '2-digit', minute: '2-digit' }).format(f).split(':'); return h % 24 * 60 + +m; };
  U.diaLocal = (f = Date.now()) => new Date(U.fechaLocal(f) + 'T12:00:00Z').getUTCDay();
  // Acapulco usa UTC-6 todo el año.
  U.instante = (fecha, min) => Date.parse(fecha + 'T00:00:00-06:00') + min * 6e4;
  U.solDelDia = (fecha = U.fechaLocal()) => {
    const a = U.instante(fecha, 0); let sale, pone;
    for (let i = 240, v = U.sol(a + 240 * 6e4); i < 1320; i++) { const w = U.sol(a + (i + 1) * 6e4); if (v < -.833 && w >= -.833) sale = i + 1; if (v >= -.833 && w < -.833) pone = i + 1; v = w; }
    return { sale, pone };
  };
  U.hora = min => String(Math.floor(((min % 1440) + 1440) % 1440 / 60)).padStart(2, '0') + ':' + String(((min % 60) + 60) % 60).padStart(2, '0');
  U.aMin = s => { const [h, m] = String(s).split(':'); return h * 60 + +m; };
  U.normal = s => String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’'`´]/g, ' ').replace(/[^\p{L}\p{N}.+$€ ]+/gu, ' ').replace(/\s+/g, ' ').trim();
  U.nombre = (l, id) => typeof l.n === 'string' ? l.n : l.n[id] || l.n.es;
  U.rutas = l => ({
    google: `https://www.google.com/maps/dir/?api=1&destination=${l.lat},${l.lon}`,
    apple: `https://maps.apple.com/?daddr=${l.lat},${l.lon}`,
    waze: `https://waze.com/ul?ll=${l.lat},${l.lon}&navigate=yes`,
  });
  U.cerca = (L, p, n = 6, filtro) => L.filter(filtro || (() => true)).map(l => ({ l, m: U.dist(p, l) })).sort((a, b) => a.m - b.m).slice(0, n);
  AT.U = U;
})();
