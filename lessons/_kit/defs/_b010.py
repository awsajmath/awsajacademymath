"""Shared drawings for builder b010's Kindergarten W15 lessons (WRM Y1 Aut B2 Step 17 Add or subtract 1 or 2;
Y1 Spr B5 Step 1 Add by counting on within 20). Not a lesson (name starts with _).
Big, simple pictures for SPED/ELL Kindergarten. Every picture uses svg._svg (width, height, viewBox)."""
import svg
from defs._k_w13 import pic, RED, YEL, GRN, BLU  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
INK = "#222"


def _w(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def jl(lo=0, hi=10, start=None, n=0, back=False, unit=56, fs=28, ring=True, land=False, write=True, room=True):
    """a number line from lo to hi. The start is ringed blue; n jumps of 1 drawn as red arcs, forwards (or back=True
    backwards), one arc for each number. land=True rings the landing number with a green dashed ring.
    room=True leaves space above the line to draw jumps."""
    x0 = 34
    y0 = 84 if (n or room) else 26
    X = lambda v: x0 + (v - lo) * unit
    body = f'<line x1="{x0-14}" y1="{y0}" x2="{X(hi)+14}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for v in range(lo, hi + 1):
        x = X(v)
        body += (f'<line x1="{x}" y1="{y0-12}" x2="{x}" y2="{y0+12}" stroke="{INK}" stroke-width="2.5"/>'
                 f'<text x="{x}" y="{y0+16+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>')
    cy = y0 + 16 + fs * 0.64
    r = min(max(fs * 0.72, fs * 0.42 * len(str(start or 0)) + 4), unit * 0.5)
    if start is not None and ring:
        body += f'<circle cx="{X(start)}" cy="{cy}" r="{r}" fill="none" stroke="{BLU}" stroke-width="3.2"/>'
    p = start
    for _ in range(n):
        q = p - 1 if back else p + 1
        a, b = X(p), X(q)
        d = -1 if back else 1
        h = min(60, unit * 1.05)
        body += (f'<path d="M{a+3*d},{y0-15} Q{(a+b)/2},{y0-15-h} {b-3*d},{y0-15}" fill="none" stroke="{RED}" stroke-width="3.2"/>'
                 f'<polygon points="{b-3*d},{y0-13} {b-1*d},{y0-27} {b-13*d},{y0-21}" fill="{RED}"/>')
        p = q
    if land and p is not None:
        body += f'<circle cx="{X(p)}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="3.2" stroke-dasharray="5 3"/>'
    out = svg._svg(2 * x0 + (hi - lo) * unit, y0 + 28 + fs, body)
    return _w(out) if write else out


def drawbox(w=420, h=130, label=None):
    """an empty rounded box to draw in (a dashed label on the left, optional)."""
    body = f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="14" fill="white" stroke="{INK}" stroke-width="2.6" stroke-dasharray="9 6"/>'
    if label:
        body += f'<text x="18" y="34" {_F} font-size="22" fill="#666">{label}</text>'
    return _w(svg._svg(w, h, body))


def carrot(cx, cy, s):
    h = s / 2
    return (f'<polygon points="{cx-h*0.32},{cy-h*0.45} {cx+h*0.32},{cy-h*0.45} {cx},{cy+h*0.95}" fill="#f28c28" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{cx},{cy-h*0.45} l{-h*0.3},{-h*0.5} M{cx},{cy-h*0.45} l0,{-h*0.55} M{cx},{cy-h*0.45} l{h*0.3},{-h*0.5}" '
            f'stroke="#2f8f3a" stroke-width="{max(3, s*0.07):.1f}" stroke-linecap="round" fill="none"/>')


def row(kind, n, s=56, per=10, gap=10, col=None):
    """n pictures in rows of `per` (kind 'carrot' or any _k_w13.pic kind)."""
    body = ""
    for i in range(n):
        cx = 4 + s / 2 + (i % per) * (s + gap)
        cy = 4 + s / 2 + (i // per) * (s + gap)
        body += carrot(cx, cy, s * 0.95) if kind == "carrot" else pic(kind, cx, cy, s * 0.92, col)
    cols, rows = min(n, per), (n + per - 1) // per
    return svg._svg(8 + cols * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def named(rows, s=52, lw=96, per=None, write=False):
    """bands: a name on the left, pictures on the right. rows = [(name, kind, n)]; n=None = an empty band to draw in."""
    per = per or max([1] + [r[2] for r in rows if r[2]])
    W = lw + per * (s + 8) + 20
    y, body = 2, ""
    for name, kind, n in rows:
        h = s + 18 if n is not None else s * 2.2 + 18
        body += (f'<rect x="2" y="{y}" width="{W-4}" height="{h}" rx="10" fill="{"#fbfbfb" if n is not None else "white"}" stroke="{INK}" '
                 f'stroke-width="2.4"{"" if n is not None else " stroke-dasharray=\"9 6\""}/>'
                 f'<text x="14" y="{y+h/2+9}" {_F} font-size="26" font-weight="bold">{name}</text>')
        for j in range(n or 0):
            cx, cy = lw + 10 + s / 2 + j * (s + 8), y + h / 2
            body += carrot(cx, cy, s * 0.95) if kind == "carrot" else pic(kind, cx, cy, s * 0.92)
        y += h + 8
    out = svg._svg(W, y - 6, body)
    return _w(out) if write else out


def barm(first, more, unit=30, h=64, fs=30, first_lab=None):
    """a bar model: one long bar for the first amount (labelled), then `more` small empty cells for the ones added on."""
    a = first * unit
    body = (f'<rect x="3" y="3" width="{a}" height="{h}" fill="#cfe3f7" stroke="{INK}" stroke-width="2.6"/>'
            f'<text x="{3+a/2}" y="{3+h/2+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{first_lab or first}</text>')
    for i in range(more):
        body += f'<rect x="{3+a+i*unit*1.3}" y="3" width="{unit*1.3}" height="{h}" fill="#fff0a8" stroke="{INK}" stroke-width="2.6"/>'
    return svg._svg(6 + a + more * unit * 1.3, h + 6, body)


def bubble(name, words, w=360, fs=26):
    """a big speech bubble: the name in bold, then the words (split on |)."""
    lines = words.split("|")
    h = 22 + (len(lines) + 1) * (fs + 10)
    body = (f'<rect x="3" y="3" width="{w-6}" height="{h}" rx="16" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            f'<polygon points="30,{h+2} 46,{h+2} 26,{h+22}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            f'<line x1="31" y1="{h+3}" x2="45" y2="{h+3}" stroke="white" stroke-width="4"/>'
            f'<text x="20" y="{12+fs}" {_F} font-size="{fs}" font-weight="700">{name}:</text>')
    for i, ln in enumerate(lines):
        body += f'<text x="20" y="{12+fs+(i+1)*(fs+10)}" {_F} font-size="{fs}">{ln}</text>'
    return svg._svg(w, h + 26, body)


def jar(n, w=110, h=130, fs=40):
    """a sweet jar with the number on its label (the sweets inside are not drawn: count on from the label)."""
    body = (f'<rect x="{w*0.22}" y="4" width="{w*0.56}" height="16" rx="4" fill="#d12f2f" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="6" y="20" width="{w-12}" height="{h-26}" rx="18" fill="#eef6fb" stroke="{INK}" stroke-width="2.6"/>'
            f'<rect x="16" y="{h*0.38}" width="{w-32}" height="{h*0.38}" rx="6" fill="white" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{w/2}" y="{h*0.38+h*0.19+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>')
    return svg._svg(w, h, body)


def ar(*words):
    """Arabic key words from wordbank.py: "Arabic: word عربي (translit)." (key words only)."""
    import wordbank as W
    out = []
    for w in words:
        a, t = W.ar(w), W.translit(w)
        if not a:
            raise KeyError(f"no Arabic in the word bank for {w!r}")
        out.append(f"{w} {a} ({t})")
    return "Arabic: " + ", ".join(out) + "."
