"""Detector (e): object pictures drawn as a bare primitive shape (a sandwich that is just a triangle).

    cd lessons/_kit && python3 handoff/team/qa/pkset/detect_primitive_pics.py [--json OUT]

Walks every picture helper in defs/_*.py: dispatch functions  f(kind, cx, cy, s, col)  with  `kind == "..."`  branches, and
registries such as _pk_a.MORE ({kind: f(cx, cy, h, col)}). Draws each kind at size 100 and classifies the svg:
  bare  = the picture is ONE filled primitive (polygon with 3-5 points, rect, circle, ellipse) that covers most of the
          drawing, plus at most 2 small marks (each under 12% of the main area) -- it reads as a geometric shape.
Kinds whose name is itself a shape or a maths object (circle, triangle, tile, counter, cube, dot ...) are skipped.
Then lists, per bare kind, the lessons (defs/*.py) that use it and whether the lesson is a geometry lesson (title has a
shape word) -- a bare object picture in a NON-geometry lesson is the defect class to review.
"""
import ast, glob, importlib, inspect, json, math, os, re, sys

KIT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
sys.path.insert(0, KIT)
os.chdir(KIT)

SHAPEY = re.compile(r'^(circle|oval|semi|square|rect|rectangle|triangle|tri_|tri\b|tile|hexagon|pentagon|octagon|kite|rhombus|'
                    r'diamond|star|heart|cube|cuboid|sphere|cone|cylinder|pyramid|prism|counter|dot|ring|bead|block|brick|'
                    r'cell|square_|shape|btn_|button|ball|disc|chip|token|coin|note|bar|strip|rod|line|arrow|blank|box_|frame|'
                    r'shadow_|swatch|pattern|path|hoop|plate|pizza|cookie|orange|wheel|clock|tile_down|flag|hat_trace|sail_trace)',
                    re.I)
GEO_TITLE = re.compile(r'shape|triangle|circle|square|rectangle|2-d|3-d|2d|3d|solid|polygon|side|corner|vertic|symmetr|'
                       r'angle|turn|position|tessel|pattern|half|halves|quarter|fraction|equal parts', re.I)


def _area(tag, a):
    f = lambda k: float(a.get(k, 0) or 0)
    if tag == 'rect': return f('width') * f('height')
    if tag == 'circle': return math.pi * f('r') ** 2
    if tag == 'ellipse': return math.pi * f('rx') * f('ry')
    if tag in ('polygon', 'polyline'):
        pts = [tuple(map(float, p.split(','))) for p in a.get('points', '').split() if ',' in p]
        if len(pts) < 3: return 0
        return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2
    if tag == 'path':                                      # rough: bbox of the numbers in d
        nums = list(map(float, re.findall(r'-?\d+(?:\.\d+)?', a.get('d', ''))))
        xs, ys = nums[0::2], nums[1::2]
        if not xs or not ys: return 0
        return (max(xs) - min(xs)) * (max(ys) - min(ys)) * 0.6
    if tag == 'line': return 0
    return 0


def classify(svg):
    els = []
    for m in re.finditer(r'<(rect|circle|ellipse|polygon|polyline|path|line|text)\b([^>]*)/?>', svg):
        tag, attrs = m.group(1), dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(2)))
        if attrs.get('fill') in ('none',) and tag not in ('line',) and tag != 'path': continue
        els.append((tag, attrs, _area(tag, attrs)))
    if not els: return None
    main = max(els, key=lambda e: e[2])
    if main[2] <= 0: return None
    tag, a, A = main
    prim = tag in ('rect', 'circle', 'ellipse') or (tag == 'polygon' and 3 <= len(a.get('points', '').split()) <= 5)
    others = [e for e in els if e is not main]
    small = all(e[2] < 0.12 * A for e in others)
    if prim and len(others) <= 2 and small:
        npts = len(a.get('points', '').split()) if tag == 'polygon' else 0
        what = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon'}.get(npts, tag)
        # a round object (apple, egg, stone) drawn as a circle with a stem / shine is natural; a POLYGON object (a sandwich
        # that is a triangle) or a bare box/disc with no marks at all reads as a maths shape
        level = 'HIGH' if tag == 'polygon' or not others else 'low'
        return f'{level}: {what} + {len(others)} mark(s)'
    return None


def helpers():
    """yield (module, name, kind, draw) for every picture kind found."""
    seen, fids = set(), set()
    for path in sorted(glob.glob('defs/_*.py')):
        modname = 'defs.' + os.path.basename(path)[:-3]
        src = open(path).read()
        try:
            mod = importlib.import_module(modname)
        except Exception as e:
            print('  skip', modname, type(e).__name__, str(e)[:80], file=sys.stderr); continue
        tree = ast.parse(src)
        for fn in [n for n in tree.body if isinstance(n, ast.FunctionDef)]:
            args = [a.arg for a in fn.args.args]
            if len(args) < 4 or args[0] != 'kind' or args[1:3] != ['cx', 'cy']: continue
            kinds = set()
            for n in ast.walk(fn):
                if isinstance(n, ast.Compare) and isinstance(n.left, ast.Name) and n.left.id == 'kind':
                    for c in n.comparators:
                        if isinstance(c, ast.Constant) and isinstance(c.value, str): kinds.add(c.value)
                        if isinstance(c, (ast.Tuple, ast.List, ast.Set)):
                            kinds |= {e.value for e in c.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)}
            f = getattr(mod, fn.name, None)
            for k in sorted(kinds):
                if (modname, fn.name, k) in seen: continue
                seen.add((modname, fn.name, k))
                yield modname, fn.name, k, (lambda f=f, k=k: f(k, 50, 50, 100, None))
        for vname, val in vars(mod).items():               # registries {kind: f(cx, cy, h, col)}
            if isinstance(val, dict) and val and vname.isupper() and all(callable(v) for v in val.values()):
                if getattr(mod, '__name__') != modname: continue
                for k, f in val.items():
                    if not isinstance(k, str) or (modname, vname, k) in seen or id(f) in fids: continue
                    try:
                        if len(inspect.signature(f).parameters) != 4: continue
                    except Exception: continue
                    seen.add((modname, vname, k)); fids.add(id(f))
                    yield modname, vname, k, (lambda f=f: f(50, 50, 50, None))


def lesson_use():
    """kind -> [(def file, title)] for lesson defs (no leading _) that mention the kind as a string."""
    use = {}
    for path in sorted(glob.glob('defs/[!_]*.py')):
        src = open(path).read()
        t = re.search(r'title="([^"]+)"', src)
        for k in set(re.findall(r'["\']([a-z][a-z0-9_]{2,24})["\']', src)):
            use.setdefault(k, []).append((os.path.basename(path)[:-3], t.group(1) if t else ''))
    return use


def main():
    out, use = [], lesson_use()
    for mod, fn, kind, draw in helpers():
        if SHAPEY.match(kind): continue
        try:
            s = draw()
        except Exception:
            continue
        if not isinstance(s, str) or '<' not in s: continue
        c = classify(s)
        if not c: continue
        ls = use.get(kind, [])
        non = [l for l in ls if not GEO_TITLE.search(l[1])]
        out.append(dict(helper=f'{mod}.{fn}', kind=kind, looks=c, lessons=len(ls), non_geometry=[l[0] for l in non]))
    out.sort(key=lambda r: (not r['looks'].startswith('HIGH'), -len(r['non_geometry']), r['kind']))
    flagged = [r for r in out if r['non_geometry'] and r['looks'].startswith('HIGH')]
    print(f'bare-primitive object pictures: {len(out)} kinds; HIGH (polygon / no marks) used in non-geometry lessons: {len(flagged)} kinds, '
          f'{len({l for r in flagged for l in r["non_geometry"]})} lessons')
    for r in out:
        print(f"  {r['kind']:<16} {r['helper']:<28} {r['looks']:<26} lessons={r['lessons']:<3} non-geo: {', '.join(r['non_geometry'][:6])}"
              + (' ...' if len(r['non_geometry']) > 6 else ''))
    if '--json' in sys.argv:
        json.dump(out, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1)


if __name__ == '__main__':
    main()
