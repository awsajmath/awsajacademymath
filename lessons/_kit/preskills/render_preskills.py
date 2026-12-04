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
.decide { font: 10pt Andika, sans-serif; color: #c62828; border: 1.2px dashed #c62828; border-radius: 2mm; padding: 1mm 3mm; margin: 1mm 0 2mm; }
.psintro { font: 10.5pt Andika, sans-serif; color: #333; border: 1.2px solid #9aa3ad; border-radius: 2mm; padding: 1.2mm 3mm; }
"""


def slug_of(t):
    return t.replace('RUNG.counting-place-value.', 'rung-').replace('.', '-').lower()


def load():
    d = json.load(open(DATA, encoding='utf-8'))
    return d, {p['id']: p for p in d['preskills']}, {t['target']: t for t in d['targets']}


def build(t, L, d, key=False):
    g = t['grade']; G_ = SCALE[g] if g in SCALE else 'Grade 3'
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    kind = 'Unit pre-assessment' if t['kind'] == 'unit' else 'Intervention rung pre-assessment'
    title = f'{H.escape(t["name"])}: Preskills'
    chip = f'<span class="gchip" style="background:{RT.GRADE_COLOR[g]}">{SCALE[g]}</span>'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{TEAL}">{chip}{title}{" · ANSWER KEY" if key else ""}'
            f'<small>{kind} · Part 1: Preskills · {t["target"]} · Awsaj Academy</small></div>')
    foot = f'<span>{kind} · {H.escape(t["name"])} · Preskills (pilot) · Awsaj Academy</span>'
    blocks = []

    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = ST._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    sc = ''.join(f'<span class="sc"><b>{i + 1}</b> <span class="sbox"></span>/ 2</span>' for i in range(len(t['preskills'])))
    blk(f'<div class="scorestrip">{sc}<span class="ra">Read every question aloud. Point, say or write.</span></div>')
    allits, n = [], 0
    for i, row in enumerate(t['preskills']):
        p = L[row['preskill']]
        cells = []
        for q in p['questions']:
            it = dict(q, grade=p['grade'])
            ti = ST.to_test_item(it, n)
            cells.append(RT.item_cell(ti, n + 1, n, key, ' · '.join(q['ccss']) if key else '')); allits.append(ti); n += 1
        rs = RT.rows_of(cells, G_)
        if key: rs = [RT.fill_block(x, allits) for x in rs]
        hint = f'from {SCALE[p["grade"]]}' if key else '2 questions'
        bar = f'<div class="bar sec-pre">Preskill {i + 1}: {H.escape(p["title"])}<span class="hint">{hint}</span></div>'
        dec = ''
        if key:
            dec = (f'<div class="decide">Missed 1 or 2: teach review lesson <b>{H.escape(p["title"])}</b> '
                   f'({p["review_lesson"]}) before the unit. Needed for: '
                   f'{H.escape(", ".join(x["title"] for x in row["needed_by"]) or "(chosen by hand, see the report)")}.</div>')
        blk(bar + dec + rs[0], grow=True)
        for x in rs[1:]: blk(x, grow=True)
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + ST.CSS4 + CSS
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{style}</style></head>'
            f'<body class="fillg {R2.GRADE_SCALE[G_]}"><template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(blocks)}</div><script>{R2.PAGINATE_JS}</script></body></html>')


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


if __name__ == '__main__':
    main(sys.argv[1:])
