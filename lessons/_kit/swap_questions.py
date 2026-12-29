#!/usr/bin/env python3
"""Questions above the grade, or asked before they are taught, swapped for one at the right grade (Tim, 22 Dec: "Swap them all").

tests/test_swaps.json holds
  questions  id -> the new question: its student cell, its key cell, its online item
  places     one entry per question swapped: folder, form, was (the old question by its words and picture, fix_test_keys.sig),
             q (the new question), at (only the question with this printed number, when a form asks the old one twice), fit / kfit (size of the picture and of the answer line on the student page / key), week, pacings, refit (true: this printed number n gets the new size again when it is already swapped)
fix_test_keys.fix_dir calls swap_form for each form, after its own corrections, so a rebuilt assessment gets the same swaps.
Safe to run again: a place whose old question is gone is left alone. Number, id, section and skill of the question stay."""
import html as H, json, os, re

B = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(B, 'tests', 'test_swaps.json')
KEEP = ('id', 'n', 'section', 'review_of', 'skill', 'step', 'grade', 'rung', 'blocks', 'pacings', 'reuse', 'next', 'points', 'picture_ref')


def load():
    if not os.path.exists(TABLE): return {}
    T = json.load(open(TABLE, encoding='utf-8')); out = {}
    for p in T['places']:
        q = T['questions'][p['q']]
        out.setdefault((p['dir'], p['form']), {})[p['was']] = dict(p, **{'Q': q})
    return out


def grade(g):
    g = str(g or ''); return 0 if g[:1] in 'KP' else int(re.sub(r'\D', '', g) or 9)


def scaled(c, fit):
    """the picture at fit[0] and the answer line at fit[1] of their own size."""
    s, t = fit
    def svg(m):
        def st(x):
            y = re.sub(r'min-height:[^;"]*;?', '', x.group(1))
            y = re.sub(r'(?<![-\w])(width|height):([\d.]+)px', lambda n: f'{n.group(1)}:{float(n.group(2)) * s:.1f}px', y)
            y = 'overflow:visible;' + y                                 # a mark that stands out of the picture is not cut
            return f' style="{y}"'
        return re.sub(r' style="([^"]*)"', st, m.group(0), count=1)
    c = re.sub(r'<svg\b[^>]*>', svg, c)
    c = re.sub(r'<div class="gapb"[^>]*></div>', '', c)
    tall = lambda m: f'<div class="vis" style="min-height:{(re.search(r"(?<![-w])height:([.0-9]+)px", m.group(1)) or [0, 0])[1]}px !important;margin-top:4px">{m.group(1)}'
    c = re.sub(r'<div class="vis">(<svg\b[^>]*>)', tall, c)                 # never less than its picture, or the picture stands on the words
    c = c.replace('<div class="vis">', '<div class="vis" style="min-height:0 !important;margin-top:4px">')
    if t != 1:
        small = lambda m: re.sub(r'var\(--bh\)', f'(var(--bh) * {t:g})', re.sub(r'([\d.]+)mm', lambda n: f'{float(n.group(1)) * t:.2f}mm', m.group(0)))
        c = re.sub(r'<p class="ans\b.*?</p>', small, c, flags=re.S)
        c = re.sub(r'(--csq:|6\.4 \* )([\d.]+)mm', lambda n: f'{n.group(1)}{float(n.group(2)) * t:g}mm', c)      # the squared paper of the question
        c = re.sub(r'(<span class="ch[^"]*")>', rf'\1 style="font-size:calc(20pt * var(--fs) * var(--k) * {t:g})">', c)
    return c


def cell(old, new, fit, g, gap=0):
    """the new question in the place of the old one: same number and place on the page."""
    a = lambda p, x, d='': (re.search(p, x) or [None, d])[1]
    dq, cls = a(r'data-q="([^"]*)"', old), a(r'class="([^"]*)"', old).split()
    nc = a(r'class="([^"]*)"', new).split(); LAY = ('kr', 'calcA', 'sidel', 'stack')      # how the question itself is laid out; its size on the page is the old one's
    cls = [x for x in cls if x not in LAY] + [x for x in LAY if x in nc and (x != 'calcA' or x in cls)]      # calcA prints wider than its place, so it is not brought in
    new = scaled(new, fit)
    new = re.sub(r'^<div data-q="[^"]*" class="[^"]*"', f'<div data-q="{dq}" class="{" ".join(cls)}"', new)
    new = re.sub(r'(<span class="num"[^>]*>)[^<]*', lambda m: m.group(1) + a(r'<span class="num"[^>]*>([^<]*)', old), new, count=1)
    if gap:                                                            # as tall as the old question, so nothing else on the page moves
        i = new.find('<div class="knote'); i = i if i > 0 else len(new) - 6
        new = f'{new[:i]}<div class="gapb" style="height:{gap}px"></div>{new[i:]}'
    chip = re.search(r'(<span class="ccss[^"]*"[^>]*>)([^<]*)', new)
    if chip:
        codes = re.sub(r'^Review · ', '', chip.group(2))
        if max(grade(x) for x in codes.split(' · ')) >= g and f'>Review · {codes}<' not in old: new = new[:chip.start(2)] + codes + new[chip.end(2):]
    return new


def say(it, old):
    """the read-aloud line, in the way this assessment writes it."""
    r = it.get('read_aloud') or ''
    if str(old).startswith('Say:') == r.startswith('Say:'): return r
    ch = it.get('choices') or []
    if str(old).startswith('Say:'):
        return f'Say: "{it["prompt"]}"' + (' Point to the picture.' if it.get('picture') else '') + (' Read the choices: ' + ', '.join(f'"{c}"' for c in ch) + '.' if ch else '') + ' Do not read out numbers that are only in the picture.'
    return it['prompt'] + (f' Is it {", ".join(ch[:-1])} or {ch[-1]}?' if len(ch) > 1 else '')


def item(it, p, slug):
    Q = p['Q']['item']; old = dict(it); same = old['source_lesson']['id'] == Q['source_lesson']['id']
    for k in list(it):
        if k not in KEEP and k not in Q and k not in ('review', 'ccss_label', 'image'): it.pop(k)
    for k, v in Q.items():
        if k not in KEEP and k not in ('source_lesson', 'image', 'review', 'ccss_label', 'help', 'read_aloud'): it[k] = v
    line = say(Q, old.get('read_aloud')); it['help'] = it['read_aloud'] = line
    rev = bool(old.get('review')) and old.get('ccss') == Q['ccss']         # still a review question: the same standard, new numbers
    if 'ccss_label' in old: it['ccss_label'] = ('Review · ' if rev else '') + ' · '.join(Q['ccss'])
    if 'review' in old: it['review'] = rev
    L = {k: Q['source_lesson'].get(k) for k in old['source_lesson'] if k in Q['source_lesson'] or k == 'slug'}
    if 'slug' in old['source_lesson']: L['slug'] = Q['source_lesson']['url'].strip('/').split('/')[-1]
    L['week'] = old['source_lesson'].get('week') if same else p.get('week') or ''
    it['source_lesson'] = L
    if p.get('pacings') and 'pacings' in old and not same: it['pacings'] = p['pacings']
    if 'reuse' in old: it['reuse'] = 'swapped in for a question above the grade or not taught yet'
    if 'image' in old or 'image' in Q:
        it['image'] = f'/lessons/tests/{slug}/img/{it["id"]}.png' if Q.get('picture') and 'picture_ref' not in old else None
    if 'picture_ref' in old and not Q.get('picture'): it['picture_ref'] = None
    return old


def frac(t):
    return re.sub(r'(?<![\d/])(\d+)/(\d+)(?![\d/])', r'<span class="sfrac"><span class="fn">\1</span><span class="fd">\2</span></span>', H.escape(str(t), quote=False))


def row(h, num, it, old, p):
    """the question's row in the teacher table, and "What to do next" of a quiz."""
    from fix_test_keys import plain
    i = h.find('<div class="knotes"')
    if i < 0: return h
    L, url = it['source_lesson'], '../../' + it['source_lesson']['url'].split('/lessons/')[-1]
    same = old['source_lesson']['id'] == L['id']
    link = f'<a href="{url}">{H.escape(L["title"], quote=False)}</a>'
    w = str(p.get('week') or '')
    when = f'{w} of the pathway' if w.startswith('Week') else f'Taught in {w}' if w else 'Another lesson of this grade'
    for t in re.finditer(r'<table class="kt">.*?</table>', h[i:], re.S):
        tb = t.group(0); hd = [plain(x) for x in re.findall(r'<th\b[^>]*>(.*?)</th>', tb, re.S)]
        if 'Answer' not in hd: continue
        r = next((r for r in re.finditer(r'<tr><td class="n">([^<]*)</td>.*?</tr>', tb, re.S) if r.group(1).strip() == num), None)
        if not r: continue
        td = list(re.finditer(r'(<td\b[^>]*>)(.*?)(</td>)', r.group(0), re.S)); rw = r.group(0); put = {}
        for k, x in enumerate(hd):
            if x == 'Answer': put[k] = frac(it['answer_full'])
            elif x.startswith(('Counts as right', 'Accepted')):
                put[k] = H.escape(('all of: ' if it.get('multi') else '') + ' · '.join(map(str, (it.get('accept') or [it['answer']])[:4])), quote=False)
            elif x == 'CCSS': put[k] = '<br>'.join(it['ccss'])
            elif x == 'Paced' and not same: put[k] = f'<b>{" ".join(it.get("pacings") or [])}</b>'
            elif x.startswith('Read'): put[k] = H.escape(it['read_aloud'])
            elif x.startswith('Source lesson'):
                sub = plain((re.search(r'<span style="color:#555">(.*?)</span>', td[k].group(2), re.S) or [0, ''])[1])
                bits = sub.split(' · '); how = ', ' + it['how'] if ', ' in bits[-1] else ''
                pre = bits[:-1] if same else [b for b in bits[:-1] if b.startswith('skill')] if len(bits) > 2 else [when] if p.get('week') else []
                put[k] = f'{link}<br><span style="color:#555">{" · ".join(pre + [L["problem"] + how])}</span>'
        for k in sorted(put, reverse=True): m = td[k]; rw = rw[:m.start()] + m.group(1) + put[k] + m.group(3) + rw[m.end():]
        a = i + t.start() + r.start(); h = h[:a] + rw + h[a + len(r.group(0)):]
        break
    if same: return h
    n = h.find('<table class="nx">', i)
    if n < 0: return h
    z = h.index('</table>', n); tb = h[n:z]; rows = re.findall(r'<tr><td><b>.*?</tr>', tb, re.S); out = []; done = False
    new = lambda q: (f'<tr><td><b>{q}</b></td><td>{link}<br><span style="color:#555">{when}</span></td><td>Review {link} in the Short lesson Review part, or use its support pills with those students.</td>'
                     f'<td>Teach {link} again to the whole class before going on.</td></tr>')
    for x in rows:
        q = re.search(r'<b>(.*?)</b>', x)[1].split(', ')
        if num in q:
            q.remove(num)
            if q: out.append(x.replace(re.search(r'<b>.*?</b>', x)[0], f'<b>{", ".join(q)}</b>', 1))
        else: out.append(x)
    for k, x in enumerate(out):
        if f'href="{url}"' in x and not done:
            q = sorted(re.search(r'<b>(.*?)</b>', x)[1].split(', ') + [num], key=int); done = True
            out[k] = x.replace(re.search(r'<b>.*?</b>', x)[0], f'<b>{", ".join(q)}</b>', 1)
    if not done: out.append(new(num))
    out.sort(key=lambda x: int(re.search(r'<b>(\d+)', x)[1]))
    head = tb[:tb.index(rows[0])]
    return h[:n] + head + ''.join(out) + h[z:]


def swap_form(g, h, its, places, slug, tg):
    """swap the questions of one form: (student page, key page, [item ids swapped])."""
    from fix_test_keys import cells, sig, number, FILLED
    done = []
    cg, ch = cells(g), cells(h)
    again = {(sig(p['Q']['student']), str(p['n'])): p for p in places.values() if p.get('refit')}
    for n in range(len(cg) - 1, -1, -1):
        (a, z), (ka, kz) = cg[n], ch[n]; c = g[a:z]; p = places.get(sig(c))
        r = again.get((sig(c), str(number(c)))) if n < len(its) else None
        if r:                                                          # already swapped, its size corrected since
            gr = grade(its[n].get('grade') or tg)
            g = g[:a] + cell(c, r['Q']['student'], r['fit'], gr, r.get('gap')) + g[z:]
            k = h[ka:kz]; bare = FILLED.sub('', k); k2 = cell(bare, r['Q']['key'], r['kfit'], gr, r.get('kgap'))
            h = h[:ka] + (k if k2 == bare else k2) + h[kz:]            # (the answers key_fill wrote in the picture's boxes stay)
            continue
        if not p or n >= len(its) or str(p.get('at') or number(c)) != str(number(c)): continue
        num = number(c); old = item(its[n], p, slug); gr = grade(its[n].get('grade') or tg)
        g = g[:a] + cell(c, p['Q']['student'], p['fit'], gr, p.get('gap')) + g[z:]
        h = h[:ka] + cell(h[ka:kz], p['Q']['key'], p['kfit'], gr, p.get('kgap')) + h[kz:]
        done.append((num, its[n], old, p))
    for num, it, old, p in done: h = row(h, num, it, old, p)
    return g, h, [d[1]['id'] for d in done]
