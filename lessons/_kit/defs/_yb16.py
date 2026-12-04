"""Shared drawings for batch yb16 (G2 length in meters, centimeters and millimeters). Not a lesson (the leading
underscore keeps it from auto-loading).
Pictures: a centimeter ruler with millimeter marks (labels in cm or in mm), an object or a plain line above it with red
dashed lines from its ends, a ruler with a start dot to draw on, a tall meter stick (marks every 10 cm) beside a door,
bookcase or plant, and simple object icons for choosing a unit. Every picture uses svg._svg (width, height, viewBox)."""
import svg
from defs._cc_b2 import thing, fit, F, INK, QRED

LINE_COL = {"green": "#2e9b4f", "blue": "#2f6fd1", "purple": "#8b4fc9", "red": "#d12f2f", "orange": "#e07b1a"}


def ruler_mm(x0, y, n, ppc, labels="cm", h=58, fs=None, mm=True):
    """a ruler from 0 to n cm, 0 mark at x0, top at y. ppc = pixels per cm. Long marks at every cm (labeled),
    a middle mark at every 5 mm, short marks at every mm (mm=False leaves them out).
    labels="cm": 0, 1, 2 ... ; labels="mm": 0, 10, 20 ... ; the unit word sits at the left end."""
    pad = 14
    fs = fs or min(22, ppc * 0.55 if labels == "cm" else ppc * 0.42)
    b = f'<rect x="{x0-pad}" y="{y}" width="{n*ppc+2*pad:.1f}" height="{h}" rx="3" fill="#fdf3c4" stroke="{INK}" stroke-width="1.8"/>'
    for i in range(n * 10 + 1):
        x = x0 + i * ppc / 10
        if i % 10 == 0:
            L, w = h * 0.42, 2
        elif i % 5 == 0:
            L, w = h * 0.30, 1.4
        elif mm:
            L, w = h * 0.20, 1
        else:
            continue
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y+L:.1f}" stroke="{INK}" stroke-width="{w}"/>'
        if i % 10 == 0:
            v = i // 10 if labels == "cm" else i
            b += f'<text x="{x:.1f}" y="{y+h*0.42+fs:.1f}" {F} font-size="{fs:.0f}" text-anchor="middle">{v}</text>'
    b += f'<text x="{x0+ppc*0.5:.1f}" y="{y+h-5}" {F} font-size="{max(12, min(16, fs*0.7)):.0f}" font-weight="700" text-anchor="middle">{labels}</text>'
    return b


def on_ruler(length, n=None, ppc=44, kind="line", color="blue", start=0, labels="cm", mm=True, h=24, guides=True):
    """an object (kind from _cc_b2.thing) or a plain colored line (kind="line") lying above a ruler.
    length and start in cm (decimals allowed: 7.5 = 75 mm). Red dashed lines drop from the two ends to the ruler."""
    n = n or int(start + length + 1.5)
    x0 = 26
    oy = 10
    ry = oy + h + 14
    a, b_ = x0 + start * ppc, x0 + (start + length) * ppc
    if kind == "line":
        c = LINE_COL.get(color, color)
        body = f'<line x1="{a:.1f}" y1="{oy+h/2:.1f}" x2="{b_:.1f}" y2="{oy+h/2:.1f}" stroke="{c}" stroke-width="5" stroke-linecap="butt"/>'
    else:
        body = thing(kind, a, b_, oy, h=h)
    if guides:
        for x in (a, b_):
            body += f'<line x1="{x:.1f}" y1="{oy+h/2:.1f}" x2="{x:.1f}" y2="{ry}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += ruler_mm(x0, ry, n, ppc, labels, mm=mm)
    return fit(svg._svg(x0 + n * ppc + 26, ry + 60, body))


def draw_on(n, ppc=44, labels="cm", mm=True):
    """a ruler with a start dot above 0 and room above it to draw a line (students write into it)."""
    x0 = 26
    ry = 70
    body = f'<circle cx="{x0}" cy="{ry-22}" r="6" fill="{INK}"/>'
    body += f'<line x1="{x0}" y1="{ry-22}" x2="{x0}" y2="{ry}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += ruler_mm(x0, ry, n, ppc, labels, mm=mm)
    s = svg._svg(x0 + n * ppc + 26, ry + 60, body)
    return fit(s)


def arrows_mm(points, n=20, ppu=26):
    """a 0 to n mm scale (a long mark every 10 mm labeled "0 mm / 10 mm / 20 mm" below and "0 cm / 1 cm / 2 cm" above),
    with lettered arrows pointing down to marks: points = [("A", 15), ...] in mm. The scale grows to the next whole cm past
    the largest point (an assessment copy with new numbers, B = 23 mm or 33 mm, drew B off the end of a 20 mm scale)."""
    n = max(n, max([-(-v // 10) * 10 for _, v in points] or [0]))
    x0, y = 40, 70
    b = f'<line x1="{x0-10}" y1="{y}" x2="{x0+n*ppu+10}" y2="{y}" stroke="{INK}" stroke-width="2.6"/>'
    for i in range(n + 1):
        x = x0 + i * ppu
        L = 18 if i % 10 == 0 else (13 if i % 5 == 0 else 9)
        b += f'<line x1="{x}" y1="{y-L}" x2="{x}" y2="{y+L}" stroke="{INK}" stroke-width="{2.4 if i % 10 == 0 else 1.6}"/>'
        if i % 10 == 0:
            b += f'<text x="{x}" y="{y+44}" {F} font-size="22" text-anchor="middle">{i} mm</text>'
            b += f'<text x="{x}" y="{y-26}" {F} font-size="18" fill="#555" text-anchor="middle">{i//10} cm</text>'
    for lt, v in points:
        x = x0 + v * ppu
        b += (f'<line x1="{x}" y1="{y-60}" x2="{x}" y2="{y-12}" stroke="#e07b1a" stroke-width="3"/>'
              f'<polygon points="{x-7},{y-20} {x+7},{y-20} {x},{y-8}" fill="#e07b1a"/>'
              f'<text x="{x+10}" y="{y-46}" {F} font-size="22" font-weight="700">{lt}</text>')
    return svg._svg(x0 + n * ppu + 40, y + 54, b)


def _object_tall(kind, x, base, top, w=70):
    """a door, bookcase, plant or box standing on the floor (base y) up to top y."""
    hgt = base - top
    if kind == "door":
        return (f'<rect x="{x}" y="{top}" width="{w}" height="{hgt}" fill="#c8955a" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x+10}" y="{top+12}" width="{w-20}" height="{hgt*0.35:.0f}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
                f'<circle cx="{x+w-12}" cy="{top+hgt*0.55:.0f}" r="4" fill="{INK}"/>')
    if kind == "bookcase":
        s = f'<rect x="{x}" y="{top}" width="{w}" height="{hgt}" fill="#e3c48f" stroke="{INK}" stroke-width="2"/>'
        k = max(2, int(hgt // 45))
        for i in range(1, k):
            yy = top + hgt * i / k
            s += f'<line x1="{x}" y1="{yy:.0f}" x2="{x+w}" y2="{yy:.0f}" stroke="{INK}" stroke-width="1.6"/>'
        for i in range(k):
            yb = top + hgt * (i + 1) / k
            for j, c in enumerate(("#d12f2f", "#2f6fd1", "#2e9b4f", "#f2c300")):
                s += f'<rect x="{x+6+j*14}" y="{yb-26:.0f}" width="10" height="24" fill="{c}" stroke="{INK}" stroke-width="0.8"/>'
        return s
    if kind == "plant":
        pot = min(40, hgt * 0.3)
        s = f'<polygon points="{x+12},{base-pot:.0f} {x+w-12},{base-pot:.0f} {x+w-20},{base} {x+20},{base}" fill="#c8693a" stroke="{INK}" stroke-width="2"/>'
        cx = x + w / 2
        s += f'<line x1="{cx}" y1="{base-pot:.0f}" x2="{cx}" y2="{top+8}" stroke="#2e7d32" stroke-width="4"/>'
        for i in range(4):
            yy = top + 12 + i * (hgt - pot - 20) / 4
            s += (f'<ellipse cx="{cx-16}" cy="{yy:.0f}" rx="16" ry="7" fill="#57b65a" stroke="{INK}" stroke-width="1"/>'
                  f'<ellipse cx="{cx+16}" cy="{yy+10:.0f}" rx="16" ry="7" fill="#57b65a" stroke="{INK}" stroke-width="1"/>')
        s += f'<ellipse cx="{cx}" cy="{top+6}" rx="9" ry="6" fill="#57b65a" stroke="{INK}" stroke-width="1"/>'
        return s
    # box / cupboard
    return f'<rect x="{x}" y="{top}" width="{w}" height="{hgt}" fill="#9fc6ef" stroke="{INK}" stroke-width="2"/>'


def tall(height_cm, kind="door", top_cm=200, ppcm=1.15, labels=True):
    """a tall meter stick from 0 to top_cm (a mark every 10 cm; "1 m", "2 m" labeled big, the 10 cm marks in
    between labeled small 10 ... 90) with an object standing beside it, a red dashed line from its top to the stick."""
    base = 20 + top_cm * ppcm
    sx = 120                                   # stick left edge
    sw = 40
    b = f'<line x1="10" y1="{base}" x2="{sx+sw+30}" y2="{base}" stroke="#777" stroke-width="2"/>'
    b += f'<rect x="{sx}" y="{20-6}" width="{sw}" height="{top_cm*ppcm+6:.0f}" fill="#bfe0f7" stroke="{INK}" stroke-width="1.8"/>'
    for c in range(0, top_cm + 1, 10):
        y = base - c * ppcm
        big = c % 100 == 0
        b += f'<line x1="{sx}" y1="{y:.1f}" x2="{sx+(sw if big else 14 if c % 50 else 22)}" y2="{y:.1f}" stroke="{INK}" stroke-width="{2.4 if big else 1.4}"/>'
        if big:
            b += f'<text x="{sx+sw+6}" y="{y+8:.1f}" {F} font-size="26" font-weight="700">{"0" if c == 0 else str(c//100)+" m"}</text>'
        elif labels and c % 20 == 0:
            b += f'<text x="{sx+sw+6}" y="{y+6:.1f}" {F} font-size="20" fill="#444">{c % 100}</text>'
    top = base - height_cm * ppcm
    b += _object_tall(kind, 20, base, top, w=80)
    b += f'<line x1="20" y1="{top:.1f}" x2="{sx}" y2="{top:.1f}" stroke="{QRED}" stroke-width="1.8" stroke-dasharray="5 3"/>'
    return svg._svg(sx + sw + 72, base + 8, b).replace('<svg ', '<svg data-write="1" ', 1)   # more room: it is read closely


def icon(kind, s=1.0):
    """simple pictures for choosing a unit (about 150 x 90)."""
    W, H = 150, 90
    if kind in ("crayon", "pencil", "eraser", "marker", "glue"):
        b = thing(kind, 15, 135, 32, h=26)
    elif kind == "ant":
        b = (f'<ellipse cx="50" cy="50" rx="14" ry="10" fill="#333"/><ellipse cx="76" cy="50" rx="10" ry="8" fill="#333"/>'
             f'<ellipse cx="100" cy="48" rx="12" ry="11" fill="#333"/>'
             + "".join(f'<line x1="{x}" y1="52" x2="{x+d}" y2="72" stroke="#333" stroke-width="2.5"/>' for x, d in ((66, -10), (76, 0), (86, 10)))
             + '<line x1="106" y1="40" x2="118" y2="24" stroke="#333" stroke-width="2"/>')
    elif kind in ("door", "bookcase", "plant"):
        return svg._svg(80 * s, 100 * s, f'<g transform="scale({s})">{_object_tall(kind, 10, 96, 4, w=60)}</g>')
    elif kind == "field":
        b = (f'<rect x="8" y="12" width="134" height="68" fill="#57b65a" stroke="{INK}" stroke-width="2"/>'
             f'<line x1="75" y1="12" x2="75" y2="80" stroke="white" stroke-width="2.5"/><circle cx="75" cy="46" r="13" fill="none" stroke="white" stroke-width="2.5"/>'
             f'<rect x="8" y="30" width="16" height="32" fill="none" stroke="white" stroke-width="2.5"/><rect x="126" y="30" width="16" height="32" fill="none" stroke="white" stroke-width="2.5"/>')
    elif kind == "book":
        b = (f'<rect x="40" y="10" width="70" height="72" rx="3" fill="#2f6fd1" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="52" y="24" width="46" height="14" fill="white"/>')
    elif kind == "stamp":
        b = (f'<rect x="55" y="25" width="40" height="44" fill="#f4a6b8" stroke="{INK}" stroke-width="2" stroke-dasharray="3 2"/>'
             f'<circle cx="75" cy="47" r="9" fill="#d12f2f"/>')
    elif kind == "bus":
        b = (f'<rect x="10" y="18" width="130" height="52" rx="8" fill="#f2c300" stroke="{INK}" stroke-width="2"/>'
             + "".join(f'<rect x="{x}" y="26" width="20" height="18" fill="#bfe0f7" stroke="{INK}" stroke-width="1.2"/>' for x in (20, 46, 72, 98))
             + f'<circle cx="38" cy="72" r="10" fill="#333"/><circle cx="112" cy="72" r="10" fill="#333"/>')
    elif kind == "bed":
        b = (f'<rect x="10" y="40" width="130" height="26" fill="#9fc6ef" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="10" y="22" width="12" height="56" fill="#c8955a" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="26" y="30" width="30" height="12" rx="5" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    else:   # bee, seed, bead: a small dot
        b = f'<circle cx="75" cy="46" r="6" fill="#7a5230" stroke="{INK}" stroke-width="1.5"/>'
    return svg._svg(W * s, H * s, b if s == 1 else f'<g transform="scale({s})">{b}</g>').replace(
        f'viewBox="0 0 {W*s} {H*s}"', f'viewBox="0 0 {W*s:g} {H*s:g}"')


def units_scale():
    """1 cm = 10 mm, drawn big: one centimeter split into 10 millimeters."""
    ppm = 22
    x0, y = 30, 40
    b = f'<rect x="{x0}" y="{y}" width="{10*ppm}" height="40" fill="#fdf3c4" stroke="{INK}" stroke-width="2"/>'
    for i in range(11):
        x = x0 + i * ppm
        b += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+(40 if i in (0, 10) else 18)}" stroke="{INK}" stroke-width="{2 if i in (0, 10) else 1.4}"/>'
    b += f'<text x="{x0+5*ppm}" y="{y-12}" {F} font-size="22" font-weight="700" text-anchor="middle">1 cm</text>'
    for i in range(11):                      # count the marks 0 to 10 (a "1" in every gap read as 1 1 1 1 ...: audit G2)
        b += f'<text x="{x0+i*ppm}" y="{y+64}" {F} font-size="15" text-anchor="middle">{i}</text>'
    b += f'<text x="{x0+5*ppm}" y="{y+90}" {F} font-size="20" text-anchor="middle">10 mm</text>'
    return svg._svg(10 * ppm + 60, y + 100, b)


def beside_ruler(kind="bookcase", h=150):
    """a tall object (bookcase, door) with a 15 cm ruler lying on the floor beside it, to compare their sizes."""
    base = h + 10
    b = _object_tall(kind, 16, base, 10, w=70)
    b += f'<rect x="120" y="{base-28}" width="190" height="26" rx="3" fill="#fdf3c4" stroke="{INK}" stroke-width="1.8"/>'
    b += "".join(f'<line x1="{120+i*190/15:.1f}" y1="{base-28}" x2="{120+i*190/15:.1f}" y2="{base-18}" stroke="{INK}" stroke-width="1.4"/>' for i in range(1, 15))
    b += f'<line x1="6" y1="{base}" x2="330" y2="{base}" stroke="#777" stroke-width="2"/>'
    b += f'<text x="215" y="{base-38}" {F} font-size="22" text-anchor="middle">ruler: 15 cm</text>'
    return svg._svg(336, base + 6, b)
