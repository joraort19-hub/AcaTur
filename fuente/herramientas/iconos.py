from playwright.sync_api import sync_playwright
import pathlib
D = pathlib.Path(__file__).parent.parent / 'iconos'
import re
LINEA = re.search(r"const LINEA = '([^']+)'", (D.parent / 'js/11_arte.js').read_text('utf8'))[1]
def svg(m):  # el clavadista cae sobre el atardecer de Pie de la Cuesta y el mar de La Roqueta
    k = 3.1 if m else 3.85; r = 0 if m else 116; x = 256 - 50.5 * k; y = (236 if m else 232) - 50 * k; o = 392 if m else 404
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512"><defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#8f1150"/><stop offset=".34" stop-color="#b0195e"/><stop offset=".7" stop-color="#f2803a"/><stop offset=".86" stop-color="#ffb450"/></linearGradient><clipPath id="c"><rect width="512" height="512" rx="{r}"/></clipPath></defs><g clip-path="url(#c)"><rect width="512" height="512" fill="url(#g)"/><path d="M0 {o}q43-26 85 0t85 0 86 0 85 0 86 0 85 0v140H0z" fill="#0b5e73"/><path d="M0 {o+52}q43-22 85 0t85 0 86 0 85 0 86 0 85 0v90H0z" fill="#0a4557"/><g transform="translate({x} {y}) scale({k})"><path d="{LINEA}" fill="none" stroke="#fff6e6" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80.5" cy="75" r="7.8" fill="#fff6e6"/></g></g></svg>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport=dict(width=512, height=512))
    for n, t, m in (('icono-512', 512, 0), ('icono-192', 192, 0), ('icono-180', 180, 1), ('icono-m', 512, 1)):
        g.set_viewport_size(dict(width=t, height=t)); g.set_content('<style>body{margin:0}svg{width:100vw;height:100vh;display:block}</style>' + svg(m)); g.screenshot(path=str(D / (n + '.png')), omit_background=True)
    b.close()
