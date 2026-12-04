"""The ONE analog clock drawing (Tim, 4 Dec). Every renderer uses this look: lessons, papers, warm-ups, homework, Regenerate.
The JS twin is lessons/_kit/clock.js (same geometry, same numbers); keep the two in step. Documented in
handoff/picture-fixes/MANIPULATIVES.md.

    clock_svg(h, m, size="3.5cm", ...)   -> an <svg> string

Rules it keeps:
- large numbers 1 to 12, never hidden by the hands: the hands stop short of the number ring and each number has a white
  halo, so a hand never runs through a digit;
- the hour hand is thick and clearly shorter than the minute hand (40 and 62 units of 100); the hour hand moves between
  the hours with the minutes (3:30 points half way between 3 and 4);
- 60 minute ticks, the 5-minute ticks longer and thicker;
- at least 3.5 cm across on paper (the default width); on slides give a size that fills at least 60% of its space.
Options: hands=False draws a blank face (for "draw the hands"), minute_hand / hour_hand False to draw one hand only,
numbers=False for a face with ticks only, colors for the hands."""
import math

INK = "#222"
HOUR_COL = "#1f3a93"      # hour hand: dark blue, thick, short
MIN_COL = "#B3261E"       # minute hand: red, thin, long


def _pt(cx, cy, r, ang_deg):
    a = math.radians(ang_deg - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def clock_svg(h=3, m=0, size="3.5cm", hands=True, hour_hand=True, minute_hand=True, numbers=True,
              hour_col=HOUR_COL, min_col=MIN_COL, face="white", label=None):
    """an analog clock showing h:m. size: any CSS length (default 3.5cm, the paper minimum) or a number (px)."""
    c = 100                                    # viewBox 0 0 200 200, centre (100, 100), face radius 94
    w = f"{size}px" if isinstance(size, (int, float)) else size
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="{w}" height="{w}" role="img" '
           f'aria-label="{label or f"clock showing {h}:{m:02d}"}" class="aclock">',
           f'<circle cx="{c}" cy="{c}" r="94" fill="{face}" stroke="{INK}" stroke-width="5"/>']
    for i in range(60):                        # minute ticks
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
        out.append(f'<circle cx="{c}" cy="{c}" r="6.5" fill="{INK}"/>')
    if numbers:                                # drawn last, with a white halo: never hidden by a hand
        for n in range(1, 13):
            x, y = _pt(c, c, 66, n * 30)
            out.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" dominant-baseline="central" '
                       f'font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" font-size="24" fill="{INK}" '
                       f'stroke="white" stroke-width="5" paint-order="stroke" stroke-linejoin="round">{n}</text>')
    out.append('</svg>')
    return "".join(out)


if __name__ == "__main__":                     # a picture sheet of 6 times: python3 clock.py > clocks.html
    times = [(8, 0), (12, 30), (3, 15), (9, 45), (6, 30), (11, 55)]
    cells = "".join(f'<figure style="margin:0;text-align:center">{clock_svg(h, m, "5cm")}'
                    f'<figcaption style="font:700 22px Arial">{h}:{m:02d}</figcaption></figure>' for h, m in times)
    print(f'<!doctype html><meta charset="utf-8"><body style="margin:24px;font-family:Arial">'
          f'<h2>One analog clock (lessons/_kit/clock.py + clock.js)</h2>'
          f'<div style="display:grid;grid-template-columns:repeat(3,auto);gap:28px;justify-content:start">{cells}</div>'
          f'<p>Paper: 3.5 cm minimum (here 5 cm). <b>Hour hand</b> thick, blue, short; <b>minute hand</b> thin, red, long; '
          f'numbers on top with a white halo.</p></body>')
