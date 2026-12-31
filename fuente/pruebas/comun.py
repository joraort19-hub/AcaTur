import functools, http.server, json, pathlib, shutil, subprocess, tempfile, threading, time
from playwright.sync_api import sync_playwright
RAIZ = pathlib.Path(__file__).parent.parent.parent; IDS = ['es', 'en', 'fr', 'it', 'zh']
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.webmanifest': 'application/manifest+json', '.js': 'text/javascript'}
    def log_message(self, *a): pass
def servir(carpeta, puerto=0):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', puerto), functools.partial(H, directory=str(carpeta))); threading.Thread(target=s.serve_forever, daemon=True).start(); return s
def copia():
    d = pathlib.Path(tempfile.mkdtemp()) / 'AcaTur'; d.mkdir(); subprocess.run(['python3', str(RAIZ / 'fuente/construir.py'), str(d)], check=True, capture_output=True); return d
AHORA = int(time.time() * 1000)
def simular(ctx, sismo=False):
    def r(route):
        u = route.request.url
        if 'marine-api' in u: j = dict(current=dict(wave_height=1.24, sea_surface_temperature=28.3))
        elif 'open-meteo' in u: j = dict(current=dict(temperature_2m=29.4, weather_code=1, wind_speed_10m=11), daily=dict(uv_index_max=[9.2], precipitation_probability_max=[5]))
        elif 'frankfurter' in u: j = dict(date='2026-12-30', rates=dict(MXN=19.9283, CAD=1.4441, EUR=.94366, CNY=6.6621))
        elif 'usgs' in u: j = dict(features=[dict(properties=dict(mag=5.6, time=AHORA - 36e5), geometry=dict(coordinates=[-100.1, 16.6, 10]))] if sismo else [])
        else: j = dict(features=[])
        route.fulfill(json=j, headers={'access-control-allow-origin': '*'})
    for h in ('api.open-meteo.com', 'marine-api.open-meteo.com', 'api.frankfurter.dev', 'earthquake.usgs.gov', 'www.gdacs.org'): ctx.route(f'https://{h}/**', r)
def navegador(p): return p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
