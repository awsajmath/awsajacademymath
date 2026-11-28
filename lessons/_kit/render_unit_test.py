"""Lesson tests (Phase 4, Tim 28 Nov): one test per unit and pacing, Standard, Priority and Essential, each a PRE and a
POST (parallel forms: same skills, different items), about 8 minutes. Handoff: streams/HANDOFF_STREAMS.md sections
5.3-5.6 and Phase 4; recipe: handoff/team/tests/UNIT3_SCALE.md.

    python3 render_unit_test.py                    # every unit with a bank in tests/banks/ (rewrites the report + index)
    python3 render_unit_test.py G2.NBT.1 K.NBT.1   # some units
    python3 render_unit_test.py --check-only [unit]  # gate only (no PDFs)
    python3 render_unit_test.py --plan G3.OA.1     # each pacing's lessons of a unit and which go to pre / post
    python3 render_unit_test.py --stub G3.OA.1     # write tests/banks/G3_OA_1.py with one empty entry per lesson
    python3 render_unit_test.py --list G3-G5       # units of a band, lessons per pacing, bank or not

A version covers exactly the lessons that pacing taught in the unit by its test week (tests/tracks.py reads the pacing
calendar in index.html; the calendar's old key `intervention` is Essential pacing). Bank: tests/banks/<unit>.py,
BANK = {lesson title: [pre item, post item, (pre item 2, post item 2, ...)]}: the items of a lesson alternate pre /
post and each pair is the same skill with new numbers. Optional CORE = [lesson titles], most central first.

Item choice (the 8-minute cap: K-G1 6 items, G2 8, G3-G5 10 per form):
  n lessons <= cap   every lesson in both forms, k pairs per lesson (k = cap // n, at most 3, as many as the bank has)
  n lessons  > cap   the m = 2 x cap - n most central lessons in both forms, the rest alternate pre / post, so every
                     taught lesson is assessed in the pre or the post (n > 2 x cap: the cap rises to n / 2, WARN)
Centrality: CORE first, then lessons with an on-grade code before review lessons, then the unit's most used code.

Every item gets kind / accept / normalize (tests/normalize.py derives them from the answer boxes; a bank item may add
accept=[...] or set kind=) and a read-aloud script (from the prompt and the answer line; say="..." overrides).

Output: lessons/tests/<slug>/{standard,priority,essential}-{pre,post}.pdf + .html and -key.pdf + -key.html (answers in
red on the same page plan, then a table: answer and accepted forms, CCSS, teaching lesson = reteach, read-aloud script,
common wrong answers, then a class record), and items.json (blank items + keys, for the Google Forms generator).

Gate (FAIL = that form is not printed): item rules (render_test.check_content), alignment (each item under a lesson the
pacing taught in the unit by its test week; published, on-grade, not enrichment; code one of the lesson's codes, not
above the grade, in the school list), forms (pre and post share no item, every taught lesson in pre or post, cap),
keys (kind, accept, read-aloud), layout (check_test_layout.py).
"""
import os, re, sys, json, glob, math, time, importlib.util, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_test as RT
import render_sheet2 as R2
import render_html as RH
from tests import items as IT
from tests import tracks as T
from tests import normalize as NZ

BANKS = os.path.join(B, 'tests', 'banks')
OUT = os.path.join(RT.SITE, 'tests')
CAP = {'K': 6, 'G1': 6, 'G2': 8, 'G3': 10, 'G4': 10, 'G5': 10}      # items per form (about 8 minutes)
PAGE_CAP = {'K': 4, 'G1': 4, 'G2': 4, 'G3': 3, 'G4': 3, 'G5': 3}   # K-G2 keep the big type (never shrink)
DESIGN_PAGES = {'K': 3, 'G1': 3, 'G2': 3, 'G3': 3, 'G4': 3, 'G5': 3}
TRACK_COLOR = {'essential': '#2e7d4f', 'priority': '#c98a12', 'standard': '#1f5fa8'}
FORMS = ('pre', 'post')
FORM_NAME = {'pre': 'Pre-test', 'post': 'Post-test'}
OLD_FILES = ('normal', 'priority', 'intervention')                 # the 28 Nov three-version pilot (one form each)

CSS3 = """
.qh { position: relative; padding-right: 19mm; }
.qh > .ccss { position: absolute; right: 0; top: 0.3mm; font: 700 8.5pt Andika, sans-serif; color: #3d4752; background: #eef2f7;
  border: 0.8px solid #9aa6b2; border-radius: 1.5mm; padding: 0.2mm 1.2mm; line-height: 1.3; white-space: nowrap; }
.title .trk { display: inline-block; font: 700 9pt Lexend, sans-serif; color: #fff; border-radius: 3mm; padding: 0.3mm 2.5mm;
  margin-left: 2.5mm; vertical-align: middle; }
"""


# ------------------------------------------------------------------ banks
def _say(it):
    """the read-aloud script of an item: the prompt, the picture, the answer line with its boxes read as "blank"."""
    if it.get('say'): return it['say']
    def speak(h):
        h = IT.strip_keys(h or '')
        h = re.sub(r'<span class="box[^"]*"[^>]*>(?:\s*<span[^>]*>\s*</span>)*\s*</span>', 'blank', h)
        h = NZ.FRAC_HTML.sub(lambda m: ' ' + frac_words(m.group(1).strip(), m.group(2).strip()) + ' ', h)
        h = re.sub(r'<span class="ch">', ' | ', h)
        h = re.sub(r'<sup>(\d+)</sup>', r' to the power of \1 ', h)
        h = re.sub(r'<[^>]+>', ' ', h)
        t = H.unescape(h)
        for a, b in (('×', ' times '), ('÷', ' divided by '), ('=', ' equals '), ('+', ' plus '), ('−', ' minus '),
                     (' - ', ' minus '), ('<', ' is less than '), ('>', ' is greater than '), ('□', ' blank ')):
            t = t.replace(a, b)
        return re.sub(r'\s+', ' ', t).strip(' |')
    p = speak(it.get('prompt'))
    w = speak(it.get('work'))
    out = f'Say: "{p}"'
    if it.get('svg') or it.get('img'): out += ' Point to the picture.'
    if ' | ' in w or w.startswith('|'):
        opts = [o.strip() for o in w.split('|') if o.strip()]
        out += ' Read the choices: ' + '; '.join(f'"{o}"' for o in opts) + '.'
    elif w and w != 'blank':
        out += f' Read: "{w}"'
    return out


FRAC_WORD = {2: ('half', 'halves'), 3: ('third', 'thirds'), 4: ('fourth', 'fourths'), 5: ('fifth', 'fifths'),
             6: ('sixth', 'sixths'), 7: ('seventh', 'sevenths'), 8: ('eighth', 'eighths'), 9: ('ninth', 'ninths'),
             10: ('tenth', 'tenths'), 12: ('twelfth', 'twelfths'), 100: ('hundredth', 'hundredths'),
             1000: ('thousandth', 'thousandths')}


def frac_words(n, d):
    if n == d == 'blank': return 'blank over blank'
    try:
        ni, di = int(n), int(d)
    except ValueError:
        return f'{n} over {d}'
    if di in FRAC_WORD: return f'{n} {FRAC_WORD[di][0 if ni == 1 else 1]}'
    return f'{n} over {d}'


def finish_item(it, uid, li, j):
    """item id, form, answer spec (kind / accept / normalize), parts, read-aloud."""
    it = dict(it)
    it['id'] = f'{uid.replace(".", "_")}_L{li + 1:02d}{"abcdefgh"[j]}'
    it['form'] = FORMS[j % 2]
    kind, acc, rules = NZ.derive(it['fracs'] if it.get('fracs') and len(it['fracs']) * 2 >= len(it.get('keys') or []) - sum(' ' in f for f in it['fracs']) else it.get('keys'),
                                 it.get('circle'), it.get('a', ''))
    if it.get('kind') and it['kind'] != kind:
        kind = it['kind']; rules = NZ.DEFAULT_RULES[kind]
    extra = it.get('accept') or []
    if isinstance(extra, str): extra = [extra]
    it['kind'], it['normalize'] = kind, it.get('normalize') or rules
    it['accept'] = list(dict.fromkeys(acc + [NZ.plain(x) for x in extra]))
    if it.get('time_dot') and 'time_dot' not in it['normalize']: it['normalize'] = it['normalize'] + ['time_dot']
    pk = it['fracs'] if it.get('fracs') else it.get('keys')
    it['parts'] = NZ.part_specs(pk) if len(pk or []) > 1 else []
    it['read_aloud'] = _say(it)
    return it


def load_banks():
    out = {}
    for p in sorted(glob.glob(os.path.join(BANKS, '*.py'))):
        if os.path.basename(p).startswith('_'): continue
        spec = importlib.util.spec_from_file_location('bank_' + os.path.basename(p)[:-3], p)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        bank = {}
        for li, (k, v) in enumerate(m.BANK.items()):
            bank[T.norm(k)] = (k, [finish_item(it, m.UNIT, li, j) for j, it in enumerate(v)])
        bank['__core__'] = [T.norm(t) for t in getattr(m, 'CORE', [])]
        out[m.UNIT] = bank
    return out


def centrality(uid, ls, core):
    """lessons, most central first: CORE, then on-grade codes before review, then the unit's most used code, then later."""
    gn = RT.GRADE_NUM[uid.split('.')[0]]
    cnt = {}
    for l in ls:
        for c in {RT.base_code(c) for c in l.codes}: cnt[c] = cnt.get(c, 0) + 1
    def key(ix):
        i, l = ix
        n = T.norm(l.title)
        on = any(RT.code_grade(c) == gn for c in l.codes)
        top = max([cnt.get(RT.base_code(c), 0) for c in l.codes if RT.code_grade(c) == gn] or [0])
        return (core.index(n) if n in core else 99, 0 if on else 1, -top, i)
    return [l for _i, l in sorted(enumerate(ls), key=key)]


def select(uid, bank, tr, by):
    """{'pre': items, 'post': items} for one pacing (calendar order), and notes."""
    g = uid.split('.')[0]; cap = CAP[g]
    ls = by[tr]; n = len(ls); notes = []
    forms = {'pre': [], 'post': []}
    if not n: return forms, notes
    entry = lambda l: bank.get(T.norm(l.title), (None, []))[1]
    if n <= cap:
        k = max(1, min(3, cap // n))
        plan = {T.norm(l.title): ('both', k) for l in ls}
    else:
        if n > 2 * cap:
            notes.append(f'{n} lessons is more than 2 x {cap} items: each form takes {math.ceil(n / 2)} items so every lesson is assessed')
            cap = math.ceil(n / 2)
        m = max(0, 2 * cap - n)
        order = centrality(uid, ls, bank.get('__core__', []))
        both = {T.norm(l.title) for l in order[:m]}
        plan, flip = {}, 0
        for l in ls:
            t = T.norm(l.title)
            if t in both: plan[t] = ('both', 1)
            else: plan[t] = ('pre' if flip % 2 == 0 else 'post', 1); flip += 1
    for l in ls:
        where, k = plan[T.norm(l.title)]
        its = entry(l)
        pre, post = its[0::2], its[1::2]
        tag = dict(skill=l.title, lesson=l.L['id'], week=l.week, lesson_codes=l.codes, lesson_slug=T.lesson_slug(l.L))
        if where == 'both':
            forms['pre'] += [dict(it, **tag) for it in pre[:k]]
            forms['post'] += [dict(it, **tag) for it in post[:k]]
        else:                                              # one form only: that form's item (pre item for pre, post for post)
            src = pre if where == 'pre' else post
            forms[where] += [dict(it, **tag) for it in src[:1]]
    return forms, notes


def pseudo_unit(uid, its):
    """a render_test unit dict (synthetic skills = the lessons) so check_content's item rules run unchanged."""
    sk = {}
    for it in its: sk.setdefault(it['skill'], dict(id=it['skill'], name=it['skill'], steps=[it['skill']], ccss=it['ccss']))
    return dict(unit=uid, name=T.unit_map()[uid]['name'], skills=list(sk.values()), pre=[], post=its, diag=[])


# ------------------------------------------------------------------ gate
ITEM_RULES = {'ccss', 'off-grade', 'language', 'key', 'exam', 'skill'}


def gate(uid, tr, form, its, forms, by, tw, bank, units):
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    g = uid.split('.')[0]; gn = RT.GRADE_NUM[g]
    name = f'{uid} {T.TRACK_FILE[tr]}-{form}'
    U = pseudo_unit(uid, its)
    for f in RT.check_content(U, units):
        if f['rule'] == 'off-grade' and f['level'] == 'WARN' and 'is below' in f['msg']: continue   # a lesson's own review code
        if f['rule'] in ITEM_RULES and ' post ' in f['where'] + ' ':
            F.append(dict(f, where=f['where'].replace(f'{uid} post', name)))
    std = RT.school_standards()
    taught = {T.norm(l.title): l for l in by[tr]}
    for i, it in enumerate(its):
        w = f'{name} {i + 1}'
        l = taught.get(T.norm(it['skill']))
        if not l: add('FAIL', w, 'alignment', f'"{it["skill"]}" is not a lesson {tr} taught in {uid} by W{tw[tr]:02d}'); continue
        L = l.L
        if L.get('enrichment'): add('FAIL', w, 'alignment', f'{L["id"]} is an enrichment lesson: never tested')
        if not l.published: add('FAIL', w, 'alignment', f'{L["id"]} is not published')
        if l.week > tw[tr]: add('FAIL', w, 'alignment', f'{L["id"]} is taught in W{l.week:02d}, after the test (W{tw[tr]:02d})')
        lb = {RT.base_code(c) for c in l.codes}
        lb |= {RT.base_code(m.group(1)) for c in l.codes for m in [re.match(r'^([KG1-5]\.[A-Z]+\.[A-Z]\.\d+) \(readiness', c)] if m}   # 'K.CC.B.4 (readiness)': the lesson's own code (unit3-k2)
        for c in RT.codes_of(U, it, units):
            if RT.base_code(c) not in lb and c not in l.codes:
                add('FAIL', w, 'alignment', f'{c} is not one of the lesson\'s codes ({", ".join(l.codes) or "none"})')
            cg = RT.code_grade(c)
            if cg > gn: add('FAIL', w, 'alignment', f'{c} is above {g}')
            cgk = RT.GKEY.get(cg)
            if cgk and RT.base_code(c) not in std.get(cgk, set()) and c not in std.get(cgk, set()):
                add('FAIL', w, 'alignment', f'{c} is not in the school standards list for {cgk}')
        if it.get('form') != form: add('FAIL', w, 'forms', f'{it["id"]} is a {it.get("form")} item on the {form}')
        if it.get('kind') not in NZ.KINDS: add('FAIL', w, 'keys', f'kind "{it.get("kind")}" is not one of {", ".join(NZ.KINDS)}')
        if not it.get('accept') or not all(it['accept']): add('FAIL', w, 'keys', 'no accept forms')
        elif not NZ.matches(it['accept'][0], it): add('FAIL', w, 'keys', f'the answer "{it["accept"][0]}" does not match its own accept list')
        if not it.get('read_aloud'): add('FAIL', w, 'keys', 'no read-aloud script')
    if form == 'post':                                     # parallel forms: same skills, no shared item
        pre = forms['pre']
        ids = {x['id'] for x in pre}; works = {re.sub(r'\s+', '', IT.strip_keys(x.get('work', '')) + x.get('prompt', '') + (x.get('svg') or '')) for x in pre}
        for i, it in enumerate(its):
            if it['id'] in ids: add('FAIL', f'{name} {i + 1}', 'forms', f'{it["id"]} is on the pre-test too')
            elif re.sub(r'\s+', '', IT.strip_keys(it.get('work', '')) + it.get('prompt', '') + (it.get('svg') or '')) in works:
                add('FAIL', f'{name} {i + 1}', 'forms', 'the same problem is on the pre-test')
        both = {T.norm(x['skill']) for x in pre + its}
        for l in by[tr]:
            if T.norm(l.title) not in both:
                add('FAIL', f'{uid} {T.TRACK_FILE[tr]}', 'alignment', f'lesson "{l.title}" ({l.L["id"]}, W{l.week:02d}) is in neither form (add items to tests/banks)')
        if abs(len(pre) - len(its)) > 1: add('WARN', name, 'forms', f'pre has {len(pre)} items, post {len(its)}')
    if len(its) > max(CAP[g], math.ceil(len(by[tr]) / 2)): add('FAIL', name, 'forms', f'{len(its)} items: more than the 8-minute cap ({CAP[g]})')
    taught_any = {T.norm(l.title) for t in T.TRACKS for l in by[t]}
    if tr == 'standard' and form == 'pre':
        for n, v in bank.items():
            if n == '__core__': continue
            title = v[0]
            if n not in taught_any: add('WARN', uid, 'alignment', f'bank entry "{title}" is not a lesson any pacing taught by its test week (unused)')
    return F


# ------------------------------------------------------------------ HTML (render_test.build_html, one part, CCSS on every cell)
def cell(it, n, idx, key=False):
    c = RT.item_cell(it, n, idx, key, '')
    tag = it['ccss'].replace(' ', ' · ')
    c = c.replace('<div class="qh">', f'<div class="qh"><span class="ccss">{tag}</span>', 1)
    if key: c = re.sub(r'(<span class="num">[^<]*</span>)', lambda m: m.group(1) + f'<span class="ktag">{it["lesson"]}</span>', c, count=1)
    return c


def build_html(uid, tr, form, its, key=False):
    g = uid.split('.')[0]; G_ = RT.GRADE_NAME[g]; um = T.unit_map()[uid]
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    chip = f'<span class="gchip" style="background:{RT.GRADE_COLOR[g]}">{G_}</span>'
    trk = f'<span class="trk" style="background:{TRACK_COLOR[tr]}">{T.TRACK_NAME[tr]} pacing</span>'
    title = f'{FORM_NAME[form]}: {H.escape(um["name"])}'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{RT.GRADE_COLOR[g]}">{chip}{title}{" · ANSWER KEY" if key else ""}{trk}'
            f'<small>{G_} · {uid} · Lesson test · Awsaj Academy</small></div>')
    foot = f'<span>{G_} · {uid} {H.escape(um["name"])} · Lesson {FORM_NAME[form].lower()} · {T.TRACK_NAME[tr]} pacing · Awsaj Academy</span>'
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = R2._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    tot = sum(it.get('points', 1) for it in its)
    ra = ('<span class="ra">Teacher reads every item aloud.</span>' if g in RT.READ_ALOUD
          else '<span class="ra">You may ask for any item to be read aloud.</span>')
    blk(f'<div class="scorestrip"><span class="sc"><b>Score</b> <span class="sbox"></span>/ {tot}</span>{ra}</div>')
    cells = [cell(it, i + 1, i, key) for i, it in enumerate(its)]
    rs = RT.rows_of(cells, G_)
    if key: rs = [RT.fill_block(r, its) for r in rs]
    bar = f'<div class="bar sec-new">{H.escape(um["name"])}<span class="hint">Show what you know.</span></div>'
    blk(bar + rs[0], grow=True)
    for r in rs[1:]: blk(r, grow=True)
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + CSS3
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="{RT._grade_body(g)}">'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(blocks)}</div><script>{R2.PAGINATE_JS}</script></body></html>')


def notes_html(uid, tr, form, its, tw, by):
    g = uid.split('.')[0]; um = T.unit_map()[uid]
    rows = []
    for n, it in enumerate(its, 1):
        wrong = '<br>'.join(f'<b>{H.escape(H.unescape(a))}</b>: {H.escape(b)}' for a, b in (it.get('wrong') or [])) or '·'
        multi = len(it.get('keys') or []) + len(it.get('circle') or []) > 1
        also = [x for x in it['accept'][1:]]
        ans = RH.stack_fracs(H.escape(H.unescape(str(it.get('a', '')))))
        acc = (f'<br><span style="color:#555">Also accept: {H.escape("; ".join(also))}</span>' if also else '')
        acc += ('<br><span style="color:#555">1 point only when every box is right.</span>' if multi else '')
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(it["skill"])}</a>'
        rows.append(f'<tr><td class="n">{n}</td><td class="ans">{ans}{acc}</td><td>{it["ccss"]}<br><span style="color:#555">{it["kind"]}</span></td>'
                    f'<td><code style="word-break:break-all">{it["lesson"]}</code><br>W{it["week"]:02d} · {link}</td>'
                    f'<td>{H.escape(it["read_aloud"])}</td><td>{wrong}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:42mm">Answer (accepted forms)</th><th style="width:22mm">CCSS</th>'
            '<th style="width:58mm">Teaching lesson (reteach)</th><th style="width:62mm">Read-aloud script</th><th>Common wrong answer: what it means</th></tr>')
    ra = 'Read every item aloud (K-G2: always). ' if g in RT.READ_ALOUD else 'Read any item aloud when a student asks (script in the table). '
    when = (f'Give it on day 1 of the unit, before the first lesson.' if form == 'pre'
            else f'Give it in W{tw[tr]:02d}, after the last of them.')
    lead = (f'<p class="lead"><b>{T.TRACK_NAME[tr]} pacing, {FORM_NAME[form].lower()}</b> ({T.TRACK_PACE[tr]} new lessons a week): '
            f'{len(its)} items on the {len(by[tr])} lessons of {uid} this pacing taught by W{tw[tr]:02d}, about 8 minutes. '
            f'{when} The {"post" if form == "pre" else "pre"}-test is the parallel form (same skills, new numbers). {ra}No timer, no '
            f'calculator. 1 point per item. 80%+ secure, 50-79% developing, under 50% beginning: reteach the lesson in the reteach '
            f'column.</p>')
    title = f'Lesson test: {H.escape(um["name"])} · {T.TRACK_NAME[tr]} · {FORM_NAME[form]} · Key'
    cols = ''.join(f'<th>{n}</th>' for n in range(1, len(its) + 1))
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(its) + 2)}</tr>' for _ in range(20))
    rec = (f'<div class="pg"><h1>{title}: class record<small>1 point per item. Band: 80% and up secure, 50-79% developing, '
           f'under 50% beginning.</small></h1><table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}'
           f'<th>Total<br>/ {len(its)}</th><th>Band</th></tr>{body}</table></div>')
    return f'<h1>{title}<small>{RT.GRADE_NAME[g]} · {uid} · answers, CCSS, reteach lessons and read-aloud script</small></h1>{lead}<table class="kt">{head}{"".join(rows)}</table>{rec}'


def clear_old(d):
    for f in OLD_FILES:
        for ext in ('.pdf', '.html', '-key.pdf', '-key.html'):
            p = os.path.join(d, f + ext)
            if os.path.exists(p): os.remove(p)


def build_form(uid, tr, form, its, tw, by, fc, report):
    g = uid.split('.')[0]
    slug = RT.slug(dict(unit=uid))
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True); clear_old(d)
    f = f'{T.TRACK_FILE[tr]}-{form}'
    sh = build_html(uid, tr, form, its); kh = build_html(uid, tr, form, its, key=True)
    pdf = os.path.join(d, f'{f}.pdf'); kpdf = os.path.join(d, f'{f}-key-answers.pdf')
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, PAGE_CAP[g], pdf, kpdf, fc, DESIGN_PAGES[g])
    npdf = os.path.join(d, f'{f}-key-notes.pdf')
    ndoc = RT.render_notes(notes_html(uid, tr, form, its, tw, by), npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{f}-key.pdf'))
    os.replace(os.path.join(d, f'{f}-key-answers.html'), os.path.join(d, f'{f}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{f}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    report.append(dict(unit=uid, test=f, pdf=pdf, html=sh, pages=rep['pages'], cap=PAGE_CAP[g], design=DESIGN_PAGES[g], rep=rep,
                       doc=doc, kdoc=kdoc, items=len(its), grade=RT.GRADE_NAME[g], its=its))
    return {f: f'{slug}/{f}.pdf', f + '_html': f'{slug}/{f}.html', f + '_key': f'{slug}/{f}-key.pdf', f + '_key_html': f'{slug}/{f}-key.html'}


def item_json(it, n):
    def txt(h):
        h = IT.strip_keys(h or '')
        h = re.sub(r'<span class="box[^"]*"[^>]*>(?:\s*<span[^>]*>\s*</span>)*\s*</span>', ' ___ ', h)
        h = re.sub(r'</span>\s*<span class="ch">', ' | ', h)
        return NZ.plain(h)
    choices = [NZ.plain(re.sub(r'⟦c⟧', '', c)) for c in re.findall(r'<span class="ch">(.*?)</span>', it.get('work') or '')]
    return dict(n=n, id=it['id'], ccss=it['ccss'], lesson=it['lesson'], week=f'W{it["week"]:02d}', prompt=txt(it.get('prompt')),
                stem=txt(it.get('work')) if not choices else '', choices=choices, picture=bool(it.get('svg') or it.get('img')),
                kind=it['kind'], answer=NZ.plain(it.get('a', '')), accept=it['accept'], normalize=it['normalize'],
                parts=it['parts'], points=it.get('points', 1), read_aloud=it['read_aloud'])


def write_items_json(uid, P):
    """lessons/tests/<slug>/items.json: blank items and keys only (no responses), for the Google Forms generator."""
    slug = RT.slug(dict(unit=uid)); d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    um = T.unit_map()[uid]
    data = dict(unit=uid, name=um['name'], grade=um['grade'], built=time.strftime('%Y-%m-%d'),
                about='Lesson test items (pre and post, one version per pacing). Blank items and answer keys only. '
                      'Built by lessons/_kit/render_unit_test.py; answers are checked with lessons/_kit/tests/normalize.py rules.',
                versions={})
    for tr in T.TRACKS:
        if not P['by'][tr]: continue
        data['versions'][T.TRACK_FILE[tr]] = dict(
            name=f'{T.TRACK_NAME[tr]} pacing', test_week=f'W{P["tw"][tr]:02d}', lessons=[l.L['id'] for l in P['by'][tr]],
            **{form: dict(paper=f'{T.TRACK_FILE[tr]}-{form}.pdf', key=f'{T.TRACK_FILE[tr]}-{form}-key.pdf',
                          items=[item_json(it, i + 1) for i, it in enumerate(P['forms'][tr][form])]) for form in FORMS})
    json.dump(data, open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


# ------------------------------------------------------------------ report + index
def alignment_md(plans, path):
    out = ['# Lesson test alignment', '',
           'Built by `lessons/_kit/render_unit_test.py` (Phase 4, Tim 28 Nov: one lesson test per unit and pacing, Standard, '
           'Priority and Essential, each a pre-test and a parallel post-test of about 8 minutes; each covers only the lessons '
           'that pacing taught). Per unit and pacing: the lessons the pacing calendar (index.html PACING) gives that pacing in '
           'the unit by its test week -> week -> the lesson\'s codes -> the items on the pre and the post (number and CCSS). '
           'Enrichment lessons are never tested. The pilot pre-tests and the diagnostic follow at the end (render_test.py).', '']
    for uid, P in plans.items():
        um = T.unit_map()[uid]
        out += [f'## {uid} {um["name"]} ({um["weeks"][0]}-{um["weeks"][1]})', '']
        out.append('| Pacing | Lessons | Pre items | Post items | Test week |'); out.append('|---|---|---|---|---|')
        for tr in T.TRACKS:
            if not P['by'][tr]: out.append(f'| {T.TRACK_NAME[tr]} | 0 | no test | no test | |'); continue
            out.append(f'| {T.TRACK_NAME[tr]} | {len(P["by"][tr])} | {len(P["forms"][tr]["pre"])} | {len(P["forms"][tr]["post"])} | W{P["tw"][tr]:02d} |')
        out.append('')
        for tr in T.TRACKS:
            if not P['by'][tr]: continue
            out += [f'### {T.TRACK_NAME[tr]}', '', '| Lesson | Id | Week | Lesson codes | Pre | Post |', '|---|---|---|---|---|---|']
            for l in P['by'][tr]:
                cellf = lambda form: ', '.join(f'{i + 1} ({it["ccss"]})' for i, it in enumerate(P['forms'][tr][form]) if T.norm(it['skill']) == T.norm(l.title)) or '·'
                pr, po = cellf('pre'), cellf('post')
                if pr == po == '·': pr = po = '**none**'
                out.append(f'| {l.title} | `{l.L["id"]}` | W{l.week:02d} | {", ".join(l.codes)} | {pr} | {po} |')
            out.append('')
        notes = P['odd'] + [f'{tr}: {n}' for tr in T.TRACKS for n in P['notes'].get(tr, [])]
        if notes: out += ['Calendar notes:', ''] + [f'- {n}' for n in notes] + ['']
    tmp = path + '.pilot'
    RT.write_alignment(RT.all_units(), tmp)
    pilot = open(tmp, encoding='utf-8').read().split('\n', 1)[1]
    os.remove(tmp)
    out += ['---', '', '# Pilot pre-tests and diagnostic (render_test.py, 27 Nov)', pilot]
    open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')


def write_index(files, plans, summary):
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    data['unit_tests'] = dict(
        about='Lesson tests: one per unit and pacing (Standard, Priority, Essential), each a pre-test and a parallel post-test '
              'of about 8 minutes (Tim, 28 Nov; Phase 4). Built by lessons/_kit/render_unit_test.py. items.json per unit '
              'holds the blank items and keys for the Google Forms generator.',
        generated=time.strftime('%Y-%m-%d'), layout=summary,
        units=[dict(unit=uid, name=T.unit_map()[uid]['name'], files=files.get(uid, {}),
                    items_json=f'{RT.slug(dict(unit=uid))}/items.json',
                    tracks={T.TRACK_FILE[tr]: dict(lessons=[l.L['id'] for l in P['by'][tr]], pre=len(P['forms'][tr]['pre']),
                                                   post=len(P['forms'][tr]['post']), test_week=f'W{P["tw"][tr]:02d}')
                            for tr in T.TRACKS if P['by'][tr]}) for uid, P in plans.items()])
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    tr_rows = []
    for u in data['unit_tests']['units']:
        g = u['unit'].split('.')[0]; f = u['files']
        def td(t):
            if f'{t}-pre' not in f: return '<td class="muted">no lessons on this pacing</td>'
            x = u['tracks'][t]
            return (f'<td class="files"><a href="{f[t + "-pre"]}">Pre</a><a href="{f[t + "-pre_key"]}">Key</a> '
                    f'<a href="{f[t + "-post"]}">Post</a><a href="{f[t + "-post_key"]}">Key</a><br><span class="muted">'
                    f'{x["pre"]} / {x["post"]} items · {len(x["lessons"])} lessons · {x["test_week"]}</span></td>')
        tr_rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[g]}">{g}</span></td><td><b>{H.escape(u["name"])}</b>'
                       f'<br><span class="muted">{u["unit"]} · <a href="{u["items_json"]}">items.json</a></span></td>'
                       f'{"".join(td(t) for t in ("standard", "priority", "essential"))}</tr>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Lesson Tests by Pacing</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}</style></head><body><main>'
            f'<h1>Lesson tests: pre and post for each pacing</h1><p class="sub">Standard pacing (4 new lessons a week), Priority (3) and '
            f'Essential (2): each version covers only the lessons that pacing taught in the unit. Pre-test and post-test are parallel '
            f'forms of about 8 minutes. CCSS code on every problem; keys list every accepted answer, the read-aloud script and the '
            f'teaching lesson (reteach). Built {data["unit_tests"]["generated"]}. Layout: {H.escape(summary)}.</p><div class="wrap"><table><tr><th>Grade</th>'
            f'<th>Unit</th><th>Standard</th><th>Priority</th><th>Essential</th></tr>{"".join(tr_rows)}</table></div>'
            f'<p class="muted">Alignment report: <a href="ALIGNMENT.md">ALIGNMENT.md</a>. Pilot pre-tests and the diagnostic: <a href="pilot.html">pilot page</a>.</p>'
            f'</main></body></html>')
    open(os.path.join(OUT, 'unit-tests.html'), 'w', encoding='utf-8').write(page)


def make_plan(uid, bank):
    by, tw, _ = T.lessons_by_track(uid)
    P = dict(by=by, tw=tw, odd=T.oddities(uid), forms={}, notes={})
    for tr in T.TRACKS:
        P['forms'][tr], P['notes'][tr] = select(uid, bank, tr, by)
    return P


def write_report():
    """ALIGNMENT.md for every bank (called by render_test.py too, so a pre-test run never drops the lesson test tables)."""
    banks = load_banks()
    plans = {uid: make_plan(uid, banks[uid]) for uid in sorted(banks, key=lambda u: (RT.GRADE_NUM[u.split('.')[0]], u))}
    path = os.path.join(OUT, 'ALIGNMENT.md')
    alignment_md(plans, path)
    return path


def plan(uid):
    banks = load_banks()
    P = make_plan(uid, banks.get(uid, {'__core__': []}))
    print(f'{uid} {T.unit_map()[uid]["name"]}')
    for tr in T.TRACKS:
        print(f'  {T.TRACK_NAME[tr]}: {len(P["by"][tr])} lessons, test W{P["tw"][tr]:02d}')
        for l in P['by'][tr]:
            w = ''.join(f for f in ('pre', 'post') if any(T.norm(it['skill']) == T.norm(l.title) for it in P['forms'][tr][f]))
            print(f'    W{l.week:02d}  {l.L["id"]:<40} {l.title}  [{", ".join(l.codes)}] {w}')
        for n in P['notes'][tr]: print('    !', n)
    for n in P['odd']: print('  !', n)


def stub(uid):
    by, tw, _ = T.lessons_by_track(uid)
    seen, ls = set(), []
    for tr in ('standard', 'priority', 'essential'):
        for l in by[tr]:
            if T.norm(l.title) not in seen: seen.add(T.norm(l.title)); ls.append(l)
    p = os.path.join(BANKS, uid.replace('.', '_') + '.py')
    if os.path.exists(p): print('exists:', p); return
    lines = [f'"""{uid} {T.unit_map()[uid]["name"]}: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],',
             'each pair the same skill with new numbers; ccss = one of the lesson\'s codes, on or below the grade."""',
             'from tests.items import *',
             '', f'UNIT = "{uid}"', '', 'BANK = {']
    for l in sorted(ls, key=lambda l: l.week):
        lines.append(f'    # {l.L["id"]} (W{l.week:02d}) codes: {", ".join(l.codes)}')
        for kind in ('youdo', 'exit'):                         # the lesson's own skill, to match (never copy its numbers)
            for pr in (l.L.get(kind) or [])[:2]:
                s = ' '.join(str(pr.get(x, '')) for x in ('prompt', 'work', 'a'))
                s = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '[picture]', s, flags=re.S))).strip()
                lines.append(f'    #   {kind}: {H.unescape(s)[:110]}')
        lines.append(f'    {json.dumps(l.title, ensure_ascii=False)}: [')
        lines.append('    ],')
    lines.append('}')
    open(p, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('wrote', p)


BANDS = {'K-G2': ('K', 'G1', 'G2'), 'G3-G5': ('G3', 'G4', 'G5')}


def unit_list(band=None):
    """every unit that gets a unit test (not PK: observation cards; not a supplement tested with another unit), by band,
    with its lesson count per track and whether its bank exists."""
    banks = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(BANKS, '*.py'))}
    gs = BANDS.get(band) or ('K', 'G1', 'G2', 'G3', 'G4', 'G5')
    rows = [u for u in T.unit_map().values() if u['grade'] in gs and not u.get('test_with') and u.get('weeks')]
    rows.sort(key=lambda u: (RT.GRADE_NUM[u['grade']], int(u['weeks'][0][1:]), u['id']))
    for u in rows:
        by, tw, _ = T.lessons_by_track(u['id'])
        cnt = ' / '.join(f'{len(by[t])}' for t in T.TRACKS)
        has = 'bank' if u['id'].replace('.', '_') in banks else '----'
        print(f'{has}  {u["id"]:<10} {u["weeks"][0]}-{u["weeks"][1]}  lessons E/P/S {cnt:<12} {u["name"]}')
    print(len(rows), 'units')


def main(argv):
    args = list(argv)
    if '--list' in args: unit_list((args[args.index('--list') + 1:] or [None])[0]); return 0
    if '--plan' in args: [plan(u) for u in args[args.index('--plan') + 1:]]; return 0
    if '--stub' in args: [stub(u) for u in args[args.index('--stub') + 1:]]; return 0
    check_only = '--check-only' in args
    args = [a for a in args if not a.startswith('--')]
    banks = load_banks(); units = RT.all_units()
    want = args or sorted(banks, key=lambda u: (RT.GRADE_NUM[u.split('.')[0]], u))
    plans, allF, ok = {}, [], []
    print('Lesson test gate (items + alignment + forms + keys)')
    for uid in want:
        P = make_plan(uid, banks[uid]); by, tw = P['by'], P['tw']
        for tr in T.TRACKS:
            if not by[tr]:
                print(f'SKIP  {uid} {T.TRACK_FILE[tr]:<10} no lesson of the unit on this pacing by W{tw[tr]:02d}: no test'); continue
            for form in FORMS:
                its = P['forms'][tr][form]
                F = gate(uid, tr, form, its, P['forms'][tr], by, tw, banks[uid], units)
                nf = sum(f['level'] == 'FAIL' for f in F)
                print(f"{'FAIL' if nf else 'PASS'}  {uid} {T.TRACK_FILE[tr]}-{form:<5} {len(by[tr]):2d} lessons, {len(its):2d} items, test W{tw[tr]:02d}"
                      f"  ({nf} FAIL, {len(F) - nf} WARN)")
                RT.print_findings(F); allF += F
                if not nf: ok.append((uid, tr, form))
        plans[uid] = P
    if not args:
        alignment_md(plans, os.path.join(OUT, 'ALIGNMENT.md')); print('alignment report:', os.path.join(OUT, 'ALIGNMENT.md'))
    if check_only: return 1 if any(f['level'] == 'FAIL' for f in allF) else 0
    for uid in want: write_items_json(uid, plans[uid])
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    report, files = [], {}
    for uid, tr, form in ok:
        t0 = time.time()
        files.setdefault(uid, {}).update(build_form(uid, tr, form, plans[uid]['forms'][tr][form], plans[uid]['tw'], plans[uid]['by'], fc, report))
        print(f'built {uid} {T.TRACK_FILE[tr]}-{form} in {time.time() - t0:.0f}s', flush=True)
    import check_test_layout as CL
    res = CL.check_all(report)
    print(CL.report_text(res))
    if not args: write_index(files, plans, CL.summary(res))
    return 1 if (any(f['level'] == 'FAIL' for f in allF) or CL.n_fail(res)) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
