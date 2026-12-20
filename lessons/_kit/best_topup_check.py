"""Check a helper's out file for the Best tools top-up (BRIEF: /mnt/project-files/best-tools-3/helpers/BRIEF.md).

    python3 best_topup_check.py OUT.json [...]        # flags problems; exit 1 if any hard error
    python3 best_topup_check.py --merge OUT.json ...  # also write lessons/_kit/best_topup_helpers.json from all of them

Hard errors: bad JSON, rows not matching the in file, a key not in tools_catalog, a key already in the row, a set-up the
catalogue refuses. Warnings: a loaded number that is not in the problem's text (range keys like from/to/step are fine)."""
import os, re, sys, json
KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
import tools_catalog as TC

RANGE = {'from', 'to', 'step', 'minor', 'max', 'min', 'size', 'beads', 'frames', 'upTo', 'xmax', 'ymax', 'grid', 'ticks',
         'wholes', 'scale', 'labels', 'rows', 'cols', 'end', 'start', 'window', 'half', 'dens', 'den', 'deg', 'w', 'h', 'l'}


def nums(o, key=None, out=None):
    out = [] if out is None else out
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('k', 'why'): continue
            nums(v, k, out)
    elif isinstance(o, list):
        for v in o: nums(v, key, out)
    elif isinstance(o, bool): pass
    elif isinstance(o, (int, float)):
        if key not in RANGE and o not in (0, 1): out.append(o)
    return out


def in_text(v, text):
    T = text.replace(',', '')
    s = ('%g' % v)
    return re.search(r'(?<![\d.])' + re.escape(s) + r'(?![\d])', T) is not None


_SW = None


def SWAPS():
    global _SW
    if _SW is None:
        p = os.path.join(KIT, 'best_topup_swaps.json')
        _SW = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    return _SW


_AL = None


def CANON(k):
    """Keys that open the same tool window (tk/*.js aliases; position opens placescene)."""
    global _AL
    if _AL is None:
        import glob
        _AL = {'position': 'placescene'}
        for f in glob.glob(os.path.join(KIT, '..', 'player', 'tk', '*.js')):
            t = open(f, encoding='utf-8').read()
            m = re.search(r"key:\s*'(\w+)'[^\n]*?aliases:\s*\[([^\]]*)\]", t) or re.search(r"key:\s*'(\w+)'[\s\S]{0,400}?aliases:\s*\[([^\]]*)\]", t)
            if m:
                for a in re.findall(r"'(\w+)'", m.group(2)): _AL.setdefault(a, m.group(1))
    return _AL.get(k, k)


def check(path):
    inp = path.replace('/out/', '/in/')
    rows = json.load(open(inp, encoding='utf-8'))
    try: out = json.load(open(path, encoding='utf-8'))
    except ValueError as e: print(f'{path}: BAD JSON {e}'); return None, 1
    err = 0; warn = 0; ent = []
    if len(out) != len(rows): print(f'{path}: {len(out)} rows for {len(rows)} in'); err += 1
    for i, (r, o) in enumerate(zip(rows, out)):
        tag = f"{r['slug']} {r['q']}"
        if o.get('slug') != r['slug'] or o.get('q') != r['q']: print(f'  row {i}: slug/q mismatch {o.get("slug")} {o.get("q")}'); err += 1; continue
        SW = SWAPS()
        sk = lambda c: CANON(SW.get(json.dumps(c, sort_keys=True), c.get('k')))     # the tool it really opens (player.js SWAP + kit aliases)
        have = {c['k'] for c in r['current']} | {sk(c) for c in r['current'] if isinstance(c, dict)} | {CANON(c['k']) for c in r['current']}; add = o.get('add') or []
        good = []
        BAD = {json.dumps(c, sort_keys=True) for c in json.load(open(os.path.join(KIT, 'best_topup_bad.json')))} if os.path.isfile(os.path.join(KIT, 'best_topup_bad.json')) else set()
        for c in add:
            k = c.get('k') if isinstance(c, dict) else None
            if k not in TC.CATALOG: print(f'  {tag}: unknown key {k}'); err += 1; continue
            if k in have: print(f'  {tag}: {k} already in the row'); err += 1; continue
            if sk(c) in have: print(f'  {tag}: {k} opens as {sk(c)}, already in the row, dropped'); continue
            try: TC.validate_best([c])
            except Exception as e: print(f'  {tag}: {k} refused: {e}'); err += 1; continue
            if json.dumps(c, sort_keys=True) in BAD: print(f'  {tag}: {k} opens as coming soon, dropped'); continue
            miss = [v for v in nums(c) if not in_text(v, r['text'])]
            if miss: print(f'  {tag}: warn {k} numbers not in text: {miss[:5]}'); warn += 1
            have.add(k); have.add(sk(c)); good.append(c)
        if len(r['current']) + len(good) < 3 and not o.get('short_because'): print(f'  {tag}: under 3 and no short_because'); warn += 1
        if good:
            import best_topup as BT
            ent.append((r['slug'], {'q': r['q'], 'src': r['src'], 'ctx': BT.ctx_of(r['text']), 'old': r['old'],
                                     'new': (r['current'] + good)[:3], 'why': o.get('why') or [], 'by': 'helper'}))
    print(f'{os.path.basename(path)}: {len(out)} rows, {sum(len(e[1]["new"]) - len(e[1]["old"]) for e in ent)} tools in {len(ent)} rows, {err} errors, {warn} warnings')
    return ent, err


if __name__ == '__main__':
    merge = '--merge' in sys.argv
    files = [a for a in sys.argv[1:] if not a.startswith('--')]
    allent, bad = [], 0
    for f in files:
        e, n = check(f); bad += n
        if e: allent += e
    if merge:
        d = {}; key = lambda s, x: (s, x['src'], json.dumps(x['old'], sort_keys=True), json.dumps(x['ctx']))
        adds = {}
        for slug, x in allent: adds.setdefault(key(slug, x), set()).add(json.dumps(x['new'], sort_keys=True))
        clash = {k for k, v in adds.items() if len(v) > 1}     # same row copied onto problems that got different tools
        print('left out (same row, different problems):', sum(1 for s, x in allent if key(s, x) in clash), 'problems')
        allent = [(s, x) for s, x in allent if key(s, x) not in clash]
        for slug, x in allent:
            L = d.setdefault(slug, [])
            if not any(y['src'] == x['src'] and y['old'] == x['old'] and y['ctx'] == x['ctx'] for y in L): L.append(x)
        json.dump(dict(sorted(d.items())), open(os.path.join(KIT, 'best_topup_helpers.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('merged', sum(len(v) for v in d.values()), 'rows')
    sys.exit(1 if bad else 0)
