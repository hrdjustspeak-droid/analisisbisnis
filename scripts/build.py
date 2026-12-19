"""Gabungkan data/cases.json dan data/frameworks.json ke src/template.html -> dist/index.html.
Level dan tindakan dihitung ulang dari skor, jadi cukup edit h/b/r/al di cases.json."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
cases = json.loads((root/'data/cases.json').read_text(encoding='utf-8'))
for i, c in enumerate(cases, 1):
    c['id'] = i
    c['lvl'] = max(c['h'], c['b'], c['r'])
    c['verdict'] = 'Pegang' if c['lvl'] == c['al'] else ('Delegasikan' if c['lvl'] < c['al'] else 'Eskalasikan')
(root/'data/cases.json').write_text(json.dumps(cases, ensure_ascii=False, indent=1), encoding='utf-8')
fw = json.loads((root/'data/frameworks.json').read_text(encoding='utf-8'))
ids = {c['id'] for c in cases}
fwlv = {c['id']: [c['lvl']] for c in fw['cards']}
fwlv.update({t['id']: t['lvls'] for t in fw['topics']})
for c in cases:
    assert 'jx' not in c or (isinstance(c['jx'], list) and len(c['jx']) == 3), f"kasus #{c['id']}: jx harus berisi 3 penjelasan"
    if 'fw' in c:
        assert c['fw'] in fwlv, f"kasus #{c['id']}: framework {c['fw']} tidak ada"
        assert max(c['h'], c['b'], c['r']) in fwlv[c['fw']], f"kasus #{c['id']}: framework {c['fw']} tidak untuk level kasus ini"
for c in fw['cards'] + fw['topics']:
    assert c['case'] in ids, f"framework {c['id']}: kasus #{c['case']} tidak ada"
html = (root/'src/template.html').read_text(encoding='utf-8').replace('/*__DATA__*/[]', json.dumps(cases, ensure_ascii=False)).replace('/*__FW__*/{}', json.dumps(fw, ensure_ascii=False))
(root/'dist').mkdir(exist_ok=True)
(root/'dist/index.html').write_text(html, encoding='utf-8')
print(f'{len(cases)} kasus -> dist/index.html')
