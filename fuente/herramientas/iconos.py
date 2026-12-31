from playwright.sync_api import sync_playwright
import pathlib
D = pathlib.Path(__file__).parent.parent / 'iconos'
def svg(m):
    k = .8 if m else 1; r = 0 if m else 112
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512"><defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#5c4a72"/><stop offset=".5" stop-color="#a3586d"/><stop offset=".72" stop-color="#f3a252"/></linearGradient><clipPath id="c"><rect width="512" height="512" rx="{r}"/></clipPath></defs><g clip-path="url(#c)"><rect width="512" height="512" fill="url(#g)"/><g transform="translate({256*(1-k)} {256*(1-k)}) scale({k})"><circle cx="256" cy="262" r="92" fill="#ffd98a"/></g><path d="M-10 360V290q70-46 132-10t92 80zM522 360V226q-52-22-88 18-54-10-86 44-52 4-88 72z" fill="#33264d"/><rect y="348" width="512" height="170" fill="#17677f"/><path d="M196 380h120M216 412h80M234 444h44" stroke="#ffd98a" stroke-width="14" stroke-linecap="round"/></g></svg>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport=dict(width=512, height=512))
    for n, t, m in (('icono-512', 512, 0), ('icono-192', 192, 0), ('icono-180', 180, 1), ('icono-m', 512, 1)):
        g.set_viewport_size(dict(width=t, height=t)); g.set_content('<style>body{margin:0}svg{width:100vw;height:100vh;display:block}</style>' + svg(m)); g.screenshot(path=str(D / (n + '.png')), omit_background=True)
    b.close()
