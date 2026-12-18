"""Check helpers' fixes for wrong ★ set-ups (wrongfix/out/fNN.json against in/fNN.json) and merge them into
best_wrongfix.json, applied after the top-up (best_topup.py stage 2, Tim 18 Dec).

    python3 best_wrongfix_check.py out/f01.json [...]           # check
    python3 best_wrongfix_check.py --merge out/*.json           # check + write best_wrongfix.json"""
import os, sys, json
KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KIT)
import tools_catalog as TC, best_topup_check as C, best_topup as BT


def check(path):
    rows = json.load(open(path.replace('/out/', '/in/'), encoding='utf-8'))
    try: out = json.load(open(path, encoding='utf-8'))
    except ValueError as e: print(f'{path}: BAD JSON {e}'); return [], 1
    err = warn = 0; ent = []; kept = 0
    if len(out) != len(rows): print(f'{path}: {len(out)} rows for {len(rows)} in'); err += 1
    SW = C.SWAPS(); BAD = {json.dumps(c, sort_keys=True) for c in json.load(open(os.path.join(KIT, 'best_topup_bad.json')))}
    for r, o in zip(rows, out):
        tag = f"{r['slug']} {r['q']}"
        if o.get('slug') != r['slug'] or o.get('q') != r['q']: print(f'  {tag}: slug/q mismatch'); err += 1; continue
        new = o.get('new') or []
        if o.get('kept') or new == r['row']: kept += 1; continue
        bad = 0
        if len(new) > 3: print(f'  {tag}: more than 3 tools'); bad += 1
        seen = set()
        for c in new:
            k = c.get('k') if isinstance(c, dict) else None
            if k not in TC.CATALOG: print(f'  {tag}: unknown key {k}'); bad += 1; continue
            sk = C.CANON(SW.get(json.dumps(c, sort_keys=True), k))
            if sk in seen: print(f'  {tag}: {k} opens the same tool as another in the row'); bad += 1
            seen.add(sk)
            if json.dumps(c, sort_keys=True) in BAD: print(f'  {tag}: {k} opens as coming soon'); bad += 1
            if c not in r['row']:
                miss = [v for v in C.nums(c) if not C.in_text(v, r['text'])]
                if miss: print(f'  {tag}: warn {k} numbers not in text: {miss[:5]}'); warn += 1
        try: TC.validate_best(new)
        except Exception as e: print(f'  {tag}: refused: {e}'); bad += 1
        if bad: err += bad; continue
        ent.append((r['slug'], {'q': r['q'], 'src': r['src'], 'ctx': BT.ctx_of(r['text']), 'old': r['row'] if r['src'] == 'best' else [c for c in r['row']][:3],
                                'new': new, 'why': o.get('why') or [], 'by': 'wrongfix'}))
    print(f'{os.path.basename(path)}: {len(out)} rows, {len(ent)} fixed, {kept} kept, {err} errors, {warn} warnings')
    return ent, err


if __name__ == '__main__':
    files = [a for a in sys.argv[1:] if not a.startswith('--')]
    allent, bad = [], 0
    for f in files:
        e, n = check(f); bad += n; allent += e
    if '--merge' in sys.argv:
        d = {}
        for s, x in allent: d.setdefault(s, []).append(x)
        json.dump(dict(sorted(d.items())), open(os.path.join(KIT, 'best_wrongfix.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('merged', len(allent), 'rows')
    sys.exit(1 if bad else 0)
