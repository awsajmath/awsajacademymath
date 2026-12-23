"""Bar model set-ups that did not fit their problem (22 Dec, Tim: a Best tool must work through the problem it is for).
Data: best_fixes_bar.json = {slug: [{"has": words of the problem's Teaching point, "old": the barmodel set-up,
"new": the set-up that fits, or null when a bar can not help, "why"}]}. Only the one barmodel item of a tool list changes,
in every tool list of that problem's note (Best tools, tools, Support), so it works beside best_fixes and best_topup
whatever they do to the other tools; it runs after them. null takes the item out of the Best tools row (never leaving it
empty); in the Support card the note's first other Best tool takes its place. Running it twice changes nothing.

    python3 best_fixes_bar.py [slug ...]     # patch the built lessons/<slug>/index.html in place (no re-render)
    python3 best_fixes_bar.py --check        # count what would change

A set-up can carry fits / gets / then (see demo in player/tk/barmodel.js).
render_site.render(L) calls apply_lesson(L, slug) so a re-render keeps the fixes."""
import os, re, sys, json, html as H
from best_topup import _unit

KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))
_FIX = None
ESC = re.compile(r'(data-(?:best|tools)=\\")((?:[^"\\]|\\[^"])*)(\\")')
RAW = re.compile(r'(data-(?:best|tools)=")([^"\\]*)(")')
SKIP = ('why',)


def fixes():
    global _FIX
    if _FIX is None:
        with open(os.path.join(KIT, 'best_fixes_bar.json'), encoding='utf-8') as f: _FIX = json.load(f)
    return _FIX


def _int(v):
    """1500.0 and 1500 are the same set-up."""
    if isinstance(v, float) and v.is_integer(): return int(v)
    if isinstance(v, list): return [_int(x) for x in v]
    if isinstance(v, dict): return {k: _int(x) for k, x in v.items()}
    return v


def _key(c): return json.dumps(_int({k: v for k, v in c.items() if k not in SKIP}), sort_keys=True)


def _other(unit, esc):
    """The first Best tool of the note that is not a bar: it takes the bar's place in the Support card."""
    for m in (ESC if esc else RAW).finditer(unit):
        if 'gbest' not in unit[max(0, m.start() - 60):m.start()]: continue
        try: cur = json.loads(H.unescape(json.loads('"' + m.group(2) + '"') if esc else m.group(2)))
        except ValueError: continue
        for c in cur:
            if isinstance(c, dict) and c.get('k') not in ('barmodel', 'bar', 'barbuilder'): return c
    return None


def plain(u, esc):
    """The words of a note: no tags, no tool lists, single spaces."""
    if esc:
        try: u = json.loads('"' + u.strip('"') + '"')
        except ValueError: u = u.replace('\\"', '"')
    return ' '.join(H.unescape(re.sub(r'<[^>]*>', ' ', u)).split())


def _sub(text, slug, esc):
    F = [(f, _key(f['old'])) for f in fixes().get(slug) or []]
    n = [0]
    def rep(m):
        s = m.group(2)
        if 'barmodel' not in s: return m.group(0)
        try: cur = json.loads(H.unescape(json.loads('"' + s + '"') if esc else s))
        except ValueError: return m.group(0)
        if not isinstance(cur, list): return m.group(0)
        hit = [(i, f) for i, c in enumerate(cur) if isinstance(c, dict) for f, k in F if _key(c) == k]
        if not hit: return m.group(0)
        lo, hi = _unit(m.string, m.start(), esc); words = plain(m.string[lo:hi], esc)
        best = 'gbest' in m.string[max(0, m.start() - 60):m.start()]
        new = list(cur)
        for i, f in hit:
            if f['has'] not in words: continue
            if f['new'] is not None: new[i] = f['new']
            elif best and sum(c is not None for c in new) > 1: new[i] = None
            elif 'gstool' in m.string[max(0, m.start() - 60):m.start()] and len(cur) == 1: new[i] = _other(m.string[lo:hi], esc) or cur[i]
        new = [c for c in new if c is not None]
        if new == cur: return m.group(0)
        n[0] += 1
        out = H.escape(json.dumps(new, ensure_ascii=False))
        return m.group(1) + (json.dumps(out, ensure_ascii=False)[1:-1] if esc else out) + m.group(3)
    return (ESC if esc else RAW).sub(rep, text), n[0]


def apply_text(text, slug):
    text, a = _sub(text, slug, True)
    text, b = _sub(text, slug, False)
    return text, a + b


def apply_lesson(L, slug):
    """Every string in the lesson dict (guides, warm-up guides ...), before it is rendered."""
    if slug not in fixes(): return 0
    n = [0]
    def walk(o):
        if isinstance(o, str):
            if 'barmodel' not in o: return o
            t, k = _sub(o, slug, False); n[0] += k
            return type(o)(t) if type(o) is not str else t
        if isinstance(o, list):
            for i, v in enumerate(o): o[i] = walk(v)
        elif isinstance(o, dict):
            for k, v in o.items(): o[k] = walk(v)
        return o
    walk(L)
    return n[0]


if __name__ == '__main__':
    check = '--check' in sys.argv
    want = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(fixes())
    tot = 0
    for slug in want:
        p = os.path.join(SITE, slug, 'index.html')
        t = open(p, encoding='utf-8').read()
        t2, n = apply_text(t, slug); tot += n
        if n and not check: open(p, 'w', encoding='utf-8').write(t2)
    print('would change' if check else 'changed', tot, 'tool lists in', len(want), 'lessons')
