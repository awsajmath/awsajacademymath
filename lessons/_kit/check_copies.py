#!/usr/bin/env python3
"""Does every copy of a problem still match its slide? (Tim, 26 Dec: "Yes, build the check first"; audit #40.)

One lesson problem has these copies, and each is held against the slide the class sees:
  sheet, extra   the student sheet and the Extra Practice page ask the slide's problem
  key            the printed answer key has the slide's answer
  steps          Steps (lessons/steps-write) end on the slide's answer, and the player opens them for this problem
  guide          the Guide note (what it asks, how to do it, Class echo) is about the slide's problem
  tools          the Best tools end on the answer (played by tool_check.js), and were changed or played again with the problem
  help           a test question's Show me shows that question, and its steps end on that question's answer
  boxes          the answers that fill the slide's own boxes are the ones on its answer line

Two things are looked for: a copy that says something else than the slide (copy_rules.py), and a slide whose problem changed
since the last run while a copy stayed the same (or a copy that now is the one another problem had). copies.json keeps every problem as it was at the last run, for the second.

  python3 lessons/_kit/check_copies.py                 after you change a problem: lists what differs and keeps the problems that
                                                       match in copies.json. Commit it with your change
  python3 lessons/_kit/check_copies.py --check         the same without writing; ends with 1 when a copy differs
  python3 lessons/_kit/check_copies.py <lesson> ...    only these lessons (and the test questions that use them)
  python3 lessons/_kit/check_copies.py --pdf           also: does each printed sheet.pdf and extra.pdf say what its page says (needs pdftotext)
  python3 lessons/_kit/check_copies.py --csv FILE      also writes the list as a table
  python3 lessons/_kit/check_copies.py --read LESSON PROBLEM COPY     a person read the two and they do match, for example
                                                       --read g3-tenths youdo-4 steps. Counts until one of the two changes.
                                                       Several at once: LESSON PROBLEM COPY LESSON PROBLEM COPY ...
"""
import collections, csv, hashlib, html as H, json, os, re, subprocess, sys
from multiprocessing import Pool

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import copy_rules as CR
import key_slides as KS
import true_sums as TS
import homework_answers as HA

SITE = os.path.dirname(B)
FILE = os.path.join(B, 'copies.json')
STANDARD = re.compile(r'\b(?:PK|K|\d)\.[A-Z]+\.[A-Z](?:\.\d+)?(?:\.[A-Z])?(?: ·)?(?=\s|$)')
ANSWER = re.compile(r'<div class="answer\b[^"]*"[^>]*>(.*?)</div>', re.S)


def read(*p):
    with open(os.path.join(SITE, *p), encoding='utf-8') as f: return f.read()


def mark(x):
    return hashlib.sha1((x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, sort_keys=True)).encode()).hexdigest()[:8]


def clean(h):
    """a problem's words: no title bar, standard, stars, Talk first or answer."""
    h = re.sub(r'<div class="bar\b.*?</div>|<div class="talkf\b.*|<div class="answer\b.*|<div class="tick\b.*?</div>|<span class="(?:ccss qc|qc ccss|num|rn)">.*?</span>', ' ', h, flags=re.S)
    return re.sub(r'\s+', ' ', re.sub(r'☐.*', '', STANDARD.sub('', KS.text(h))).replace('★', '')).strip()


def drawn(h):
    """the words and numbers in a problem's pictures."""
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', ' '.join(re.findall(r'<svg.*?</svg>', h, re.S))))).strip()


def boxes(h):
    return [H.unescape(x) for x in re.findall(r'class="jbox\b[^"]*"[^>]*data-an="([^"]*)"', h)]


def answer_of(h):
    m = ANSWER.findall(h)
    return re.sub(r'^Answers?: ?', '', KS.text(m[-1])) if m else ''


def lesson_data(t):
    L, D = {}, json.JSONDecoder()
    for m in re.finditer(r'(?:window\.LESSON = |Object\.assign\(window\.LESSON, )', t): L.update(D.raw_decode(t[m.end():])[0])
    return L


def slides(t, GP):
    """({problem key: {w words, a answer, d drawn, b boxes}}, [what is wrong]) as places() in player/probsteps.js finds each problem's
    slide: Check, I Do and We Do by their order, the rest by the number in their name ("Extra Practice 5"). Two problems with one
    number, or another count of slides than of problems, and the player opens the wrong Steps or none."""
    S = [(sec, KS.text((re.search(r'<div class="bar\b.*?</div>', b, re.S) or [''])[0]), b)
         for sec, b in re.findall(r'<section\b[^>]*data-sec="([^"]+)"[^>]*>(.*?)</section>', t, re.S)]
    at, bad, twice = {}, [], {}
    order = lambda p: sorted((k for k in GP if re.match(p + r'-\d+$', k)), key=lambda k: int(k.split('-')[1]))
    def put(k, h, a): at[k] = {'w': clean(h), 'a': a, 'd': drawn(h), 'b': boxes(h), 'g': dict(CR.shapes(h))}
    def pair(ks, cards, name):
        if len(ks) != len(cards): bad.append((ks[0] if ks else name, f'{len(cards)} problems on the {name} slides, {len(ks)} in the Guide')); return
        for k, c in zip(ks, cards): put(k, *c)
    for p, sec, cell in (('warm', 'Warm-up', '[wa]cell'), ('pre', 'Check', '[ac]cell')):
        ask = [b for s, _, b in S if s == sec and 'aval' not in b][:1]
        key = [b for s, _, b in S if s == sec and 'aval' in b][:1]
        A = [KS.text((re.search(r'<div class="?aval"?[^>]*>(.*?)</div>', c, re.S) or ['', ''])[1]) for b in key for c in KS.parts(b, rf'<div class="{cell}\b')]
        Q = [c for b in ask for c in KS.parts(b, rf'<div class="{cell}\b')]
        pair(order(p), [(c, re.sub(r'^=\s*(?=[^\s])', '', A[i]) if len(A) == len(Q) else '') for i, c in enumerate(Q)], sec)
    for p, sec in (('ido', 'I Do'), ('wedo', 'We Do')):
        pair(order(p), [(b, answer_of(b)) for s, _, b in S if s == sec and 'badge pb' in b], sec)
    you = [(b, answer_of(b), bar.startswith('Extra Practice')) for s, bar, b in S if s == 'You Do' and 'badge pb' in b]
    ex = [b for s, _, b in S if s == 'Exit'][:1]
    cells = (KS.parts(ex[0], r'<div class="ecell') or [ex[0]]) if ex else []
    one = answer_of(ex[0]) if ex else ''
    each = one.split(' | ') if len(one.split(' | ')) == len(cells) else [''] * len(cells)
    for name, part, cards in (('You Do', 'youdo', [c[:2] for c in you if not c[2]]), ('Exit', 'exit', list(zip(cells, each))), ('Extra Practice', '', [c[:2] for c in you if c[2]])):
        N = {k: int(m[1]) - 1 for k, v in GP.items() for m in [re.match(name + r' (\d+)', v.get('label') or '')] if m and k.startswith(part)}
        if name == 'You Do' and '"review": true' in t:            # a mixed review day: its You Do goes on from the We Do (5 to 8)
            N = {k: n - len(order('wedo')) for k, n in N.items()}
        for n, c in sorted(collections.Counter(N.values()).items()):
            if c > 1:
                same = sorted((k for k in N if N[k] == n), key=lambda k: k.startswith('exit'))
                twice.update((k, same[0]) for k in same[1:])
                bad.append(([k for k in N if N[k] == n][-1], f'{c} problems are both "{name} {n + 1}" ({", ".join(k for k in N if N[k] == n)}): the player opens the same Steps for both'))
            if n >= len(cards) == len(N): bad.append(([k for k in N if N[k] == n][0], f'"{name} {n + 1}" has no slide'))
        # a number used twice: the harder problem's slide comes first (youdo, then exit)
        pair(sorted(N, key=lambda k: (N[k], k.startswith('exit'))), cards, name)
    for k, first in twice.items():
        if k in at: at[k]['opens'] = first                       # a test's help shows this slide instead
    return at, bad


def said(e):
    return ' '.join(str(x) for x in [e.get('goal'), *(e.get('steps') or []), e.get('why'), e.get('answer')] if x)


def paper(h):
    """{problem key: (its words, the words in its pictures)} of a sheet or Extra Practice page."""
    out = {}
    for c in KS.parts(re.sub(r'<!--aw-key-->.*?<!--/aw-key-->', '', h, flags=re.S), r'<div data-q="'):
        out[re.search(r'data-q="([^"]+)"', c)[1]] = (re.split(r'Talk first\b', KS.text(c).replace('★', ''))[0].strip(), drawn(c))
    return out


def lesson(slug):
    try: return whole(slug)
    except (ValueError, KeyError, IndexError, AttributeError) as e: return slug, {}, [('page', 'slide', f'the page can not be read ({type(e).__name__}: {str(e)[:80]})', '', '')]


def whole(slug):
    """(slug, {key: the problem and the marks of its copies}, [(key, copy, what is wrong, the slide, the copy)])"""
    t = read(slug, 'index.html'); L = lesson_data(t); GP = L.get('guideProblems') or {}
    at, bad = slides(t, GP); W = {}
    if os.path.exists(os.path.join(SITE, 'steps-write', slug + '.json')):
        try: W = json.loads(read('steps-write', slug + '.json'))
        except ValueError as e: return slug, at, [('page', 'steps', f'the file can not be read ({str(e)[:80]})', '', '')]
    out = [(k, 'steps', why, '', '') for k, why in bad]
    P = {}
    for f, name in (('sheet.html', 'sheet'), ('extra.html', 'extra')):
        if os.path.exists(os.path.join(SITE, slug, f)):
            h = read(slug, f); m = re.search(r'id="aw-key">(.*?)</script>', h, re.S)
            K = json.loads(m[1].replace('<\\/', '</'))['q'] if m else {}
            for q, p in paper(h).items(): P[name, q] = (*p, K.get(q, ''))
    known = {}
    for k, v in at.items():
        known[k] = strict(k, v, W.get(k) or {}, GP[k].get('html') or '', P, out)
        v['paper'] = mark([P.get((name, k)) for name in ('sheet', 'extra')]) if ('sheet', k) in P or ('extra', k) in P else ''
        show = v['w'] + (' → ' + v['a'] if v['a'] else '')
        e, note = W.get(k), GP[k].get('html') or ''
        words = KS.text(re.sub(r'<div class="(?:gtools|gstool)[^>]*>', '', note))
        v['steps'], v['guide'] = mark(e) if e else '', mark(words)
        v['tools'] = mark(re.findall(r'data-(?:best|tools)="([^"]*)"', note))
        if e:                                                     # no entry: the player makes the Steps from the slide itself
            why = CR.reaches(v['a'], v['w'], said(e), str(e.get('answer') or ''))
            if why: out.append((k, 'steps', why, show, str(e.get('answer') or said(e)[-120:])))
        why = CR.reaches(v['a'], v['w'], words, '')
        if why and not CR.about(' '.join((v['w'], v['d'], v['a'])), words): out.append((k, 'guide', 'the note is about another problem', show, words[:160]))
        if v['b'] and v['a'] and not CR.OPEN.search(v['a']) and not re.search(r'(?i)\balso\b|ways|\bFind \d\b', v['a'] + v['w']):
            n = CR.numbers(v['a'])
            if n and len(v['a']) < 20 and not n & CR.numbers(' '.join(v['b'])) and ''.join(v['b']).isdigit() and ''.join(v['b']) not in ''.join(n): out.append((k, 'boxes', 'the boxes fill with ' + ', '.join(v['b']), show, ' · '.join(v['b'])))
        for name in ('sheet', 'extra'):
            if (name, k) not in P: continue
            w, d, key = P[name, k]
            if out[-1:] and out[-1][:2] == (k, name): pass
            elif not CR.same_problem(w, d, v['w'], v['d'] + ' ' + v['a']): out.append((k, name, 'the paper asks something else', show, w))
            elif v['a'] and KS.value(key) != KS.value(v['a']):
                why = CR.reaches(v['a'], v['w'], key + ' ' + v['w'], key) if key else 'no answer on the key'
                if why: out.append((k, 'key', why, show, key))
    return slug, at, out + mastery(slug) + reteach(slug, at, t)


def strict(k, v, e, note, P, out):
    """one wrong number, word or sum in a copy that is right for the rest (audit 3, D33). Adds to out."""
    w, a, d = v['w'], v['a'], v['d']; num = CR.numbers; show = w + (' → ' + a if a else '')
    papers = [(n, *P[n, k]) for n in ('sheet', 'extra') if (n, k) in P]
    many = CR.OPEN.search(a) or re.search(r'(?i)\balso\b|ways|\bFind \d\b', a + w); doubt = TS.doubt(w)
    words = KS.text(re.sub(r'<div class="(?:gtools|gstool)[^>]*>', '', note)); say = said(e)
    slide = num(' '.join((w, a, d, ' , '.join(v['b'])))); keys = num(' '.join(' '.join(p[1:]) for p in papers))
    add = lambda copy, why, text: any(o[:2] == (k, copy) for o in out) or out.append((k, copy, why, show, text))
    def sums(copy, text):
        if not doubt:
            for bad, right in TS.false_sums(text): add(copy, f'"{bad}" is not true: {right}', text)
    r = HA.work_out({'prompt': w, 'answer': a}) if a else None
    if r and not isinstance(r[0], tuple):
        for f in HA.look({'prompt': w, 'answer': a}): add('slide', f[0], a)
    sums('slide', a)
    if v['b'] and a and not many:
        x = num(' , '.join(v['b'])) - num(' '.join((w, a, d, say, words))) - keys
        if x and not all(n in ''.join(re.findall(r'\d', a)) for n in x): add('boxes', 'a box fills with ' + ', '.join(sorted(x)), ' · '.join(v['b']))
    if e and a:
        last = str(e.get('answer') or ''); x = [] if many else CR.stray(last, a, slide | keys | num(words))
        if x: add('steps', 'the answer line says ' + ', '.join(x), last)
        for t in [e.get('goal'), *(e.get('steps') or []), e.get('why'), last]: sums('steps', str(t or ''))
    if a and not many:
        m = re.search(r'(?s)<h4>How to do it</h4>(.*?)</[ou]l>', note); li = re.sub(r'^\d\. ', '', KS.text(re.split('<li>', m[1])[-1])) if m else ''
        x = CR.stray(li, a, slide | keys | num(say + ' ' + words.replace(li, ' ', 1))) if li else []
        if x and not num(li) & num(a): add('guide', 'the last step of How to do it says ' + ', '.join(x), li)
        m = re.search(r'Students say: (.*?)”', words); ends = (re.findall(r'\[([^\]]*)\]', m[1]) or [''])[-1] if m else ''
        x = CR.stray(ends, a, slide | keys | num(say + ' ' + words.replace(m[1], ' ', 1))) if ends else []
        if x and not num(ends) & num(a): add('guide', 'the class says ' + ', '.join(x), m[1])
    for t in TS.guide_parts(note): sums('guide', TS.plain(t))
    for name, pw, pd, key in papers:
        x = CR.other_numbers(pw, pd, w, d, a); y = CR.other_picture(pd, d); z = CR.swapped_word(pw, w)
        if x: add(name, f'the paper says {", ".join(x[0])}, the slide says {", ".join(x[1])}', pw)
        elif y: add(name, f'the picture says {", ".join(y[0])}, on the slide it says {", ".join(y[1])}', pd)
        elif z: add(name, f'the paper says "{z[0]}", the slide says "{z[1]}"', pw)
        if key and a and not many:
            x = num(key) - slide - num(pw + ' ' + pd) - num(say) - num(words)
            if x: add('key', 'the key says ' + ', '.join(sorted(x)), key)
        sums('key', key)


def problems(x):
    """every question of a mastery.js."""
    if isinstance(x, dict):
        if 'atext' in x and 'text' in x: yield x
        for y in x.values(): yield from problems(y)
    elif isinstance(x, list):
        for y in x: yield from problems(y)


def mastery(slug):
    """Mastery Practice: the answers that can be worked out, and every number sentence of the steps."""
    if not os.path.exists(os.path.join(SITE, slug, 'mastery.js')): return []
    t = read(slug, 'mastery.js'); D = json.JSONDecoder().raw_decode(t[t.index('{'):])[0]; out = []
    for n, q in enumerate(problems(D)):
        a, text = str(q['atext']), H.unescape(re.sub(r'<[^>]+>', ' ', str(q['text']))); why = [f[0] for f in HA.look({'prompt': text, 'answer': a}) if f[1] == 'worked out']
        x = CR.numbers(a) - CR.numbers(' '.join(map(str, [text, *(y for w in ('how', 'say', 'see', 'make', 'sum', 'finish') for y in (q.get(w) or []))])))
        if not why and x and len(a) < 12: why = [f'the answer {a} is not in its steps']
        if not why and not TS.doubt(text): why = [f'"{b}" is not true: {r}' for h in [*q.get('how', []), a] for b, r in TS.false_sums(H.unescape(str(h)))]
        if why: out.append((f'mastery-{n + 1}', 'mastery', why[0], text, a))
    return out


EXITS = {}


def reteach(slug, at, page):
    """the Exit ticket corrections page: its right answers are on the lesson's Exit slide, and its sums are true."""
    f = 'g' + slug[1] if slug[0] == 'g' else slug.split('-')[0]
    if f not in EXITS: EXITS[f] = json.loads(read('exit-corrections', f + '.json')) if os.path.exists(os.path.join(SITE, 'exit-corrections', f + '.json')) else {}
    out = []; has = CR.numbers(' '.join(KS.text(x) + ' ' + drawn(x) + ' ' + ' '.join(boxes(x)) for x in re.findall(r'(?s)<section\b[^>]*data-sec="Exit"[^>]*>(.*?)</section>', page)) + ' ' + ' '.join(v['w'] + ' ' + v['a'] for k, v in at.items() if k.startswith('exit')))
    for n, z in enumerate(EXITS[f].get(slug) or []):
        a = str(z.get('a') or ''); x = CR.numbers(a) - has
        if x and not CR.OPEN.search(a): out.append((f'exit-{n}', 'reteach', 'the right answer says ' + ', '.join(sorted(x)) + ', which is not on the Exit slide', z.get('q') or '', a))
        else:
            for t in [z.get('q') or ''] + [s.get('say', '') for g in z.get('wrong', []) for s in g.get('steps', [])]:
                bad = [] if TS.doubt(str(z.get('q') or '')) else TS.false_sums(t.replace('**', ''))
                if bad: out.append((f'exit-{n}', 'reteach', f'"{bad[0][0]}" is not true: {bad[0][1]}', z.get('q') or '', t)); break
    return out


def order_free(a):
    """an answer that only says which picture is right ("right", "first", true): its words can't be compared."""
    return re.fullmatch(r'(?:the )?(?:left|right|middle|top|bottom|first|second|third|fourth|last|[a-h])(?: one| and .*)?', a.strip(), re.I) is not None


def tests(R, only):
    """the test questions: [(folder, question id, copy, what is wrong, the question, the copy)]"""
    import build_assess_help as BA
    out, n, helps, write = [], 0, {}, {}
    for folder, form, o, card, _, _ in BA.questions():
        if folder not in helps:
            p = os.path.join(SITE, 'tests', 'help', folder + '.json')
            helps[folder] = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        h = helps[folder].get(o['id'])
        if only and not (h and h.get('l') in only) and folder not in only: continue
        n += 1; ask, a = clean(card), BA.plain(o['answer'])
        if a == '1': a = ' '.join(boxes(card)) or KS.text(' '.join(re.findall(r'data-an="([^"]+)"', card)))      # 1 also stands for "drawn", "circled"
        if not h: out.append((folder, o['id'], 'help', 'this question has no Show me', ask, '')); continue
        slug, q = h.get('l'), h.get('q')
        if h.get('ask'): asks, pics, draws = clean(h['ask']), drawn(h['ask']), CR.shapes(h['ask'])
        else:
            at = R[slug][0].get(q) if slug in R else None
            if at and at.get('opens'): at = R[slug][0].get(at['opens'])
            if not at: out.append((folder, o['id'], 'help', f'its Show me is {slug} {q}, which is not on a slide', ask, '')); continue
            asks, pics, draws = at['w'], at['d'], at['g']
        if not CR.same_problem(ask, drawn(card), asks, pics): out.append((folder, o['id'], 'help', f'Show me shows another question ({slug} {q})', ask, asks)); continue
        if not h.get('ask') and not CR.same_picture(CR.shapes(card), drawn(card), draws, pics, asks): out.append((folder, o['id'], 'help', f'Show me has another picture ({slug} {q})', ask + ' [' + drawn(card)[:60] + ']', asks + ' [' + pics[:60] + ']'))
        w = h.get('write')
        if not w and not h.get('ask') and slug:
            if slug not in write: write[slug] = json.loads(read('steps-write', slug + '.json'))
            w = write[slug].get(q)
        if w and a and not order_free(a):
            last = str(w.get('answer') or ''); why = CR.reaches(a, ask, said(w), last)
            if not why and not CR.OPEN.search(a) and CR.numbers(a) - CR.numbers(last):
                x = CR.stray(last, a, CR.numbers(' '.join((ask, drawn(card), ' '.join(map(str, w.get('steps') or [])), ' '.join(boxes(card))))))
                if x: why = 'the answer line says ' + ', '.join(x)
            if not why and not TS.doubt(ask): why = next((f'"{b}" is not true: {g}' for t in [*(w.get('steps') or []), w.get('why'), last] for b, g in TS.false_sums(str(t or ''))), '')
            if why: out.append((folder, o['id'], 'help', 'its steps: ' + why, ask + ' → ' + a, last))
    return n, out


def load():
    if not os.path.exists(FILE): return {'seen': {}, 'read': {}}
    with open(FILE, encoding='utf-8') as f: return json.load(f)


def save(S):
    line = lambda o: '{\n' + ',\n'.join(json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(o[k], ensure_ascii=False, separators=(',', ':'), sort_keys=True) for k in sorted(o)) + '\n}'
    with open(FILE, 'w', encoding='utf-8') as f: f.write('{"seen": ' + line(S['seen']) + ',\n"read": ' + line(S['read']) + '}\n')      # one line for each lesson: two people's runs merge


HOW = """
HOW TO FIX IT. The site is not published until this is 0. Each row above says: lesson or test | problem | copy | what is wrong | the slide | the copy.
  1. Mend each copy so that it matches its slide:
       steps         lessons/steps-write/<lesson>.json
       guide, tools  the problem's note in lessons/<lesson>/index.html (guideProblems)
       sheet, extra  lessons/<lesson>/sheet.html or extra.html, and print its PDF again
       key           python3 lessons/_kit/add_keys.py
       help          lessons/tests/help/<test>.json (build_assess_help.py)
     A tools row also goes away when the tools are right and are played again:  node lessons/_kit/tool_check.js <lesson>
  2. If the two are the same problem and only the words differ, say that you read them:
       python3 lessons/_kit/check_copies.py --read LESSON PROBLEM COPY
  3. Run it again. The last line must say "0 differ":
       python3 lessons/_kit/check_copies.py
  4. Commit your fix together with lessons/_kit/copies.json (and lessons/_kit/tool_check.json if you played tools), and push."""

# what a slide's problem was at the last run: [words, answer, steps, guide, tools, tool check, paper and key]
STEPS, GUIDE, TOOLS, PLAYED, PAPER = 2, 3, 4, 5, 6


def changed(old, v):
    """the slide now asks another problem than at the last run (not only other wording for the same one)."""
    if KS.words(old[0]) == KS.words(v['w']): return KS.value(old[1]) != KS.value(v['a']) and CR.numbers(old[1]) != CR.numbers(v['a']) or \
        not CR.numbers(v['a']) and not (CR.stems(old[1]) & CR.stems(v['a'])) and KS.value(old[1]) != KS.value(v['a'])
    return CR.alike(old[0], v['w']) < .8


def sure(v, copy):
    """the copy names every number of the slide's problem and of its answer: it was already right, the slide was the one that was mended."""
    n, a = CR.numbers(v['w']), CR.numbers(v['a'])
    return bool(n and a) and n | a <= CR.numbers(copy)


def stale(slug, at, seen, played):
    """slides changed since the last run whose copies did not: [(key, copy, what is wrong, the slide, the copy)]"""
    out = []; W = None
    for k, v in at.items():
        old = seen.get(k)
        if not old or not changed(old, v): continue
        if W is None:
            W = json.loads(read('steps-write', slug + '.json')); G = lesson_data(read(slug, 'index.html')).get('guideProblems') or {}
        now, was = v['w'] + ' → ' + v['a'], 'made for: ' + old[0] + ' → ' + old[1]
        if v['steps'] and v['steps'] == old[STEPS] and not sure(v, said(W.get(k) or {})): out.append((k, 'steps', 'the slide changed, Steps did not', now, was))
        if v['guide'] == old[GUIDE] and not sure(v, KS.text(G[k].get('html'))): out.append((k, 'guide', 'the slide changed, the Guide note did not', now, was))
        if v['paper'] and v['paper'] == old[PAPER]: out.append((k, 'sheet', 'the slide changed, the paper and its key did not', now, was))
        if v['tools'] == old[TOOLS] and v['tools'] != mark([]) and played.get(k, '') == old[PLAYED]: out.append((k, 'tools', 'the slide changed, the Best tools did not and were not played again', now, was))
    return out


def moved(at, seen):
    """copies that now sit on the wrong problem: k's slide stayed, and its copy is the one another problem had at the last run."""
    out = []
    for name, i, now in (('steps', STEPS, 'steps'), ('guide', GUIDE, 'guide'), ('sheet', PAPER, 'paper')):
        had = collections.defaultdict(list)
        for o, old in seen.items():
            if old[i]: had[old[i]].append(o)
        for k, v in at.items():
            old = seen.get(k)
            if not old or not v[now] or v[now] == old[i] or changed(old, v): continue
            for o in had.get(v[now], []):
                if o != k and changed(seen[o], v):
                    out.append((k, name, f'this is the copy of {o}', v['w'] + ' → ' + v['a'], 'made for: ' + seen[o][0] + ' → ' + seen[o][1])); break
    return out


def printed(a):
    """[(lesson, page, 'pdf', what is wrong, words only on the page, words only in the PDF)]: a page changed and not printed again."""
    slug, name = a
    h = re.sub(r'<!--aw-key-->.*?<!--/aw-key-->', '', read(slug, name + '.html'), flags=re.S)
    h = re.sub(r'(?s)<(script|style|title|head)\b.*?</\1>', ' ', h)
    pdf = os.path.join(SITE, slug, name + '.pdf')
    if not os.path.exists(pdf): return [(slug, name, 'pdf', 'this page has no PDF', '', '')]
    tidy = lambda x: re.sub('[\u00ad\u200b\u2009\u202f]', '', x).lower()
    words = lambda x: tidy(H.unescape(re.sub(r'</?[a-zA-Z!][^>]*>', '\n', x)))
    page = words(re.sub(r'(?s)<defs\b.*?</defs>|<text\b[^>]*rotate\([^>]*>.*?</text>', ' ', h))      # hidden answer marks; and turned numbers (protractors), which come out of a PDF in pieces
    paper = tidy(subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True, check=True).stdout)
    joined, whole = re.sub(r'\s+', '', paper), re.sub(r'\s+', '', words(h))
    gone = [w for w in sorted(set(re.findall(r'[a-z]{3,}|\d+', page))) if w not in joined]
    old = [w for w in sorted(set(re.findall(r'[a-z]{4,}', paper)) - {'cultivating', 'digital'}) if w not in whole]            # the copyright line is only on paper
    return [(slug, name, 'pdf', 'the PDF is not this page: print it again', ' '.join(gone), ' '.join(old))] if gone or old else []


def tool_check():
    p = os.path.join(B, 'tool_check.json')
    with open(p, encoding='utf-8') as f: d = json.load(f)
    return d.get('probs', {}), d.get('faults', {})


def main(argv):
    if '--csv' in argv: i = argv.index('--csv'); table = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
    else: table = ''
    check, reading = '--check' in argv, '--read' in argv
    names = [a for a in argv if not a.startswith('--')]
    S = load(); probs, faults = tool_check()
    if reading: want = [tuple(names[i:i + 3]) for i in range(0, len(names), 3)]; names = []
    slugs = sorted(d for d in os.listdir(SITE) if re.match(r'(?:pk|k|g[1-5])-', d) and os.path.exists(os.path.join(SITE, d, 'index.html')))
    unknown = [n for n in names if n not in slugs and not os.path.isdir(os.path.join(SITE, 'tests', n))]
    if unknown: sys.exit('no such lesson: ' + ', '.join(unknown))
    with Pool() as pool: R = {s: (at, out) for s, at, out in pool.imap_unordered(lesson, slugs, 8)}      # all of them: a test's help reads its lesson
    todo = [s for s in slugs if not names or s in names]
    F, new = [], 0
    for s in todo:
        at, out = R[s]; seen, played = S['seen'].get(s, {}), probs.get(s, {})
        out = out + [f for f in stale(s, at, seen, played) + moved(at, seen) if not any(o[:2] == f[:2] for o in out)]
        for f in faults.get(s, []):
            if f.get('is') == 'off' and not f.get('off') and f['q'] in at: out.append((f['q'], 'tools', f"{f['name']}: {f['why']}", f.get('words', '') + ' → ' + f.get('key', ''), f.get('end', '')))
        F += [(s, *o) for o in out]
    n, T = tests(R, set(names)); F += T
    if '--pdf' in argv:
        with Pool() as pool: F += [f for r in pool.imap(printed, [(s, p) for s in todo for p in ('sheet', 'extra') if os.path.exists(os.path.join(SITE, s, p + '.html'))], 8) for f in r]
    seal = lambda f: mark([f[4], f[5], f[3]])                                                     # what was read: the slide's words, the copy's, and why it was listed
    if reading:
        for f in F:
            if f[:3] in want: S['read'].setdefault(f[0], {})[f[1] + ' ' + f[2]] = seal(f)
        save(S)
        missing = [w for w in want if w not in {f[:3] for f in F}]
        for w in missing: print('not on the list:', *w)
        print(f'read, and taken off the list: {len(want) - len(missing)}'); return 1 if missing else 0
    F = [f for f in F if S['read'].get(f[0], {}).get(f[1] + ' ' + f[2]) != seal(f)]
    wrong = collections.defaultdict(set)
    for f in F: wrong[f[0]].add(f[1])
    for s in todo:
        now = {}
        for k, v in R[s][0].items():
            old = S['seen'].get(s, {}).get(k)
            row = [v['w'], v['a'], v['steps'], v['guide'], v['tools'], probs.get(s, {}).get(k, ''), v['paper']]
            if old != row: new += 1
            if k in wrong[s] and old: now[k] = old                                                # keep how it was, so the fault stays on the list
            elif k not in wrong[s]: now[k] = row
        S['seen'][s] = now
    if not check:
        for s in [s for s in S['seen'] if s not in R]: del S['seen'][s]
        save(S)
    if table:
        with open(table, 'w', encoding='utf-8-sig', newline='') as f: csv.writer(f).writerows([('lesson or test', 'problem', 'copy', 'what is wrong', 'the slide or question', 'the copy')] + F)
    for f in F: print('  ' + ' | '.join(' '.join(x.split())[:110] for x in f))
    c = collections.Counter(f[2] for f in F)
    print(f"copies: {len(F)} differ" + (' (' + ', '.join(f'{k} {c[k]}' for k in sorted(c)) + ')' if F else '') +
          f"; {sum(len(R[s][0]) for s in todo)} problems in {len(todo)} lessons and {n} test questions compared" +
          (f"; {new} problems are new or changed since the last run: run lessons/_kit/check_copies.py and commit copies.json" if check and new else ''))
    if F and check: print(HOW)
    return 1 if F and check else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
