"""L8 pacing choice 4 (Tim 13 Dec): Count sides / Count vertices on 2D shapes are taught in K Geometry and recoded
1.G.A.1 -> K.G.B.4 (K.G.B.4 names "number of sides and vertices"). Patches the pacing blob (c on K rows), CCSSMAP,
lessons/index.json and pacing.json. Idempotent. The lessons' printed grade/code is the relabel job (RELABEL_LIST.md)."""
import base64, gzip, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RECODE = {'Count sides on 2D shapes': 'K.G.B.4', 'Count vertices on 2D shapes': 'K.G.B.4'}
SLUGS = {'g1-count-sides-on-2d-shapes', 'g1-count-vertices-on-2d-shapes'}
def fix_rows(P, log, where):
    for g, G in P['grades'].items():
        if g != 'K': continue
        for w in G['weeks']:
            for pace, t in w['t'].items():
                for st in t.get('st', []):
                    if st.get('n') in RECODE and st.get('c') != [RECODE[st['n']]]:
                        st['c'] = [RECODE[st['n']]]; log.append(f'{where} K {w["wk"]} {pace}: {st["n"]} -> K.G.B.4')
log = []
p = os.path.join(ROOT, 'index.html'); s = open(p, encoding='utf-8').read()
m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
fix_rows(D['PACING'], log, 'site')
M = D.get('CCSSMAP')
def walk(x):
    if isinstance(x, dict):
        for k, v in list(x.items()):
            if isinstance(v, str) and v in RECODE and isinstance(x.get('c'), (list, str)): pass
            walk(v)
    elif isinstance(x, list):
        for v in x: walk(v)
if log:
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    s = s[:m.start(2)] + blob + s[m.end(2):]; open(p, 'w', encoding='utf-8').write(s)
pj = os.path.join(ROOT, 'lessons/_kit/handoff/scripts/pacing.json')
if os.path.exists(pj):
    P = json.load(open(pj, encoding='utf-8')); n0 = len(log)
    if 'grades' in P: fix_rows(P, log, 'pacing.json')
    if len(log) > n0: open(pj, 'w', encoding='utf-8').write(json.dumps(P, ensure_ascii=False))
ix = os.path.join(ROOT, 'lessons/index.json'); I = json.load(open(ix, encoding='utf-8')); ch = False
for l in I['lessons']:
    if l.get('path', '').strip('/').split('/')[-1] in SLUGS and l.get('ccss') != 'K.G.B.4':
        l['ccss'] = 'K.G.B.4'; ch = True; log.append('index.json ' + l['id'])
if ch: open(ix, 'w', encoding='utf-8').write(json.dumps(I, ensure_ascii=False, indent=1) + '\n')
print('\n'.join(log) or 'no change')
