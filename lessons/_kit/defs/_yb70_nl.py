"""Number line pictures for year batch yb70 (K W37: the number line; G4 W37: count through zero in multiples).
Not a lesson (the leading underscore keeps it from auto-loading).
  kline   a big 0 to 10 number line for Kindergarten: numbers on the marks (all, some or none), red rings round
          numbers, a red arrow onto a mark, write-in boxes under marks, blue jump arcs, a green underline
  vline   a vertical number line (up is greater) with a true minus sign, write-in boxes, a thick 0 mark
  NL_T    the number-line tool set up with the problem's own line
Every picture uses svg._svg."""
from defs._yb70 import T, INK, RED, BLU, GRN, svgw, num
from defs._yb66 import nline, therm, therms  # noqa: F401


def _box(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'


def kline(lo=0, hi=10, labels="all", ring=(), arrow=None, boxes=(), jumps=None, under=(), w=660, fs=34, dots=()):
    """a big K number line lo..hi in 1s. labels: "all", "ends" or a list of numbers to write under their marks.
    ring: numbers with a red ring. arrow: a red arrow down onto that mark. boxes: marks with an empty box under them.
    jumps: (start, end) blue arcs of 1 from start to end (either way). under: numbers underlined in green.
    dots: marks with a big dot on the line."""
    n = hi - lo
    x0, x1 = 34, w - 34
    unit = (x1 - x0) / n
    X = lambda v: x0 + (v - lo) * unit
    top = 74 if (jumps or arrow is not None) else 22
    y = top
    b = f'<line x1="{x0 - 18}" y1="{y}" x2="{x1 + 18}" y2="{y}" stroke="{INK}" stroke-width="4"/>'
    lab = list(range(lo, hi + 1)) if labels == "all" else ([lo, hi] if labels == "ends" else list(labels))
    ly = y + 24 + fs
    for v in range(lo, hi + 1):
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y - 14}" x2="{x:.1f}" y2="{y + 14}" stroke="{INK}" stroke-width="3"/>'
        if v in boxes:
            bw = min(unit - 6, 54)
            b += _box(x - bw / 2, y + 22, bw, fs * 1.45)
        elif v in lab:
            b += T(x, ly, v, fs)
        if v in ring:
            b += f'<circle cx="{x:.1f}" cy="{ly - fs * 0.36:.1f}" r="{fs * 0.72:.1f}" fill="none" stroke="{RED}" stroke-width="3.4"/>'
        if v in under:
            b += f'<line x1="{x - fs * 0.4:.1f}" y1="{ly + 8}" x2="{x + fs * 0.4:.1f}" y2="{ly + 8}" stroke="{GRN}" stroke-width="5"/>'
        if v in dots:
            b += f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="{RED}"/>'
    if arrow is not None:
        x = X(arrow)
        b += (f'<line x1="{x:.1f}" y1="{y - 66}" x2="{x:.1f}" y2="{y - 20}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon points="{x:.1f},{y - 8} {x - 11:.1f},{y - 26} {x + 11:.1f},{y - 26}" fill="{RED}"/>')
    if jumps:
        a, c = jumps
        s = 1 if c > a else -1
        for v in range(a, c, s):
            p, q = X(v), X(v + s)
            b += f'<path d="M{p:.1f},{y - 6} Q{(p + q) / 2:.1f},{y - 62} {q:.1f},{y - 6}" fill="none" stroke="{BLU}" stroke-width="3.6"/>'
            b += f'<polygon points="{q:.1f},{y - 5} {q - s * 10:.1f},{y - 17} {q + s * 2:.1f},{y - 18}" fill="{BLU}"/>'
    return svgw(w, ly + (fs * 0.9 if boxes else 16), b, write=bool(boxes))


def vline(lo, hi, step, labels=None, boxes=(), h=420, fs=30, arrow=None):
    """a vertical number line lo (bottom) to hi (top), a mark every step. labels: numbers to write (default all);
    boxes: marks with an empty box beside them; 0 has a thick mark."""
    n = int(round((hi - lo) / step))
    top, bot = 26, 26 + h
    unit = h / (hi - lo)
    Y = lambda v: bot - (v - lo) * unit
    lx = 40
    b = f'<line x1="{lx}" y1="{top - 16}" x2="{lx}" y2="{bot + 16}" stroke="{INK}" stroke-width="4"/>'
    labels = labels if labels is not None else [lo + i * step for i in range(n + 1)]
    for i in range(n + 1):
        v = lo + i * step
        yv = Y(v)
        b += f'<line x1="{lx - 14}" y1="{yv:.1f}" x2="{lx + 14}" y2="{yv:.1f}" stroke="{INK}" stroke-width="{6 if v == 0 else 3}"/>'
        if v in boxes:
            b += _box(lx + 24, yv - fs * 0.7, fs * 2.6, fs * 1.4)
        elif v in labels:
            b += T(lx + 26, yv + fs * 0.36, num(v), fs, anchor="start")
    if arrow is not None:
        yv = Y(arrow)
        b += (f'<line x1="2" y1="{yv:.1f}" x2="{lx - 18}" y2="{yv:.1f}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon points="{lx - 12},{yv:.1f} {lx - 26},{yv - 9:.1f} {lx - 26},{yv + 9:.1f}" fill="{RED}"/>')
    return svgw(lx + 30 + fs * 2.8, bot + 26, b, write=bool(boxes))


def NL_T(lo, hi, step=1, hide=(), jumps=None, labels="all"):
    """the number-line tool with this problem's line; hidden numbers show '?' until tapped; jumps [[a, b, 'label']]."""
    d = {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": labels,
         "marks": [{"at": v, "show": "?"} for v in hide]}
    if jumps: d["jumps"] = jumps
    return d


NT_T = lambda a, b: {"k": "numbertrack", "from": a, "to": b}
