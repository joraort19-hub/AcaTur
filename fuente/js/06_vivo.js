// Servicios públicos en vivo. Cada dato se guarda con su hora; si no hay red se muestra el último.
(() => {
  const { U, Datos } = AT, V = { v: {} }, Z = { lat: 16.84, lon: -99.9 };
  const pide = async (url, ms = 9000) => { const c = new AbortController(), x = setTimeout(() => c.abort(), ms); try { const r = await fetch(url, { signal: c.signal }); if (!r.ok) throw Error(r.status); return await r.json(); } finally { clearTimeout(x); } };
  V.cielo = c => c === 0 ? 0 : c <= 2 ? 1 : c === 3 ? 2 : c <= 48 ? 3 : c >= 95 ? 5 : 4;
  const F = {
    clima: [20, async () => { const j = await pide('https://api.open-meteo.com/v1/forecast?latitude=16.85&longitude=-99.88&current=temperature_2m,weather_code,wind_speed_10m&daily=uv_index_max,precipitation_probability_max,precipitation_sum&timezone=America%2FMexico_City&forecast_days=1&past_days=1'); return { temp: j.current.temperature_2m, cielo: V.cielo(j.current.weather_code), viento: j.current.wind_speed_10m, uv: j.daily.uv_index_max.at(-1), lluvia: j.daily.precipitation_probability_max.at(-1), mm: Math.max(0, ...(j.daily.precipitation_sum || [0])) }; }],
    mar: [40, async () => { const j = await pide('https://marine-api.open-meteo.com/v1/marine?latitude=16.8&longitude=-99.9&current=wave_height,sea_surface_temperature'); if (j.current.wave_height == null) throw Error('vacio'); return { olas: j.current.wave_height, agua: j.current.sea_surface_temperature }; }],
    cambio: [360, async () => { const j = await pide('https://api.frankfurter.dev/v1/latest?base=USD&symbols=MXN,CAD,EUR,CNY'); return { dia: j.date, v: { USD: 1, ...j.rates } }; }],
    sismos: [10, async () => { const j = await pide(`https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&latitude=16.86&longitude=-99.88&maxradiuskm=300&minmagnitude=4.5&orderby=time&limit=5&starttime=${new Date(Date.now() - 864e5).toISOString().slice(0, 19)}`); return { l: j.features.map(f => ({ m: f.properties.mag, h: f.properties.time, k: Math.round(U.dist(Z, { lon: f.geometry.coordinates[0], lat: f.geometry.coordinates[1] }) / 1000) })) }; }],
    ciclones: [60, async () => { const j = await pide('https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH?eventlist=TC'); return { l: j.features.filter(f => f.geometry?.type === 'Point' && String(f.properties.iscurrent) === 'true').map(f => ({ n: f.properties.eventname, k: Math.round(U.dist(Z, { lon: f.geometry.coordinates[0], lat: f.geometry.coordinates[1] }) / 1000) })).filter(x => x.k < 1000) }; }],
  };
  if (AT.CONFIG.asistente) F.banderas = [30, async () => await pide(AT.CONFIG.asistente.replace(/\/$/, '') + '/banderas')]; // las publica Turismo desde el tablero
  V.iniciar = async () => { V.v = await Datos.leer('vivo') || {}; };
  V.refrescar = async (forzar) => {
    if (!navigator.onLine) return; let cambio = false;
    await Promise.all(Object.entries(F).map(async ([k, [min, f]]) => { if (!forzar && V.v[k] && Date.now() - V.v[k].hora < min * 6e4) return; try { V.v[k] = { ...await f(), hora: Date.now() }; cambio = true; } catch { /* se conserva el dato anterior */ } }));
    if (cambio) await Datos.guardar('vivo', V.v); return cambio;
  };
  V.avisos = (ahora = Date.now()) => { // null = no se pudo revisar en las últimas 3 horas
    const f = x => x && ahora - x.hora < 108e5, { sismos: s, ciclones: c } = V.v; const L = [];
    if (f(c)) c.l.forEach(x => L.push({ tipo: 'ciclon', ...x })); if (f(s)) s.l.forEach(x => ahora - x.h < 864e5 && L.push({ tipo: 'sismo', ...x }));
    return L.length ? L : f(s) && f(c) ? [] : null;
  };
  AT.Vivo = V;
})();
