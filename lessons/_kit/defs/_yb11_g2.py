"""Helpers for batch yb11, the G2 W13 upgrades (Apply number bonds within 10, Add and subtract on a number line,
Estimate on a number line to 1,000). Not a lesson (leading underscore): imported by those defs."""
from svg import _svg, whole_ring

F = 'font-family="Andika, sans-serif"'
INK, SHADE = "#222", "#8fc3f0"


def frac_bar(n, k, W=300, h=60):
    """a bar cut into n equal parts with the first k shaded (warm-up fraction pictures)."""
    w = W / n
    body = ''.join(f'<rect x="{4 + i * w:.1f}" y="4" width="{w:.1f}" height="{h}" fill="{SHADE if i < k else "white"}" '
                   f'stroke="{INK}" stroke-width="2.6"/>' for i in range(n))
    out = _svg(W + 8, h + 8, body)
    return whole_ring(out, 4, 4, W, h) if n > 1 and k >= n else out


def pairs(n, r=13, gap=34, color="#2f6fd6"):
    """n dots in pairs (two rows), so odd and even show: an even number has no dot left over."""
    cols = -(-n // 2)
    body = ''
    for i in range(n):
        c, row = i // 2, i % 2
        body += f'<circle cx="{6 + r + c * gap}" cy="{6 + r + row * gap}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
    return _svg(12 + 2 * r + (cols - 1) * gap, 12 + 2 * r + gap, body)


def pv(h, t, o, r=17, per_col=3):
    """svg.pv_counters with the extra right margin trimmed, so the counters sit centered in their cell."""
    import re
    import svg
    s = svg.pv_counters(h, t, o, r=r, per_col=per_col)
    w = float(re.search(r'width="([\d.]+)"', s).group(1)) - 6
    s = re.sub(r'viewBox="0 0 [\d.]+ ', f'viewBox="0 0 {w:g} ', s, count=1)
    return re.sub(r'width="[\d.]+"', f'width="{w:g}"', s, count=1)


def join(*pics, sign="+", gap=14, fs=34):
    """pictures in a row joined by a big sign (+, − or ""), drawn as ONE svg (groups, not nested svgs), centered."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))) for s in pics]
    H = max(h for _, h in dims)
    body, x = "", 0
    for i, (s, (w, h)) in enumerate(zip(pics, dims)):
        if i:
            if sign:
                body += f'<text x="{x + gap + fs * 0.3:.1f}" y="{H / 2 + fs * 0.35:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{sign}</text>'
                x += 2 * gap + fs * 0.6
            else:
                x += gap
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        body += f'<g transform="translate({x:.1f},{(H - h) / 2:.1f})">{inner}</g>'
        x += w
    return _svg(round(x, 1), H, body)
