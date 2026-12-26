"""The answers a lesson's SLIDES show, for its printed answer keys (add_keys.py; 26 Dec).

The keys were made from the lesson data only. A problem changed on the finished pages (the 25 Dec warm-ups) kept its old
answer on the key: "17 − 9 =" had 40, the answer of the problem that was there before. So each paper problem is looked for
on the slides (its own words and picture), and:
  - the lesson data has the paper's problem: the data's answer (its words as the slide has them: "fourth", not "quarter");
  - the data has another problem in that place: the slide's answer;
  - neither has it: the page is reported and add_keys.py stops, until the answer is in key_answers.json.
"""
import difflib, html as H, json, os, re

B = os.path.dirname(os.path.abspath(__file__))
OWN = json.load(open(os.path.join(B, 'key_answers.json'), encoding='utf-8'))      # {"slug/file/data-q": {"a": answer, "p": words(its problem)}}: worked out by hand; no longer used once the problem changes
KIND = {'I Do': 'ido', 'We Do': 'wedo', 'You Do': 'youdo'}
UF = dict(zip('½⅓⅔¼¾⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞', '1/2 1/3 2/3 1/4 3/4 1/5 2/5 3/5 4/5 1/6 5/6 1/8 3/8 5/8 7/8'.split()))


def text(h):
    """a piece of a page as words: no pictures, numbers in circles, stars, tags or answers written in the boxes."""
    h = re.sub(r'<style.*?</style>|<svg.*?</svg>|<small.*?</small>', ' ', str(h or ''), flags=re.S)
    h = re.sub(r'<span class="(?:num|dtag|stars|st|wtag|L|l5)"[^>]*>.*?</span>|<b class="badge[^"]*"[^>]*>.*?</b>', ' ', h)
    h = re.sub(r'<span class="kd[^"]*"[^>]*>.*?</span>', '', h)
    h = re.sub(r'<span class="fn">([^<]*)</span>\s*<span class="fd">([^<]*)</span>', r' \1/\2 ', h)
    h = re.sub(r'<(?=[\s\d(−;·,]|$)', '&lt;', h)
    h = re.sub(r'<[^>]+>', ' ', h)
    h = re.sub(r'\s+', ' ', H.unescape(h).replace('\u00a0', ' ')).strip()
    return re.sub(r'(?<=\() | (?=[,;:)]|\.(?:\s|$))', '', re.sub(r'(?<=\d) \. (?=\d)', '.', h))          # "1/2 , 1/3" and the big decimal point "4 . 27"


def words(s):
    """the words and numbers two copies of one problem share."""
    for a, b in UF.items(): s = s.replace(a, ' ' + b)
    s = re.split(r'Talk first|I know because|\bbecause ?_*$', s)[0]
    s = re.sub(r'\bquarter', 'fourth', re.sub(r'\bpictogram', 'picture graph', re.sub(r'\bcuboid', 'rectangular prism', s)))
    return re.sub(r'[\s/★.,:;?=_“”"\'’()°]+', '', s).lower()


FR = {'half': 2, 'halves': 2, 'third': 3, 'fourth': 4, 'quarter': 4, 'fifth': 5, 'sixth': 6, 'seventh': 7, 'eighth': 8, 'ninth': 9, 'tenth': 10}


def value(s):
    """an answer to compare with another: "11 fourths", "11 quarters" and "11/4" are one answer, "1 fourth (quarter)" and "1 fourth" too."""
    s = re.sub(r' ?\(quarters?\)', '', s, flags=re.I)
    return words(re.sub(r'(\d+) (%s)s?\b' % '|'.join(FR), lambda m: f'{m[1]}/{FR[m[2].lower()]}', s, flags=re.I))


def numbers(s):
    for a, b in UF.items(): s = s.replace(a, ' ' + b)
    return re.findall(r'\d+', re.sub(r'(?<=\d),(?=\d)', '', re.split('Talk first', s)[0]))


def alike(a, b):
    if words(a) == words(b): return 1.0
    return difflib.SequenceMatcher(None, words(a), words(b), autojunk=False).ratio() if numbers(a) == numbers(b) else 0.0


def same(paper, *data):
    """the data's problem (any of its forms) is the paper's: the same question (the paper may leave out a helping line)."""
    cut = lambda s: re.sub(r'^(?:Find the answer|Circle the answer)\. ', '', s)
    paper = cut(paper); p = words(paper)
    if not p.strip('?='): return True                                        # only a picture: answer() compares its boxes and the slide's picture
    for d in map(cut, data):
        w = words(d)
        if not w: continue
        if p == w or alike(paper, d) > .8: return True
        k = min(len(p), len(w))
        if k >= 12 and (p.startswith(w) or w.startswith(p)): return True
        q = re.match(r'.*?[a-z?]{3}.*?[.?](?=\s|$)', d)                      # the question itself, "Find 31 × 3.", with other lines after it
        if q and p.startswith(words(q[0])) and (len(words(q[0])) >= 7 or numbers(q[0])): return True
    return False


def end(h, i, tag='div'):
    d = 0
    for m in re.finditer(rf'<(/?){tag}\b', h[i:]):
        d += -1 if m[1] else 1
        if d == 0: return h.index('>', i + m.start()) + 1
    return len(h)


def parts(h, pat):
    return [h[m.start():end(h, m.start())] for m in re.finditer(pat, h)]


def pics(h):
    """a problem's drawings without their size and style."""
    return {re.sub(r'\s+', '', re.sub(r'\s(?:style|class|id|data-[\w-]+)="[^"]*"', '', re.sub(r'^<svg[^>]*>', '', s))) for s in re.findall(r'<svg.*?</svg>', h, re.S)}


def slides(t):
    """[(kind, place, words, answer, drawings)] of a lesson page."""
    out = []
    def put(k, h, a): out.append((k, sum(o[0] == k for o in out), text(h), re.sub(r'^=\s*', '', a) if k == 'warm' else a, pics(h)))
    for sec, b in re.findall(r'<section\b[^>]*data-sec="([^"]+)"[^>]*>(.*?)</section>', t, re.S):
        bar = text((re.search(r'<div class="bar".*?</div>', b, re.S) or [''])[0])
        b = re.sub(r'<div class="bar".*?</div>', '', b, count=1, flags=re.S)
        k = {'Warm-up': 'warm', 'Check': 'pre'}.get(sec)
        if k and 'answers' in bar:
            for c in parts(b, r'<div class="[ac]cell'):
                m = re.search(r'<div class="?aval"?>(.*?)</div>', c, re.S)
                put(k, c[:m.start()] if m else c, text(m[1]) if m else '')
            continue
        m = list(re.finditer(r'<div class="answer"[^>]*>(.*?)</div>', b, re.S))
        if not m: continue
        a = re.sub(r'^Answers?: ?', '', text(m[-1][1]))
        if sec == 'Exit':
            cs = parts(b, r'<div class="ecell') or [b[:m[-1].start()]]
            al = a.split(' | ')
            for i, c in enumerate(cs): put('exit', c, al[i] if len(al) == len(cs) else '')
        elif sec in KIND: put(KIND[sec], re.sub(r'<div class="talkf".*', '', b[:m[-1].start()], flags=re.S), a)
    return out


def paper(t):
    """{data-q: (words, drawings, [the numbers its digit boxes are made for])} of a sheet or Extra Practice page."""
    t = re.sub(r'<!--aw-key-->.*?<!--/aw-key-->', '', t, flags=re.S); out = {}
    for c in parts(t, r'<div data-q="'):
        w = text(c) or text(re.sub(r'</?(?:svg|text|tspan)\b[^>]*>', ' ', c))          # a calculation drawn as a picture
        out[re.search(r'data-q="([^"]+)"', c)[1]] = (w, pics(c), re.findall(r'class="box dstrip[^"]*" data-an="([^"]+)"', c))
    return out


def fits(boxes, a):
    """every number the paper's digit boxes are made for is in this answer."""
    a = re.sub(r'(?<=\d),(?=\d)', '', a); return all(re.sub(r',', '', x) in a for x in boxes)


def find(kind, place, p, S):
    """the slide with the paper's problem, or None. The warm-up has the same boxes in the same order."""
    C = [s for s in S if s[0] == kind]
    if kind == 'warm': C = [s for s in C if s[1] == place] if len(C) == 4 else C
    def score(s):
        a = alike(p[0], s[2]); pic = bool(p[1] & s[4])
        return (a > .9 or (kind == 'warm' and len(C) == 1), pic or not p[1], a)
    C = [s for s in C if s[3] and score(s)[0]]
    if not C: return None
    b = max(C, key=score)
    n = [s for s in C if score(s) == score(b)]
    return b if len({s[3] for s in n}) == 1 and (score(b)[1] or len(C) == 1) else None


def answer(where, q, p, datas, a, S):
    """(answer, "" or what is wrong) of one paper problem. datas: the data's words for it, a: the data's answer."""
    if OWN.get(where, {}).get('p') == words(p[0]): return OWN[where]['a'], ''
    k, i = q.split('-'); s = find(k, int(i), p, S)
    ok = bool(a) and same(p[0], *datas)
    if s:
        x, y = value(s[3]), value(a)
        if ok and (x == y): return (s[3] if 'quarter' in a and 'quarter' not in s[3] else a), ''
        if ok and x in y: return a, ''                                       # the data also has the ways: "42 = 3 tens and 12 ones. ..."
        if not ok: return s[3], '' if fits(p[2], s[3]) else 'the boxes are for ' + ', '.join(p[2])
        if fits(p[2], a) and not (p[1] & s[4]): return a, ''                # the slide has another picture
        return s[3], 'the slide says ' + s[3] + ', the lesson data ' + a
    if not words(p[0]) and not p[2]: return a, 'no words and no boxes to compare'
    if not ok: return a, 'not found on the slides, and the lesson data has another problem'
    return a, '' if fits(p[2], a) else 'the boxes are for ' + ', '.join(p[2])
