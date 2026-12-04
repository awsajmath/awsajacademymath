"""Warm-up and homework mockups (warmup-audit, 4 Dec). Writes g2-warmup.html, g2-homework.html, rung-warmup.html.

Run from anywhere: python3 handoff/warmup-audit/mockups/build.py
Pictures come from lessons/_kit/svg.py (read-only import), so they match the lesson sheets.
Each HTML holds several A4 pages (class "page"); shoot.js saves one PNG per page.
Every question is an original or adapted item; its source is printed on the key (teacher text only).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'lessons', '_kit'))
import svg  # noqa: E402

FONTS = '../../../lessons/_kit/fonts'
BLUE, ORANGE, PURPLE, RED = '#1F4E8C', '#D9731A', '#6B4FBB', '#C62828'
BOX = {'K': 20, 'G2': 15, 'G2s': 13.5, 'G3': 12}   # mm (DESIGN_RULES 1); G2s = shrunk only to keep a fluency card on one line

CSS0 = f"""
@font-face{{font-family:Andika;src:url({FONTS}/andika-latin-400-normal.woff)}}
@font-face{{font-family:Andika;font-weight:700;src:url({FONTS}/andika-latin-700-normal.woff)}}
@font-face{{font-family:Lexend;font-weight:700;src:url({FONTS}/lexend-latin-700-normal.woff)}}
*{{box-sizing:border-box}}
body{{margin:0;background:#8a8a8a;font-family:Andika,sans-serif;color:#111}}
.page{{width:210mm;height:297mm;margin:8mm auto;background:#fff;padding:10mm 11mm 12mm;position:relative;overflow:hidden;display:flex;flex-direction:column}}
.fill{{flex:1;grid-auto-rows:1fr}}
.top{{display:flex;justify-content:space-between;font-size:15px;align-items:flex-end}}
.top span.l{{flex:1;border-bottom:1.5px solid #222;margin:0 6mm 0 2mm;height:16px}}
.top span.d{{width:38mm;border-bottom:1.5px solid #222;margin-left:2mm;height:16px}}
h1{{font-family:Lexend,sans-serif;font-size:21px;text-align:center;margin:4mm 0 1mm}}
.sub{{text-align:center;font-size:12.5px;color:#555;margin-bottom:2mm}}
.lvl{{position:absolute;right:11mm;top:22mm;font-family:Lexend;font-size:12px;border:1.5px solid {BLUE};color:{BLUE};border-radius:10px;padding:1px 9px}}
.keytag{{position:absolute;left:11mm;top:22mm;font-family:Lexend;font-size:12px;background:{RED};color:#fff;border-radius:10px;padding:1px 9px}}
.rule{{border-top:2px solid #222;margin:0 0 3mm}}
.band{{color:#fff;font-family:Lexend;font-weight:700;font-size:16px;padding:1.6mm 4mm;margin:2.5mm 0 2mm;display:flex;gap:4mm;align-items:center}}
.band small{{font-family:Andika;font-weight:400;font-size:13px}}
.row{{display:flex;gap:2.5mm}}
.grid{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:2.5mm}}
.card{{border:1.6px solid {BLUE};padding:2.2mm 2.5mm;position:relative;display:flex;flex-direction:column}}
.row .card{{flex:1;align-items:center;padding:2mm 1.5mm}}
.n{{display:inline-flex;width:7.2mm;height:7.2mm;border-radius:50%;background:{BLUE};color:#fff;font-weight:700;font-size:14px;align-items:center;justify-content:center;flex:none}}
.row .n{{align-self:flex-start;width:6mm;height:6mm;font-size:12px}}
.q{{font-size:21px;margin:1.5mm 0 1mm;line-height:1.25}}
.fact{{font-size:24px;white-space:nowrap;margin:1mm 0 1.5mm}}
.vis{{display:flex;justify-content:center;align-items:center;margin:1.5mm 0}}
.ans{{display:flex;justify-content:center;align-items:flex-end;gap:1.2mm;white-space:nowrap;margin-top:auto;font-size:22px}}
.db{{display:inline-flex;align-items:center;justify-content:center;border:1.6px solid #222;border-radius:2px;background:#fff;font-size:26px;font-weight:700;color:{RED}}}
.comma{{font-size:26px;margin:0 -0.6mm;align-self:flex-end}}
.ch{{margin-top:auto;display:flex;flex-direction:column;gap:1.4mm;padding-top:2mm}}
.ch.inline{{flex-direction:row;gap:7mm;justify-content:center}}
.opt{{display:flex;align-items:center;gap:3.5mm;font-size:24px}}
.lt{{display:inline-flex;width:8mm;height:8mm;border-radius:50%;border:1.6px solid {BLUE};color:{BLUE};font-family:Lexend;font-weight:700;font-size:13px;align-items:center;justify-content:center;flex:none}}
.lt.ok{{border:2.6px solid {RED};color:{RED};background:#fde8e8}}
.picopt{{display:flex;align-items:center;gap:2mm}}
.picopt .pb{{border:1.6px solid #888;border-radius:3mm;padding:1.5mm 2mm;display:flex;align-items:center;justify-content:center;min-height:16mm}}
.note{{font-size:10.5px;color:#555;border-top:1px dashed #bbb;margin-top:1.5mm;padding-top:1mm;line-height:1.3}}
.note b{{color:#333}}
.sec{{display:flex;align-items:center;gap:2.5mm;font-family:Lexend;font-weight:700;font-size:14.5px;margin:3mm 0 1.6mm;color:#333}}
.sec .tag{{color:#fff;border-radius:2mm;padding:1mm 3mm}}
.look{{border:1.6px dashed {BLUE};border-radius:3mm;padding:2mm 4mm;display:flex;align-items:center;gap:6mm;font-size:20px}}
.look .lb{{font-family:Lexend;font-weight:700;color:{BLUE};font-size:15px}}
.fam{{margin-top:auto;border-top:1.5px dashed #999;padding-top:1.5mm;display:flex;gap:5mm;align-items:center;font-size:13px;color:#444}}
.fold{{flex:1;display:flex;gap:3mm;flex-wrap:wrap;transform:rotate(180deg);font-size:12px;color:#666}}
.foot{{position:absolute;left:11mm;right:11mm;bottom:3mm;font-size:10px;color:#888;display:flex;justify-content:space-between}}
.icons{{display:flex;gap:3mm;align-items:center}}
"""


def boxes(s, size, key):
    """One box per digit; commas printed between boxes (DESIGN_RULES 1)."""
    out = []
    for ch in s:
        if ch == ',':
            out.append('<span class="comma">,</span>')
        else:
            out.append(f'<span class="db" style="width:{size}mm;height:{size}mm">{ch if key else ""}</span>')
    return ''.join(out)


def ans(s, size, key, before='', after=''):
    return f'<div class="ans">{before}{boxes(s, size, key)}{after}</div>'


def choices(opts, right, key, inline=False):
    rows = ''.join(f'<div class="opt"><span class="lt{" ok" if key and l == right else ""}">{l}</span>{v}</div>' for l, v in opts)
    return f'<div class="ch{" inline" if inline else ""}">{rows}</div>'


def pic_choices(opts, right, key, inline=False):
    rows = ''.join(f'<div class="picopt"><span class="lt{" ok" if key and l == right else ""}" style="width:10mm;height:10mm;font-size:15px">{l}</span>'
                   f'<div class="pb">{v}</div></div>' for l, v in opts)
    st = 'flex-direction:row;gap:4mm;justify-content:center;flex-wrap:nowrap' if inline else 'gap:2mm'
    return f'<div class="ch" style="{st}">{rows}</div>'


def scale(svg_s, f):
    """Scale an svg's width/height by f (viewBox kept)."""
    def r(m): return f'{m.group(1)}="{float(m.group(2)) * f:.0f}"'
    head, rest = svg_s.split('>', 1)
    head = re.sub(r'\b(width|height)="([0-9.]+)"', r, head)
    return head + '>' + rest


NOTES = []   # (number, note) collected while drawing a key; printed on the teacher page, not on the key cards


def card(n, body, note, key, style=''):
    if key and note: NOTES.append((n, note))
    nt = ''
    return f'<div class="card" style="{style}"><span class="n">{n}</span>{body}{nt}</div>'


def page(title, sub, level, body, key, foot):
    kt = '<span class="keytag">Answer key</span>' if key else ''
    return (f'<div class="page"><div class="top">Name:<span class="l"></span>Date:<span class="d"></span></div>'
            f'{kt}<span class="lvl">{level}</span><h1>{title}</h1><div class="sub">{sub}</div><div class="rule"></div>'
            f'{body}<div class="foot"><span>{foot}</span><span>Awsaj Academy</span></div></div>')


def doc(title, pages):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{title}</title><style>{CSS0}{TCSS}</style></head><body>{"".join(pages)}</body></html>')


# ---------------------------------------------------------------- pictures (all drawn the same way as the lessons)
def ten_frame_cross(n, crossed, cell=24):
    b = ''
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
        if i < n:
            cx, cy = x + cell / 2, y + cell / 2
            b += f'<circle cx="{cx}" cy="{cy}" r="{cell * .36}" fill="#d62828" stroke="#222"/>'
            if i >= n - crossed:
                d = cell * .32
                b += (f'<line x1="{cx-d}" y1="{cy-d}" x2="{cx+d}" y2="{cy+d}" stroke="#111" stroke-width="2.6"/>'
                      f'<line x1="{cx-d}" y1="{cy+d}" x2="{cx+d}" y2="{cy-d}" stroke="#111" stroke-width="2.6"/>')
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, b)


def ten_frame_two(a, b, cell=24):
    """a red counters then b yellow counters (the two parts of an addition)."""
    out = ''
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        out += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
        if i < a + b:
            col = '#d62828' if i < a else '#f2c300'
            out += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*.36}" fill="{col}" stroke="#222"/>'
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, out)


def ten_frames(n, cell=20):
    """n counters in full ten frames, stacked (as the lessons draw teen numbers)."""
    parts, left = [], n
    while left > 0:
        parts.append(svg.ten_frame(min(10, left), cell)); left -= 10
    return svg.stack(*parts, gap=6) if len(parts) > 1 else parts[0]


def shape(kind, size=60, half=False):
    s = size
    if kind == 'hex':
        import math
        pts = ' '.join(f'{s/2 + s*.46*math.cos(math.radians(60*i)):.1f},{s/2 + s*.46*math.sin(math.radians(60*i)):.1f}' for i in range(6))
        return svg._svg(s, s, f'<polygon points="{pts}" fill="#cfe3f6" stroke="#222" stroke-width="3"/>')
    if kind == 'tri':
        return svg._svg(s, s, f'<polygon points="{s/2},5 {s-5},{s-5} 5,{s-5}" fill="#b7e1a9" stroke="#222" stroke-width="3"/>')
    if kind == 'sq':
        return svg._svg(s, s, f'<rect x="5" y="5" width="{s-10}" height="{s-10}" fill="#9ecbe8" stroke="#222" stroke-width="3"/>')
    if kind == 'circ':
        return svg._svg(s, s, f'<circle cx="{s/2}" cy="{s/2}" r="{s/2-5}" fill="#fde08a" stroke="#222" stroke-width="3"/>')
    if kind == 'rect_half':     # half shaded (equal parts)
        return svg._svg(s * 1.6, s, f'<rect x="5" y="5" width="{s*.8-5}" height="{s-10}" fill="#9ecbe8" stroke="none"/>'
                                    f'<rect x="5" y="5" width="{s*1.6-10}" height="{s-10}" fill="none" stroke="#222" stroke-width="3"/>'
                                    f'<line x1="{s*.8}" y1="5" x2="{s*.8}" y2="{s-5}" stroke="#222" stroke-width="3"/>')
    if kind == 'rect_unequal':  # 2 parts, not equal: not halves
        return svg._svg(s * 1.6, s, f'<rect x="5" y="5" width="{s*.45}" height="{s-10}" fill="#9ecbe8" stroke="none"/>'
                                    f'<rect x="5" y="5" width="{s*1.6-10}" height="{s-10}" fill="none" stroke="#222" stroke-width="3"/>'
                                    f'<line x1="{s*.45+5}" y1="5" x2="{s*.45+5}" y2="{s-5}" stroke="#222" stroke-width="3"/>')
    if kind == 'rect_quarter':  # 1 of 4 shaded
        return svg._svg(s * 1.6, s, f'<rect x="5" y="5" width="{s*.4-2.5}" height="{s-10}" fill="#9ecbe8" stroke="none"/>'
                                    f'<rect x="5" y="5" width="{s*1.6-10}" height="{s-10}" fill="none" stroke="#222" stroke-width="3"/>'
                                    + ''.join(f'<line x1="{5+(s*1.6-10)*i/4:.1f}" y1="5" x2="{5+(s*1.6-10)*i/4:.1f}" y2="{s-5}" stroke="#222" stroke-width="3"/>' for i in (1, 2, 3)))


def pencil(L):
    """a pencil L px long (same drawing as svg.pencil_cubes, without the cubes)."""
    return svg._svg(L + 12, 30, f'<rect x="4" y="6" width="{L-18}" height="18" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
                                f'<polygon points="{4+L-18},6 {4+L},15 {4+L-18},24" fill="#f4d9a6" stroke="#222" stroke-width="1.5"/>')


def clk(h, m, f):
    return scale(svg.clock(h, m, r=62), f)


def num_line_arrow(lo, hi, at, unit=26):
    b = svg.number_line(lo, hi, 1, 5, unit, 70)
    x = 12 + (at - lo) * unit
    arrow = (f'<line x1="{x}" y1="64" x2="{x}" y2="30" stroke="{BLUE}" stroke-width="3"/>'
             f'<polygon points="{x-6},34 {x+6},34 {x},22" fill="{BLUE}"/>')
    i = b.rindex('</svg>')
    return b[:i] + arrow + b[i:]


def pv_digits(h, t, o):
    return scale(svg.pv_chart(h, t, o, mode='digits', cw=100), 0.62)


# ---------------------------------------------------------------- G2 warm-up (lesson g2-compare-numbers-to-1000, G2 week 3)
G2_SUB = 'Compare numbers to 1,000'


def g2_warmup(level, key):
    core = level == 'Core'
    sz, fsz = (BOX['G2'], BOX['G2s']) if core else (BOX['G2'], BOX['G2'])
    # fluency block: ONE row across the top (Tim, 4 Dec). Core 5 cards, Support 4 cards with a picture.
    if core:
        facts = [('60 + 30', '90', 'Now: Bee Y3 S1·B2 "100", step 6 (add tens)'),
                 ('100 − 40', '60', 'Now: Bee Y3 S1·B2 "100", step 7 (tens from 100)'),
                 ('50 + 7', '57', 'Last week: Bee Y3 S1·B1 "How many", step 6 (tens and ones)'),
                 ('90 − 50', '40', 'Now: Bee Y3 S1·B2 "100", step 6'),
                 ('8 + 7', '15', 'Last year: Bee Y2 S3·B1 "Add through 10" (spaced, 6 weeks)')]
        cells = ''.join(card(i + 1, f'<div class="fact">{f} =</div>{ans(a, fsz, key)}', f'{a}. {src}', key)
                        for i, (f, a, src) in enumerate(facts))
    else:
        facts = [('30 + 20', '50', svg.side_by_side(svg.base10_hto(0, 3, 0, s=5), svg.base10_hto(0, 2, 0, s=5), gap=14), 'Now (smaller numbers): Bee Y3 S1·B2 "100", add tens. Rods show 3 + 2 tens.'),
                 ('10 − 4', '6', ten_frame_cross(10, 4, 14), 'Bonds to 10 under "100": Bee Y2 S1·B3. Crossed-out counters show taking 4.'),
                 ('20 + 3', '23', svg.base10_hto(0, 2, 3, s=5), 'Last week: Bee Y3 S1·B1 "How many" (tens and ones).'),
                 ('5 + 3', '8', ten_frame_two(5, 3, 14), 'Last year: Bee Y1 composition to 10 (spaced).')]
        cells = ''.join(card(i + 1, f'<div class="fact" style="font-size:23px">{f} =</div><div class="vis" style="margin:0 0 1mm">{p}</div>{ans(a, fsz, key)}',
                             f'{a}. {src}', key) for i, (f, a, p, src) in enumerate(facts))
    flu = f'<div class="band" style="background:{ORANGE}">Warm-up <small>✏️</small></div><div class="row">{cells}</div>'

    k = len(facts)
    if core:
        c1 = card(k + 1, f'<div class="q">Find 10 more than 352.</div><div class="vis">{svg.base10_hto(3, 5, 2, s=6)}</div>{ans("362", sz, key)}',
                  '<b>This year, last lesson</b> (Find 1, 10 or 100 more or less, week 3). Our lesson bank (You Do ★ type), new numbers. '
                  'Mistake: 452 (added 100) or 353 (added 1).', key)
        c2 = card(k + 2, f'<div class="q">How many?</div><div class="vis">{svg.base10_hto(2, 4, 3, s=6)}</div>{ans("243", sz, key)}',
                  '<b>Earlier this year</b> (Represent numbers to 1,000, week 2). Our bank; WRM Flashback 4 "What number is shown?" type. '
                  'Mistake: 9 (counted the pieces).', key)
        c3 = card(k + 3, f'<div class="q">What time is it?</div><div class="vis">{clk(7, 30, .8)}</div>'
                  + choices([('A', '7:30'), ('B', '8:30'), ('C', '7:00')], 'A', key, inline=True),
                  '<b>Earlier years, another domain</b> (G1 Time: half past, 1.MD.B.3). Adapted from Corbett Ruby "What time does the clock show?". '
                  'B = read the next number; C = read only the hour hand.', key)
        c4 = card(k + 4, f'<div class="q">Circle the greater number.</div>' + choices([('A', '58'), ('B', '85')], 'B', key),
                  '<b>Prerequisite for today</b> (G1 Compare numbers, from prereq.json). Corbett Ruby "Circle the largest number" type. '
                  'A = looked at the ones first. If missed: reteach G1 Compare numbers.', key)
    else:
        c1 = card(k + 1, f'<div class="q">Find 10 more than 35.</div><div class="vis">{svg.base10_hto(0, 3, 5, s=7)}</div>{ans("45", sz, key)}',
                  '<b>This year, last lesson</b> (Find 1, 10 or 100 more or less), smaller numbers. Mistake: 36 (added 1).', key)
        c2 = card(k + 2, f'<div class="q">How many?</div><div class="vis">{svg.base10_hto(1, 2, 4, s=6)}</div>{ans("124", sz, key)}',
                  '<b>Earlier this year</b> (Represent numbers to 1,000), fewer pieces. Mistake: 7 (counted the pieces).', key)
        c3 = card(k + 3, f'<div class="q">Circle 3:00.</div>' + pic_choices([('A', clk(3, 0, .62)), ('B', clk(12, 15, .62))], 'A', key),
                  "<b>Earlier years, another domain</b> (G1 Time: o'clock). Picture choices (option 4). B = mixes up the hands.", key)
        c4 = card(k + 4, f'<div class="q">Circle the greater number.</div>'
                  + pic_choices([('A', svg.base10_hto(0, 2, 6, s=5) + '<span style="font-size:24px;margin-left:3mm">26</span>'),
                                 ('B', svg.base10_hto(0, 6, 2, s=5) + '<span style="font-size:24px;margin-left:3mm">62</span>')], 'B', key),
                  '<b>Prerequisite for today</b> (G1 Compare numbers), with pictures. A = looked at the ones first.', key)
    rest = f'<div class="grid fill" style="margin-top:3mm">{c1}{c2}{c3}{c4}</div>'
    return page('Warm-up', G2_SUB, level, flu + rest, key, 'Grade 2 · Week 3 · ' + level + (' · key' if key else ''))


# ---------------------------------------------------------------- G2 homework (week 3)
def sec(tag, color, words):
    return f'<div class="sec"><span class="tag" style="background:{color}">{tag}</span>{words}</div>'


def g2_homework(level, key):
    core = level == 'Core'
    sz = BOX['G2']
    look = ('<div class="look"><span class="lb">Look</span>'
            + (f'{svg.base10_hto(2, 4, 5, s=4)}<b>245</b> &lt; <b>254</b>{svg.base10_hto(2, 5, 4, s=4)}'
               if core else f'{svg.base10_hto(0, 3, 4, s=5)}<b>34</b> &lt; <b>43</b>{svg.base10_hto(0, 4, 3, s=5)}')
            + '</div>')
    # Part 1 fluency
    if core:
        facts = [('70 + 20', '90'), ('100 − 60', '40'), ('40 + 6', '46'), ('80 − 30', '50'),
                 ('9 + 6', '15'), ('13 − 8', '5'), ('7 + 7', '14'), ('50 + 50', '100')]
        fsz = 11.5
    else:
        facts = [('20 + 30', '50'), ('10 − 3', '7'), ('30 + 4', '34'), ('6 + 4', '10'), ('4 + 4', '8'), ('9 − 2', '7')]
        fsz = 13
    per = 4 if core else 3
    rows = [facts[i:i + per] for i in range(0, len(facts), per)]
    n = 0
    p1 = ''
    for r in rows:
        cells = ''
        for f, a in r:
            n += 1
            cells += card(n, f'<div class="fact" style="font-size:21px;margin:0 0 1mm">{f} =</div>{ans(a, fsz, key)}', '', key, 'padding:1.2mm 1.5mm')
        p1 += f'<div class="row" style="margin-bottom:2mm">{cells}</div>'
    src1 = ('Fluency Bee Y3 S1·B1 to S1·B2 (this week and last), and Y2 facts to 20 (spaced: 2, 4 and 8 weeks back). '
            '50 + 50 needs 3 boxes.' if core else 'The same steps with smaller numbers: tens to 50, bonds to 10, doubles.')
    if key: NOTES.append(('1 to ' + str(len(facts)), src1))
    # Part 2 this year: today + recent + prerequisite
    if core:
        a = card(n + 1, '<div class="q" style="font-size:26px;text-align:center">532 <span style="display:inline-block;width:9mm;height:9mm;border:1.6px solid #222;border-radius:50%;vertical-align:middle"></span> 523</div>' + choices([('A', '&lt;'), ('B', '&gt;'), ('C', '=')], 'B', key, inline=True),
                 "<b>Today's lesson</b> (Compare numbers to 1,000). A = compared the ones.", key)
        b = card(n + 2, f'<div class="q">Find 100 more than 417.</div>{ans("517", sz, key)}',
                 '<b>Recent lesson</b> (Find 1, 10 or 100 more). Mistake: 427 (added 10).', key)
        c = card(n + 3, f'<div class="q">Write the number.</div><div class="vis">{pv_digits(3, 0, 6)}</div>{ans("306", sz, key)}',
                 '<b>Prerequisite</b> (Hundreds, tens and ones). Mistake: 36 (left out the 0).', key)
    else:
        a = card(n + 1, '<div class="q">Circle the greater number.</div>'
                 + pic_choices([('A', svg.base10_hto(1, 3, 4, s=3) + '<span style="font-size:21px;margin-left:1.5mm">134</span>'),
                                ('B', svg.base10_hto(1, 4, 3, s=3) + '<span style="font-size:21px;margin-left:1.5mm">143</span>')], 'B', key),
                 "<b>Today's lesson</b>, with pictures. A = compared the ones.", key)
        b = card(n + 2, f'<div class="q">Find 10 more than 52.</div><div class="vis">{svg.base10_hto(0, 5, 2, s=5)}</div>{ans("62", sz, key)}',
                 '<b>Recent lesson</b> (Find 10 more). Mistake: 53.', key)
        c = card(n + 3, f'<div class="q">How many?</div><div class="vis">{svg.base10_hto(0, 4, 7, s=5)}</div>{ans("47", sz, key)}',
                 '<b>Prerequisite</b> (G1 Partition numbers to 100). Mistake: 11 (counted the pieces).', key)
    p2 = f'<div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr))">{a}{b}{c}</div>'
    # Part 3 long ago: several domains
    if core:
        d = card(n + 4, f'<div class="q">What time is it?</div><div class="vis">{clk(4, 30, .5)}</div>' + choices([('A', '4:30'), ('B', '5:30'), ('C', '6:20')], 'A', key),
                 '<b>G1 Time</b>. B = the next number; C = read the hands the wrong way round.', key)
        e = card(n + 5, '<div class="q">Circle one half.</div>' + pic_choices([('A', shape('rect_unequal', 26)), ('B', shape('rect_half', 26)), ('C', shape('rect_quarter', 26))], 'B', key),
                 '<b>G1 Fractions</b>. A = 2 parts, not equal; C = one quarter.', key)
        f = card(n + 6, f'<div class="q">How many cubes long?</div><div class="vis">{svg.pencil_cubes(6, 24)}</div>{ans("6", sz, key)}',
                 '<b>G1 Length</b> (WRM Flashback 4 Year 1 type).', key)
    else:
        d = card(n + 4, '<div class="q">Circle 3:00.</div>' + pic_choices([('A', clk(3, 0, .5)), ('B', clk(12, 15, .5))], 'A', key, inline=True),
                 "<b>G1 Time</b> (o'clock). B = mixed up the hands.", key)
        e = card(n + 5, f'<div class="q">How many sides?</div><div class="vis">{shape("sq", 56)}</div>{ans("4", sz, key)}',
                 '<b>K and G1 Shape</b>.', key)
        f = ''
    p3 = f'<div class="grid" style="grid-template-columns:repeat({3 if f else 2},minmax(0,1fr))">{d}{e}{f}</div>'
    fam = ('<div class="fam"><span class="icons">👀 ✏️ 👨‍👧</span><span style="border:1.5px solid #999;width:10mm;height:10mm;display:inline-flex;align-items:center;justify-content:center;font-size:9px">QR</span>'
           f'<span class="fold">{"  ".join(f"{i+1}: {x}" for i, x in enumerate([a for _, a in facts] + (["B", "517", "306", "A", "B", "6"] if core else ["B", "62", "47", "A", "4"])))}</span></div>')
    body = (look + sec('1', ORANGE, 'Facts') + p1 + sec('2', '#2E7D32', 'This year') + p2
            + sec('3', PURPLE, 'Before') + p3 + fam)
    return page('Homework', 'Week 3 · Compare numbers to 1,000', level, body, key, 'Grade 2 · Week 3 · ' + level + (' · key' if key else ''))


# ---------------------------------------------------------------- Intervention rung warm-up (K rung of G2.NBT.1)
def rung_warmup(key):
    sz = BOX['K']
    facts = [('4 + 1', '5', 'Now: Bee Y1 S1·B5 "1 more (within 5)".'), ('5 − 1', '4', 'Now: Bee Y1 S1·B6 "1 less".'),
             ('3 + 2', '5', 'Last week: Bee Y1 S1·B3 "Composition to 5".'), ('2 + 2', '4', 'Spaced: Bee Y1 S1·B3.')]
    cells = ''.join(card(i + 1, f'<div class="fact">{f} =</div>{ans(a, sz, key)}', f'{a}. {s}', key) for i, (f, a, s) in enumerate(facts))
    flu = f'<div class="band" style="background:{ORANGE}">Warm-up <small>✏️</small></div><div class="row">{cells}</div>'
    c1 = card(5, f'<div class="q">What number?</div><div class="vis">{scale(num_line_arrow(10, 20, 14), 1.45)}</div>{ans("14", sz, key)}',
              '<b>This rung, last lesson</b> (K The number line to 20). Mistake: 15 or 13 (counted the start).', key)
    c2 = card(6, '<div class="q">Circle the triangle.</div>' + pic_choices([('A', shape('circ', 46)), ('B', shape('tri', 46)), ('C', shape('sq', 46))], 'B', key),
              '<b>Earlier, another domain</b> (K Shape). Picture choices with letter circles (option 4).', key)
    c3 = card(7, '<div class="q">Circle the group with more.</div>'
              + pic_choices([('A', ten_frames(7, 16)), ('B', ten_frames(4, 16))], 'A', key),
              '<b>Prerequisite for today</b> (PK Compare numbers to 10, from prereq.json). If missed: the review lesson.', key)
    c4 = card(8, '<div class="q">Circle the longer pencil.</div>'
              + pic_choices([('A', pencil(90)),
                             ('B', pencil(170))], 'B', key),
              '<b>Earlier, another domain</b> (K Length: compare lengths). A = picked the first one.', key)
    rest = f'<div class="grid fill" style="margin-top:3mm">{c1}{c2}{c3}{c4}</div>'
    return page('Warm-up', 'Compare numbers to 20', 'Core', flu + rest, key,
                'Intervention · Counting and Place Value · K rung, day 3 · no grade printed' + (' · key' if key else ''))


# ---------------------------------------------------------------- teacher pages (same wording format as the lesson guides)
TCSS = """
.tw{font-size:13.5px;line-height:1.42}
.tw h2{font-family:Lexend;font-size:15px;margin:3mm 0 1.2mm;color:#1F4E8C}
.tw p{margin:0 0 1.2mm}
.tw .lab{font-family:Lexend;font-weight:700;font-size:11.5px;letter-spacing:.03em;color:#333;margin-right:1.5mm}
.tw table{border-collapse:collapse;width:100%;font-size:12px}
.tw td,.tw th{border:1px solid #bbb;padding:1.2mm 1.8mm;vertical-align:top;text-align:left}
.tw th{background:#eef2f8;font-family:Lexend;font-size:11.5px}
.opts{display:flex;flex-wrap:wrap;gap:1.5mm;margin:1mm 0 2mm}
.opts span{border:1.3px solid #1F4E8C;color:#1F4E8C;border-radius:8px;padding:.5mm 2.5mm;font-size:11.5px}
"""
OPTS = ['Additional supports', 'ELL access', 'Tier 2-3 access', 'Concrete / visual access', 'No-writing access', 'Show steps', 'Show answer']


def line(lab, txt):
    return f'<p><span class="lab">{lab}:</span>{txt}</p>'


def teacher_page(title, sub, parts, foot):
    blocks, notes = parts
    opts = '<div class="opts">' + ''.join(f'<span>{o}</span>' for o in OPTS) + '</div>'
    body = ('<div class="tw"><p><b>On the site, every problem on this page has the same buttons as the lesson problems</b> '
            '(the lesson code is reused, nothing new):</p>' + opts + ''.join(blocks) + '</div>')
    return (f'<div class="page"><span class="keytag" style="background:#1F4E8C">Teacher wording</span><h1>{title}</h1>'
            f'<div class="sub">{sub}</div><div class="rule"></div>{body}'
            f'<div class="foot"><span>{foot}</span><span>Awsaj Academy</span></div></div>'
            f'<div class="page"><span class="keytag" style="background:#1F4E8C">Teacher wording</span><h1>Sources and mistakes</h1>'
            f'<div class="sub">{sub}</div><div class="rule"></div><div class="tw">{"".join(notes)}</div>'
            f'<div class="foot"><span>{foot}</span><span>Awsaj Academy</span></div></div>')


def notes_table(title, notes):
    rows = ''.join(f'<tr><td>{n}</td><td>{t}</td></tr>' for n, t in notes)
    return f'<h2>{title}</h2><table><tr><th>#</th><th>Where it comes from, the mistake behind each wrong answer, what to reteach</th></tr>{rows}</table>'


def g2_warm_teacher(notes_core, notes_sup):
    b1 = ('<h2>Launch (1 minute)</h2>'
          + line('STUDENTS', 'Warm-up time. Pencils ready.')
          + line('SAY', '“Top row: fast facts. Then the big boxes.”')
          + line('DO', 'Give each student Core or Support (your choice per student). Point to box 1.')
          + '<h2>Fluency block (2 minutes): the top row</h2>'
          + line('SAY', '“Ready, go!” Students do the top row alone. Stop at 2 minutes: “Pencils down.”')
          + line('DO', 'Read the answers aloud. Students tick each fact. They count their ticks and write the number by box 1.')
          + line('SAY', '“Beat your own score.” Each student compares with yesterday. No class ranking, no race.')
          + line('ELL / TIER 2', 'Support level: the pictures show the numbers. Count the rods or counters. Accuracy first; speed later.')
          + line('WATCH FOR', 'Counting on fingers for 8 + 7: note it. That fact goes on the student’s small practice set (3 new facts with known ones).')
          + '<h2>Review boxes (2 minutes)</h2>')
    rows = [('6 / 5', 'Find 10 more.', '“Add one more rod. Count the tens.” Stuck: build it with base 10. Reteach: <i>Find 1, 10 or 100 more or less</i>.'),
            ('7 / 6', 'How many?', '“Count the flats, then the rods, then the cubes.” Stuck: say “100, 200, 210, 220…”. Reteach: <i>Represent numbers to 1,000</i>.'),
            ('8 / 7', 'What time is it? / Circle 3:00.', '“The short hand shows the hour.” Stuck: show the clock tool. Reteach: G1 <i>Tell the time to the half hour</i>.'),
            ('9 / 8', 'Circle the greater number.', '“Look at the tens first.” Stuck: build both with base 10. Reteach: G1 <i>Compare numbers</i> (today’s prerequisite).')]
    t = '<table><tr><th>Box (Core / Support)</th><th>SAY</th><th>IF STUCK, SAY OR SHOW … (reteach)</th></tr>' + ''.join(
        f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</table>'
    b2 = ('<h2>Go over the answers (1 minute)</h2>'
          + line('DO', 'Show the answer slide for each box (Show answer; Show steps for anyone who missed it). Students tick or fix in the box.')
          + line('SAY', '“Hands up if you got box 9.” Box 9 is today’s prerequisite: if 3 or more miss it, reteach that prerequisite before the new lesson.')
          + line('RECORD', 'Nothing. The warm-up is practice. The Weekly quiz is the assessment.'))
    return [b1, t, b2], [notes_table('Core: sources and mistakes', notes_core), notes_table('Support: sources and mistakes', notes_sup)]


def g2_home_teacher(notes_core, notes_sup):
    b1 = ('<h2>Send it home (Monday, 2 minutes)</h2>'
          + line('SAY', '“Homework. Part 1 facts. Part 2 this year. Part 3 before.” Point to each colored number.')
          + line('DO', 'Do the Look strip together: point to the flats, then the rods. “2 hundreds, 2 hundreds. 4 tens, 5 tens. 245 is less.”')
          + line('DO', 'Choose Core or Support per student. Support has fewer facts, smaller numbers and more pictures.')
          + '<h2>Family note</h2>'
          + line('SEND', 'The picture strip at the bottom: 👀 look, ✏️ write, 👨‍👧 do it together. No English needed. '
                 'The answers are printed upside down; fold them under. The QR code opens the read-aloud page only if the high-quality voice is ready; otherwise leave it off.')
          + line('OPTION', 'A one-line family note in Arabic (decision for Tim; the Arabic glossary is on hold).')
          + '<h2>When it comes back (Thursday, 3 minutes)</h2>'
          + line('DO', 'Students check Part 1 with the answer slide and count their ticks (“beat your own score”).')
          + line('WATCH FOR', 'A Part 2 prerequisite missed (box 11): reteach in the warm-up next day. A Part 3 miss: note the domain; it comes back in later warm-ups.')
          + line('RECORD', 'Nothing. Homework is optional practice; nothing core depends on it.'))
    return [b1], [notes_table('Core: sources and mistakes', notes_core), notes_table('Support: sources and mistakes', notes_sup)]


def rung_teacher(notes):
    b = ('<h2>Small group launch (instructional assistant, Group view)</h2>'
         + line('STUDENTS', 'Warm-up. Pencils ready.')
         + line('SAY', '“Top row: fast facts. Ready, go!” Then: “Big boxes. Point to 5.”')
         + line('DO', 'This is the paper of the K lesson <i>Compare numbers to 20</i>. Older students see no grade on it. Use 1.2 cm boxes for G3 to G5 students if Tim chooses that.')
         + line('IF STUCK', 'Box 5: “Count the jumps from 10.” Box 6: “3 sides, 3 corners.” Box 7: “Which frame has more counters?” '
                'Box 7 is the prerequisite: if missed, the PK review lesson <i>Compare numbers to 10</i>.')
         + line('GO OVER', 'Answer slides with Show steps. Students tick. “Beat your own score” on the top row.'))
    return [b], [notes_table('Sources and mistakes', notes)]


if __name__ == '__main__':
    def keyed(fn, *a):
        NOTES.clear(); pg = fn(*a); return pg, list(NOTES)
    wk_c, nc = keyed(g2_warmup, 'Core', True); wk_s, ns = keyed(g2_warmup, 'Support', True)
    hk_c, hc = keyed(g2_homework, 'Core', True); hk_s, hs = keyed(g2_homework, 'Support', True)
    rk, rn = keyed(rung_warmup, True)
    out = {
        'g2-warmup.html': doc('Grade 2 Warm-up', [g2_warmup('Core', False), g2_warmup('Support', False), wk_c, wk_s,
                              teacher_page('Warm-up: teacher wording', 'Grade 2 · Compare numbers to 1,000 · Core and Support', g2_warm_teacher(nc, ns), 'Grade 2 · Week 3 · teacher')]),
        'g2-homework.html': doc('Grade 2 Homework', [g2_homework('Core', False), g2_homework('Support', False), hk_c, hk_s,
                                teacher_page('Homework: teacher wording', 'Grade 2 · Week 3 · Core and Support', g2_home_teacher(hc, hs), 'Grade 2 · Week 3 · teacher')]),
        'rung-warmup.html': doc('Rung Warm-up', [rung_warmup(False), rk,
                                teacher_page('Warm-up: teacher wording', 'Intervention · K rung · Compare numbers to 20', rung_teacher(rn), 'Intervention · teacher')]),
    }
    for name, html in out.items():
        open(os.path.join(HERE, name), 'w', encoding='utf-8').write(html)
        print('wrote', name)
