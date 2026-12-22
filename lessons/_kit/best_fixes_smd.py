"""★ rows of the shape, measure, time, money, data and position tools (Tim, 22 Dec: any Best tool set for a problem must be
able to work through that problem). Data: best_fixes_smd.json = {slug: [{"q": problem id, "pre", "post": the guide text just
before and after the row, "items": [{"old": set-up, "new": set-up or null (taken off), "why"}]}]}.
One set-up of a row is changed at a time, so another list may change the row's other set-ups. A row is found by its text
before and after it, and a set-up that is not there any more is left alone: running it twice changes nothing.

    python3 best_fixes_smd.py [slug ...]        # patch the built lessons/<slug>/index.html in place (no re-render)
    python3 best_fixes_smd.py --check [slug]    # count what would change

render_site.render(L) calls apply_lesson(L, slug) after best_fixes and best_topup, so a re-render keeps the changes."""
import os, sys, json, html as H
KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))
sys.path.insert(0, KIT)
from best_topup import GB_RAW, GB_ESC, _div
_FIX = None


def fixes():
    global _FIX
    if _FIX is None:
        with open(os.path.join(KIT, 'best_fixes_smd.json'), encoding='utf-8') as f: _FIX = json.load(f)
    return _FIX


def _forms(s, esc):
    """The text as it can stand in the page: as it is, or inside a JSON string (with or without \\u escapes, </ or <\\/)."""
    if not esc: return {s}
    a = {json.dumps(s, ensure_ascii=False)[1:-1], json.dumps(s)[1:-1]}
    return a | {x.replace('</', '<\\/') for x in a}


def _sub(text, slug, esc):
    F = [dict(f, _pre=_forms(f['pre'], esc), _post=_forms(f['post'], esc)) for f in fixes().get(slug) or []]
    n, hit = [0], set()
    def rep(m):
        try: cur = json.loads(H.unescape(json.loads('"' + m.group(1) + '"') if esc else m.group(1)))
        except ValueError: return m.group(0)
        s = m.string
        for i, f in enumerate(F):
            if not any(s.endswith(p, 0, m.start()) for p in f['_pre']) or not any(s.startswith(p, m.end()) for p in f['_post']): continue
            new, k = list(cur), 0
            for it in f['items']:
                if it['old'] in new:
                    j = new.index(it['old']); k += 1
                    if it['new']: new[j] = it['new']
                    else: del new[j]
            if k and new:
                n[0] += 1; hit.add(i); d = _div(new)
                return json.dumps(d, ensure_ascii=False)[1:-1] if esc else d
        return m.group(0)
    return (GB_ESC if esc else GB_RAW).sub(rep, text), n[0], [F[i]['q'] for i in range(len(F)) if i not in hit]


def apply_text(text, slug):
    text, a, miss = _sub(text, slug, True)
    text, b, miss2 = _sub(text, slug, False)
    return text, a + b, [q for q in miss if q in miss2]


def apply_lesson(L, slug):
    """Every string in the lesson dict, before it is rendered."""
    if slug not in fixes(): return 0
    n = [0]
    def walk(o):
        if isinstance(o, str):
            if 'gbest' not in o: return o
            t, k, _ = _sub(o, slug, False); n[0] += k
            return type(o)(t) if type(o) is not str else t
        if isinstance(o, list):
            for i, v in enumerate(o): o[i] = walk(v)
        elif isinstance(o, dict):
            for k2, v in o.items(): o[k2] = walk(v)
        return o
    walk(L)
    return n[0]


if __name__ == '__main__':
    check = '--check' in sys.argv; want = [a for a in sys.argv[1:] if not a.startswith('-')]
    tot = 0; miss = []
    for slug in want or sorted(fixes()):
        p = os.path.join(SITE, slug, 'index.html')
        if not os.path.isfile(p): miss.append(slug); continue
        t = open(p, encoding='utf-8').read()
        t2, n, m = apply_text(t, slug)
        tot += n; miss += [slug + ' ' + q for q in m]
        if n and not check: open(p, 'w', encoding='utf-8').write(t2)
    print('would change' if check else 'changed', tot, 'rows;', len(miss), 'not found (or done already):'); print('\n'.join(miss[:40]))
