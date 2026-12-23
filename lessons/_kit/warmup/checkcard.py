"""The lesson's own Check becomes the warm-up's "today's prerequisite" card (Tim, decision 4) and the homework's
prerequisite question. The Check questions are lesson HTML in the same vocabulary as the paper player's `work`
(PAPER_ITEM_FORMAT.md): <div class="vis"><svg>, <p class="big"> / <p class="frame"> lines with <span class="box">,
<p class="choices"><span class="ch">, <span class="pick">, <div class="wline">. So the card is: the prompt words, then the
Check's work as it is, with the answer read from the Check's own answer `a`.

check_item(slug, i) -> item (answer type 'work') or None when the Check question can't be keyed cleanly.
"""
import html as H
import re

from . import catalog as C

NUM = r'-?\d{1,3}(?:,\d{3})+(?:\.\d+)?|-?\d+(?:\.\d+)?'
TOKEN = re.compile(rf'^(?:\$?(?:{NUM})(?:\s?(?:cm|m|mm|km|g|kg|ml|l|L|°C|¢|p))|\d+ r \d+|\d+ \d+/\d+|\d+/\d+|(?:{NUM})|\d{{1,2}}:\d\d|[<>=])(?=$|[\s.;,(])')


def plain(s):
    s = re.sub(r'<svg\b.*?</svg>', ' ', str(s or ''), flags=re.S)
    s = re.sub(r'<span class="fn">(.*?)</span>\s*<span class="fd">(.*?)</span>', r'\1/\2', s)
    s = re.sub(r'<span class="box[^"]*"[^>]*></span>', ' ___ ', s)
    s = re.sub(r'</?[A-Za-z][^>]*>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


def norm(s):
    s = plain(s).lower().replace('−', '-').replace('’', "'")
    return re.sub(r'[\s.]+$', '', s).strip()


def _split(q):
    """(prompt words, the rest as the work HTML).

    One sentence with its box in the middle and words after it ("Start measuring at <box> on a ruler.", no line or
    drawing in the question) stays one sentence: the prompt is "Fill in the box." and the sentence is the answer line
    (5 Dec: it printed "Start measuring at" with the box squeezed beside it and "on a ruler." after the box)."""
    m = re.search(r'<(div|p|span|svg|br)\b', q)
    head, rest = (q[:m.start()], q[m.start():]) if m else (q, '')
    prompt = plain(head)
    if prompt and re.match(r'<span class="box[^"]*"[^>]*></span>', rest) and not re.search(r'<(div|p|svg|br)\b', q) \
            and len(re.findall(r'<span class="box', q)) == 1 and re.search(r'[A-Za-z]', plain(re.sub(r'^<span[^>]*></span>', '', rest))):
        return 'Fill in the box.', f'<p class="big">{q.strip()}</p>'
    if not prompt and rest:                               # the words are inside the first line
        m2 = re.match(r'\s*<p[^>]*>(.*?)</p>', rest, re.S)
        if m2 and '<span class="box' not in m2.group(1) and '<svg' not in m2.group(1):
            prompt, rest = plain(m2.group(1)), rest[m2.end():]
    return prompt, rest


def _answer_token(a):
    a = plain(a)
    m = TOKEN.match(a)
    return m.group(0).strip() if m else None


PARTS = {'half': 2, 'third': 3, 'quarter': 4, 'fourth': 4, 'fifth': 5, 'sixth': 6, 'eighth': 8, 'tenth': 10}


def whole_answer(prompt, work, a_plain, tok):
    """The answer of a one-box question, when the first number of the lesson's answer is not all of it:
    "1, 3, 5, 15" is a list, "6,000 + 4,000 = 10,000" ends in its answer, "7 > 4" asked for the sign."""
    a = a_plain.split('(')[0].strip()
    if re.fullmatch(rf'(?:{NUM})(?:, (?:{NUM}))+', a): return a
    m = re.fullmatch(rf'(?:{NUM}) [+−×÷] (?:{NUM}) = ({NUM})', a)
    if m: return m.group(1)
    m = re.fullmatch(rf'(?:{NUM}) ([<>=]) (?:{NUM})', a)
    if m and re.search(r'[<>]', prompt): return m.group(1)
    return tok


def settle(work, a_plain, boxes):
    """The value of each answer box, as it reads with what the paper prints round it (22 Dec). The words and marks already
    printed are not written again: "[5] cm", not "[5 cm] cm"; "[50] over 100", not "[50/100] over 100"; and a list or
    "3 remainder 1" gives each box its number, never a comma or a piece of a word."""
    w = re.sub(r'<svg\b.*?</svg>', ' ', work, flags=re.S)
    box = r'<span class="box[^"]*"[^>]*></span>'
    n = len(re.findall(box, w))
    if n != len(boxes): return boxes
    a = a_plain.split('(')[0]
    if n == 2 and re.search(rf'{box}\s*×\s*{box}', w) and ' or ' in a: a = a.split(' or ')[-1]     # any one pair will do
    clean = lambda x: re.fullmatch(rf'[-−]?(?:{NUM})|\d+/\d+|\d+ \d+/\d+|\d+ r \d+|\d{{1,2}}:\d\d|[<>=+−×÷]', x)
    toks = [t.strip('.,;()') for t in re.split(r'[\s/]+|,(?!\d)', a)]
    nums = re.findall(NUM, a)
    part = lambda x: re.fullmatch(NUM, x) and x not in toks                                         # "5" cut from "5,000"
    if len(nums) == n and any(part(x) or (not clean(x) and re.search(r'\d|^\W|^emainder', x)) for x in boxes) \
            and not re.fullmatch(rf'(?:{NUM})(?:, (?:{NUM}))+', boxes[0]): boxes = nums
    # a fraction with its bar and one of its numbers already printed
    k, out = 0, list(boxes)
    for m in re.finditer(rf'<span class="fn">(.*?)</span>\s*<span class="fd">(.*?)</span>(?=</span>)|{box}', w, re.S):
        if not m.group(0).startswith('<span class="f'): k += 1; continue
        top, bot = (re.search(box, m.group(i) + '</span>') for i in (1, 2))
        if top and not bot and k < n:
            f = re.fullmatch(r'(\d+)/(\d+)', out[k])
            if f and f.group(2) == plain(m.group(2)): out[k] = f.group(1)
        if bot and not top and k < n and plain(m.group(1)) == '1':
            f = re.match(r'1 (' + '|'.join(PARTS) + r')\b', a)
            if f and out[k] == '1': out[k] = str(PARTS[f.group(1)])
        k += bool(top) + bool(bot)
    return out


def one_box(prompt, work, a_plain, tok=None):
    """(answer, [the box's value]) of a question with one answer box"""
    tok = whole_answer(prompt, work, a_plain, tok or _answer_token(a_plain))
    boxes = settle(work, a_plain, [tok])
    if re.fullmatch(NUM, tok) and boxes[0] != tok: tok = f'1/{boxes[0]}'          # 1/[4]: "1 quarter"
    return tok, boxes


def several(a_plain, chs):
    """the answer when more than one choice is right ("Circle the multiples of 6": "12, 24 and 36"), else None"""
    a = a_plain.split('(')[0].strip()
    many = [x for x in re.split(r', | and ', a) if x]
    return a if len(many) > 1 and all([norm(c) for c in chs].count(norm(x)) == 1 for x in many) else None


def _wrap_top_svgs(h):
    """Put every TOP-LEVEL drawing that is not inside a picture box or a line into <div class="vis"> (nested svgs kept)."""
    out, i, depth_div = '', 0, 0
    while True:
        j = h.find('<svg', i)
        if j < 0: return out + h[i:]
        k, depth = j, 0                                     # the matching </svg>, counting nested svgs
        for m in re.finditer(r'<svg\b|</svg>', h[j:]):
            depth += 1 if m.group(0) == '<svg' else -1
            if depth == 0: k = j + m.end(); break
        before = h[:j]
        inside = before.count('<div class="vis">') > before.count('</div>') or before.rfind('<p') > before.rfind('</p>')
        out += h[i:j] + (h[j:k] if inside else f'<div class="vis">{h[j:k]}</div>')
        i = k


def check_item(slug, i):
    ck = C.lesson_checks(slug)
    if i >= len(ck): return None
    q, a, slide = ck[i]['q'], ck[i]['a'], ck[i]['slide']
    prompt, work = _split(q)
    nb = len(re.findall(r'<span class="box', q))
    if not prompt and nb: prompt = 'Fill in the box.' if nb == 1 else 'Fill in the boxes.'
    if not prompt: return None
    work = re.sub(r'<span style="display:inline-block;border:[^"]*">', '<span class="pick">', work)
    # a drawing that is not inside a picture box gets one (so it is sized like every other picture)
    work = _wrap_top_svgs(work)
    a_plain = plain(a)
    nbox = len(re.findall(r'<span class="box', work))
    chs = [plain(x) for x in re.findall(r'<span class="ch">(.*?)</span>', work, re.S)]
    picks = [plain(x) for x in re.findall(r'<span class="pick">(.*?)</span>', work, re.S)]
    tok = _answer_token(a)
    box_answers, pick_answers, kind, answer = [], [], 'text', a_plain
    if chs and several(a_plain, chs):
        kind, answer = 'circle', several(a_plain, chs)
    elif chs:
        hit = [j for j, c in enumerate(chs) if norm(c) == norm(a_plain) or (tok and norm(c) == norm(tok))
               or norm(a_plain).startswith(norm(c) + ' ') or norm(a_plain).startswith(norm(c) + ' (')]
        if len(hit) != 1: return None
        kind, answer = 'circle', chs[hit[0]]
    elif picks:
        hit = [j for j, c in enumerate(picks) if norm(c) and (norm(c) in norm(a_plain))]
        if not hit: return None
        pick_answers = hit; kind = 'text'
    if not nbox and not chs and not picks and tok and re.fullmatch(NUM, tok) and '<svg' not in work:
        # a bare sum ("12 ÷ 3 =") with no box in the lesson's own HTML: give it the answer box
        work += '<p class="big"><span class="box"></span></p>'; nbox = 1
    if nbox == 1:
        if not tok: return None
        answer, box_answers = one_box(prompt, work, a_plain, tok)
        if re.fullmatch(NUM, answer): kind = 'number'
    elif nbox > 1:
        frame = plain(work)
        if frame.count('___') == nbox:
            pat = r'\s*'.join(re.escape(x) for x in frame.split()).replace(re.escape('___'), r'(.+?)')
            m = re.search(pat + r'(?=$|[.;(]|,(?!\d)|\s)', a_plain)
            if m: box_answers = [x.strip() for x in m.groups()]
        if len(box_answers) != nbox:
            parts = [x.strip() for x in re.split(r',\s|\band\b', a_plain.split('(')[0]) if x.strip()]
            if len(parts) == nbox and all(TOKEN.match(x) for x in parts): box_answers = parts
        if len(box_answers) != nbox: return None
        box_answers = settle(work, a_plain, box_answers)
    if not chs and not picks and not nbox and '<svg' not in work and not tok: return None

    def box(m, k=iter(range(nbox))):
        j = next(k)
        x = box_answers[j] if j < len(box_answers) else ''
        n = len(re.sub(r'[,.]', '', x)) if re.fullmatch(NUM, x or '-') else 0
        return f'<span class="box" data-n="{n}"></span>'
    work = re.sub(r'<span class="box[^"]*"[^>]*></span>', box, work)
    work = re.sub(r'\s(?:data-aw|data-an)="[^"]*"', '', work)
    r = C.row(slug)
    it = dict(skill='check', grade=r['grade'], level='', prompt=prompt, read_aloud=plain(slide) or prompt, picture='', focus=False,
              answer=dict(type='work', work=work, value=answer, full=a_plain, kind=kind, choices=chs,
                          box_answers=box_answers, pick_answers=pick_answers),
              mistakes='', teacher=dict(say=plain(slide) or prompt, stuck=''), calc=dict(check=i, a=a_plain), bank='check')
    return it


def first_usable(slug, start=0):
    ck = C.lesson_checks(slug)
    for k in range(len(ck)):
        j = (start + k) % len(ck)
        it = check_item(slug, j)
        if it: return it
    return None


if __name__ == '__main__':
    import collections
    c = collections.Counter()
    for s in C.rows():
        ck = C.lesson_checks(s)
        ok = [check_item(s, i) for i in range(len(ck))]
        c['lessons'] += 1; c['checks'] += len(ck); c['usable'] += sum(1 for x in ok if x)
        c['lessons with one'] += any(ok)
        for x in ok:
            if x: c['kind ' + x['answer']['kind']] += 1
    print(dict(c))


def _is_clock(svg):
    return 'aclock' not in svg and '<circle' in svg and all(re.search(rf'>\s*{n}\s*<', svg) for n in ('12', '3', '6', '9'))


def shared_clocks(it, key=False):
    """A lesson's own Check clock is redrawn as THE shared clock (Tim, 4 Dec: clock_svg only, 4.5 cm, hour hand blue and
    short, minute hand red and long): when the work has exactly one clock and the answer is one time h:mm."""
    w = it['answer']['work']
    svgs = [m for m in re.finditer(r'<svg\b.*?</svg>', w, re.S) if _is_clock(m.group(0))]
    full = (it['answer']['full'] or '').replace('’', "'")
    times = re.findall(r'\b(\d{1,2}):(\d{2})\b', full)
    if not times:                                       # "4 o'clock", "half past 2", "quarter past 9", "quarter to 4"
        for pat, f in ((r"\b(\d{1,2}) o'clock", lambda n: (n, 0)), (r'\bhalf past (\d{1,2})\b', lambda n: (n, 30)),
                       (r'\bquarter past (\d{1,2})\b', lambda n: (n, 15)), (r'\bquarter to (\d{1,2})\b', lambda n: ((n - 2) % 12 + 1, 45))):
            times += [tuple(f'{x:02d}' if i else str(x) for i, x in enumerate(f(int(g)))) for g in re.findall(pat, full)]
    if len(svgs) == 1 and w.count('<svg') == 1 and len(set(times)) != 1:
        # the answer is not a time ("20" with "minutes past 2", "2" with "o'clock" after the box): read the time from the
        # clock's own hands, and use it only when the answer and the words around the box agree with it
        hm = _hands(svgs[0].group(0))
        if hm:
            text = re.sub(r'<svg\b.*?</svg>', ' ', w, flags=re.S); text = re.sub(r'<[^>]+>', ' ', text)
            ans = re.findall(r'\d+', full)
            past = re.findall(r'past (\d{1,2})\b', text); to = re.findall(r'\bto (\d{1,2})\b', text)
            h0, m0 = hm
            ok = (past and int(past[0]) == h0 and ans == [str(m0)]) or \
                 (to and int(to[0]) == h0 % 12 + 1 and ans == [str(60 - m0)]) or \
                 (m0 == 0 and ans == [str(h0)]) or ('half past' in text and m0 == 30 and ans == [str(h0)]) or \
                 ('quarter past' in text and m0 == 15 and ans == [str(h0)]) or \
                 ('quarter to' in text and m0 == 45 and ans == [str(h0 % 12 + 1)]) or \
                 (ans and len(ans) == 2 and int(ans[0]) == h0 and int(ans[1]) == m0)
            if ok: times = [(str(h0), f'{m0:02d}')]
    if len(svgs) != 1 or len(set(times)) != 1 or w.count('<svg') != 1: return it
    h, m = int(times[0][0]), int(times[0][1])
    if not (0 <= h <= 24 and 0 <= m < 60): return it
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from clock import clock_svg
    g = svgs[0]
    it['answer']['work'] = w[:g.start()] + clock_svg(h % 12 or 12, m, key=key) + w[g.end():]
    it['min_h_mm'] = max(it.get('min_h_mm') or 0, 45)
    it['shared_clock'] = True
    return it


def has_own_clock(it):
    """True when the card still shows a lesson's own clock drawing (not the shared clock)."""
    w = (it.get('answer') or {}).get('work') or ''
    return not it.get('shared_clock') and any(_is_clock(m.group(0)) for m in re.finditer(r'<svg\b.*?</svg>', w, re.S))


def _hands(svg):
    """(hour 1 to 12, minute) read from a clock drawing's two hands (lines from the centre), or None."""
    import math
    c = re.search(r'<circle\b[^>]*\bcx="([\d.]+)"[^>]*\bcy="([\d.]+)"[^>]*\br="([\d.]+)"', svg)
    if not c: return None
    cx, cy, r = map(float, c.groups())
    hands = []
    for ln in re.finditer(r'<line\b([^>]*)/?>', svg):
        a = dict(re.findall(r'\b(x1|y1|x2|y2)="(-?[\d.]+)"', ln.group(1)))
        if len(a) != 4: continue
        x1, y1, x2, y2 = (float(a[k]) for k in ('x1', 'y1', 'x2', 'y2'))
        if math.hypot(x1 - cx, y1 - cy) > 3: x1, y1, x2, y2 = x2, y2, x1, y1
        if math.hypot(x1 - cx, y1 - cy) > 3: continue
        L = math.hypot(x2 - x1, y2 - y1)
        if L < .2 * r: continue
        hands.append((L, math.degrees(math.atan2(x2 - x1, -(y2 - y1))) % 360))
    if len(hands) != 2: return None
    (_, ah), (_, am) = sorted(hands)
    m = round(am / 6) % 60
    if abs((am - m * 6 + 180) % 360 - 180) > 2: return None
    h = round(((ah - m * .5) % 360) / 30) % 12 or 12
    if abs((ah - (h % 12) * 30 - m * .5 + 180) % 360 - 180) > 6: return None
    return h, m
