"""Contact sheets of the drawn maths models, one per family (QA, pictures2, Nov 2026).

    python3 model_sheet.py list                      # helper -> number of pictures in real lessons, by family
    python3 model_sheet.py html OUTDIR [fam ...]     # OUTDIR/<fam>.html: a sample of real lesson uses, PK to G5
    python3 model_sheet.py dump OUT.json             # every tagged picture (fam, helper, lesson, grade, svg)

Every drawing helper in defs/_*.py and svg.py is wrapped (here only, never in a build) so the picture it returns
carries data-fam="module.helper" on its outer <svg>; the outermost helper wins. Then lessons.py is loaded as usual
(arrow and clip fixes included) and every picture in every lesson is sorted into a family by its helper's name.
Shoot the html with shoot_sheets.js."""
import functools, importlib, json, os, random, re, sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)

FAMS = [  # (family, helper-name pattern); first match wins
    ('clocks', r'clock'),
    ('placevalue', r'pvchart|pv_chart|hto_chart'),
    ('money', r'coin|note|money|cash|purse|price|wallet'),
    ('thermometers', r'therm|temp'),
    ('rulers', r'ruler|measure_line|tape_measure|cm_|length'),
    ('scales', r'scale|balance|weigh|mass|kg|pitcher|beaker|capacity|cylinder|volume'),
    ('graphs', r'graph|chart(?!_pv)|pict|tally|dbar|bars?_?chart|line_g|table_bar|pgraph|pic_'),
    ('placevalue', r'pv|place|gattegno|hto|column'),
    ('base10', r'base10|base_10|b10|rod|flat|dienes|cubes?\b|stick|bundle|pack|unifix|tower'),
    ('tenframes', r'ten_?frame|tfn|frames?\b|frames?_|tf\b|tf_|five_?frame|rekenrek'),
    ('fractions', r'frac|fbar|wall|pie|half|halves|quarter|third|tenth|hundredth|decimal|grid100|hgrid|percent'),
    ('numberlines', r'number_?line|trk|nline|\bnl|_nl|nl_|track|jump|round_line|hop|scale_line|line_'),
    ('barmodels', r'bar|tape|strip|part_whole|cherry|pw\b|pw_'),
    ('arrays', r'array|dot_|dots|grid|rows|groups|equal'),
    ('shapes', r'shape|poly|tri|square|rect|circle|hexa|penta|angle|net|prism|cube3|solid|sym|line_sym|turn|rotat|tile|area|perim'),
]


def family(name):
    n = name.split('.')[-1].lower()
    for f, p in FAMS:
        if re.search(p, n):
            return f
    return 'other'


_SVG0 = re.compile(r'<svg\b')


def _tag(s, name):
    m = _SVG0.search(s)
    if not m or s[:m.start()].strip():                   # only a string that IS a picture
        return s
    end = s.index('>', m.start())
    head = re.sub(r'\sdata-fam="[^"]*"', '', s[m.start():end])
    return head + f' data-fam="{name}"' + s[end:]


_DONE = {}


def _wrap_mod(m):
    for k, v in list(vars(m).items()):
        if not callable(v) or not hasattr(v, '__code__') or k.startswith('__'):
            continue
        if v in _DONE:
            if _DONE[v] is not v:
                setattr(m, k, _DONE[v])
            continue
        name = f'{v.__module__.split(".")[-1]}.{v.__name__}'
        if v.__name__ in ('_svg', 'svgw', 'svg'):           # the plain picture frame every helper ends with
            continue

        def w(*a, __f=v, __n=name, **kw):
            r = __f(*a, **kw)
            if any(isinstance(x, str) and '<svg' in x for x in a):     # a wrapper of a picture (nc, W, frame...)
                return r
            return _tag(r, __n) if isinstance(r, str) and '<svg' in r[:200] else r
        w = functools.wraps(v)(w)
        _DONE[v] = w; _DONE[w] = w
        setattr(m, k, w)


def _wrap_all():
    """wrap helpers as they are imported: an import hook wraps svg and defs._* (what exists so far) every time
    something imports from them, so a lesson file binds the wrapped helpers"""
    import builtins
    real = builtins.__import__

    def imp(name, g=None, l=None, fromlist=(), level=0):
        r = real(name, g, l, fromlist, level)
        for n in [name] + [f'{name}.{x}' for x in (fromlist or ()) if isinstance(x, str)]:
            if n == 'svg' or n.startswith('defs._'):
                m = sys.modules.get(n)
                if m is not None:
                    _wrap_mod(m)
        return r
    builtins.__import__ = imp


def _svgs(s):
    """each top-level <svg ...>...</svg> carrying data-fam in a string"""
    out, i = [], 0
    while True:
        j = s.find('<svg', i)
        if j < 0:
            return out
        depth, k = 0, j
        for t in re.finditer(r'<svg\b|</svg>', s[j:]):
            depth += 1 if t.group() != '</svg>' else -1
            if depth == 0:
                k = j + t.end(); break
        else:
            return out
        piece = s[j:k]
        m = re.match(r'<svg[^>]*\sdata-fam="([^"]+)"', piece)
        if m:
            out.append((m.group(1), piece))
        i = k


def collect():
    _wrap_all()
    import lessons
    G = {'PK4': 'PK', 'Kindergarten': 'K'}
    rows = []
    for L in lessons.LESSONS:
        seen = set()

        def walk(o, where):
            if isinstance(o, str):
                if '<svg' in o:
                    for name, sv in _svgs(o):
                        if sv in seen:
                            continue
                        seen.add(sv)
                        rows.append(dict(fam=family(name), helper=name, slug=L.get('slug') or L['id'], id=L['id'],
                                         grade=G.get(L['grade'], L['grade'].replace('Grade ', 'G')), where=where, svg=sv))
            elif isinstance(o, dict):
                for k, v in o.items():
                    walk(v, where + '.' + str(k) if len(where) < 40 else where)
            elif isinstance(o, (list, tuple)):
                for i, v in enumerate(o):
                    walk(v, where + f'[{i}]' if len(where) < 40 else where)
        walk(L, '')
    return rows


GORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']


def sample(rows, fam, n=48, seed=7):
    """up to n pictures: every helper of the family at least once, then spread over the grades"""
    rs = [r for r in rows if r['fam'] == fam]
    rnd = random.Random(seed)
    by = {}
    for r in rs:
        by.setdefault(r['helper'], []).append(r)
    pick = []
    for h in sorted(by, key=lambda h: -len(by[h])):
        g = {}
        for r in by[h]:
            g.setdefault(r['grade'], []).append(r)
        for gr in GORDER:
            if gr in g and len(pick) < n * 3:
                pick.append(rnd.choice(g[gr]))
    rnd.shuffle(pick)
    # keep at most 4 per helper unless the family has few helpers
    cap = max(4, n // max(1, len(by)))
    cnt, out = {}, []
    for r in pick:
        if cnt.get(r['helper'], 0) < cap:
            out.append(r); cnt[r['helper']] = cnt.get(r['helper'], 0) + 1
    out.sort(key=lambda r: (GORDER.index(r['grade']) if r['grade'] in GORDER else 9, r['helper']))
    return out[:n]


def _fit(sv, W=250, H=190):
    """the picture at the size it fits the cell, its proportions kept (style width / height in px)"""
    m = re.match(r'<svg[^>]*>', sv).group()
    vb = re.search(r'viewBox="([^"]+)"', m)
    try:
        w, h = (float(x) for x in vb.group(1).replace(',', ' ').split()[2:4])
    except Exception:
        return sv
    k = min(W / w, H / h)
    return sv.replace('<svg', f'<svg style="width:{w * k:.0f}px;height:{h * k:.0f}px"', 1)


def page(fam, picks, title=''):
    cells = ''.join(f'<figure><div class="p">{_fit(r["svg"])}</div><figcaption><b>{r["grade"]}</b> {r["helper"]}<br>'
                    f'{r["slug"][:42]}</figcaption></figure>' for r in picks)
    return f'''<!doctype html><meta charset="utf-8"><title>{fam}</title><style>
@font-face{{font-family:Andika;src:url(file://{B}/fonts/andika-latin-400-normal.woff)}}@font-face{{font-family:Andika;font-weight:700;src:url(file://{B}/fonts/andika-latin-700-normal.woff)}}
body{{margin:8px;font:11px sans-serif;background:#fff}} h1{{font-size:16px;margin:4px}}
.g{{display:grid;grid-template-columns:repeat(6,1fr);gap:6px}} figure{{margin:0;border:1px solid #ccc;padding:4px}}
.p{{height:190px;display:flex;align-items:center;justify-content:center}} 
figcaption{{color:#333;line-height:1.2}}</style><h1>{fam} {title}</h1><div class="g">{cells}</div>'''


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
    rows = collect()
    if cmd == 'list':
        c = {}
        for r in rows:
            c.setdefault(r['fam'], {}).setdefault(r['helper'], set()).add(r['slug'])
        for f in c:
            print(f'== {f}: {sum(len(v) for v in c[f].values())} lesson uses, {len(c[f])} helpers')
            print('   ' + ', '.join(f'{h} {len(v)}' for h, v in sorted(c[f].items(), key=lambda x: -len(x[1]))))
    elif cmd == 'dump':
        json.dump(rows, open(sys.argv[2], 'w'))
    elif cmd == 'html':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        fams = sys.argv[3:] or sorted({r['fam'] for r in rows})
        for f in fams:
            open(os.path.join(out, f + '.html'), 'w').write(page(f, sample(rows, f), os.environ.get('TITLE', '')))
            print(f, len(sample(rows, f)))
