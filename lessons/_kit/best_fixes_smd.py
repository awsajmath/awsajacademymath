"""★ rows of the shape, measure, time, money, data and position tools (Tim, 22 Dec: any Best tool set for a problem must be
able to work through that problem). Data: best_fixes_smd.json = {slug: [{"q": problem id, "pre", "post": the guide text just
before and after the row, "items": [{"old": set-up, "new": set-up or null (taken off), "why"}]}]}.
One set-up of a row is changed at a time, so another list may change the row's other set-ups. A row is found by its text
before and after it, and a set-up that is not there any more is left alone: running it twice changes nothing.

Second list, best_back_smd.json = {slug: [{"q", "pre", "post", "add": [set-up, ...]}]}: tools put back or added after they
were made to work the problem. They go at the end of the row, never more than 3 tools and never the same tool twice.

Third list, best_new_rows.json = {slug: [{"q", "pre", "post", "row": [set-up, ...]}]}: a row for a problem that had none (the
player then showed the slide's own tools). It goes between pre and post, which stand side by side in the guide text.

    python3 best_fixes_smd.py [slug ...]        # patch the built lessons/<slug>/index.html in place (no re-render)
    python3 best_fixes_smd.py --check [slug]    # count what would change

render_site.render(L) calls apply_lesson(L, slug) after best_fixes and best_topup, so a re-render keeps the changes."""
import os, re, sys, json, html as H
KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))
sys.path.insert(0, KIT)
from best_topup import GB_RAW, _div
# a row inside a JSON string of a built page: some pages close their tags as </div>, others as <\\/div>
GB_ESC = re.compile(r'<div class=\\"gbest\\"(?:(?!><\\?/div>).)*?data-best=\\"((?:[^"\\]|\\[^"])*)\\"(?:(?!><\\?/div>).)*?><\\?/div>')
_FIX = {}


def fixes(name='best_fixes_smd.json'):
    if name not in _FIX:
        p = os.path.join(KIT, name)
        _FIX[name] = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    return _FIX[name]


BACK = 'best_back_smd.json'


NEW = 'best_new_rows.json'


# fourth list, the same form as the first: set-ups that named another thing, color or number than the slide's picture (27 Dec).
# It comes last: it changes what the other lists left
COL = 'best_fixes_colors.json'


# fifth list, the same form: number line, place value chart, base-ten blocks, array and counting stick where they do not suit the
# problem (Tim, 27 Dec: such a tool comes off); mostly another tool that works the problem stands in its place
SHOW = 'best_fixes_showme.json'


# sixth list: the other tools of the first three that had no Show me, and rows with only 2 tools (27 Dec, before the third audit).
# A record has "items" (as in the first list), "add" (as in the second) or both
GAPS = 'best_fixes_gaps.json'


def slugs(): return sorted(set(fixes()) | set(fixes(BACK)) | set(fixes(NEW)) | set(fixes(COL)) | set(fixes(SHOW)) | set(fixes(GAPS)))


def _forms(s, esc):
    """The text as it can stand in the page: as it is, or inside a JSON string (with or without \\u escapes, </ or <\\/)."""
    if not esc: return {s}
    a = {json.dumps(s, ensure_ascii=False)[1:-1], json.dumps(s)[1:-1]}
    return a | {x.replace('</', '<\\/') for x in a}


# a row at the very end of a text, plain or inside a JSON string
THERE = re.compile(r'<div class=\\?"gbest\\?"(?:(?!<\\?/div>).)*<\\{0,2}/div>$', re.S)


def _new(text, F, esc):
    """The rows of problems that had none. A row that is there already is left alone (its pre and post are apart)."""
    n, miss = 0, []
    for f in F:
        d, k0 = _div(f['row']), n
        for a in _forms(f['pre'] + f['post'], esc):
            k = next(len(x) for x in _forms(f['pre'], esc) if a.startswith(x)); parts = text.split(a); out = parts[0]
            for x in parts[1:]:                                                    # the slide note and the problem's own note
                there = not k and THERE.search(out[-3000:])                       # it stands there already (right before, not in the slide before)
                out += a[:k] + ('' if there else json.dumps(d, ensure_ascii=False)[1:-1] if esc else d) + a[k:] + x; n += not there
            text = out
        if n == k0: miss.append(f['q'])
    return text, n, miss


def _sub(text, slug, esc):
    """The corrected set-ups first, then the tools put back."""
    text, a, miss = _pass(text, fixes().get(slug) or [], esc)
    text, b, miss2 = _pass(text, fixes(BACK).get(slug) or [], esc)
    text, c, miss3 = _new(text, fixes(NEW).get(slug) or [], esc)
    text, d, miss4 = _pass(text, fixes(COL).get(slug) or [], esc)
    text, e, miss5 = _pass(text, fixes(SHOW).get(slug) or [], esc)
    text, g, miss6 = _pass(text, fixes(GAPS).get(slug) or [], esc)
    return text, a + b + c + d + e + g, miss + miss2 + miss3 + miss4 + miss5 + miss6


def _pass(text, F, esc):
    F = [dict(f, _pre=_forms(f['pre'], esc), _post=_forms(f['post'], esc)) for f in F]
    n, hit = [0], set()
    def rep(m):
        try: cur = json.loads(H.unescape(json.loads('"' + m.group(1) + '"') if esc else m.group(1)))
        except ValueError: return m.group(0)
        s = m.string
        for i, f in enumerate(F):
            if not any(s.endswith(p, 0, m.start()) for p in f['_pre']) or not any(s.startswith(p, m.end()) for p in f['_post']): continue
            new, k = list(cur), 0
            for c in f.get('add') or []:
                if len(new) < 3 and not any(x.get('k') == c['k'] for x in new): new.append(c); k += 1
            for it in f.get('items') or []:
                if it['old'] in new:
                    j = new.index(it['old']); k += 1
                    if it['new']: new[j] = it['new']
                    else: del new[j]
            if k and new:
                n[0] += 1; hit.add(i); d = _div(new)
                if not esc: return d
                d = json.dumps(d, ensure_ascii=False)[1:-1]
                return d.replace('</', '<\\/') if m.group(0).endswith('<\\/div>') else d
        return m.group(0)
    return (GB_ESC if esc else GB_RAW).sub(rep, text), n[0], [F[i]['q'] for i in range(len(F)) if i not in hit]


def apply_text(text, slug):
    text, a, miss = _sub(text, slug, True)
    text, b, miss2 = _sub(text, slug, False)
    return text, a + b, [q for q in miss if q in miss2]


def apply_lesson(L, slug):
    """Every string in the lesson dict, before it is rendered."""
    if slug not in slugs(): return 0
    n, seen = [0], set()
    def walk(o, fn):
        if isinstance(o, str):
            if 'gbest' not in o and '<h4>' not in o: return o
            t = fn(o)
            return type(o)(t) if type(o) is not str else t
        if isinstance(o, list):
            for i, v in enumerate(o): o[i] = walk(v, fn)
        elif isinstance(o, dict):
            for k2, v in o.items(): o[k2] = walk(v, fn)
        return o
    def full(o):
        t, k, miss = _sub(o, slug, False); n[0] += k; m = set(miss)
        seen.update(f['q'] for F in (fixes(), fixes(BACK), fixes(NEW), fixes(COL), fixes(SHOW), fixes(GAPS)) for f in F.get(slug) or [] if f['q'] not in m)
        return t
    walk(L, full)
    # the guide text of a built page is sometimes edited after the render, so its longer context is not in the lesson
    # source: such a row is found by the 60 characters on each side, when only 1 row of the lesson has them
    for name in ('best_fixes_smd.json', BACK, COL, SHOW, GAPS):
        for f in fixes(name).get(slug) or []:
            if f['q'] in seen: continue
            near = dict(f, pre=f['pre'][-60:], post=f['post'][:60]); hits = [0]
            if len(near['pre']) + len(near['post']) < 60: continue
            def count(o):
                hits[0] += sum(o.endswith(near['pre'], 0, m.start()) and o.startswith(near['post'], m.end()) for m in GB_RAW.finditer(o))
                return o
            walk(L, count)
            if hits[0] != 1: continue
            def patch(o):
                t, k, _ = _pass(o, [near], False); n[0] += k
                return t
            walk(L, patch)
    return n[0]


if __name__ == '__main__':
    check = '--check' in sys.argv; want = [a for a in sys.argv[1:] if not a.startswith('-')]
    tot = 0; miss = []
    for slug in want or slugs():
        p = os.path.join(SITE, slug, 'index.html')
        if not os.path.isfile(p): miss.append(slug); continue
        t = open(p, encoding='utf-8').read()
        t2, n, m = apply_text(t, slug)
        tot += n; miss += [slug + ' ' + q for q in m]
        if n and not check: open(p, 'w', encoding='utf-8').write(t2)
    print('would change' if check else 'changed', tot, 'rows;', len(miss), 'not found (or done already):'); print('\n'.join(miss[:40]))
