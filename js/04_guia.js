// Guía sin conexión: entiende la pregunta en cinco idiomas y contesta solo con la base local.
(() => {
  const { U, t } = AT, G = {};
  const V = { // vocabulario por intención: palabras normalizadas (sin acentos). El chino se busca como subcadena.
    emergencia: 'emergencia emergencias ayuda auxilio policia ambulancia robaron robo asalto accidente herido perdido emergency help police ambulance robbed stolen accident hurt lost urgence urgences secours aide vole blesse perdu emergenza aiuto polizia ambulanza rubato ferito perso 紧急 救命 警察 救护车 被抢 被偷 报警 受伤 迷路',
    clima: 'clima tiempo temperatura calor llueve lluvia llover uv weather temperature hot rain forecast meteo chaud pluie pleut piove pioggia caldo previsioni 天气 气温 下雨 温度 紫外线',
    mar: 'olas oleaje marea agua mar waves surf sea ocean vagues mer onde mare 海浪 浪高 水温 海况',
    calma: 'tranquila tranquilas tranquilo ninos nino nadar familia calma calm kids children swim swimming family calme enfants nager famille calma bambini nuotare famiglia tranquilla 孩子 小孩 游泳 平静 家庭',
    seguridad: 'seguro segura seguridad peligroso peligrosa peligro safe safety dangerous danger securite dangereux dangereuse sicuro sicura sicurezza pericoloso 安全 危险',
    atardecer: 'atardecer puesta ocaso sunset coucher tramonto 日落 夕阳',
    crucero: 'crucero cruceros barco buque cruise ship croisiere navire bateau crociera nave 邮轮 游轮 登船',
    frases: 'frase frases dice traducir traduce phrases phrase translate traduire traduction frasi tradurre 短句 翻译 怎么说',
    camaras: 'camara camaras webcam webcams camera cameras webcam telecamera 摄像头 直播',
    llegar: 'llegar llego ir voy ruta lejos distancia llevame directions route far get reach aller arriver itineraire loin distance arrivare andare percorso lontano 怎么去 怎么走 路线 多远 带我去',
    hola: 'hola buenas buenos hello hi hey bonjour salut ciao buongiorno 你好 您好', gracias: 'gracias thanks thank merci grazie 谢谢 感谢',
    top: 'ver visitar hacer recomienda recomiendas imperdible imperdibles turistico turisticos lugares see visit do recommend highlights attractions sights places voir visiter faire recommandez vedere visitare fare consigli 景点 推荐 玩 去哪',
  };
  const C = { // categorías
    playa: 'playa playas beach beaches plage plages spiaggia spiagge 海滩 沙滩', comer: 'comer comida restaurante restaurantes desayunar cenar mariscos tacos hambre cafe food eat restaurant restaurants dinner lunch breakfast hungry seafood coffee manger faim diner dejeuner ristorante ristoranti mangiare fame cena colazione 吃 餐厅 美食 饭 咖啡 海鲜',
    noche: 'noche bar bares antro antros discoteca nightlife club clubs nightclub soiree boite notte locali 酒吧 夜生活 夜店', dormir: 'hotel hoteles hospedaje dormir hotels sleep hebergement dormire alloggio 酒店 住宿 宾馆',
    bano: 'bano banos sanitario sanitarios wc regadera toilet toilets restroom bathroom toilettes bagno bagni gabinetto 厕所 洗手间 卫生间', estaciona: 'estacionamiento estacionar parking park parcheggio parcheggiare garer 停车场 停车',
    farmacia: 'farmacia farmacias medicina medicinas pharmacy drugstore medicine pharmacie medicaments farmacie medicine 药店 药', salud: 'hospital hospitales medico doctor clinica hospitals doctor clinic hopital medecin ospedale medico 医院 医生',
    banco: 'banco bancos cajero cajeros atm bank banks cash banque distributeur banca bancomat 银行 取款 取钱', compras: 'compras artesanias artesania recuerdos plaza mercado mercados shopping souvenirs crafts market mall marche artisanat souvenir mercato artigianato negozi 购物 纪念品 市场 商场',
    super: 'super supermercado supermercados supermarket groceries supermarche supermercato spesa 超市', transporte: 'taxi taxis autobus autobuses camion acabus transporte aeropuerto bus buses airport transport aeroport autobus aeroporto trasporto 出租车 公交 机场 交通 巴士',
    gasolina: 'gasolina gasolinera gasolineras gas petrol fuel essence benzina benzinaio 加油', cultura: 'museo museos historia cultura iglesia museum museums history culture church musee histoire eglise storia chiesa 博物馆 历史 文化 教堂', mirador: 'mirador miradores vista vistas viewpoint view views belvedere vue panorama belvedere 观景 风景', naturaleza: 'naturaleza parque jardin laguna nature park garden lagoon parc lagune natura parco giardino 自然 公园 花园 潟湖',
  };
  const S = { // tipos de comida
    mariscos: 'marisco mariscos pescado ceviche camarones ostiones seafood fish shrimp poisson crevettes pesce gamberi 海鲜 鱼 虾', tacos: 'taco tacos taqueria birria pastor 塔可 玉米饼', pozole: 'pozole pozoleria 玉米浓汤', cafe: 'cafe cafeteria helado helados nieve postre postres coffee dessert ice cream glace gelato caffe dolci 咖啡 甜点 冰淇淋', rapida: 'pizza pizzas hamburguesa hamburguesas burger burgers alitas pizzeria 披萨 汉堡', mundo: 'sushi italiana china japonesa pasta chinese japanese italian chinois cinese 寿司 中餐', antojitos: 'antojitos quesadillas tamales picadas 小吃',
  };
  C.comer += ' ' + Object.values(S).join(' ');
  const ALIAS = { marinabus: 'marinabus catamaran ferry traghetto 渡轮', 'corredor-puerto': 'malecon waterfront promenade lungomare 海滨步道', 'museo-mascara': 'mascara mascaras mask masks masque maschera 面具', 'museo-naval': 'naval navale 海军', quebrada: 'clavados clavadistas clavado divers diving plongeurs tuffatori tuffatore quebrada 跳水 悬崖', fuerte: 'fuerte fort forte san diego 要塞 城堡', zocalo: 'zocalo centro downtown 老城 市中心', roqueta: 'roqueta isla island ile isola 岛', aeropuerto: 'aeropuerto airport aeroport aeroporto 机场', terminal: 'terminal maritima muelle 码头', 'capilla-paz': 'capilla chapel cross chapelle cappella 十字架', botanico: 'botanico botanical botanique', catedral: 'catedral cathedral cathedrale cattedrale 大教堂', 'casa-vientos': 'diego rivera mural murale 里维拉 壁画', 'pie-cuesta': 'pie cuesta', caleta: 'caleta', condesa: 'condesa', 'puerto-marques': 'marques marquez', papagayo: 'papagayo', diana: 'diana', 'palma-sola': 'petrograbados petroglyphs petroglyphes petroglifi 岩刻' };
  const SABIDAS = new Set(Object.values(V).concat(Object.values(C)).join(' ').split(' ')); // no se confunden con nombres parecidos
  const VACIAS = new Set('de la el los las del en a al y o un una que the of in to is are le les du des et un une di il lo gli i e da per mi me my mon'.split(' '));
  const IDIOMA = {
    es: 'que donde como cual cuanto esta hay quiero cerca para hola gracias una los las el es son pesos playa hora dolares veo necesito',
    en: 'what where how which when is are the there want near for hello thanks my can time in of to see need best',
    fr: 'quel quelle ou comment combien est il y a je veux pres pour bonjour merci les le des une du sont heure voir puis cherche proximite',
    it: 'che dove come quale quanto e c vorrei vicino per ciao grazie il gli una sono ora di vedo posso cerco della',
  };
  const COMUNES = new Set(Object.values(IDIOMA).join(' ').split(' '));
  const palabras = s => s.split(' ').filter(Boolean), chino = s => /\p{Script=Han}/u.test(s);
  const lev1 = (a, b) => { // distancia de edición de 1 como máximo
    if (a === b) return true; if (a.length < 5 || Math.abs(a.length - b.length) > 1) return false;
    let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++;
    return a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i);
  };
  const puntos = (s, W, voc) => voc.split(' ').reduce((n, v) => n + (chino(v) ? s.includes(v) : W.some(w => w === v || (v.length > 6 && lev1(w, v)))), 0);
  G.idioma = (texto, defecto = 'es') => {
    if (chino(texto)) return 'zh';
    const W = palabras(U.normal(texto)), p = {}; for (const i in IDIOMA) { const L = IDIOMA[i].split(' '); p[i] = W.filter(w => L.includes(w)).length; }
    const o = Object.entries(p).sort((a, b) => b[1] - a[1]); return o[0][1] >= 2 && o[0][1] > o[1][1] && o[0][1] > p[defecto] ? o[0][0] : defecto;
  };
  G.lugar = (texto, L) => { // lugar mencionado, o null
    const s = U.normal(texto), W = palabras(s).filter(w => !VACIAS.has(w)); let mejor = null, max = 0;
    const propias = W.filter(w => !COMUNES.has(w) && !SABIDAS.has(w) && !GENERICA.has(w)); // palabras que de verdad pueden ser un nombre
    for (const l of L) {
      let p = 0; if (l.osm && !propias.length) continue; const N = U.nombres(l); // «Hola» o «taxi» no son un negocio
      for (const n of N) {
        const m = n; if (chino(m)) { const c = m.replace(/ .*/, ''); if (c.length > 1 && s.includes(c)) p = Math.max(p, 9); continue; }
        if (m.length > 4 && (' ' + s + ' ').includes(' ' + m + ' ')) { p = Math.max(p, 8 + m.length / 50); continue; }
        if (W.length > 1 && W.filter(w => !GENERICA.has(w)).length && m.includes(W.join(' '))) { p = Math.max(p, 6); continue; }
        const T = palabras(m).filter(w => w.length > 3 && !VACIAS.has(w)), g = T.filter(x => !GENERICA.has(x));
        const k = g.filter(x => (l.osm ? propias : W).some(w => w === x || (!SABIDAS.has(w) && lev1(w, x)))).length; if (l.osm && k * 2 < propias.length) continue; if (g.length && k) p = Math.max(p, 4 * k / g.length + k * .5 - (l.osm ? 1.6 : 0));
      }
      if (ALIAS[l.id] && puntos(s, W, ALIAS[l.id])) p = Math.max(p, 5);
      if (p > max) { max = p; mejor = l; }
    }
    return max >= 2.6 ? mejor : null;
  };
  const GENERICA = new Set('playa beach plage spiaggia hotel mercado market marche mercato parque park parc parco isla island hospital farmacia farmacias restaurante banco terminal plaza acapulco laguna jardin museo catedral taqueria tacos centro bahia mirador acabus gasolinera supermercado casa santa viewpoint belvedere centrale central cruise'.split(' '));
  const MON = { USD: 'dolar dolares dollar dollars usd dollari dollaro 美元 美金', EUR: 'euro euros eur 欧元', CAD: 'canadiense canadienses canadian cad canadiens canadesi 加元', CNY: 'yuan yuanes cny rmb renminbi 人民币 元', MXN: 'peso pesos mxn 比索' };
  G.cambio = (texto, tasas) => {
    const s = U.normal(texto), n = s.match(/(\d[\d ]*(?:\.\d+)?)/); if (!n || !tasas) return null;
    const W = palabras(s.replace(/[$€]/g, ' ')), hay = Object.keys(MON).filter(m => MON[m].split(' ').some(v => chino(v) ? s.includes(v) : W.includes(v)));
    if (s.includes('€') && !hay.includes('EUR')) hay.push('EUR'); if (hay.includes('CAD')) { const i = hay.indexOf('USD'); if (i >= 0) hay.splice(i, 1); } if (s.includes('加元') || s.includes('美元') || s.includes('欧元')) { const i = hay.indexOf('CNY'); if (i >= 0 && !/人民币|yuan|rmb/.test(s)) hay.splice(i, 1); }
    if (!hay.length) return null; const pos = m => Math.min(...MON[m].split(' ').map(v => { const i = s.indexOf(v); return i < 0 ? 1e9 : i; }));
    const [de, a = de === 'MXN' ? 'USD' : 'MXN'] = hay.sort((x, y) => pos(x) - pos(y)); const v = +n[1].replace(/ /g, '');
    return { v, de, a, r: v / tasas[de] * tasas[a] };
  };
  /* ctx: {idioma, datos, pos, vivo:{clima,mar,cambio}, ahora} → {texto, tarjetas:[id], acciones:[{ir|sos|url}], idioma, intencion} */
  G.responder = (texto, ctx) => {
    const id = G.idioma(texto, ctx.idioma), D = ctx.datos, L = D.lugares, s = U.normal(texto), W = palabras(s), T = (k, v) => t(k, v, id);
    const cerca = U.enAcapulco(ctx.pos), o = cerca ? ctx.pos : U.ZOCALO, R = (intencion, texto, tarjetas = [], acciones = []) => ({ texto, tarjetas, acciones, idioma: id, intencion });
    const av = (D.avisos || []).filter(a => a.hasta >= U.fechaLocal(ctx.ahora)), aviso = av.length ? ' ' + av.map(a => a.n[id]).join(' ') : '';
    const p = {}; for (const k in V) p[k] = puntos(s, W, V[k]); const c = {}; for (const k in C) c[k] = puntos(s, W, C[k]);
    const cats = Object.entries(c).filter(x => x[1]).sort((a, b) => b[1] - a[1]).map(x => x[0]);
    const masCerca = (f, n = 4) => U.cerca(L, o, n, f).map(x => x.l.id);
    if (p.emergencia && !/frase|phrase|frasi/.test(s)) { const x = D.telefonos.find(x => x.id === 'capta'); return R('emergencia', T('r_emergencia', { t: x.tel.replace(/(\d{3})(\d{3})(\d+)/, '$1 $2 $3') }), masCerca(l => l.hosp || (l.cat === 'salud' && !l.v), 2), [{ sos: 1 }]); }
    const m = G.cambio(texto, ctx.vivo?.cambio?.v); if (m) { const f = n => n.toLocaleString(AT.LOCAL[id], { maximumFractionDigits: 2 }); return R('cambio', T('r_cambio', { a: f(m.v), m: m.de, b: f(m.r), n: m.a }) + ' ' + T('cambio_nota', { d: ctx.vivo.cambio.dia }), [], [{ ir: 'util/cambio' }]); }
    if (/\d/.test(s) && Object.keys(MON).some(k => puntos(s, W, MON[k]))) return R('cambio', T('cambio_no'));
    if (D.playas && /semaforo|bandera|flag|drapeau|bandiera|信号灯|旗/.test(s)) { const O = { verde: 0, amarillo: 1, gris: 2, rojo: 3 }, P = AT.Dia.playas(D, ctx.vivo, ctx.ahora, ctx.vivo?.banderas).sort((a, b) => O[a.color] - O[b.color]); return R('semaforo', T('r_semaforo') + ' ' + P.map(x => U.nombre(x.l, id) + ': ' + T('sem_' + x.color).toLocaleLowerCase(AT.LOCAL[id])).join('; ') + '.', P.slice(0, 3).map(x => x.l.id), [{ ir: 'util/playas' }]); }
    if (p.calma && (c.playa || p.mar || p.calma > 1 || !cats.length)) return R('calma', T('r_calma') + aviso, masCerca(l => l.mar === 'calmo' && !l.agua), [{ consejo: 'mar' }]);
    if (p.atardecer) return R('atardecer', T('r_atardecer', { h: U.hora(U.solDelDia(U.fechaLocal(ctx.ahora)).pone) }), ['sinfonia', 'angosta', 'pie-cuesta', 'capilla-paz']);
    const l = G.lugar(texto, L);
    if (l && !(l.id === 'terminal' && p.crucero && !p.llegar) && !(l.osm && cats.length && !p.llegar && puntos(s, W, C[cats[0]]) >= W.filter(w => !VACIAS.has(w)).length)) {
      const n = U.nombre(l, id), d = U.dist(o, l), v = d < 2500 ? T('a_pie', { n: U.aPie(d) }) : T('en_taxi', { n: U.enTaxi(d) });
      const donde = T('r_llegar', { l: n, m: U.metros(d, id), o: T(cerca ? 'r_ti' : 'r_zoc'), t: v }).replace('de du', 'du').replace('da dallo', 'dallo').replace('de el ', 'del ');
      const h = l.h ? ' ' + l.h[id] : '';
      return R('lugar', p.llegar ? donde + h : [T('r_lugar', { l: n }), l.agua ? l.agua[id] : '', l.d ? l.d[id] : T(l.v ? 'v' + l.v : 'de_osm'), l.a || ''].filter(Boolean).join(' ') + h + ' ' + donde, [l.id], [{ ruta: l.id }]);
    }
    if (p.seguridad) return R('seguridad', D.consejos.seguridad[id], [], [{ sos: 1 }]);
    if (p.camaras) return R('camaras', T('r_camaras'), [], D.camaras.map(x => ({ url: x.url, n: x.n })));
    if (p.frases) return R('frases', T('r_frases'), [], [{ ir: 'util/frases' }]);
    if (p.crucero) return R('crucero', T('r_crucero'), ['terminal'], [{ ir: 'crucero' }]);
    if (c.transporte) return R('transporte', T('r_transporte'), masCerca(l => l.cat === 'transporte'));
    if (cats[0] === 'bano') return R('cat:bano', T('r_bano'), masCerca(l => l.cat === 'bano', 4));
    if (cats.length) { const k = cats[0]; const tipo = k === 'comer' && Object.keys(S).find(x => puntos(s, W, S[x]));
      return R('cat:' + k, T('r_cat', { c: T(tipo ? 's_' + tipo : 'c_' + k).toLocaleLowerCase(AT.LOCAL[id]) }) + (k === 'playa' ? aviso : ''), masCerca(l => l.cat === k && !l.agua && (k !== 'playa' || !l.osm) && (l.v !== 1 || k === 'estaciona') && (!tipo || l.s === tipo) && U.abierto(l, ctx.ahora) !== false, 5)); }
    if (p.clima || p.mar) {
      const a = ctx.vivo?.clima, b = ctx.vivo?.mar, S = []; if (a) S.push(T('r_clima', { t: Math.round(a.temp), c: T('cielo_' + a.cielo).toLocaleLowerCase(AT.LOCAL[id]), u: Math.round(a.uv) }));
      if (b && b.olas != null) S.push(T('r_mar', { o: b.olas.toFixed(1), a: Math.round(b.agua) })); if (a) S.push(T(ctx.ahora - a.hora > 36e5 ? 'dato_viejo' : 'dato_de', { h: AT.cuando ? AT.cuando(a.hora, id) : U.hora(U.minutosLocal(a.hora)) }));
      return R('clima', S.length ? S.join(' ') : T('sin_dato'), [], p.mar ? [{ consejo: 'mar' }] : []);
    }
    if (p.gracias) return R('gracias', T('r_gracias'));
    if (p.top) return R('top', T('r_top'), ['quebrada', 'fuerte', 'zocalo', 'sinfonia', 'roqueta']);
    if (p.hola) return R('hola', T('r_hola'));
    return R('nose', T('r_nose'), [], ['ej1', 'ej2', 'ej3', 'ej5'].map(k => ({ pregunta: T(k) })));
  };
  // Con señal y servidor: modelo de lenguaje. Si falla o tarda, contesta el guía local.
  G.nube = async (texto, historial, ctx, traer = fetch) => {
    const c = new AbortController(), x = setTimeout(() => c.abort(), 20000);
    try {
      const zona = U.enAcapulco(ctx.pos) ? U.cerca(ctx.datos.lugares, ctx.pos, 1, l => !l.osm)[0].l.id : null; // solo la zona, nunca las coordenadas
      const r = await traer(AT.CONFIG.asistente, { method: 'POST', signal: c.signal, headers: { 'content-type': 'application/json' }, body: JSON.stringify({ idioma: ctx.idioma, zona, mensajes: [...historial.slice(-6), { de: 'persona', texto }] }) });
      if (!r.ok) throw Error(r.status); const j = await r.json(); if (typeof j.texto !== 'string' || !j.texto) throw Error('vacio');
      const ids = new Set(ctx.datos.lugares.map(l => l.id)); return { texto: j.texto, tarjetas: (Array.isArray(j.lugares) ? j.lugares : []).filter(i => ids.has(i)).slice(0, 5), acciones: j.emergencia === true ? [{ sos: 1 }] : [], idioma: G.idioma(texto, ctx.idioma), nube: true };
    } finally { clearTimeout(x); }
  };
  AT.Guia = G;
})();
