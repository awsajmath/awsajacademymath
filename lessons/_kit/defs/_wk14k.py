"""Shared drawings and frames for the Kindergarten W14 subtraction lessons (WRM Y1 Aut B2 Steps 12, 14, 15, 16):
Subtraction - find a part, take away cross out, take away (how many left), subtraction on a number line.
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED/ELL Kindergarten.
Every picture uses svg._svg (width, height, viewBox)."""
import svg
from lessons import BOX, SBOX
from defs._k_w13 import pic, RED, YEL, GRN, BLU, MINUS, _w  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
M = MINUS


def _x(cx, cy, r):
    """a thick dark cross over one picture (taken away)."""
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')


def things(items, gone=0, s=60, per=None, gap=10, write=False, vpad=0):
    """pictures in rows of `per` (default: a compact block). items = list of (kind, color). The last `gone` are crossed out."""
    n = len(items)
    if per is None:
        per = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 3, 7: 4, 8: 4, 9: 5, 10: 5}.get(n, 5)
    body = ""
    for i, (k, c) in enumerate(items):
        cx = 4 + s / 2 + (i % per) * (s + gap)
        cy = 4 + vpad + s / 2 + (i // per) * (s + gap)
        body += pic(k, cx, cy, s * 0.92, c)
        if i >= n - gone:
            body += _x(cx, cy, s * 0.42)
    cols, rows = min(n, per), (n + per - 1) // per
    out = svg._svg(8 + cols * (s + gap) - gap, 8 + 2 * vpad + rows * (s + gap) - gap, body)
    return _w(out) if write else out


def many(kind, n, col=None):
    return [(kind, col)] * n


def tfx(n, gone=0, cell=62, write=False, col=RED):
    """one ten frame with n counters; the last `gone` are crossed out."""
    body = ""
    for i in range(10):
        x, y = 4 + (i % 5) * cell, 4 + (i // 5) * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fdfdfd" stroke="{INK}" stroke-width="2.5"/>'
        if i < n:
            cx, cy, r = x + cell / 2, y + cell / 2, cell * 0.36
            body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
            if i >= n - gone:
                body += _x(cx, cy, r + 2)
    out = svg._svg(8 + 5 * cell, 8 + 2 * cell, body)
    return _w(out) if write else out


def story(kind, first, gone, col=None, s=52, per=5):
    """First / Then / Now as 3 stacked bands. First: all of them. Then: the ones taken away crossed out.
    Now: the ones left."""
    lw, pad = 100, 8
    W = lw + per * (s + 6) + 2 * pad
    y, body = 2, ""
    rows = [("First", first, 0, first), ("Then", first, gone, first), ("Now", first - gone, 0, first - gone)]
    for i, (lab, n, g, _) in enumerate(rows):
        lines = max(1, (n + per - 1) // per)
        h = lines * (s + 6) + 10
        fill = "#fff8e1" if i == 2 else "#fbfbfb"
        body += (f'<rect x="2" y="{y}" width="{W-4}" height="{h}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
                 f'<text x="14" y="{y+h/2+9}" {_F} font-size="26" font-weight="bold">{lab}</text>')
        for j in range(n):
            cx = lw + pad + s / 2 + (j % per) * (s + 6)
            cy = y + 5 + s / 2 + 3 + (j // per) * (s + 6)
            body += pic(kind, cx, cy, s * 0.92, col)
            if j >= n - g:
                body += _x(cx, cy, s * 0.4)
        y += h + 8
    return svg._svg(W, y - 6, body)


def nlb(start=None, back=0, fwd=0, lo=0, hi=10, unit=52, fs=28, ring=True, write=True, land=False):
    """0 to 10 number line. The start is circled; `back` jumps of 1 drawn as arcs going left (arrow at the
    left end); `fwd` jumps going right (to show the wrong way). land=True also rings the number landed on."""
    n = hi - lo
    x0, y0 = 26, 86
    X = lambda v: x0 + (v - lo) * unit
    body = f'<line x1="{x0-14}" y1="{y0}" x2="{X(hi)+14}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for v in range(lo, hi + 1):
        x = X(v)
        body += (f'<line x1="{x}" y1="{y0-12}" x2="{x}" y2="{y0+12}" stroke="{INK}" stroke-width="2.5"/>'
                 f'<text x="{x}" y="{y0+18+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>')
    cy = y0 + 18 + fs * 0.64
    rr = min(fs * 0.72, unit * 0.49)
    if start is not None and ring:
        body += f'<circle cx="{X(start)}" cy="{cy}" r="{rr}" fill="none" stroke="{BLU}" stroke-width="3.2"/>'
    p = start
    for _ in range(back):
        a, b = X(p), X(p - 1)
        body += (f'<path d="M{a-3},{y0-15} Q{(a+b)/2},{y0-62} {b+3},{y0-15}" fill="none" stroke="{RED}" stroke-width="3.2"/>'
                 f'<polygon points="{b+3},{y0-13} {b+1},{y0-27} {b+13},{y0-21}" fill="{RED}"/>')
        p -= 1
    for _ in range(fwd):
        a, b = X(p), X(p + 1)
        body += (f'<path d="M{a+3},{y0-15} Q{(a+b)/2},{y0-62} {b-3},{y0-15}" fill="none" stroke="{RED}" stroke-width="3.2"/>'
                 f'<polygon points="{b-3},{y0-13} {b-1},{y0-27} {b-13},{y0-21}" fill="{RED}"/>')
        p += 1
    if land and p is not None:
        body += f'<circle cx="{X(p)}" cy="{cy}" r="{rr}" fill="none" stroke="{GRN}" stroke-width="3.2" stroke-dasharray="5 3"/>'
    out = svg._svg(2 * x0 + n * unit, y0 + 28 + fs, body)
    return _w(out) if write else out


def nl_jumps(start, back):
    """numberline tool setup: 0 to 10, start marked, the jumps back."""
    return {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [start],
            "jumps": [[start - i, start - i - 1, ""] for i in range(back)]}


# ---------- writing frames ----------
def _v(v, bx=BOX):
    return bx if v is None else str(v)


def fr(t):
    return f'<p class="frame">{t}</p>'


def sub(w=None, a=None, b=None, first=False, bx=BOX):
    """w − a = b (first=True: b = w − a). None = a box (small boxes when 2 or more are blank)."""
    if [w, a, b].count(None) >= 2:
        bx = SBOX
    if first:
        return fr(f'{_v(b, bx)} = {_v(w, bx)} {M} {_v(a, bx)}')
    return fr(f'{_v(w, bx)} {M} {_v(a, bx)} = {_v(b, bx)}')


def ftn(first=None, gone=None, now=None, noun="", verb="were taken away", bx=BOX):
    """First there were ___ noun. Then ___ verb. Now there are ___ noun."""
    nn = f" {noun}" if noun else ""
    return (fr(f'First there were {_v(first, bx)}{nn}.') + fr(f'Then {_v(gone, bx)} {verb}.') +
            fr(f'Now there are {_v(now, bx)}{nn}.'))


def jumps_frame(start=None, n=None, land=None, bx=BOX):
    return (fr(f'I start at {_v(start, bx)}.') + fr(f'I make {_v(n, bx)} jumps backwards.') +
            fr(f'I land on {_v(land, bx)}.'))


TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


def choices(items):
    return '<p class="choices">' + "".join(f'<span class="ch">{n}</span>' for n in items) + '</p>'


def vis(s):
    return f'<div class="vis">{s}</div>'


def big(t):
    return f'<p class="big">{t}</p>'


# ---------- Arabic key words (from wordbank.py: wordbank.ar / wordbank.translit) ----------
AR = {
    "subtract": "طرح (tarh)", "minus": "طرح (tarh)", "take away": "طرح (tarh)", "left": "الباقي (al-baqi)",
    "whole": "الكل (al-kull)", "part": "جزء (juz')", "part-whole model": "نموذج الجزء والكل (namudhaj al-juz' wal-kull)",
    "number line": "خط الأعداد (khatt al-a'dad)", "jump": "قفزة (qafza)", "count backwards": "العدّ التنازلي (al-'add at-tanazuli)",
    "now": "الآن (al-an)", "ten frame": "إطار العشرة (itar al-'ashara)", "how many": "كم (kam)", "equal": "يساوي (yusawi)",
    "number sentence": "معادلة (mu'adala)",
}


def ar(*words):
    return "Arabic: " + ", ".join(f"{w} {AR[w]}" for w in words) + "."
