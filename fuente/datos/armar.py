"""Arma datos.json: fichas propias + destacados + servicios.json (ver recolectar.py) + playas y transporte de osm.json. Uso: python3 armar.py SERIE AAAA-MM-DD"""
import collections, difflib, hashlib, json, math, pathlib, re, sys, unicodedata
from fichas import F
from destacados import DEST
from mas import MAS, servicios, ACCESIBLES
from verificados import VERIFICADOS
from utiles import FRASES, TELEFONOS, CONSULADOS, CAMARAS, CRUCEROS, CONSEJOS, AVISOS
A = pathlib.Path(__file__).parent; I = ['es', 'en', 'fr', 'it', 'zh']; par = lambda L: dict(zip(I, L))
serie, fecha = int(sys.argv[1]), sys.argv[2]
metros = lambda a, b: math.hypot((b['lon'] - a['lon']) * 106520, (b['lat'] - a['lat']) * 110600)
limpio = lambda s: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()).strip('-')
nucleo = lambda s: re.sub(r'\b(restaurante?|restaurant|bar|mariscos|hotel|cafe|playa|la|el|los|las|de|del|diamante|acapulco|y)\b|-', '', limpio(s)) or limpio(s)
def mismo(a, b): x, y = nucleo(a), nucleo(b); return x == y or (min(len(x), len(y)) >= 4 and (x in y or y in x or difflib.SequenceMatcher(None, x, y).ratio() > .85))
L = []; usados = set()
for f in F:
    q = {k: v for k, v in f.items() if k not in ('n', 'd', 'h', 'agua')}
    for k in ('n', 'd', 'h', 'agua'):
        if k in f: assert len(f[k]) == 5 and all(f[k]), (f['id'], k); q[k] = par(f[k])
    assert q['id'] not in usados; usados.add(q['id']); L.append(q)
def alta(q):
    i = limpio(q['n'])[:40] or 'lugar'
    if i in usados: i += '-' + hashlib.sha1(f"{q['lat']:.4f},{q['lon']:.4f}".encode()).hexdigest()[:4]
    if i in usados: return
    usados.add(i); L.append(dict(id=i, **q))
SALUD = {'Instituto Mexicano del Seguro Social': 'IMSS, clínica', 'Hospital General Instituto de Seguridad y Servicio Social de los Trabajadores Acapulco': 'Hospital General ISSSTE Acapulco', 'Hospital General Regional Numero 1 Vicente Guerrero': 'Hospital General Regional 1 Vicente Guerrero (IMSS)', 'Unidad de Medicina Familia Numero 29instituto Mexicano del Seguro Social': 'IMSS, Unidad de Medicina Familiar 29', 'Unidad Médica Familiar Isste': 'ISSSTE, Unidad de Medicina Familiar', 'Hospital Progreso Clínica Avanzada de Atención Primaria a la Salud': 'Clínica avanzada Progreso (Secretaría de Salud)', 'Instituto Estatal de Cancerología Doctor Arturo Beltran Ortega': 'Instituto Estatal de Cancerología', 'Hospital Santa Lucia': 'Hospital Santa Lucía'}
SER = json.loads((A / 'servicios.json').read_text('utf8')); fuera = set()
for n, cat, s, la, lo, hr, fu in DEST: # el destacado hereda dirección, teléfono y redes del mismo lugar en servicios.json
    q = dict(cat=cat, lat=la, lon=lo, n=n, osm=1, v=3, x='W', f=fu); q.update({'s': s} if s else {}); q.update({'hr': hr} if hr else {})
    for k, x in sorted(((k, x) for k, x in enumerate(SER) if metros(q, x) < 260 and {x['cat'], cat} <= {'comer', 'noche'} and mismo(n, x['n'])), key=lambda t: metros(q, t[1])):
        if k in fuera: continue
        fuera.add(k)
        for c in 'atwr':
            if c in x: q.setdefault(c, x[c])
        q['x'] = 'W' + ''.join(sorted(set(q['x'][1:] + x['x'])))
    alta(q)
for k, x in enumerate(SER):
    if k in fuera or any(metros(x, w) < (900 if x['cat'] in ('ver', 'cultura') else 200) and mismo(x['n'], n) for w in L[:len(F)] for n in [w['n']['es']]): continue
    alta(dict(cat=x['cat'], lat=x['lat'], lon=x['lon'], n=x['n'], osm=1, **{c: x[c] for c in 'satwrvx' if c in x}))
for q in L: # nombres oficiales largos del INEGI → como los conoce la gente
    if q['cat'] == 'salud': q['n'] = SALUD.get(q['n'], q['n']); q.update({'hosp': 1} if re.search('Hospital|Cruz Roja|Torre Médica', q['n']) else {})
alta(dict(cat='salud', lat=16.87333, lon=-99.88674, n='Cruz Roja Mexicana', osm=1, v=2, x='O', hosp=1))
# Altas aprobadas en el tablero (negocios.json): entran como verificadas por Turismo
f = A / 'negocios.json'
for x in json.loads(f.read_text('utf8')) if f.exists() else []:
    q = dict(cat=x['tipo'], lat=x['lat'], lon=x['lon'], n=x['nombre'], a=x['direccion'], osm=1, v=3, x='T', t=re.sub(r'\D', '', x['telefono'])[-10:], f=['Turismo de Acapulco, alta verificada', x['alta']], ok=x['alta']); q.update({'s': 'mexicana'} if x['tipo'] == 'comer' else {}); q.update({'w': x['web']} if x.get('web') else {}); q.update({'acc': 1} if x.get('accesible') else {}); alta(q)
# Playas, mercados y transporte: solo OpenStreetMap (no son negocios que cierren)
ARR = {'Terminal de Autobuces Estrella Blanca': 'Terminal de autobuses Estrella Blanca (Ejido)', 'Acabús Encino;Fraccionamiento El Roble': 'Acabús Encino', 'Collectivos para Cumbres (Jardin Botanico, La Capilla de la Paz)': 'Colectivos a Cumbres (Jardín Botánico, Capilla de la Paz)'}
for p in sorted(json.loads((A / 'osm.json').read_text('utf8')), key=lambda p: (p.get('name') or '', p['lat'], p['lon'])):
    n = (p.get('name') or '').strip(); k = p.get('kind'); cat = {'beach': 'playa', 'bus_station': 'transporte', 'bus_stop': 'transporte'}.get(k)
    if not cat or not n or (k == 'bus_stop' and not n.lower().startswith('acab')): continue
    n = re.sub(r'^(Acab[uú]s) "(.+)"$', r'Acabús \2', ARR.get(n, n)); q = dict(cat=cat, lat=p['lat'], lon=p['lon'], n=n, osm=1, v=2, x='O')
    if any(limpio(n) == limpio(w['n']) and metros(q, w) < 250 for w in L[len(F):]) or (cat == 'playa' and any(metros(q, w) < 160 for w in L[:len(F)])): continue
    alta(q)
for q in servicios():
    if q['cat'] != 'bano' or not any(w['cat'] == 'bano' and metros(q, w) < 20 for w in L): alta(q)
for n, la, lo in ACCESIBLES:
    c = sorted((metros(w, dict(lat=la, lon=lo)), k) for k, w in enumerate(L) if isinstance(w['n'], str) and n in w['n']); assert c and c[0][0] < 120, n; L[c[0][1]]['acc'] = 1
alta(dict(cat='ver', lat=16.85749, lon=-99.89109, n='Parque Incluyente El Golfito', osm=1, v=3, x='WD', acc=1, f=['Ayuntamiento de Acapulco', '2023-08']))
for i, v in VERIFICADOS.items(): next(w for w in L if w['id'] == i)['ok'] = v
for k in {l['id'] for g in (MAS['playas']['l'],) for l in [dict(id=x[0]) for x in g]} | {i for r in MAS['sabores'] for i in r['l']} | {e[3] for e in MAS['eventos']} | {a['lugar'] for a in MAS['antes']}: assert k in usados, k
# Acapulco de pie: personas reales solo con permiso firmado (docs/RETRATOS.md). La fecha del permiso es obligatoria y no se publica.
f = A / 'retratos.json'; RET = json.loads(f.read_text('utf8')) if f.exists() else []
for r in RET: assert re.fullmatch(r'\d{4}-\d{2}-\d{2}', r.pop('permiso', '')), 'retrato sin permiso: ' + r['nombre']
if RET: MAS['retratos'] = RET
D = dict(serie=serie, fecha=fecha, lugares=L, frases=FRASES, telefonos=TELEFONOS, consulados=CONSULADOS, camaras=CAMARAS, cruceros=CRUCEROS, consejos=CONSEJOS, avisos=AVISOS, **MAS)
t = json.dumps(D, ensure_ascii=False, separators=(',', ':')); (A / 'datos.json').write_text(t, encoding='utf8')
C = collections.Counter; print(len(L), 'lugares', len(t.encode()) // 1024, 'KB', dict(C(x['cat'] for x in L)), 'verificación', dict(C(x.get('v', 'ficha') for x in L)))
