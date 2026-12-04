"""Build choice-layout mockups into handoff/mockups/stacking/ (one self-contained HTML per option)."""
import re, pathlib
ROOT = pathlib.Path('/home/user/awsajacademymath')
OUT = ROOT / 'handoff/mockups/stacking'
src = (ROOT / 'lessons/g5-multiply-by-10-100-and-1000/sheet.html').read_text()
head = src[:src.index('</head>')]
# keep the sheet's own CSS and fonts; drop the grey screen page background rule
head = head.replace('@media screen { body { background: #888; }', '@media screen { body { background: #fff; }')

G5 = [  # the real Check problems (5.NBT.A.2, WRM Y6 Spring Block 3 Step 5)
    ('32 × 100 = ? Circle.', ['320', '3,200', '32,000'], 'Fill in one bubble.'),
    ('What is the <b>4</b> worth in 2.41?', ['4', '0.4', '0.04'], 'Fill in one bubble.'),
    ('3 is how many times the size of 0.3? Circle.', ['10', '100', '1,000'], 'Fill in one bubble.'),
]

STAR = '<polygon points="{}" fill="#f2c300" stroke="#222" stroke-width="1.8"/>'
BASE = [(29.0, 5.2), (35.2, 20.5), (51.6, 21.7), (39.0, 32.2), (43.0, 48.2), (29.0, 39.5), (15.0, 48.2), (19.0, 32.2), (6.4, 21.7), (22.8, 20.5)]
def stars(n):
    w = 62 * n - 4
    ps = ''.join(STAR.format(' '.join(f'{x + 62 * i:.1f},{y:.1f}' for x, y in BASE)) for i in range(n))
    return f'<svg class="pic" viewBox="0 0 {w} 54" xmlns="http://www.w3.org/2000/svg">{ps}</svg>'
PK = ('Circle the set with more.', [stars(4), stars(1)], 'Fill in the bubble.')

COMMON = r'''
<style>
body { background: #fff; padding: 8mm; }
.mock { width: 710.56px; }
.cap { font-family: Lexend, sans-serif; font-size: 11pt; color: #1f4e8c; margin: 0 0 1mm; }
.cap small { display: block; font-family: Andika; font-size: 10pt; color: #555; font-weight: 400; margin-top: .5mm; }
.mrow { display: flex; gap: 3mm; margin-top: 2.2mm; }
.mrow > .cell { flex: none; width: calc((100% - 6mm) / 3); height: 312px; display: flex; flex-direction: column; padding: 2mm 2.5mm; }
.mrow > .cell .qtxt { font-size: 12.5pt; margin: 1mm 0 0; min-height: 3.3em; }
.pkrow > .cell .qtxt { min-height: 0; }
.pkrow > .cell { width: 350px; height: 275px; padding: 9mm 2.5mm 1.5mm; position: relative; }
.pkrow > .cell .num { position: absolute; left: 2.5mm; top: 2mm; }
.pkrow > .cell .qtxt { font-size: 21px; margin: 0; }
.pkrow .dtag { position: absolute; right: 2.5mm; top: 2mm; }
.opts { flex: 1 1 auto; display: flex; min-height: 0; }
.L { font-family: Lexend, sans-serif; font-weight: 700; }
svg.pic { display: block; width: 100%; height: auto; }
</style>
'''

def page(title, cap, css, body_g5, body_pk, js='', hint='', pkhint='Do 1 and 2. Then try 3 and 4.'):
    return (head + f'<title>{title}</title>' + COMMON + '<style>' + css + '</style></head><body class="fillg g5">'
            f'<div class="mock"><p class="cap">{cap}</p>'
            f'<div class="bar sec-check">Check: what do I already know?{hint}</div>'
            f'<div class="mrow">{body_g5}</div>'
            '<p class="cap" style="margin-top:6mm">Same layout on a PK4 picture problem (PK4 sheet card size)</p>'
            f'<div class="bar sec-warmup">Warm-up<span class="hint">{pkhint}</span></div>'
            f'<div class="mrow pkrow">{body_pk}</div></div>'
            f'<script>{js}</script></body></html>')

def cells(render, pk_render):
    g5 = ''.join(f'<div class="cell"><span class="num">{i + 1}</span><div class="qtxt">{q}</div>{render(ch, i)}</div>'
                 for i, (q, ch, _) in enumerate(G5))
    pk = (f'<div class="cell" style="--ah:22mm"><span class="num">3</span><span class="dtag">Compare amounts</span>'
          f'<div class="qtxt">{PK[0]}</div>{pk_render(PK[1])}</div>')
    return g5, pk

AB = 'ABCD'
# shrink every choice in a group to one font size so the longest one fits its box
FIT = r'''
document.fonts.ready.then(() => {
  document.querySelectorAll('[data-fit]').forEach(g => {
    const items = [...g.querySelectorAll('.v')];
    let fs = parseFloat(g.dataset.fit);
    const over = () => items.some(v => v.scrollWidth > v.clientWidth + 0.5);
    items.forEach(v => v.style.fontSize = fs + 'px');
    while (over() && fs > 12) { fs -= 0.5; items.forEach(v => v.style.fontSize = fs + 'px'); }
  });
});
'''

# ---------- option 1: one row of lettered pills, letter tab on the top edge ----------
css1 = r'''
.opts { align-items: center; gap: 2mm; padding-top: 3mm; }
.pill { flex: 1 1 0; min-width: 0; position: relative; border: 1.4px solid #9aa3ad; border-radius: 3mm;
  height: 15mm; display: flex; align-items: center; justify-content: center; padding: 0 1.2mm; }
.pill .L { position: absolute; top: -3.1mm; left: 50%; transform: translateX(-50%); background: #fff; color: #1f4e8c;
  font-size: 10pt; line-height: 5mm; padding: 0 1.2mm; }
.pill .v { display: block; width: 100%; text-align: center; white-space: nowrap; overflow: hidden; line-height: 1.2; }
.pkrow .opts { gap: 3mm; align-items: center; padding: 4mm 0 2mm; }
.pkrow .pill { height: auto; padding: 4mm 2.5mm 3mm; border-color: #777; border-width: 2.4px; }
.pkrow .pill .L { font-size: 13pt; top: -3.6mm; }
'''
def r1(ch, i):
    return '<div class="opts" data-fit="26.67">' + ''.join(
        f'<div class="pill"><span class="L">{AB[k]}</span><span class="v">{c}</span></div>' for k, c in enumerate(ch)) + '</div>'
def p1(ch):
    return '<div class="opts">' + ''.join(
        f'<div class="pill" style="flex:{[4.6, 1][k]} 1 0"><span class="L">{AB[k]}</span>{c}</div>' for k, c in enumerate(ch)) + '</div>'
g, p = cells(r1, p1)
(OUT / 'option-1.html').write_text(page('Choices option 1', 'Option 1: one row of lettered choice boxes<small>All choices side by side, same width. The letter sits on the top edge. Numbers shrink together to fit the longest one.</small>', css1, g, p, FIT))

# ---------- option 2: two-column lettered grid ----------
css2 = r'''
.opts { display: grid; grid-template-columns: 1fr 1fr; grid-auto-rows: 15mm; gap: 2.5mm; align-content: center; }
.gbox { display: flex; align-items: center; border: 1.4px solid #9aa3ad; border-radius: 3mm; padding: 0 1.5mm 0 0; min-width: 0; overflow: hidden; }
.gbox .L { flex: none; align-self: stretch; width: 7mm; display: flex; align-items: center; justify-content: center;
  background: #e8f0fa; color: #1f4e8c; font-size: 11pt; border-right: 1.4px solid #9aa3ad; margin-right: 1mm; }
.gbox .v { flex: 1 1 auto; min-width: 0; text-align: center; white-space: nowrap; overflow: hidden; line-height: 1.2; }
.pkrow .opts { grid-template-columns: 1fr; grid-auto-rows: auto; gap: 3mm; padding: 3mm 0 1mm; }
.pkrow .gbox { border: 2.4px solid #777; padding: 2.5mm 3mm 2.5mm 0; }
.pkrow .gbox .L { width: 10mm; font-size: 14pt; border-right-width: 2.4px; border-right-color: #777; margin-right: 3mm; }
.pkrow .gbox .pw { flex: 1 1 auto; } .pkrow .gbox .pw.one svg { width: 21%; }
'''
def r2(ch, i):
    return '<div class="opts" data-fit="26.67">' + ''.join(
        f'<div class="gbox"><span class="L">{AB[k]}</span><span class="v">{c}</span></div>' for k, c in enumerate(ch)) + '</div>'
def p2(ch):
    return '<div class="opts">' + ''.join(
        f'<div class="gbox"><span class="L">{AB[k]}</span><div class="pw{" one" if k else ""}">{c}</div></div>' for k, c in enumerate(ch)) + '</div>'
g, p = cells(r2, p2)
(OUT / 'option-2.html').write_text(page('Choices option 2', 'Option 2: two-column lettered grid<small>Choices fill a grid left to right: A B on top, C under A. Nothing is centered or offset, so a third choice lines up under the first.</small>', css2, g, p, FIT))

# ---------- option 3: aligned lettered list (one column, equal widths) ----------
css3 = r'''
.opts { flex-direction: column; justify-content: center; gap: 2.2mm; }
.lrow { display: flex; align-items: center; gap: 2.5mm; }
.lrow .L { flex: none; width: 7.5mm; height: 7.5mm; border-radius: 50%; border: 1.6px solid #1f4e8c; color: #1f4e8c;
  display: flex; align-items: center; justify-content: center; font-size: 11pt; }
.lrow .v { flex: 1 1 auto; height: 13mm; border: 1.4px solid #9aa3ad; border-radius: 3mm; display: flex; align-items: center;
  padding-left: 4mm; font-size: 20pt; white-space: nowrap; }
.pkrow .opts { gap: 3mm; padding: 2mm 0 1mm; }
.pkrow .lrow .L { width: 10mm; height: 10mm; font-size: 14pt; border-width: 2px; }
.pkrow .lrow .v { height: auto; padding: 3mm; border: 2.4px solid #777; }
.pkrow .lrow .v svg.pic.one { width: 21%; }
'''
def r3(ch, i):
    return '<div class="opts">' + ''.join(
        f'<div class="lrow"><span class="L">{AB[k]}</span><span class="v">{c}</span></div>' for k, c in enumerate(ch)) + '</div>'
def p3(ch):
    return '<div class="opts">' + ''.join(
        f'<div class="lrow"><span class="L">{AB[k]}</span><span class="v">{c.replace("class=\"pic\"", "class=\"pic one\"") if k else c}</span></div>' for k, c in enumerate(ch)) + '</div>'
g, p = cells(r3, p3)
(OUT / 'option-3.html').write_text(page('Choices option 3', 'Option 3: lettered list, all boxes the same width and lined up<small>One choice per line, letter in a circle at the left, boxes left-aligned. Children circle the letter or the box.</small>', css3, g, p))

# ---------- option 4: bubble list (fill in the lettered bubble, no boxes) ----------
css4 = r'''
.opts { flex-direction: column; justify-content: center; gap: 3.2mm; padding-left: 2mm; }
.brow { display: flex; align-items: center; gap: 4mm; }
.brow .B { flex: none; width: 9mm; height: 9mm; border-radius: 50%; border: 1.8px solid #333; color: #8a94a0;
  display: flex; align-items: center; justify-content: center; font-family: Lexend, sans-serif; font-weight: 700; font-size: 11.5pt; }
.brow .v { font-size: 22pt; line-height: 1; white-space: nowrap; }
.pkrow .opts { gap: 4mm; padding-left: 0; }
.pkrow .brow { gap: 4mm; }
.pkrow .brow .B { width: 12mm; height: 12mm; font-size: 15pt; border-width: 2.4px; }
.pkrow .brow .v { flex: 1 1 auto; border: 2.4px solid #777; border-radius: 14px; padding: 2.5mm; }
.pkrow .brow .v svg.pic.one { width: 21%; }
'''
def cells4():
    g5 = ''.join(f'<div class="cell"><span class="num">{i + 1}</span><div class="qtxt">{q.replace(" Circle.", "")}</div>'
                 + '<div class="opts">' + ''.join(f'<div class="brow"><span class="B">{AB[k]}</span><span class="v">{c}</span></div>' for k, c in enumerate(ch)) + '</div></div>'
                 for i, (q, ch, alt) in enumerate(G5))
    pk = ('<div class="cell"><span class="num">3</span><span class="dtag">Compare amounts</span>'
          f'<div class="qtxt">Which set has more?</div><div class="opts">'
          + ''.join(f'<div class="brow"><span class="B">{AB[k]}</span><span class="v">{c.replace("class=\"pic\"", "class=\"pic one\"") if k else c}</span></div>' for k, c in enumerate(PK[1]))
          + '</div></div>')
    return g5, pk
g, p = cells4()
(OUT / 'option-4.html').write_text(page('Choices option 4', 'Option 4: lettered bubbles to fill in<small>Like the bubbles on a state assessment: one line per choice, a lettered bubble, then the answer. No box around the numbers.</small>', css4, g, p, hint='<span class="hint">Fill in one bubble for each.</span>', pkhint='Fill in the bubble.'))
print('ok')

# ---------- option 5 (Tim's pick): option 3's letter circles, bare numbers, choices at the bottom; PK = option 4 ----------
css5 = css4 + r'''
.mrow:not(.pkrow) .opts { flex: none; margin-top: auto; flex-direction: column; gap: 2.4mm; padding: 0 0 1.5mm 1mm; }
.crow { display: flex; align-items: center; gap: 4mm; }
.crow .L { flex: none; width: 8.5mm; height: 8.5mm; border-radius: 50%; border: 1.6px solid #1f4e8c; color: #1f4e8c;
  display: flex; align-items: center; justify-content: center; font-size: 11.5pt; }
.crow .v { font-size: 20pt; line-height: 1; white-space: nowrap; }
.mrow.extra > .cell { width: calc((100% - 6mm) / 3); }
'''
def c5(i, q, ch, n=None):
    return (f'<div class="cell"><span class="num">{n or i + 1}</span><div class="qtxt">{q}</div><div class="opts">'
            + ''.join(f'<div class="crow"><span class="L">{AB[k]}</span><span class="v">{c}</span></div>' for k, c in enumerate(ch))
            + '</div></div>')
g = ''.join(c5(i, q, ch) for i, (q, ch, _) in enumerate(G5))
_, p = cells4()
extra = (c5(0, 'Which is equal to 3.6&nbsp;×&nbsp;100? Circle it.', ['36', '360', '3.600', '3,600'], 'Y')
         + c5(1, 'Work out 0.629 × 1,000. Do the digits change? Circle.', ['Yes', 'No'], 'E'))
html = page('Choices option 5', 'Option 5: lettered circles, bare numbers, choices at the bottom of the card<small>The middle of each card stays empty for working out. The PK Warm-up uses the option 4 bubbles.</small>',
            css5, g, p, pkhint='Fill in the bubble.')
html = html.replace('<p class="cap" style="margin-top:6mm">Same layout on a PK4',
    '<p class="cap" style="margin-top:6mm">Same rule with 4 choices and with 2 choices (You Do and Exit problems from the same lesson)</p>'
    f'<div class="mrow extra">{extra}</div>'
    '<p class="cap" style="margin-top:6mm">Same layout on a PK4')
(OUT / 'option-5.html').write_text(html)
