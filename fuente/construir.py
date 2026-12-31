"""Arma la app. Uso: python3 construir.py [SALIDA]   (sin SALIDA usa la raíz del repositorio)"""
import base64, hashlib, json, pathlib, re, shutil, subprocess, sys
F = pathlib.Path(__file__).parent; S = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else F.parent; S.mkdir(parents=True, exist_ok=True)
for d in ('js', 'css', 'vendor', 'letras', 'fuentes-mapa', 'iconos', 'mapa', 'fotos', 'arte', 'audio', 'tablero'):
    shutil.rmtree(S / d, ignore_errors=True); shutil.copytree(F / d, S / d)
cfg = (F / 'js/00_config.js').read_text('utf8'); llave = json.loads((F / 'publica.json').read_text())
(S / 'js/00_config.js').write_text(re.sub(r'/\*LLAVE\*/.*?/\*FIN\*/', lambda m: json.dumps(llave), cfg), 'utf8')
V = re.search(r"version: '([\d.]+)'", cfg)[1]; asis = re.search(r"asistente: '([^']*)'", cfg)[1]
orig = '/'.join(asis.split('/')[:3]) if asis else ''
js = ['vendor/maplibre-gl.js', 'vendor/pmtiles.js', 'vendor/basemaps.js'] + sorted('js/' + p.name for p in (S / 'js').glob('*.js'))
(S / 'index.html').write_text((F / 'index.html').read_text('utf8').replace(' __ASISTENTE__', ' ' + orig if orig else '').replace('__GOOGLE__', 'https://www.google.com' if re.search(r"google: '[^']+'", cfg) else "'none'").replace('__SCRIPTS__', '\n'.join(f'<script defer src="{x}"></script>' for x in js)), 'utf8')
(S / 'tablero.html').write_text((F / 'tablero.html').read_text('utf8').replace(' __ASISTENTE__', ' ' + orig if orig else ''), 'utf8')
shutil.copy(F / 'manifest.webmanifest', S / 'manifest.webmanifest'); (S / '.nojekyll').write_text('')
subprocess.run(['node', str(F / 'herramientas/firmar.mjs'), 'datos', str(S / 'datos')], check=True)
A = {}
for p in [S / 'index.html', S / 'manifest.webmanifest'] + sorted(q for d in ('js', 'css', 'vendor', 'letras', 'fuentes-mapa', 'iconos', 'mapa', 'fotos', 'arte', 'audio') for q in (S / d).rglob('*') if q.is_file() and q.suffix != '.mp3'):
    b = p.read_bytes(); A[p.relative_to(S).as_posix().replace(' ', '%20')] = [base64.b64encode(hashlib.sha256(b).digest()).decode(), len(b)]
D = ['datos/manifiesto.json'] + ['datos/' + p.name for p in (S / 'datos').glob('datos-*.json')]
j = lambda x: json.dumps(x, separators=(',', ':'), ensure_ascii=False)
(S / 'sw.js').write_text((F / 'sw.js').read_text('utf8').replace('__VERSION__', V).replace('__ARCHIVOS__', j(A)).replace('__DATOS__', j(D)), 'utf8')
(S / 'version.json').write_text(j(dict(app=V, novedades=json.loads((F / 'novedades-app.json').read_text('utf8')), archivos=A)), 'utf8')
print('AcaTur', V, len(A), 'archivos', round(sum(a[1] for a in A.values()) / 1048576, 1), 'MB →', S)
