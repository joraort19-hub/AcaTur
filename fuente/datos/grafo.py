"""Red de calles para rutas a pie sin internet + refugios + accesos a playa + baños y estacionamientos.
Uso: python3 grafo.py CARPETA (con osm/vias.json, osm/playas.json y osm/serv.json de Overpass,  rel/*.hgt, denue.zip, pdf/refugios.txt) → fuente/mapa/calles.bin y movilidad.json
calles.bin: uint32 largo de cabecera, JSON {n,e,g,nombres}, y arreglos en este orden (cada uno alineado a 4 bytes):
 lat,lon Int32[n] (×1e5) · alt Int16[n] · a,b Uint32[e] · largo Uint16[e] (m) · tipo Uint8[e] · nombre Uint16[e] · inicio Uint32[e+1] · geo Int16[2g] (diferencia ×1e5 con el nodo a)"""
import collections, csv, io, json, math, pathlib, re, struct, sys, zipfile
import numpy as np
A = pathlib.Path(__file__).parent; T = pathlib.Path(sys.argv[1])
M = lambda a, b: math.hypot((b[1] - a[1]) * 106520, (b[0] - a[0]) * 110600)
H = {k: np.fromfile(T / f'rel/{k}.hgt', '>i2').reshape(3601, 3601) for k in ('N16W100', 'N16W101')}
def alto(p):
    h = H['N16W100' if p[1] >= -100 else 'N16W101']; y = (17 - p[0]) * 3600; x = (p[1] - math.floor(p[1])) * 3600; i, j = int(y), int(x); f, g = y - i, x - j
    return h[i, j] * (1 - f) * (1 - g) + h[i, min(j + 1, 3600)] * (1 - f) * g + h[min(i + 1, 3600), j] * f * (1 - g) + h[min(i + 1, 3600), min(j + 1, 3600)] * f * g
NO = {'motorway', 'motorway_link', 'trunk', 'trunk_link', 'construction', 'proposed', 'raceway', 'cycleway'}
V = [w for w in json.loads((T / 'osm/vias.json').read_text('utf8'))['elements'] if w['tags']['highway'] not in NO and w['tags'].get('access') not in ('private', 'no') and w['tags'].get('foot') not in ('no', 'private') and w['tags'].get('tunnel') != 'yes']
for w in V: w['nodes'] = [(g['lat'], g['lon']) for g in w['geometry']] # Overpass «geom» no da ids: la coordenada exacta identifica el cruce
uso = collections.Counter(n for w in V for n in w['nodes']); ext = {n for w in V for n in (w['nodes'][0], w['nodes'][-1])}
P = {n: (g['lat'], g['lon']) for w in V for n, g in zip(w['nodes'], w['geometry'])}
nodo = {}; E = []; nombres = ['']; ni = {'': 0}
def idn(n): return nodo.setdefault(n, len(nodo))
def simple(L, tol=4): # Douglas-Peucker en metros
    if len(L) < 3: return L
    a, b = L[0], L[-1]; ax, ay = 0, 0; bx, by = (b[1] - a[1]) * 106520, (b[0] - a[0]) * 110600; q = math.hypot(bx, by); mx = k = 0
    for i, c in enumerate(L[1:-1], 1):
        x, y = (c[1] - a[1]) * 106520, (c[0] - a[0]) * 110600; d = abs(bx * y - by * x) / q if q > 1 else math.hypot(x, y)
        if d > mx: mx, k = d, i
    return simple(L[:k + 1], tol)[:-1] + simple(L[k:], tol) if mx > tol else [a, b]
for w in V:
    h, t = w['tags']['highway'], w['tags']; tipo = 1 if h == 'steps' else 2 if h in ('footway', 'pedestrian', 'path', 'living_street') else 3 if h in ('primary', 'primary_link', 'secondary', 'secondary_link') else 0
    n = (t.get('name') or '').strip()[:48]; k = ni.setdefault(n, len(ni))
    if k == len(nombres): nombres.append(n)
    i = 0
    for j in range(1, len(w['nodes'])):
        if uso[w['nodes'][j]] > 1 or w['nodes'][j] in ext:
            L = [P[x] for x in w['nodes'][i:j + 1]]; m = sum(M(a, b) for a, b in zip(L, L[1:]))
            if m > 0 and w['nodes'][i] != w['nodes'][j]: E.append((w['nodes'][i], w['nodes'][j], m, tipo, k, simple(L)[1:-1]))
            i = j
ady = collections.defaultdict(list)
for a, b, *_ in E: ady[a].append(b); ady[b].append(a)
visto = set(); mejor = set()
for s in ady:
    if s in visto: continue
    c = {s}; q = [s]
    while q:
        for y in ady[q.pop()]:
            if y not in c: c.add(y); q.append(y)
    visto |= c
    if len(c) > len(mejor): mejor = c
E = [e for e in E if e[0] in mejor]
for a, b, *_ in E: idn(a); idn(b)
N = list(nodo); lat = np.array([round(P[n][0] * 1e5) for n in N], '<i4'); lon = np.array([round(P[n][1] * 1e5) for n in N], '<i4'); alt = np.array([max(0, round(alto(P[n]))) for n in N], '<i2')
usados = sorted({e[4] for e in E}); rn = {k: i for i, k in enumerate(usados)}; NN = [nombres[k] for k in usados]; assert NN[0] == ''
ini = [0]; geo = []
for a, b, m, t, k, g in E:
    for p in g: geo += [max(-32768, min(32767, round((p[0] - P[a][0]) * 1e5))), max(-32768, min(32767, round((p[1] - P[a][1]) * 1e5)))]
    ini.append(len(geo) // 2)
partes = [lat, lon, alt, np.array([nodo[e[0]] for e in E], '<u4'), np.array([nodo[e[1]] for e in E], '<u4'), np.array([min(65535, max(1, round(e[2]))) for e in E], '<u2'), np.array([e[3] for e in E], 'u1'), np.array([rn[e[4]] for e in E], '<u2'), np.array(ini, '<u4'), np.array(geo, '<i2')]
relleno = lambda b: b + b'\0' * (-len(b) % 4)
cab = relleno(json.dumps(dict(n=len(N), e=len(E), g=len(geo) // 2, nombres=NN), ensure_ascii=False, separators=(',', ':')).encode() + b' ' * 0).replace(b'\0', b' ')
sal = struct.pack('<I', len(cab)) + cab + b''.join(relleno(p.tobytes()) for p in partes); (A.parent / 'mapa/calles.bin').write_bytes(sal)
print('nodos', len(N), 'tramos', len(E), 'puntos', len(geo) // 2, 'KB', len(sal) // 1024, 'nombres', len(NN))
# ---- refugios temporales 2026 (Protección Civil de Guerrero): coordenada y capacidad del catálogo
R = []; bl = (T / 'pdf/refugios.txt').read_text('utf8').splitlines()
for i, l in enumerate(bl):
    m = re.match(r'^\s*(\d{1,3})\s+(.*?)ACAPULCO DE JU', l)
    if not m: continue
    c = re.search(r'(\d+)\s+(\d+)\s+(16\.\d+)\s+(-99\.\d+|-100\.\d+)', l); R.append(dict(k=int(m[1]), linea=i, cap=int(c[1]) if c else 0, lat=float(c[3]) if c else 0, lon=float(c[4]) if c else 0))
# ---- accesos a playa: donde una calle o andador llega a la arena
pl = [w for w in json.loads((T / 'osm/playas.json').read_text('utf8'))['elements'] if w['type'] == 'way']
for q in pl: q.setdefault('bounds', dict(minlat=min(g['lat'] for g in q['geometry']), maxlat=max(g['lat'] for g in q['geometry']), minlon=min(g['lon'] for g in q['geometry']), maxlon=max(g['lon'] for g in q['geometry'])))
def cerca_playa(p):
    for w in pl:
        b = w['bounds']
        if not (b['minlat'] - 3e-4 < p[0] < b['maxlat'] + 3e-4 and b['minlon'] - 3e-4 < p[1] < b['maxlon'] + 3e-4): continue
        for g in w['geometry']:
            if M(p, (g['lat'], g['lon'])) < 22: return w['tags'].get('name') or ''
grado = collections.Counter(x for e in E for x in e[:2]); ac = []
for n in N:
    q = cerca_playa(P[n])
    if q is not None and all(M(P[n], (x['lat'], x['lon'])) > 200 for x in ac): ac.append(dict(lat=round(P[n][0], 5), lon=round(P[n][1], 5), n=q))
# ---- baños y estacionamientos del DENUE
z = zipfile.ZipFile(T / 'denue.zip'); f = next(x for x in z.namelist() if x.startswith('conjunto')); csv.field_size_limit(10**9); S = []
for r in csv.DictReader(io.TextIOWrapper(z.open(f), 'latin1')):
    if r['CVE_MUN'] != '001': continue
    N_ = r['NOM_ESTAB'].strip(); p = (float(r['LATITUD']), float(r['LONGITUD'])); c = r['CODIGO_ACT']
    if not (16.68 < p[0] < 16.95): continue
    t = 'bano' if (c in ('812120', '812130') and re.search(r'BA.O|SANITARIO|REGADERA', N_)) else 'parking' if c == '812410' and re.search('ESTACIONAMIENTO|PARK', N_) and not re.search('CAMION|COMBI|DESHUES|URBANO|PIMVS|HOTEL|DEPORTIVO|CAPAMA|SEMI|VOLTEO', N_) else None
    if t and all(x['t'] != t or M(p, (x['lat'], x['lon'])) > 25 for x in S): S.append(dict(t=t, n=N_, lat=round(p[0], 5), lon=round(p[1], 5)))
# baños de OpenStreetMap que el INEGI no tiene
for x in json.loads((T / 'osm/serv.json').read_text('utf8'))['elements']:
    c = x.get('center', x); p = (c['lat'], c['lon'])
    if x['tags'].get('amenity') == 'toilets' and all(y['t'] != 'bano' or M(p, (y['lat'], y['lon'])) > 25 for y in S): S.append(dict(t='bano', n='', lat=round(p[0], 5), lon=round(p[1], 5)))
(A / 'movilidad.json').write_text(json.dumps(dict(refugios=R, accesos=ac, serv=S), ensure_ascii=False, indent=0), encoding='utf8')
print('refugios', len(R), sum(bool(x['lat']) for x in R), 'accesos', len(ac), collections.Counter(x['n'] for x in ac), collections.Counter(x['t'] for x in S))
