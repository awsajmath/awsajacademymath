"""Warm-up slides as published (Tim, 4 Dec, the 5 times table warm-up): the same three fixes as the warm-up builder
(render_html.build), made on the published pages so their wording, notes and tool data stay.

  1. a clock picture (the old small svg.clock) -> the shared clock (clock.py, blue hour, red minute) at 70% of the card;
  2. "Circle the time: 2 o'clock or half past 2?" -> "Circle the time." over the choices drawn as circle-able boxes
     (render_html.slide_text, the Check rule);
  3. a word problem whose slide line has no answer box ("Ali has 34 stickers. Ali gets 25 more. How many now?") gets
     the joined box under it when the sheet has one number box for it (render_html.slide_box_below). Only when the
     published line is the lesson def's own line.
Both the warm-up slide and its answers slide (the answers slide: the box with the digits in red).

    python3 lessons/_kit/warmup_inplace.py g2- [g1- ...]
"""
import contextlib, glob, html, io, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import render_html as R, render_site as RS
    from lessons import LESSONS
import slide_boxes_inplace as SB

SITE = os.path.abspath(os.path.join(B, '..'))
DEFS = {RS.slug(L): L for L in LESSONS}
CLOCK_CSS = R.WSIDE_CSS
NOWRAP = '<style>.frame:has(.jbox),.frame:has(.sbox),.ctxt:has(.jbox),.wtxt:has(.jbox){white-space:nowrap}</style>'


def txt(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def fix_cell(c, w, key):
    """one warm-up cell (question: key False, wtxt; answers: key True, atxt). Returns (cell, list of fixes)."""
    done = []
    vis = 'avis' if key else 'wvis'
    m = re.search(r'<div class="' + vis + r'">.*?</svg>\s*</div>', c, re.S)
    if m:
        v2 = R.warm_clock(m.group(0))
        if v2 != m.group(0): c = c.replace(m.group(0), v2); done.append('clock')
    tc = 'atxt' if key else 'wtxt'
    t = re.search(r'<div class="' + tc + r'">(.*?)</div>', c, re.S)
    GDP = '<b class="gdp">.</b>'                                    # a bold decimal point (decimals on slides) counts as plain text
    if t and '<' not in t.group(1).replace('<br>', '').replace(GDP, '.'):             # plain text only
        line = html.unescape(t.group(1).replace(GDP, '.'))
        ins, pr = R.slide_text(line, False)
        if GDP in t.group(1) and pr: pr = re.sub(r'(?<=\d)\.(?=\d)', GDP, pr)
        if pr and 'class="sch"' in pr and '___' not in line:
            new = (f'<div class="{tc}">{ins}</div><div class="{tc}">{pr}</div>' if not key
                   else f'<div class="{tc}">{ins} {pr}</div>')
            c = c.replace(t.group(0), new); done.append('circle')
    if w is not None and 'class="sbox"' not in c and 'class="jbox"' not in c and '⟦' not in c and t:
        line = txt(t.group(1)); want = R.slide_text(w.get('slide', ''), bool(R.visual(w, vis)))
        if line == txt(' '.join(x for x in want if x)) or line == txt(R.esc(w.get('slide', ''))):
            b = R.slide_box_below(line, w, key=key, strict=True)
            if b:
                end = re.search(r'<div class="' + tc + r'">.*?</div>(?:<div class="' + tc + r'">.*?</div>)?', c, re.S)
                c = c[:end.end()] + b + c[end.end():]; done.append('box')
    return c, done


def lesson(path, grade):
    sl = path.split(os.sep)[-2]
    L = DEFS.get(sl)
    W = R.warm4(L) if L else []
    R.GRADE = grade
    s = open(path, encoding='utf-8').read()
    secs = list(re.finditer(r'<section data-sec="Warm-up">(.*?)</section>', s, re.S))
    if len(secs) < 2: return []
    fixes = []
    out = {}
    for k, m in enumerate(secs[:2]):
        key = k == 1
        cells = re.split(r'(?=<div class="(?:wcell|acell))', m.group(1))
        new = [cells[0]]
        for i, c in enumerate(cells[1:]):
            c2, d = fix_cell(c, W[i] if i < len(W) else None, key)
            if not key and d: c2 = R.warm_side(c2)
            new.append(c2); fixes += [f'{"a" if key else "q"}{i + 1}:{x}' for x in d]
        inner = ''.join(new)
        if inner != m.group(1):
            if ('wclock' in inner or 'wside' in inner) and '.wside{' not in inner: inner = f'<style>{CLOCK_CSS}</style>' + inner
            if 'class="sch"' in inner and '.spick{' not in inner: inner = f'<style>{R.CHOICE_CSS}</style>' + inner
            out[k] = SB.finish('<section data-sec="Warm-up">' + inner + '</section>') if '⟦' in inner else \
                '<section data-sec="Warm-up">' + inner + '</section>'
            if NOWRAP not in m.group(1): out[k] = out[k].replace(NOWRAP, '', 1)   # lines that wrapped keep wrapping
    if not out: return []
    t, pos = [], 0
    for k, m in enumerate(secs):
        t.append(s[pos:m.start()]); t.append(out.get(k, m.group(0))); pos = m.end()
    t.append(s[pos:])
    open(path, 'w', encoding='utf-8').write(''.join(t))
    return fixes


if __name__ == '__main__':
    n = 0
    for pre in sys.argv[1:]:
        g = SB.GRADES[pre.split('-')[0]]
        for f in sorted(glob.glob(os.path.join(SITE, pre + '*', 'index.html'))):
            d = lesson(f, g)
            if d: print(f.split(os.sep)[-2], ' '.join(d)); n += 1
    print(n, 'lessons changed')
