"""Shared drawing and text helpers for the G2 multiplication lessons (WRM Y3 Autumn Block 3):
Multiples of 2, Multiples of 5 and 10, Multiply by 3, The 3 times-table, Multiply by 4.
Not a lesson (the leading underscore keeps it from auto-loading)."""
import svg
from lessons import BOX, SBOX
from defs.g2_the_4_times_table import array, track4, two_tracks, facts4, mult  # noqa: F401 (re-exported)
from defs.g2_doubling_and_halving import _ctr, _w, _h  # noqa: F401
from defs.g2_reasoning_about_multiplication import label, compare, draw_box  # noqa: F401

F = 'font-family="Andika, sans-serif"'
RED, BLUE, YEL, GRN, TEAL, ORG = "#e04a3a", "#2f86d6", "#f2c300", "#3a9a4a", "#1f8a8a", "#f08a24"

# counter positions inside one group, as fractions of the group box (dice-like, easy to subitise)
_POS = {
    1: [(.5, .5)], 2: [(.3, .5), (.7, .5)], 3: [(.29, .66), (.5, .3), (.71, .66)],
    4: [(.31, .31), (.69, .31), (.31, .69), (.69, .69)], 5: [(.27, .27), (.73, .27), (.5, .5), (.27, .73), (.73, .73)],
    6: [(.27, .25), (.73, .25), (.27, .5), (.73, .5), (.27, .75), (.73, .75)],
}


def groups(n, per, r=10, color=BLUE, per_row=6, gap=14, shape="plate"):
    """n equal groups (plates or pots), each holding `per` counters in a dice pattern (per = 1..6 or 10)."""
    S = 4.6 * r + 12 if per <= 4 else 5 * r + 16
    if per == 10:
        W, H = 5 * 2.3 * r + 16, 2 * 2.3 * r + 16
    else:
        W = H = S
    body = ""
    for g in range(n):
        x0 = 4 + (g % per_row) * (W + gap)
        y0 = 4 + (g // per_row) * (H + gap)
        if shape == "plate" and per != 10:
            body += f'<circle cx="{x0+W/2}" cy="{y0+H/2}" r="{W/2}" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        else:
            body += f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" rx="10" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        if per == 10:
            pts = [((c + .5) / 5, (rr + .5) / 2) for rr in range(2) for c in range(5)]
            pad = 8
            for fx, fy in pts:
                body += f'<circle cx="{x0+pad+fx*(W-2*pad)}" cy="{y0+pad+fy*(H-2*pad)}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.3"/>'
        else:
            for fx, fy in _POS[per]:
                body += f'<circle cx="{x0+fx*W}" cy="{y0+fy*H}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.3"/>'
    cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return svg._svg(8 + cols * W + (cols - 1) * gap, 8 + rows * H + (rows - 1) * gap, body)


def jumps(step, n, blanks=(), unit=None, show=None, arcs=True, start=0):
    """number line from `start` with a tick at every multiple of `step` up to n jumps, arcs labelled +step.
    blanks = jump numbers (1..n) whose label is an empty box to write in. show = how many arcs to draw (default n)."""
    unit = unit or (64 if n <= 6 else 52)
    show = n if show is None else show
    L = 22; y = 84
    body = f'<line x1="{L-8}" y1="{y}" x2="{L+n*unit+8}" y2="{y}" stroke="#222" stroke-width="2.4"/>'
    for i in range(n + 1):
        x = L + i * unit; v = start + i * step
        body += f'<line x1="{x}" y1="{y-10}" x2="{x}" y2="{y+10}" stroke="#222" stroke-width="2.2"/>'
        if i in blanks:
            body += f'<rect x="{x-20}" y="{y+16}" width="40" height="34" fill="white" stroke="#222" stroke-width="2"/>'
        else:
            body += f'<text x="{x}" y="{y+40}" {F} font-size="22" text-anchor="middle">{v}</text>'
    if arcs:
        for i in range(show):
            x1, x2 = L + i * unit, L + (i + 1) * unit
            body += (f'<path d="M{x1+3},{y-6} Q{(x1+x2)/2},{y-58} {x2-3},{y-6}" fill="none" stroke="{TEAL}" stroke-width="2.4"/>'
                     f'<text x="{(x1+x2)/2}" y="{y-38}" {F} font-size="15" fill="{TEAL}" text-anchor="middle">+{step}</text>')
    out = svg._svg(L + n * unit + 22, y + 56, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if blanks else out


def bar(per, n, whole=None, w=None, h=44, color="#d6ecd0"):
    """bar model: n equal parts of `per`; whole written above (None = a box to fill, '' = nothing)."""
    w = w or min(52 * n, 440)
    pw = w / n; top = 46
    body = (f'<line x1="4" y1="{top-10}" x2="{4+w}" y2="{top-10}" stroke="#222" stroke-width="2"/>'
            f'<line x1="4" y1="{top-16}" x2="4" y2="{top-4}" stroke="#222" stroke-width="2"/>'
            f'<line x1="{4+w}" y1="{top-16}" x2="{4+w}" y2="{top-4}" stroke="#222" stroke-width="2"/>')
    if whole is None:
        body += f'<rect x="{4+w/2-22}" y="2" width="44" height="30" fill="white" stroke="#222" stroke-width="2"/>'
    elif whole != '':
        body += f'<text x="{4+w/2}" y="26" {F} font-size="22" font-weight="700" text-anchor="middle">{whole}</text>'
    for i in range(n):
        x = 4 + i * pw
        body += (f'<rect x="{x}" y="{top}" width="{pw}" height="{h}" fill="{color}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+pw/2}" y="{top+h/2+8}" {F} font-size="21" text-anchor="middle">{per}</text>')
    out = svg._svg(w + 8, top + h + 4, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if whole is None else out


def hsq(upto=50, shade=(), ring=(), cell=34, write=False, fill="#fde2a7"):
    """hundred square (1..upto) with big cells. shade = numbers filled, ring = numbers circled.
    write=True marks it as a picture students colour in."""
    body = ""
    for i in range(upto):
        v = i + 1; c, r = i % 10, i // 10
        x, y = 2 + c * cell, 2 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill if v in shade else "white"}" stroke="#444" stroke-width="1.4"/>'
        body += f'<text x="{x+cell/2}" y="{y+cell/2+6}" {F} font-size="{15 if v < 100 else 12}" text-anchor="middle">{v}</text>'
        if v in ring:
            body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell/2-3}" fill="none" stroke="{RED}" stroke-width="2.4"/>'
    rows = (upto + 9) // 10
    out = svg._svg(4 + 10 * cell, 4 + rows * cell, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out


def coins(vals, r10=24, r5=27, gap=10, per_row=8):
    """US coins as labelled circles: 10 = dime (small), 5 = nickel (bigger), 1 = penny, 25 = quarter."""
    rad = {1: 22, 5: r5, 10: r10, 25: 31}
    fill = {1: "#e3a36b", 5: "#d9dde2", 10: "#d9dde2", 25: "#d9dde2"}
    body, x, y, rowH = "", 4, 4, 2 * max(rad[v] for v in vals)
    for k, v in enumerate(vals):
        if k and k % per_row == 0:
            x = 4; y += rowH + gap
        R = rad[v]
        cx, cy = x + R, y + rowH / 2
        body += (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{fill[v]}" stroke="#555" stroke-width="2"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="{R-5}" fill="none" stroke="#999" stroke-width="1.2"/>'
                 f'<text x="{cx}" y="{cy+7}" {F} font-size="19" font-weight="700" text-anchor="middle">{v}¢</text>')
        x += 2 * R + gap
    rows = (len(vals) + per_row - 1) // per_row
    W = max(sum(2 * rad[v] + gap for v in vals[i:i + per_row]) for i in range(0, len(vals), per_row))
    return svg._svg(W + 4, 8 + rows * rowH + (rows - 1) * gap, body)


def chain(vals, labels, w=62, h=50):
    """a chain of boxes joined by labelled arrows, e.g. 7 -double-> 14 -double-> 28. None = blank box."""
    body, x = "", 4
    aw = 92
    for i, v in enumerate(vals):
        body += f'<rect x="{x}" y="20" width="{w}" height="{h}" rx="8" fill="white" stroke="#222" stroke-width="2.2"/>'
        if v is not None:
            body += f'<text x="{x+w/2}" y="{20+h/2+9}" {F} font-size="26" text-anchor="middle">{v}</text>'
        x += w
        if i < len(vals) - 1:
            y = 20 + h / 2
            body += (f'<line x1="{x+6}" y1="{y}" x2="{x+aw-16}" y2="{y}" stroke="{TEAL}" stroke-width="3.5"/>'
                     f'<polygon points="{x+aw-18},{y-8} {x+aw-4},{y} {x+aw-18},{y+8}" fill="{TEAL}"/>'
                     f'<text x="{x+aw/2}" y="{y-12}" {F} font-size="16" font-weight="700" fill="{TEAL}" text-anchor="middle">{labels[i]}</text>')
            x += aw
    out = svg._svg(x + 4, h + 26, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if None in vals else out


def sort_box(heads, h=90, w=200):
    """an empty sorting table with headings, to write numbers in."""
    n = len(heads); body = ""
    for i, t in enumerate(heads):
        x = 3 + i * w
        body += (f'<rect x="{x}" y="3" width="{w}" height="34" fill="#d6ecd0" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+w/2}" y="27" {F} font-size="17" font-weight="700" text-anchor="middle">{t}</text>'
                 f'<rect x="{x}" y="37" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>')
    return svg._svg(n * w + 6, h + 42, body).replace('<svg ', '<svg data-write="1" ', 1)


def cards(nums, w=66, h=48, gap=12, per_row=None):
    """number cards in a row (or wrapped into rows of per_row)."""
    per_row = per_row or len(nums)
    body = ""
    for i, v in enumerate(nums):
        x = 3 + (i % per_row) * (w + gap); y = 3 + (i // per_row) * (h + gap)
        body += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#dbeafb" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+w/2}" y="{y+h/2+8}" {F} font-size="23" text-anchor="middle">{v}</text>')
    rows = (len(nums) + per_row - 1) // per_row
    return svg._svg(min(len(nums), per_row) * (w + gap) - gap + 6, rows * (h + gap) - gap + 6, body)


def sort_rows(heads, w=330, lw=130, h=56):
    """a sorting table as rows: the heading on the left, room to write on the right."""
    body = ""
    for i, t in enumerate(heads):
        y = 3 + i * h
        body += (f'<rect x="3" y="{y}" width="{lw}" height="{h}" fill="#d6ecd0" stroke="#222" stroke-width="2"/>'
                 f'<text x="{3+lw/2}" y="{y+h/2+6}" {F} font-size="17" font-weight="700" text-anchor="middle">{t}</text>'
                 f'<rect x="{3+lw}" y="{y}" width="{w-lw}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>')
    return svg._svg(w + 6, len(heads) * h + 6, body).replace('<svg ', '<svg data-write="1" ', 1)


def vis(pic):
    """a picture placed inside the work (sheet only; it still grows to fill the room)."""
    return f'<div class="vis">{pic}</div>'


def cols_array(rows, cols, extra=0, r=12, gap=32, color=BLUE, extra_color=YEL):
    """an array of `cols` columns of `rows`; the last `extra` columns in another colour (one more group)."""
    body = ""
    for j in range(cols):
        c = extra_color if j >= cols - extra else color
        for i in range(rows):
            body += f'<circle cx="{6+r+j*gap}" cy="{6+r+i*gap}" r="{r}" fill="{c}" stroke="#222" stroke-width="1.4"/>'
    return svg._svg(12 + 2 * r + (cols - 1) * gap, 12 + 2 * r + (rows - 1) * gap, body)


def roomy(pic):
    """give a key picture the sheet's bigger minimum height."""
    return pic if 'data-write' in pic[:120] else pic.replace('<svg ', '<svg data-write="1" ', 1)


def pw(pic, work, k=1):
    """picture left, writing right, inside the work (sheet only: exit slides show text only)."""
    return (f'<div class="pw"><div class="vis" style="flex:{k} 1 0">{pic}</div>'
            f'<div class="pwork" style="flex:1.25 1 0">{work}</div></div>')


def frame(t):
    return f'<p class="frame">{t}</p>'


def add_frame(k, total=True):
    """k boxes joined by + (repeated addition), then = box."""
    return frame(' + '.join([SBOX] * k) + (f' = {SBOX}' if total else ''))


def sentence(per):
    """There are ___ equal groups of <per>. ___ × <per> = ___"""
    return frame(f'There are {BOX} equal groups of {per}.') + frame(f'{BOX} × {per} = {BOX}')


SP = "&nbsp;" * 6
