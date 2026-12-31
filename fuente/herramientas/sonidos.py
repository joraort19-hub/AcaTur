"""Sonido del puerto: olas, una chilena original y pregones. Todo se genera aquí; no hay grabaciones de terceros.
Uso: python3 sonidos.py CARPETA_CON_EL_MODELO_KOKORO  → fuente/audio/puerto/*.mp3"""
import pathlib, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, lfilter, sosfilt
F = pathlib.Path(__file__).parent.parent; S = F / 'audio/puerto'; S.mkdir(parents=True, exist_ok=True); SR = 32000; g = np.random.default_rng(1934)
def guarda(n, x, kb=56, lufs=-19):
    w = pathlib.Path('/tmp') / f'{n}.wav'; sf.write(w, np.clip(x / max(1e-9, np.abs(x).max()) * .85, -1, 1), SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(w), '-af', f'loudnorm=I={lufs}:TP=-1.5', '-ar', '32000', '-b:a', f'{kb}k', str(S / f'{n}.mp3')], check=True); print(n, round(len(x) / SR, 1), 's', (S / f'{n}.mp3').stat().st_size // 1024, 'KB')
paso = lambda x, f, t='low', o=2: sosfilt(butter(o, f, t, fs=SR, output='sos'), x)

def olas(seg=26, cruce=2):
    n = (seg + cruce) * SR; t = np.arange(n) / SR; r = g.normal(size=(n, 2)); rosa = np.stack([lfilter([.049922, -.095993, .050612, -.004408], [1, -2.494956, 2.017265, -.522189], r[:, c]) for c in (0, 1)], 1); sal = paso(rosa[:, 0], 260)[:, None] * 1.3 * np.ones((1, 2))
    for ini, dur, fuerza, pan in [(0, 8.5, 1, .4), (6.2, 9, .8, .65), (13.4, 8.6, 1.1, .3), (20, 8, .85, .55)]:
        u = (t - ini) / dur; e = np.where((u > 0) & (u < 1), np.sin(np.pi * np.clip(u, 0, 1) ** .62) ** 2.2, 0); br = np.where((u > .25) & (u < 1), np.clip((u - .25) / .12, 0, 1) * np.exp(-np.clip(u - .37, 0, 1) * 4.6), 0)
        for c, p in ((0, 1 - pan), (1, pan)): sal[:, c] += fuerza * (paso(rosa[:, c], [180, 1300], 'band') * e * 2.4 + paso(r[:, c], [1400, 7200], 'band') * br * .11) * (.55 + p)
    k = cruce * SR; f = np.linspace(0, 1, k)[:, None]; y = sal[k:].copy(); y[-k:] = y[-k:] * (1 - f) + sal[:k] * f; return y  # cierre sin salto para repetir

def cuerda(m, dur, br=.5, am=.996, gan=1):
    f = 440 * 2 ** ((m - 69) / 12); n = int(dur * SR); P = SR / f; N = int(P - .5); ex = np.zeros(n); b = g.uniform(-1, 1, N); b = lfilter([br], [1, -(1 - br)], b); ex[:N] = b - b.mean(); fr = P - .5 - N
    a = np.zeros(N + 3); a[0] = 1; h = np.convolve([1 - fr, fr], [.5, .5]) * am; a[N:N + 3] -= h; y = lfilter([1], a, ex); c = min(n, int(.02 * SR)); y[-c:] *= np.linspace(1, 0, c); return y * gan
A = [[(78, 2), (81, 1), (78, 2), (74, 1)], [(76, 1), (78, 1), (79, 1), (78, 3)], [(76, 2), (79, 1), (76, 2), (73, 1)], [(74, 1), (76, 1), (78, 1), (76, 3)], [(76, 2), (79, 1), (76, 2), (73, 1)], [(69, 1), (71, 1), (73, 1), (76, 3)], [(74, 2), (78, 1), (76, 1), (74, 1), (73, 1)], [(74, 3), (0, 3)]]
B = [[(79, 1), (78, 1), (79, 1), (83, 3)], [(81, 2), (79, 1), (78, 2), (76, 1)], [(78, 1), (76, 1), (78, 1), (81, 3)], [(78, 2), (76, 1), (74, 3)], [(73, 1), (74, 1), (76, 1), (79, 2), (78, 1)], [(76, 2), (74, 1), (73, 2), (69, 1)], [(74, 1), (73, 1), (74, 1), (78, 1), (76, 1), (73, 1)], [(74, 3), (0, 3)]]
AC = dict(D=(38, 45, [50, 57, 62, 66, 69]), A=(33, 40, [52, 57, 61, 67, 69]), G=(43, 38, [55, 59, 62, 67, 71])); CA, CB = 'DDAAAADD', 'GGDDAADD'; ESC = [62, 64, 66, 67, 69, 71, 73, 74, 76, 78, 79, 81, 83]
def chilena(oc=.172):
    forma = [(A, CA, 0), (A, CA, 1), (B, CB, 0), (B, CB, 1), (A, CA, 1)]; n = int((len(forma) * 48 * oc + 1.8) * SR); L = np.zeros(n); R = np.zeros(n)
    def pon(x, t, p, v): i = int(max(0, t + g.normal(0, .004)) * SR); x = x[:n - i]; L[i:i + len(x)] += x * v * (1 - p) ** .5; R[i:i + len(x)] += x * v * p ** .5
    c0 = 0
    for mel, ac, dos in forma:
        for k in range(8):
            t = (c0 + k * 6) * oc; q = 0
            for m, d in mel[k]:
                if m:
                    pon(cuerda(m, d * oc + .5, .62, .9965), t + q * oc, .38, .95 if q in (0, 3) else .8)
                    if dos: pon(cuerda(ESC[ESC.index(m) - 2] if m in ESC and ESC.index(m) > 1 else m - 3, d * oc + .4, .55, .996), t + q * oc + .006, .3, .55)
                q += d
            b, q5, ch = AC[ac[k]]
            for z, m in ((0, b), (2, q5), (4, b + (12 if b < 36 else 0))): pon(cuerda(m, .55, .3, .994), t + z * oc, .5, 1.15)  # bajo a tres contra la melodía a dos
            for z, v, ap in ((1, .3, 0), (2, .2, 0), (3, .36, 1), (4, .3, 0), (5, .22, 0)):
                for w, m in enumerate(ch if z % 2 else ch[::-1]): pon(cuerda(m, .1 if ap else .3, .5, .985 if ap else .993), t + z * oc + w * .006, .68, v)
            for z, v, f in ((0, .5, 95), (3, .3, 330), (4, .42, 330)):  # tapeo sobre la caja
                h = int(.11 * SR); u = np.arange(h) / SR; pon((np.sin(2 * np.pi * f * u) * np.exp(-u * 46) + g.normal(size=h) * np.exp(-u * 120) * .35), t + z * oc, .55, v)
        c0 += 48
    y = np.stack([L, R], 1); eco = np.zeros_like(y)
    for d, v in ((.031, .22), (.047, .17), (.071, .12), (.103, .08)): i = int(d * SR); eco[i:] += y[:-i, ::-1] * v
    y = y + eco; return np.stack([paso(paso(y[:, c], 70, 'high'), 9000) for c in (0, 1)], 1)

PREGON = dict(coco=('em_alex', '¡Cocos! ¡Cocos helados! ¡Lleve su coco con chile y limón!', .92), ceviche=('ef_dora', '¡Ceviche fresco! ¡Ostiones en su concha! ¡Pásele, pásele!', .95), tamarindo=('em_santa', '¡Tamarindos! ¡De dulce, de sal y de chile! ¡Lléveselos de Acapulco!', .95), lancha=('em_alex', '¡La lancha a La Roqueta! ¡Ya sale, ya sale! ¡Súbale!', .98))
if __name__ == '__main__':
    guarda('olas', olas(), 56, -24); guarda('chilena', chilena(), 64, -19)
    if len(sys.argv) > 1:
        from kokoro_onnx import Kokoro; M = pathlib.Path(sys.argv[1]); k = Kokoro(str(M / 'kokoro-v1.0.onnx'), str(M / 'voices-v1.0.bin'))
        for n, (v, tx, ve) in PREGON.items():
            P = [];
            for fr in tx.split('! '):
                s, r = k.create(fr.rstrip('!') + '!', voice=v, lang='es-419', speed=ve); s = np.interp(np.arange(0, len(s), r / SR), np.arange(len(s)), s); P += [s, np.zeros(int(SR * .28))]
            x = np.concatenate(P); e = np.zeros(len(x) + SR // 2); e[:len(x)] = x
            for d, w in ((.09, .16), (.17, .1), (.29, .06)): i = int(d * SR); e[i:i + len(x)] += x * w  # calle abierta
            guarda('pregon-' + n, e, 48, -18)
