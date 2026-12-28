#!/usr/bin/env python3
"""A challenge problem in every lesson (Tim, 25 Dec): one in You Do ("y") and one in Extra Practice ("e").

data/*.json holds the problems (see PICTURES.md for the pictures, lc_draw.py draws them). "swap": the problem takes the place of
a plain ★★★; "add": it comes after the last problem of its part. This writes them into the built pages, in place: the slide and
its notes, the You Do answers, the Guide, sheet.html / extra.html, guide3, steps-write, students_say, tier23, Materials and
Show answer's finished pictures.

    python3 build.py [slug ...]     write the lessons (all with no name); a page that has its problems is left as it is
    python3 build.py --list         what a run would do, and what stops it
    run.py --redo slug.e slug.y2    write these problems again where they stand, after their data changed ("e2" and "y2" in
                                    data/older.json are older ★★★ that got a new problem; "q" is the problem's id)
    change(LESSONS)                 lessons.py calls it, so every later build has the problems

applied.json keeps which problem id each one has. Afterwards: fit.py (rows of the printed pages, PDFs), the README's checks."""
import glob, gzip, html as H, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); LES = os.path.dirname(B)
for p in (B, HERE):
    if p not in sys.path: sys.path.append(p)          # at the end: mastery/ and challenge/ have files of the same names
from first_step import first_step

APPLIED = os.path.join(HERE, 'applied.json')
SIGNS = ('+', '−', '×', '÷', '<', '>', '=')
READY = os.path.join(HERE, 'ready.json.gz')                          # the same problems as the def files have them, for change()
PARTS = {'y': 'You Do', 'e': 'Extra Practice'}
YOUNG = ('PK4', 'Kindergarten', 'Grade 1', 'Grade 2')                 # their Guide has a No writing card
NUM = re.compile(r'\d[\d,]*(?:\.\d+)?|\d+:\d\d')
esc = lambda s: H.escape(s, quote=False)


def data():
    D = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'data', '*.json'))):
        for s, d in json.load(open(f, encoding='utf-8')).items(): D.setdefault(s, {}).update(d)
    return D


# ---------- the lines of a problem: {x} = a box with a sample answer, { } = an empty box, [n/d] = a fraction ----------
def choices(l): return '{' not in l and '=' not in l and l.count(' · ') >= 1


def filled(l):
    """a line as words, with its sample answers: "[{2}/{3}] + {4} = 5" -> "2/3 + 4 = 5" """
    return re.sub(r'\s+', ' ', re.sub(r'\[([^\]]*)\]', r'\1', re.sub(r'\{([^{}]*)\}', lambda m: m[1].strip() or '□', l))).strip()


def samples(d): return [filled(l) for l in d.get('lines') or [] if not choices(l) and '□' not in filled(l)]


def boxed(l, box, sep):
    """a line as HTML: box(x) draws the box of answer x"""
    if choices(l): return sep.join(('ch', x.strip()) and f'\1{esc(x.strip())}\2' for x in l.split(' · '))
    put = lambda s: re.sub(r'\{([^{}]*)\}', lambda m: box(m[1].strip()), s)
    out = ''
    for p in re.split(r'(\[[^\]/]*(?:\{[^}]*\})?[^\]/]*/[^\]]*\])', l):
        m = re.fullmatch(r'\[(.*?)/(.*)\]', p)
        if m: out += f'<span class="sfrac{" fbox" if "{" in p else ""}"><span class="fn">{put(m[1].strip())}</span><span class="fd">{put(m[2].strip())}</span></span>'
        else: out += re.sub(r'\{([^{}]*)\}', lambda m: box(m[1].strip()), esc(p))
    return re.sub(r' {2,}', ' &nbsp; ', out)


def width(l):
    """about how wide a line is on a slide, in letters (a box is 1.9 for each digit)"""
    n = 0.0
    def frac(m): return '~' * max(2, *(round(1.9 * max(1, len(x.strip('{} ')))) for x in m[1].split('/')))
    l = re.sub(r'\[([^\]]*/[^\]]*)\]', frac, l)
    for m in re.finditer(r'\{([^{}]*)\}|.', l): n += 1 if m[1] is None else .6 + 1.9 * max(1, len(m[1].strip())) if not re.search('[a-z]', m[1]) else 1.5 + .85 * len(m[1])
    return n


def cut(l, most=27):
    """a line too wide for a slide, in two parts at a good place: after the arrow, between two sentences, before the last ="""
    if width(l) <= most: return [l]
    for at in (r' {3,}', r'(?<=[.;]) | · ', r' (?=and )', r'(?<=→) ', r'(?<=[^ ][,:]) ', r' (?=has |is worth )', r' (?==)'):
        P = [m.end() for m in re.finditer(at, l) if l[:m.end()].count('(') == l[:m.end()].count(')') and l[:m.end()].count('{') == l[:m.end()].count('}') and min(width(l[:m.end()]), width(l[m.end():])) >= width(l) * .2]
        if '==' in at and width(l) < 40: P = P[1:]
        if P: break
    else: return [l]
    k = min(P, key=lambda k: max(width(l[:k]), width(l[k:]))); return [l[:k].rstrip(' ·'), l[k:].strip()]


def cuts(L, most=27, whole=False):
    """the lines of a problem, each cut where it is too wide. Lines that are the same but for their answers are cut at the same place"""
    P = [cut(l, most) for l in L]; T = [re.sub(r'\{[^{}]*\}', '{}', l) for l in L]
    if len(L) < 2 or len(set(T)) > 1 or len({(len(p), re.sub(r'\{[^{}]*\}', '{}', p[0])) for p in P}) == 1: return P
    if whole and any(len(p) == 1 for p in P): return [[l] for l in L]                          # on paper they get a little smaller instead
    n = len(re.sub(r'\{[^{}]*\}', '{}', next(p for p in P if len(p) > 1)[0])); out = []
    for l in L:
        k = next(k for k in range(1, len(l) + 1) if l[:k].count('{') == l[:k].count('}') and len(re.sub(r'\{[^{}]*\}', '{}', l[:k])) == n); out.append([l[:k].rstrip(' ·'), l[k:].strip(' ·')])
    return out


def one_line(d, body):
    """each line of the slide stays on one line, and is made smaller if it must be (one_line.py marks the problems that need it)"""
    if not d.get('one_line') or '<span style="white-space:nowrap">' in body: return body
    return ''.join(x if x.startswith('<br') or not x.strip() else f'<span style="white-space:nowrap">{x}</span>' for x in re.split(r'(<br>(?:<span style="display:block;height:[.\d]+em"></span>)?)', body))


def even(d):
    """"even": every box is as long as the longest answer (how many digits it has would give the answer away)"""
    return max(len(x.strip()) for l in d['lines'] for x in re.findall(r'\{([^{}]*)\}', l))


def slide_body(d, svg):
    import render_html as R, fix_box_words as FB
    def box(x):
        if not x: return R.SBOX
        if d.get('even'): return FB.wide('0' * even(d), R.jbox('1')).replace('0' * even(d), x)
        return R.jbox(x) if NUM.fullmatch(x) else FB.wide(x, R.jbox('1'))
    L = d.get('lines') or []; one = lambda l: re.sub('\1(.*?)\2', r'<span class="sch">\1</span>', boxed(l, box, ''))
    pic = f'<div class="pvis">{svg}</div>' if svg else ''; W = [width(l) for l in L]
    v = re.search(r'viewBox="\S+ \S+ ([\d.]+) ([\d.]+)"', svg or ''); tall = v and float(v[2]) > .3 * float(v[1]); fr = any(re.search(r'\[[^\]]*/', l) for l in L)
    if svg and len(L) > 1 and sum(W) + 4 * (len(L) - 1) <= (56 if fr else 40 if tall else 34 if len(L) > 2 else 26) and not any(map(choices, L)):
        body = '&emsp;&emsp;'.join(map(one, L))                      # short lines side by side: they can be larger
    else:
        P = cuts(L)
        if sum(map(len, P)) > (3 if svg else 4) or max(W, default=0) < 30: P = [[l] for l in L]      # more rows would only be smaller
        gap = '<br><span style="display:block;height:.4em"></span>' if any(len(p) > 1 for p in P) else '<br>'
        body = gap.join('<br>'.join(map(one, p)) for p in P)
    if L: pic += f'<div class="frame{"" if svg else " huge"}">{one_line(d, body)}</div>'
    return pic


def print_lines(d, grade='', half=False):
    L = d.get('lines') or []; C = cuts(L, (26 if half else 32) if grade in YOUNG else 36, True)
    P = [re.split(r' · ', l) if grade in YOUNG and width(l) > 30 and ' · ' in l and not choices(l) else c for l, c in zip(L, C)]
    return sum(P, []) if sum(map(len, P)) <= (4 if grade in YOUNG and not any('/' in l for l in L) else 3) else L


def print_work(d, grade='', half=False):
    """the printed lines, as the def files write them"""
    def box(x):
        if not x: return '<span class="box" data-aw="3"></span>'
        if d.get('even'): return f'<span class="box" data-aw="{even(d)}"></span>'
        return f'<span class="box" data-an="{x}"></span>' if NUM.fullmatch(x) and ':' not in x else f'<span class="box" data-aw="{min(14, max(1 if x in "<>=+−×÷" else 3, len(x)))}"></span>'
    out = ''
    for l in print_lines(d, grade, half):
        if choices(l): out += '<p class="choices">' + ''.join(f'<span class="ch">{esc(x.strip())}</span>' for x in l.split(' · ')) + '</p>'
        else: out += f'<p class="frame">{boxed(l, box, "")}</p>'
    return out


def answer(d):
    """the answer for the teacher's keys: the sample answers and what else works"""
    s = samples(d) or [re.sub(r'^So ', '', d['steps'][-1])]
    nums = lambda t: set(re.findall(r'\d[\d,]*(?:[.:/]\d+)?', t))
    if not samples(d) and nums(s[0]) and nums(s[0]) <= nums(d['also']): return d['also']      # the same numbers two times
    a = ' · '.join(x.rstrip('.') for x in s) + '.'
    return a[0].upper() + a[1:] + ' ' + d['also']


# ---------- the Guide ----------
def chunks(s, most=3):
    """words in short chunks for the Class echo (at most 7 words each)"""
    size = lambda c: len(re.findall(r"[A-Za-z]+(?:'[a-z]+)?|\d+(?:[.,/]\d+)*|[+−×÷=<>]", re.sub(r'[*\[\]]', '', c)))
    out = []
    for sent in re.split(r'(?<=[.?!])\s+', s.strip()):
        w = sent.split(' ')
        while size(' '.join(w)) > 7:
            ks = [k for k in range(2, len(w) - 1) if size(' '.join(w[:k])) <= 7]
            if not ks: break
            def good(k):                                          # best places to stop: after a comma, before "and", "so", "="
                left, right = w[k - 1], w[k]
                g = 6 if left[-1:] in ',:;' else 5 if right in ('and', 'so', 'then', 'or', 'but', 'to', 'by', 'with', 'in', 'on', 'of', 'from', 'when', 'that', 'than', 'as', 'at', 'is', 'are', 'must', 'can', '=') else 0
                if left in ('a', 'an', 'the', '+', '−', '×', '÷', '=', 'of', 'to', 'in', 'my', 'is', 'each', 'and', 'same', 'more', '<', '>'): g -= 5
                if right in '+−×÷': g -= 1
                return g, -abs(size(' '.join(w[:k])) - size(' '.join(w)) / 2)
            k = max(ks, key=good); out.append(' '.join(w[:k])); w = w[k:]
        out.append(' '.join(w))
    j = 0
    while j < len(out) - 1:                                        # two short ones together
        if len(out) > most and size(out[j]) + size(out[j + 1]) <= 7: out[j:j + 2] = [out[j] + ' ' + out[j + 1]]
        else: j += 1
    return out[:most] if len(out) > most else out


def script(d, words=()):
    """Students say: the idea | one answer that works"""
    idea = ' / '.join(chunks(d['say']))
    for w in sorted(words, key=len, reverse=True):
        m = re.search(r'\b' + re.escape(w) + r's?\b', idea, re.I)
        if m and len(w) > 2: idea = idea[:m.start()] + '*' + m[0] + '*' + idea[m.end():]; break
    if d.get('echo'): return idea + ' | ' + d['echo']                # the answer the Steps make, written by hand (chunks and blanks too)
    line = next((l for l in d.get('lines') or [] if '{' in l and '{ }' not in l and '{}' not in l), None)
    if line:
        t = re.sub(r'\[([^\[\]]*\{[^\]]*)\]', lambda m: '⟦' + re.sub(r'[{}]', '', m[1]) + '⟧', line)
        t = re.sub(r'\[([^\]]*)\]', r'\1', t); t = re.sub(r'\{([^{}]*)\}', r'[\1]', t).replace('⟦', '[').replace('⟧', ']')
        t = re.sub(r'\s+', ' ', t).strip()
        c = chunks(t, 9)
        if len(c) <= 3: return idea + ' | ' + ' / '.join(c)
    s = re.sub(r'^So ', '', d['steps'][-1]).replace('[', '').replace(']', ''); s = s[0].upper() + s[1:]
    nums = list(re.finditer(r'(?<![\w/.,])\d[\d,./]*(?<![.,])', s))
    if nums: a, b = nums[-1].span()
    else: m = re.search(r'([\w°²-]+)[.!]?$', s); a, b = m.span(1)
    return idea + ' | ' + ' / '.join(chunks(s[:a] + '[' + s[a:b] + ']' + s[b:]))


SETS = [('linking cube', '1 bag of linking cubes'), ('base 10', '1 set of base 10 blocks'), ('place value counter', '1 set of place value counters'), ('fraction strip', '1 set of fraction strips'),
        ('square tile', '1 bag of square tiles'), ('number card', '1 set of number cards'), ('counter', '1 bag of counters'), ('straw', '1 bag of straws'), ('coin', '1 set of play coins and notes'), ('notes', '1 set of play coins and notes'),
        ('geared clock', '1 geared clock'), ('clock', '1 clock'), ('ruler', '1 ruler'), ('geoboard', '1 geoboard'), ('grid paper', '1 sheet of grid paper'), ('number line', '1 number line'), ('ten frame', '2 ten frames'),
        ('protractor', '1 protractor'), ('paper', '1 sheet of paper'), ('scale', '1 scale per group'), ('pitcher', '1 measuring pitcher per group'), ('string', '1 piece of string'), ('2D shape', '1 set of 2D shapes'),
        ('3D shape', '1 set of 3D shapes'), ('cone', '1 set of 3D shapes'), ('picture card', '1 set of picture cards'), ('toy', '1 set of small toys')]


def materials(near, d):
    """the Materials line: what the lesson uses, as sets (this problem has more than one answer, so no exact numbers)"""
    n = {}
    for v in near:
        for x in v.split(', '):
            s = next((s for k, s in SETS if k in x), None)
            if s: n[s] = n.get(s, 0) + 1
    top = sorted(n, key=lambda s: -n[s])[:1]
    if (d.get('draw') or {}).get('grid') and '1 sheet of grid paper' not in top: top.append('1 sheet of grid paper')
    if 'cards' in (d.get('draw') or {}): top.append(f'{len(d["draw"]["cards"])} cards')
    return ', '.join(top or ['1 sheet of paper'])


def intro(d):
    p = d['p']
    if d.get('intro'): return d['intro']
    n = re.search(r'\b(?:Find|Make|Draw|Write) (\d+) (?:different |other )?ways?\b', p)
    if n: return f'In this problem we find {n[1]} ways that work.'
    if re.search(r'\ball the\b|\bfind all\b', p, re.I): return 'In this problem we find all the answers that work.'
    if re.search(r'\byour own\b', p): return 'In this problem we make our own.'
    if re.match(r'(?:Draw|Color|Make|Build)\b', p): return 'In this problem we make one that works. There is more than one way.'
    return 'In this problem more than one answer works.'


TIER = {0: 'Do 1 way together. Then the student makes a different one.', 1: 'Give the first number. The student finds the rest, then tries a different first number.',
        2: 'Show 2 answers: 1 that works and 1 that does not. Ask, which one works? Then find 1 more.'}


def guide(d, q, grade, mat, tools, words=()):
    """the Guide of the problem, with the same parts as every other problem"""
    star = '★★★ '; li = lambda xs: '<ol>' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ol>'
    s = samples(d); one = s[0].rstrip('.') if s else re.sub(r'^So ', '', d['steps'][-1]).rstrip('.')
    kind = 0 if grade in ('PK4', 'Kindergarten') or not s else 1 if re.match(r'\s*\{\d', (d.get('lines') or [''])[0]) else 2
    a = lambda v: H.escape(json.dumps(v, ensure_ascii=False))
    noun = re.sub(r'^\d+ (?:bag of |set of |sheet of )?', '', mat.split(', ')[0]).replace(' per group', '')
    noun = ('the ' if not noun.startswith('paper') else '') + noun
    stuck = f'Start with this one: {esc(one)}. Ask, what could you change?'; hands = [first_step(noun, one, d.get('slug', '')) or f'Use {noun} to make 1 answer.', 'Check it. Does it fit the question?', 'Change it to make a different answer.']
    if d.get('closed'): stuck, hands = f'Do step 1 together: {esc(d["steps"][0])}', [f'Use {noun} to show the problem.', 'Find the part that is wrong.', 'Fix it. Say the right answer.']      # one right answer: find the mistake
    ask = d['ask']; g = f'<div class="gtools" data-tools="{a(tools[:2])}"></div>' if tools else '<div class="gtools"></div>'
    g += f'<h4>Introduce</h4><p>{intro(d)}</p><h4>Teaching point</h4><p>{star}{esc(d["why"])}</p><h4>How to do it</h4>' + li(d['steps'])
    g += f'<h4>Tell students</h4><p>“{esc(d["say"])}”</p><h4>ELL access</h4><p>Students say: “{esc(script(d, words))}”</p>'
    g += f'<h4>Tier 2-3 access</h4><p>{d.get("tier") or TIER[kind]}</p>'
    g += f'<h4>Watch for</h4><p>{esc(d["mistake"])} Response: “{esc(ask)}”</p><h4>If stuck</h4><p>{stuck}</p>'
    g += f'<details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools"' + (f' data-tools="{a(tools[:2])}"' if tools else '') + '></div>'
    g += '<h5>Concrete (hands-on)</h5>' + li(hands)
    if tools: g += f'<div class="gstool" data-role="concrete" data-best="{a(tools[:1])}"></div>'
    g += '<h5>Visual</h5>' + li(['Draw a picture of the answer.' if not d.get('draw') else 'Point to each part of the picture.', *d['steps'][:2]])
    if tools: g += f'<div class="gstool" data-role="visual" data-best="{a(tools[1:2] or tools[:1])}"></div>'
    g += f'<h5>Teacher words</h5><p>“{esc(d["why"])}”</p><h5>More ideas</h5><p>{esc(d["also"])}</p></details>'
    if tools: g += f'<div class="gbest" data-src="best" data-best="{a(tools)}"></div>'
    if grade in YOUNG:
        l = next((l for l in d.get('lines') or [] if '{' in l), None)
        frame = re.sub(r'\s+', ' ', re.sub(r'\[([^\]]*)\]', r'\1', re.sub(r'\{[^{}]*\}', '___', l))) if l else 'My answer is ___.'
        np = {'mode': 'say', 'prompt': 'Tell me the right answer.' if d.get('closed') else 'Tell me 1 answer that works.' if l else 'Point and tell me what you made.', 'frame': frame, 'correct_when': f'Says one that works, like {one}. {d["also"]}'}
        if tools: np['tool'] = tools[0]
        g += f'<div class="gnopencil" data-np="{a(dict(np, key=q))}"></div>'
    return g


# ---------- the Steps ----------
WIDE = 54   # letters in a row under the picture: a longer row gets so small that nobody can read it, or it is cut off
def broken(rows):
    """long rows on 2 or more lines: cut at each label (Cats: ... Dogs: ...), or 1 time near the middle"""
    out = []
    for r in rows:
        if len(re.findall(r'[a-z]:', r)) > 1: out += re.split(r' (?=(?:[a-z]+|Hexagon):)', r); continue
        at = [m.start() for m in re.finditer(r'(?<=[a-z.,]) (?=[A-Z]|then )| (?=and less than |than a |= )|(?<=:) (?=\d)', r)] if len(r) > 36 else []
        if at: c = min(at, key=lambda x: abs(x - len(r) / 2)); out += [r[:c], r[c + 1:]]
        else: out.append(r)
    return out


def steps(d, svg, marks, grade):
    s = samples(d); lines = [l for l in d.get('lines') or [] if not choices(l)][:3]
    goal = intro(d).replace('In this problem we find ', 'We find: ').replace('In this problem we make our own.', 'We find: our own problem that works.')
    goal = goal.replace('In this problem we make one that works. There is more than one way.', 'We find: one that works.').replace('In this problem more than one answer works.', 'We find: an answer that works.')
    row = lambda l, show: re.sub(r'\s+', ' ', re.sub(r'\[([^\]]*)\]', r'\1', re.sub(r'\{([^{}]*)\}', lambda m: m[1] if m[1].strip() and show(m[1].strip()) else '?', l)))
    seen, write, n = '', [], len(d['steps'])
    for i, t in enumerate(d['steps']):
        seen += ' ' + t; last = i == n - 1
        num = lambda x: last or bool(x) and bool(re.search(r'(?<![\w.,])' + re.escape(x) + r'(?![\w]|[.,]\d)', seen))
        rows = [row(l, num if k == 0 else (lambda x: last)) for k, l in enumerate(lines)]
        rows = rows[:1] if not last else rows
        if any(len(row(l, lambda x: 1)) > WIDE for l in lines): rows = broken(rows)
        pic = []
        if svg: pic.append(dict({'k': 'own'}, **({'marks': marks} if last and marks else {})))
        if rows and ('?' in rows[0] or last or not svg): pic.append({'k': 'eq', 'rows': [r for r in rows if r]})
        write.append(pic[0] if len(pic) == 1 else pic)
    v = {'goal': goal, 'steps': d['steps'], 'why': d['why'], 'say': (chunks(d['say'], 2) + chunks(s[0] if s else re.sub(r'^So (.)', lambda m: m[1].upper(), d['steps'][-1]), 2))[:4],
         'answer': answer(d)}
    look = [] if grade == 'PK4' else [['Look at the picture. What is wrong?' if d.get('closed') else 'Look at the picture. What can we choose?' if svg else 'Look at the question. What can we choose?', write[0]]]   # Pre-K has no See it part
    if all(write): v['pic'] = {'first': True, 'see': look, 'write': write}
    return v


# ---------- one lesson ----------
_P = None
def pictures(key, d):
    import lc_draw as DR
    global _P
    if _P is None: _P = DR.load()
    return DR.picture(key, d.get('draw'), _P)


def item(slug, k, d, grade):
    """the problem as a def file has it (render_html, render_sheet2 and add_keys read this)"""
    import render_html as R
    was, R.GRADE = R.GRADE, grade
    svg, marks = pictures(f'{slug}.{k}', d); s = samples(d)
    p = {'stars': 3, 'prompt': esc(d['p']), 'work': print_work(d, grade, k[0] == 'e'), 'a': answer(d), 'guide': d.get('_guide', ''), 'lc': f'{slug}.{k}', 'lc_body': slide_body(d, svg),
         'lc_say': d['also'], 'lc_row': (' · '.join(x.rstrip('.') for x in s) + '. ' if s else '') + ('' if s and len(d['also']) > 45 else d['also'])}
    if svg: p['svg'] = svg
    p['lc_boxes'] = [x.strip() for l in d.get('lines') or [] for x in re.findall(r'\{([^{}]*)\}', l)]
    word = lambda x: d.get('even') or not NUM.fullmatch(x.strip()) and x.strip() not in SIGNS
    p['lc_words'] = [(n, width(re.sub(r'\{([^{}]*)\}', lambda m: '' if word(m[1]) else m[0], l))) for l in print_lines(d, grade, k[0] == 'e') for n in [sum(map(word, re.findall(r'\{([^{}]*)\}', l)))] if n]
    if k[0] == 'e': p['extra'] = True
    R.GRADE = was
    return p, svg, marks


def apply(slug, D, L, out, redo=None):
    """write a lesson's problems into its built files; {part: id}. out collects materials, show answer marks and pages.
    redo {key: problem id}: only these problems, each in the place it has"""
    import extra_new as XN, exit_match as EM, render_html as R, render_sheet2 as R2, render_sheet_weasy as W, students_say as SS, lc_tools as tools
    page = os.path.join(LES, slug, 'index.html'); t = open(page, encoding='utf-8').read()
    if not redo and '<!--challenge ' in t: return None
    grade = L['grade']; R.GRADE = R2.GRADE = grade; ids = {}
    names = ('guideProblems', 'guideSlides', 'guideIntros', 'notes'); gp, gs, gi, notes = (SS.field(t, n)[2] for n in names)
    files = {f: open(os.path.join(LES, slug, f), encoding='utf-8').read() for f in ('sheet.html', 'extra.html') if os.path.exists(os.path.join(LES, slug, f))}
    mats = out['near'](slug); words = [w['w'] for w in (SS.field(t, 'keyWords') or [0, 0, []])[2] if isinstance(w, dict) and w.get('w')]
    st, g3, says, tiers, marks_of = {}, {}, {}, {}, {}; new_mat = {}; was = set()
    for k in redo or ('y', 'e'):
        d = D.get(k)
        if not d: continue
        if redo: d = dict(d, mode='swap')
        part = PARTS[k[0]]; f = 'sheet.html' if k[0] == 'y' else 'extra.html'
        ss = [m[0] for m in XN.SEC.finditer(t)]; where = EM.places(t, gp); mine = [q for q in where if XN.bar(ss[where[q]]) == part and q.startswith('youdo')]
        if not mine: raise ValueError(f'{k}: no {part} slides')
        top = max(int(q[6:]) for q in gp if re.fullmatch(r'youdo-\d+', q))
        if redo:                                                       # its slide is the one with its Guide (2 Extra Practice slides may have the same number)
            q = redo[k]; at = [n for n, h in enumerate(gs) if h == gp[q]['html'] and n < len(ss) and XN.bar(ss[n]) == part]
            i = at[0] if len(at) == 1 else where[q]; num = int(re.search(r'badge pb">(\d+)', ss[i])[1]); was.add(SS.key(gp[q]['html']))
            if '★' not in ss[i]: raise ValueError(f'{k}: {q} is not a ★ slide')
        elif d['mode'] == 'swap':
            q = next((q for q in mine if where[q] == d['slide'] - 1), None) if not out.get('moved') else None
            if q is None or '★★★' not in gp[q]['label'] + ss[where[q]]: q = next((q for q in mine if '★★★' in gp[q]['label'] + ss[where[q]]), None)
            if q is None: raise ValueError(f'{k}: the ★★★ to swap is gone (slide {d["slide"]})')
            i = where[q]; num = int(re.search(r'badge pb">(\d+)', ss[i])[1])
        else:
            q = f'youdo-{top + 1}'; all_ = [x for x in where if XN.bar(ss[where[x]]) == part]   # an old exit problem (exit-1) can be the last one there
            i = max(where[x] for x in all_) + 1; num = max(int(re.search(r'badge pb">(\d+)', ss[where[x]])[1]) for x in all_) + 1
        near = [gp[x]['html'] for x in sorted(mine, key=lambda x: where[x], reverse=True)] + [v['html'] for x, v in gp.items() if x.startswith('youdo') and x not in mine]
        tl = tools.best(d, grade, near); mat = materials(mats, d); d = dict(d, _guide=guide(d, q, grade, mat, tl, words)); p, svg, marks = item(slug, k, d, grade)
        small = re.search(r'<small[^>]*>(.*?)</small>', ss[where[mine[0]]]); T = H.unescape(small[1]) if small else L['title']
        s = R.slide('You Do', R.bar(part, T, 'You Do') + f'<b class="badge pb">{num}</b><div class="prompt">★★★ {p["prompt"]}</div>' + p['lc_body'], '', d['also'])['html']
        js = next((m for x in mine for m in [re.search(r'--js:(clamp\([^)]*\))', ss[where[x]])] if m), None)
        if js: s = re.sub(r'--js:clamp\([^)]*\)', '--js:' + js[1], s)
        note, it, g = XN.flat(R.teacher_notes(p)), intro(d), d['_guide']
        lab = f'{part} {num} ★★★'; ans = next((n for n, x in enumerate(ss) if XN.bar(x) == 'You Do answers'), None)
        li = f'<li><b class="badge">{num}</b><span class="st">★★★</span><span class="q">{R.stack_fracs(R.plain(p["prompt"]))}</span><span class="a">{R.stack_fracs(esc(p["lc_row"]))}</span></li>'
        old = gp.get(q)
        spans = [m.span() for m in XN.SEC.finditer(t)]
        if k[0] == 'y' and ans is not None:                              # its line on the answers slide, and its Guide there
            a, z = spans[ans]; x = ss[ans]; lis = list(re.finditer(r'<li\b.*?</li>', x, re.S))
            if d['mode'] == 'swap':
                m = lis[num - 1]; x = x[:m.start()] + li + x[m.end():]
                if gs[ans]:
                    if old['html'] in gs[ans]: gs[ans] = gs[ans].replace(old['html'], g, 1)
                    else: gs[ans] = guide_block(gs[ans], num, g)
            else:
                x = x[:lis[-1].end()] + li + x[lis[-1].end():]
                if gs[ans]: gs[ans] += f'<div class="gq"><div class="gqh">{num} · ★★★</div>{g}</div>'
            t = t[:a] + x + t[z:]
            def ans3(e, d=p, num=num, add=d['mode'] == 'add'):
                r = e['look_for']['right']; a = H.unescape(d['a'])
                e['look_for']['right'] = r + f' · {num}: {a}' if add else re.sub(rf'(^|· ){num}: .*?(?= · {num + 1}: |$)', lambda m: f'{m[1]}{num}: {a}', r, count=1)
            g3['ans'] = ans3
        if d['mode'] == 'swap':
            a, z = [m.span() for m in XN.SEC.finditer(t)][i]; t = t[:a] + s + t[z:]; gs[i], gi[i], notes[i] = g, it, note
        else:
            a = [m.span() for m in XN.SEC.finditer(t)][i - 1][1]; t = t[:a] + '\n' + s + t[a:]
            for v, x in ((gs, g), (gi, it), (notes, note)): v.insert(i, x)
            for n in [n for n in g3 if isinstance(n, int) and n >= i + 1][::-1]: g3[n + 1] = g3.pop(n)
            XN.make_room_g3 = None; out['room'](slug, i + 1)
        gp[q] = {'label': lab, 'sec': 'You Do', 'html': g, 'intro': it}
        g3[i + 1] = {'say': d['say'], 'ask': d['ask'], 'right': answer(d), 'mistake': d['mistake']}
        st[q] = steps(d, svg, marks, grade); new_mat[i + 1] = mat
        key = SS.key(g); says[key] = script(d, words); tiers[key] = SS.sections(g)['Tier 2-3 access']
        if marks: marks_of[lab.rsplit(' ', 1)[0]] = marks
        if f in files:
            x = files[f]
            if redo and not XN.cell_at(x, q): out.setdefault('no_paper', []).append((slug, k, q))      # it stands on a slide only
            elif d['mode'] == 'swap' and XN.cell_at(x, q): files[f] = swap_cell(x, q, p, grade, EM, XN, R2, W, d.get('wide')); out['fit'].append((slug, f, q, 'swap'))
            else: files[f] = add_cell(x, q, p, grade, EM, XN, R2, W); out['fit'].append((slug, f, q, 'add'))
        mode = D[k]['mode']; ids[k] = {'q': q, 'mode': mode}; out.setdefault('ready', {}).setdefault(slug, []).append([q, mode, p])
    for name, v in zip(names, (gp, gs, gi, notes)): t = XN.put(t, name, v)
    if not redo: t = t.rstrip('\n') + f'\n<!--challenge {json.dumps(ids)}-->\n'
    open(page, 'w', encoding='utf-8').write(t)
    for f, x in files.items(): open(os.path.join(LES, slug, f), 'w', encoding='utf-8').write(x)
    path = os.path.join(LES, 'steps-write', slug + '.json')
    if os.path.exists(path): EM.set_steps(path, dict(json.load(open(path, encoding='utf-8')), **st))
    else: open(path, 'w', encoding='utf-8').write(json.dumps(st, ensure_ascii=False, indent=1) + '\n')
    path = os.path.join(LES, 'guide3', slug + '.json'); fix = g3.pop('ans', None); XN.set_guide3(path, g3)
    if fix:
        n = next(n for n, m in enumerate(XN.SEC.finditer(t), 1) if XN.bar(m[0]) == 'You Do answers')
        XN.edit_json(path, lambda j: [fix(e) for e in j['slides'] if e['n'] == n and e.get('look_for', {}).get('right')])
    for folder, name, v in (('students_say', 'scripts', says), ('tier23', 'lines', tiers)):
        f = os.path.join(B, folder, slug + '.json')
        old = was - {SS.key(x) for x in gs if x} - {SS.key(b) for x in gs if x for _, _, b in SS.blocks(x)}      # words of a problem that is gone
        if os.path.exists(f): XN.edit_json(f, lambda j: (j[name].update(v), [j[name].pop(x, None) for x in old]))
    out['materials'](slug, new_mat); out['marks'][slug] = marks_of
    return ids


def guide_block(t, num, g):
    """the Guide of the answers slide with g for problem num (its text there was not the same as on its own slide)"""
    m = re.search(rf'<div class="gq"><div class="gqh">{num} · [^<]*</div>', t)
    if not m: raise ValueError(f'You Do {num} is not on the answers Guide')
    d = 0
    for x in re.finditer(r'<div\b|</div>', t[m.start():]):
        d += 1 if x[0] != '</div>' else -1
        if d == 0: return t[:m.end()] + g + t[m.start() + x.start():]
    raise ValueError(f'You Do {num}: the answers Guide does not close')


def printed(q, p, num, wide, grade, EM, R2, W):
    """the printed cell, with its stars, and its picture as large as the cell and `room` (px, the height of its row) let it"""
    c = W._paint_order(W._chrome_borders(R2._cap_minh_cells(R2._paper_minh(EM.built(q, p, num, 'youdo', wide, R2, grade)))))
    if 'class="stars"' not in c: c = re.sub(r'(<span class="num">\d+</span>)', r'\1<span class="stars">★★★</span>', c, count=1)
    c = crop_cards(c if wide else tall_boxes(c)); n = iter(p.get('lc_boxes') or []); cap = max(26, min([((172 if wide else 78) - 4.6 * t) / k for k, t in p.get('lc_words') or []], default=80))      # so that a line with 2 word boxes stays 1 line
    def box(m):                                                        # a box for a word: the same length in the whole problem (its length may not give the word away), one line high; for a sign: a small square
        x = next(n, ''); w = 13 if x in SIGNS else min(80, cap, max([26] + [4.4 * len(y) + 8 for y in p.get('lc_boxes') or [] if not NUM.fullmatch(y)]))
        return f'{m[1]}height:13.00mm;width:{w:.2f}mm' if 'wbx' in m[1] else m[0]
    c = re.sub(r'(<span class="box[^"]*"[^>]*?style=")[^"]*', box, c)
    def close(m):                                                      # lines close together: the page's own line height leaves twice the room a box needs
        H = [float(h) for h in re.findall(r'height:([\d.]+)mm;width', m[0])]; fs = re.search(r'font-size:(?:calc\()?([\d.]+)mm', m[0])
        if 'frac' in m[0] or not (H or fs): return m[0]
        lh = f'line-height:{max(H + [float(fs[1]) * 1.15 if fs else 0]) + 3:.2f}mm !important'
        p, inside = m[0].split('>', 1); p = p.replace('style="', f'style="{lh};', 1) if 'style="' in p else p + f' style="{lh}"'
        return p + '>' + re.sub(r'<span class="(u|u [^"]*)"( style="([^"]*)")?', lambda u: f'<span class="{u[1]}" style="{lh}{";" + u[3] if u[3] else ""}"', inside)
    c = re.sub(r'<p class="ans[^>]*>.*?</p>', close, c, flags=re.S)
    big = re.search(r'<p class="ans frame" style="(?:line-height:[^;]*;)?(font-size:[^;"]*)', c)                    # a line with no box is as large as the others
    return re.sub(r'<p class="frame">', f'<p class="frame" style="{big[1]};line-height:1.5">', c) if big else c



def tall_boxes(c):
    """empty boxes to draw in, in half a row: one under the other and taller, so that there is room to draw"""
    m = re.search(r'<svg\b[^>]*>(.*?)</svg>', c, re.S); R = m and re.findall(r'<rect\b[^>]*fill="white"[^>]*/>', m[1])
    if not R or len(R) > 2 or re.sub(r'<rect\b[^>]*fill="white"[^>]*/>', '', m[1]).strip(): return c
    if any(re.search(r' width="([\d.]+)" height="\1"', r) for r in R): return c                              # squares stay squares
    h = 500 if len(R) == 1 else 300; size = lambda r, i: re.sub(r' (x|y|width|height)="[^"]*"', '', r).replace('<rect', f'<rect x="3" y="{3 + i * (h + 16)}" width="454" height="{h}"', 1)
    H1 = len(R) * (h + 16) - 10; tag = re.sub(r'viewBox="[^"]*"', f'viewBox="0 0 460 {H1}"', m[0][:m[0].index('>') + 1])
    return c.replace(m[0], tag + ''.join(size(r, i) for i, r in enumerate(R)) + '</svg>', 1)


def crop_cards(c):
    """a picture that is only a row of cards: no empty paper beside them, so that they print large"""
    m = re.search(r'<svg\b[^>]*viewBox="0 0 640 ([\d.]+)"[^>]*>(.*?)</svg>', c, re.S)
    if not m or re.search(r'<(?:circle|path|line|ellipse|poly)', m[2]) or '<rect x=' not in m[2]: return c
    xs = [(float(a), float(w)) for a, w in re.findall(r'<rect x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', m[2])]
    if any(f != '#fdf3d0' for f in re.findall(r'<rect\b[^>]*fill="([^"]*)"', m[2])): return c             # not only cards: its words may stand beside it
    a = min(x for x, _ in xs) - 6; z = max(x + w for x, w in xs) + 6
    new = re.sub(r'viewBox="[^"]*"', f'viewBox="{a:g} 0 {z - a:g} {m[1]}"', m[0], count=1)
    return c.replace(m[0], new, 1)


def own_row(x, q, EM, XN):
    """half of a row: the row becomes 2 rows, one for each problem, so that a picture to draw on is large"""
    a, z = XN.cell_at(x, q)
    if EM.full(x[a:z]): return x
    b = x.rindex('<div style="height:', 0, a); d = 0
    for m in re.finditer(r'<div\b|</div>', x[b:]):
        d += 1 if m[0] != '</div>' else -1
        if d == 0: end = b + m.end(); break
    blk = x[b:end]; Q = re.findall(r'data-q="([\w-]+)"', blk)
    if len(Q) != 2: return x
    C = [blk[slice(*XN.cell_at(blk, y))] for y in Q]; first = XN.cell_at(blk, Q[0])[0]; last = XN.cell_at(blk, Q[1])[1]; h = float(re.match(r'<div style="height:([\d.]+)', blk)[1])
    C = [re.sub(r'class="((?:hasgrid |chbot |sidel )?)cell\b', r'class="\1cell full', c, count=1) for c in C]; n = max(map(int, re.findall(r'data-bi="(\d+)"', x))) + 1
    one = lambda t: re.sub(r'^<div style="height:[\d.]+px', f'<div style="height:{h / 2:.3f}px', t)
    return x[:b] + one(blk[:first] + C[0] + blk[last:]) + f'<div style="height:{h / 2:.3f}px" data-bi="{n}" class="blk  grow"><div class="row ">{C[1]}</div></div>' + x[end:]


def swap_cell(x, q, p, grade, EM, XN, R2, W, wide=False):
    if wide: x = own_row(x, q, EM, XN)
    a, z = XN.cell_at(x, q); c = x[a:z]; num = int(re.search(r'<span class="num">(\d+)', c)[1])
    return x[:a] + EM.pictures(printed(q, p, num, EM.full(c), grade, EM, R2, W), x) + x[z:]


def add_cell(x, q, p, grade, EM, XN, R2, W):
    """one more problem on a printed page: a row under the last You Do problem. fit.py gives it its room, or a page of its own"""
    qs = re.findall(r'data-q="(youdo-\d+)"', x); at = XN.cell_at(x, qs[-1])
    num = max(int(n) for n in re.findall(r'<span class="num">(\d+)', ''.join(x[a:b] for a, b in (XN.cell_at(x, y) for y in qs)))) + 1
    c = printed(q, p, num, True, grade, EM, R2, W); b = x.rindex('<div style="height:', 0, at[0]); d = 0
    for m in re.finditer(r'<div\b|</div>', x[b:]):
        d += 1 if m[0] != '</div>' else -1
        if d == 0: end = b + m.end(); break
    bi = max(map(int, re.findall(r'data-bi="(\d+)"', x))) + 1
    return x[:end] + f'<div style="height:200.000px" data-bi="{bi}" data-new="1" class="blk  grow"><div class="row ">{EM.pictures(c, x)}</div></div>' + x[end:]


def slug(L):
    """the folder name of a lesson, as render_site.slug gives it (render_site itself reads lessons.py, which reads this file)"""
    if L.get('slug'): return L['slug']
    g = {'PK4': 'pk', 'Kindergarten': 'k'}.get(L['grade'], L['grade'].replace('Grade ', 'g'))
    return g + '-' + re.sub(r'[^a-z0-9]+', '-', re.sub(r'(\d),(\d)', r'\1\2', L['title'].lower())).strip('-')


def by_folder(lessons, folders):
    """{folder: lesson}. A lesson that got a new title keeps the folder of its old one: found by the title on its page"""
    A = {slug(L): L for L in lessons}; out = {}
    for s in folders:
        if s not in A:
            f = os.path.join(LES, s, 'index.html')
            m = re.search(r'window\.LESSON = .*?"gradeName": "([^"]*)", "title": "([^"]*)"', open(f, encoding='utf-8').read(400000)) if os.path.exists(f) else None
            if m: out[s] = A.get(slug({'grade': m[1], 'title': m[2]}))
        else: out[s] = A[s]
    return {s: L for s, L in out.items() if L}


def change(lessons):
    """the def lists with the problems that are in the pages (once). They are read ready-made (READY), so that no renderer is needed here"""
    if not os.path.exists(READY): return
    A = json.loads(gzip.decompress(open(READY, 'rb').read())); by = by_folder(lessons, A)
    for s, ids in A.items():
        L = by.get(s)
        if L is None or L.get('_challenge'): continue
        L['_challenge'] = True; L['youdo'] = list(L['youdo'])
        for q, mode, p in ids:
            i = int(q[6:]); p = dict(p)
            if mode == 'swap' and i >= len(L['youdo']): continue                   # only some def files are loaded (mixed_review_build.py)
            if mode == 'swap':
                p.update({x: y for x, y in L['youdo'][i].items() if x in ('extra', 'xp_for')}); L['youdo'][i] = p
            elif len(L['youdo']) == i: L['youdo'].append(p)
            else: print(f'challenge {s}: {len(L["youdo"])} You Do problems, the page has {i}')
    stars = json.load(open(os.path.join(HERE, 'stars.json'), encoding='utf-8'))
    for s, L in by_folder(lessons, stars).items():                     # fewer stars for a problem that is too easy (restar.py)
        if L.get('_stars'): continue
        L['_stars'] = True; L['youdo'] = list(L['youdo'])
        for q, n in stars[s].items():
            i = int(q[6:])
            if i < len(L['youdo']): L['youdo'][i] = lower(L['youdo'][i], n)
            else: print(f'stars {s}: no {q}')


def lower(p, n):
    """the problem with n stars, in its Guide too"""
    fix = lambda v: re.sub(r'^★+ |(?<=<h4>Teaching point</h4><p>)★+ ', '★' * n + ' ', v) if isinstance(v, str) else {k: fix(x) for k, x in v.items()} if isinstance(v, dict) else v
    return dict({k: fix(v) if k in ('guide', 'point') else v for k, v in p.items()}, stars=n)

