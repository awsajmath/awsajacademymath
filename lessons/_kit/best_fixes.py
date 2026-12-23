"""Fixes to problems' ★ best-tool rows (M18 item 6, Tim approved 11 Dec): swaps and drops where a counting tool did not
fit a word or picture problem. Data: best_fixes.json = {slug: [{"q": problem id, "old": [setups], "new": [setups],
"why": [...], "ctx": text just before the row, only when another problem has the same list}]}. A ★ row (<div class="gbest" data-best=...>) whose list equals "old" becomes "new"; anything else is
left alone, so a def that already changed that problem is never overwritten.
A note with no ★ row at all (older lessons: only the "Tools for this problem" row, <div class="gtools" data-tools=...>):
an entry {"q", "tools": [that row's list], "after": text right after the row (the note's Introduce / Teaching point,
told apart from other notes with the same list), "new": [...], "why"} adds a ★ row with "new" right after that
gtools row. The gtools row inside the Support card (just after </summary>) is never used, and a row already followed
by a ★ row is left alone, so running it twice adds nothing.

    python3 best_fixes.py            # patch the built lessons/<slug>/index.html in place (no re-render)
    python3 best_fixes.py --check    # count what would change

render_site.render(L) calls apply_lesson(L, slug) so a re-render keeps the fixes."""
import os, re, sys, json, html as H
KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))
_FIX = None


def fixes():
    global _FIX
    if _FIX is None:
        with open(os.path.join(KIT, 'best_fixes.json'), encoding='utf-8') as f: _FIX = json.load(f)
    return _FIX


def _div(new):
    sys.path.insert(0, KIT)
    from lessons import _gd
    return _gd(best=new)                       # validates keys, adds data-meta for planned tools


RAW = re.compile(r'<div class="gbest"[^>]*data-best="([^"]*)"[^>]*></div>')
ESC = re.compile(r'<div class=\\"gbest\\"(?:(?!></div>).)*?data-best=\\"((?:[^"\\]|\\[^"])*)\\"(?:(?!></div>).)*?></div>')


def _same(d): return d


def _sub(text, slug, pat, dec, enc):
    F = fixes().get(slug) or []
    n = [0]
    def rep(m):
        try: cur = json.loads(H.unescape(dec(m.group(1))))
        except ValueError: return m.group(0)
        for f in F:
            if f.get('ctx'):                   # same list on another problem: match this problem's text before it
                cs = {enc(f['ctx']), json.dumps(f['ctx'])[1:-1]} if enc is not _same else {f['ctx']}
                if not any(m.string[max(0, m.start() - len(c)):m.start()] == c for c in cs): continue
            if 'old' in f and cur == f['old']:
                n[0] += 1; return enc(_div(f['new']))
        return m.group(0)
    return pat.sub(rep, text), n[0]


# the Support tab's concrete / visual tool rows (<div class="gstool" data-role=... data-best=...>): only the list changes
GST_ESC = re.compile(r'(<div class=\\"gstool\\" data-role=\\"\w+\\" data-best=\\")((?:[^"\\]|\\[^"])*)(\\")')
GST_RAW = re.compile(r'(<div class="gstool" data-role="\w+" data-best=")([^"]*)(")')


def _sub_gst(text, slug, pat, dec, enc):
    F = fixes().get(slug) or []
    n = [0]
    def rep(m):
        try: cur = json.loads(H.unescape(dec(m.group(2))))
        except ValueError: return m.group(0)
        for f in F:
            if f.get('support') and cur == f['old']:
                n[0] += 1; return m.group(1) + enc(H.escape(json.dumps(f['new'], ensure_ascii=False))) + m.group(3)
        return m.group(0)
    return pat.sub(rep, text), n[0]


# notes without a ★ row: add one after the note's top "Tools for this problem" row (entries with "tools" + "after")
GT_ESC = re.compile(r'<div class=\\"gtools\\" data-tools=\\"((?:[^"\\]|\\[^"])*)\\"></div>')
GT_RAW = re.compile(r'<div class="gtools" data-tools="([^"]*)"></div>')


def _add_best(text, slug, pat, dec, enc):
    F = [f for f in fixes().get(slug) or [] if f.get('tools') is not None and f.get('after')]
    if not F: return text, 0
    n = [0]
    def rep(m):
        if m.string[max(0, m.start() - 10):m.start()] == '</summary>': return m.group(0)   # the Support card's row
        if m.string.startswith(enc('<div class="gbest"'), m.end()): return m.group(0)        # already has a ★ row
        try: cur = json.loads(H.unescape(dec(m.group(1))))
        except ValueError: return m.group(0)
        for f in F:
            if cur == f['tools'] and m.string.startswith(enc(f['after']), m.end()):
                n[0] += 1; return m.group(0) + enc(_div(f['new']))
        return m.group(0)
    return pat.sub(rep, text), n[0]


def apply_text(text, slug):
    """Built index.html: guides sit in JSON strings (escaped quotes, ASCII only)."""
    dec = lambda s: json.loads('"' + s + '"')
    enc = lambda d: json.dumps(d, ensure_ascii=False)[1:-1]
    text, a = _sub(text, slug, ESC, dec, enc)
    text, b = _sub(text, slug, RAW, lambda s: s, _same)
    text, c = _sub_gst(text, slug, GST_ESC, dec, lambda t: json.dumps(t, ensure_ascii=False)[1:-1])
    text, d = _sub_gst(text, slug, GST_RAW, lambda s: s, _same)
    text, e = _add_best(text, slug, GT_ESC, dec, enc)
    text, f = _add_best(text, slug, GT_RAW, lambda s: s, _same)
    return text, a + b + c + d + e + f


def apply_lesson(L, slug):
    """Every string in the lesson dict (guides, warm-up guides ...), before it is rendered."""
    if slug not in fixes(): return 0
    n = [0]
    def walk(o):
        if isinstance(o, str):
            if 'gbest' not in o and 'gstool' not in o and 'gtools' not in o: return o
            t, k = _sub(o, slug, RAW, lambda s: s, _same); n[0] += k
            t, k = _sub_gst(t, slug, GST_RAW, lambda s: s, _same); n[0] += k
            t, k = _add_best(t, slug, GT_RAW, lambda s: s, _same); n[0] += k
            return type(o)(t) if type(o) is not str else t
        if isinstance(o, list):
            for i, v in enumerate(o): o[i] = walk(v)
        elif isinstance(o, dict):
            for k2, v in o.items(): o[k2] = walk(v)
        return o
    walk(L)
    return n[0]


if __name__ == '__main__':
    check = '--check' in sys.argv
    tot = 0; miss = []
    for slug, F in sorted(fixes().items()):
        p = os.path.join(SITE, slug, 'index.html')
        if not os.path.isfile(p): miss.append(slug); continue
        t = open(p, encoding='utf-8').read()
        t2, n = apply_text(t, slug)
        tot += n
        if n < len(F): miss.append(f'{slug}: {n} rows for {len(F)} fixes')
        if n and not check: open(p, 'w', encoding='utf-8').write(t2)
    print(('would change' if check else 'changed'), tot, 'rows;', len(miss), 'short:'); print('\n'.join(miss))
