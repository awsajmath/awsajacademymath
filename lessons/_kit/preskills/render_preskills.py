"""Render sample Preskills sections (pilot) from lessons/_kit/tests/preskills_cpv.json.

    python3 lessons/_kit/preskills/render_preskills.py G2.NBT.1 G4.NBT.1 RUNG.counting-place-value.K

Writes lessons/tests/preskills-pilot/<target>/preskills.html and preskills-key.html: the Preskills section as it will
open the unit or rung pre-assessment (same paper look as the other assessments: render_sheet2 cells, the lesson's own
picture helper per question), and the key with the decision line per preskill. NEW folder only: no existing
assessment, key, items.json or index.json is touched, and no items.json is written here (other tools walk them).
The pages paginate in the browser (render_sheet2's PAGINATE_JS), like the other assessment HTML.
"""
import html as H, io, contextlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)
import render_test as RT                 # noqa: E402
import render_sheet2 as R2               # noqa: E402
import render_html as RH                 # noqa: E402
import render_strand_test as ST          # noqa: E402

DATA = os.path.join(KIT, 'tests', 'preskills_cpv.json')
OUT = os.path.join(ROOT, 'lessons', 'tests', 'preskills-pilot')
TEAL = '#0F7C7A'
SCALE = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
CSS = """
.bar.sec-pre { background: #0F7C7A; border-color: #0F7C7A; color: #fff; }
.bar.sec-pre .hint { color: #e6f4f3; }
.title small { display: block; }
.decide { font-size: 8.5pt !important; line-height: 1.3; color: #c62828; border: 1px dashed #c62828; border-radius: 2mm; padding: .6mm 2.5mm; margin: .6mm 0 1.2mm; }
.dboxes { display: flex; width: max-content; margin: 2mm auto 1mm; flex-wrap: nowrap; align-items: stretch; gap: 0; white-space: nowrap;
  border: 2.5px solid #222; border-radius: 1.6mm; background: #fff; }   /* one joined box per number (Option 2, Tim 4 Dec) */
.dboxes .db { display: inline-flex; align-items: center; justify-content: center; border: 0; border-left: 2px dashed #888; background: transparent;
  font: 700 calc(var(--bx) * .62) Andika, sans-serif; color: #c62828; width: var(--bx); height: var(--bx); box-sizing: border-box; }
.dboxes .db:first-child { border-left: 0; }
.dboxes .pu { width: 0; position: relative; overflow: visible; align-self: flex-end; font: 700 calc(var(--bx) * .5) Andika, sans-serif;
  line-height: 1; transform: translate(-0.14em, 0.42em); z-index: 1; }
.lch { display: flex; flex-direction: column; align-items: flex-start; gap: 2.5mm; margin: 8mm 0 1mm 2mm; }
.lch .o { display: inline-flex; align-items: center; gap: 4mm; font: 400 20pt Andika, sans-serif; color: #111; white-space: nowrap; padding: 0 3mm 0 0; }
.L { display: inline-flex; align-items: center; justify-content: center; width: 9mm; height: 9mm; border-radius: 50%; flex: none;
  border: 1.4px solid #1f4e8c; color: #1f4e8c; background: #fff; font: 700 11pt Lexend, sans-serif; }
.lch .o.right, .pch .o.right { outline: 0.9mm solid #c62828; outline-offset: 1mm; border-radius: 6mm; }
.pch { display: flex; flex-direction: column; gap: 3mm; margin: 3mm 0 1mm; }
.pch .o { display: flex; align-items: center; gap: 4mm; }
.pch .o .L { width: 12mm; height: 12mm; font-size: 14pt; border-color: #222; color: #555; }
.pch .pbox { border: 1.6px solid #777; border-radius: 4mm; padding: 2mm 4mm; }
.pch .pbox svg { display: block; max-height: 22mm; max-width: 100%; width: auto; }
.dboxes.in { display: inline-flex; margin: 0 1.5mm; vertical-align: middle; }
.title small, .bar .hint, .bar, .decide, .knote, .kline { font-family: Lexend, Andika, sans-serif; }
.bar .hint { font-size: 9pt; font-weight: 400; margin-left: 3mm; }
.dboxes .pu { align-self: flex-end; }
.core { position: relative; border: 1.2px solid #1f4e8c; padding: 0; margin: 0 0 2mm; break-inside: avoid; }
.core img { display: block; width: 100%; }
.core .nb { position: absolute; left: 1.2%; top: 0; width: 6.5mm; height: 6.5mm; margin-top: 2.6%; border-radius: 50%; background: #1f4e8c;
  color: #fff; font: 700 10.5pt Lexend, sans-serif; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 1.6mm #fff; }
.core .kline { font: 10pt Andika, sans-serif; color: #c62828; padding: 1mm 3mm; border-top: 1px dashed #c62828; }
.bar.sec-core { background: #1f5fa8; border-color: #1f5fa8; color: #fff; }
.tw { font: 9.5pt Lexend, Andika, sans-serif; color: #222; margin: 1mm 0 2mm; }
.tw h3 { font: 700 12pt Lexend, sans-serif; margin: 0 0 1.5mm; color: #0F7C7A; }
.tw ul { margin: .5mm 0 1.5mm 5mm; padding: 0; } .tw p { margin: 1mm 0; }
.twt { border-collapse: collapse; width: 100%; font-size: 8.5pt; } .twt th, .twt td { border: 0.7px solid #9aa3ad; padding: .8mm 1.2mm; vertical-align: top; text-align: left; }
.twt th { background: #e6f2f1; }
.forteacher { font: 8pt Lexend, Andika, sans-serif; color: #333; border: 1px solid #0F7C7A; background: #f1f8f7; border-radius: 2mm; padding: .8mm 2.5mm; margin: .8mm 0 1.2mm; line-height: 1.35; }
.forteacher.big { font-size: 10pt; color: #8a1c14; border-color: #c62828; background: #fff6f5; }
.inpl { display: flex; justify-content: center; align-items: center; gap: 14mm; margin: 6mm 0 4mm; flex-wrap: nowrap; }
.inpl .ip { font: 700 30pt Andika, sans-serif; color: #111; padding: 1mm 5mm; }
.inpl .ip.sm { font-size: 20pt; }
.inpl .ip.right { outline: 0.9mm solid #c62828; outline-offset: 0; border-radius: 50%; color: #c62828; }
.psintro { font: 10.5pt Andika, sans-serif; color: #333; border: 1.2px solid #9aa3ad; border-radius: 2mm; padding: 1.2mm 3mm; }
"""


# the sheet packer, but it tries the tighter minimum sizes whenever they save a page (not only above 4 pages):
# no big empty gaps at the bottom of a page (Tim, 4 Dec)
PAGINATE = R2.PAGINATE_JS.replace('if (bestN <= 4) break;', 'if (bestN <= 1) break;')
assert PAGINATE != R2.PAGINATE_JS


def slug_of(t):
    return t.replace('RUNG.counting-place-value.', 'rung-').replace('.', '-').lower()


def load():
    d = json.load(open(DATA, encoding='utf-8'))
    return d, {p['id']: p for p in d['preskills']}, {t['target']: t for t in d['targets']}


BOX_CM = {'PK': 2.0, 'K': 2.0, 'G1': 1.5, 'G2': 1.5, 'G3': 1.2, 'G4': 1.2, 'G5': 1.2}   # Tim, 4 Dec: one box per digit


def digits_html(ans, grade, key, inline=False):
    """one box per digit (commas printed between), the grade's box size, shrunk only to stay on one line (half cell).
    A part that is not a number (a sign such as <) gets one box of the same size."""
    a = ans.strip().replace(',', '')
    neg = a[:1] in '−-' and a[1:].isdigit()
    if neg: a = a[1:]
    if a.isdigit() and len(a) > 3: a = f'{int(a):,}'
    elif not a.isdigit(): a = ans.strip()
    if neg:                                       # a negative number: the minus sign gets its own space (G4 negatives)
        out = '<span class="db">' + ('−' if key else '') + '</span>' + ''.join(f'<span class="db">{ch if key else ""}</span>' for ch in a)
        bx = min(BOX_CM[grade], 7.6 / max(1, len(a) + 1))
        tag = 'span' if inline else 'div'
        return f'<{tag} class="dboxes{" in" if inline else ""}" style="--bx:{bx:.2f}cm">{out}</{tag}>'
    if a.replace(',', '').isdigit():
        nd = sum(ch.isdigit() for ch in a)
        out = ''.join(f'<span class="db">{ch if key else ""}</span>' if ch.isdigit() else f'<span class="pu">{ch}</span>' for ch in a)
    else:
        nd = 1; out = f'<span class="db">{H.escape(a) if key else ""}</span>'
    bx = min(BOX_CM[grade], 7.6 / max(1, nd + 0.35 * (len(a) - nd)))
    tag = 'span' if inline else 'div'
    return f'<{tag} class="dboxes{" in" if inline else ""}" style="--bx:{bx:.2f}cm">{out}</{tag}>'


BOX = re.compile(r'<span class="box\b[^"]*"[^>]*>\s*</span>')


def boxes_in_work(work, parts, grade, key):
    """every answer box in a frame becomes one box per digit for its answer part (in order)."""
    it = iter(parts)
    return BOX.sub(lambda m: digits_html(next(it, ''), grade, key, inline=True), work)


def core_items(tid):
    """the 3 unit questions drawn again from their lesson problems, exactly as render_unit_test / render_rung_test make
    them (same ids, same numbers), so they get the paper rules (digit boxes, choices) instead of a cut-out picture."""
    import render_unit_test as RU, render_rung_test as RR
    if tid.startswith('RUNG.'):
        g = tid.split('.')[-1]
        P = RR.pathways(); s_ = next(x for x in P['strands'] if x['id'] == 'counting-place-value')
        r = next(x for x in s_['rungs'] if x['grade'] == g)
        rid, steps, ls, left = RR.rung_unit(s_, r); salt0 = RU.SALT; RU.SALT = f'rung|{rid}|'
        forms, _ = RU.build_items(rid, 'rung', {'rung': ls}, {'rung': 99})
        RU.SALT = salt0
        return {it['id']: it for it in forms['pre']}
    plans, why = RU.plan_unit(tid)
    return {it['id']: it for it in plans['standard']['forms']['pre']} if plans else {}


def choices_html(q, key):
    """blue letter circles A, B, C, no box around the choice, in a row at the bottom of the card."""
    o = ''.join(f'<span class="o{" right" if key and c == q["answer"] else ""}"><span class="L">{"ABCDE"[i]}</span>{H.escape(c)}</span>'
                for i, c in enumerate(q['choices']))
    note = ''
    if key and q.get('mistakes'):
        note = '<div class="knote">' + '; '.join(f'{"ABCDE"[q["choices"].index(c)]} {H.escape(c)}: {H.escape(m)}' for c, m in q['mistakes'].items()) + '</div>'
    return f'<div class="lch">{o}</div>{note}'


def picchoices_html(q, key):
    """PK picture choices: a letter circle beside each picture box, one per line (option 5)."""
    import svg as _svg
    M = sys.modules['defs.' + q['def_module']]; ns = dict(vars(M)); ns.setdefault('svg', _svg)
    o = ''.join(f'<div class="o{" right" if key and c == q["answer"] else ""}">'
                f'<div class="pbox">{eval(e, ns)}</div></div>' for i, (c, e) in enumerate(zip(q['choices'], q['render']['picchoices'])))
    return f'<div class="pch">{o}</div>'


INPLACE = re.compile(r'^Circle the (bigger|smaller|greater|row|set|number|word|warmer|colder)\b')


def inplace_html(q, key):
    """the choices ARE the question (Tim, 4 Dec): big, centered, side by side on one line, circled in place, no letters."""
    strip = lambda c: re.sub(r'^\s*[A-Ea-e][:)]\s*', '', c)
    small = ' sm' if max(len(strip(c)) for c in q['choices']) > 4 else ''
    o = ''.join(f'<span class="ip{small}{" right" if key and c == q["answer"] else ""}">{H.escape(strip(c))}</span>' for c in q['choices'])
    return f'<div class="inpl">{o}</div>'


def work_for(q, grade, key):
    r = q.get('render') or {}
    if q['kind'] == 'choice' and not r.get('picchoices') and not r.get('incircle') and not r.get('work') and INPLACE.match(q['prompt']):
        return inplace_html(q, key)
    if r.get('picchoices'):
        return picchoices_html(q, key)
    if r.get('incircle'):
        return f'<div class="knote">Answer: {H.escape(q["answer"])} (circled in the picture)</div>' if key else ''
    if q['kind'] == 'choice':
        return choices_html(q, key)
    if r.get('work'):                     # a sentence frame from the strand item (e.g. 63 □ 36): keep it
        return None
    return digits_html(q['answer'], grade, key)


def build(t, L, d, key=False):
    g = t['grade']; G_ = SCALE[g] if g in SCALE else 'Grade 3'
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    post = t.get('mode') == 'post'
    kind = ('Unit post-assessment' if post else 'Unit pre-assessment') if t['kind'] == 'unit' else 'Intervention rung pre-assessment'
    part1 = 'Readiness checks' if t['label'] == 'RC' else 'Preskills'
    title = (f'{H.escape(t["name"])}: unit assessment' if post else
             f'{H.escape(t["name"])}: {part1}' + (' and unit questions' if t.get('core') else ''))
    chip = f'<span class="gchip" style="background:{RT.GRADE_COLOR[g]}">{SCALE[g]}</span>'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{TEAL}">{chip}{title}{" · ANSWER KEY" if key else ""}'
            f'<small>{kind} · ' + (f'{len(t["core"])} questions' if post else f'Part 1: {part1}' + (', Part 2: unit questions · about 10 minutes' if t.get('core') else '')) + f' · {t["target"]} · Awsaj Academy</small></div>')
    foot = f'<span>{kind} · {H.escape(t["name"])} · {"pilot" if post else part1 + " (pilot)"} · Awsaj Academy</span>'
    blocks = []

    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = ST._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    sc = ''.join(f'<span class="sc"><b>{t["label"]}{i + 1}</b> <span class="sbox"></span>/ 2</span>' for i in range(len(t['preskills'])))
    if t.get('core'): sc += f'<span class="sc"><b>Unit</b> <span class="sbox"></span>/ {len(t["core"])}</span>'
    blk(f'<div class="scorestrip">{sc}<span class="ra">Read every question aloud. Point, say or write.</span></div>')
    # "For the teacher" box (Tim, 4 Dec): on the paper (small) and the key (larger), his decision rules word for word,
    # with the review lesson named for each PS
    if t['preskills']:
        lab = t['label']
        names = ' '.join(f'<b>{lab}{i + 1}:</b> review lesson "{H.escape(L[r["preskill"]]["title"])}".' for i, r in enumerate(t['preskills']))
        unit = f' <b>Unit:</b> {H.escape(d["unit_line"])}' if t.get('core') else ''
        blk(f'<div class="forteacher{" big" if key else ""}"><b>For the teacher.</b> For each {lab}: {H.escape(d["ps_rule"])}<br>{names}{unit}</div>')
    allits, n = [], 0
    for i, row in enumerate(t['preskills']):
        p = L[row['preskill']]
        cells = []
        for q in p['questions']:
            it = dict(q, grade=p['grade'])
            ti = ST.to_test_item(it, n)
            w = work_for(q, g, key)
            if w is not None: ti['work'] = w; ti['_own'] = True
            if g in ('PK', 'K') and not (q.get('render') or {}).get('picchoices'):
                ti['wide'] = False; ti['svg'] = (ti.get('svg') or '').replace(' data-wide="1"', '')   # 2 cards a row
            if (q.get('render') or {}).get('picchoices'): ti['wide'] = True
            if (q.get('render') or {}).get('half'): ti['wide'] = False; ti['svg'] = (ti.get('svg') or '').replace(' data-wide="1"', '')
            cells.append(RT.item_cell(ti, n + 1, n, key, ' · '.join(q['ccss']) if key else '')); allits.append(ti); n += 1
        rs = RT.rows_of(cells, G_)
        if key and not all(x.get('_own') for x in allits): rs = [RT.fill_block(x, allits) for x in rs]
        hint = f'from {SCALE[p["grade"]]} · review lesson: {H.escape(p["title"])}' if key else '2 questions'
        bar = f'<div class="bar sec-pre">{t["label"]}{i + 1}: {H.escape(p["title"])}<span class="hint">{hint}</span></div>'
        dec = ''
        if key:
            dec = ''
        blk(bar + dec + rs[0], grow=True)   # cards grow only into room left at the end of a page (work room), never past it
        for x in rs[1:]: blk(x, grow=True)
    core = t.get('core') or []
    if core:
        bar = (f'<div class="bar sec-core">{"Unit questions" if post else f"Part 2: {len(core)} unit questions"}<span class="hint">'
               f'{"one per key idea" if key else "Try your best. It is OK not to know yet."}</span></div>')
        dec = ''
        if key and not post:
            dec = f'<div class="decide">{H.escape(d["unit_line"])}</div>'     # decision 7, word for word
        REG = {} if all(c.get('lesson') for c in core) else core_items(t['target'])
        cells = []
        for j, c in enumerate(core):
            if c.get('lesson'):                   # G4.NBT.5: straight from its lesson problem (decision 3)
                LP = next(x for x in sys.modules['lessons'].LESSONS if x['id'] == c['lesson'])[c['sec']][c['i']]
                it = dict(prompt=LP.get('prompt', ''), svg=LP.get('svg'), work=LP.get('work') or '', wide=LP.get('wide'),
                          answer=c['answer'], answer_full=LP.get('a'), ccss=[], choices=[])
                if '<span class="ch' in it['work']:
                    it['choices'] = [re.sub('<[^>]+>', '', x) for x in re.findall(r'<span class="ch[^"]*">(.*?)</span>', it['work'])]
                    it['answer'] = next((x for x in it['choices'] if x.split(':')[0].strip() == str(LP.get('a', '')).split(':')[0].strip()), it['choices'][-1])
            else:
                it = REG.get(c['id'])
            if not it: continue
            ti = dict(prompt=it['prompt'], svg=it.get('svg'), work=it.get('work') or '', wide=it.get('wide'), calc=it.get('calc'), h=it.get('h'))
            if c.get('split'):                    # decision 5: the one-idea part of a 2-part question
                ti['prompt'] = H.escape(c['split']['prompt'])
                ti['work'] = digits_html(c['answer'], g, key) if c['split']['work'] == 'digits' else ''
            parts = c['parts'] if c.get('parts') else [x.strip() for x in str(c['answer']).split(';')]
            w = ti['work']
            nb = len(BOX.findall(w))
            if nb and len(parts) != nb and len(re.split(r',\s+', str(c['answer']))) == nb:
                parts = [x.strip() for x in re.split(r',\s+', str(c['answer']))]
            assert not nb or len(parts) == nb, (c['id'], nb, parts)   # every answer box gets its own answer part
            if BOX.search(w):
                ti['work'] = boxes_in_work(w, parts, g, key)
            elif it.get('choices') and '<span class="ch' in w:
                qd = dict(choices=it['choices'], answer=it['answer'], prompt=re.sub('<[^>]+>', '', it['prompt']), kind='choice')
                ti['work'] = inplace_html(qd, key) if INPLACE.match(qd['prompt']) else choices_html(qd, key)
            elif c.get('split'):
                pass
            elif not w and c['kind'] == 'number' and it.get('form_how') != 'paper' and not ('data-write' in (ti['svg'] or '')):
                ti['work'] = digits_html(c['answer'], g, key)
            if key:
                ti['work'] += (f'<div class="knote">Answer: {H.escape(it.get("answer_full") or c["answer"])} · key idea: {H.escape(c["key_idea"])}</div>')
            cells.append(RT.item_cell(ti, n + 1, n, False, ' · '.join(it.get('ccss') or []) if key else '')); n += 1
        rs = RT.rows_of(cells, G_)
        blk(bar + dec + rs[0], grow=True)     # the unit questions share the room left on the page evenly
        for x in rs[1:]: blk(x, grow=True)
    if key:
        T_ = d['teacher']
        li = lambda xs: ''.join(f'<li>{H.escape(x)}</li>' for x in xs)
        routine = [x for x in T_['routine'] if not (post and 'Part' in x)] + (['Read each question aloud. One question at a time.'] if post else [])
        blk(f'<div class="tw"><h3>Teacher wording: how to give {"the unit assessment" if post else "the short pre-assessment"}</h3>'
            f'<p><b>Launch</b></p><ul>{li(["Say: \"This shows what you learned in this unit. Try your best.\"", T_["launch"][1]] if post else T_["launch"])}</ul><p><b>Routine</b></p><ul>{li(routine)}</ul>'
            f'<p><b>Point, say or write.</b> {H.escape(T_["access"])}</p><p><b>Recording.</b> {H.escape(T_["recording"])}</p></div>')
        rows = []
        k = 0
        for row in t['preskills']:
            for q in L[row['preskill']]['questions']:
                k += 1
                rows.append(f'<tr><td>{k}</td><td>{H.escape(q["read_aloud"])}</td><td>{H.escape(q["no_writing"])}</td>'
                            f'<td>{H.escape(q["if_stuck"])}</td><td>{H.escape(", ".join(q["accept"]))}</td></tr>')
        for c in core:
            k += 1
            rows.append(f'<tr><td>{k}</td><td>{H.escape(c.get("read_aloud") or c["prompt"])}</td><td>Say it, or point or show it; the adult writes it.</td>'
                        f'<td>Read it again. Do not teach now. Record what the student does (key idea: {H.escape(c["key_idea"])}).</td>'
                        f'<td>{H.escape(c["answer"])}</td></tr>')
        blk('<div class="tw"><table class="twt"><tr><th>#</th><th>Say (read aloud)</th><th>No-writing way</th><th>If stuck, say or show</th>'
            '<th>Counts as right</th></tr>' + ''.join(rows) + '</table></div>')
        nxt = (['Record the score. Compare it with the unit questions on the pre-assessment: that is the growth (IEP goals).',
                'Reteach any key idea most students missed.'] if post else T_['next'])
        go = 'Go over the answers with the class: "Show me how you know." Use the number line.' if post else T_['going_over']
        blk(f'<div class="tw"><p><b>Going over answers.</b> {H.escape(go)}</p><p><b>What to do next</b></p><ul>{li(nxt)}</ul></div>')
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + ST.CSS4 + CSS
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{style}</style></head>'
            f'<body class="fillg {R2.GRADE_SCALE[G_]}"><template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(blocks)}</div><script>{PAGINATE}</script></body></html>')


def paper_json(t, L, d):
    """the short pre-assessment in the paper player's generic shape (branch assessment-player,
    handoff/assessment-player/PAPER_ITEM_FORMAT.md, "awsaj-paper/1"): one item per question; key-only fields
    (answer, accept, mistakes, picture_alt) are marked by that spec, the player keeps them out of the student view."""
    T_ = d['teacher']; lab = t['label']; n = 0; secs = []
    nboxes = lambda a: sum(ch.isdigit() for ch in str(a)) + (1 if str(a)[:1] in '−-' else 0)
    for i, row in enumerate(t['preskills']):
        p = L[row['preskill']]; items = []
        for q in p['questions']:
            n += 1
            it = dict(id=q['id'], n=n, prompt=q['prompt'], svg=ST.picture(dict(q, grade=p['grade'])) or None, kind=(
                      'circle' if q['kind'] == 'choice' and INPLACE.match(q['prompt']) else q['kind']), choices=q['choices'],
                      read_aloud=f'Say: "{q["read_aloud"]}" Point to the picture.', ccss=q['ccss'],
                      source_lesson=dict(title=p['title'], url=f'/lessons/{p["review_lesson"]}/', problem='review lesson'),
                      teacher=dict(if_stuck=q['if_stuck']), nowrite=dict(mode='point' if q['kind'] == 'choice' else 'say', prompt=q['no_writing']),
                      picture_alt=q['picture'], answer=q['answer'], accept=q['accept'])
            if q['kind'] == 'number': it['boxes'] = nboxes(q['answer'])
            if q.get('mistakes'): it['mistakes'] = q['mistakes']
            items.append(it)
        secs.append(dict(title=f'{lab}{i + 1}: {p["title"]}', color=TEAL, review_lesson=p['review_lesson'], items=items))
    core = []
    for c in t.get('core') or []:
        n += 1
        core.append(dict(id=c['id'], n=n, prompt=c['prompt'], kind=c['kind'], read_aloud=c.get('read_aloud') or f'Say: "{c["prompt"]}"',
                         source_lesson=c.get('source_lesson'), key_idea=c.get('key_idea'), answer=c['answer'], accept=c.get('accept') or [c['answer']],
                         **({'boxes': nboxes(c['answer'])} if c['kind'] == 'number' else {})))
    if core: secs.append(dict(title='Unit questions', color='#1f5fa8', items=core))
    folder = f'lessons/tests/preskills-pilot/{slug_of(t["target"])}/'
    return {'format': 'awsaj-paper/1',
            'paper': dict(kind='pre-assessment', title=f'{t["name"]}: short pre-assessment', grade=t['grade'],
                          subtitle=f'{"Readiness checks" if lab == "RC" else "Preskills"} and unit questions', minutes=10,
                          html=folder + 'preskills.html', key_html=folder + 'preskills-key.html',
                          for_the_teacher=dict(rule=d['ps_rule'], unit_line=d['unit_line'],
                                               review_lessons={f'{lab}{i + 1}': L[r['preskill']]['title'] for i, r in enumerate(t['preskills'])}),
                          teacher=dict(launch=T_['launch'], routine=T_['routine'], access=T_['access'], going_over=T_['going_over'], next=T_['next'])),
            'sections': secs}


def main(argv):
    with contextlib.redirect_stderr(io.StringIO()):
        import lessons  # noqa: F401  (loads every def module, so each picture helper can be called)
    d, L, T = load()
    for tid in argv or ['G2.NBT.1']:
        t = T[tid]
        out = os.path.join(OUT, slug_of(tid)); os.makedirs(out, exist_ok=True)
        for key in (False, True):
            f = os.path.join(out, 'preskills-key.html' if key else 'preskills.html')
            open(f, 'w', encoding='utf-8').write(build(t, L, d, key))
            print('wrote', os.path.relpath(f, ROOT))
            if not key:
                json.dump(paper_json(t, L, d), open(os.path.join(out, 'paper.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            if t.get('post'):                     # G4.NBT.5 (decision 3): its full unit assessment, the post-assessment
                tp = dict(t, mode='post', preskills=[], core=t['post'])
                f = os.path.join(out, 'post-key.html' if key else 'post.html')
                open(f, 'w', encoding='utf-8').write(build(tp, L, d, key))
                print('wrote', os.path.relpath(f, ROOT))


if __name__ == '__main__':
    main(sys.argv[1:])
