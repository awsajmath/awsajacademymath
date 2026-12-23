"""Shared drawings for the G4 word-problem lessons (multiplication, division, remainders):
bar models, dots in equal groups with the remainder, the four remainder decision cards,
an 'adjust from 100' area bar, and calculation steps with write-in boxes."""
import math
import svg
from defs.g4_recognise_equivalent_fractions import _frac, F, BLUE, ORANGE
from defs._g4_fractions import eqm, row, col

GREEN = "#2E7D32"
LGREEN = "#cfe8cf"
LORANGE = "#fde3c0"


def _t(x, y, t, fs=22, w="700", fill="#222", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def _brace(x1, x2, y, up=True):
    """a square bracket line over (up) or under a bar."""
    d = -12 if up else 12
    return (f'<path d="M {x1:.1f} {y + d:.1f} L {x1:.1f} {y:.1f} L {x2:.1f} {y:.1f} L {x2:.1f} {y + d:.1f}" '
            f'fill="none" stroke="#222" stroke-width="2.5"/>')


def bar_model(parts, total=None, under=None, w=520, h=50, fs=26, fills=None, sizes=None):
    """A bar model. parts = labels of the cells ('…' = a gap cell, '?' = the unknown in orange).
    total = label over the whole bar ('?' allowed). under = label under the whole bar, such as '32 teams'.
    fills = list of colors per cell (default blue; '…' cells white). sizes = the true size of each cell, to draw it to scale."""
    n = len(parts)
    top = 46 if total is not None else 6
    x0, body = 8, ""
    weights = sizes or [0.6 if p == "…" else 1 for p in parts]
    unit = w / sum(weights)
    x = x0
    for i, p in enumerate(parts):
        cw = unit * weights[i]
        fill = (fills[i] if fills else (BLUE if p != "…" else "white"))
        if p == "?":
            fill = LORANGE if not fills else fill
        dash = ' stroke-dasharray="6 4"' if p == "…" else ""
        body += f'<rect x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2.5"{dash}/>'
        col_ = ORANGE if p == "?" else "#222"
        body += _t(x + cw / 2, top + h / 2 + fs * 0.36, p, fs + (6 if p == "?" else 0), fill=col_)
        x += cw
    if total is not None:
        body += _brace(x0, x0 + w, top - 10, True)
        body += f'<rect x="{x0 + w/2 - 70}" y="{top - 46}" width="140" height="34" fill="white"/>'
        body += _t(x0 + w / 2, top - 20, total, fs + (6 if total == "?" else 2), fill=ORANGE if total == "?" else "#222")
    H = top + h + 8
    if under:
        body += _brace(x0, x0 + w, top + h + 10, False)
        body += _t(x0 + w / 2, top + h + 46, under, fs)
        H = top + h + 58
    return svg._svg(w + 2 * x0, H, body)


def groups(total, size, r=10, per_col=None, max_row=8, write=False):
    """Dots in equal groups: every full group of `size` dots in a blue ring, the remainder dots orange in a dashed ring."""
    per_col = per_col or (size if size <= 3 else math.ceil(size / 2))
    cols = math.ceil(size / per_col)
    gw, gh = cols * (2 * r + 8) + 12, per_col * (2 * r + 8) + 12
    full, rem = divmod(total, size)
    boxes = [("g", size)] * full + ([("r", rem)] if rem else [])
    body, gap = "", 14
    for i, (kind, k) in enumerate(boxes):
        bx = 6 + (i % max_row) * (gw + gap)
        by = 6 + (i // max_row) * (gh + gap)
        stroke = "#1f6fb2" if kind == "g" else ORANGE
        dash = ' stroke-dasharray="7 5"' if kind == "r" else ""
        body += f'<rect x="{bx}" y="{by}" width="{gw}" height="{gh}" rx="12" fill="{"#eef5fb" if kind == "g" else "#fff6ea"}" stroke="{stroke}" stroke-width="3"{dash}/>'
        for j in range(k):
            cx = bx + 6 + r + 4 + (j // per_col) * (2 * r + 8)
            cy = by + 6 + r + 4 + (j % per_col) * (2 * r + 8)
            body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#1f6fb2" if kind == "g" else ORANGE}"/>'
    nb = len(boxes)
    W = 12 + min(nb, max_row) * (gw + gap) - gap
    H = 12 + math.ceil(nb / max_row) * (gh + gap) - gap
    s = svg._svg(W, H, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


# ---------------------------------------------------------------- the four remainder decisions
KINDS = [("up", "Round up", "Add 1 more"), ("drop", "Drop it", "Only full groups"),
         ("ans", "The answer", "How many left?"), ("share", "Share it", "Make a fraction")]


def _icon(kind, cx, cy):
    if kind == "up":
        return (f'<path d="M {cx} {cy - 24} L {cx + 20} {cy} L {cx + 8} {cy} L {cx + 8} {cy + 22} L {cx - 8} {cy + 22} L {cx - 8} {cy} L {cx - 20} {cy} Z" fill="{GREEN}"/>'
                + _t(cx + 40, cy + 9, "+1", 26, fill=GREEN))
    if kind == "drop":
        out = ""
        for j in range(3):
            out += f'<circle cx="{cx - 30 + j * 20}" cy="{cy}" r="8" fill="#1f6fb2"/>'
        out += f'<circle cx="{cx + 34}" cy="{cy}" r="8" fill="{ORANGE}"/>'
        out += f'<path d="M {cx + 22} {cy - 12} L {cx + 46} {cy + 12} M {cx + 46} {cy - 12} L {cx + 22} {cy + 12}" stroke="#C0392B" stroke-width="5" stroke-linecap="round"/>'
        return out
    if kind == "ans":
        return (f'<circle cx="{cx - 10}" cy="{cy}" r="9" fill="{ORANGE}"/><circle cx="{cx + 14}" cy="{cy}" r="9" fill="{ORANGE}"/>'
                f'<ellipse cx="{cx + 2}" cy="{cy}" rx="30" ry="20" fill="none" stroke="{GREEN}" stroke-width="4"/>')
    # share: a circle cut in half
    cx -= 14
    return (f'<circle cx="{cx}" cy="{cy}" r="22" fill="{LORANGE}" stroke="#222" stroke-width="2.5"/>'
            f'<line x1="{cx}" y1="{cy - 22}" x2="{cx}" y2="{cy + 22}" stroke="#222" stroke-width="2.5"/>'
            + _frac(cx + 46, cy, 1, 2, 20))


def card(kind, x=4, y=4, w=170, h=128, on=False):
    name, sub = {k: (a, b) for k, a, b in KINDS}[kind]
    stroke, sw = (GREEN, 5) if on else ("#7a8794", 2)
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{"#eef8ee" if on else "white"}" stroke="{stroke}" stroke-width="{sw}"/>'
    out += _icon(kind, x + w / 2 - 8, y + 36)
    out += _t(x + w / 2, y + 88, name, 20)
    out += _t(x + w / 2, y + 114, sub, 16, w="400", fill="#444")
    return out


def decisions(pick=None, w=170, h=128, gap=14, write=None):
    """The four remainder decision cards in a row. pick = 'up' / 'drop' / 'ans' / 'share' highlights one.
    With no pick the picture is for students to circle (data-write)."""
    body = ""
    for i, (k, _, _) in enumerate(KINDS):
        body += card(k, 4 + i * (w + gap), 4, w, h, on=(k == pick))
    s = svg._svg(8 + 4 * w + 3 * gap, h + 8, body)
    if write is None:
        write = pick is None
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def decisions2(pick=None, w=170, h=128, gap=12):
    """The four cards as a 2 × 2 block (for narrow cells)."""
    body = ""
    for i, (k, _, _) in enumerate(KINDS):
        body += card(k, 4 + (i % 2) * (w + gap), 4 + (i // 2) * (h + gap), w, h, on=(k == pick))
    s = svg._svg(8 + 2 * w + gap, 8 + 2 * h + gap, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if pick is None else s


def one_card(kind, on=True):
    return svg._svg(178, 136, card(kind, on=on))


# ---------------------------------------------------------------- multiplication: adjust from a near fact
def adjust_bar(n, m, w=440, h=90):
    """Area bar for n × m where m is near 100: a big block n × 100 and a strip of n to take away (m < 100)
    or add (m > 100)."""
    body = ""
    k = abs(100 - m)
    sw = 44 * k
    main_w = w - (sw if m > 100 else 0)
    x0, y0 = 56, 44
    body += f'<rect x="{x0}" y="{y0}" width="{main_w}" height="{h}" fill="{BLUE}" stroke="#222" stroke-width="2.5"/>'
    body += _t(x0 + main_w / 2 - (sw / 2 if m < 100 else 0), y0 + h / 2 + 11, f"{n} × 100", 32)
    body += _t(x0 - 28, y0 + h / 2 + 10, str(n), 28)
    if m < 100:
        xs = x0 + main_w - sw
        body += (f'<rect x="{xs}" y="{y0}" width="{sw}" height="{h}" fill="#f6c9c3" stroke="#C0392B" stroke-width="2.5" stroke-dasharray="6 4"/>'
                 f'<line x1="{xs}" y1="{y0 + h}" x2="{xs + sw}" y2="{y0}" stroke="#C0392B" stroke-width="3"/>')
        body += _t(xs + sw / 2, y0 - 12, f"− {n}" if k == 1 else f"− {k} × {n}", 28, fill="#C0392B")
        body += _brace(x0, xs, y0 + h + 10, False) + _t((x0 + xs) / 2, y0 + h + 48, f"{n} × {m}", 28)
    else:
        xs = x0 + main_w
        body += f'<rect x="{xs}" y="{y0}" width="{sw}" height="{h}" fill="{LGREEN}" stroke="{GREEN}" stroke-width="2.5"/>'
        body += _t(xs + sw / 2, y0 - 12, f"+ {n}" if k == 1 else f"+ {k} × {n}", 28, fill=GREEN)
        body += _brace(x0, xs + sw, y0 + h + 10, False) + _t((x0 + xs + sw) / 2, y0 + h + 48, f"{n} × {m}", 28)
    return svg._svg(x0 + w + 30, y0 + h + 60, body)


def steps(*lines_, fs=32, gap=6):
    """Calculation lines one under another (left aligned). Each line is a list of eqm tokens ('box' = write-in box)."""
    s = svg.stack(*[eqm(l, fs=fs) for l in lines_], gap=gap)
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def S(*lines_, lh=10):
    """Calculation lines as compact sentence frames ('□' = a write-in box)."""
    from lessons import SBOX
    return "".join(f'<p class="frame" style="line-height:{lh}mm">{l.replace("□", SBOX)}</p>' for l in lines_)


_CH = '<span style="border:1.4px solid #7a8794;border-radius:3mm;padding:0.2mm 1.6mm;margin:0 0.5mm">{}</span>'
DEC = ('<p class="frame" style="white-space:nowrap;font-size:9pt;line-height:10mm">'
       + " ".join(_CH.format(t) for t in ["Round up", "Drop it", "The answer", "Share it"]) + '</p>')
