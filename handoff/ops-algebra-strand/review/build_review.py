"""Review sheet for Tim: the 30 new Operations and Algebra strand placement items and the 2 Multiplication and Division
replacements (handoff/ops-algebra-strand/strand_items_review.json), one printable page per level, each item drawn as
students see it (the source lesson's own picture helper, with the item's numbers) and its answer in red, numbered so
Tim can mark changes. Blank items and keys only: no student data.

    python3 handoff/ops-algebra-strand/review/build_review.py      # writes review.html, review.pdf, page-<level>.png

PNG pages need Playwright (Chromium); the PDF needs WeasyPrint.
"""
import html as H, importlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
KIT = os.path.join(ROOT, 'lessons', '_kit')
sys.path.insert(0, KIT)
os.chdir(KIT)

# item -> (def module, picture expression evaluated in that module): the source lesson's own call, new numbers only
PIC = {
    'PK A1': ('pk_deepen_understanding', 'boat(4, W=300, H=170)'),
    'PK A2': ('pk_patterns_and_relationships', '_rods([[4], [1, 1, 1, 1]], u=80)'),
    'PK A3': ('pk_patterns_and_relationships', 'rods([[5], [3]], u=64, offsets=[0, 0])'),
    'PK B1': ('pk_deepen_understanding', 'boat(5, W=300, H=170)'),
    'PK B2': ('pk_patterns_and_relationships', '_rods([[6], [2, 2, 2]], u=64)'),
    'PK B3': ('pk_patterns_and_relationships', 'rods([[3], [6]], u=64, offsets=[0, 0])'),
    'G2 A1': ('g2_one_step_bar_models', 'bm("?", [12, 6], W=320, h=64)'),
    'G2 A2': ('g2_one_step_bar_models', 'cmp("Leo", 34, "Mia", 51, diff="?")'),
    'G2 B1': ('g2_one_step_bar_models', 'bm(17, [8, "?"], W=320, h=64)'),
    'G2 B2': ('g2_one_step_bar_models', 'bm(63, [27, "?"], W=320, h=64)'),
    'G3 A2': ('g3_patterns_on_the_multiplication_table', 'mchart(rows=range(1, 6), cols=range(1, 7), cell=44, blanks={(4, 4)}, shade=col_shade(4, range(1, 6), "#fff6c9"))'),
    'G3 A3': ('g3_two_step_word_problems_four_operations', 'bar([(19, "n"), (5, "5", G)], whole="4 × 6", w=230, h=60)'),
    'G3 B2': ('g3_patterns_on_the_multiplication_table', 'mchart(rows=range(1, 6), cols=range(1, 7), cell=44, blanks={(3, 6)}, shade=col_shade(6, range(1, 6), "#fff6c9"))'),
    'G3 B3': ('g3_two_step_word_problems_four_operations', 'bar([(12, "12"), (12, "12"), (12, "12"), (14, "n", G)], whole="QR 50", w=340, h=62, below=[(0, 2, "QR 36")])'),
    'G4 A1': ('g3_find_the_rule_in_an_input_output_table', 'IO([2, 4, 6, 8], [7, 9, 11, None], rule="add 5")'),
    'G4 A2': ('g4_follow_rule_extend_number_pattern', 'T(["7", "11", "15", "19", None], rule="+ 4", cw=72)'),
    'G4 A3': ('g4_divide_interpret_remainder', 'row(groups(29, 4, r=11), one_card("up"), gap=40)'),
    'G4 B1': ('g3_find_the_rule_in_an_input_output_table', 'IO([10, 9, 8, 7], [8, 7, 6, None])'),
    'G4 B2': ('g4_follow_rule_extend_number_pattern', 'T(["80", "74", "68", "62", None], rule="− 6", cw=72)'),
    'G4 B3': ('g4_divide_interpret_remainder', 'col(groups(45, 6, r=9), one_card("drop"), gap=10)'),
    'G5 A1': ('g5_order_of_operations', 'expr("4 + 6 × 3", steps=True)'),
    'G5 A2': ('g5_write_interpret_expressions', 'chunks_v("add 6 and 4", "multiply by 3")'),
    'G5 A3': ('g5_generate_two_sequences', 'T([("Add 2", [0, 2, 4, 6, 8]), ("Add 6", [0, 6, 12, 18, None])])'),
    'G5 B1': ('g5_evaluate_expressions_brackets', 'LAD("3 × [2 + (9 − 4)]")'),
    'G5 B2': ('g5_write_interpret_expressions', 'chunks_v("subtract 3 from 10", "multiply by 4")'),
    'G5 B3': ('g5_generate_two_sequences', 'T([("Add 1", [0, 1, 2, 3, 4, 5]), ("Add 4", [0, 4, 8, 12, 16, None])])'),
    'MD G3 A3': ('g3_multiply_by_10', 'vcol("40", "8", heads="HTO")'),
    'MD G3 B3': ('g3_multiply_by_10', 'vcol("70", "6", heads="HTO")'),
}
LEVEL = {'PK': 'PK4', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}

CSS = """
@page { size: A4 landscape; margin: 10mm; }
* { box-sizing: border-box; }
body { font-family: Lexend, Arial, sans-serif; color: #111; margin: 0; }
.page { page-break-after: always; break-after: page; padding: 4mm; }
.page:last-child { page-break-after: auto; break-after: auto; }
h1 { font-size: 17pt; margin: 0 0 1mm; }
.sub { font-size: 9pt; color: #444; margin: 0 0 3mm; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }
.cell { border: 1.2px solid #999; border-radius: 3mm; padding: 2.5mm 3mm; break-inside: avoid; display: flex; flex-direction: column; gap: 1.5mm; }
.num { font: 700 12pt Lexend, Arial; }
.num .tag { font: 600 8pt Arial; color: #555; margin-left: 2mm; }
.prompt { font-size: 12.5pt; line-height: 1.3; }
.pic { text-align: center; }
.pic svg { max-width: 100%; max-height: 52mm; height: auto; }
.nopic { font-size: 8.5pt; color: #777; font-style: italic; }
.ans { color: #C62828; font-weight: 700; font-size: 12pt; }
.ch { display: inline-block; border: 1.2px solid #777; border-radius: 2mm; padding: 0.5mm 2.5mm; margin-right: 2mm; font-size: 11pt; }
.ch.right { border: 2px solid #C62828; color: #C62828; font-weight: 700; }
.meta { font-size: 8pt; color: #555; }
.mark { font-size: 8pt; color: #333; border-top: 1px dashed #bbb; padding-top: 1mm; }
"""


def picture(key):
    if key not in PIC: return None
    mod, ex = PIC[key]
    import lessons  # noqa: F401  (loads every def module in order, as render_strand_test.py does)
    M = sys.modules.get('defs.' + mod) or importlib.import_module('defs.' + mod)
    import svg as _svg
    ns = dict(vars(M)); ns.setdefault('svg', _svg)
    out = eval(ex, ns)
    return out if isinstance(out, str) else str(out)


def cell(key, r):
    grade, form, n, unit, ccss, prompt, ans, accept, kind, choices = r[:10]
    try:
        pic = picture(key)
        pic_html = f'<div class="pic">{pic}</div>' if pic else '<div class="nopic">No picture (the lesson shows this kind of problem in words only)</div>'
    except Exception as e:   # the review sheet still shows the item; the error is printed for the builder
        print(f'picture {key}: {e!r}')
        pic_html = f'<div class="nopic">Picture to check: {H.escape(r[10])}</div>'
    chs = [c.strip() for c in choices.split(';') if c.strip()]
    ch_html = ('<div>' + ''.join(f'<span class="ch{" right" if c == ans else ""}">{H.escape(c)}</span>' for c in chs) + '</div>') if chs else ''
    return (f'<div class="cell"><div class="num">{H.escape(key)}<span class="tag">Form {form} · item {n} · {H.escape(ccss)} · {H.escape(unit)}</span></div>'
            f'<div class="prompt">{H.escape(prompt)}</div>{pic_html}{ch_html}'
            f'<div class="ans">Answer: {H.escape(ans)}</div>'
            f'<div class="meta">Also accepted: {H.escape(accept)}<br>From: {H.escape(r[13])}</div>'
            f'<div class="mark">OK ☐ &nbsp; Change: ________________________________</div></div>')


def main():
    d = json.load(open(os.path.join(HERE, '..', 'strand_items_review.json'), encoding='utf-8'))
    pages = []
    rows = d['tabs']['Operations and Algebra']
    for g in ['PK', 'G2', 'G3', 'G4', 'G5']:
        its = [r for r in rows if r[0] == g]
        its.sort(key=lambda r: (r[1], int(r[2])))
        cells = [cell(f'{g} {r[1]}{r[2]}', r) for r in its]
        # Form A on the left, Form B on the right, item by item
        A = [c for r, c in zip(its, cells) if r[1] == 'A']; B = [c for r, c in zip(its, cells) if r[1] == 'B']
        grid = ''.join(a + b for a, b in zip(A, B))
        pages.append((g, f'<section class="page"><h1>Operations and Algebra · {LEVEL[g]} · strand placement items</h1>'
                         f'<p class="sub">Draft for review (4 Dec). Form A left, Form B right. Answers in red. Tick OK or write the change.</p>'
                         f'<div class="grid">{grid}</div></section>'))
    rep = d['tabs']['Multiplication and Division (2 replacements)']
    grid = ''.join(cell(f'MD G3 {r[1]}{r[2]}', r) for r in rep)
    pages.append(('MD', '<section class="page"><h1>Multiplication and Division · Grade 3 · 2 replacement items</h1>'
                        '<p class="sub">Replace G3 A3 and B3 (Two-step word problems moved to Operations and Algebra). Answers in red.</p>'
                        f'<div class="grid">{grid}</div></section>'))
    head = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Operations and Algebra items: review</title><style>{CSS}</style></head><body>'
    open(os.path.join(HERE, 'review.html'), 'w', encoding='utf-8').write(head + ''.join(p for _, p in pages) + '</body></html>')
    for g, p in pages:
        open(os.path.join(HERE, f'page-{g}.html'), 'w', encoding='utf-8').write(head + p + '</body></html>')
    from weasyprint import HTML
    HTML(os.path.join(HERE, 'review.html')).write_pdf(os.path.join(HERE, 'review.pdf'))
    print('review.html, review.pdf written;', len(pages), 'pages')


if __name__ == '__main__':
    main()
