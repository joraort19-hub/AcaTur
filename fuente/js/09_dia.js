// Decisiones del día sin red: semáforo de playas, Marinabús, itinerarios, pasaporte y agenda.
(() => {
  const { U } = AT, H = {};
  /* Semáforo: verde, amarillo, rojo o gris (sin dato). Nunca verde si el mar no se ha podido revisar en 12 horas.
     El oleaje es de mar abierto; «entra» es cuánto llega a esa playa. */
  H.semaforo = (x, l, D, vivo = {}, ahora = Date.now(), banderas) => {
    const [, agua, entra] = x, R = [], hoy = U.fechaLocal(ahora), m = vivo.mar && ahora - vivo.mar.hora < 432e5 ? vivo.mar : null, c = vivo.clima && ahora - vivo.clima.hora < 432e5 ? vivo.clima : null, vig = hoy <= D.playas.vence; let n = 0; const s = (k, r, v) => { n = Math.max(n, k); R.push([r, v]); };
    const b = banderas?.[l.id]; if (b && ahora - b.hora < 432e5) { const k = { verde: 0, amarilla: 1, roja: 2, negra: 2 }[b.color]; s(k, 'bandera_' + b.color); }
    if (agua === 0 && vig) s(2, 'sem_agua_no'); else if (agua === 1 && vig) R.push(['sem_agua_si']); else s(1, 'sem_agua_sd');
    const o = m ? m.olas * entra : null; if (o !== null) { const v = { o: o.toFixed(1) }; if (o >= 1.2) s(2, 'sem_olas_f', v); else if (o >= .6) s(1, 'sem_olas_m', v); else R.push(['sem_olas_c', v]); }
    if (l.mar === 'fuerte') s(m && o < .6 ? 1 : 2, 'sem_corriente'); if (c?.cielo === 5) s(2, 'sem_rayos'); if (c?.mm >= 20) s(1, 'sem_lluvia'); if ((vivo.ciclones?.l || []).some(z => z.k < 600) && ahora - vivo.ciclones.hora < 108e5) s(2, 'sem_ciclon');
    return { color: n === 2 ? 'rojo' : !m ? 'gris' : n ? 'amarillo' : 'verde', razones: R, bandera: b?.color };
  };
  H.playas = (D, vivo, ahora, banderas) => D.playas.l.map(x => { const l = D.lugares.find(l => l.id === x[0]); return l && { l, ...H.semaforo(x, l, D, vivo, ahora, banderas) }; }).filter(Boolean);
  H.marinabus = (D, ahora = Date.now()) => ['zocalo', 'marques'].map(k => { const h = U.minutosLocal(ahora), L = D.mover.marinabus[k].map(U.aMin), s = L.find(x => x > h); return { de: k, sale: s ?? L[0], faltan: s === undefined ? null : s - h, L }; });
  H.sello = (s, p, metros) => !!p && metros <= 150 && U.dist(p, s) <= s.r + Math.min(60, metros);
  H.agenda = (D, ahora = Date.now()) => { const h = U.fechaLocal(ahora); return D.eventos.filter(e => (e[1] || e[0]) >= h).sort((a, b) => a[0] < b[0] ? -1 : 1); };
  // ---- Itinerarios de 1 a 3 días
  const Z = { // por zona: mañana, tarde, atardecer y noche. El orden es la preferencia
    puerto: { m: ['fuerte', 'museo-mascara', 'museo-naval', 'zocalo', 'corredor-puerto', 'catedral'], t: ['casa-vientos', 'caletilla', 'roqueta', 'mercado-central'], a: ['sinfonia', 'angosta'], n: ['quebrada'], g: { cultura: 5, familia: 3, playa: 2, aventura: 2 } },
    bahia: { m: ['botanico', 'palma-sola', 'papagayo'], t: ['condesa', 'mercado-papagayo', 'diana', 'morro'], a: ['capilla-paz', 'mirador-bahia'], n: ['baby-o', 'palladium'], g: { cultura: 2, familia: 3, playa: 3, aventura: 3 } },
    diamante: { m: ['puerto-marques', 'majahua'], t: ['xtasea', 'revolcadero', 'forum'], a: ['capilla-paz', 'revolcadero'], n: [], g: { cultura: 0, familia: 3, playa: 4, aventura: 4 } },
    poniente: { m: ['roqueta', 'yates-dinka'], t: ['coyuca', 'pie-cuesta'], a: ['pie-cuesta'], n: [], g: { cultura: 0, familia: 2, playa: 3, aventura: 5 } },
  };
  const CAT = { cultura: ['cultura'], playa: ['playa'], familia: ['naturaleza', 'playa', 'ver'], aventura: ['naturaleza', 'mirador', 'ver'] }, precio = l => { const n = String(l.p || '').match(/\d+/g); return n ? Math.max(...n.map(Number)) : 0; };
  /* op: {dias:1-3, gusto, gasto:'bajo'|'medio'|'alto', fecha:'AAAA-MM-DD', ninos:bool} → [{fecha, zona, pasos:[{parte, id, hora}], costo}] */
  H.itinerario = (D, op, vivo = {}) => {
    const L = new Map(D.lugares.map(l => [l.id, l])), usados = new Set(), dias = [], tope = { bajo: 160, medio: 400, alto: 1e9 }[op.gasto], orden = Object.keys(Z).sort((a, b) => Z[b].g[op.gusto] - Z[a].g[op.gusto]);
    const puntos = l => (CAT[op.gusto].includes(l.cat) ? 3 : 0) + (l.top ? 1.5 : 0);
    for (let i = 0; i < op.dias; i++) {
      const fecha = new Date(Date.parse(op.fecha + 'T12:00:00Z') + i * 864e5).toISOString().slice(0, 10), dia = U.diaLocal(U.instante(fecha, 720)), z = Z[orden[i]], pasos = []; let costo = 0, aqui = null;
      const sirve = l => l && !usados.has(l.id) && !(l.agua && l.cat === 'playa') && (!l.dias || l.dias.includes(dia)) && precio(l) <= tope && !((op.ninos || op.gusto === 'familia') && l.cat === 'noche');
      const pon = (parte, id, hora) => { const l = L.get(id); usados.add(id); pasos.push({ parte, id, hora }); costo += precio(l); aqui = l; };
      const elige = (ids, n) => ids.map((x, k) => [L.get(x), k]).filter(([l]) => sirve(l)).sort((a, b) => puntos(b[0]) - b[1] * .4 - puntos(a[0]) + a[1] * .4).slice(0, n).map(x => x[0]);
      const come = (parte, hora, f) => { const h = U.instante(fecha, U.aMin(hora) + 20), c = aqui && U.cerca(D.lugares, aqui, 60, l => l.cat === 'comer' && l.v >= 2 && !usados.has(l.id) && f(l) && U.abierto(l, h) !== false).map(x => ({ ...x, m: x.m - (x.l.v === 3 ? 2500 : 0) })).sort((a, b) => a.m - b.m)[0]; if (c && c.m < 4000) pon(parte, c.l.id, hora); };
      const M = elige(z.m, 2); M.forEach((l, k) => pon('manana', l.id, k ? '11:00' : '09:30')); come('comida', '13:15', l => dia === 4 ? l.s === 'pozole' && l.v === 3 : op.gusto !== 'cultura' ? l.s === 'mariscos' || l.v === 3 : l.s !== 'cafe');
      elige(z.t, 1).forEach(l => pon('tarde', l.id, '15:00')); const puesta = U.solDelDia(fecha).pone; elige(z.a, 1).forEach(l => pon('ocaso', l.id, U.hora(puesta - 40)));
      const nq = z.n.filter(x => sirve(L.get(x)) && U.abierto(L.get(x), U.instante(fecha, 1395)) !== false); if (nq.length) pon('noche', nq[0], nq[0] === 'quebrada' ? '20:15' : '23:00'); else come('cena', '20:00', l => dia === 4 ? l.s === 'pozole' : l.s !== 'cafe');
      dias.push({ fecha, zona: orden[i], pasos, costo });
    } return dias;
  };
  AT.Dia = H;
})();
