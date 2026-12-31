// Recorrido desde la Terminal Marítima que siempre termina una hora antes del límite.
(() => {
  const { U } = AT, MARGEN = 60;
  /* op: {lugares, desde:min, limite:min, taxi:bool, gusto:'todo'|'playa'|'cultura', dia:0-6} */
  AT.planear = op => {
    const T = op.lugares.find(l => l.id === 'terminal'), libre = op.limite - op.desde;
    if (libre <= 0) return { estado: 'paso', pasos: [] };
    if (libre <= 45) return { estado: 'vuelve', pasos: [] };
    if (libre < MARGEN + 50) return { estado: 'poco', pasos: [] };
    const fin = op.limite - MARGEN;
    const viaje = (a, b) => { const m = U.dist(a, b); return op.taxi && m > 1100 ? { min: U.enTaxi(m), taxi: true } : { min: U.aPie(m), taxi: false }; };
    const PESO = { quebrada: 9, fuerte: 9, zocalo: 7, sinfonia: 6, 'casa-vientos': 4, catedral: 4, caleta: 7, condesa: 6, 'capilla-paz': 7, botanico: 5, 'puerto-marques': 6, roqueta: 7, caletilla: 6, 'corredor-puerto': 6, 'museo-mascara': 5, 'museo-naval': 4, 'yates-dinka': 5, papagayo: 4, 'mercado-papagayo': 4 };
    const G = { playa: l => l.cat === 'playa' ? 8 : 0, cultura: l => l.cat === 'cultura' ? 6 : l.cat === 'playa' ? -6 : 0, todo: () => 0 }[op.gusto || 'todo'];
    let C = op.lugares.filter(l => !l.osm && l.dur && !(l.agua && l.cat === 'playa') && (op.taxi ? U.dist(T, l) < 12000 : l.paseo) && (!l.dias || l.dias.includes(op.dia)));
    let aqui = T, h = op.desde, playas = 0; const pasos = [];
    while (pasos.length < 7) {
      let mejor = null;
      for (const l of C) {
        if (l.cat === 'playa' && playas) continue;
        const v = viaje(aqui, l), dur = Math.min(l.dur, 120); let llega = h + v.min;
        if (l.id === 'fuerte' && (llega < 540 || llega + dur > 900)) continue; // 9:00 a 15:00, el cierre más prudente
        if (l.id === 'quebrada') { // la función de las 13:00; se llega 15 min antes
          if (llega > 780 || 765 - llega > 45) continue; llega = Math.max(llega, 765);
        }
        if (l.hr && l.hr[1] && (llega < U.aMin(l.hr[1]) || llega + dur > U.aMin(l.hr[2]))) continue;
        if (llega + dur + viaje(l, T).min > fin) continue;
        const valor = ((PESO[l.id] || 3) + G(l)) / (v.min + dur * .35 + 12) * (l.id === 'quebrada' ? 4 : 1);
        if (!mejor || valor > mejor.valor) mejor = { l, v, dur, llega, valor };
      }
      if (!mejor) break;
      pasos.push({ id: mejor.l.id, llega: mejor.llega, sale: mejor.llega + mejor.dur, viaje: mejor.v.min, taxi: mejor.v.taxi });
      aqui = mejor.l; h = mejor.llega + mejor.dur; playas += mejor.l.cat === 'playa'; C = C.filter(l => l !== mejor.l);
    }
    if (!pasos.length) return { estado: 'poco', pasos };
    const v = viaje(aqui, T); return { estado: 'listo', pasos, regreso: { sale: h, llega: h + v.min, viaje: v.min, taxi: v.taxi } };
  };
  AT.ics = (fecha, limite, titulo, lugar) => {
    const z = m => new Date(U.instante(fecha, m)).toISOString().replace(/[-:]|\.\d+/g, ''), e = s => s.replace(/([,;\\])/g, '\\$1');
    return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//AcaTur//ES', 'BEGIN:VEVENT', `UID:${fecha}-${limite}@acatur`, `DTSTAMP:${z(0)}`, `DTSTART:${z(limite - 60)}`, `DTEND:${z(limite)}`, `SUMMARY:${e(titulo)}`, `LOCATION:${e(lugar)}`,
      ...[0, 30].flatMap(m => ['BEGIN:VALARM', 'ACTION:DISPLAY', `DESCRIPTION:${e(titulo)}`, `TRIGGER:-PT${m}M`, 'END:VALARM']), 'END:VEVENT', 'END:VCALENDAR', ''].join('\r\n');
  };
})();
