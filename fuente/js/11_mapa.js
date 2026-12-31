// Mapa sin conexión: un solo archivo con las calles de Acapulco, dibujado en el teléfono.
(() => {
  const { U, E } = AT, M = { cat: 'todos', q: '', sub: '', acc: false, trazo: null }; let mapa, yo, proto, listo = false;
  const oscuro = () => document.documentElement.dataset.tema === 'oscuro';
  const estilo = async () => {
    const F = { ...basemaps.namedFlavor(oscuro() ? 'dark' : 'light'), ...(oscuro() ? { background: '#1d1629', earth: '#2a2039', water: '#143c4c', buildings: '#362a49', park_a: '#2c3a3a', park_b: '#2c4038', wood_a: '#2a3836', wood_b: '#2a3836', scrub_a: '#2a3438', scrub_b: '#2a3438', beach: '#5a4a45', sand: '#5a4a45', major: '#6a5684', highway: '#86658f', minor_a: '#4a3b60', minor_b: '#4a3b60', other: '#3f3253', link: '#5d4b75' } : { background: '#fdeed6', earth: '#fdeed6', water: '#8cc6d6', buildings: '#f1ddc0', park_a: '#d3dfb4', park_b: '#c4d8a6', wood_a: '#d8e2bd', wood_b: '#cddcb0', scrub_a: '#e3e6c4', scrub_b: '#dce3bd', beach: '#fbd99a', sand: '#fbd99a', major: '#fffaf0', highway: '#f7c98a', minor_a: '#fffaf0', minor_b: '#fffaf0', minor_service: '#fffaf0', link: '#fffaf0', other: '#fff4e2', pedestrian: '#f6e2c6', hospital: '#f8d9d2', school: '#f3e3d8', military: '#ecdcc6', industrial: '#efe0cc', aerodrome: '#e8dcd6' }) }; delete F.pois;
    const L = basemaps.layers('base', F, { lang: AT.idioma === 'zh' ? 'zh-Hans' : AT.idioma }).filter(l => !l.layout?.['icon-image'] || l.layout['text-field']).map(l => { if (l.layout?.['icon-image']) { delete l.layout['icon-image']; } return l; });
    return { version: 8, glyphs: new URL('fuentes-mapa/', location.href).href.replace(/\?.*$/, '') + '{fontstack}/{range}.pbf', sources: { base: { type: 'vector', url: 'pmtiles://acapulco', attribution: '© OpenStreetMap · Protomaps' } }, layers: L };
  };
  const iconos = () => { const k = Math.min(3, Math.ceil(devicePixelRatio || 1)); for (const c in E.COLOR) { if (mapa.hasImage(c)) continue; const n = 34 * k, l = document.createElement('canvas'); l.width = l.height = n; const g = l.getContext('2d'); g.scale(k, k); g.beginPath(); g.arc(17, 17, 15.2, 0, 7); g.fillStyle = E.COLOR[c]; g.fill(); g.lineWidth = 2.4; g.strokeStyle = '#fffbf3'; g.stroke(); g.translate(8, 8); g.scale(.75, .75); g.lineWidth = 2.2; g.lineCap = g.lineJoin = 'round'; g.stroke(new Path2D(E.P[c])); mapa.addImage(c, g.getImageData(0, 0, n, n), { pixelRatio: k }); } };
  M.filtrar = () => {
    const q = U.normal(M.q), L = AT.app.datos.lugares; let r;
    if (q) { const W = q.split(' '); r = L.filter(l => { const s = U.texto(l); return W.every(w => s.includes(w)); }); }
    else r = M.cat === 'todos' ? L.filter(l => l.top) : L.filter(l => l.cat === M.cat && (M.cat !== 'comer' || !M.sub || l.s === M.sub));
    if (M.acc) r = (q || M.cat !== 'todos' ? r : L).filter(l => l.acc);
    const o = AT.app.origen(); return r.map(l => ({ l, m: U.dist(o, l) })).sort((a, b) => a.m - b.m);
  };
  const geo = () => ({ type: 'FeatureCollection', features: M.filtrar().map(({ l }) => ({ type: 'Feature', geometry: { type: 'Point', coordinates: [l.lon, l.lat] }, properties: { id: l.id, cat: l.cat, n: U.nombre(l, AT.idioma), o: l.top ? 0 : l.osm ? 5 - (l.v || 2) : 1 } })) });
  const capa = () => {
    iconos(); if (mapa.getSource('lugares')) return; mapa.addSource('lugares', { type: 'geojson', data: geo() });
    const color = ['match', ['get', 'cat'], ...Object.entries(E.COLOR).flat(), '#5c4a72']; // con muchos lugares: un punto por cada uno y el icono en cuanto cabe
    mapa.addLayer({ id: 'puntos', type: 'circle', source: 'lugares', paint: { 'circle-color': color, 'circle-radius': ['interpolate', ['linear'], ['zoom'], 11, 2.4, 15, 5.5], 'circle-stroke-color': '#fffbf3', 'circle-stroke-width': 1 } });
    mapa.addLayer({ id: 'lugares', type: 'symbol', source: 'lugares', layout: { 'icon-image': ['get', 'cat'], 'icon-allow-overlap': true, 'icon-size': 1, 'symbol-sort-key': ['get', 'o'], 'text-field': ['get', 'n'], 'text-font': ['Noto Sans Medium'], 'text-size': 13, 'text-offset': [0, 1.5], 'text-anchor': 'top', 'text-optional': true, 'text-max-width': 9 }, paint: { 'text-color': oscuro() ? '#fbf0e0' : '#2e2340', 'text-halo-color': oscuro() ? '#1d1629' : '#fffbf3', 'text-halo-width': 1.8 } });
    denso(); listo = true; M.trazar(); document.documentElement.dataset.mapa = 'listo';
  };
  const denso = (n = M.filtrar().length) => { mapa.setLayoutProperty('lugares', 'icon-allow-overlap', n < 90); mapa.setLayoutProperty('puntos', 'visibility', n < 90 ? 'none' : 'visible'); };
  M.pintar = (ajustar) => { if (!listo) return; const g = geo(); mapa.getSource('lugares').setData(g); denso(g.features.length); if (ajustar && g.features.length) { const b = new maplibregl.LngLatBounds(); g.features.slice(0, 25).forEach(f => b.extend(f.geometry.coordinates)); mapa.fitBounds(b, { padding: { top: 150, bottom: 90, left: 50, right: 50 }, maxZoom: 15, duration: 500 }); } };
  M.trazar = () => { // ruta a pie sobre el mapa
    if (!listo) return; const d = { type: 'Feature', geometry: { type: 'LineString', coordinates: M.trazo || [] }, properties: {} }, s = mapa.getSource('trazo'); if (s) s.setData(d); else { mapa.addSource('trazo', { type: 'geojson', data: d }); mapa.addLayer({ id: 'trazo-b', type: 'line', source: 'trazo', layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': '#fffbf3', 'line-width': 9 } }, 'puntos'); mapa.addLayer({ id: 'trazo', type: 'line', source: 'trazo', layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': '#f46a4e', 'line-width': 5 } }, 'puntos'); }
    if (M.trazo) { const b = new maplibregl.LngLatBounds(); M.trazo.forEach(p => b.extend(p)); mapa.fitBounds(b, { padding: { top: 170, bottom: 190, left: 50, right: 50 }, maxZoom: 16.5, duration: 500 }); }
  };
  M.abrir = async (caja, foco) => {
    M.cerrar();
    try {
      await (proto ||= (async () => { const p = new pmtiles.Protocol(), r = await fetch('mapa/acapulco.pmtiles'); if (!r.ok) throw Error('mapa'); p.add(new pmtiles.PMTiles(new pmtiles.FileSource(new File([await r.blob()], 'acapulco')))); maplibregl.addProtocol('pmtiles', p.tile); })().catch(e => { proto = null; throw e; }));
      if (!caja.isConnected) return;
      const st = await estilo(); if (!caja.isConnected || mapa) return; const m = mapa = new maplibregl.Map({ container: caja, style: st, center: foco ? [foco.lon, foco.lat] : [-99.885, 16.845], zoom: foco ? 15.2 : 12.3, minZoom: 10, maxZoom: 18.4, maxBounds: [[-100.12, 16.58], [-99.52, 17.04]], attributionControl: false, dragRotate: false, pitchWithRotate: false, localIdeographFontFamily: '"PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif' });
      m.touchZoomRotate.disableRotation(); m.addControl(new maplibregl.AttributionControl({ compact: false }), 'bottom-left'); m.on('load', () => m === mapa && capa());
      m.on('click', ['lugares', 'puntos'], e => AT.app.ficha(e.features[0].properties.id)); m.on('mouseenter', 'lugares', () => m.getCanvas().style.cursor = 'pointer'); m.on('mouseleave', 'lugares', () => m.getCanvas().style.cursor = ''); M.ubicar();
    } catch (e) { console.warn('mapa', e); document.documentElement.dataset.mapa = 'no'; AT.app.modoLista(true); E.aviso(AT.t('mapa_no')); }
  };
  M.ubicar = (ir) => { const p = AT.app.pos; if (!mapa || !U.enAcapulco(p)) return; if (!yo || !yo.getElement().isConnected) { const d = document.createElement('div'); d.className = 'yo'; yo = new maplibregl.Marker({ element: d }).setLngLat([p.lon, p.lat]).addTo(mapa); } else yo.setLngLat([p.lon, p.lat]); if (ir) mapa.flyTo({ center: [p.lon, p.lat], zoom: 15 }); };
  M.cerrar = () => { if (mapa) { mapa.remove(); mapa = null; yo = null; listo = false; delete document.documentElement.dataset.mapa; } };
  M.instancia = () => mapa; AT.Mapa = M;
})();
