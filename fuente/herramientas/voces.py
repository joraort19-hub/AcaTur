"""Graba las audioguías con Kokoro (Apache 2.0). Uso: python3 voces.py CARPETA_CON_EL_MODELO  → fuente/audio/IDIOMA/ID.mp3 e indice.json"""
import json, pathlib, re, subprocess, sys, hashlib
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
F = pathlib.Path(__file__).parent.parent; sys.path.insert(0, str(F / 'datos')); from guiones import G
M = pathlib.Path(sys.argv[1]); k = Kokoro(str(M / 'kokoro-v1.0.onnx'), str(M / 'voices-v1.0.bin')); S = F / 'audio'; T = M / 'tmp'; T.mkdir(exist_ok=True)
VOZ = dict(es=('ef_dora', 'es', .94), en=('af_heart', 'en-us', .95), fr=('ff_siwis', 'fr-fr', .95), it=('if_sara', 'it', .95), zh=('zf_xiaoxiao', None, .95)); g2p = None
for n, i in enumerate(VOZ):
    for ident, txt in G.items():
        m = S / i / f'{ident}.mp3'; h = hashlib.sha1((txt[n] + str(VOZ[i])).encode()).hexdigest()[:10]; mk = T / f'{i}-{ident}.txt'
        if m.exists() and mk.exists() and json.loads(mk.read_text())['h'] == h: continue
        v, l, ve = VOZ[i]; P = []; marcas = []; t = 0; fr = [x for x in re.split(r'(?<=[.!?。？！])\s*(?=\S)', txt[n]) if x]
        for x in fr:
            if i == 'zh':
                if g2p is None: from misaki import zh; g2p = zh.ZHG2P()
                p = g2p(x); p = p[0] if isinstance(p, tuple) else p; s, r = k.create(p, voice=v, speed=ve, is_phonemes=True)
            else: s, r = k.create(x, voice=v, lang=l, speed=ve)
            marcas.append(round(t, 1)); P += [s, np.zeros(int(r * .38), dtype=s.dtype)]; t += len(s) / r + .38
        m.parent.mkdir(parents=True, exist_ok=True); w = T / 'a.wav'; sf.write(w, np.concatenate(P), r)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(w), '-af', 'loudnorm=I=-17:TP=-1.5', '-ac', '1', '-ar', '24000', '-b:a', '40k', str(m)], check=True)
        mk.write_text(json.dumps(dict(h=h, seg=round(t), marcas=marcas, frases=fr), ensure_ascii=False)); print(i, ident, round(t), flush=True)
I = {i: {x: {**{a: b for a, b in json.loads((T / f'{i}-{x}.txt').read_text()).items() if a != 'h'}, 'kb': (S / i / f'{x}.mp3').stat().st_size // 1024} for x in G} for i in VOZ}
(S / 'indice.json').write_text(json.dumps(I, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
