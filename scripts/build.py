"""Gabungkan data/cases.json ke src/template.html -> dist/index.html.
Level dan tindakan dihitung ulang dari skor, jadi cukup edit h/b/r/al di cases.json."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
cases = json.loads((root/'data/cases.json').read_text(encoding='utf-8'))
for i, c in enumerate(cases, 1):
    c['id'] = i
    c['lvl'] = max(c['h'], c['b'], c['r'])
    c['verdict'] = 'Pegang' if c['lvl'] == c['al'] else ('Delegasikan' if c['lvl'] < c['al'] else 'Eskalasikan')
(root/'data/cases.json').write_text(json.dumps(cases, ensure_ascii=False, indent=1), encoding='utf-8')
html = (root/'src/template.html').read_text(encoding='utf-8').replace('/*__DATA__*/[]', json.dumps(cases, ensure_ascii=False))
(root/'dist').mkdir(exist_ok=True)
(root/'dist/index.html').write_text(html, encoding='utf-8')
print(f'{len(cases)} kasus -> dist/index.html')
