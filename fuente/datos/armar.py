"""Arma datos.json: fichas propias + servicios de OpenStreetMap. Uso: python3 armar.py [serie]"""
import json, pathlib, re, sys, unicodedata, math
from fichas import F
from utiles import FRASES, TELEFONOS, CONSULADOS, CAMARAS, CRUCEROS, CONSEJOS
A = pathlib.Path(__file__).parent; I = ['es', 'en', 'fr', 'it', 'zh']
osm = json.loads((A / 'osm.json').read_text(encoding='utf8'))
par = lambda L: dict(zip(I, L))
def dist(a, b):
    x = math.radians(b['lon'] - a['lon']) * math.cos(math.radians(a['lat'])); y = math.radians(b['lat'] - a['lat'])
    return 6371000 * math.hypot(x, y)
def limpio(s): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()).strip('-')
L = []
for f in F:
    for k in ('n', 'd'): assert len(f[k]) == 5 and all(f[k]), f['id']
    q = {k: v for k, v in f.items() if k not in ('n', 'd', 'h')}; q['n'] = par(f['n']); q['d'] = par(f['d'])
    if 'h' in f: assert len(f['h']) == 5; q['h'] = par(f['h'])
    L.append(q)
# Servicios de OSM: solo nombre, categoría y punto. No se inventa nada más.
CAT = dict(restaurant='comer', cafe='comer', fast_food='comer', bar='noche', pub='noche', nightclub='noche', hotel='dormir', pharmacy='farmacia', bank='banco',
           mall='compras', bus_station='transporte', bus_stop='transporte', museum='cultura', beach='playa', fuel='gasolina', supermarket='super', cinema='ver')
SALUD = {'Cruz Roja Mexicana', 'Hospital Magallanes', 'Hospital Santa Lucia', 'IMSS "Vicente Guerrero"', 'ISSSTE', 'Hospital General De Acapulco', 'Hospital Naval De Acapulco'}
ARREGLO = {'Terminal de Autobuces Estrella Blanca': 'Terminal de autobuses Estrella Blanca (Ejido)', 'IMSS "Vicente Guerrero"': 'Hospital IMSS Vicente Guerrero', 'ISSSTE': 'Hospital ISSSTE',
           'Hospital General De Acapulco': 'Hospital General de Acapulco (El Quemado)', 'Hospital Santa Lucia': 'Hospital Santa Lucía', 'Hospital Naval De Acapulco': 'Hospital Naval de Acapulco',
           'Farmacia del Ahorra': 'Farmacia del Ahorro', 'oxxo': None, 'fast_food': None, 'Laguna': None, 'Los Angeles': None, 'Lonchería Noemí': 'Lonchería Noemí', '100% natural': '100% Natural',
           'BBVA Bancomer': 'BBVA', 'BBVA México': 'BBVA', 'Fiesta americana acapulco': None, 'Terminal de Autobuces': None, 'TIENDAS NETO Simón Bolívar': None, 'farmacia similares': 'Farmacias Similares',
           'Acabús Encino;Fraccionamiento El Roble': 'Acabús Encino', 'Playa Guitarrón': 'Playa Guitarrón', 'Collectivos para Cumbres (Jardin Botanico, La Capilla de la Paz)': 'Colectivos a Cumbres (Jardín Botánico, Capilla de la Paz)'}
vistos = []; usados = {x['id'] for x in L}
for p in sorted(osm, key=lambda p: (p.get('name') or '', p['lat'], p['lon'])):
    n = (p.get('name') or '').strip(); k = p.get('kind')
    if not n: continue
    cat = 'salud' if n in SALUD and k == 'hospital' else CAT.get(k)
    if not cat or (k == 'bus_stop' and not n.lower().startswith('acab')): continue
    n = ARREGLO.get(n, n)
    if not n: continue
    n = re.sub(r'^Acabus', 'Acabús', n); n = re.sub(r'^(Acabús) "(.+)"$', r'\1 \2', n)
    q = dict(cat=cat, lat=p['lat'], lon=p['lon'], n=n, osm=1)
    if any(limpio(n) == limpio(w['n']) and dist(q, w) < 250 for w in vistos): continue
    if cat in ('playa', 'cultura') and any(dist(q, w) < 160 for w in L[:len(F)]): continue
    i = b = limpio(n)[:40]; c = 2
    while i in usados: i = f'{b}-{c}'; c += 1
    usados.add(i); q = dict(id=i, **q); vistos.append(q)
L += vistos
serie = int(sys.argv[1]) if len(sys.argv) > 1 else 1
D = dict(serie=serie, fecha='2026-12-30', lugares=L, frases=FRASES, telefonos=TELEFONOS, consulados=CONSULADOS, camaras=CAMARAS, cruceros=CRUCEROS, consejos=CONSEJOS)
t = json.dumps(D, ensure_ascii=False, separators=(',', ':')); (A / 'datos.json').write_text(t, encoding='utf8')
import collections; print(len(L), 'lugares', len(t) // 1024, 'KB', dict(collections.Counter(x['cat'] for x in L)))
