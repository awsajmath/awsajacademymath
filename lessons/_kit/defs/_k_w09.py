"""Shared drawings and frames for the Kindergarten W09 lessons (WRM Y1: Spring B3 Step 8 1 more, 1 less;
Summer B1 Step 2 Count in 10s; Summer B4 Steps 1, 2, 4 Count from 50 to 100, Tens to 100, The number line to 100).
Not a lesson (name starts with _). Big, simple, organized pictures for SPED/ELL Kindergarten:
ten frames in rows, base 10 (vertical tens, ones in pairs), big number tracks, a 1 less | Number | 1 more table,
trays of 10 and hundred-square windows."""
import svg
from lessons import BOX, SBOX
from defs._k_addition import icon, RED, YEL, GRN, BLU, K  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
HEAD = "#dcebfa"
ROD = "#f2c300"
BLUE = "#1f5fbf"


def _w(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def tfn(n, cell=26, per=5, add=0, take=0, frames=None, write=False, col=RED):
    """ten frames (5 x 2) showing n counters, `per` frames a row. add = the last `add` counters are yellow
    (the new ones); take = the last `take` counters are crossed out. frames = how many frames to draw."""
    total = n + add
    nf = frames or max(1, (total + 9) // 10)
    fw, fh, gx, gy = 5 * cell, 2 * cell, 14, 14
    body = ""
    for f in range(nf):
        x0, y0 = 4 + (f % per) * (fw + gx), 4 + (f // per) * (fh + gy)
        for i in range(10):
            k = f * 10 + i
            x, y = x0 + (i % 5) * cell, y0 + (i // 5) * cell
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
            if k < total:
                cx, cy, r = x + cell / 2, y + cell / 2, cell * 0.37
                c = YEL if k >= n else col
                body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="#222" stroke-width="1.4"/>'
                if k >= n - take and k < n and take:
                    body += (f'<line x1="{cx-r-2}" y1="{cy-r-2}" x2="{cx+r+2}" y2="{cy+r+2}" stroke="{BLUE}" stroke-width="3"/>'
                             f'<line x1="{cx+r+2}" y1="{cy-r-2}" x2="{cx-r-2}" y2="{cy+r+2}" stroke="{BLUE}" stroke-width="3"/>')
    cols, rows = min(nf, per), (nf + per - 1) // per
    out = svg._svg(8 + cols * fw + (cols - 1) * gx, 8 + rows * fh + (rows - 1) * gy, body)
    return _w(out) if write else out


def b10(n, s=13, add=0, take=0, take_ten=False, flat=False):
    """base 10 for n: vertical tens rods side by side, then ones in a column of pairs.
    add = extra ones drawn yellow (new); take = the last ones crossed out; take_ten = the last rod crossed out.
    flat=True (picture fixes, 4 Dec): the tens rods lie flat, one under the other, with a gap between rods, and the
    ones sit to the right in pairs. The picture is wide and short, so a half-width sheet cell draws it big enough to count."""
    if flat:
        return _b10_flat(n, s, add)
    tens, ones = n // 10, n % 10
    body, x = "", 4
    for t in range(tens):
        body += f'<rect x="{x}" y="4" width="{s}" height="{10*s}" fill="{ROD}" stroke="#222" stroke-width="1.4"/>'
        body += "".join(f'<line x1="{x}" y1="{4+i*s}" x2="{x+s}" y2="{4+i*s}" stroke="#8a6d00" stroke-width="0.7"/>' for i in range(1, 10))
        if take_ten and t == tens - 1:
            body += f'<line x1="{x-4}" y1="0" x2="{x+s+4}" y2="{10*s+8}" stroke="{BLUE}" stroke-width="3"/>'
        x += s + 5
    x += 8
    for i in range(ones + add):
        cx, cy = x + (i % 2) * (s + 4), 4 + 10 * s - (i // 2 + 1) * (s + 4) + 4
        fill = "#ffe680" if i >= ones else RED
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{fill}" stroke="#222" stroke-width="1.3"/>'
        if take and ones - take <= i < ones:
            body += (f'<line x1="{cx-3}" y1="{cy-3}" x2="{cx+s+3}" y2="{cy+s+3}" stroke="{BLUE}" stroke-width="2.6"/>'
                     f'<line x1="{cx+s+3}" y1="{cy-3}" x2="{cx-3}" y2="{cy+s+3}" stroke="{BLUE}" stroke-width="2.6"/>')
    w = x + (2 * (s + 4) if ones + add else 0)
    return svg._svg(w + 4, 10 * s + 12, body)


def _b10_flat(n, s, add=0):
    tens, ones = n // 10, n % 10
    g = max(6, s * 0.45)
    body = ""
    for t in range(tens):
        y = 4 + t * (s + g)
        body += f'<rect x="4" y="{y}" width="{10*s}" height="{s}" fill="{ROD}" stroke="#222" stroke-width="1.6"/>'
        body += "".join(f'<line x1="{4+i*s}" y1="{y}" x2="{4+i*s}" y2="{y+s}" stroke="#8a6d00" stroke-width="0.9"/>' for i in range(1, 10))
    x0 = 4 + (10 * s + s * 0.9 if tens else 0)
    for i in range(ones + add):
        cx, cy = x0 + (i % 2) * (s + g), 4 + (i // 2) * (s + g)
        fill = "#ffe680" if i >= ones else RED
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{fill}" stroke="#222" stroke-width="1.5"/>'
    w = x0 + (2 * s + g if ones + add else 0)
    h = max(tens * (s + g) - g, ((ones + add + 1) // 2) * (s + g) - g, s)
    return svg._svg(w + 4, h + 8, body)


def trk(vals, cell=52, h=52, ring=(), shade=(), fs=24, write=None):
    """big number track. vals: numbers, or None for an empty box to write in. ring = values circled blue,
    shade = values on a yellow cell."""
    body = ""
    for i, v in enumerate(vals):
        x = 4 + i * cell
        fill = "#fff3b0" if v in shade and v is not None else "white"
        body += f'<rect x="{x}" y="4" width="{cell}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2.2"/>'
        if v is not None:
            body += f'<text x="{x+cell/2}" y="{4+h/2+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
            if v in ring:
                body += f'<circle cx="{x+cell/2}" cy="{4+h/2}" r="{min(cell, h)*0.42}" fill="none" stroke="{BLU}" stroke-width="3"/>'
    out = svg._svg(8 + len(vals) * cell, h + 8, body)
    wr = (None in vals) if write is None else write
    return _w(out) if wr else out


def lmt(rows, heads=("1 less", "Number", "1 more"), cw=120, h=54):
    """a 3-column table: rows = [(a, b, c)], None = empty cell to write in."""
    body = ""
    for i, lab in enumerate(heads):
        x = 4 + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="40" fill="{HEAD}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw/2}" y="31" {_F} font-size="22" font-weight="700" text-anchor="middle">{lab}</text>')
    for r, row in enumerate(rows):
        y = 44 + r * h
        for i, v in enumerate(row):
            x = 4 + i * cw
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{h}" fill="{"#fff8e1" if i == 1 else "white"}" stroke="#222" stroke-width="2"/>'
            if v is not None:
                body += f'<text x="{x+cw/2}" y="{y+h/2+11}" {_F} font-size="30" text-anchor="middle">{v}</text>'
    return _w(svg._svg(8 + len(heads) * cw, 48 + len(rows) * h, body))


def ml3(n, s=11, show=(False, True, False), heads=("1 less", "Number", "1 more")):
    """1 less | Number | 1 more with base 10 in the shown columns, empty boxes elsewhere (to draw and write)."""
    vals = (n - 1, n, n + 1)
    cw = max(130, (max(vals) // 10) * (s + 5) + 2 * (s + 4) + 34)
    hh, bh, nh = 38, 10 * s + 26, 50
    body = ""
    for i, (lab, v, sh) in enumerate(zip(heads, vals, show)):
        x = 4 + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="{hh}" fill="{HEAD}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw/2}" y="{4+hh/2+8}" {_F} font-size="22" font-weight="700" text-anchor="middle">{lab}</text>'
                 f'<rect x="{x}" y="{4+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<rect x="{x}" y="{4+hh+bh}" width="{cw}" height="{nh}" fill="white" stroke="#222" stroke-width="2"/>')
        if sh:
            inner = b10(v, s)
            import re
            iw = float(re.search(r'width="([\d.]+)"', inner).group(1))
            body += f'<g transform="translate({x+(cw-iw)/2},{4+hh+8})">{re.sub(r"^<svg[^>]*>|</svg>$", "", inner)}</g>'
            body += f'<text x="{x+cw/2}" y="{4+hh+bh+nh/2+11}" {_F} font-size="30" text-anchor="middle">{v}</text>'
        else:
            body += f'<rect x="{x+cw/2-32}" y="{4+hh+bh+7}" width="64" height="{nh-14}" rx="4" fill="white" stroke="#222" stroke-width="1.8"/>'
    return _w(svg._svg(8 + 3 * cw, 8 + hh + bh + nh, body))


def trays(n, kind="muffin", s=30, per=3):
    """n trays of 10 (2 rows of 5). kind: muffin, apple, or any _k_addition icon."""
    tw, th = 5 * (s + 6) + 12, 2 * (s + 6) + 12
    body = ""
    for t in range(n):
        x0, y0 = 4 + (t % per) * (tw + 16), 4 + (t // per) * (th + 14)
        body += f'<rect x="{x0}" y="{y0}" width="{tw}" height="{th}" rx="8" fill="#e9eef4" stroke="#222" stroke-width="2"/>'
        for i in range(10):
            cx, cy = x0 + 9 + (i % 5) * (s + 6) + s / 2, y0 + 9 + (i // 5) * (s + 6) + s / 2
            if kind == "muffin":
                body += (f'<path d="M{cx-s*0.36},{cy} L{cx-s*0.26},{cy+s*0.45} L{cx+s*0.26},{cy+s*0.45} L{cx+s*0.36},{cy} Z" fill="#e85d9a" {K}/>'
                         f'<ellipse cx="{cx}" cy="{cy-s*0.04}" rx="{s*0.44}" ry="{s*0.3}" fill="#9a5b2c" {K}/>')
            elif kind == "apple":
                body += (f'<circle cx="{cx}" cy="{cy+2}" r="{s*0.42}" fill="{RED}" {K}/>'
                         f'<line x1="{cx}" y1="{cy-s*0.38}" x2="{cx+2}" y2="{cy-s*0.55}" stroke="#5a3a12" stroke-width="2.5"/>'
                         f'<ellipse cx="{cx+s*0.17}" cy="{cy-s*0.45}" rx="{s*0.14}" ry="{s*0.07}" fill="{GRN}"/>')
            else:
                body += icon(kind, cx, cy, s, None)
    cols, rows = min(n, per), (n + per - 1) // per
    return svg._svg(8 + cols * tw + (cols - 1) * 16, 8 + rows * th + (rows - 1) * 14, body)


def beads(tens, s=16, per=None):
    """a bead string of `tens` tens, colors swap every 10 (red, white). per = tens on each string (rows)."""
    per = per or tens
    rows = (tens + per - 1) // per
    W = per * 10 * s + 16
    body = ""
    for r in range(rows):
        y = 4 + r * (s + 12) + s / 2
        n = min(per, tens - r * per) * 10
        body += f'<line x1="2" y1="{y}" x2="{n*s+14}" y2="{y}" stroke="#555" stroke-width="2"/>'
        for i in range(n):
            k = r * per * 10 + i
            c = RED if (k // 10) % 2 == 0 else "white"
            body += f'<circle cx="{8+i*s+s/2}" cy="{y}" r="{s*0.46}" fill="{c}" stroke="#222" stroke-width="1.4"/>'
    return svg._svg(W, rows * (s + 12) - 4, body)


def hwin(top_left, rows=3, cols=10, blanks=(), shade=(), ring=(), cell=46, fs=21):
    """a window of the hundred square starting at top_left. blanks = empty cells to write in;
    shade = yellow cells; ring = blue circles."""
    body = ""
    for r in range(rows):
        for c in range(cols):
            v = top_left + r * 10 + c
            x, y = 4 + c * cell, 4 + r * cell
            fill = "#fff3b0" if v in shade else "white"
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill}" stroke="#444" stroke-width="1.6"/>'
            if v not in blanks:
                body += f'<text x="{x+cell/2}" y="{y+cell/2+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
            if v in ring:
                body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.4}" fill="none" stroke="{BLU}" stroke-width="3"/>'
    out = svg._svg(8 + cols * cell, 8 + rows * cell, body)
    return _w(out) if blanks else out


def rods(n, s=14, gap=8):
    """n tens rods lying flat, one under another in a column (for ___ tens)."""
    body = ""
    for t in range(n):
        y = 4 + t * (s + gap)
        body += f'<rect x="4" y="{y}" width="{10*s}" height="{s}" fill="{ROD}" stroke="#222" stroke-width="1.4"/>'
        body += "".join(f'<line x1="{4+i*s}" y1="{y}" x2="{4+i*s}" y2="{y+s}" stroke="#8a6d00" stroke-width="0.7"/>' for i in range(1, 10))
    return svg._svg(8 + 10 * s, 8 + n * (s + gap) - gap, body)


def vrods(n, s=13, gap=6, ones=0):
    """n tens rods standing up side by side (base 10), plus loose ones."""
    return b10(n * 10 + ones, s)


# ---------- sentence frames ----------
def fr(text):
    """one big frame line: {B} = box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def frs(*texts):
    return "".join(fr(t) for t in texts)


TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


def bundles(n, loose=0, s=1.0, per=5):
    """n bundles of 10 straws (a red band around each), then `loose` single straws."""
    bw, bh, gap = 46 * s, 96 * s, 14 * s
    body = ""
    for b in range(n):
        x0, y0 = 4 + (b % per) * (bw + gap), 4 + (b // per) * (bh + gap)
        for i in range(10):
            x = x0 + 4 * s + i * 3.9 * s
            body += f'<rect x="{x}" y="{y0}" width="{4.6*s}" height="{bh}" rx="2" fill="#f6d55c" stroke="#8a6d00" stroke-width="0.9"/>'
        body += f'<rect x="{x0}" y="{y0+bh*0.44}" width="{bw}" height="{11*s}" rx="3" fill="{RED}" stroke="#222" stroke-width="1.4"/>'
    rows = max(1, (n + per - 1) // per)
    lx = 4 + min(n, per) * (bw + gap) + 6 if n else 4
    ly = 4 + (rows - 1) * (bh + gap)
    for i in range(loose):
        body += f'<rect x="{lx+i*13*s}" y="{ly}" width="{5*s}" height="{bh}" rx="2" fill="#f6d55c" stroke="#8a6d00" stroke-width="1"/>'
    W = max(lx + loose * 13 * s + 4, 8 + min(n, per) * (bw + gap) - gap)
    return svg._svg(W, rows * (bh + gap) - gap + 8, body)


def tens_tab(rows, s=9, cw=(190, 110, 150)):
    """Base 10 | Number | How many tens? rows = [(tens, show_number, show_tens)]: rods drawn flat, stacked."""
    heads = ("Base 10", "Number", "How many tens?")
    rw = min(10 * s, (cw[0] - 24) // 2)          # 2 rods side by side stay inside the Base 10 column
    body, y = "", 4
    for i, lab in enumerate(heads):
        x = 4 + sum(cw[:i])
        body += (f'<rect x="{x}" y="{y}" width="{cw[i]}" height="38" fill="{HEAD}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw[i]/2}" y="{y+26}" {_F} font-size="19" font-weight="700" text-anchor="middle">{lab}</text>')
    y += 38
    for t, sn, st in rows:
        h = max(52, ((t + 1) // 2) * (s + 4) + 12)
        for i in range(3):
            x = 4 + sum(cw[:i])
            body += f'<rect x="{x}" y="{y}" width="{cw[i]}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>'
        for k in range(t):
            rx, ry = 12 + (k % 2) * (rw + 8), y + 6 + (k // 2) * (s + 4)
            body += f'<rect x="{rx}" y="{ry}" width="{rw}" height="{s}" fill="{ROD}" stroke="#222" stroke-width="1.1"/>'
        cx1, cx2 = 4 + cw[0] + cw[1] / 2, 4 + cw[0] + cw[1] + cw[2] / 2
        if sn:
            body += f'<text x="{cx1}" y="{y+h/2+10}" {_F} font-size="28" text-anchor="middle">{t*10}</text>'
        else:
            body += f'<rect x="{cx1-30}" y="{y+h/2-18}" width="60" height="36" rx="4" fill="white" stroke="#222" stroke-width="1.8"/>'
        if st:
            body += f'<text x="{cx2}" y="{y+h/2+9}" {_F} font-size="24" text-anchor="middle">{t} tens</text>'
        else:
            body += (f'<rect x="{cx2-50}" y="{y+h/2-18}" width="44" height="36" rx="4" fill="white" stroke="#222" stroke-width="1.8"/>'
                     f'<text x="{cx2+2}" y="{y+h/2+9}" {_F} font-size="24">tens</text>')
        y += h
    return _w(svg._svg(8 + sum(cw), y + 4, body))


def rod_ones(s=22):
    """1 ten rod next to 10 single cubes: 1 ten = 10 ones."""
    body = f'<rect x="4" y="4" width="{10*s}" height="{s}" fill="{ROD}" stroke="#222" stroke-width="1.6"/>'
    body += "".join(f'<line x1="{4+i*s}" y1="4" x2="{4+i*s}" y2="{4+s}" stroke="#8a6d00" stroke-width="0.8"/>' for i in range(1, 10))
    body += f'<text x="{4+10*s+26}" y="{4+s*0.8}" {_F} font-size="{s*1.2}" text-anchor="middle">=</text>'
    x0 = 4 + 10 * s + 50
    body += "".join(f'<rect x="{x0+i*(s+5)}" y="4" width="{s}" height="{s}" fill="{RED}" stroke="#222" stroke-width="1.4"/>' for i in range(10))
    return svg._svg(x0 + 10 * (s + 5) + 4, s + 8, body)
