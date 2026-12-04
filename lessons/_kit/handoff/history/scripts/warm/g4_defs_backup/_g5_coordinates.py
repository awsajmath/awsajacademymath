"""Shared drawings for the G5 coordinate and pattern lessons (W13): first-quadrant grids with labelled axes,
points to read or plot, across-then-up traces, ordered-pair write boxes, and two-row sequence tables with rule labels.
Not a lesson (the leading underscore stops auto-loading).

Colours: x (across) is blue, y (up) is red, on every grid, table and slide. Pattern A gives x; pattern B gives y.
Every drawing with a blank to fill gets data-write="1" so the sheet gives it more room."""
import re
from svg import _svg

_F = 'font-family="Andika, sans-serif"'
INK, GRIDC, AXIS = "#222", "#c9d3de", "#222"
XC, YC = "#2f6fd0", "#d62828"          # x / pattern A blue, y / pattern B red
XF, YF = "#dbe8fb", "#f8d7d4"
PT = "#1f3a93"
ORANGE, GREEN = "#e07b00", "#2e8b3a"


def _w(s, blank):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if blank else s


def _t(x, y, v, fs, col=INK, weight="400", anchor="middle", italic=False):
    it = ' font-style="italic"' if italic else ''
    return f'<text x="{x}" y="{y}" {_F} font-size="{fs}" font-weight="{weight}" fill="{col}" text-anchor="{anchor}"{it}>{v}</text>'


def _wh(s):
    return float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))


def _inner(s):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', s)


def hstack(*svgs, gap=30, top=False):
    """drawings side by side (g groups, not nested svg). Keeps data-write."""
    items = [(*_wh(s), _inner(s)) for s in svgs]
    H = max(h for w, h, _ in items)
    parts, x = "", 0
    for w, h, inner in items:
        parts += f'<g transform="translate({x},{0 if top else (H - h) / 2})">{inner}</g>'
        x += w + gap
    return _w(_svg(x - gap, H, parts), any('data-write' in s for s in svgs))


def vstack(*svgs, gap=16, center=True):
    items = [(*_wh(s), _inner(s)) for s in svgs]
    W = max(w for w, h, _ in items)
    parts, y = "", 0
    for w, h, inner in items:
        parts += f'<g transform="translate({(W - w) / 2 if center else 0},{y})">{inner}</g>'
        y += h + gap
    return _w(_svg(W, y - gap, parts), any('data-write' in s for s in svgs))


# ------------------------------------------------------------------ coordinate grid
def grid(xmax=10, ymax=10, xstep=1, ystep=1, cell=30, pts=(), lines=(), trace=None, hline=None, vline=None,
         write=False, fs=None, xcol=XC, ycol=YC, label_every=1, dot=7):
    """A first-quadrant grid. One square = xstep across and ystep up (use ystep=2 for a 0-24 axis).
    pts: (x, y) or (x, y, label) or (x, y, label, colour); a label may be '' for no label.
    lines: (list of (x, y), closed, colour) polylines joining points.
    trace: (x, y) draws the across arrow (orange) then the up arrow (green) from the origin.
    hline / vline: a highlighted line y = hline or x = vline.
    write=True marks the grid as a picture students plot on (data-write)."""
    nx, ny = int(round(xmax / xstep)), int(round(ymax / ystep))
    fs = fs or max(14, int(cell * 0.56))
    L, T, R, B = fs * 2.2, fs * 1.6, fs * 1.4, fs * 2.0      # margins: y labels, top arrow, x arrow, x labels
    W, Hh = nx * cell, ny * cell
    X = lambda v: L + v / xstep * cell
    Y = lambda v: T + Hh - v / ystep * cell
    b = f'<rect x="{L}" y="{T}" width="{W}" height="{Hh}" fill="#fff"/>'
    for i in range(nx + 1):
        b += f'<line x1="{L+i*cell}" y1="{T}" x2="{L+i*cell}" y2="{T+Hh}" stroke="{GRIDC}" stroke-width="1.3"/>'
    for j in range(ny + 1):
        b += f'<line x1="{L}" y1="{T+j*cell}" x2="{L+W}" y2="{T+j*cell}" stroke="{GRIDC}" stroke-width="1.3"/>'
    # axes with arrow heads
    ox, oy = L, T + Hh
    b += (f'<line x1="{ox}" y1="{oy}" x2="{ox+W+R*0.7}" y2="{oy}" stroke="{AXIS}" stroke-width="2.6"/>'
          f'<polygon points="{ox+W+R*0.7},{oy-6} {ox+W+R*0.7+11},{oy} {ox+W+R*0.7},{oy+6}" fill="{AXIS}"/>'
          f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{T-T*0.55}" stroke="{AXIS}" stroke-width="2.6"/>'
          f'<polygon points="{ox-6},{T-T*0.55} {ox},{T-T*0.55-11} {ox+6},{T-T*0.55}" fill="{AXIS}"/>')
    b += _t(ox + W + R * 0.7 + 4, oy + fs * 1.45, "x", fs * 1.1, xcol, "700", "middle", True)
    b += _t(ox - fs * 0.9, T - T * 0.55 + fs * 0.1, "y", fs * 1.1, ycol, "700", "middle", True)
    for i in range(0, nx + 1, label_every):
        v = i * xstep
        b += _t(X(v), oy + fs * 1.25, f"{v:g}", fs, xcol if i else INK)
    for j in range(label_every, ny + 1, label_every):
        v = j * ystep
        b += _t(L - fs * 0.45, Y(v) + fs * 0.36, f"{v:g}", fs, ycol, anchor="end")
    if hline is not None:
        b += f'<line x1="{L}" y1="{Y(hline)}" x2="{L+W}" y2="{Y(hline)}" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 5"/>'
    if vline is not None:
        b += f'<line x1="{X(vline)}" y1="{T}" x2="{X(vline)}" y2="{T+Hh}" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 5"/>'
    for ps, closed, col in lines:
        d = " ".join(f"{'M' if k == 0 else 'L'}{X(x)} {Y(y)}" for k, (x, y) in enumerate(ps)) + (" Z" if closed else "")
        b += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>'
    if trace:
        tx, ty = trace
        if tx:
            b += (f'<line x1="{X(0)}" y1="{Y(0)-1}" x2="{X(tx)-9}" y2="{Y(0)-1}" stroke="{ORANGE}" stroke-width="6"/>'
                  f'<polygon points="{X(tx)-12},{Y(0)-10} {X(tx)+2},{Y(0)-1} {X(tx)-12},{Y(0)+8}" fill="{ORANGE}"/>')
        if ty:
            b += (f'<line x1="{X(tx)}" y1="{Y(0)}" x2="{X(tx)}" y2="{Y(ty)+11}" stroke="{GREEN}" stroke-width="6"/>'
                  f'<polygon points="{X(tx)-9},{Y(ty)+13} {X(tx)},{Y(ty)-1} {X(tx)+9},{Y(ty)+13}" fill="{GREEN}"/>')
    for p in pts:
        x, y = p[0], p[1]
        lab = p[2] if len(p) > 2 else ""
        col = p[3] if len(p) > 3 else PT
        cx, cy = X(x), Y(y)
        b += f'<circle cx="{cx}" cy="{cy}" r="{dot}" fill="{col}" stroke="#fff" stroke-width="2"/>'
        if lab:
            lx = cx + dot + 3 if x < xmax - xstep * 0.6 else cx - dot - 3
            anc = "start" if x < xmax - xstep * 0.6 else "end"
            ly = cy - dot - 2 if y < ymax - ystep * 0.4 else cy + dot + fs
            b += (f'<text x="{lx}" y="{ly}" {_F} font-size="{fs*1.05:.0f}" font-weight="700" fill="{col}" text-anchor="{anc}" '
                  f'stroke="#fff" stroke-width="4" paint-order="stroke">{lab}</text>')
    return _w(_svg(L + W + R + 12, T + Hh + B, b), write)


def sketch(pts, corners=(), lines=(), w=330, h=250, fs=19, xmax=None, ymax=None):
    """Axes with no grid and no numbers (WRM's 'not to scale' sketch). pts: (x, y, text, colour, blank)
    where text is the coordinate label; blank=True draws '( □ , □ )' instead."""
    xmax = xmax or max(p[0] for p in pts) * 1.3
    ymax = ymax or max(p[1] for p in pts) * 1.3
    L, T = 30, 26
    X = lambda v: L + v / xmax * (w - L - 20)
    Y = lambda v: T + (h - T - 30) - v / ymax * (h - T - 30)
    b = (f'<line x1="{L}" y1="{Y(0)}" x2="{w-8}" y2="{Y(0)}" stroke="{AXIS}" stroke-width="2.6"/>'
         f'<polygon points="{w-8},{Y(0)-6} {w+3},{Y(0)} {w-8},{Y(0)+6}" fill="{AXIS}"/>'
         f'<line x1="{L}" y1="{Y(0)}" x2="{L}" y2="{T-6}" stroke="{AXIS}" stroke-width="2.6"/>'
         f'<polygon points="{L-6},{T-6} {L},{T-17} {L+6},{T-6}" fill="{AXIS}"/>'
         + _t(w - 2, Y(0) + 24, "x", fs * 1.1, XC, "700", italic=True) + _t(L - 16, T - 4, "y", fs * 1.1, YC, "700", italic=True))
    for ps, closed, col in lines:
        d = " ".join(f"{'M' if k == 0 else 'L'}{X(x)} {Y(y)}" for k, (x, y) in enumerate(ps)) + (" Z" if closed else "")
        b += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="{"" if col != "#999" else "7 5"}"/>'
    blank = False
    for x, y, text, col, bl in pts:
        cx, cy = X(x), Y(y)
        b += f'<circle cx="{cx}" cy="{cy}" r="7" fill="{col}" stroke="#fff" stroke-width="2"/>'
        ty = cy - 14 if y > ymax * 0.3 else cy + 30
        if bl:
            blank = True
            bw = 34
            b += _t(cx - bw - 14, ty, "(", fs * 1.3, INK) + _t(cx + bw + 14, ty, ")", fs * 1.3, INK) + _t(cx, ty, ",", fs * 1.3, INK)
            b += (f'<rect x="{cx-bw-8}" y="{ty-bw+4}" width="{bw}" height="{bw}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                  f'<rect x="{cx+8}" y="{ty-bw+4}" width="{bw}" height="{bw}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        else:
            b += _t(cx, ty, text, fs, INK, "700")
    return _w(_svg(w + 8, h, b), blank)


# ------------------------------------------------------------------ ordered pairs to write
def pair(label="", x=None, y=None, fs=28, bw=44):
    """'A ( □ , □ )' as one svg row. None = a box to write in; a value is written in its colour."""
    lw = fs * 0.9 * len(label) + (12 if label else 0)
    b = _t(2, fs + 8, label, fs, INK, "700", "start") if label else ""
    x0 = lw
    b += _t(x0 + 8, fs + 10, "(", fs * 1.25, INK)
    cx = x0 + 20
    for k, (v, col, fill) in enumerate([(x, XC, XF), (y, YC, YF)]):
        b += f'<rect x="{cx}" y="4" width="{bw}" height="{bw}" rx="4" fill="{"#fff" if v is None else fill}" stroke="{col}" stroke-width="2.4"/>'
        if v is not None:
            b += _t(cx + bw / 2, 4 + bw / 2 + fs * 0.36, v, fs, INK, "700")
        cx += bw
        if k == 0:
            b += _t(cx + 9, fs + 12, ",", fs * 1.2, INK)
            cx += 20
    b += _t(cx + 10, fs + 10, ")", fs * 1.25, INK)
    return _w(_svg(cx + 22, bw + 10, b), x is None or y is None)


def pair_list(items, gap=14, cols=1, colgap=36, fs=28, bw=44):
    """several pairs: items = [(label, x, y)]. Arranged in `cols` columns."""
    rows = [items[i::cols] for i in range(cols)]
    cs = [vstack(*[pair(l, x, y, fs, bw) for l, x, y in col], gap=gap, center=False) for col in rows if col]
    return hstack(*cs, gap=colgap, top=True)


def text_lines(lines, fs=24, w=None, gap=12, bold_first=False):
    """plain text lines as an svg (for a list of points beside a grid). '|' inside a line is ignored."""
    w = w or max(len(s) for s in lines) * fs * 0.55 + 10
    b = "".join(_t(4, (fs + gap) * (i + 1) - gap / 2, s, fs, INK, "700" if (bold_first and i == 0) else "400", "start")
                for i, s in enumerate(lines))
    return _svg(w, (fs + gap) * len(lines) + 4, b)


def answer_line(label, fs=24, w=230, box=True, bw=180):
    """'Shape: [__________]' as an svg row."""
    lw = len(label) * fs * 0.52 + 10
    b = _t(2, fs + 10, label, fs, INK, "700", "start")
    b += f'<rect x="{lw}" y="4" width="{bw}" height="{fs+16}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return _w(_svg(lw + bw + 4, fs + 24, b), True)


# ------------------------------------------------------------------ sequence tables
def seq_table(rows, cw=56, ch=56, hw=124, jumps=True, link=None, term_head=True, fs=30, head="Term", first=1,
              letters=("A", "B")):
    """Two-row (or one-row) sequence table. rows = [(rule, terms)], rule like 'Add 3' or 'Sam: add $2'
    (None = blank rule box). terms: values, None = blank cell. Row 1 is blue (pattern A), row 2 red (pattern B),
    each with a letter badge. jumps: '+ n' arcs over row 1 and under row 2 (read from the rule).
    link: a label on an orange arrow from row 1 down to row 2 at the right ('× 2'), '' = blank box, None = no arrow."""
    n = len(rows[0][1])
    cols = [(XC, XF), (YC, YF)]
    hh = 24 if term_head else 4
    jt = 32 if (jumps and rows[0][0] and re.search(r'\d', rows[0][0])) else 0
    top = hh + jt
    b = ""
    if term_head:
        b += _t(4 + hw / 2, 18, head, 18, "#666", "700")
        for i in range(n):
            b += _t(4 + hw + i * cw + cw / 2, 18, f"{i+first}", 18, "#666", "700")
    blank = False
    for r, (rule, terms) in enumerate(rows):
        col, fill = cols[r % 2]
        y = top + r * ch
        b += f'<rect x="4" y="{y}" width="{hw}" height="{ch}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        lx = 4 + 17
        if letters and len(rows) > 1:
            b += f'<circle cx="{lx}" cy="{y+ch/2}" r="11" fill="{col}"/>' + _t(lx, y + ch / 2 + 6, letters[r], 17, "#fff", "700")
            x0 = 4 + 32
        else:
            x0 = 8
        cx = (x0 + 4 + hw) / 2
        if rule is None:
            blank = True
            b += f'<rect x="{x0+2}" y="{y+8}" width="{4+hw-x0-10}" height="{ch-16}" rx="4" fill="#fff" stroke="{col}" stroke-width="2"/>'
        elif ":" in rule:
            nm, rl = [t.strip() for t in rule.split(":", 1)]
            b += _t(cx, y + ch / 2 - 4, nm, 21, col, "700") + _t(cx, y + ch / 2 + 18, rl, 19, col, "700")
        else:
            b += _t(cx, y + ch / 2 + 8, rule, 23 if len(rule) <= 6 else 20, col, "700")
        for i, v in enumerate(terms):
            x = 4 + hw + i * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            if v is None:
                blank = True
            else:
                v = str(v)
                f2 = fs if len(v) <= 2 else int(fs * (0.8 if len(v) == 3 else 0.66))
                b += _t(x + cw / 2, y + ch / 2 + f2 * 0.36, v, f2, INK, "700" if i == 0 else "400")
    H = top + len(rows) * ch
    if jumps:
        for r, (rule, terms) in enumerate(rows[:2]):
            m = re.search(r'(Add|add|Subtract|Multiply by|Times) \$?(\d+)', rule or "")
            if not m:
                continue
            lab = ("−" if m.group(1) == "Subtract" else "×" if m.group(1) in ("Multiply by", "Times") else "+") + " " + m.group(2)
            col = cols[r][0]
            for i in range(n - 1):
                x1 = 4 + hw + i * cw + cw * 0.58
                x2 = 4 + hw + (i + 1) * cw + cw * 0.42
                if r == 0:
                    y0 = top
                    b += (f'<path d="M{x1} {y0-2} Q{(x1+x2)/2} {y0-24} {x2} {y0-4}" fill="none" stroke="{col}" stroke-width="2"/>'
                          f'<polygon points="{x2-6},{y0-11} {x2+1},{y0-2} {x2+4},{y0-12}" fill="{col}"/>')
                    b += _t((x1 + x2) / 2, y0 - 19, lab, 18, col, "700")
                else:
                    y0 = top + 2 * ch
                    b += (f'<path d="M{x1} {y0+2} Q{(x1+x2)/2} {y0+24} {x2} {y0+4}" fill="none" stroke="{col}" stroke-width="2"/>'
                          f'<polygon points="{x2-6},{y0+11} {x2+1},{y0+2} {x2+4},{y0+12}" fill="{col}"/>')
                    b += _t((x1 + x2) / 2, y0 + 32, lab, 18, col, "700")
                    H = top + 2 * ch + 36
    W = 4 + hw + n * cw + 4
    if link is not None and len(rows) > 1:
        x0 = W + 4
        ya, yb = top + ch / 2, top + ch * 1.5
        b += (f'<path d="M{x0} {ya} Q{x0+26} {ya} {x0+26} {(ya+yb)/2} Q{x0+26} {yb} {x0+8} {yb}" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
              f'<polygon points="{x0+14},{yb-7} {x0+2},{yb} {x0+14},{yb+7}" fill="{ORANGE}"/>')
        if link == "":
            blank = True
            b += _t(x0 + 46, (ya + yb) / 2 + 10, "×", 30, ORANGE, "700")
            b += f'<rect x="{x0+62}" y="{(ya+yb)/2-25}" width="52" height="50" rx="4" fill="#fff" stroke="{ORANGE}" stroke-width="2.4"/>'
            W = x0 + 118
        else:
            b += _t(x0 + 34, (ya + yb) / 2 + 9, link, 26, ORANGE, "700", "start")
            W = x0 + 40 + len(link) * 14
    return _w(_svg(W, H + 4, b), blank)


def pairs_row(ps, fs=26, bw=40, per=5, gap=18, rowgap=12):
    """ordered pairs in a row (wraps after `per`): ps = [(x, y)], None = box."""
    rows = [ps[i:i + per] for i in range(0, len(ps), per)]
    rs = [hstack(*[pair("", x, y, fs, bw) for x, y in r], gap=gap) for r in rows]
    return vstack(*rs, gap=rowgap, center=False)


def big(s, mm=56):
    """reserve room on the sheet: a zero-width spacer makes the picture box at least `mm` tall, so the
    packer keeps room for it and the picture then grows to fill the box (keeping its shape)."""
    return f'<i class="gspace" style="float:left;flex:none;width:0;min-height:{mm}mm"></i>' + s


def axis_line(n=6, dot=None, vertical=False, unit=40, fs=20, col=None):
    """a single labelled axis 0..n (across, or up when vertical) with an optional dot."""
    col = col or (YC if vertical else XC)
    b = ""
    if not vertical:
        y = 20
        b += (f'<line x1="14" y1="{y}" x2="{24+n*unit}" y2="{y}" stroke="{AXIS}" stroke-width="2.6"/>'
              f'<polygon points="{24+n*unit},{y-6} {35+n*unit},{y} {24+n*unit},{y+6}" fill="{AXIS}"/>')
        for i in range(n + 1):
            x = 14 + i * unit
            b += f'<line x1="{x}" y1="{y-8}" x2="{x}" y2="{y+8}" stroke="{AXIS}" stroke-width="2"/>' + _t(x, y + 32, i, fs, col if i else INK)
        if dot is not None:
            b += f'<circle cx="{14+dot*unit}" cy="{y}" r="9" fill="{PT}" stroke="#fff" stroke-width="2"/>'
        return _svg(n * unit + 44, y + 40, b)
    x = 34
    H = n * unit + 30
    b += (f'<line x1="{x}" y1="{H}" x2="{x}" y2="14" stroke="{AXIS}" stroke-width="2.6"/>'
          f'<polygon points="{x-6},14 {x},3 {x+6},14" fill="{AXIS}"/>')
    for i in range(n + 1):
        y = H - i * unit
        b += f'<line x1="{x-8}" y1="{y}" x2="{x+8}" y2="{y}" stroke="{AXIS}" stroke-width="2"/>' + _t(x - 16, y + 7, i, fs, col if i else INK, anchor="end")
    if dot is not None:
        b += f'<circle cx="{x}" cy="{H-dot*unit}" r="9" fill="{PT}" stroke="#fff" stroke-width="2"/>'
    return _svg(x + 30, H + 12, b)
