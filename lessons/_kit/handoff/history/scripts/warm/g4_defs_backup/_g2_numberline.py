"""Shared drawings for the G2 W13 number line lessons (WRM Y3 Autumn Block 1 Steps 3 and 11, and the custom CCSS
lesson Add and subtract within 100 on a number line). One big, clean number line drawer: equally spaced marks
(taller marks every `major`), labels, write-in boxes under marks, arrows with boxes above, red halfway marks,
blue span brackets, start dots and labelled jump arcs (+10, +1, -10, -1). Not a lesson (leading underscore)."""
import svg
from svg import _svg
from lessons import BOX, SBOX

F = 'font-family="Andika, sans-serif"'
ORANGE, RED, BLUE, GREEN, PURPLE, INK = "#e07b00", "#d12f2f", "#2f6fd6", "#2e8b3a", "#7b3fb0", "#222"


def fmt(v):
    v = round(v, 6)
    return f"{int(v):,}" if float(v).is_integer() else str(v)


def write(s):
    """mark a picture as one students write or draw into (the sheet gives it more room)."""
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _jcol(d):
    if d > 0:
        return GREEN if abs(d) >= 10 else BLUE
    return RED if abs(d) >= 10 else PURPLE


def nl(start, end, n, labels="ends", major=None, arrows=(), boxes=(), jumps=(), red=(), red_labels=False,
       spans=(), dots=(), W=700, fs=22, room=0, draw=False, unit="", abw=78):
    """Number line from start to end with n equal intervals.
    labels: "ends", "all", "major", "none" or a list of values printed under their marks.
    major: every `major`-th mark (counted from start) is taller and bolder.
    arrows: (value, text): text None = empty box to write in, '' = arrow only, else text in a box.
    boxes: values whose marks get an empty write-in box underneath.
    jumps: (a, b, label): an arc from a to b above the line; label None = small box, '' = no label.
    red: values that get a red mark (halfway marks); red_labels prints them in red under the line.
    spans: (a, b, text): blue bracket with arrows above the line showing the size of a span.
    dots: values marked with a big dot on the line (a start point).
    room: extra empty space above the line for students to draw jumps; draw=True marks it as a drawing picture."""
    L = R = 34 + max(0, len(fmt(end)) - 3) * fs * 0.28
    L, R = L, W - R
    step = (end - start) / n
    X = lambda v: L + (v - start) / (end - start) * (R - L)
    marks = [start + i * step for i in range(n + 1)]
    # ---------------- vertical space above the line
    top = 8
    if arrows: top = max(top, 74)
    if spans: top = max(top, 26 + 30 * len(spans))
    if jumps:
        hmax = max(min(46, 14 + abs(X(b) - X(a)) * 0.35) for a, b, _ in jumps)
        top = max(top, hmax + 40)
    top = max(top, room)
    y = top + 14
    b = f'<line x1="{L-16}" y1="{y}" x2="{R+16}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i, v in enumerate(marks):
        x = X(v)
        big = major is None or i % major == 0
        h = 13 if big else 8
        b += f'<line x1="{x:.1f}" y1="{y-h}" x2="{x:.1f}" y2="{y+h}" stroke="{INK}" stroke-width="{2.8 if big else 1.8}"/>'
    for v in red:
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y-17}" x2="{x:.1f}" y2="{y+17}" stroke="{RED}" stroke-width="3.4"/>'
    if labels == "ends": lab = [start, end]
    elif labels == "all": lab = marks
    elif labels == "major": lab = [m for i, m in enumerate(marks) if major and i % major == 0] or [start, end]
    elif labels == "none": lab = []
    else: lab = list(labels)
    if red_labels: lab = lab + [v for v in red if v not in lab]
    H = y + 20
    gap = (R - L) / n
    lfs = fs if gap >= fs * 1.9 or labels in ("ends", "none") or major else fs * 0.85
    for v in lab:
        col = RED if (red_labels and v in red) else INK
        t = fmt(v) + (f" {unit}" if unit else "")
        b += f'<text x="{X(v):.1f}" y="{y+19+lfs}" {F} font-size="{lfs:.0f}" fill="{col}" text-anchor="middle">{t}</text>'
        H = max(H, y + 28 + lfs)
    for v in boxes:
        x = X(v)
        bw = max(30, min(gap - 6, 62))
        b += f'<rect x="{x-bw/2:.1f}" y="{y+20}" width="{bw:.1f}" height="38" rx="5" fill="white" stroke="#555" stroke-width="1.8"/>'
        H = max(H, y + 62)
    for i, (a, c, t) in enumerate(spans):
        sy = y - 24 - 30 * i
        x1, x2 = X(a), X(c)
        b += (f'<line x1="{x1+3:.1f}" y1="{sy}" x2="{x2-3:.1f}" y2="{sy}" stroke="{BLUE}" stroke-width="2"/>'
              f'<polygon points="{x1:.1f},{sy} {x1+9:.1f},{sy-5} {x1+9:.1f},{sy+5}" fill="{BLUE}"/>'
              f'<polygon points="{x2:.1f},{sy} {x2-9:.1f},{sy-5} {x2-9:.1f},{sy+5}" fill="{BLUE}"/>')
        if t:
            b += (f'<rect x="{(x1+x2)/2-24:.1f}" y="{sy-12}" width="48" height="22" fill="white"/>'
                  f'<text x="{(x1+x2)/2:.1f}" y="{sy+6}" {F} font-size="18" fill="{BLUE}" text-anchor="middle">{t}</text>')
    for k, (a, c, t) in enumerate(jumps):
        x1, x2 = X(a), X(c)
        col = _jcol(c - a)
        hgt = min(46, 14 + abs(x2 - x1) * 0.35)
        mx = (x1 + x2) / 2
        b += f'<path d="M{x1:.1f},{y-4} Q{mx:.1f},{y-4-2*hgt:.1f} {x2:.1f},{y-4}" fill="none" stroke="{col}" stroke-width="3"/>'
        # arrowhead at the landing end
        dx = -1 if c > a else 1
        b += f'<polygon points="{x2:.1f},{y-3} {x2+dx*9:.1f},{y-15} {x2+dx*1:.1f},{y-17}" fill="{col}"/>'
        ty = y - 4 - hgt - 8
        if t is None:
            b += f'<rect x="{mx-21:.1f}" y="{ty-24:.1f}" width="42" height="28" rx="4" fill="white" stroke="#555" stroke-width="1.6"/>'
        elif t:
            small = abs(x2 - x1) < 34
            tfs = 18 if not small else 14
            if small and k % 2: ty -= 14
            b += f'<text x="{mx:.1f}" y="{ty:.1f}" {F} font-weight="700" font-size="{tfs}" fill="{col}" text-anchor="middle">{t}</text>'
    for v in dots:
        b += f'<circle cx="{X(v):.1f}" cy="{y}" r="7.5" fill="{ORANGE}" stroke="{INK}" stroke-width="1.6"/>'
    for v, t in arrows:
        x = X(v)
        if t != "":
            bw = abw
            b += f'<rect x="{x-bw/2:.1f}" y="4" width="{bw}" height="38" rx="5" fill="white" stroke="#555" stroke-width="1.8"/>'
            if t:
                b += f'<text x="{x:.1f}" y="31" {F} font-weight="700" font-size="22" text-anchor="middle">{t}</text>'
        b += (f'<line x1="{x:.1f}" y1="{44 if t != "" else 12}" x2="{x:.1f}" y2="{y-16}" stroke="{ORANGE}" stroke-width="3.2"/>'
              f'<polygon points="{x-8:.1f},{y-22} {x+8:.1f},{y-22} {x:.1f},{y-8}" fill="{ORANGE}"/>')
    out = _svg(W, round(H + 4), b)
    if draw or boxes or any(t is None for _, t in arrows) or any(t is None for _, _, t in jumps):
        out = write(out)
    return out


def hops(start, steps):
    """jump list for nl(): steps like [10, 10, 1, 1] or [-10, -1]; labels +10 / −1."""
    out, v = [], start
    for s in steps:
        out.append((v, v + s, ("+" if s > 0 else "−") + str(abs(s))))
        v += s
    return out


def ones_line(a, b, W=720, **k):
    """a line from a to b (multiples of 10) with a mark for every 1; taller marks and labels on the tens."""
    return nl(a, b, b - a, labels="major", major=10, W=W, **k)


def stack(*pics, gap=14):
    return svg.stack(*pics, gap=gap)


def frame(t):
    return f'<p class="frame">{t}</p>'


def pick(*words):
    """words to circle, inline."""
    st = "display:inline-block;border:1.5px solid #8a939d;border-radius:3mm;padding:0 2.6mm;margin:0 0.8mm;line-height:1.5;font-weight:700"
    return " / ".join(f'<span style="{st}">{w}</span>' for w in words)
