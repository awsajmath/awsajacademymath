#!/usr/bin/env python3
"""Corrections found when every assessment question was solved fresh (Tim, 22 Dec; handoff/assessment-check/STATUS.md).

Three parts, all safe to run again:
  1. a rule for every key: a decimal answer box shows its point (the filled red circle), read from the box's answer;
  2. a rule for "Circle all" online: each right choice is its own check (circle_all);
  3. the list tests/test_key_fixes.json, one entry per question. The question is found by its own words and picture (sig),
     so every quiz, unit test, domain test, step check and strand test that uses it gets the same correction:
       mark    the choices circled on the key           fill   what goes in each answer box of the key (null: as it is)
       pic     red words added on the key's pictures    note   the red answer row at the bottom of the card
       online  the online question and its answers      full   the whole answer in the teacher table
       student [old, new] pairs changed on the student's page and on the key (a question that could not be answered)

    python3 lessons/_kit/fix_test_keys.py             correct the pages and question lists, print what changed
    python3 lessons/_kit/fix_test_keys.py --check     exit 1 if anything is still to correct
    /tmp/v/bin/python lessons/_kit/fix_test_keys.py --pdf    also print the changed pages again (weasyprint 70.0)
Then the questions above the grade are swapped (swap_questions.py). The builders of the tests run all of it at the end (fix_built)."""
import glob, hashlib, html as H, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(B, '..', '..'))
TESTS = os.path.join(B, '..', 'tests')
TABLE = os.path.join(B, 'tests', 'test_key_fixes.json')
RED = '#c62828'
SWAPPED = {}                                                           # folder -> ids of the questions swapped in this run: their pictures are made again


PICK_CSS = f'<style>.pick.kc {{ outline: 0.9mm solid {RED}; outline-offset: 0.6mm; border-radius: 2mm; color: {RED}; }}</style>'


# ---------------------------------------------------------------- the cells of a page
def _end(h, i, tag='div'):
    d = 0
    for m in re.finditer(rf'<(/?){tag}\b', h[i:]):
        d += -1 if m.group(1) else 1
        if d == 0: return h.index('>', i + m.start()) + 1
    raise ValueError('no end')


def cells(h):
    """[(start, end)] of the questions of a page, in order."""
    return [(m.start(), _end(h, m.start())) for m in re.finditer(r'<div data-q="', h)]


def sig(c):
    """the question's own words and picture, without its number, code chip, sizes or styles."""
    c = re.sub(r'<span class="(?:num|ccss[^"]*|ktag)"[^>]*>[^<]*</span>|<div class="gap(?:b|fill)"[^>]*></div>', '', c)
    c = re.sub(r'\s(?:style|data-[a-z]+|id|class|width|height)="[^"]*"', '', c)
    return hashlib.md5(re.sub(r'\s+', ' ', c).encode()).hexdigest()[:12]


def number(c):
    m = re.search(r'<span class="num"[^>]*>([^<]*)<', c)
    return m.group(1).strip() if m else ''


# ---------------------------------------------------------------- the key of one question
def points(c):
    """rule 1: fill the circle where the decimal point goes."""
    def one(m):
        an, s = m.group(1), m.group(0)
        if 'class="kd"' not in s or 'dpt on' in s or '.' not in an: return s
        at, k = len(re.sub(r'\D', '', an.split('.')[0])), [0]
        def dot(_):
            k[0] += 1
            return '<span class="dpt on"></span>' if k[0] == at else '<span class="dpt"></span>'
        return re.sub(r'<span class="dpt"></span>', dot, s)
    return re.sub(r'<span class="box dstrip[^"]*" data-an="([^"]*)"[^>]*>(?:<span class="d[^"]*"[^>]*>(?:<span class="kd[^"]*"[^>]*>[^<]*</span>|[^<]*)</span>)*</span>', one, c)


def plain(t):
    t = re.sub(r'<span class="fn">(.*?)</span>\s*<span class="fd">(.*?)</span>', r' \1/\2', t)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', t))).strip()


CHOICE = re.compile(r'<span (?:class="(?P<cls>(?:ch|pick)\b[^"]*)"[^>]*|style="display:inline-block;border:1px solid #8a939d[^>]*)>')
RING = f';outline:0;border:3px solid {RED};border-radius:50%;color:{RED}'


def mark(c, want):
    """circle exactly these choices ("Yes", or "2:Yes" for the second Yes)."""
    seen, hit = {}, set()
    out, pos = [], 0
    for m in CHOICE.finditer(c):
        e = _end(c, m.start(), 'span'); t = plain(c[m.end():e]); seen[t] = seen.get(t, 0) + 1
        w = t if t in want else f'{seen[t]}:{t}' if f'{seen[t]}:{t}' in want else None
        tag = m.group(0).replace(RING, '').replace(' style=""', '')
        if m.group('cls') is not None:
            tag = tag.replace(f'class="{m.group("cls")}"', 'class="' + re.sub(r'\s*\bkc\b', '', m.group('cls')) + (' kc' if w else '') + '"')
        if w:
            hit.add(w)
            tag = re.sub(r'style="([^"]*)"', lambda x: f'style="{x.group(1)}{RING}"', tag) if 'style="' in tag else tag[:-1] + f' style="{RING}">'
        out += [c[pos:m.start()], tag]; pos = m.end()
    miss = [w for w in want if w not in hit]
    if miss: raise ValueError(f'no choice {miss}; choices {list(seen)}')
    return ''.join(out) + c[pos:]


SVG = re.compile(r'<svg\b.*?</svg>', re.S)
FILLED = re.compile(r'<g class="kf".*?</g>', re.S)


def boxes(c):
    b = SVG.sub(lambda m: ' ' * len(m.group(0)), c)
    return [(m.start(), _end(c, m.start(), 'span')) for m in re.finditer(r'<span (?:data-an="[^"]*" )?class="box\b', b)]


def fill(c, new):
    bs = boxes(c)
    if len(bs) != len(new): raise ValueError(f'{len(bs)} boxes, {len(new)} answers')
    for (a, z), an in reversed(list(zip(bs, new))):
        if an is None: continue
        b, an = c[a:z], str(an); n = len(re.findall(r'<span class="dc"', b)); ds = re.sub(r'\D', '', an)
        if 'dstrip' in b and n == len(ds) and re.fullmatch(r'[\d.,:]+', an):
            it = iter(ds)
            b = re.sub(r'<span class="dc">(?:<span class="kd">[^<]*</span>)?</span>', lambda m: f'<span class="dc"><span class="kd">{next(it)}</span></span>', b)
            b = points(re.sub(r'data-an="[^"]*"', f'data-an="{an}"', b).replace('dpt on', 'dpt'))
        else:                                                          # one red answer over the whole box, at a size that fits
            tag = re.sub(r'data-an="[^"]*"', f'data-an="{H.escape(an)}"', re.match(r'<span [^>]*>', b).group(0))
            fs = '' if len(an) <= 4 else f' style="font-size:{max(.4, 4 / len(an)):.2f}em"'
            keep = '' if 'dstrip' not in b else re.sub(r'<span class="k(?:d|an)"[^>]*>.*?</span>', '', re.sub(r'^<span [^>]*>|</span>$', '', b))
            if '"box dstrip' in tag and 'position:relative' not in tag: tag = tag.replace('style="', 'style="position:relative;', 1)
            b = f'{tag}{keep}<span class="kan"{fs}>{H.escape(an, quote=False)}</span></span>'
        c = c[:a] + b + c[z:]
    return c


def pic(c, adds):
    """[{"svg": 0, "x":, "y":, "t": "50", "size": 24}] or {"svg": 0, "raw": "<circle .../>"}: red marks on the key's picture."""
    for p in adds:
        sv = list(SVG.finditer(c))[p.get('svg', 0)]
        raw = p.get('raw') or (f'<text x="{p["x"]}" y="{p["y"]}" font-family="Andika, sans-serif" font-weight="700" font-size="{p.get("size", 24)}" '
                               f'fill="{RED}" text-anchor="{p.get("anchor", "middle")}">{H.escape(str(p["t"]), quote=False)}</text>')
        z = sv.end() - 6
        if raw not in sv.group(0): c = c[:z] + raw + c[z:]
    return c


def note(c, t):
    t = H.escape(t, quote=False)
    if not t.startswith('Answer'): t = 'Answer: ' + t
    c2, n = re.subn(r'(<div class="knote[^"]*">).*?(</div>)', lambda m: m.group(1) + t + m.group(2), c, flags=re.S)
    if n: return c2
    if re.search(r'\bkr"', c[:c.index('>')]): return c                  # a finished key: its boxes say it all (key_fill/apply.py took the line off)
    c = re.sub(r'class="([^"]*)"', r'class="\1 kr"', c, count=1)
    row = f'<div class="knote krow">{t}</div>'
    if '<div class="mleft">' in c and 'mstep' in c[:300]:
        e = _end(c, c.index('<div class="mleft">')); return c[:e - 6] + row + c[e - 6:]
    return c[:-6] + row + c[-6:]


SIZE = re.compile(r'width:([\d.]+)px;height:([\d.]+)px;$')


def shrink(c, w, h, nw, nh):
    """the builder drew the same picture (same shape) at another size this time: still never wider than the size that fits."""
    def one(m):
        x, y = float(m.group(1)), float(m.group(2))
        return m.group(0) if abs(x / y - w / h) > .02 * w / h or x <= nw + .5 else f'width:{nw:.3f}px;height:{nh:.3f}px;'
    return re.sub(r'width:([\d.]+)px;height:([\d.]+)px;', one, c)


def other_size(old, c):
    """the same answer line as the builder drew it at another size this time (a page with other questions beside it), or None."""
    if not old.startswith('<p class="ans'): return None
    m = re.search(re.sub(r'\d+(?:\\\.\d+)?mm', lambda _: r'[\d.]+mm', re.escape(old)), c)
    return m and m.group(0)


def student(c, pairs, strict=True):
    for old, new in pairs or []:
        if old in new and new in c: continue                           # already added
        if old in c: c = c.replace(old, new)
        elif SIZE.match(old) and SIZE.match(new): c = shrink(c, *map(float, SIZE.match(old).groups()), *map(float, SIZE.match(new).groups()))
        elif other_size(old, c): c = c.replace(other_size(old, c), new)
        elif strict and new not in c and not re.match(r'(width|height|font-size)\b', old): raise ValueError(f'not on the page: {old[:80]}')
    return c


def same_pictures(s, k):
    """a key picture drawn less than a quarter as wide as the student's (too small to see) takes the student's size."""
    A, B = (list(re.finditer(r'(<svg data-wp[^>]*?)width:([\d.]+)px;height:([\d.]+)px;', x)) for x in (s, k))
    if len(A) != len(B): return k
    for a, b in reversed(list(zip(A, B))):
        if float(b.group(2)) * 4 < float(a.group(2)):
            k = k[:b.start()] + f'{b.group(1)}width:{a.group(2)}px;height:{a.group(3)}px;' + k[b.end():]
            k = re.sub(r'<div class="gapb"[^>]*></div>', '', k)
            k = re.sub(r'(<span class="ch[^"]*")>', r'\1 style="font-size:calc(20pt * var(--fs) * var(--k) * .8);min-width:0 !important;min-height:0 !important">', k)      # the ring makes a choice wider: they still fit side by side
    return k


LINE = re.compile(r'<p class="ans\b[^>]*>.*?</p>', re.S)


def words(x):
    """the words of an answer line, without what is in its boxes."""
    for a, z in reversed(boxes(x)): x = x[:a] + '_' + x[z:]
    return plain(x)


def same_line(c, pairs):
    """a key whose answer line still asks the old question ("47,500 mm = __ m") takes the student's new line, blank: fill() writes the answer."""
    for old, new in pairs or []:
        if not (LINE.fullmatch(old) and LINE.fullmatch(new)) or words(old) == words(new): continue
        c = LINE.sub(lambda m: new if words(m.group(0)) == words(old) else m.group(0), c)
    return c


def key_cell(c, e, done=False):
    if not done:                                                       # the page already has the new wording: its key too
        c = student(c, e.get('student'), False)
        c = student(c, e.get('student_key'), False)
    else: c = student(c, [p for p in e.get('student') or [] if SIZE.match(p[0])], False)     # only the size, which the builder may have changed
    if e.get('fill'): c = same_line(c, e.get('student'))
    if 'mark' in e: c = mark(c, e['mark'])
    if e.get('fill'): c = fill(c, e['fill'])
    if e.get('pic'): c = pic(c, e['pic'])
    if e.get('note') == '': c = re.sub(r'<div class="knote[^"]*">.*?</div>', '', c, flags=re.S)
    elif e.get('note'): c = note(c, e['note'])
    return points(c)


# ---------------------------------------------------------------- the online question and the teacher table
def online(it, e):
    o = e.get('online') or {}
    for k in ('form_prompt', 'kind', 'answer', 'accept', 'scoring', 'choices', 'form', 'multi'):
        if k in o:
            if o[k] is None: it.pop(k, None)
            else: it[k] = o[k]
    if e.get('prompt'):
        for k in ('help', 'read_aloud'):                                # new words: read aloud too
            t = it.get(k)
            if not t or e['prompt'] in t: continue
            old = next((o for o in (it.get('prompt'), e.get('q')) if o and o in t), None)
            it[k] = t.replace(old, e['prompt']) if old else re.sub(r'^Say: "[^"]*"', lambda m: f'Say: "{e["prompt"]}"', t)
        it['prompt'] = e['prompt']
    if e.get('say'): it['help'] = it['read_aloud'] = e['say']
    if 'line' in e:                                                     # the answer line on the page changed
        it['answer_line'] = e['line'] or None
        for k in ('help', 'read_aloud'):
            if it.get(k): it[k] = re.sub(r' Read the answer line: "[^"]*"\.', f' Read the answer line: "{e["line"].replace("___", "blank")}".' if e['line'] else '', it[k])
    if e.get('full'): it['answer_full'] = it['paper_answer'] = e['full']


def circle_all(it):
    """rule 2: "Circle all ..." online has one check mark for each right choice, not one long answer that is no choice."""
    ch, ac = it.get('choices') or [], it.get('accept') or []
    if it.get('kind') != 'choice' or it.get('multi') or not ch or any(a in ch for a in ac): return
    t = str(it.get('answer', '')); right = [c for c in ch if re.search(rf'(?<![\w/.,]){re.escape(c)}(?!\w|[/.,]\d)', t)]
    if len(right) > 1 and not re.sub(r'\band\b|[\s,;]', '', re.sub('|'.join(map(re.escape, sorted(right, key=len, reverse=True))), '', t)):
        it.update(answer='; '.join(right), accept=right, multi=True)


def say_blanks(it):
    """rule 3: a blank in the question is read as "blank", not left out ("The is bigger than the")."""
    p = str(it.get('prompt') or '')
    if '___' not in p: return
    rx = r'\s*'.join('(?:blank)?' if w == '___' else re.escape(w) + ('?' if re.fullmatch(r'\W', w) else '') for w in re.findall(r'___+|\w+|[^\w\s]', p.replace('_' * 4, '___')))
    for k in ('help', 'read_aloud'):
        t = it.get(k) or ''
        if 'blank' in t or '___' in t: continue
        it[k] = re.sub(rx + r'\.?', lambda m: p.replace('___', 'blank'), t, count=1)


def teacher_row(h, num, e, say=None):
    """the question's row in the key's teacher table: its answer and what counts as right."""
    o = e.get('online') or {}
    typed = [a for a in o.get('accept') or [] if o.get('form') != 'paper']
    if not (e.get('full') or typed or say): return h
    i = h.find('<div class="knotes"')
    if i < 0: return h
    for t in re.finditer(r'<table class="kt">.*?</table>', h[i:], re.S):
        tb = t.group(0); hd = [plain(x) for x in re.findall(r'<th\b[^>]*>(.*?)</th>', tb, re.S)]
        if 'Answer' not in hd: continue
        for r in re.finditer(r'<tr><td class="n">([^<]*)</td>.*?</tr>', tb, re.S):
            if r.group(1).strip() != num: continue
            td = list(re.finditer(r'(<td\b[^>]*>)(.*?)(</td>)', r.group(0), re.S)); row = r.group(0)
            put = {}
            if e.get('full'): put[hd.index('Answer')] = e['full']
            c = next((k for k, x in enumerate(hd) if x.startswith(('Counts as right', 'Accepted forms'))), None)
            if c is not None and typed: put[c] = ('all of: ' if o.get('multi') else '') + ' · '.join(typed[:4])
            if say:
                k = next((j for j, x in enumerate(hd) if x.startswith(('Read aloud', 'Read-aloud'))), -1)        # new words: the teacher reads the new ones
                if 0 <= k < len(td) and plain(td[k].group(2)) != say: row = row[:td[k].start(2)] + H.escape(say) + row[td[k].end(2):]; td = list(re.finditer(r'(<td\b[^>]*>)(.*?)(</td>)', row, re.S))
            for k in sorted(put, reverse=True):
                if k < len(td): m = td[k]; row = row[:m.start()] + m.group(1) + H.escape(str(put[k]), quote=False) + m.group(3) + row[m.end():]
            a = i + t.start() + r.start()
            return h[:a] + row + h[a + len(r.group(0)):]
    return h


def forms(J, d):
    """[(form file name, [items in the page's order])] of one items.json."""
    out = []
    if 'forms' in J:
        for f, F in J['forms'].items(): out.append((f, [i for s in F['sections'] for i in s['items']]))
        return out
    p1 = (J.get('part1') or {}).get('items') or []
    for V in J['versions'].values():
        for f, F in V['forms'].items():
            base = f if J.get('kind') == 'domain' else os.path.basename(F.get('paper') or f)[:-4]
            out.append((base, F['items'], p1 if base.endswith('pre') else []))
    return [(x[0], x[1], x[2]) for x in out]


def fix_dir(d, table, write=True, log=print):
    """correct one assessment folder. Returns the changed pages."""
    import swap_questions as S
    SW, swapped = S.load(), []
    jf = os.path.join(d, 'items.json'); s = open(jf, encoding='utf-8').read(); J = json.loads(s); before = json.dumps(J); changed = []
    for f in forms(J, d):
        base, its, p1 = f[0], list(f[1]), list(f[2]) if len(f) > 2 else []
        bf, kf = os.path.join(d, base + '.html'), os.path.join(d, base + '-key.html')
        if not (os.path.exists(bf) and os.path.exists(kf)): continue
        g, h = (open(p, encoding='utf-8').read() for p in (bf, kf)); g0, h0 = g, h
        cg, ch = cells(g), cells(h)
        if len(cg) != len(ch): raise ValueError(f'{kf}: {len(ch)} questions, the student page has {len(cg)}')
        for (a, z), (ka, kz) in list(zip(cg, ch))[::-1]: h = h[:ka] + same_pictures(g[a:z], h[ka:kz]) + h[kz:]
        ch = cells(h)
        if len(cg) > len(its): its = p1 + its
        for it in its: circle_all(it); say_blanks(it)
        rows = []
        for n in range(len(cg) - 1, -1, -1):
            (a, z), (ka, kz) = cg[n], ch[n]; c = g[a:z]; e = table.get(sig(c))
            if e is None:
                h = h[:ka] + points(h[ka:kz]) + h[kz:]
                if n < len(its) and '___' in str(its[n].get('prompt')): rows.append((number(c), {}, its[n].get('read_aloud')))
                continue
            try:
                g = g[:a] + student(c, e.get('student')) + g[z:]
                k = h[ka:kz]; bare = FILLED.sub('', k)                   # the answers key_fill wrote in the picture's boxes stay when nothing else changes
                k2 = key_cell(bare, e, sig(c) == e.get('sig_now')); h = h[:ka] + (k if k2 == bare else k2) + h[kz:]
            except ValueError as x: raise ValueError(f'{os.path.basename(d)}/{base} question {number(c)}: {x}')
            if n < len(its): online(its[n], e)
            new = 'line' in e or e.get('prompt') or n < len(its) and '___' in str(its[n].get('prompt'))
            rows.append((number(c), e, its[n].get('read_aloud') if new and n < len(its) else None))
        for num, e, say in rows: h = teacher_row(h, num, e, say)
        places = SW.get((os.path.basename(d), base))
        if places:                                                     # questions above the grade: another one in their place (swap_questions.py)
            tg = J.get('grade') or (re.search(r'-(pk|k|g\d)$', os.path.basename(d)) or re.search(r'^(pk|k|g\d)-', os.path.basename(d)) or ['', ''])[1]
            g, h, ids = S.swap_form(g, h, its, places, os.path.basename(d), tg)
            swapped += ids
        h = re.sub(r'(<span class="mixw">\d+</span>)(?=\d)', r'\1&nbsp;', h)                                       # "1 5/7" on the key, not "15/7"
        if 'class="pick kc"' in h and '.pick.kc' not in h: h = h.replace('</head>', PICK_CSS + '</head>', 1)   # the ring was in the page, not drawn
        for p, t, t0 in ((bf, g, g0), (kf, h, h0)):
            if t != t0:
                changed.append(os.path.relpath(p, ROOT))
                if write: open(p, 'w', encoding='utf-8').write(t)
    if json.dumps(J) != before:
        changed.append(os.path.relpath(jf, ROOT))
        if write:
            m = re.match(r'\{\n( +)', s)
            open(jf, 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=len(m.group(1)) if m else None,
                                                             separators=None if m or '": ' in s[:200] else (',', ':')) + ('\n' if s.endswith('\n') else ''))
    if swapped and write: SWAPPED.setdefault(os.path.abspath(d), set()).update(swapped)
    return changed


def pictures(d, table):
    """the online pictures (img/<id>.png) of the questions whose drawing was corrected, made again from the student's page."""
    J, todo = json.load(open(os.path.join(d, 'items.json'), encoding='utf-8')), {}
    for f in forms(J, d):
        p = os.path.join(d, f[0] + '.html')
        if not os.path.exists(p): continue
        g = open(p, encoding='utf-8').read(); cs = cells(g); its = list(f[1])
        if len(f) > 2 and len(cs) > len(its): its = list(f[2]) + its
        for (a, z), it in zip(cs, its):
            e = table.get(sig(g[a:z]))
            if it['id'] in SWAPPED.get(os.path.abspath(d), ()) and '/img/' in str(it.get('image')) or e and re.search(r'<(?:text|rect|line|path|circle|g|svg|polygon)\b|</text>|\bx="|\d,\d+\.\d', str(e.get('student') or '')) and '/img/' in str(it.get('image')):
                sv = max(SVG.findall(g[a:z]), key=len, default='')
                if sv: todo[it['id']] = dict(svg=re.sub(r'(<svg\b[^>]*?) style="[^"]*"', r'\1', sv, count=1), work=it.get('answer_line'))
    if not todo: return 0
    sys.path.insert(0, B)
    import render_unit_test as RU
    keep = RU.slug, RU.answer_line
    RU.slug, RU.answer_line = (lambda u: u), (lambda w: w)
    try: RU.export_images(os.path.basename(d), todo)
    finally: RU.slug, RU.answer_line = keep
    return len(todo)


def fix_built(d, fc=None):
    """the builders call this last, once a folder's items.json is written: its pages, keys and list corrected, the changed PDFs printed again."""
    d = os.path.abspath(d); sys.path.insert(0, B)
    import fix_box_sums as F, fix_box_words as W                      # their corrections first: the list knows a question as they leave it
    ch = F.main(only=os.path.relpath(d, ROOT) + '/') + W.fix_tests(only=os.path.basename(d))
    ch = list(dict.fromkeys(ch + fix_dir(d, load())))
    if any(f.endswith('.html') for f in ch):
        F.reprint([f for f in ch if f.endswith('.html')])
    if ch: pictures(d, load())
    return ch


def load():
    """the list, found by a question as it was and as it is now."""
    if not os.path.exists(TABLE): return {}
    out = {}
    for e in json.load(open(TABLE, encoding='utf-8'))['fixes']:
        out[e['sig']] = e
        if e.get('sig_now'): out[e['sig_now']] = e
    return out


def main(write=True, only=()):
    table, out = load(), []
    for jf in sorted(glob.glob(os.path.join(TESTS, '*', 'items.json'))):
        d = os.path.dirname(jf)
        if only and os.path.basename(d) not in only: continue
        out += fix_dir(d, table, write)
    print(*out, sep='\n'); print(len(out), 'files', 'corrected' if write else 'to correct')
    return out


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--check' in sys.argv: sys.exit(1 if main(False, args) else 0)
    ch = main(True, args)
    if '--pdf' in sys.argv:
        sys.path.insert(0, B)
        import fix_box_sums as F
        F.reprint([f for f in ch if f.endswith('.html')])
        for d in sorted({os.path.dirname(f) for f in ch}): pictures(os.path.join(ROOT, d), load())
