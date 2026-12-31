"""Comprueba la app publicada, con servicios reales."""
from comun import *
U = 'https://joraort19-hub.github.io/AcaTur/'
with sync_playwright() as p:
    b = navegador(p); c = b.new_context(viewport=dict(width=390, height=800), locale='en-US', geolocation=dict(latitude=16.8486, longitude=-99.9025), permissions=['geolocation']); g = c.new_page(); E = []; H = set()
    g.on('console', lambda m: E.append(m.text[:200]) if m.type == 'error' else None); g.on('request', lambda r: H.add(r.url.split('/')[2]) if r.url.startswith('http') else None)
    g.goto(U); g.wait_for_selector('html[data-app=lista]', timeout=60000); print('idioma detectado', g.evaluate('AT.idioma')); g.click('[data-v=es]'); g.wait_for_selector('html[data-offline=listo]', timeout=120000); g.wait_for_timeout(5000)
    print('en vivo', g.evaluate("Object.keys(AT.Vivo.v).join()"), '| serie', g.evaluate('AT.app.datos.serie')); print('servidores', sorted(H)); print('errores', E)
    g.evaluate('AT.app.revisar(true)'); g.wait_for_timeout(1500); print('revisión:', g.inner_text('#aviso'))
    c.set_offline(True); g.goto(U + '#mapa'); g.reload(); g.wait_for_selector('html[data-mapa=listo]', timeout=60000); print('mapa sin red', g.evaluate("AT.Mapa.instancia().loaded()!==undefined"), g.inner_text('#barra')[:24].replace('\n', ' ')); b.close()
