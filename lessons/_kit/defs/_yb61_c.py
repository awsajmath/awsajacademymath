"""Helpers for year batch yb61, builder C (G1 Divide by 2, G2 Divide by 3, G4 Convert units of time).
Not a lesson (the leading underscore keeps it from auto-loading). Big, plain pictures for SPED / ELL students:
counters in equal groups (ringed or loose), plates to share onto, empty plates to draw on, arrays, number lines with
equal jumps, the time unit ladder, double number lines and bars of equal parts (weeks of 7 days). Every picture
uses svg._svg."""
import svg
from defs._yb57 import ring_grid, ring_rows, T, W, nc, RED, BLU, GRN, YEL, INK  # noqa: F401
from defs._yb02 import plates, array  # noqa: F401
from defs._yb50_time import ladder, tcards  # noqa: F401
from defs._yb51 import dnl  # noqa: F401
from defs._yb37 import bar_model  # noqa: F401

F = 'font-family="Andika, sans-serif"'


def loose(n, per_row=10, s=44, gap=12, col=RED, write=True):
    """n counters in plain rows (students ring the groups themselves)."""
    rows = (n + per_row - 1) // per_row
    b = ""
    for i in range(n):
        cx = 10 + s / 2 + (i % per_row) * (s + gap)
        cy = 10 + s / 2 + (i // per_row) * (s + gap)
        b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * 0.42:.1f}" fill="{col}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
    out = svg._svg(20 + min(n, per_row) * (s + gap) - gap, 20 + rows * (s + gap) - gap, b)
    return W(out) if write else out


def empty_plates(k, r=78, gap=30, word=None):
    """k empty plates in a row to draw counters on (sharing)."""
    b = ""
    for i in range(k):
        cx = 10 + r + i * (2 * r + gap)
        b += (f'<ellipse cx="{cx}" cy="{10 + r * 0.7:.1f}" rx="{r}" ry="{r * 0.7:.1f}" fill="#fff8e1" stroke="{INK}" stroke-width="2.6"/>'
              f'<ellipse cx="{cx}" cy="{10 + r * 0.7:.1f}" rx="{r * 0.7:.1f}" ry="{r * 0.46:.1f}" fill="none" stroke="#c9b98a" stroke-width="2"/>')
        if word:
            b += T(cx, 10 + r * 1.4 + 34, f"{word} {i + 1}", 24)
    h = 20 + r * 1.4 + (44 if word else 0)
    return W(svg._svg(20 + k * 2 * r + (k - 1) * gap, h, b))


def draw_box(w=560, h=200):
    """an empty box to draw in."""
    return W(svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="white" stroke="#555" stroke-width="2.4"/>'))


def jline(to, step, jumps=0, labels="steps", unit=None, w=640, fs=26, back=False, box_at=None):
    """a number line from 0 to `to`, tick marks every 1 (to <= 30) or every step, labels at every `step`;
    `jumps` arcs of `step` drawn from 0 (or back from `to` when back=True), each marked with +step / -step."""
    x0, x1 = 26, w - 26
    y = 120
    n = to
    u = (x1 - x0) / n
    b = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    tick = 1 if to <= 20 else step
    for v in range(0, to + 1, tick):
        x = x0 + v * u
        major = v % step == 0
        b += f'<line x1="{x:.1f}" y1="{y - (12 if major else 7)}" x2="{x:.1f}" y2="{y + (12 if major else 7)}" stroke="{INK}" stroke-width="{2.6 if major else 1.6}"/>'
        if major and labels == "steps" and v != box_at:
            b += T(x, y + 14 + fs, str(v), fs)
        if v == box_at:
            b += f'<rect x="{x - 28:.1f}" y="{y + 16}" width="56" height="{fs + 14}" rx="4" fill="white" stroke="#555" stroke-width="2" data-cell="1"/>'
    for j in range(jumps):
        a = (to - j * step) if back else j * step
        c = a - step if back else a + step
        xa, xc = x0 + a * u, x0 + c * u
        mx = (xa + xc) / 2
        b += f'<path d="M{xa:.1f},{y - 6} Q{mx:.1f},{y - 70} {xc:.1f},{y - 6}" fill="none" stroke="{RED}" stroke-width="3"/>'
        b += T(mx, y - 46, ("−" if back else "+") + str(step), fs - 6, fill=RED)
    out = svg._svg(w, y + 26 + fs, b)
    return W(out) if box_at is not None else nc(out)


def week_bar(weeks, extra=0, w=640, h=64, fs=26, total=None):
    """a bar of `weeks` parts of 7 days plus `extra` single days (52 days = 7 weeks and 3 days)."""
    n = weeks * 7 + extra
    x0 = 10
    u = (w - 2 * x0) / n
    y0 = 50 if total else 10
    b = ""
    if total:
        b += f'<path d="M{x0},{y0 - 8} v-12 H{w - x0} v12" fill="none" stroke="{INK}" stroke-width="2.4"/>' + T(w / 2, y0 - 26, total, fs)
    for i in range(weeks):
        b += f'<rect x="{x0 + i * 7 * u:.1f}" y="{y0}" width="{7 * u:.1f}" height="{h}" fill="#bfe0f5" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x0 + (i * 7 + 3.5) * u, y0 + h / 2 + fs * 0.36, "7", fs)
    for i in range(extra):
        b += f'<rect x="{x0 + (weeks * 7 + i) * u:.1f}" y="{y0}" width="{u:.1f}" height="{h}" fill="#ffd98a" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    return svg._svg(w, y0 + h + 10, b)


def track(cells, w=84, h=56, fs=30):
    """a number track with big digits ('' = an empty cell to write in)."""
    b = ""
    for i, c in enumerate(cells):
        x = 4 + i * w
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="{0 if c else 1}"/>'
        if c:
            b += T(x + w / 2, 4 + h / 2 + fs * 0.36, c, fs)
    return svg._svg(8 + len(cells) * w, h + 8, b)
