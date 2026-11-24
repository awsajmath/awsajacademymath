"""Shared helpers for year batch yb50, fork A (G2 Units of time, G2 Add and subtract mass).
Not a lesson (the leading underscore keeps it from auto-loading).
Pictures for SPED / ELL students: a unit ladder for time (second, minute, hour, day, week with the x 60, x 60, x 24,
x 7 steps), lettered time cards to order, and mass pictures (a kitchen dial with an object on the pan, price-tag style
mass labels). Every picture uses svg._svg (width, height, viewBox)."""
import svg
from defs._yb18 import F, INK

CARD = ["#fdeebd", "#d6ecd0", "#cfe3f6", "#f8cfca"]


def ladder(units=("second", "minute", "hour", "day", "week"), steps=("60", "60", "24", "7"), bw=118, bh=62, gap=74, fs=24, hi=None):
    """the unit ladder: boxes in a row, smallest unit on the left; each arrow says how many of the smaller unit make
    one of the bigger. hi = index of a box to color (the unit in focus)."""
    b = ""
    for i, u in enumerate(units):
        x = 6 + i * (bw + gap)
        fill = "#fff3a6" if i == hi else CARD[i % 4]
        b += (f'<rect x="{x}" y="34" width="{bw}" height="{bh}" rx="12" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
              f'<text x="{x+bw/2}" y="{34+bh/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">1 {u}</text>')
        if i < len(steps):
            x1, x2 = x + bw + 6, x + bw + gap - 6
            b += (f'<line x1="{x2}" y1="{34+bh/2}" x2="{x1+10}" y2="{34+bh/2}" stroke="{INK}" stroke-width="2.6"/>'
                  f'<polygon points="{x1},{34+bh/2} {x1+12},{34+bh/2-7} {x1+12},{34+bh/2+7}" fill="{INK}"/>'
                  f'<text x="{(x1+x2)/2}" y="24" {F} font-size="{fs-2}" font-weight="700" text-anchor="middle" fill="#c0392b">{steps[i]}</text>')
    W = 12 + len(units) * (bw + gap) - gap
    return svg._svg(W, 34 + bh + 8, b)


def tcards(items, w=190, h=74, fs=27, gap=22):
    """lettered cards in a row: items = ["1 minute", "90 seconds", ...]; letters A, B, C above each card."""
    b = ""
    for i, t in enumerate(items):
        x = 6 + i * (w + gap)
        b += (f'<text x="{x+w/2}" y="{fs+2}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{"ABCD"[i]}</text>'
              f'<rect x="{x}" y="{fs+10}" width="{w}" height="{h}" rx="12" fill="{CARD[i % 4]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
              f'<text x="{x+w/2}" y="{fs+10+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')
    return svg._svg(12 + len(items) * (w + gap) - gap, fs + h + 16, b)


def acts(items, w=210, h=66, fs=24, gap=40):
    """activity cards in a row (no letters), to circle."""
    b = ""
    for i, t in enumerate(items):
        x = 6 + i * (w + gap)
        b += (f'<rect x="{x}" y="6" width="{w}" height="{h}" rx="12" fill="{CARD[(i+1) % 4]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
              f'<text x="{x+w/2}" y="{6+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')
    return svg._svg(12 + len(items) * (w + gap) - gap, h + 12, b)


def tagged(items, s=90, gap=40, fs=24):
    """objects in a row, each with a yellow mass label under it. items = [(icon_name, "2 kg 300 g"), ...]."""
    from defs._cc_b3 import icon
    import re
    b, x = "", 6
    tw = max(len(t) for _, t in items) * fs * 0.55 + 24
    cw = max(s, tw)
    for k, t in items:
        ic = icon(k, s)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', ic.strip())
        m = re.search(r'viewBox="([\d.\s-]+)"', ic)
        vw, vh = [float(v) for v in m.group(1).split()[2:]] if m else (s, s)
        sc = s / max(vw, vh)
        b += f'<g transform="translate({x + (cw - vw*sc)/2},{6}) scale({sc})">{inner}</g>'
        b += (f'<rect x="{x+(cw-tw)/2}" y="{s+14}" width="{tw}" height="{fs+18}" rx="6" fill="#fff3a6" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x+cw/2}" y="{s+14+(fs+18)/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')
        x += cw + gap
    return svg._svg(x - gap + 6, s + fs + 40, b)


def cmpcards(a, b, w=200, h=74, fs=30, bx=78, gap=26):
    """two time cards with an empty square between them to write <, > or =."""
    x2 = 6 + w + gap * 2 + bx
    s = (f'<rect x="6" y="6" width="{w}" height="{h}" rx="12" fill="{CARD[0]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
         f'<text x="{6+w/2}" y="{6+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{a}</text>'
         f'<rect x="{6+w+gap}" y="{6+(h-bx)/2}" width="{bx}" height="{bx}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
         f'<rect x="{x2}" y="6" width="{w}" height="{h}" rx="12" fill="{CARD[2]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
         f'<text x="{x2+w/2}" y="{6+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{b}</text>')
    out = svg._svg(x2 + w + 6, max(h, bx) + 12, s)
    return out.replace('<svg ', '<svg data-write="1" ', 1)


def acts2(items, w=300, h=84, fs=32, gap=24):
    """activity cards stacked in a column (big), to circle."""
    b = ""
    for i, t in enumerate(items):
        y = 6 + i * (h + gap)
        b += (f'<rect x="6" y="{y}" width="{w}" height="{h}" rx="14" fill="{CARD[(i+1) % 4]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
              f'<text x="{6+w/2}" y="{y+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')
    return svg._svg(w + 12, len(items) * (h + gap) - gap + 12, b)
