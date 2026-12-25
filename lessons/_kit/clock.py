"""The ONE analog clock drawing (Tim, 4 Dec). Every renderer uses this look: lessons, papers, warm-ups, homework, Regenerate.
The JS twin is lessons/_kit/clock.js (same geometry, same numbers); keep the two in step. Documented in
handoff/picture-fixes/MANIPULATIVES.md.

    clock_svg(h, m, size="4.5cm", ...)   -> an <svg> string

Rules it keeps:
- large numbers 1 to 12, never hidden by the hands: the hands stop short of the number ring and each number has a white
  halo, so a hand never runs through a digit;
- the hour hand is thick and clearly shorter than the minute hand (40 and 62 units of 100); the hour hand moves between
  the hours with the minutes (3:30 points half way between 3 and 4);
- 60 minute tick marks, the 5-minute tick marks longer and thicker;
- at least 4.5 cm across on paper (the default width); on slides give a size that fills at least 70% of its area;
- hour hand BLUE, minute hand RED (as the clock tool); in grayscale they still differ by length and thickness;
- key=True adds a tiny key under the face ("hour" in blue, "minute" in red): use it on PK4 to G2 Support papers and on
  lesson slides that teach time.
Options: hands=False draws a blank face (for "draw the hands"), minute_hand / hour_hand False to draw one hand only,
numbers=False for a face with tick marks only, colors for the hands."""
import math
import re

INK = "#222"
HOUR_COL = "#1565C0"      # hour hand: BLUE, thick, short (Tim, 4 Dec: matches the clock tool)
MIN_COL = "#D32F2F"       # minute hand: RED, long, thinner


def _pt(cx, cy, r, ang_deg):
    a = math.radians(ang_deg - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def clock_svg(h=3, m=0, size="4.5cm", hands=True, hour_hand=True, minute_hand=True, numbers=True,
              hour_col=HOUR_COL, min_col=MIN_COL, face="white", label=None, key=False):
    """an analog clock showing h:m. size: any CSS length (default 4.5cm, the paper minimum) or a number (px)."""
    c = 100                                    # viewBox 0 0 200 200, centre (100, 100), face radius 94
    w = f"{size}px" if isinstance(size, (int, float)) else size
    vh = 232 if key else 200
    hw = w
    if key:                                    # keep the face the asked size; the key adds height below it
        mm = re.match(r"([\d.]+)(\D*)$", w)
        hw = f"{float(mm.group(1)) * vh / 200:g}{mm.group(2)}" if mm else w
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 {vh}" width="{w}" height="{hw}" role="img" '
           f'aria-label="{label or f"clock showing {h}:{m:02d}"}" class="aclock">',
           f'<circle cx="{c}" cy="{c}" r="94" fill="{face}" stroke="{INK}" stroke-width="5"/>']
    for i in range(60):                        # minute tick marks
        five = i % 5 == 0
        x1, y1 = _pt(c, c, 90, i * 6)
        x2, y2 = _pt(c, c, 80 if five else 85, i * 6)
        out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{INK}" '
                   f'stroke-width="{3.2 if five else 1.4}" stroke-linecap="round"/>')
    if hands:
        hm = (h % 12) * 30 + m * 0.5           # the hour hand moves with the minutes
        mm = m * 6
        if minute_hand:
            x, y = _pt(c, c, 62, mm)
            out.append(f'<line x1="{c}" y1="{c}" x2="{x:.2f}" y2="{y:.2f}" stroke="{min_col}" stroke-width="5.5" stroke-linecap="round"/>')
        if hour_hand:
            x, y = _pt(c, c, 40, hm)
            out.append(f'<line x1="{c}" y1="{c}" x2="{x:.2f}" y2="{y:.2f}" stroke="{hour_col}" stroke-width="11" stroke-linecap="round"/>')
        if minute_hand and hour_hand and abs((m * 6 - (h % 12 + m / 60) * 30 + 180) % 360 - 180) < 12:
            out[-2], out[-1] = out[-1], out[-2]   # nearly the same direction: long thin hand on top, so both show
        out.append(f'<circle cx="{c}" cy="{c}" r="6.5" fill="{INK}"/>')
    if numbers:                                # drawn last, with a white halo: never hidden by a hand
        for n in range(1, 13):
            x, y = _pt(c, c, 66, n * 30)
            out.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" dominant-baseline="central" '
                       f'font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" font-size="24" fill="{INK}" '
                       f'stroke="white" stroke-width="5" paint-order="stroke" stroke-linejoin="round">{n}</text>')
    if key:
        out.append(f'<g font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" font-size="17">'
                   f'<line x1="12" y1="218" x2="38" y2="218" stroke="{hour_col}" stroke-width="11" stroke-linecap="round"/>'
                   f'<text x="45" y="218" dominant-baseline="central" fill="{hour_col}">hour</text>'
                   f'<line x1="94" y1="218" x2="124" y2="218" stroke="{min_col}" stroke-width="5.5" stroke-linecap="round"/>'
                   f'<text x="131" y="218" dominant-baseline="central" fill="{min_col}">minute</text></g>')
    out.append('</svg>')
    return "".join(out)


if __name__ == "__main__":                     # picture sheet: python3 clock.py > clocks.html (print at 100%)
    times = [(8, 0), (12, 30), (3, 15), (9, 45), (6, 30), (11, 55)]
    def row(gray):
        st = 'filter:grayscale(1);' if gray else ''
        return "".join(f'<figure style="{st}margin:0;text-align:center">{clock_svg(h, m, "4.5cm", key=(i == 0))}'
                       f'<figcaption style="font:700 14pt Arial">{h}:{m:02d}</figcaption></figure>'
                       for i, (h, m) in enumerate(times))
    grid = 'display:grid;grid-template-columns:repeat(6,4.5cm);gap:0.6cm'
    print(f'<!doctype html><meta charset="utf-8"><style>@page{{size:A4 landscape;margin:1cm}}</style>'
          f'<body style="margin:1cm;font-family:Arial"><h2 style="margin:0 0 .3cm">One analog clock: real paper size (4.5 cm)</h2>'
          f'<p style="margin:0 0 .3cm">Color. The first clock shows the key (PK4 to G2 Support papers, time-teaching slides).</p>'
          f'<div style="{grid}">{row(False)}</div>'
          f'<p style="margin:.5cm 0 .3cm">Grayscale print: the hands still differ by length and thickness.</p>'
          f'<div style="{grid}">{row(True)}</div></body>')
