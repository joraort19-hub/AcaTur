"""Compara la base nueva con la publicada y escribe el informe que se revisa antes de aprobar. Uso: python3 informe.py ANTES.json DESPUES.json  → Markdown. Sale con error si el cambio es sospechoso."""
import collections, json, sys
n = lambda l: l['n'] if isinstance(l['n'], str) else l['n']['es']; A, B = ({l['id']: l for l in json.load(open(f, encoding='utf8'))['lugares']} for f in sys.argv[1:3])
mas, menos = [B[i] for i in B if i not in A], [A[i] for i in A if i not in B]; mov = [i for i in A if i in B and max(abs(A[i]['lat'] - B[i]['lat']), abs(A[i]['lon'] - B[i]['lon'])) > .003]
C = lambda L: ', '.join(f'{k} {v}' for k, v in collections.Counter(l['cat'] for l in L).most_common()) or 'ninguno'
print(f'## Renovación de la base de lugares\n\nAntes: **{len(A)}**. Ahora: **{len(B)}**.\n\n- Entran {len(mas)}: {C(mas)}\n- Salen {len(menos)}: {C(menos)}\n- Cambian de sitio más de 300 m: {len(mov)}\n')
for t, L in (('Entran', mas), ('Salen', menos)):
    if L: print(f'<details><summary>{t} (hasta 300)</summary>\n\n' + '\n'.join(f"- {n(l).replace('<', '').replace('[', '(')} ({l['cat']})" for l in L[:300]) + '\n</details>\n')
print('Revisa los que salen con nivel confirmado y acepta (Merge) solo si estás de acuerdo. Nada se publica hasta entonces.')
fijos = [i for i in menos if not i.get('osm') or i.get('v') == 3]
if len(B) < len(A) * .85 or fijos: print('\n**Alto:** ' + ('la base baja más de 15 %. ' if len(B) < len(A) * .85 else '') + (f"desaparecen {len(fijos)} fichas o confirmados: " + ', '.join(n(l) for l in fijos[:20]) if fijos else '')); sys.exit(2)
