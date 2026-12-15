"""Render warm-up and homework papers for the Counting and Place Value pilot (not wired into the site yet).

python3 -m warmup.render [slug ...]      (run from lessons/_kit; default: every CPV lesson)
Writes handoff/warmup-audit/pilot/papers/<slug>/warmup.html, homework.html (Core, Support, both keys, teacher wording,
sources) and warmup-core.json, warmup-support.json, homework-core.json, homework-support.json (awsaj-paper/1 items for the paper player), plus pilot/index.html (the
Warm-up and Homework buttons as a mockup of the lesson row and the lesson page).

DESIGN_RULES: joined digit box per number (thick border, gray dashed dividers, grade size; shrunk only to stay on one
line); numbers run straight through; choices that ARE the question are circled in place (big, centered, side by
side, no letters); an A, B, C list only for answers to work out; the focus picture is centered and the largest thing
on its card; no strand tags on the student paper; no grade printed (rung papers print only the lesson name).
"""
import html
import json
import os
import re
import sys

from . import data as D
from . import scheduler as S
from . import steps as STEPS
from . import fit as FIT
from . import slots as SLOTS

ROOT = os.path.abspath(os.path.join(D.KIT, '..', '..'))
OUT = os.environ.get('WARMUP_OUT') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '_cache', 'out')   # not committed
FONTS = 'file://' + os.path.join(ROOT, 'lessons', '_kit', 'fonts')
BLUE, ORANGE, PURPLE, GREEN, RED = '#1F4E8C', '#D9731A', '#6B4FBB', '#2E7D32', '#C62828'
BOXMM = {'PK': 20, 'K': 20, 'G1': 15, 'G2': 15, 'G3': 12, 'G4': 12, 'G5': 12}
PART = {'recent': 'This year: recent lesson', 'earlier': 'Earlier this year', 'before': 'Earlier years, another domain',
        'prereq': "Today's prerequisite", 'today': "Today's lesson"}

CSS = """
@font-face{font-family:Andika;src:url(FONTS/andika-latin-400-normal.woff)}
@font-face{font-family:Andika;font-weight:700;src:url(FONTS/andika-latin-700-normal.woff)}
@font-face{font-family:Lexend;font-weight:700;src:url(FONTS/lexend-latin-700-normal.woff)}
*{box-sizing:border-box}
body{margin:0;background:#8a8a8a;font-family:Andika,sans-serif;color:#111}
.page{width:210mm;height:297mm;margin:8mm auto;background:#fff;padding:10mm 11mm 12mm;position:relative;overflow:hidden;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:15px;align-items:flex-end}
.top span.l{flex:1;border-bottom:1.5px solid #222;margin:0 6mm 0 2mm;height:16px}
.top span.d{width:38mm;border-bottom:1.5px solid #222;margin-left:2mm;height:16px}
h1{font-family:Lexend,sans-serif;font-size:21px;text-align:center;margin:4mm 0 1mm}
.sub{text-align:center;font-size:12.5px;color:#555;margin-bottom:2mm}
.lvl{position:absolute;right:11mm;top:22mm;font-family:Lexend;font-size:12px;border:1.5px solid BLUE;color:BLUE;border-radius:10px;padding:1px 9px}
.tag{position:absolute;left:11mm;top:22mm;font-family:Lexend;font-size:12px;color:#fff;border-radius:10px;padding:1px 9px}
.rule{border-top:2px solid #222;margin:0 0 3mm}
.band{color:#fff;font-family:Lexend;font-weight:700;font-size:16px;padding:1.6mm 4mm;margin:1mm 0 2mm;display:flex;justify-content:space-between;align-items:center}
.score{font-family:Andika;font-weight:400;font-size:14px;display:flex;align-items:center;gap:2mm}
.score b{display:inline-flex;width:10mm;height:8mm;background:#fff;border:2px solid #222;border-radius:3px;color:RED;align-items:center;justify-content:center;font-size:16px}
.row{display:flex;gap:2.5mm;align-items:stretch}
.row .ans{margin-top:0}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm}
.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.card{border:1.6px solid BLUE;padding:2mm 2.5mm 2.5mm 10.5mm;position:relative;display:flex;flex-direction:column;min-width:0}
.row .card{flex:1;align-items:center;padding:6mm 1mm 2mm}
.n{position:absolute;left:2mm;top:2mm;display:inline-flex;width:7mm;height:7mm;border-radius:50%;background:BLUE;color:#fff;font-weight:700;font-size:13.5px;align-items:center;justify-content:center}
.row .n{width:5.6mm;height:5.6mm;font-size:11.5px;left:1.3mm;top:1.3mm}
.q{font-size:21px;line-height:1.25;min-height:7mm}
.hw .q{font-size:19px}
.fact{margin:0 0 1.5mm;text-align:center;line-height:1.2;overflow-wrap:normal}
.mbox{display:inline-block;width:.9em;height:.9em;border:2px solid #222;border-radius:2px;vertical-align:-.1em}
.vis{display:flex;justify-content:center;align-items:center;margin:2mm 0;flex:1}
.vis svg{max-width:100%;height:auto}
.fillg{flex:1;grid-auto-rows:minmax(0,1fr);min-height:0}
.fillg .card{min-height:0}
.fillg .vis{flex:1 1 0;min-height:0}
.fillg .vis svg{height:100%;width:auto;max-width:100%;max-height:100%}
.ans{display:flex;justify-content:center;align-items:flex-end;white-space:nowrap;margin-top:auto;padding-top:1.5mm}
.jb{display:inline-flex;border:2.5px solid #222;border-radius:3px;background:#fff}
.dc{position:relative;display:inline-flex;align-items:center;justify-content:center;font-weight:700;color:RED}
.dc .cm{position:absolute;left:0;bottom:0;transform:translate(-50%,-14%);line-height:1;color:#111;font-weight:700;z-index:2;font-family:Andika,sans-serif}
.ch{margin-top:auto;display:flex;flex-direction:column;gap:1.2mm;padding-top:1.5mm}
.opt{display:flex;align-items:center;gap:3.5mm;font-size:23px}
.lt{display:inline-flex;width:8mm;height:8mm;border-radius:50%;border:1.6px solid BLUE;color:BLUE;font-family:Lexend;font-weight:700;font-size:13px;align-items:center;justify-content:center;flex:none}
.lt.ok{border:2.6px solid RED;color:RED;background:#fde8e8}
.circ{display:flex;justify-content:space-evenly;align-items:center;gap:3mm;margin:auto 0;flex-wrap:nowrap}
.circ.stack{flex-direction:column;align-items:flex-start;gap:3mm;margin-left:4mm}
.circ>div{padding:1.5mm 2mm;border:3px solid transparent;border-radius:50%;display:flex;align-items:center;justify-content:center;min-width:0}
.circ>div.ok{border-color:RED}
.circ.stack>div{border-radius:14px}
.g3 .circ>div{padding:1mm .6mm}
.g3 .ch{flex-direction:row;flex-wrap:wrap;justify-content:space-around;gap:1mm 2mm}
.g3 .opt{font-size:19px;gap:1.5mm}
.g3 .lt{width:7mm;height:7mm}
.g3 .circ span{font-size:26px !important}
.sign{font-size:30px;text-align:center;margin:auto 0;white-space:nowrap}
.sign span{display:inline-flex;width:11mm;height:11mm;border:1.6px solid #222;border-radius:50%;vertical-align:middle;align-items:center;justify-content:center;color:RED}
.frac{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05}
.frac i{font-style:normal;border-bottom:2px solid #111;padding:0 1mm}
.frac u{text-decoration:none;padding:0 1mm}
.ld{display:inline-flex;flex-direction:column;align-items:flex-end}
.ld .dv{display:flex;align-items:stretch}
.ld .dv b{font-weight:400;padding-right:1.2mm}
.ld .dv span{border-top:2px solid #111;border-left:2px solid #111;border-top-left-radius:9px;padding:0 1.2mm 0 1.8mm}
.sec{display:flex;align-items:center;gap:2.5mm;font-family:Lexend;font-weight:700;font-size:14.5px;margin:1.6mm 0 1.2mm;color:#333}
.sec .t{color:#fff;border-radius:2mm;padding:1mm 3mm}
.look{border:1.6px dashed BLUE;border-radius:3mm;padding:1.5mm 4mm;display:flex;align-items:center;gap:5mm;font-size:20px}
.look .lb{font-family:Lexend;font-weight:700;color:BLUE;font-size:15px}
.fam{margin-top:auto;border-top:1.5px dashed #999;padding-top:1.5mm;display:flex;gap:5mm;align-items:center;font-size:13px;color:#444}
.fi{display:inline-flex;align-items:center;gap:1mm;font-size:12.5px}
.fi b{font-weight:700}
.fold{flex:1;transform:rotate(180deg);font-size:11px;color:#666;text-align:right;white-space:nowrap;overflow:hidden}
.foot{position:absolute;left:11mm;right:11mm;bottom:3.5mm;font-size:10px;color:#888;display:flex;justify-content:space-between}
.tw{font-size:13px;line-height:1.4}
.tw h2{font-family:Lexend;font-size:15px;margin:3mm 0 1.2mm;color:BLUE}
.tw p{margin:0 0 1.1mm}
.tw .lab{font-family:Lexend;font-weight:700;font-size:11px;letter-spacing:.03em;color:#333;margin-right:1.5mm}
.tw table{border-collapse:collapse;width:100%;font-size:10.5px}
.tw td,.tw th{border:1px solid #bbb;padding:1mm 1.6mm;vertical-align:top;text-align:left}
.src table{font-size:9.6px}
.src td,.src th{padding:.6mm 1.2mm}
.tw th{background:#eef2f8;font-family:Lexend;font-size:11px}
.opts{display:flex;flex-wrap:wrap;gap:1.5mm;margin:1mm 0 2mm}
.opts span{border:1.3px solid BLUE;color:BLUE;border-radius:8px;padding:.4mm 2.4mm;font-size:11px}
.work{display:flex;flex-direction:column;flex:1;min-height:0;font-size:22px}
.work .vis svg{max-width:100%;height:auto;max-height:24mm;width:auto}
.fillg .work .vis{flex:1 1 0;min-height:0}
.fillg .work .vis svg{height:100%;width:auto;max-width:100%;max-height:100%}
.work p{margin:1mm 0;text-align:center}
.work p.big{font-size:24px}
.work [style*="font-size"]{font-size:inherit !important}
.work p{overflow-wrap:anywhere}
.work .box{display:inline-flex;min-width:13mm;height:11mm;border:2.5px solid #222;border-radius:3px;vertical-align:middle;margin:0 1mm;align-items:center;justify-content:center;color:RED;font-weight:700;padding:0 1.5mm}
.work .choices{display:flex;justify-content:space-evenly;flex-wrap:wrap;gap:3mm}
.work .ch,.work .pick{display:inline-block;padding:.5mm 3mm;border:3px solid transparent;border-radius:40%}
.work .ch.ok,.work .pick.ok{border-color:RED}
.work .wline{border-bottom:1.6px solid #222;height:9mm;margin:1mm 4mm}
.work .sfrac,.frb{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05}
.work .fn{border-bottom:2px solid #111;padding:0 1mm}
.anote{color:RED;font-size:15px;text-align:center;margin-top:1mm}
.frb .jb:first-child{margin-bottom:1.2mm}
.frb hr{width:100%;border:0;border-top:2.5px solid #111;margin:0 0 1.2mm}
.unit{font-size:24px;margin:0 1.5mm;align-self:center}
.comp{display:flex;justify-content:center;align-items:center;margin:1mm 0}
.comp svg{max-width:100%;height:auto}
.fillg .comp{flex:1 1 0;min-height:0}
.fillg .comp svg{height:100%;width:auto;max-width:100%;max-height:100%}
""".replace('BLUE', BLUE).replace('RED', RED).replace('FONTS', FONTS)

_EYE = ('<svg viewBox="0 0 40 24" width="30" height="18"><path d="M2 12 Q20 -4 38 12 Q20 28 2 12Z" fill="#fff" stroke="#222" stroke-width="2.2"/>'
        '<circle cx="20" cy="12" r="6" fill="#1F4E8C"/><circle cx="21.5" cy="10.5" r="1.8" fill="#fff"/></svg>')
_PEN = ('<svg viewBox="0 0 40 24" width="30" height="18"><g transform="rotate(-20 20 12)"><rect x="4" y="8" width="24" height="8" fill="#f2c300" stroke="#222" stroke-width="1.8"/>'
        '<polygon points="28,8 36,12 28,16" fill="#f4d9a6" stroke="#222" stroke-width="1.8"/><rect x="1" y="8" width="4" height="8" fill="#e88" stroke="#222" stroke-width="1.8"/></g></svg>')
_TWO = ('<svg viewBox="0 0 40 24" width="30" height="18"><circle cx="12" cy="6" r="4.5" fill="#D9731A"/><path d="M4 23 Q12 9 20 23Z" fill="#D9731A"/>'
        '<circle cx="28" cy="9" r="3.6" fill="#2E7D32"/><path d="M21.5 23 Q28 12 34.5 23Z" fill="#2E7D32"/></svg>')
FAMILY = (f'<span class="fi">{_EYE}<b>Look</b></span><span class="fi">{_PEN}<b>Write</b></span><span class="fi">{_TWO}<b>Together</b></span>'
          '<span class="fi" style="font-size:11px;color:#666">answers&nbsp;↓&nbsp;fold&nbsp;under</span>')

OPTS = ['Additional supports', 'ELL access', 'Tier 2-3 access', 'Concrete / visual access', 'No writing access', 'Show steps', 'Show answer']


# ---------------------------------------------------------------- pieces
def esc(t): return html.escape(str(t), quote=False)


def boxes(value, size, key):
    """One joined box per number (DESIGN_RULES 1, Option 2)."""
    cells, comma = [], False
    for ch in value:
        if ch in ',.:':
            comma = ch; continue
        div = '' if not cells else 'border-left:2px dashed #888;'
        cm = f'<span class="cm" style="font-size:{size * 3.1:.0f}px">{comma}</span>' if comma else ''
        cells.append(f'<span class="dc" style="width:{size:.1f}mm;height:{size:.1f}mm;font-size:{size * 1.9:.0f}px;{div}">{cm}{ch if key else ""}</span>')
        comma = False
    return f'<span class="jb">{"".join(cells)}</span>'


def ndig(v): return len(re.sub(r'[,.:]', '', v))


def fit_svg(s, maxw_px, maxh_px, minw_px=0):
    """Scale an SVG so it is as big as the card allows (focus picture rule)."""
    m = re.search(r'width="([0-9.]+)(?:px)?" height="([0-9.]+)(?:px)?"', s)
    if not m: return s
    w, h = float(m.group(1)), float(m.group(2))
    f = min(maxw_px / w, maxh_px / h)
    if minw_px and w * f < minw_px: f = minw_px / w
    return s.replace(m.group(0), f'width="{w * f:.0f}" height="{h * f:.0f}"', 1)


def fact_html(f, size):
    e = f['expr']; form = f.get('form', '')
    if form == 'count':
        return 'How many?'
    if form.startswith('div'):
        a, b = e
        if form == 'div-bar':
            return f'<span class="frac"><i>{a}</i><u>{b}</u></span> ='
        if form == 'div-bracket':
            return None    # drawn with the answer boxes on top
        return f'{a} ÷ {b} ='
    if form == 'seq':
        return esc(e)
    if form == 'mental':                       # printed as written: the box may sit inside the sentence
        return esc(e).replace('□', '<span class="mbox"></span>')
    return esc(e) + ' ='


def row_sizes(facts, size, card_mm):
    """One box size and one font size for the whole row (all facts in a row look the same)."""
    bx = min([size] + [(card_mm - 3) / max(ndig(f['answer']), 1) for f in facts])
    lens = [len(re.sub(r'<[^>]+>', '', fact_html(f, bx) or '')) for f in facts if f.get('form') != 'div-bracket']
    # one font for the row; long sentences wrap onto 2 lines rather than shrink below 14 pt (19 px)
    fs = max(19, min([24] + [int(card_mm * 3.6 / max(4, min(L, 11) * .52)) for L in lens if L]))
    return bx, fs


def fact_pic_svg(f):
    """The picture for a quick fact (a count fact's dots, a Support fact's ten frames), or '' for none."""
    if not (f.get('pic') or f.get('form') == 'count'): return ''
    from . import items as I
    p = f.get('pic') or ('dots', int(f['answer']))
    k = p[0]
    if k == 'dots': s = I.dot_card(p[1])
    elif k == 'frame': s = I.svg.ten_frame(p[1], 16)
    elif k == 'line': s = I.svg.dots(p[1], 5, 11, 28)
    elif k == 'frame2': s = I.ten_frame_two(p[1], p[2], 16)
    elif k == 'framex': s = I.ten_frame_cross(p[1], p[2], 16)
    elif k == 'frames': s = I.frames_row(p[1], 12)
    elif k == 'frames2': s = I.svg.side_by_side(I.ten_frame_two(p[1], 0, 11), I.ten_frame_two(0, p[2], 11), gap=4)
    elif k == 'b10': s = I.svg.base10_hto(0, p[1], p[2], s=5)
    elif k == 'array': s = I.svg.dot_array(p[1], p[2], 6, 15)
    else: s = ''
    return s


def fact_pic_paper(f, young):
    """A quick fact's picture for the paper player, drawn small so the fact stays a card in the facts grid: (svg sized at
    its print size, its height in mm), or ('', 0). 18 mm tall (PK4 and K count dots 20 mm: every mm of a picture adds to
    its row of facts), and no wider than one facts column (40 mm; PK4 and K 52 mm), so a long dot row is shorter. Two ten
    frames side by side and base-ten blocks may take two columns (88 mm; PK4 and K 120 mm), and so may a fact the scheduler
    puts on 2 columns (pic_span 2, PK4 and K: a long dot row back at its 20 mm, at most 85 mm wide, its box beside it)."""
    s = fact_pic_svg(f)
    m = re.match(r'(<svg\b[^>]*?\bwidth=")([\d.]+)("[^>]*?\bheight=")([\d.]+)(")', s)
    if not m: return s, 0
    ar = float(m.group(2)) / float(m.group(4))
    k = (f.get('pic') or ('dots',))[0]
    h = 20 if young and k == 'dots' else 18
    wmax = (120 if young else 88) if k in ('frames', 'frames2', 'b10') else (52 if young else 40)
    if young and f.get('pic_span', 1) > 1: wmax = max(wmax, 85)
    h = round(min(h, wmax / ar), 1)
    px = 96 / 25.4
    s = f'{m.group(1)}{h * ar * px:.0f}{m.group(3)}{h * px:.0f}{m.group(5)}' + s[m.end():]
    return s, h


def fact_card(i, f, size, key, card_mm, pich=46, bx=None, fs=None):
    ans = f['answer']
    nd = ndig(ans)
    bx = bx or min(size, (card_mm - 3) / max(nd, 1))
    txt = fact_html(f, bx)
    pic = ''
    s = fact_pic_svg(f)
    if s: pic = f'<div class="vis" style="margin:0 0 1mm">{fit_svg(s, card_mm * 3.2, pich * (1.5 if f.get("form") == "count" else 1))}</div>'
    if fs is None:
        vis_len = len(re.sub(r'<[^>]+>', '', txt or ''))
        fs = min(24, int(card_mm * 3.6 / max(4, vis_len * .52))) if txt else 24
    if f.get('form') == 'div-bracket':
        a, b = f['expr']
        body = (f'<div class="fact" style="font-size:{fs}px"><span class="ld">{boxes(ans, bx, key)}'
                f'<span class="dv"><b>{b}</b><span>{a}</span></span></span></div>')
        return f'<div class="card"><span class="n">{i}</span>{body}</div>'
    body = f'<div class="fact" style="font-size:{fs}px">{txt}</div>' if txt else ''
    return f'<div class="card"><span class="n">{i}</span>{body}{pic}<div class="ans">{boxes(ans, bx, key)}</div></div>'


def facts_row(facts, grade, key, cols=None, pich=46, box=None):
    n = len(facts); cols = cols or n
    card_mm = (188 - (cols - 1) * 2.5) / cols - 2
    size = box or BOXMM[grade]
    rows, out = [facts[i:i + cols] for i in range(0, n, cols)], ''
    k = 0
    for r in rows:
        cells = ''
        bx, fs = row_sizes(r, size, card_mm)
        for f in r:
            k += 1; cells += fact_card(k, f, size, key, card_mm, pich, bx, fs)
        out += f'<div class="row" style="margin-bottom:2mm">{cells}</div>'
    return out


def _wh(svg_s):
    m = re.search(r'viewBox="([-0-9.]+) ([-0-9.]+) ([0-9.]+) ([0-9.]+)"', svg_s)
    if m: return float(m.group(3)), float(m.group(4))
    m = re.search(r'width="([0-9.]+)" height="([0-9.]+)"', svg_s)
    return (float(m.group(1)), float(m.group(2))) if m else (100.0, 100.0)


def composite(opts, right, key, box_aspect, stack=None):
    """Picture choices to circle, drawn as ONE picture at ONE scale (same-size things stay the same size, so they can be
    compared), in the grid (1 row, 1 column, or rows of 2 or 3) that covers most of the card. Stacked things (two
    pencils to compare) are one column starting at one left line. The key rings the right one in red."""
    whs = [_wh(o) for o in opts]
    k = len(opts)
    cw, ch = max(w for w, h in whs), max(h for w, h in whs)
    gap = .16 * min(cw, ch) + 8; pad = 14
    def lay(cols):
        rows = -(-k // cols)
        return cols, rows, cols * cw + (cols - 1) * gap + 2 * pad, rows * ch + (rows - 1) * gap + 2 * pad
    def cover(L):
        W, H = L[2], L[3]; sc = min(box_aspect / W, 1 / H); return W * H * sc * sc / box_aspect
    cols, rows, W, H = lay(1) if stack else max((lay(c) for c in range(1, k + 1)), key=cover)
    body = ''
    for i, (o, (w, h)) in enumerate(zip(opts, whs)):
        r_, c_ = divmod(i, cols)
        n_in_row = min(cols, k - r_ * cols)
        x0 = pad + (cols - n_in_row) * (cw + gap) / 2                      # a short last row is centered
        ox = pad + c_ * (cw + gap) if stack else x0 + c_ * (cw + gap) + (cw - w) / 2
        if stack: ox = pad
        oy = pad + r_ * (ch + gap) + (ch - h) / 2
        inner = re.sub(r'^<svg\b[^>]*>', '', o.strip()); inner = re.sub(r'</svg>\s*$', '', inner)
        vb = re.search(r'viewBox="([^"]+)"', o)
        body += f'<svg x="{ox:.1f}" y="{oy:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{vb.group(1) if vb else f"0 0 {w} {h}"}">{inner}</svg>'
        if key and i == right:
            body += f'<rect x="{ox - gap / 2 + 2:.1f}" y="{oy - gap / 2 + 2:.1f}" width="{w + gap - 4:.1f}" height="{h + gap - 4:.1f}" rx="16" fill="none" stroke="{RED}" stroke-width="5"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}" width="{W:.0f}" height="{H:.0f}">{body}</svg>'


def fraction_boxes(v, size, key):
    whole, frac = (v.split(' ') + [''])[:2] if ' ' in v else ('', v)
    n, d = frac.split('/')
    fb = f'<span class="frb">{boxes(n, size, key)}<hr>{boxes(d, size, key)}</span>'
    return (boxes(whole, size, key) + '&nbsp;' if whole else '') + fb


def ans_line(a, size, key, w_mm):
    t = a['type']
    if t == 'fraction':
        return f'<div class="ans">{fraction_boxes(a["value"], min(size, 9 if w_mm < 70 else 11), key)}</div>'
    nd = ndig(a['value'])
    extra = (len(a.get('unit') or '') + len(a.get('prefix') or '')) * 4.5
    bx = min(size, (w_mm - 14 - extra) / max(nd, 1))
    pre = f'<span class="unit">{esc(a["prefix"])}</span>' if a.get('prefix') else ''
    post = f'<span class="unit">{esc(a["unit"])}</span>' if a.get('unit') else ''
    return f'<div class="ans">{pre}{boxes(a["value"], bx, key)}{post}</div>'


def work_html(a, key):
    w = a['work']
    if key:
        ba = iter(a.get('box_answers') or [])
        w = re.sub(r'<span class="box" data-n="(\d+)"></span>', lambda m: _wbox(int(m.group(1)), next(ba, ''), True), w)
        k = [0]
        def ring(m, cls):
            i = k[0]; k[0] += 1
            ok = (cls == 'ch' and plain_t(m.group(1)) == plain_t(a['value'])) or (cls == 'pick' and i in (a.get('pick_answers') or []))
            return f'<span class="{cls}{" ok" if ok else ""}">{m.group(1)}</span>'
        w = re.sub(r'<span class="ch">(.*?)</span>', lambda m: ring(m, 'ch'), w, flags=re.S)
        k[0] = 0
        w = re.sub(r'<span class="pick">(.*?)</span>', lambda m: ring(m, 'pick'), w, flags=re.S)
        if not a.get('box_answers') and a['kind'] != 'circle' and not a.get('pick_answers'):
            w += f'<div class="anote">Answer: {esc(a["full"])}</div>'
    else:
        w = re.sub(r'<span class="box" data-n="(\d+)"></span>', lambda m: _wbox(int(m.group(1)), '', False), w)
    return f'<div class="work">{w}</div>'


def _wbox(n, v, key):
    """A Check's answer box: the joined digit box (n digit spaces), or a plain box for a word or sign (n = 0)."""
    if n and (not v or ndig(v) == n): return boxes(v if v else 'x' * n, 12, key and bool(v))
    return f'<span class="box">{esc(v) if key else ""}</span>'


def plain_t(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip().lower()


def card_html(n, it, size, key, w_mm, h_px=150, box_aspect=1.6):
    a = it['answer']; t = a['type']
    maxw = w_mm * 3.6
    q = f'<div class="q">{esc(it["prompt"])}</div>' if t != 'sign' else ''
    pic = ''
    if it.get('picture'):
        if it['skill'] == 'time' or 'class="aclock"' in it['picture']: ph, pw = h_px * 1.35, maxw * .62
        elif it['skill'] == 'shape': ph, pw = h_px * .75, maxw * .6
        else: ph, pw = h_px * .8, maxw * .92
        pic = f'<div class="vis">{fit_svg(it["picture"], pw, ph)}</div>'
    if t in ('digits', 'fraction'):
        body = q + pic + ans_line(a, size, key, w_mm)
    elif t == 'choice':
        opts = ''.join(f'<div class="opt"><span class="lt{" ok" if key and i == a["right"] else ""}">{"ABC"[i]}</span>{esc(o)}</div>'
                       for i, o in enumerate(a['options']))
        body = q + pic + f'<div class="ch">{opts}</div>'
    elif t == 'circle':
        if all(str(o).lstrip().startswith('<svg') for o in a['options']):
            comp = composite(a['options'], a['right'], key, box_aspect, stack=True if a.get('stack') else None)
            body = q + pic + f'<div class="comp">{fit_svg(comp, maxw, h_px * (.7 if pic else 1))}</div>'   # keep the item's own picture
        else:
            cells = ''
            for i, o in enumerate(a['options']):
                o2 = fit_svg(o, (maxw - 26 * len(a['options'])) / len(a['options']), h_px * .7) if str(o).startswith('<svg') else o
                cells += f'<div class="{"ok" if key and i == a["right"] else ""}">{o2}</div>'
            body = q + pic + f'<div class="circ{" stack" if a.get("stack") else ""}">{cells}</div>'
    elif t == 'sign':
        L, R = (f'{x:,}' if isinstance(x, int) else esc(x) for x in (a['left'], a['right_n']))
        body = f'<div class="q">{esc(it.get("prompt") or "Write <, > or =.")}</div>' + pic + f'<div class="sign">{L} <span>{esc(a["value"]) if key else ""}</span> {R}</div>'
    elif t == 'work':
        body = q + work_html(a, key)
    else:
        body = q
    return f'<div class="card"><span class="n">{n}</span>{body}</div>'


def page(title, sub, level, body, key, foot, tag=None):
    t = ''
    if key: t = f'<span class="tag" style="background:{RED}">Answer key</span>'
    if tag: t = f'<span class="tag" style="background:{BLUE}">{tag}</span>'
    lv = f'<span class="lvl">{level}</span>' if level else ''
    top = '' if tag else '<div class="top">Name:<span class="l"></span>Date:<span class="d"></span></div>'
    return (f'<div class="page">{top}{t}{lv}<h1>{esc(title)}</h1><div class="sub">{esc(sub)}</div><div class="rule"></div>'
            f'{body}' + (f'<div class="foot"><span>{esc(foot)}</span><span>Awsaj Academy</span></div>' if foot is not None else '') + '</div>')


def doc(title, pages):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{esc(title)}</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')


# ---------------------------------------------------------------- papers
def warm_page(W, key):
    g = W['grade']; size = BOXMM[g]
    nf = len(W['facts'])
    score = f'<span class="score">✓ <b>{nf if key else ""}</b> / {nf}</span>'
    body = f'<div class="band" style="background:{ORANGE}">Quick facts{score}</div>' + facts_row(W['facts'], g, key)
    cards = ''.join(card_html(nf + i + 1, c, size, key, 88, 215, 1.45) for i, c in enumerate(W['cards']))
    rows = ' '.join(f'{h:.1f}mm' for h in W.get('rows_mm') or [])
    body += f'<div class="grid fillg" style="margin-top:1mm;flex:none;grid-template-rows:{rows}">{cards}</div>'
    return page('Warm-up', W['title'], W['level'], body, key, f'{W["level"]}{" · key" if key else ""}')


def home_page(H, key):
    g = H['grade']; size = FIT.home_box(g)
    nf = len(H['facts'])
    hp = 78 if g in ('PK', 'K') else (80 if H['level'] == 'Support' else 80)
    if any(f.get('form') in ('div-bar', 'div-bracket') for f in H['facts']): hp -= 14   # taller fact cards: smaller pictures below
    cols = nf if g in ('PK', 'K') else (4 if nf == 8 else 3)
    body = (f'<div class="sec"><span class="t" style="background:{ORANGE}">1</span>Facts</div>' + facts_row(H['facts'], g, key, cols, 40 if H['level'] == 'Support' else 34, FIT.home_box(g)))
    n0 = nf
    ty = H['this_year']; bf = H['before']
    body += f'<div class="sec"><span class="t" style="background:{GREEN}">2</span>This year</div>'
    body += f'<div class="grid g3 fillg" style="flex:none;height:{H["rows_mm"][0]:.1f}mm">' + ''.join(card_html(n0 + i + 1, c, size, key, 58, hp, 1.15) for i, c in enumerate(ty)) + '</div>'
    body += f'<div class="sec"><span class="t" style="background:{PURPLE}">3</span>Before</div>'
    cls = 'g3' if len(bf) == 3 else ''
    w = 58 if len(bf) == 3 else 88
    body += f'<div class="grid {cls} fillg" style="flex:none;height:{H["rows_mm"][1]:.1f}mm">' + ''.join(card_html(n0 + len(ty) + i + 1, c, size, key, w, hp, 1.15 if w < 70 else 1.75) for i, c in enumerate(bf)) + '</div>'
    answers = [f['answer'] for f in H['facts']] + [ans_text(c) for c in ty + bf]
    fold = '  '.join(f'{i + 1}: {a}' for i, a in enumerate(answers))
    body += (f'<div class="fam">{FAMILY}<span class="fold">{esc(fold)}</span></div>')
    return page('Homework', H['title'], H['level'], f'<div class="hw" style="display:contents">{body}</div>', key, None)


def ans_text(c):
    a = c['answer']
    if a['type'] == 'digits': return (a.get('prefix') or '') + a['value'] + (' ' + a['unit'] if a.get('unit') else '')
    if a['type'] == 'choice': return 'ABC'[a['right']]
    if a['type'] == 'circle': return ['1st', '2nd', '3rd', '4th'][a['right']]
    if a['type'] in ('sign', 'fraction', 'work'): return a['value']
    return ''


def line(lab, txt): return f'<p><span class="lab">{lab}:</span>{txt}</p>'


def teacher(kind, P, slug):
    """P = {'Core': paper, 'Support': paper}. Same labels as the lesson notes: STUDENTS / SAY / DO / WATCH FOR / ELL / TIER 2."""
    C, Sp = P['Core'], P['Support']
    opts = '<div class="opts">' + ''.join(f'<span>{o}</span>' for o in OPTS) + '</div>'
    head = ('<p><b>On the site every problem has the lesson problem buttons</b> (the lesson code is reused; Show steps comes '
            'from the tools-frame branch):</p>' + opts)
    if kind == 'warm':
        nf_c, nf_s = len(C['facts']), len(Sp['facts'])
        b = ('<h2>Launch (1 minute)</h2>' + line('STUDENTS', 'Warm-up time. Pencils ready.')
             + line('SAY', '“Top row: quick facts. Then the big boxes.”')
             + line('DO', 'Give each student Core or Support (your choice per student).')
             + '<h2>Quick facts (2 minutes)</h2>'
             + line('SAY', '“Ready, go!” Stop at 2 minutes: “Pencils down.”')
             + line('DO', 'Read the answers. Students tick each fact, count the ticks and write the score in the ✓ box.')
             + line('SAY', '“Beat your own score.” No ranking, no race. Accuracy first, then speed.')
             + line('ELL / TIER 2', f'Support has {nf_s} facts with pictures that show the numbers. Fix a wrong fact with the strategy: '
                    '“Make 10”, “Double”, “Count on”.')
             + line('WATCH FOR', 'Finger counting on a fact from an earlier week: note it for the class “tricky” list.')
             + f'<h2>Review cards (2 minutes)</h2>')
        rows = ''
        for i, (c, s) in enumerate(zip(C['cards'], Sp['cards'])):
            rows += (f'<tr><td>{nf_c + i + 1} / {nf_s + i + 1}</td><td>{PART[c["part"]]}</td><td>{esc(c["teacher"]["say"])}</td>'
                     f'<td>{esc(c["teacher"]["stuck"])} Reteach: <i>{esc(c["reteach"])}</i>.</td></tr>')
        t = f'<table><tr><th>Box (Core / Support)</th><th>Part</th><th>SAY</th><th>WATCH FOR: if stuck, say or show … (reteach)</th></tr>{rows}</table>'
        last = len(C['cards'])
        e = ('<h2>Go over (1 minute)</h2>' + line('DO', 'Answer slides; Show steps for anyone who missed one. Students tick or fix in the box.')
             + line('DO', f'Box {nf_c + last} (Support {nf_s + last}) is today’s prerequisite. If 3 or more miss it, teach its reteach page before the lesson.')
             + line('DO', 'Record nothing. The warm-up is practice; the Weekly quiz is the assessment.'))
        body = head + b + t + e
    else:
        b = ('<h2>Send it home (end of the lesson, 2 minutes)</h2>'
             + line('SAY', '“Homework. 1 facts. 2 this year. 3 before.” Point to each colored number.')
             + line('DO', 'Choose Core or Support per student.')
             + line('DO', 'Family strip: 👀 look, ✏️ write, 👫 together. Answers upside down at the bottom; fold them under. '
                    'The QR code opens the read-aloud page only when the high-quality voice is ready.')
             + '<h2>When it comes back (next lesson, 3 minutes)</h2>'
             + line('DO', 'Students check part 1 with the answer slide and count their ticks (“beat your own score”).')
             + line('WATCH FOR', 'A missed prerequisite (part 2): reteach it in the next warm-up. A missed part 3: note the domain.')
             + line('DO', 'Record nothing. Homework is optional; nothing core depends on it.'))
        rows = ''
        nfc, nfs = len(C['facts']), len(Sp['facts'])
        cc = C['this_year'] + C['before']; ss = Sp['this_year'] + Sp['before']
        for i in range(max(len(cc), len(ss))):
            c = cc[i] if i < len(cc) else None; s = ss[i] if i < len(ss) else None
            ref = c or s
            nums = f'{nfc + i + 1 if c else "–"} / {nfs + i + 1 if s else "–"}'
            rows += (f'<tr><td>{nums}</td><td>{PART[ref["part"]]}</td><td>{esc(ref["teacher"]["say"])}</td>'
                     f'<td>{esc(ref["teacher"]["stuck"])} Reteach: <i>{esc(ref["reteach"])}</i>.</td></tr>')
        body = head + b + f'<h2>Each problem</h2><table><tr><th>Box (Core / Support)</th><th>Part</th><th>SAY</th><th>WATCH FOR: if stuck … (reteach)</th></tr>{rows}</table>'
    return page('Teacher wording', f'{C["title"]} · {C["grade"]} · week {C["week"]} (Standard)', None, f'<div class="tw">{body}</div>', False,
                'teacher', tag='Teacher')


def sources(kind, P):
    out = ''
    for lv in ('Core', 'Support'):
        X = P[lv]
        rows = ''
        k = 0
        for f in X['facts']:
            k += 1
            ex = f['expr'] if isinstance(f['expr'], str) else f'{f["expr"][0]} ÷ {f["expr"][1]} ({f["form"][4:]})'
            rows += f'<tr><td>{k}</td><td>Quick facts, {f["role"]}</td><td>{esc(ex)} = {f["answer"]}. {esc(f["stage_name"])} ({esc(f["src"])})</td></tr>'
        items = X['cards'] if kind == 'warm' else X['this_year'] + X['before']
        for c in items:
            k += 1
            src = c['source_title'] + (f' ({c["source_grade"]})' if c.get('source_step') else '')
            rows += f'<tr><td>{k}</td><td>{PART[c["part"]]}</td><td>{esc(src)}. Answer: {esc(ans_text(c))}. {esc(c["mistakes"])}</td></tr>'
        out += f'<h2>{lv}</h2><table><tr><th>#</th><th>Part</th><th>Source, answer, the mistake behind wrong answers</th></tr>{rows}</table>'
    return page('Sources and mistakes', P['Core']['title'], None, f'<div class="tw src">{out}</div>', False, 'teacher', tag='Teacher')


def _fact_item(n, f, slug, kind):
    e, form = f['expr'], f.get('form', '')
    if form.startswith('div'):
        a, b = e; prompt = f'{a:,} ÷ {b:,} ='
        display = {'div-sign': 'sign', 'div-bar': 'fraction-bar', 'div-bracket': 'long-division-bracket'}[form]
    elif form == 'count':
        prompt, display = 'How many?', 'picture'
    elif form == 'mental':
        # a mental skill (MIXED_SKILLS.md). The blank at the end: one line like any fact ("553 + 10 ="). The blank
        # anywhere else: "Fill in the box." over the sentence with the box in it, so the card does not print the
        # sentence twice (the prompt and its answer line). No blank ("100 more than 971"): the box after it.
        line = e.replace('□', '___').strip()
        if line.endswith('= ___') and line.count('___') == 1: prompt, display = line[:-4].rstrip(), 'sign'
        elif '___' in line: prompt, display = ('Write <, > or =.' if str(f['answer']) in ('<', '>', '=') else 'Fill in the box.'), 'sentence'
        else: prompt, display = line, 'sign'
    elif form == 'seq':
        # a counting sequence ("20, 30, 40,"; M13, Tim 10 Dec, option B): the answer box sits IN the sequence at the
        # missing place, on one line with the numbers ("20, 30, 40, [box]"), never apart from them; the paper player draws
        # the line with its box in the question line (paper.js seqFact)
        prompt, display = e, 'seq'
    else:
        prompt, display = f'{e} =', 'sign'
    line = e.replace('□', '___').strip() if form == 'mental' else f'{e.rstrip()} ___' if form == 'seq' else prompt
    said = line if display == 'sentence' else prompt
    it = {'id': f'{slug}-{kind}-f{n}', 'n': n, 'prompt': prompt, 'kind': 'number', 'boxes': ndig(f['answer']),
          'display': display, 'read_aloud': f'Say: "{said.replace("___", "blank").replace("=", "equals").replace("÷", "divided by").replace("×", "times")}"',
          'teacher': {'say': f'{f["stage_name"]} ({f["role"]}).'}, 'answer_line': line if display in ('sentence', 'seq') else None,
          'fluency': {'stage': f['stage'], 'name': f['stage_name'], 'source': f['src'], 'role': f['role']},
          'answer': f['answer'], 'paper_answer': f['answer']}
    svg, ph = fact_pic_paper(f, slug.split('-')[0] in ('pk', 'k'))
    if svg: it['svg'] = svg
    if ph: it['pic_mm'] = ph          # the player draws it this tall inside the facts grid (PK4 to G2: beside the box when both fit)
    if ph and f.get('pic_span', 1) > 1: it['pic_span'] = f['pic_span']   # the scheduler's choice (scheduler._widen_facts): 2 columns, the box beside the picture
    st = f['steps'] if f.get('steps') else STEPS.steps_fact(f)
    it['steps'] = STEPS.as_strings(st); it['steps_detail'] = st
    return it


def _item(n, c, slug, kind):
    a = c['answer']; t = a['type']
    it = {'id': f'{slug}-{kind}-{n}', 'n': n, 'prompt': c['prompt'], 'read_aloud': f'Say: "{c["read_aloud"]}"',
          'source_lesson': {'title': c['source_title'], 'url': f'lessons/{c["source_step"]}/' if c.get('source_step') else None, 'problem': PART[c['part']]},
          'teacher': {'say': c['teacher']['say'], 'if_stuck': (c['teacher'].get('stuck') or 'Read it together. Show it with objects or a drawing.') + f' Reteach: {c["reteach"]}.',
                      'ell': c['teacher'].get('ell') or 'Point to the picture and say the question slowly. Accept pointing or one word.',
                      'tier2': c['teacher'].get('tier2') or 'Use the Support paper. Build it with objects first, then answer.'},
          'part': c['part']}
    if c.get('picture'): it['svg'] = c['picture']
    if t == 'digits':
        v = a['value']
        k = 'time' if ':' in v else 'money' if a.get('prefix') in ('$', 'QR') or a.get('unit') in ('¢', 'QR') else 'measure' if a.get('unit') else 'number'
        it.update(kind=k, boxes=ndig(v), answer=v, paper_answer=v)
        if a.get('unit') or a.get('prefix'):
            it['answer_line'] = ((a.get('prefix') or '') + ' ___ ' + (a.get('unit') or '')).strip()
            it['answer_full'] = ans_text(c)
    elif t == 'fraction':
        it.update(kind='fraction', answer=a['value'], paper_answer=a['value'])
        m = re.match(r'\s*(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)\s*$', str(a['value']))
        if m: it['frac_boxes'] = [len(m.group(1) or ''), len(m.group(2)), len(m.group(3))]   # whole, top, bottom: stacked boxes
    elif t == 'work':
        it.update(kind={'circle': 'circle', 'number': 'number'}.get(a['kind'], 'text'), work=a['work'], answer=a['value'],
                  paper_answer=a['value'], answer_full=a['full'])
        if a.get('choices'): it['choices'] = a['choices']
        if a.get('box_answers'): it['box_answers'] = a['box_answers']
        if a.get('pick_answers'): it['pick_answers'] = a['pick_answers']
        if a['kind'] == 'number' and len(a.get('box_answers') or []) == 1: it['boxes'] = ndig(a['value'])
        it['nowrite'] = {'mode': 'point' if a.get('choices') or a.get('pick_answers') else 'say'}
        # no work line and a fraction answer ("2/6 + 1/6 ="): a fraction answer box (top box, bar, bottom box), not one box
        fm = re.match(r'\s*(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)\s*$', str(a['value']))
        if not str(a.get('work') or '').strip() and fm and not a.get('choices') and not a.get('pick_answers'):
            it.pop('work', None)
            it.update(kind='fraction', frac_boxes=[len(fm.group(1) or ''), len(fm.group(2)), len(fm.group(3))])
    elif t == 'choice':
        it.update(kind='choice', choices=a['options'], answer=a['options'][a['right']], paper_answer='ABC'[a['right']],
                  mistakes={o: c['mistakes'] for i, o in enumerate(a['options']) if i != a['right']})
    elif t == 'circle':
        it.update(kind='circle', choices=a['options'], answer=a['right'], paper_answer=['1st', '2nd', '3rd', '4th'][a['right']],
                  layout='stack' if a.get('stack') else 'side-by-side', mistakes=c['mistakes'])
    elif t == 'sign':
        it.update(kind='text', answer_line=' ___ '.join(f'{x:,}' if isinstance(x, int) else str(x) for x in (a['left'], a['right_n'])), answer=a['value'], paper_answer=a['value'])
    it['mistakes'] = it.get('mistakes') or c['mistakes']
    # the answer box drawn in the picture IS the answer place (Tim, 5 Dec, night): no second answer box on the paper; a
    # fraction answer there is a fraction slot (top box, bar, bottom box), never one box (warmup/slots.py)
    if it.get('svg') and SLOTS.slots(it['svg']) and t in ('digits', 'fraction') and not it.get('answer_line'):
        if it.get('frac_boxes'): it['svg'] = SLOTS.frac_slot(it['svg'], it['frac_boxes'])
        it['inline_answer'] = True
    if c.get('steps'): st = c['steps']
    elif t == 'work':
        st = [STEPS.S(f'Box {i + 1}.', x) for i, x in enumerate(a.get('box_answers') or [])] + [STEPS.S('The answer.', a['full'])]
    else:
        try: st = STEPS.steps_item(c)
        except Exception: st = [STEPS.S('The answer.', ans_text(c))]
    it['steps'] = STEPS.as_strings(st); it['steps_detail'] = st
    if c.get('fallback'): it['fallback'] = True
    return it


# the optional extra page (Tim, 6 Dec): a homework or warm-up that cannot fit one page at its smallest moves its last
# question or questions to "Page 2: extra (optional)", with its own score and key, so the main paper is one page.
# extra_page.json: {"<slug>|homework|Core": <how many of the last questions>}, set from the print audit (pack_audit.js).
EXTRA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extra_page.json')


def extra_page(P, k):
    """Move the paper's last k questions (never a fluency row) into sections marked "extra": true, each under its own
    section title (the paper player prints them on their own page). Returns P."""
    secs = []
    for s in P['sections']:      # already split: put them back first
        if s.get('extra') and secs and secs[-1]['title'] == s['title']: secs[-1]['items'].extend(s['items'])
        else: secs.append({k2: v for k2, v in s.items() if k2 != 'extra'})
    moved = []
    for s in reversed(secs):
        while s['items'] and len(moved) < k and 'fluency' not in s['items'][-1]:
            moved.insert(0, (s['title'], s.get('color'), s['items'].pop()))
        if len(moved) >= k or (s['items'] and 'fluency' in s['items'][-1]):
            break
    out = [s for s in secs if s['items']]
    for t, c, it in moved:
        if out and out[-1].get('extra') and out[-1]['title'] == t: out[-1]['items'].append(it)
        else: out.append({'title': t, 'color': c, 'extra': True, 'items': [it]})
    P['sections'] = out
    return P


def extra_count(slug, kind, level):
    try:
        with open(EXTRA_FILE) as f: E = json.load(f)
    except (OSError, ValueError):
        return 0
    return int(E.get(f'{slug}|{"warmup" if kind == "warm-up" else "homework"}|{level}', 0))


def paper_json(kind, X, slug):
    """The paper player's generic shape (handoff/assessment-player/PAPER_ITEM_FORMAT.md, awsaj-paper/1)."""
    n = 0
    facts = []
    for f in X['facts']:
        n += 1; facts.append(_fact_item(n, f, slug, kind))
    if kind == 'warm-up':
        groups = [('Quick facts', ORANGE, facts), ('Review', BLUE, X['cards'])]
    else:
        groups = [('Facts', ORANGE, facts), ('This year', GREEN, X['this_year']), ('Before', PURPLE, X['before'])]
    sections = []
    for title, col, items in groups:
        out = []
        for c in items:
            if 'fluency' in c: out.append(c); continue
            n += 1; out.append(_item(n, c, slug, kind))
        sections.append({'title': title, 'color': col, 'items': out})
    base = f'handoff/warmup-audit/pilot/papers/{slug}/{"warmup" if kind == "warm-up" else "homework"}.html'
    teacher = ({'launch': ['Say: "Warm-up time. Pencils ready."', 'Say: "Top row: quick facts. Then the big boxes."'],
                'routine': ['Quick facts: "Ready, go!" 2 minutes. Students tick and write their score: beat your own score.',
                            'Then the review cards: 2 minutes.'],
                'access': 'Point, say or write: every answer counts.',
                'going_over': 'Show answer, one step at a time. The last card is today\'s prerequisite: if 3 or more miss it, reteach it first.',
                'next': ['Note facts students count on fingers for the class tricky list.']}
               if kind == 'warm-up' else
               {'launch': ['Say: "Homework. 1 facts. 2 this year. 3 before."'],
                'routine': ['Send it home at the end of the lesson; check part 1 together next lesson.'],
                'access': 'Point, say or write: every answer counts.',
                'going_over': 'Show answer for parts 2 and 3; reteach a missed prerequisite in the next warm-up.',
                'next': ['Homework is optional: record nothing.']})
    P = {'format': 'awsaj-paper/1',
         'paper': {'kind': kind, 'title': 'Warm-up' if kind == 'warm-up' else 'Homework', 'subtitle': f'{X["title"]} · {X["level"]}',
                   'grade': X['grade'], 'level': X['level'], 'html': base, 'minutes': 5 if kind == 'warm-up' else 15,
                   'fluency_week': X['week'], 'teacher': teacher},
         'sections': sections}
    return extra_page(P, extra_count(slug, kind, X['level']))


# US spelling (handoff rules) for text the papers print; many lesson titles keep UK spelling ("Recognise a half"), and
# their slugs and links keep it too (never inside a word joined by - or /, so URLs and slugs are untouched)
_US = {'recognise': 'recognize', 'recognised': 'recognized', 'recognising': 'recognizing', 'subitise': 'subitize',
       'subitising': 'subitizing', 'unitising': 'unitizing', 'visualise': 'visualize', 'organise': 'organize',
       'analogue': 'analog', 'millilitres': 'milliliters', 'millilitre': 'milliliter', 'litres': 'liters', 'litre': 'liter',
       'centimetres': 'centimeters', 'centimetre': 'centimeter', 'kilometres': 'kilometers', 'kilometre': 'kilometer',
       'millimetres': 'millimeters', 'millimetre': 'millimeter', 'metres': 'meters', 'metre': 'meter', 'colour': 'color',
       'colours': 'colors', 'centre': 'center', 'favourite': 'favorite', 'grey': 'gray', 'neighbour': 'neighbor'}
_US_RE = re.compile(r'(?<![\w/-])(' + '|'.join(sorted(_US, key=len, reverse=True)) + r')(?![\w/-])', re.I)


def us_spell(x, key=None):
    """x with UK spellings in its printed text made US; ids, slugs, links and file paths left as they are."""
    if isinstance(x, str):
        if key in ('url', 'src', 'html', 'slug', 'id', 'lesson'): return x
        return _US_RE.sub(lambda m: (lambda w: w[0].upper() + w[1:] if m.group(1)[0].isupper() else w)(_US[m.group(1).lower()]), x)
    if isinstance(x, list): return [us_spell(v) for v in x]
    if isinstance(x, dict): return {k: us_spell(v, k) for k, v in x.items()}
    return x


def strip_svg(it):
    """Item JSON for the player: pictures stay as SVG strings; nothing else is HTML."""
    return it


def build(slug, out=OUT, week=None, folder=None):
    """week: print the papers for another school week (the Quick facts follow the week; the review cards follow the lesson)."""
    d = os.path.join(out, 'papers' if not folder else folder, slug if not week else f'{slug}-week{week}'); os.makedirs(d, exist_ok=True)
    Wp = {lv: S.warmup(slug, lv, week=week) for lv in ('Core', 'Support')}
    Hp = {lv: S.homework(slug, lv, week=week) for lv in ('Core', 'Support')}
    t = Wp['Core']['title']
    open(os.path.join(d, 'warmup.html'), 'w', encoding='utf-8').write(doc(f'{t}: Warm-up', [
        warm_page(Wp['Core'], False), warm_page(Wp['Support'], False), warm_page(Wp['Core'], True), warm_page(Wp['Support'], True),
        teacher('warm', Wp, slug), sources('warm', Wp)]))
    open(os.path.join(d, 'homework.html'), 'w', encoding='utf-8').write(doc(f'{t}: Homework', [
        home_page(Hp['Core'], False), home_page(Hp['Support'], False), home_page(Hp['Core'], True), home_page(Hp['Support'], True),
        teacher('home', Hp, slug), sources('home', Hp)]))
    for lv in ('Core', 'Support'):
        for kind, X in (('warm-up', Wp[lv]), ('homework', Hp[lv])):
            fn = f'{"warmup" if kind == "warm-up" else "homework"}-{lv.lower()}.json'
            json.dump(us_spell(paper_json(kind, X, slug)), open(os.path.join(d, fn), 'w', encoding='utf-8'),
                      ensure_ascii=False, separators=(',', ':'))
    return d


def index(out=OUT):
    """Mockup of the lesson row, Option A (Tim, 4 Dec): a 4-part switch Warm-up | Lesson | Exit ticket | Homework (Lesson
    selected by default); tapping a part pops up PDF, Slides and Print. Only the Warm-up and Homework PDFs link here."""
    P = D.prereq()
    rows, cur = '', None
    for slug, unit, kind in D.cpv_lessons():
        u = D.units()[unit]
        if unit != cur:
            cur = unit
            rows += f'<h2>{esc(u["grade"])} · {esc(u["name"])} <small>({unit})</small></h2>'
        t = P[slug]['title']
        steps = u['steps']
        pos = f'Lesson {steps.index(slug) + 1} of {len(steps)}' if slug in steps else 'Rung step'
        rows += (f'<div class="lrow"><div class="lt"><b>{esc(t)}</b><span>Unit: {esc(u["name"])} · W{D.week_of(slug) or "?"} · {pos}</span></div>'
                 f'<div class="sw" data-slug="{slug}"><button data-p="warmup">☀️ Warm-up</button><button data-p="lesson" class="on">📘 Lesson</button>'
                 f'<button data-p="exit">✅ Exit ticket</button><button data-p="homework">🏠 Homework</button></div>'
                 f'<button class="grp">👥 Group</button></div>')
    page_ = INDEX_HTML.replace('@@ROWS@@', rows)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page_)


INDEX_HTML = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Warm-up pilot</title><style>
body{font-family:system-ui,sans-serif;margin:0;background:#f7f5f0;color:#1d1d1d}
.wrap{max-width:1040px;margin:0 auto;padding:16px}
h1{font-size:22px} h2{font-size:16px;margin:22px 0 8px;color:#0F7C7A} h2 small{color:#888;font-weight:400}
.note{background:#fff8e1;border:1px solid #e0c66a;padding:8px 12px;border-radius:8px;font-size:14px;line-height:1.45}
.lrow{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #e4e0d6;border-radius:14px;padding:10px 14px;margin:8px 0;flex-wrap:wrap;position:relative}
.lt{flex:1;min-width:200px;display:flex;flex-direction:column} .lt b{font-size:16px} .lt span{font-size:12.5px;color:#666}
.sw{display:inline-flex;border:1px solid #d6d2c8;border-radius:12px;overflow:hidden;background:#fff}
.sw button{border:0;border-right:1px solid #e4e0d6;background:#fff;padding:7px 12px;font-size:14px;cursor:pointer}
.sw button:last-child{border-right:0} .sw button.on{background:#1d1d1d;color:#fff}
.grp{border:1px solid #d6d2c8;border-radius:12px;background:#fff;padding:7px 12px;font-size:14px}
.pop{position:absolute;z-index:5;background:#fff;border:1.5px solid #1d1d1d;border-radius:14px;padding:7px;display:flex;gap:7px;box-shadow:0 6px 18px rgba(0,0,0,.12)}
.pop a,.pop span{border:1px solid #d6d2c8;border-radius:10px;padding:6px 12px;font-size:14px;color:#1d1d1d;text-decoration:none;background:#fff}
.pop .dim{color:#aaa}
@media (max-width:640px){.sw button{padding:6px 7px;font-size:12.5px}}
</style></head><body><div class="wrap">
<h1>Counting and Place Value: lesson rows with Warm-up and Homework (mockup)</h1>
<p class="note">Option A (Tim, 4 Dec): the row keeps its look; a 4-part switch <b>Warm-up | Lesson | Exit ticket | Homework</b> replaces Sheet and Slides
(Lesson is selected by default). Tap a part: <b>PDF, Slides, Print</b> pop up. Warm-up and Homework are the same paper whatever the pacing;
their PDF opens Core, Support, both keys, teacher wording and sources. In this mockup only those two PDFs link; the rest is wired by the
player helper (<code>assessment-player</code>), which also adds the "Warm-up › Lesson › Exit ticket › Homework" strip in the player.</p>
@@ROWS@@</div>
<script>
document.addEventListener('click', function (e) {
  var b = e.target.closest('.sw button');
  document.querySelectorAll('.pop').forEach(function (p) { p.parentNode.removeChild(p); });
  if (!b) return;
  var sw = b.parentElement, slug = sw.dataset.slug, part = b.dataset.p;
  sw.querySelectorAll('button').forEach(function (x) { x.classList.toggle('on', x === b); });
  var pdf = part === 'warmup' ? 'papers/' + slug + '/warmup.html' : part === 'homework' ? 'papers/' + slug + '/homework.html' : null;
  var pop = document.createElement('div'); pop.className = 'pop';
  pop.innerHTML = (pdf ? '<a href="' + pdf + '">📄 PDF</a>' : '<span class="dim">📄 PDF</span>') + '<span class="dim">▶ Slides</span><span class="dim">🖨 Print</span>';
  var row = sw.closest('.lrow'); row.appendChild(pop);
  pop.style.left = b.offsetLeft + 'px'; pop.style.top = (b.offsetTop + b.offsetHeight + 6) + 'px';
  e.stopPropagation();
});
</script></body></html>"""


def main(argv):
    """python3 -m warmup.render [--out DIR] [--grade G2] [--bank cpv] [--json-only] [slug ...]
    Default: every lesson. Writes <out>/papers/<slug>/ (HTML for checks and screenshots, JSON for landing)."""
    from . import catalog as C
    out, grade, bank, slugs = OUT, None, None, []
    it = iter(argv)
    for a in it:
        if a == '--out': out = os.path.abspath(next(it))
        elif a == '--grade': grade = next(it)
        elif a == '--bank': bank = next(it)
        else: slugs.append(a)
    slugs = slugs or C.slugs(grade, bank)
    bad = []
    for s_ in slugs:
        try: build(s_, out)
        except Exception as e:
            bad.append(f'{s_}: {type(e).__name__}: {e}')
    print('built', len(slugs) - len(bad), 'lessons into', os.path.join(out, 'papers'), f'; {len(bad)} failed')
    for b in bad: print('  FAILED', b)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
