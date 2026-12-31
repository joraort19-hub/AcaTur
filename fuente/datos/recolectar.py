"""Descarga y cruza las bases públicas de Acapulco → servicios.json
Fuentes: DENUE del INEGI (directorio oficial), Overture Maps (Facebook/Meta, Microsoft, Foursquare, sitios de cadenas) y OpenStreetMap.
Uso: pip install duckdb && python3 recolectar.py CARPETA_DE_TRABAJO [AAAA-MM-DD.0 de Overture]
Un lugar entra si: (2) dos fuentes independientes coinciden en nombre, giro y sitio; o (1) el INEGI lo mantiene activo en su
directorio, actualizado con los Censos Económicos 2024, posteriores al huracán Otis. Nunca entra lo que solo está en una base sin fecha."""
import csv, collections, difflib, io, json, math, pathlib, re, subprocess, sys, unicodedata, urllib.request, zipfile
A = pathlib.Path(__file__).parent; T = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.trabajo'); T.mkdir(parents=True, exist_ok=True); OV = sys.argv[2] if len(sys.argv) > 2 else '2026-12-16.0'
B = (16.68, -100.05, 16.96, -99.60); csv.field_size_limit(10**9)
def baja(url, f, datos=None):
    f = T / f
    if not f.exists(): f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, data=datos, headers={'User-Agent': 'AcaTur/1.1'}), timeout=300).read())
    return f
z = zipfile.ZipFile(baja('https://www.inegi.org.mx/contenidos/masiva/denue/denue_12_csv.zip', 'denue.zip')); n = next(x for x in z.namelist() if x.startswith('conjunto'))
DEN = [r for r in csv.DictReader(io.TextIOWrapper(z.open(n), 'latin1')) if r['CVE_MUN'] == '001' and B[0] < float(r['LATITUD']) < B[2] and B[1] < float(r['LONGITUD']) < B[3] and r['TIPOUNIECO'].strip() == 'Fijo']
if not (T / 'ov.json').exists():
    import duckdb; c = duckdb.connect(); c.execute("install httpfs;load httpfs;set s3_region='us-west-2'")
    c.execute(f"""copy (select id,names.primary n,basic_category cat,confidence conf,operating_status st,websites,socials,phones,to_json(addresses) dir,to_json(sources) src,bbox.xmin lon,bbox.ymin lat from read_parquet('s3://overturemaps-us-west-2/release/{OV}/theme=places/type=place/*')
      where bbox.xmin between {B[1]} and {B[3]} and bbox.ymin between {B[0]} and {B[2]}) to '{T}/ov.json' (format json)""")
OVE = [json.loads(l) for l in (T / 'ov.json').open(encoding='utf8')]
q = f'[out:json][timeout:180];(' + ''.join(f'nwr["{k}"]{B};' for k in ('amenity', 'tourism', 'shop', 'natural')) + 'nwr["highway"="bus_stop"]' + f'{B};);out center tags meta;'
OSM = json.loads(baja('https://maps.mail.ru/osm/tools/overpass/api/interpreter', 'osm.json', urllib.parse.urlencode({'data': q}).encode()).read_text('utf8'))['elements']

# ---- giros
def fam_den(c):
    for p, f in (('722516', ('comer', 'rapida')), ('722511', ('comer', 'mexicana')), ('722512', ('comer', 'mariscos')), ('722513', ('comer', 'antojitos')), ('722514', ('comer', 'tacos')), ('722515', ('comer', 'cafe')), ('722517', ('comer', 'rapida')), ('722518', ('comer', 'mexicana')),
                 ('7224', ('noche', '')), ('721113', None), ('7211', ('dormir', '')), ('721311', ('dormir', '')), ('721312', ('dormir', '')), ('464111', ('farmacia', '')), ('464112', ('farmacia', '')), ('522110', ('banco', '')), ('462111', ('super', '')), ('462112', ('super', '')), ('6221', ('salud', '')), ('468411', ('gasolina', '')), ('465915', ('compras', '')), ('5231', ('banco', '')), ('532110', ('transporte', '')), ('485210', ('transporte', '')), ('485320', ('transporte', '')), ('487110', ('transporte', '')), ('487210', ('ver', '')), ('711311', ('ver', '')), ('71311', ('ver', '')), ('71391', ('ver', '')), ('71393', ('ver', '')), ('713998', ('ver', '')), ('711312', ('cultura', '')), ('711112', ('cultura', ''))):
        if c.startswith(p): return f
OVF = dict(comer='restaurant casual_eatery cafe coffee_shop fast_food_restaurant food_truck_stand food_and_beverage_store bakery dessert_shop pizzaria bar_and_grill juice_bar breakfast_restaurant bar', noche='bar dance_club music_venue pub nightlife restaurant', dormir='hotel lodging resort private_lodging hostel motel bed_and_breakfast inn',
           farmacia='pharmacy_and_drug_store health_care', banco='bank_or_credit_union financial_service atm', super='grocery_store supermarket convenience_store department_store food_and_beverage_store shopping superstore', salud='hospital health_care outpatient_care_facility specialized_health_care', gasolina='gas_station automotive_service', compras='shopping arts_crafts_and_hobby_store flowers_and_gifts_store specialty_store', ver='sports_and_recreation_venue arts_and_entertainment tour_operator travel_service', cultura='arts_and_entertainment museum', transporte='car_rental_service travel_service transportation_location')
OVF = {k: set(v.split()) for k, v in OVF.items()}
OSF = {'restaurant': 'comer', 'cafe': 'comer', 'fast_food': 'comer', 'bar': 'noche', 'pub': 'noche', 'nightclub': 'noche', 'hotel': 'dormir', 'guest_house': 'dormir', 'pharmacy': 'farmacia', 'bank': 'banco', 'supermarket': 'super', 'convenience': 'super', 'hospital': 'salud', 'fuel': 'gasolina'}
VAC = set('de el los las del y en al the restaurante restaurant restaurantes bar hotel acapulco mariscos marisqueria taqueria tacos cafe cafeteria comedor cocina economica antojitos farmacia farmacias pizzeria pizza pizzas fonda s sa cv diamante costera centro sucursal suc gro guerrero grill snack loncheria torteria cenaduria pozoleria sushi suites by banco gasolinera supermercado familiar mexicana mexicanos comida comidas rapida la a'.split())
norma = lambda s: re.sub(r'[^a-z0-9 ]+', ' ', unicodedata.normalize('NFD', (s or '').lower().replace("'", '').replace('’', '').replace('´', '')).encode('ascii', 'ignore').decode()).split()
def tok(s): t = norma(s); r = [x for x in t if x not in VAC and len(x) > 1]; return r or t
def igual(a, b):
    X, Y = tok(a), tok(b); x, y = ''.join(X), ''.join(Y)
    if len(x) < 3 or len(y) < 3: return x == y and x != ''
    com = sum(map(len, set(X) & set(Y))); return x == y or (min(len(x), len(y)) >= 5 and difflib.SequenceMatcher(None, x, y).ratio() >= .86) or (com >= 5 and com / min(len(x), len(y)) >= .95 and com / max(len(x), len(y)) >= .5)
metros = lambda a, b: math.hypot((b[1] - a[1]) * 106520, (b[0] - a[0]) * 110600)
class Red:
    def __init__(s, L): s.g = collections.defaultdict(list); [s.g[int(x['p'][0] * 400), int(x['p'][1] * 400)].append(x) for x in L]
    def cerca(s, p, r): i, j = int(p[0] * 400), int(p[1] * 400); return [(metros(p, x['p']), x) for a in (-1, 0, 1) for b in (-1, 0, 1) for x in s.g.get((i + a, j + b), ()) if metros(p, x['p']) <= r]
COSTA = [[(16.922, -100.022), (16.9038, -99.9778), (16.897, -99.962)], [(16.831, -99.905), (16.842, -99.9145), (16.846, -99.915), (16.8487, -99.9085), (16.8505, -99.9025), (16.855, -99.8985), (16.8573, -99.89), (16.8605, -99.881), (16.8592, -99.873), (16.8567, -99.866), (16.853, -99.8565), (16.845, -99.85), (16.838, -99.847), (16.826, -99.853), (16.816, -99.848), (16.802, -99.836), (16.795, -99.825), (16.788, -99.815), (16.778, -99.799), (16.77, -99.778), (16.745, -99.757), (16.72, -99.7), (16.69, -99.625)]]
EJE = [(a[0] + (b[0] - a[0]) * k / 20, a[1] + (b[1] - a[1]) * k / 20) for L in COSTA for a, b in zip(L, L[1:]) for k in range(21)]
corredor = lambda p: min(metros(p, e) for e in EJE) < 950
MALO = re.compile(r'SIN NOMBRE|SIN DENOMINACION|NUTRICI|HERBALIFE|ESTACIONAMIENTO|\bBODEGA (DE|RESTAUR)|OFICINA|COOPERATIVA|CASETA|ESCOLAR|COMEDOR (DE|INDUSTRIAL|COMUNIT)|MENS CLUB|TABLE|CHICAS|LADIES|GENTLEM|TABARES|SAMANTHA|VENTA DE|PREPARACION|ELABORACION|SERVICIO DE|PUESTO|LOCAL \d|^LOCAL|AUTO ?HOTEL|MOTEL|CORPORATIVO|ALMACEN|DEPOSITO|CERVECER.A MODELO|SALON DE|ANTOJITOS$|^TACOS$|^TAQUERIA$|^COMIDA|^COCINA ECONOMICA$|^FONDA$|^CENADURIA$|^LONCHERIA$|^CAFETERIA$|^MARISCOS$|^RESTAURANTE?$|^BAR$|^HOTEL$|^FARMACIA$|LA ISLA|OPERADORA|PROCESADORA|COMERCIALIZADORA|FRUTAS|VERDURAS|^CARNITAS Y|COMIDA CASERA|COMPARTAMOS|TORTILL|MOLINO|PURIFICADORA|ABARROTES|MISCELANEA|SIN MONBRE|CORTE LASER|PLANTA DE|^ARTESANIAS$|^ARTESANIAS Y (ROPA|ARTICULOS)$|^TIENDA DE ARTESANIAS$|POLIGONO|ANGELS HOUSE|AGUAS INTERIORES|TUR[IÍ]?STICO POR AGUA|TALLER|^BALN?[EI]|ALBERCA|SAPITO|^COCTELES|^CANTINA$|^TORTAS$|^POZOLERIA$|^PIZZERIA$|^HAMBURGUESAS$|^HUESPEDES|^CASA DE HUESPEDES$|^DEPARTAMENTOS|^CENTRO COMUNITARIO|^HELADOS$|^PALETERIA$|^REFRESQUERIA$|^JUGUERIA$|^JUGOS|BOTANERO$|CHANEKES|CATALINA.PROJECT|MUSICAL|^SITIO|GORDILLO|FUNDADORES|^POLLOS? |^QUESADILLAS$|^PICADAS|^ELOTES|^DESAYUNOS|^CAFE$|^NEVERIA$|^FARMACIAS?$|^ENRR?AMADA$|BA.O P.BLICO|SOCIACION CIVIL|PRESTADORES|ESTACI|^BODEGA|ORGANIZACION TUR|^ALAMO$|ARRENDADORA|LEASING|NUEVO MILENIO|^RUTA |^TERMINAL ACAPULCO|AUTOTRASPORTE|JUMPING|ARCO.RIS|^CL.NICA$')
CERRADO = re.compile(r'\bCICI\b|EL ROLLO|MAGICO MUNDO', re.I)
fbk = lambda o: next((s for s in o.get('socials') or [] if re.match(r'https?://(www\.)?(facebook|instagram)\.com/[\w./-]+$', s)), '')
web = lambda o: next((w for w in o.get('websites') or [] if re.match(r'https?://[\w.-]+\.\w+', w) and len(w) < 90 and not re.search(r'facebook|instagram|wa\.me|wixsite|negocio\.site|business\.site|linktr|tripadvisor|booking', w)), '')
def tel(*L):
    for t in L:
        t = re.sub(r'\D', '', t or ''); t = t[-10:] if len(t) in (10, 12, 13) and (len(t) == 10 or t.startswith('52')) else ''
        if t and t[0] in '23456789' and len(set(t)) > 3: return t
    return ''
MIN = {'de', 'del', 'la', 'las', 'los', 'el', 'y', 'en', 'al', 'a', 'con', 'the', 'of', 'e'}; SIG = {'bbva', 'hsbc', 'imss', 'issste', 'oxxo', 'kfc', 'ii', 'iii', 'iv', 'gym', 'bbq', 'vip', 'dj', 'tv'}
TIL = {'mexico': 'México', 'artesanias': 'Artesanías', 'artesania': 'Artesanía', 'unidad': 'Unidad', 'medica': 'Médica', 'cancerologia': 'Cancerología', 'mezcaleria': 'Mezcalería', 'cerveceria': 'Cervecería', 'atencion': 'Atención', 'cafe': 'Café', 'jardin': 'Jardín', 'maria': 'María', 'jose': 'José', 'pozoleria': 'Pozolería', 'taqueria': 'Taquería', 'cafeteria': 'Cafetería', 'pizzeria': 'Pizzería', 'marisqueria': 'Marisquería', 'loncheria': 'Lonchería', 'cenaduria': 'Cenaduría', 'neveria': 'Nevería', 'torteria': 'Tortería', 'rosticeria': 'Rosticería', 'peleteria': 'Paletería', 'paleteria': 'Paletería', 'panaderia': 'Panadería', 'bahia': 'Bahía', 'economica': 'Económica', 'rincon': 'Rincón', 'sazon': 'Sazón', 'corazon': 'Corazón', 'doña': 'Doña', 'jesus': 'Jesús', 'ramon': 'Ramón', 'garcia': 'García', 'lopez': 'López', 'perez': 'Pérez', 'martinez': 'Martínez', 'costeno': 'Costeño', 'publica': 'Pública', 'medico': 'Médico', 'clinica': 'Clínica', 'banamex': 'Banamex', 'antojitos': 'Antojitos', 'birrieria': 'Birriería', 'panteon': 'Panteón', 'tradicion': 'Tradición', 'aguila': 'Águila', 'angel': 'Ángel', 'angeles': 'Ángeles', 'principe': 'Príncipe', 'lucia': 'Lucía', 'sofia': 'Sofía'}
def titulo(s):
    s = re.sub(r'\s+', ' ', re.sub(r'\bS\.?A\.? DE C\.?V\.?.*$|\bSUC(URSAL)?\b\.?', ' ', s)).strip(' .,-"'); W = s.lower().split(' ')
    return ' '.join(w.upper() if w in SIG else TIL.get(w) or (w if w in MIN and i else w[:1].upper() + w[1:]) for i, w in enumerate(W))
def nombre(d, o, s):
    for c in ((s or {}).get('n'), (o or {}).get('n')):
        if c and 3 <= len(c) <= 42 and not re.search(r'\d{6}|[|/]|[\U0001F000-\U0001FFFF☀-➿]|acapulco.*gro|s\.?a\.? de', c, re.I): c = re.sub(r'\s+', ' ', c).strip(' .,-"'); return titulo(c) if c.isupper() or c.islower() else c
    return titulo(d)
NOMBRES = {'Hertz Aca50': 'Hertz (renta de autos)', 'Alamo Rent a Car': 'Alamo Rent a Car', 'Europcar Apto Gro Acapulco de Juarez': 'Europcar, aeropuerto', 'Adapza Renta Car': 'Adapza Rent a Car', 'Etn Turistar Lujo': 'ETN Turistar Lujo', 'Sup Aca': 'SUP Aca (tabla de remo)', 'Centro Cultural Progreso Secretaria de Desarrolo Social': 'Centro Cultural Progreso', 'Tres Vidas Acapulco Club de Golf': 'Tres Vidas Acapulco, club de golf', 'Parque Merle Oberon de Costa Azul': 'Parque Merle Oberon', 'Divisas San Jorge Casa de Cambio Suc 30 Aeropuerto Acapulco': 'Casa de cambio San Jorge, aeropuerto'}
def direccion(r):
    v, t = r['NOM_VIAL'].strip(), r['TIPO_VIAL'].strip()
    col = r['NOMB_ASENT'].strip(); col = '' if col in ('NINGUNO', '') else col; t = '' if 'ESPECIFIQUE' in t else t
    if not v or 'NINGUNO' in v: return titulo(col)
    num = r['NUMERO_EXT'].strip(); return ', '.join(x for x in ((titulo(('' if t in ('OTRO (ESPECIFIQUE)', '') or v.startswith(t[:4]) else t + ' ') + v) + (' ' + num if num not in ('', '0') else '')), titulo(col)) if x)[:90]
def sub(cat, s, n):
    if cat != 'comer': return ''
    m = ' '.join(norma(n))
    for k, x in (('pozole', 'pozol'), ('mariscos', 'marisc|ceviche|ostion|camaron|aguachile|pescado|coctel'), ('tacos', 'taco|taqueri|birri|pastor'), ('cafe', 'cafe|coffee|helad|never|palet|postre|starbucks|churr|pasteler|panader|crep'), ('rapida', 'pizz|burg|hamburg|wing|alitas|subway|mcdonald|hot dog|kfc|domino'), ('mundo', 'sushi|chin[ao]\\b|italian|pasta|trattor|japon|asian|wok|thai|frances')):
        if re.search(x, m): return k
    return s
# ---- cruce
for o in OVE: o['p'] = (o['lat'], o['lon'])
OK = [o for o in OVE if (o['conf'] or 0) >= .55 and o['st'] not in ('permanently_closed', 'temporarily_closed') and o['n']]; RO = Red(OK)
SS = []
for e in OSM:
    t = e['tags']; f = OSF.get(t.get('amenity') or '') or OSF.get(t.get('tourism') or '') or OSF.get(t.get('shop') or ''); c = e.get('center', e)
    if f and t.get('name') and not any(k.startswith(('disused', 'abandoned')) for k in t): SS.append(dict(n=t['name'], f=f, p=(c['lat'], c['lon']), ts=e['timestamp'][:10], t=t))
RS = Red(SS); L = []; usado = set(); cuenta = collections.Counter()
for r in DEN:
    f = fam_den(r['CODIGO_ACT']); N = re.sub(r'\s+', ' ', r['NOM_ESTAB']).strip()
    if not f or not N or MALO.search(N.upper()) or MALO.search((r['NOM_CENCOM'] or '').upper()) or CERRADO.search(N): continue
    cat, s = f; p = (float(r['LATITUD']), float(r['LONGITUD'])); en = corredor(p)
    ov = min(((m, x) for m, x in RO.cerca(p, 170) if x['cat'] in OVF[cat] and igual(N, x['n'])), key=lambda x: (x[0] // 40, -x[1]['conf']), default=(0, None))[1]
    os = min(((m, x) for m, x in RS.cerca(p, 170) if (x['f'] == cat or {x['f'], cat} == {'comer', 'noche'}) and igual(N, x['n'])), key=lambda x: x[0], default=(0, None))[1]
    nivel = 2 if ov or os else 1; alta = r['FECHA_ALTA'].replace(' ', '-')
    reciente = alta >= '2024-05'
    if r['CODIGO_ACT'] == '722411' and nivel == 1: cuenta['fuera: centro nocturno sin confirmar'] += 1; continue
    if r['CODIGO_ACT'] == '462112' and not re.search('OXXO|7 ?ELEVEN|CIRCLE|EXTRA|SEVEN', N.upper()): continue
    n = nombre(N, ov, os); n = re.sub(r'^(Oxxo|OXXO).*', 'OXXO', n); n = NOMBRES.get(n, n)
    if ov: usado.add(ov['id'])
    L.append(dict(cat=cat, s=sub(cat, s, N + ' ' + n), n=n, p=p if not os else os['p'], a=direccion(r), t=tel(r['TELEFONO'], *((ov or {}).get('phones') or [])), w=web(ov or {}) , r=fbk(ov or {}), v=nivel, z=reciente or nivel > 1, x='D' + ('V' if ov else '') + ('O' if os else ''), k=(ov or {}).get('conf') or 0))
# Overture + OpenStreetMap sin INEGI, y sitios oficiales de cadenas
for o in OK:
    if o['id'] in usado or MALO.search(o['n'].upper()) or CERRADO.search(o['n']): continue
    cat = next((c for c in ('comer', 'noche', 'dormir', 'farmacia', 'banco', 'super', 'gasolina') if o['cat'] in OVF[c]), None)
    if not cat: continue
    j = o['src'] if isinstance(o['src'], list) else json.loads(o['src']); fu = {s['dataset'] for s in j}; os = next((x for m, x in sorted(RS.cerca(o['p'], 150), key=lambda x: x[0]) if x['f'] == cat and igual(o['n'], x['n'])), None)
    if not (fu & {'AllThePlaces', 'PinMeTo', 'Uberall'} or (os and o['conf'] >= .8)) or not (corredor(o['p']) or cat in ('banco', 'farmacia')): continue
    d = (o['dir'] if isinstance(o['dir'], list) else json.loads(o['dir'] or '[]')) or [{}]
    L.append(dict(cat=cat, s=sub(cat, 'mexicana', o['n']), n=nombre(o['n'], o, os), p=os['p'] if os else o['p'], a=(lambda q: q if len(q) > 9 else '')((d[0].get('freeform') or '')[:90]), t=tel(*(o['phones'] or [])), w=web(o), r=fbk(o), v=2, x='V' + ('O' if os else ''), k=o['conf']))
# ---- repetidos
L = [x for x in L if not MALO.search(x['n'].upper()) and not CERRADO.search(x['n'])]
L.sort(key=lambda x: (-x['v'], -len(x['x']), -x['k'])); F = []; RF = collections.defaultdict(list)
for x in L:
    i, j = int(x['p'][0] * 400), int(x['p'][1] * 400)
    if any((y['cat'] == x['cat'] or {y['cat'], x['cat']} <= {'comer', 'noche'}) and metros(x['p'], y['p']) < (60 if x['n'] == 'OXXO' else 130) and igual(x['n'], y['n']) for a in (-1, 0, 1) for b in (-1, 0, 1) for y in RF[i + a, j + b]): cuenta['repetidos'] += 1; continue
    RF[i, j].append(x); F.append(x)
S = [{k: v for k, v in dict(cat=x['cat'], s=x['s'], lat=round(x['p'][0], 5), lon=round(x['p'][1], 5), n=x['n'], a=x['a'], t=x['t'], w=x['w'], r=x['r'], v=x['v'], x=x['x']).items() if v != ''} for x in F]
(A / 'servicios.json').write_text('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in S) + '\n]\n', encoding='utf8')
print(len(S), dict(collections.Counter(x['cat'] for x in S)), dict(collections.Counter(x['v'] for x in S)), dict(collections.Counter(x.get('s') for x in S if x['cat'] == 'comer')), dict(cuenta), {k: sum(k in x for x in S) for k in 'atwr'})
