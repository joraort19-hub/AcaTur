"""Genera las texturas y marcos de AcaTur en fuente/arte. Todo sale de fórmulas: ninguna pieza está copiada de fotografías ni de artesanías.
Uso: python3 arte.py"""
import math, pathlib, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = pathlib.Path(__file__).parent.parent / 'arte'; D.mkdir(exist_ok=True)

def amate(n=384):  # papel de corteza: fibras largas entrecruzadas, en mosaico sin costuras
    R = random.Random(8); g = np.random.default_rng(8); capa = Image.new('L', (n * 3, n * 3), 128); d = ImageDraw.Draw(capa)
    for _ in range(980):
        x, y, a, l = R.random() * n, R.random() * n, R.choice([0, 0, math.pi / 2]) + R.gauss(0, .34), R.randint(30, 130); P = []; c = R.randint(88, 176); w = R.choice([1, 1, 1, 1, 2])
        for k in range(0, l, 8): P.append((x + k * math.cos(a), y + k * math.sin(a))); a += R.gauss(0, .035)
        for i in range(3):
            for j in range(3): d.line([(p + i * n, q + j * n) for p, q in P], fill=c, width=w)
    m = np.asarray(capa.filter(ImageFilter.GaussianBlur(.55)).crop((n, n, 2 * n, 2 * n)), float) - 128
    u = np.linspace(0, 2 * math.pi, n, endpoint=False); X, Y = np.meshgrid(u, u); nube = sum(np.sin(a * X + b * Y + f) for a, b, f in [(1, 2, .3), (2, -1, 1.2), (3, 1, 2.1), (1, -3, 4)]) * 3.2
    v = m * .62 + nube + g.normal(0, 2.4, (n, n)); base = np.array([223, 194, 148]); im = np.clip(base + v[..., None] * np.array([1, 1.02, 1.05]), 0, 255).astype('uint8')
    Image.fromarray(im).save(D / 'amate.webp', quality=74, method=6)

def mosaico(w=640, h=224, n=620):  # teselas irregulares del mar; el tono sigue unas ondas
    g = np.random.default_rng(4); P = np.column_stack([g.random(n) * w, g.random(n) * h])
    for _ in range(3):  # relajación para que las teselas queden parejas
        Y, X = np.mgrid[0:h:3, 0:w:3]; q = np.stack([X.ravel(), Y.ravel()], 1); c, _s = cerca(q, P, w, h)
        S = np.zeros((n, 2)); N = np.zeros(n); dd = q - P[c]; dd[:, 0] -= w * np.round(dd[:, 0] / w); dd[:, 1] -= h * np.round(dd[:, 1] / h); np.add.at(S, c, dd); np.add.at(N, c, 1); P = (P + S / np.maximum(N, 1)[:, None]) % [w, h]
    Y, X = np.mgrid[0:h, 0:w]; q = np.stack([X.ravel(), Y.ravel()], 1).astype(float); c, s = cerca(q, P, w, h); C = np.array([[8, 62, 84], [9, 76, 98], [10, 90, 110], [14, 102, 118], [20, 112, 124], [30, 104, 138]])
    t = (np.sin(P[:, 0] / w * 4 * math.pi + np.sin(P[:, 1] / h * 2 * math.pi) * 1.4) + 1) / 2 * 4 + g.random(n) * 2; col = C[np.clip(t.astype(int), 0, 5)][c].astype(float); col += (s[:, None] - 4) * .9
    col[s < 1.05] = [6, 52, 66]; Image.fromarray(np.clip(col, 0, 255).astype('uint8').reshape(h, w, 3)).filter(ImageFilter.GaussianBlur(.35)).save(D / 'mosaico.webp', quality=62, method=6)
def cerca(q, P, w, h):
    a = np.full(len(q), 1e9); b = a.copy(); c = np.zeros(len(q), int)
    for i, p in enumerate(P):
        dx = np.abs(q[:, 0] - p[0]); dx = np.minimum(dx, w - dx); dy = np.abs(q[:, 1] - p[1]); dy = np.minimum(dy, h - dy); d = np.hypot(dx, dy); m = d < a; b = np.where(m, a, np.minimum(b, d)); a = np.where(m, d, a); c[m] = i
    return c, (b - a) / 2

def flor(x, y, r, c, m='#ffc65c', n=6, g=0): return f'<g transform="translate({x} {y}) rotate({g})">' + ''.join(f'<path transform="rotate({k*360/n:.0f})" d="M0 {-r*.2:.1f}Q{-r*.52:.1f} {-r*.66:.1f} 0 {-r}Q{r*.52:.1f} {-r*.66:.1f} 0 {-r*.2:.1f}z" fill="{c}"/><path transform="rotate({k*360/n:.0f})" d="M0 {-r*.34:.1f}V{-r*.78:.1f}" stroke="#16293f" stroke-width="1"/>' for k in range(n)) + f'<circle r="{r*.24:.1f}" fill="{m}"/></g>'
def hoja(x, y, l, g, c='#7fb04f'): return f'<g transform="translate({x} {y}) rotate({g})"><path d="M0 0Q{l*.32:.1f} {-l*.5:.1f} 0 {-l}Q{-l*.32:.1f} {-l*.5:.1f} 0 0z" fill="{c}"/><path d="M0-2V{-l*.8:.1f}M0 {-l*.35:.1f}l3-3M0 {-l*.35:.1f}l-3-3M0 {-l*.58:.1f}l2.500-2.500M0 {-l*.58:.1f}l-2.500-2.500" stroke="#16293f" stroke-width=".9" fill="none"/></g>'
def ave(x, y, z, c, e=1): return f'<g transform="translate({x} {y}) scale({z*e} {z})"><path d="M-17 3C-10-7 0-9 7-7 9-12 16-12 18-7l5 2-5 2C17 5 8 11-2 9-7 13-15 15-22 13c4-2 6-5 5-10z" fill="{c}"/><path d="M-10 4C-6-2 2-3 6 0 3 6-4 8-10 4z" fill="#ffc65c"/><path d="M-7 3.500q5-2 10-2M-15 9l-5 3M-12 11l-5 3" stroke="#16293f" stroke-width="1" fill="none"/><circle cx="13" cy="-6.500" r="1.500" fill="#16293f"/></g>'
def conejo(x, y, z, c, e=1): return f'<g transform="translate({x} {y}) scale({z*e} {z})"><path d="M-16 9C-18-1-9-6 0-4c2-3 4-4 6-4C2-16 4-20 7-19c3 1 3 6 3 10 1-5 4-9 7-8 2 2-2 8-5 10 4 1 6 4 5 7-2 3-6 3-8 3l2 6H-13z" fill="{c}"/><circle cx="12" cy="-2" r="1.400" fill="#16293f"/><path d="M-10 2q5-4 9 0M-9 6q4-3 7 0" stroke="#16293f" stroke-width="1" fill="none"/></g>'
def laca():  # marco: esquinas de 46 px y lados que se repiten
    B, N = '#16293f', 312; F = ''; RO, NA, CR, VE = '#e05a8c', '#f2803a', '#fff1dc', '#7fb04f'
    lado = ave(28, 23, .82, RO) + hoja(54, 38, 22, 40) + flor(80, 23, 17, CR, NA, 7) + hoja(106, 38, 22, -40) + conejo(133, 26, .84, NA) + hoja(158, 38, 24, 20) + flor(186, 23, 15, RO) + hoja(209, 36, 19, -30)
    pt = ''.join(f'<circle cx="{x}" cy="{y}" r="1.500" fill="#ffc65c"/>' for x, y in [(50, 9), (62, 14), (98, 9), (112, 13), (150, 9), (166, 12), (203, 10), (12, 38), (44, 37), (118, 38), (172, 38)])
    for g in range(4): F += f'<g transform="rotate({g*90} {N/2} {N/2})"><g transform="translate(46 0)">{lado}{pt}</g>{flor(23, 23, 19, NA, "#ffc65c", 8)}{hoja(40, 42, 13, -45)}</g>'
    (D / 'laca.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="0 0 {N} {N}"><path fill-rule="evenodd" fill="{B}" d="M0 0H{N}V{N}H0zM46 46V{N-46}H{N-46}V46z"/>{F}<path d="M2 2H{N-2}V{N-2}H2zM44 44H{N-44}V{N-44}H44z" fill="none" stroke="#ffc65c" stroke-width="1.600"/></svg>')
    f = [flor(30, 30, 24, '#000', '#000'), hoja(62, 62, 26, 30, '#000'), ave(104, 34, 1, '#000'), conejo(34, 98, 1, '#000'), flor(110, 98, 20, '#000', '#000', 7), hoja(74, 118, 22, -50, '#000')]
    (D / 'laca-fondo.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="140" height="130" viewBox="0 0 140 130">' + ''.join(f).replace('#ffc65c', '#000') + '</svg>')

def silla():  # tejido de la silla Acapulco: cordones que bajan del aro y se juntan en el asiento
    aro = lambda t: (150 + 146 * math.cos(t), 96 - 92 * math.sin(t)); L = ''
    for k in range(41):
        t = math.radians(-14 + k * 208 / 40); x, y = aro(t); a = 150 + 40 * math.cos(math.radians(k * 180 / 40)); L += f'M{x:.1f} {y:.1f}Q{(x+a)/2:.1f} {(y+150)/2+8:.1f} {a:.1f} 150'
    L2 = ''.join(f'M{150-46*c:.1f} {150+k*5}Q150 {164+k*7} {150+46*c:.1f} {150+k*5}' for k, c in enumerate([1, .98, .93, .85, .72]))
    (D / 'silla.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="300" height="200" viewBox="0 0 300 200"><g fill="none" stroke="#000" stroke-linecap="round"><path d="{L}{L2}" stroke-width="2.200"/><path d="M8 118A146 92 0 1 1 292 118" stroke-width="6"/></g></svg>')
    f = ''.join(f'M{x} 0L{x/2+30:.1f} 14' for x in range(0, 121, 8)); (D / 'silla-franja.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="14" viewBox="0 0 120 14"><path d="{f}" stroke="#000" stroke-width="1.800"/><path d="M0 1h120M29 13h62" stroke="#000" stroke-width="2"/></svg>')

def conchas():
    u = lambda x, c, r: f'<g transform="translate({x} 20)"><path d="M0 0C-9-4-13-10-12-14-8-20 8-20 12-14 13-10 9-4 0 0z" fill="{c}"/><path d="M0-1V-18M0-1-6-17M0-1 6-17M0-1-10.500-13M0-1 10.500-13" stroke="{r}" stroke-width="1.100"/></g>'
    (D / 'conchas.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="104" height="20" viewBox="0 0 104 20">' + u(13, '#ffc65c', '#a55a10') + u(39, '#fff1dc', '#a3586d') + u(65, '#f2803a', '#7c2f0a') + u(91, '#bfe3e0', '#0b5e73') + '</svg>')

def bahia():
    import re; g = re.search(r'"bahia":"([^"]+)","roqueta":"([^"]+)"', (D.parent / 'js/11_arte.js').read_text('utf8'))
    (D / 'bahia.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="138" height="118" viewBox="0 0 138 118"><path d="{g[1]}" fill="none" stroke="#000" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="{g[2]}"/></svg>')
if __name__ == '__main__':
    amate(); mosaico(); laca(); silla(); conchas(); bahia(); [print(p.name, p.stat().st_size) for p in sorted(D.iterdir())]
