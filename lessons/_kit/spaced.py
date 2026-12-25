"""Spaced warm-ups (Teacher, Nov 24: "spaced warm-ups similar to Corbett Maths Primary 5-a-day, for all grades: tag
every problem by standard, and draw warm-ups from last week, last month and last term"). See SPACED.md.

Each lesson's page 1 warm-up has 4 rows; each row has a ★ Try this side (low) and a ★★ Challenge side (high).
  row 1: last week (1 week back)        row 2: last month (2 to 4 weeks back)
  row 3: last term (5 or more weeks back, or the grade below in the same strand early in the year)
  row 4: a bare fluency calculation from earlier work
Every row has its own standard, never today's. Low and high sides share a standard (high = more stars).
Items come from the earlier lessons' own problems (check, I Do, We Do, You Do, exit, and their hand-made warm-ups),
so the pictures are our own. A row with no history keeps the lesson's hand-made row. Same input, same output.

apply(LESSONS) is called by lessons.py after the defs load (SPACED=0 in the environment turns it off).
python3 spaced.py --schedule   rebuilds schedule.json from the site pacing data (handoff/scripts/pacing.json)
python3 spaced.py --report     prints the pool, the schedule and each lesson's chosen rows
"""
import html as _h
import json
import os
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEDULE = os.path.join(HERE, 'schedule.json')
PACING = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GKEY = {'PK4': 'PK', 'Kindergarten': 'K'}
BOX = '<span class="box"></span>'
SBOX = '<span class="box sm"></span>'


def gkey(L):
    g = L.get('grade', '')
    return GKEY.get(g, g.replace('Grade ', 'G'))


def _norm(s):
    s = s.lower().replace('recognise', 'recognize').replace('subitise', 'subitize').replace('-digit', 'digit')
    return re.sub(r'[^a-z0-9]', '', s)


# ---------------------------------------------------------------- schedule
def build_schedule(path=PACING):
    """The site's pacing (standard track): per grade, every step in teaching order with its week and standards."""
    P = json.load(open(path, encoding='utf-8'))
    out = {'source': 'site pacing data (index.html), standard track', 'weekDates': P.get('weekDates', {}), 'grades': {}}
    for g, G in P['grades'].items():
        steps = []
        for w in G['weeks']:
            for s in w['t'].get('standard', {}).get('st', []):
                if s.get('n'): steps.append([int(w['wk'][1:]), s['n'], s.get('c', [])])
        out['grades'][g] = steps
    return out


def load_schedule():
    try:
        return json.load(open(SCHEDULE, encoding='utf-8'))
    except Exception:
        try: return build_schedule()
        except Exception: return {'grades': {}}


def week_map(LESSONS, S=None):
    """lesson id -> (grade key, week, order). A title taught in several weeks counts at its first week.
    Lessons whose title is not in the pacing get week None (put last, reported)."""
    S = S or load_schedule()
    first = {}
    for g, steps in S.get('grades', {}).items():
        for i, (wk, n, c) in enumerate(steps):
            first.setdefault((g, _norm(n)), (wk, i))
    out = {}
    for L in LESSONS:
        g = gkey(L)
        wk, i = first.get((g, _norm(L.get('title', ''))), (None, 10 ** 6))
        out[L['id']] = (g, wk, i)
    return out


# ---------------------------------------------------------------- tags
def codes(ccss):
    return [c.strip() for c in re.split(r'[,;]', ccss or '') if c.strip()]


def strand(code, g=None):
    """A short strand name (the warm-up tag) from a CCSS code."""
    m = re.match(r'(K|\d)\.([A-Z]+)\.([A-Z])\.(\d+)', code or '')
    if not m: return 'Number'
    gr, dom, cl, n = m.group(1), m.group(2), m.group(3), int(m.group(4))
    if dom == 'CC': return 'Counting'
    if dom == 'NF': return 'Fractions'
    if dom == 'MD': return 'Measure'
    if dom == 'NS': return 'Factors and multiples'
    if dom == 'G': return 'Coordinates' if gr == '5' else 'Shapes'
    if dom == 'OA':
        if gr in 'K12': return 'Multiply' if (gr == '2' and cl == 'C') else 'Add and subtract'
        if gr == '3': return 'Multiply and divide'
        if gr == '4': return {'A': 'Multiply and divide', 'B': 'Factors and multiples', 'C': 'Patterns'}[cl] if cl in 'ABC' else 'Multiply and divide'
        if gr == '5': return 'Expressions' if cl == 'A' else 'Patterns'
    if dom == 'NBT':
        if gr == 'K': return 'Place value'
        if gr == '1': return {'A': 'Counting', 'B': 'Place value'}.get(cl, 'Place value' if n == 5 else 'Add and subtract')
        if gr == '2': return 'Place value' if cl == 'A' else 'Add and subtract'
        if gr == '3': return {1: 'Place value', 2: 'Add and subtract', 3: 'Multiply'}.get(n, 'Place value')
        if gr == '4': return 'Place value' if cl == 'A' else ('Add and subtract' if n == 4 else 'Multiply and divide')
        if gr == '5': return 'Place value' if cl == 'A' else ('Decimals' if n == 7 else 'Multiply and divide')
    return 'Number'


# ---------------------------------------------------------------- item size and wording
_TAG = re.compile(r'<[^>]+>')
_SVG = re.compile(r'<svg\b.*?</svg>', re.S)
_RECT = re.compile(r'<rect\b[^>]*>')
BAD_WORDS = re.compile(r'\bpage \d|\babove\b|\bbelow\b|\bprevious\b|\bquestion \d|\bpart [a-c]\b|\byour answer|'
                       r'\bI Do\b|\bWe Do\b|\bsame (?:picture|model|chart)|\bthis picture\b|\bthe picture on\b|\bnext to it\b|'
                       r'\bin the box below|\bstory\b|\bexplain\b|\bwhy\b|\bhow do you know\b|\bshow your\b|\bdraw\b|\bmake up\b|'
                       r'\bwrite a\b|\bmistake\b|\bspot\b|\bconvince\b|\bprove\b', re.I)
BAD_HTML = re.compile(r'class="(?:wline|drawbox|gapfill|pw|hto|table|match)|<table\b|<img\b|data-hs')


def outer_svgs(html):
    """The top-level pictures in html (a picture may hold other <svg> parts)."""
    out, depth, start = [], 0, 0
    for m in re.finditer(r'<svg\b|</svg>', html or ''):
        if m.group(0) == '</svg>':
            depth -= 1
            if depth == 0: out.append(html[start:m.end()])
        else:
            if depth == 0: start = m.start()
            depth += 1
    return out


def no_svg(html):
    for o in outer_svgs(html): html = html.replace(o, ' ', 1)
    return html


def text(html):
    t = _TAG.sub(' ', no_svg(html or '')).replace('&nbsp;', ' ')
    return re.sub(r'\s+', ' ', _h.unescape(t)).strip()


def _num(attr, tag):
    m = re.search(r'\b' + attr + r'="([0-9.]+)"', tag)
    return float(m.group(1)) if m else None


def svg_info(svg):
    """(width, height, smallest font, write cells) of a picture, in viewBox units."""
    vb = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)[ ,]+([0-9.]+)"', svg[:svg.index('>') + 1])
    if not vb: return None
    W, H = float(vb.group(1)), float(vb.group(2))
    fs = [float(x) for x in re.findall(r'font-size="([0-9.]+)', svg)] + [float(x) for x in re.findall(r'font-size:\s*([0-9.]+)px', svg)]
    for m in re.finditer(r'<svg\b[^>]*>', svg[1:]):              # a part drawn smaller inside the picture
        tag = m.group(0); w = _num('width', tag)
        v = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)', tag)
        if w and v and float(v.group(1)) > 0:
            k = w / float(v.group(1))
            inner = svg[1 + m.end():]
            f2 = [float(x) for x in re.findall(r'font-size="([0-9.]+)', inner[:inner.find('</svg>')])]
            fs += [f * k for f in f2]
    cells = []
    for r in _RECT.findall(svg):
        if re.search(r'fill="(white|#fff|#ffffff)"', r) and 'stroke=' in r:
            w, h = _num('width', r), _num('height', r)
            if w and h and h >= 14 and w >= 14 and h < .8 * H: cells.append(min(w, h))
    for c in re.findall(r'<circle\b[^>]*>', svg):
        if re.search(r'fill="(white|#fff|#ffffff)"', c) and 'stroke=' in c:
            rr = _num('r', c)
            if rr and rr >= 10: cells.append(rr * 1.4)
    return W, H, (min(fs) if fs else None), cells


# The warm cell: about 74 mm wide; the picture gets about 16 mm of height (more for the youngest grades).
CELL_W = 74
PIC_H = {'PK': 18, 'K': 13, 'G1': 12, 'G2': 12, 'G3': 12, 'G4': 12, 'G5': 12}   # the sheet's warm picture cap (--wpic)
MIN_CELL = {'PK': 7, 'K': 7, 'G1': 6.5, 'G2': 6, 'G3': 6, 'G4': 5.5, 'G5': 5.5}         # mm: room to write a number
MIN_FONT = {'PK': 3.2, 'K': 3.0, 'G1': 2.7, 'G2': 2.6, 'G3': 2.4, 'G4': 2.4, 'G5': 2.4}   # mm on paper
MAX_TEXT = {'PK': 60, 'K': 70, 'G1': 80, 'G2': 90, 'G3': 100, 'G4': 110, 'G5': 120}


def fit(q, g):
    """Will this warm-up question fit a small warm cell and stay readable? Returns (ok, reason, picture height mm)."""
    if BAD_HTML.search(q): return False, 'big layout (lines, table, drawing or picture file)', 0
    t = text(q)
    if len(t) > MAX_TEXT[g]: return False, f'too long ({len(t)} chars)', 0
    if BAD_WORDS.search(t): return False, 'wording needs more than a warm cell (reason, story, drawing or a lesson reference)', 0
    if q.count('class="frame"') > 2 or q.count('class="box') > 6: return False, 'too many answer lines', 0
    svgs = outer_svgs(q)
    if len(svgs) > 1: return False, 'more than one picture', 0
    ph = 0
    if svgs:
        I = svg_info(svgs[0])
        if not I: return False, 'picture with no viewBox', 0
        W, H, fs, cl = I
        cells = len(cl)
        if W / H < 0.9: return False, 'picture too tall for a warm cell', 0
        if W / H > 7.5: return False, 'picture too wide for a warm cell', 0
        if cells > 10: return False, 'picture has too many write-in cells', 0
        sc = min(CELL_W * H / W, PIC_H[g]) / H                      # mm per unit at the size a warm cell gives it
        ph = min(CELL_W * H / W, 26 if cl else PIC_H[g])             # a picture to write in grows (number space)
        if fs and fs * sc < MIN_FONT[g]: return False, f'numbers would print too small ({fs * sc:.1f} mm)', 0
        if cl and min(cl) * sc < MIN_CELL[g]: return False, f'write-in cells would be too small ({min(cl) * sc:.1f} mm)', 0
    if gets_grid(q): return False, 'gets grid paper on the sheet (a written method)', 0
    h = est_height(q, ph)
    if h > MAX_H[g]: return False, f'too tall for a warm cell (about {h:.0f} mm)', 0
    if not svgs and len(re.findall(r'[A-Za-z]{2,}', t)) < 2 and not is_calc(q):
        return False, 'no instruction to read', 0
    answerable = 'class="box' in q or 'class="ch"' in q or 'class="pick"' in q or (svgs and svg_info(svgs[0])[3]) or \
        re.match(r'(circle|color|colour|check|match|ring)\b', t, re.I)
    if not answerable: return False, 'no place to answer', 0
    return True, '', ph


MAX_H = {'PK': 56, 'K': 38, 'G1': 37, 'G2': 36, 'G3': 35, 'G4': 35, 'G5': 35}
PAGE_H = {'PK': 112, 'K': 136, 'G1': 130, 'G2': 134, 'G3': 132, 'G4': 132, 'G5': 132}   # mm for all the warm rows   # mm for one side of a warm row


def est_height(q, pic):
    """About how tall (mm) one side of a warm row prints: padding, prompt lines, picture, answer lines, choices."""
    body = no_svg(q)
    lines = re.findall(r'<p class="(?:frame|big)[^"]*">(.*?)</p>', body, re.S)
    chs = re.findall(r'<p class="choices">(.*?)</p>', body, re.S)
    rest = re.sub(r'<p class="(?:frame|big|choices)[^"]*">.*?</p>', ' ', body, flags=re.S)
    h = 5 + 4.5 * -(-len(text(rest)) // 40) + (pic + 1 if pic else 0)
    for ln in lines: h += 18 if len(text(ln)) > 28 else 13
    for c in chs: h += 16 if '<svg' in c else 11
    if not lines and not chs and 'class="box' in rest: h += 6
    return h


CALC = re.compile(r'^\s*(?:[A-Za-z ]{0,12}[:.]?\s*)?[\d,.$¢()]+\s*[+\-−×÷]\s*[\d,.$¢()]+(?:\s*[+\-−×÷]\s*[\d,.$¢()]+)*\s*=\s*(?:\?|_+)?\s*$')


def is_calc(q):
    """A bare calculation: one sum with an answer box and no picture ('8 + 5 = [ ]'). Not an addition or subtraction of
    two 2-digit (or bigger) numbers: the sheet gives those a column grid, too big for a warm cell."""
    if '<svg' in q or 'class="box' not in q: return False
    t = text(re.sub(r'<span class="box[^"]*"></span>', ' ', q)).replace('\u2009', ' ')
    if not (CALC.match(t) and q.count('class="box') <= 2): return False
    m = re.search(r'([\d,.]+)\s*[+\-\u2212]\s*([\d,.]+)', t)
    if m and min(len(re.sub(r'\D', '', m.group(1))), len(re.sub(r'\D', '', m.group(2)))) >= 2: return False
    return True


_ADD = re.compile(r'(\$?[\d,.]*\d)\s*[+\-\u2212]\s*(\$?[\d,.]*\d)')
_MD = re.compile(r'(\$?[\d,.]*\d)\s*([\u00d7\u00f7])\s*(\$?[\d,.]*\d)')
_METHOD = re.compile(r'\b(?:column|short division|long division|DMSB|written method|work out|calculate)\b', re.I)


def gets_grid(q):
    """Would the sheet give this problem grid paper (a sum or product to work out in columns)? Too big for a warm cell."""
    if outer_svgs(q): return False
    t = text(re.sub(r'<span class="box[^"]*"></span>', ' = ', q))
    if _METHOD.search(t): return True
    dig = lambda n: re.sub(r'\D', '', n).lstrip('0')
    for a, b in _ADD.findall(t):
        if min(len(dig(a)), len(dig(b))) >= 2: return True
    for a, op, b in _MD.findall(t):
        x, y = dig(a) or '0', dig(b) or '0'
        if (len(x) > 1 and x.endswith('0') and '.' not in a) or (len(y) > 1 and y.endswith('0') and '.' not in b): continue
        if op == '\u00d7':
            if int(x) <= 12 and int(y) <= 12: continue
            return True
        try:
            if float(a.replace('$', '').replace(',', '')) / float(b.replace('$', '').replace(',', '')) >= 10: return True
        except (ValueError, ZeroDivisionError): pass
    return False


def calc_strand(q, g):
    t = text(q)
    if re.search('[\u00d7\u00f7]', t): return 'Multiply' if g in ('K', 'G1', 'G2') else 'Multiply and divide'
    if '+' in t and re.search('\\d\\s*[\u2212-]\\s*\\d', t): return 'Add and subtract'
    return 'Subtract' if re.search('\\d\\s*[\u2212-]\\s*\\d', t) else 'Add'


def slide_text(html):
    t = re.sub(r'<span class="box[^"]*"></span>', ' ___ ', html or '')
    chs = re.findall(r'<span class="ch">(.*?)</span>', t)
    t = re.sub(r'<p class="choices">.*?</p>', '', t, flags=re.S)
    t = text(t)
    if chs: t = (t + ' ' + ', '.join(text(c) for c in chs[:-1]) + ' or ' + text(chs[-1]) + '?').strip()
    return re.sub(r'\s+', ' ', t).replace(' ___ ___', ' ___ ___').strip()


def as_warm(p, sec):
    """One problem of a lesson as a warm-up side: dict(q, a, slide, svg)."""
    if sec in ('prereq', 'warm'):
        q = re.sub(r'\sdata-write(?:="[^"]*")?', '', p['q'])
        d = dict(q=q, a=p['a'], slide=p.get('slide') or slide_text(q))
        o = outer_svgs(q)
        if o: d['svg'] = o[0]
        return d
    prompt = p.get('prompt', '')
    if p.get('svg'): p = dict(p, svg=re.sub(r'\sdata-write(?:="[^"]*")?', '', p['svg']))   # a warm cell has no big write space
    vis = f'<div class="vis">{p["svg"]}</div>' if p.get('svg') else ''
    q = f'{prompt}{vis}{p.get("work", "")}'
    d = dict(q=q, a=p['a'], slide=slide_text(prompt + ' ' + p.get('work', '')))
    if p.get('svg'): d['svg'] = p['svg']
    return d


STARS = {'prereq': 0, 'ido': 1, 'wedo': 1, 'exit': 2}


# ---------------------------------------------------------------- the pool
def build_pool(LESSONS, W=None):
    """Every earlier problem as a tagged warm-up item. Returns (items, excluded)."""
    W = W or week_map(LESSONS)
    items, excluded = [], []
    for L in LESSONS:
        g, wk, order = W[L['id']]
        cc = codes(L.get('ccss'))
        std = cc[0] if cc else ''
        src = [('prereq', p) for p in L.get('prereq', [])] + [(s, p) for s in ('ido', 'wedo', 'youdo', 'exit') for p in L.get(s, [])]
        hand = L.get('warm_hand', L.get('warm', []))
        for i, (sec, p) in enumerate(src):
            if p.get('img'):
                excluded.append(dict(lesson=L['id'], sec=sec, n=i, why='picture file (not drawn in the page)', svg=False)); continue
            w = as_warm(p, sec)
            stars = p.get('stars', STARS.get(sec, 1))
            if sec == 'prereq':
                # the check reviews what comes before the lesson: it counts as easy work in the lesson's standard
                pass
            ok, why, ph = fit(w['q'], g)
            calc = is_calc(w['q'])
            h = est_height(w['q'], ph)
            it = dict(h=h, lesson=L['id'], title=L['title'], grade=g, week=wk, order=order, std=std, codes=cc,
                      strand=calc_strand(w['q'], g) if calc else strand(std, g),
                      sec=sec, n=i, stars=stars, size=len(text(w['q'])), svg=bool(w.get('svg')), pic_h=round(ph, 1),
                      calc=calc, side=w)
            (items if ok else excluded).append(dict(it, why=why) if not ok else it)
        doms = L.get('warm_domains', [])
        for r, row in enumerate(hand):
            for side in ('low', 'high'):
                if side not in row: continue
                w = as_warm(row[side], 'warm')
                ok, why, ph = fit(w['q'], g)
                # a hand-made warm-up reviews other work: its standard is unknown, so it is tagged by grade and strand only
                dom = doms[r] if r < len(doms) else 'Review'
                it = dict(h=est_height(w['q'], ph), lesson=L['id'], title=L['title'], grade=g, week=wk, order=order, std=f'{g}.warm.{dom}', codes=[],
                          strand=dom, sec='warm', n=r * 2 + (side == 'high'), stars=1 if side == 'low' else 2, size=len(text(w['q'])),
                          svg=bool(w.get('svg')), pic_h=round(ph, 1), calc=is_calc(w['q']), side=w)
                (items if ok else excluded).append(dict(it, why=why) if not ok else it)
    return items, excluded


# ---------------------------------------------------------------- selection
def _h32(s):
    return zlib.crc32(s.encode('utf-8'))


def _pairs(cands, salt):
    """Low/high pairs, one per standard: low = fewest stars (check or ★), high = most stars (★★ or ★★★) of the same
    standard, a different problem. Best first: pictures, then the source lesson order, rotated by salt."""
    by = {}
    for it in cands: by.setdefault(it['std'], []).append(it)
    out = []
    for std, its in by.items():
        if len(its) < 2: continue
        lows = sorted(its, key=lambda x: (x['stars'], not x['svg'], x['size'], x['lesson'], x['sec'], x['n']))
        highs = sorted(its, key=lambda x: (-x['stars'], not x['svg'], x['size'], x['lesson'], x['sec'], x['n']))
        lo = lows[0]
        hi = next((x for x in highs if x is not lo), None)
        if hi is None or hi['stars'] < lo['stars']: continue
        if hi['stars'] == lo['stars']:                          # same stars: the longer or bigger-number one is harder
            hi = max((x for x in its if x is not lo), key=lambda x: (x['size'], x['lesson'], x['n']))
        vis = int(lo['svg']) + int(hi['svg'])
        out.append((vis, lo, hi))
    out.sort(key=lambda t: (-t[0], _h32(salt + t[1]['std'])))
    return out


def side_h(side, g):
    """estimated height (mm) of one warm side, as fit() measures it."""
    o = outer_svgs(side.get('q', ''))
    ph = 0
    if o:
        I = svg_info(o[0])
        if I: ph = min(CELL_W * I[1] / I[0], 26 if I[3] else PIC_H[g])
    return est_height(side.get('q', ''), ph)


def select(L, pool, W, prev_grade_ok=True):
    """The spaced rows for lesson L: a list of (low item, high item, where) or None for a row that keeps the hand-made
    one. Rows are picked in order; a row whose pair would push the warm-up past the page budget takes a smaller pair."""
    g, wk, order = W[L['id']]
    nrows = len(L.get('warm_hand', L.get('warm', []))) or 4
    if wk is None: return [None] * nrows
    today = set(codes(L.get('ccss')))
    gi = GRADES.index(g) if g in GRADES else -1
    prev = GRADES[gi - 1] if gi > 0 else None
    salt = L['id']
    used_std, used_strand, used_items = set(), set(), set()
    hand = L.get('warm_hand', L.get('warm', []))
    hand_h = [max(side_h(r['low'], g), side_h(r['high'], g)) for r in hand]
    total = [0.0]

    def ok(it):
        return it['std'] and it['std'] not in today and not (set(it['codes']) & today) and it['std'] not in used_std \
            and (it['lesson'], it['sec'], it['n']) not in used_items

    def back(it):
        return wk - it['week'] if it['grade'] == g and it['week'] is not None else None

    def take(r, pr, where):
        left = sum(min(h, 28) for h in hand_h[r + 1:nrows])          # room kept for the rows still to come
        for vis, lo, hi in pr:
            h = max(lo['h'], hi['h'])
            if total[0] + h + left <= PAGE_H[g]:
                total[0] += h
                used_std.add(lo['std']); used_strand.add(lo['strand'])
                used_items.update({(lo['lesson'], lo['sec'], lo['n']), (hi['lesson'], hi['sec'], hi['n'])})
                return (lo, hi, where)
        total[0] += hand_h[r] if r < len(hand_h) else 28
        hd = L.get('warm_domains_hand', L.get('warm_domains', []))
        if r < len(hd): used_strand.add(hd[r])
        return None

    rows = []
    windows = [('last week', lambda d: d == 1), ('last month', lambda d: 2 <= d <= 4), ('last term', lambda d: d >= 5)]
    for r, (label, inwin) in enumerate(windows[:min(3, nrows)]):
        cands = [it for it in pool if it['sec'] != 'warm' and not it['calc'] and ok(it)
                 and back(it) is not None and inwin(back(it))]
        where = label
        if r == 2 and prev and prev_grade_ok and not _pairs(cands, salt):     # early in the year: the grade below, same strand first
            cands = [it for it in pool if it['grade'] == prev and it['sec'] != 'warm' and not it['calc'] and ok(it)]
            mine = {strand(c, g) for c in today}
            same = [it for it in cands if it['strand'] in mine]
            cands = same or cands
            where = 'the grade below'
        pr = _pairs(cands, salt + str(r))
        # a picture first (5-a-day is picture-led), then a strand not on the page yet (mixed strands)
        pr.sort(key=lambda t: (t[0] == 0, t[1]['strand'] in used_strand, -t[0]))
        rows.append(take(r, pr, where))
    if nrows >= 4:
        # row 4: a bare fluency calculation from earlier work (this grade first, then the grade below)
        cands = [it for it in pool if it['calc'] and ok(it) and back(it) is not None and back(it) >= 1]
        where = 'earlier work'
        if not _pairs(cands, salt) and prev:
            cands = [it for it in pool if it['calc'] and ok(it) and it['grade'] == prev]
            where = 'the grade below'
        pr = _pairs(cands, salt + '4')
        pr.sort(key=lambda t: (t[1]['strand'] in used_strand,))
        rows.append(take(3, pr, where))
    return rows + [None] * (nrows - len(rows))


def _week_label(it, g):
    if it['grade'] != g: return f'{GNAME.get(it["grade"], it["grade"])}, week {it["week"]}'
    return f'week {it["week"]}'


GNAME = {'PK': 'PK4', 'K': 'Kindergarten', **{f'G{i}': f'Grade {i}' for i in range(1, 6)}}


SEC_NAME = {'prereq': 'check', 'ido': 'I Do', 'wedo': 'We Do', 'youdo': 'You Do', 'exit': 'exit ticket', 'warm': 'warm-up'}
WHERE = {'last week': 'From last week', 'last month': 'From last month', 'last term': 'From last term',
         'the grade below': 'From the grade below', 'earlier work': 'Fluency from earlier work'}


def note(lo, hi, where, g):
    if lo['sec'] == 'warm': src = f'{lo["strand"]} from the {lo["title"]} warm-up ({_week_label(lo, g)})'
    else: src = f'{lo["title"]} ({_week_label(lo, g)}, {lo["std"]})'
    if hi['lesson'] != lo['lesson']: src += f' and {hi["title"]} ({_week_label(hi, g)})'
    return f'{WHERE[where]}: {src}'


def apply(LESSONS, verbose=False):
    """Replace each lesson's warm-up with the spaced selection, row by row. The hand-made warm-up stays in warm_hand."""
    W = week_map(LESSONS)
    for L in LESSONS:
        L.setdefault('warm_hand', [dict(low=dict(r['low']), high=dict(r['high'])) for r in L.get('warm', [])])
        L.setdefault('warm_domains_hand', list(L.get('warm_domains', [])))
    pool, _ = build_pool(LESSONS, W)
    report = {}
    for L in LESSONS:
        if L.get('warm4'):                       # a hand-written 4-box spaced warm-up (the 7 samples) is never replaced
            report[L['id']] = [dict(row=0, where='hand-made warm4')]; continue
        hand, hdom = L['warm_hand'], L['warm_domains_hand']
        rows = select(L, pool, W)
        warm, doms, notes, picked = [], [], [], []
        for r in range(len(hand)):
            sel = rows[r] if r < len(rows) else None
            if sel:
                lo, hi, where = sel
                warm.append(dict(low=dict(lo['side']), high=dict(hi['side'])))
                doms.append(lo['strand'])
                notes.append(note(lo, hi, where, W[L['id']][0]))
                picked.append(dict(row=r + 1, where=where, std=lo['std'], strand=lo['strand'],
                                   low=f'{lo["lesson"]}:{lo["sec"]}{lo["n"]}', high=f'{hi["lesson"]}:{hi["sec"]}{hi["n"]}'))
            else:
                warm.append(hand[r]); doms.append(hdom[r] if r < len(hdom) else '')
                notes.append('Hand-made review (no earlier lesson to draw from yet)')
                picked.append(dict(row=r + 1, where='hand-made'))
        if not any(rows[:len(hand)]): report[L['id']] = picked; continue
        L['warm'], L['warm_domains'], L['warm_spaced'] = warm, doms, picked
        L['warm_sources'] = notes
        # 4-box warm-up (Tim, 24 Nov, Q1, Q2, Q11): boxes 1-2 easier (row 1 and 2 low), boxes 3-4 harder (row 3 and 4 high)
        WHEN = {'last week': 'last week', 'last month': 'last month', 'earlier work': 'fluency'}
        w4 = []
        for r, side in ((0, 'low'), (1, 'low'), (2, 'high'), (3, 'high')):
            if r >= len(warm): break
            q = warm[r][side]
            where = picked[r].get('where', '')
            w4.append(dict(q=q.get('q', ''), a=q.get('a', ''), slide=q.get('slide', ''), strand=doms[r] if r < len(doms) else '',
                           when=WHEN.get(where, 'last term' if where in ('last term', 'the grade below') else ('fluency' if r == 3 else where)),
                           calc='<svg' not in q.get('q', '') and bool(CALC.match(q.get('slide', '') or text(q.get('q', ''))))))
        if len(w4) == 4: L['warm4'] = w4
        lst = ''.join(f'<li>{_h.escape(n)}</li>' for n in notes)
        L['warm_guide'] = f'<h4>Spaced review</h4><p>Each row reviews earlier work: last week, last month, last term, then a quick calculation.</p><ol>{lst}</ol>' + L.get('warm_guide', '')
        G = L.get('guide')
        if isinstance(G, dict) and isinstance(G.get('Warm-up'), str):
            G['Warm-up'] = re.sub(r'Rotate:[^<.]*\.', 'Spaced review: last week, last month, last term, then a quick calculation (see the warm-up notes).', G['Warm-up'])
        report[L['id']] = picked
    return report


# ---------------------------------------------------------------- command line
if __name__ == '__main__':
    import sys
    if '--schedule' in sys.argv:
        S = build_schedule()
        json.dump(S, open(SCHEDULE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print('wrote', SCHEDULE, {g: len(v) for g, v in S['grades'].items()})
        sys.exit()
    os.environ['SPACED'] = '0'
    sys.path.insert(0, HERE)
    import lessons
    LS = lessons.LESSONS
    W = week_map(LS)
    pool, exc = build_pool(LS, W)
    if '--report' in sys.argv:
        print('lessons', len(LS), 'pool', len(pool), 'excluded', len(exc), 'calc', sum(i['calc'] for i in pool),
              'with pictures', sum(i['svg'] for i in pool))
        print('no week:', [i for i, v in W.items() if v[1] is None])
        import collections
        print('excluded by reason:', collections.Counter(re.sub(r'\(.*', '', e['why']).strip() for e in exc).most_common())
        rep = apply(LS)
        ids = sys.argv[sys.argv.index('--report') + 1:] or [L['id'] for L in LS]
        for i in ids:
            print(i, W[i][:2])
            for p in rep.get(i, []): print('   ', p)
