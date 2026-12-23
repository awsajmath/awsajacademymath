"""Shared drawings for the G2 W09 lessons: Multiples of 10, Apply number bonds within 10, Inverse operations,
Make decisions, and the custom CCSS lessons (one-step and two-step word problems with bar models, add up to four
two-digit numbers). Not a lesson (the leading underscore keeps it from auto-loading)."""
import re
import svg
from lessons import BOX, SBOX
from defs._g2_mult import F, frame, vis, coins, cards, sort_box, groups, pw, roomy  # noqa: F401
from defs._g1_add_sub import digit_chart, draw_box, named  # noqa: F401
from defs._g2_numberline import nl, pick  # noqa: F401

WHOLE, PART, PART2, QRED, INK = "#fff1c9", "#dcebfa", "#e3f3dc", "#d12f2f", "#222"
WR = lambda s: s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _cell(x, y, w, h, v, fill, fs=24):
    """one bar cell: v None = empty box to write in, '?' = the unknown (red), else the value."""
    if v is None:
        return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    col = QRED if v == "?" else INK
    wt = ' font-weight="700"' if v == "?" else ""
    return (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
            f'<text x="{x+w/2:.1f}" y="{y+h/2+fs*0.36:.1f}" {F} font-size="{fs}"{wt} fill="{col}" text-anchor="middle">{v}</text>')


def bm(whole, parts, widths=None, W=380, h=46, tag=None):
    """bar model: the whole on top, the parts below. None = empty box, '?' = the unknown.
    widths = relative part sizes (default: the part values when they are numbers). tag = small word left of the bar."""
    if widths is None:
        widths = [p if isinstance(p, (int, float)) else 1 for p in parts]
        if any(not isinstance(p, (int, float)) for p in parts) and isinstance(whole, (int, float)):
            known = sum(p for p in parts if isinstance(p, (int, float)))
            rest = max(whole - known, whole * 0.2)
            k = sum(1 for p in parts if not isinstance(p, (int, float)))
            widths = [p if isinstance(p, (int, float)) else rest / k for p in parts]
    tot = sum(widths)
    lx = 0 if tag is None else 96
    body = ""
    if tag:
        body += f'<text x="4" y="{4+h+8}" {F} font-size="19" font-weight="700">{tag}</text>'
    body += _cell(lx + 4, 4, W, h, whole, WHOLE)
    x = lx + 4
    for i, (p, wd) in enumerate(zip(parts, widths)):
        w = W * wd / tot
        body += _cell(x, 4 + h, w, h, p, PART if i % 2 == 0 else PART2)
        x += w
    out = svg._svg(lx + W + 8, 2 * h + 8, body)
    return WR(out) if (whole is None or None in parts) else out


# a bar that stands for a colored thing (the red ribbon) has a light tint of that color
TINT = {"red": "#f8cfca", "blue": "#cfe3f8", "green": "#cfeccb", "yellow": "#fdeeb0", "black": "#d9d9d9", "white": "#ffffff"}


def cmp(n1, a, n2, b, diff="?", W=380, h=50, lw=92, wa=None, wb=None):
    """comparison bars: n1 has a, n2 has b (b bigger). The gap (difference) is dashed with `diff` in it.
    a or b may be '?' or None; wa / wb = drawn lengths when a value is unknown."""
    wa = wa or (a if isinstance(a, (int, float)) else 1)
    wb = wb or (b if isinstance(b, (int, float)) else 1)
    u = W / wb
    body = (f'<text x="4" y="{4+h/2+7}" {F} font-weight="700" font-size="20">{n1}</text>'
            + _cell(lw, 4, wa * u, h, a, TINT.get(n1, PART))
            + f'<text x="4" y="{h+20+h/2+7}" {F} font-weight="700" font-size="20">{n2}</text>'
            + _cell(lw, h + 20, wb * u, h, b, TINT.get(n2, PART2)))
    gx = lw + wa * u
    body += f'<rect x="{gx:.1f}" y="4" width="{W-wa*u:.1f}" height="{h}" fill="none" stroke="#888" stroke-width="2" stroke-dasharray="7 5"/>'
    if diff is not None:
        col = QRED if diff == "?" else INK
        body += f'<text x="{gx+(W-wa*u)/2:.1f}" y="{4+h/2+8}" {F} font-size="23" font-weight="700" fill="{col}" text-anchor="middle">{diff}</text>'
    out = svg._svg(lw + W + 6, 2 * h + 26, body)
    return WR(out) if None in (a, b, diff) else out


def tf10(n, cell=34, frames=None, ones=0, per_row=3):
    """ten frames filled with yellow tens counters ('10'); n counters across ceil(n/10) frames (or `frames`).
    ones = red ones counters in an extra frame."""
    k = frames or max(1, -(-n // 10))
    fw, fh, gap = 5 * cell, 2 * cell, 14
    body = ""
    for f in range(k + (1 if ones else 0)):
        x0 = 4 + (f % per_row) * (fw + gap); y0 = 4 + (f // per_row) * (fh + gap)
        body += f'<rect x="{x0}" y="{y0}" width="{fw}" height="{fh}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        for j in range(1, 5):
            body += f'<line x1="{x0+j*cell}" y1="{y0}" x2="{x0+j*cell}" y2="{y0+fh}" stroke="{INK}" stroke-width="1.4"/>'
        body += f'<line x1="{x0}" y1="{y0+cell}" x2="{x0+fw}" y2="{y0+cell}" stroke="{INK}" stroke-width="1.4"/>'
        cnt = min(10, max(0, n - 10 * f)) if f < k else ones
        is_one = f >= k
        for i in range(cnt):
            cx = x0 + (i % 5) * cell + cell / 2; cy = y0 + (i // 5) * cell + cell / 2
            fill = "#e04a3a" if is_one else "#f2c300"
            body += (f'<circle cx="{cx}" cy="{cy}" r="{cell*0.4}" fill="{fill}" stroke="{INK}" stroke-width="1.3"/>'
                     f'<text x="{cx}" y="{cy+cell*0.13}" {F} font-size="{cell*0.36:.0f}" font-weight="700" text-anchor="middle">{"1" if is_one else "10"}</text>')
    tot = k + (1 if ones else 0)
    cols = min(tot, per_row); rows = -(-tot // per_row)
    return svg._svg(8 + cols * fw + (cols - 1) * gap, 8 + rows * fh + (rows - 1) * gap, body)


def plus(*pics, sign="+", gap=14, fs=34):
    """pictures in a row joined by a big sign (+ or −)."""
    dims = [(float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))) for s in pics]
    H = max(h for _, h in dims)
    body, x = "", 0
    for i, (s, (w, h)) in enumerate(zip(pics, dims)):
        if i:
            body += f'<text x="{x+gap+fs*0.3}" y="{H/2+fs*0.35}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{sign}</text>'
            x += 2 * gap + fs * 0.6
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        body += f'<svg x="{x:.1f}" y="{(H-h)/2:.1f}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        x += w
    return svg._svg(x, H, body)


def tens(n, s=12):
    """base 10 rods only (n tens), in one row."""
    return svg.base10(n, 0, s=s)


def track(cells, w=64, h=50, fs=22):
    """big number track; '' = blank box to write in."""
    body = ""
    for i, c in enumerate(cells):
        x = 3 + i * w
        body += f'<rect x="{x}" y="3" width="{w}" height="{h}" fill="{"white" if c == "" else "#f3f6fa"}" stroke="{INK}" stroke-width="2.2"/>'
        if c != "":
            body += f'<text x="{x+w/2}" y="{3+h/2+fs*0.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{c}</text>'
    out = svg._svg(6 + len(cells) * w, h + 6, body)
    return WR(out) if "" in cells else out


def story(*lines_):
    """a word problem, one short sentence per line."""
    return '<div class="story">' + "".join(f'<p class="frame" style="margin:0.6mm 0">{t}</p>' for t in lines_) + '</div>'


def eqn(t):
    """an equation line; {B} = box, {S} = small box."""
    return frame(t.replace("{B}", BOX).replace("{S}", SBOX))


def op_pick(label=""):
    return frame(f'{label} {pick("add +", "subtract −")}')


def steps2(b1, b2):
    """two bars, one under the other, labeled Step 1 and Step 2."""
    out = named([("Step 1", b1), ("Step 2", b2)], lw=82)
    return WR(out) if ('data-write' in b1[:120] or 'data-write' in b2[:120]) else out


def fam_grid(rows=(("+", "+"), ("−", "−")), bw=52, bh=46, fs=30):
    """a fact family to write in: rows of number sentences '□ op □ = □', two per row, as one tidy picture."""
    sw = 3 * bw + 2 * 44 + 10
    gap = 36
    body = ""
    for r, row in enumerate(rows):
        y = 4 + r * (bh + 16)
        for c, op in enumerate(row):
            x = 4 + c * (sw + gap)
            for k in range(3):
                bx = x + k * (bw + 44)
                body += f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="4" fill="white" stroke="{INK}" stroke-width="2.2"/>'
            for k, t in enumerate((op, "=")):
                tx = x + (k + 1) * bw + k * 44 + 22
                body += f'<text x="{tx}" y="{y+bh/2+fs*0.35:.1f}" {F} font-size="{fs}" text-anchor="middle">{t}</text>'
    cols = max(len(r) for r in rows)
    return WR(svg._svg(8 + cols * sw + (cols - 1) * gap, 8 + len(rows) * (bh + 16) - 16, body))
