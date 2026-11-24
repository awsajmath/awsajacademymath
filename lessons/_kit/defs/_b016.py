"""Shared drawings for builder b016's Kindergarten W16 lessons (WRM Y1 Spr B2 Steps 4, 5, 7: Doubles, Near doubles,
Subtraction - counting back). Not a lesson (name starts with _).
Big, simple pictures for SPED/ELL Kindergarten. Every picture uses svg._svg (width, height, viewBox)."""
import svg
from defs._k_w13 import pic, RED, YEL, GRN, BLU  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
INK = "#222"


def _w(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def _die(x, y, n, s):
    c = x + s / 2, y + s / 2
    body = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.16}" fill="#d83a3a" stroke="{INK}" stroke-width="2.6"/>'
    for dx, dy in PIPS[n]:
        body += f'<circle cx="{c[0]+dx*s*0.27}" cy="{c[1]+dy*s*0.27}" r="{s*0.09}" fill="white"/>'
    return body


def dice(a, b, s=96, gap=40):
    """2 dice side by side (a and b dots)."""
    return svg._svg(8 + 2 * s + gap, s + 8, _die(4, 4, a, s) + _die(4 + s + gap, 4, b, s))


def dtf(top, bot=0, cell=50, frames=None, write=False, extra=False, blank=0, vert=False):
    """double ten frames: the first part in red along the TOP rows, the second part in yellow along the BOTTOM rows
    (frame 1 holds the first 5 of each part, frame 2 the next 5). extra=True paints the 1 counter where the parts differ
    blue (the "1 more"). vert=True puts frame 2 under frame 1 (fits a half-width cell). blank = how many bottom cells are left empty to draw in (only empties; nothing is drawn there)."""
    nf = frames or max(1, (max(top, bot, 1) + 4) // 5)
    fw, gx = 5 * cell, 22
    fh = 2 * cell
    body = ""
    lo = min(top, bot)
    for f in range(nf):
        x0 = 4 + (0 if vert else f * (fw + gx))
        y0 = 4 + (f * (fh + gx) if vert else 0)
        for r in range(2):
            for j in range(5):
                k = f * 5 + j
                x, y = x0 + j * cell, y0 + r * cell
                body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fdfdfd" stroke="{INK}" stroke-width="2.6"/>'
                n = top if r == 0 else bot
                if k < n:
                    col = RED if r == 0 else YEL
                    if extra and k >= lo:
                        col = BLU
                    body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    if vert:
        out = svg._svg(8 + fw, 8 + nf * fh + (nf - 1) * gx, body)
    else:
        out = svg._svg(8 + nf * fw + (nf - 1) * gx, 8 + fh, body)
    return _w(out) if write else out


def _items(kind, n, x, y, w, h, s):
    per = 2 if n <= 4 else 3
    rows = (n + per - 1) // per
    gx, gy = w / per, h / rows
    return "".join(pic(kind, x + gx * (i % per + 0.5), y + gy * (i // per + 0.5), s) for i in range(n))


def before_after(kind, a, b, box=150, s=48):
    """WRM 'double' picture: a box with a things, an arrow, a box with b things."""
    gap = 90
    body = (f'<rect x="4" y="4" width="{box}" height="{box}" rx="18" fill="#fdfdfd" stroke="{INK}" stroke-width="2.6"/>'
            f'<rect x="{4+box+gap}" y="4" width="{box}" height="{box}" rx="18" fill="#fdfdfd" stroke="{INK}" stroke-width="2.6"/>'
            f'<line x1="{4+box+12}" y1="{4+box/2}" x2="{4+box+gap-20}" y2="{4+box/2}" stroke="{INK}" stroke-width="3.5"/>'
            f'<polygon points="{4+box+gap-8},{4+box/2} {4+box+gap-24},{4+box/2-10} {4+box+gap-24},{4+box/2+10}" fill="{INK}"/>')
    body += _items(kind, a, 14, 14, box - 20, box - 20, s)
    body += _items(kind, b, 4 + box + gap + 10, 14, box - 20, box - 20, s)
    return svg._svg(8 + 2 * box + gap, box + 8, body)


def say(name, words, w=330, fs=28):
    """a speech bubble with a name tag under its tail (words split on |)."""
    lines = words.split("|")
    h = 26 + len(lines) * (fs + 10)
    body = (f'<rect x="3" y="3" width="{w-6}" height="{h}" rx="18" fill="#fdfdfd" stroke="{INK}" stroke-width="2.6"/>'
            f'<polygon points="36,{h+1} 58,{h+1} 32,{h+24}" fill="#fdfdfd" stroke="{INK}" stroke-width="2.6"/>'
            f'<line x1="37" y1="{h+3}" x2="57" y2="{h+3}" stroke="white" stroke-width="5"/>'
            f'<text x="66" y="{h+30}" {_F} font-size="{fs-2}" font-weight="700">{name}</text>')
    for i, ln in enumerate(lines):
        body += f'<text x="{w/2}" y="{14+fs+i*(fs+10)}" {_F} font-size="{fs}" text-anchor="middle">{ln}</text>'
    return svg._svg(w, h + 40, body)


def cookies(n, per=None, s=56):
    """n cookies in rows (for 'double' stories)."""
    per = per or (n // 2 if n % 2 == 0 and n <= 10 else 5)
    body = "".join(pic("cookie", 4 + s / 2 + (i % per) * (s + 10), 4 + s / 2 + (i // per) * (s + 10), s * 0.92) for i in range(n))
    rows = (n + per - 1) // per
    return svg._svg(8 + per * (s + 10) - 10, 8 + rows * (s + 10) - 10, body)
