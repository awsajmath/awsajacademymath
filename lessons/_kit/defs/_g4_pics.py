"""Picture fixes (G4, 4 Dec): small shared drawings added for Grade 4 rows of the picture audit."""
import svg

INK = "#222"
F = 'font-family="Andika, sans-serif"'


def timeline(start, end, step=5, labels=None, w=640, fs=26):
    """an elapsed-time number line from start to end ("3:40", "4:15"): a check off every `step` minutes, the start and end
    times written under the line, plus every whole hour and any time in `labels`. Students draw their jumps above it."""
    def mins(t):
        h, m = t.split(":"); return int(h) * 60 + int(m)
    def lab(v):
        return f"{v // 60}:{v % 60:02d}"
    a, b = mins(start), mins(end)
    n = (b - a) // step
    x0, x1, y = 40, w - 40, 30
    show = {a, b} | {v for v in range(a, b + 1, step) if v % 60 == 0} | {mins(t) for t in (labels or [])}
    body = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        v = a + i * step
        x = x0 + (x1 - x0) * i / n
        big = v in show
        body += f'<line x1="{x:.1f}" y1="{y - (14 if big else 9)}" x2="{x:.1f}" y2="{y + (14 if big else 9)}" stroke="{INK}" stroke-width="{3 if big else 2}"/>'
        if big:
            body += f'<text x="{x:.1f}" y="{y + 18 + fs}" {F} font-size="{fs}" font-weight="700" fill="{INK}" text-anchor="middle">{lab(v)}</text>'
    return svg._svg(w, y + 26 + fs, body)
