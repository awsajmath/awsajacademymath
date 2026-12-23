"""Lesson titles to US spelling (Tim, 4 Dec): "Recognise a half" -> "Recognize a half", "Conceptual subitising" ->
"Conceptual subitizing". Run once from the repo root:  python3 lessons/_kit/us_titles.py [--apply]

What it changes in index.html (the home app):
  - the visible titles in the __data block: PACING (name, n), CURRICULUM (title), CCSSMAP (t), PACING ev;
  - CUSTOM_LESSONS: each title, and each key rebuilt with the new clNorm (keys are the US form: "G1|recognize a half");
  - RESOURCES (n, u, b.t) and WORKSHEETS (m) keys: the resNorm form, now US ("recognizeahalf");
  - the lookups: clNorm and resNorm map both spellings to the US form (usSp), so a UK title in any old data still finds
    its lesson; qrOld maps both to its UK table keys (ukSp). trkSlug is unchanged: no saved tracker key holds a renamed
    title (every renamed pacing row has a block and step, so its key is "G|block|step"), so saved progress keeps its key.
Folder names, slugs and URLs stay as they are."""
import base64, gzip, json, re, sys

TITLE_US = [('recognise', 'recognize'), ('recognised', 'recognized'), ('recognises', 'recognizes'), ('recognising', 'recognizing'),
            ('subitise', 'subitize'), ('subitising', 'subitizing'), ('subitised', 'subitized'), ('visualise', 'visualize'),
            ('visualising', 'visualizing'), ('centimetre', 'centimeter'), ('centimetres', 'centimeters'), ('millimetre', 'millimeter'),
            ('millimetres', 'millimeters'), ('kilometre', 'kilometer'), ('kilometres', 'kilometers'), ('metre', 'meter'),
            ('metres', 'meters'), ('litre', 'liter'), ('litres', 'liters'), ('millilitre', 'milliliter'), ('millilitres', 'milliliters')]
_TU = dict(TITLE_US)
_TRX = re.compile(r'(?<![A-Za-z])(' + '|'.join(sorted(_TU, key=len, reverse=True)) + r')(?![A-Za-z])', re.I)


def us_title(t):
    def f(m):
        w = m.group(0); r = _TU[w.lower()]
        return r.upper() if w.isupper() and len(w) > 2 else (r[0].upper() + r[1:] if w[0].isupper() else r)
    return _TRX.sub(f, t)


# the JS spelling helpers (in the patch-managed CL_LOOKUP block, so patch_site_lessons.py keeps them) and their Python twins
FAM = 'recogn|unit|subit|visual|organ|categor|memor|summar|general|emphas|prior'
JS_SP = ('function usSp(s){return String(s).replace(/\\b(' + FAM + ')is(e|es|ed|ing|ation)\\b/gi,"$1iz$2")'
         '.replace(/\\b(centi|milli|kilo|)(met|lit)re(s?)\\b/gi,"$1$2er$3").replace(/\\bcolour/gi,"color");}'
         'function ukSp(s){return String(s).replace(/\\b(' + FAM + ')iz(e|es|ed|ing|ation)\\b/gi,"$1is$2");}')


def us_sp(s):
    s = re.sub(r'\b(' + FAM + r')is(e|es|ed|ing|ation)\b', r'\1iz\2', s, flags=re.I)
    s = re.sub(r'\b(centi|milli|kilo|)(met|lit)re(s?)\b', r'\1\2er\3', s, flags=re.I)
    return re.sub(r'\bcolour', 'color', s, flags=re.I)


def cl_norm(t):  # = clNorm in index.html
    t = re.sub(r'(\d)\s*-\s*d\b', r'\1d', (t or '').lower()).replace('&', ' and ')
    return us_sp(re.sub(r'[^a-z0-9]+', ' ', t).strip())


OLD_CLNORM = '.trim().replace(/([a-z])iz(e|es|ed|ing)\\b/g,"$1is$2");'
NEW_CLNORM = '.trim().replace(/ +/g," ");return usSp(x);};'
SQ = [(re.compile(r'(' + FAM + r')is(e|es|ed|ing|ation)'), r'\1iz\2'), (re.compile(r'(centi|milli|kilo|)(met|lit)re(s?)'), r'\1\2er\3'),
      (re.compile(r'colour'), 'color')]


def rekey_sq(k):  # a resNorm key ("recogniseahalf") to its US form
    for rx, rep in SQ: k = rx.sub(rep, k)
    return k


def main(apply):
    p = 'index.html'
    s = open(p, encoding='utf-8', newline='').read()
    n = {}
    # ---- __data ----
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    cnt = [0]

    def ren(o, field_ok):
        if isinstance(o, dict):
            for k in list(o):
                v = o[k]
                if isinstance(v, str) and field_ok(k):
                    nv = us_title(v)
                    if nv != v: o[k] = nv; cnt[0] += 1
                else: ren(v, field_ok)
        elif isinstance(o, list):
            for i, v in enumerate(o): ren(v, field_ok)
    ren(D['PACING'], lambda k: k in ('name', 'n', 'ev')); n['PACING'] = cnt[0]; cnt[0] = 0
    ren(D['CURRICULUM'], lambda k: k == 'title'); n['CURRICULUM'] = cnt[0]; cnt[0] = 0
    ren(D['CCSSMAP'], lambda k: k == 't'); n['CCSSMAP'] = cnt[0]; cnt[0] = 0
    rk = 0
    for g, gd in D['RESOURCES'].items():
        for part in ('n', 'u'):
            if part in gd:
                new = {}
                for k, v in gd[part].items():
                    nk = rekey_sq(k); rk += nk != k
                    assert nk not in new, (g, part, nk)
                    new[nk] = v
                gd[part] = new
        for b in (gd.get('b') or {}).values():
            if isinstance(b, dict) and isinstance(b.get('t'), dict):
                new = {}
                for k, v in b['t'].items():
                    nk = rekey_sq(k); rk += nk != k; assert nk not in new; new[nk] = v
                b['t'] = new
    n['RESOURCES keys'] = rk
    new, rk = {}, 0
    for k, v in D['WORKSHEETS']['m'].items():
        nk = '|'.join(rekey_sq(x) for x in k.split('|')); rk += nk != k; assert nk not in new, nk; new[nk] = v
    D['WORKSHEETS']['m'] = new; n['WORKSHEETS keys'] = rk
    enc = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), mtime=0)).decode()
    s = s[:m.start(2)] + enc + s[m.end(2):]
    # ---- CUSTOM_LESSONS: titles and keys ----
    A = '/*CUSTOM_LESSONS*/'; i = s.index(A) + len(A); j = s.index('/*END_CUSTOM_LESSONS*/', i)
    CL = json.loads(s[i:j]); out = {}; t_n = 0
    for k, v in CL.items():
        g = k.split('|')[0]
        for e in [v] + v.get('alts', []):
            nt = us_title(e['title']); t_n += nt != e['title']; e['title'] = nt
        nk = g + '|' + cl_norm(v['title'])
        assert nk not in out, nk
        out[nk] = v
    n['CUSTOM_LESSONS titles'] = t_n; n['CUSTOM_LESSONS keys changed'] = sum(1 for a, b in zip(CL, out) if a != b)
    s = s[:i] + json.dumps(out, ensure_ascii=False) + s[j:]
    # ---- lookups ----
    a = s.index('/*CL_LOOKUP*/')
    old = s[a:s.index('const clTail=', a)]
    if 'function usSp(' not in old:
        assert OLD_CLNORM in old, 'clNorm changed'
        newc = old.replace('/*CL_LOOKUP*/const clNorm=t=>(t||"")', '/*CL_LOOKUP*/' + JS_SP + 'const clNorm=t=>{const x=(t||"")', 1).replace(OLD_CLNORM, NEW_CLNORM, 1)
        s = s.replace(old, newc, 1)
    R0 = 'const resNorm=s=>qrOld(s||"").replace(/\\s*\\((?:US|UK)[^)]*\\)\\s*$/,"").toLowerCase().replace(/[^a-z0-9]/g,"");'
    R1 = 'const resNorm=s=>usSp(qrOld(s||"").replace(/\\s*\\((?:US|UK)[^)]*\\)\\s*$/,"").toLowerCase()).replace(/[^a-z0-9]/g,"");'
    if R1 not in s: assert s.count(R0) == 1; s = s.replace(R0, R1)
    Q0 = 'function qrOld(s){const k=String(s||"").toLowerCase().replace(/[^a-z0-9]/g,"");'
    Q1 = 'function qrOld(s){const k=ukSp(String(s||"").toLowerCase()).replace(/[^a-z0-9]/g,"");'
    if Q1 not in s: assert s.count(Q0) == 1; s = s.replace(Q0, Q1)
    print(n)
    if apply: open(p, 'w', encoding='utf-8', newline='').write(s)




# ---- every other file: the UK-spelled titles (and only them) to US spelling ---------------------------------------
UK_TITLES = ['Conceptual subitising', 'Conceptual subitising to 10', 'Conceptual subitising to 5', 'Cubic centimetres',
             'Equivalent capacities and volumes (litres and millilitres)', 'Equivalent lengths (centimetres and millimetres)',
             'Equivalent lengths (kilometres and metres)', 'Equivalent lengths (metres and centimetres)', 'Kilograms and kilometres',
             'Measure capacity and volume in litres and millilitres', 'Measure capacity and volume in millilitres',
             'Measure in kilometres and metres', 'Measure in litres', 'Measure in millilitres', 'Measure length in centimetres',
             'Miles and kilometres', 'Millimetres and millilitres', 'Recognise 2D and 3D shapes', 'Recognise a half',
             'Recognise a half of a quantity', 'Recognise a half of an object or a shape', 'Recognise a quarter',
             'Recognise a quarter of a quantity', 'Recognise a quarter of an object or a shape', 'Recognise a third',
             'Recognise and describe 2-D shapes', 'Recognise and describe 2D shapes', 'Recognise and describe 3-D shapes',
             'Recognise and describe 3D shapes', 'Recognise and name 2-D shapes', 'Recognise and name 2D shapes',
             'Recognise and name 3-D shapes', 'Recognise and name 3D shapes', 'Recognise coins', 'Recognise coins (dirhams)',
             'Recognise equal groups', 'Recognise equivalent fractions', 'Recognise notes', 'Recognise notes (QR riyals)',
             'Recognise numbers as words', 'Recognise tens and ones', 'Recognise the equivalence of a half and two quarters',
             'Recognise three quarters', 'Recognise three-quarters', 'Subitise 0 to 5', 'Subitise 1, 2 and 3', 'Subitise 4 and 5',
             'Visualise from different positions', 'Visualise, build and map']
_L, _R = r'(?<![\w/.$\-])', r'(?![\w/$\-]|\.(?:html|js|json|pdf|png|py|css)\b)'
TITLE_RX = re.compile(_L + '(' + '|'.join(re.escape(t) for t in sorted(UK_TITLES, key=len, reverse=True)) + ')' + _R, re.I)
# generator data (not site pages) that names lessons by title
DATA = ['lessons/_kit/enrich_review.json', 'lessons/_kit/schedule.json', 'lessons/_kit/tests/strand_items.json',
        'lessons/_kit/tests/strand_items_sheet.json', 'lessons/_kit/handoff/scripts/pacing.json',
        'lessons/_kit/handoff/tools/assign.json', 'lessons/_kit/handoff/tools/lesson_tools.json',
        'lessons/_kit/handoff/team/tests/unit_map.json', 'lessons/_kit/handoff/team/tests/coverage.json']
# Python generators: only the lines that set a title or the guide source shown under Guide D (comments keep the old names)
PY_LINE = re.compile(r'^\s*(?:title\s*=|L\["guide_src"\]|[A-Z]\w*\["guide_src"\]|dict\(id=)')


def files():
    import subprocess
    ls = subprocess.run(['git', 'ls-files', 'lessons'], capture_output=True, text=True).stdout.split('\n')
    site = [p for p in ls if p.endswith(('.html', '.js', '.json', '.mjs')) and not p.startswith(('lessons/_kit/', 'lessons/tests/strand-measurement/', 'lessons/player/vendor/'))
            and p != 'lessons/index.json']
    strands = [p for p in ls if p.startswith('lessons/_kit/strands/') and p.endswith('.json')]
    py = [p for p in ls if p.endswith('.py') and (p.startswith('lessons/_kit/defs/') or p.startswith('lessons/_kit/tests/defs/') or p == 'lessons/_kit/lessons.py')]
    return site + strands + DATA, py


def files_pass(apply):
    text, py = files()
    n, changed = 0, []
    for p in text + py:
        try: s = open(p, encoding='utf-8', newline='').read()
        except (FileNotFoundError, UnicodeDecodeError): continue
        if p.endswith('.py'):
            lines = s.split('\n')
            for i, ln in enumerate(lines):
                if PY_LINE.match(ln): lines[i] = TITLE_RX.sub(lambda m: us_title(m.group(0)), ln)
            new = '\n'.join(lines)
        else:
            new = TITLE_RX.sub(lambda m: us_title(m.group(0)), s)
        if new != s:
            k = len(TITLE_RX.findall(s)) - len(TITLE_RX.findall(new)); n += k; changed.append((p, k))
            if p.endswith('.json'): json.loads(new)
            if apply: open(p, 'w', encoding='utf-8', newline='').write(new)
    return n, changed


if __name__ == '__main__' and '--files' in sys.argv:
    n, ch = files_pass('--apply' in sys.argv)
    print(n, 'titles in', len(ch), 'files')
    for p, k in ch: print(f'  {k:4d}  {p}')


if __name__ == '__main__' and '--files' not in sys.argv:
    main('--apply' in sys.argv)
