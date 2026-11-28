"""Small SVG drawings for problems WRM has no picture for."""

def _svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'

RING = "#1f6fd6"   # Tim (25 Nov, request 8): a whole (e.g. 10/10) shows a blue ring around all its parts


# Andika advance widths per 100 px (ASCII 32..126, measured in Chromium), for sizing an svg to its own labels
_AW = {w: dict(zip(map(chr, range(32, 127)), map(int, s.split(",")))) for w, s in (
    ("400", "27,37,50,59,59,75,60,30,39,39,50,59,32,42,31,49,59,59,59,59,59,59,59,59,59,59,31,32,59,59,59,51,83,68,63,66,70,57,56,69,72,48,47,64,53,88,73,71,58,72,64,57,62,70,67,102,65,64,60,39,49,39,42,62,28,56,56,50,58,53,37,55,57,28,29,51,28,82,58,56,57,55,43,47,41,58,52,76,53,52,51,49,34,49,54"),
    ("700", "27,38,53,61,61,76,66,31,42,42,51,59,32,44,35,53,61,61,61,61,61,61,61,61,61,61,35,35,59,59,59,53,85,73,68,68,73,59,59,72,74,51,50,70,55,91,75,73,62,75,67,61,62,73,72,104,67,67,61,42,53,42,43,63,31,61,59,50,62,54,39,58,60,31,33,56,31,86,61,57,60,59,49,51,43,61,54,77,58,54,52,51,34,51,54"))}
_AW_X = {"−": 59, "×": 59, "÷": 59, "□": 60, "○": 60, "·": 37, "–": 54, "—": 87, "½": 84, "¼": 84, "¾": 84, "°": 35}


def text_w(t, fs=24, weight="700"):
    """width in px of text t (plain or with &lt; &gt; &amp; &nbsp; entities, tags ignored) at font size fs in Andika."""
    import re, html
    t = html.unescape(re.sub(r"<[^>]*>", "", str(t))).replace("\xa0", " ")
    tb = _AW["700" if str(weight) in ("700", "bold", "800", "900") else "400"]
    return sum(tb.get(c, _AW_X.get(c, 62)) for c in t) * fs / 100


def ring_rect(x, y, w, h, pad=6, r=10):
    """the blue 'one whole' ring: a rounded outline pad px outside the box (x, y, w, h)."""
    return (f'<rect x="{x - pad:.1f}" y="{y - pad:.1f}" width="{w + 2 * pad:.1f}" height="{h + 2 * pad:.1f}" rx="{r}" '
            f'fill="none" stroke="{RING}" stroke-width="4" data-whole="1"/>')


def ring_circle(cx, cy, r, pad=6):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r + pad:.1f}" fill="none" stroke="{RING}" stroke-width="4" data-whole="1"/>'


def whole_ring(svg_str, x, y, w, h, pad=6, shape="rect"):
    """Add the blue whole ring around the parts at (x, y, w, h) (shape "circle": the circle inside that box) of a
    finished <svg>, growing its viewBox so the ring is never cut off."""
    import re as _re
    m = _re.search(r'viewBox="([-0-9.]+) ([-0-9.]+) ([0-9.]+) ([0-9.]+)"', svg_str)
    if not m: return svg_str
    vx, vy, vw, vh = map(float, m.groups())
    e = pad + 3
    nx, ny = min(vx, x - e), min(vy, y - e)
    nx2, ny2 = max(vx + vw, x + w + e), max(vy + vh, y + h + e)
    nw, nh = nx2 - nx, ny2 - ny
    out = svg_str.replace(m.group(0), f'viewBox="{nx:g} {ny:g} {nw:g} {nh:g}"', 1)
    out = _re.sub(r'(<svg\b[^>]*?)\bwidth="[0-9.]+"', lambda k: k.group(1) + f'width="{nw * (float(_re.search(r"width=.([0-9.]+)", svg_str).group(1)) / vw):g}"', out, count=1)
    out = _re.sub(r'(<svg\b[^>]*?)\bheight="[0-9.]+"', lambda k: k.group(1) + f'height="{nh * (float(_re.search(r"height=.([0-9.]+)", svg_str).group(1)) / vh):g}"', out, count=1)
    ring = ring_circle(x + w / 2, y + h / 2, min(w, h) / 2, pad) if shape == "circle" else ring_rect(x, y, w, h, pad)
    i = out.rindex('</svg>')
    return out[:i] + ring + out[i:]


def dots(n, per_row=5, r=11, gap=30):
    rows = (n + per_row - 1) // per_row
    body = ""
    for i in range(n):
        x = 16 + (i % per_row) * gap
        y = 16 + (i // per_row) * gap
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e63946" stroke="#222" stroke-width="1.3"/>'  # red counters, as the player\'s
    return _svg(16 + per_row * gap - 8, 16 + rows * gap - 8, body)

def ten_frame(filled=10, cell=30):
    body = ""
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
        if i < filled:
            body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.36}" fill="#d62828" stroke="#222"/>'
    return _svg(8 + 5 * cell, 8 + 2 * cell, body)

def rod(units=10, s=14, color="#f2c300"):
    body = ""
    for i in range(units):
        body += f'<rect x="4" y="{4+i*s}" width="{s}" height="{s}" fill="{color}" stroke="#222" stroke-width="1.5"/>'
    return _svg(s + 8, units * s + 8, body)

def cube(s=22, color="#d62828"):
    return _svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" fill="{color}" stroke="#222" stroke-width="1.5"/>')

def base10(tens, ones, s=13):
    body, x = "", 4
    for t in range(tens):
        for i in range(10):
            body += f'<rect x="{x}" y="{4+i*s}" width="{s}" height="{s}" fill="#f2c300" stroke="#222" stroke-width="1.3"/>'
        x += s + 7
    x += 10
    nc = max(2, -(-ones // ((10 * s + 6) // (s + 6))))   # cubes in pairs; more columns once two would pass the top
    for o in range(ones):
        cx, cy = x + (o % nc) * (s + 6), 4 + 10 * s - (o // nc + 1) * (s + 6) + 6
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
    w = x + nc * (s + 6) + 4
    return _svg(w, 10 * s + 8, body)

def two_lines(long_first=True):
    a, b = (200, 120) if long_first else (120, 200)
    body = (f'<line x1="10" y1="20" x2="{10+a}" y2="20" stroke="#222" stroke-width="7" stroke-linecap="round"/>'
            f'<line x1="10" y1="60" x2="{10+b}" y2="60" stroke="#222" stroke-width="7" stroke-linecap="round"/>')
    return _svg(230, 80, body)

def pencil_cubes(n=4, s=30):
    body = ""
    for i in range(n):
        body += f'<rect x="{6+i*s}" y="40" width="{s}" height="{s}" fill="#9ecbe8" stroke="#222" stroke-width="1.5"/>'
    L = n * s
    body += (f'<rect x="6" y="12" width="{L-18}" height="16" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
             f'<polygon points="{6+L-18},12 {6+L},20 {6+L-18},28" fill="#f4d9a6" stroke="#222" stroke-width="1.5"/>')
    return _svg(L + 14, 76, body)

def shapes_row():
    body = ('<circle cx="40" cy="40" r="28" fill="none" stroke="#222" stroke-width="4"/>'
            '<rect x="95" y="12" width="56" height="56" fill="none" stroke="#222" stroke-width="4"/>'
            '<polygon points="210,12 242,68 178,68" fill="none" stroke="#222" stroke-width="4"/>')
    return _svg(256, 80, body)

def triangle():
    return _svg(90, 80, '<polygon points="45,8 84,72 6,72" fill="none" stroke="#222" stroke-width="4"/>')

def halves_rect():
    return _svg(170, 80, '<rect x="5" y="5" width="160" height="70" fill="none" stroke="#222" stroke-width="3"/>'
                          '<line x1="85" y1="5" x2="85" y2="75" stroke="#222" stroke-width="3"/>')

def track(cells, w=38, h=34):
    """cells: list of str ('' = blank)."""
    body = ""
    for i, c in enumerate(cells):
        x = 2 + i * w
        body += f'<rect x="{x}" y="2" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>'
        if c:
            body += f'<text x="{x+w/2}" y="{2+h/2+6}" font-family="Andika, sans-serif" font-size="17" text-anchor="middle">{c}</text>'
    return _svg(4 + len(cells) * w, h + 4, body)

def number_line(start, end, step=1, label_every=1, unit=22, h=46):
    n = (end - start) // step
    W = n * unit + 30
    body = f'<line x1="12" y1="18" x2="{12+n*unit}" y2="18" stroke="#222" stroke-width="2"/>'
    for i in range(n + 1):
        x = 12 + i * unit
        v = start + i * step
        big = (v - start) % (label_every * step) == 0
        body += f'<line x1="{x}" y1="{10 if big else 13}" x2="{x}" y2="{26 if big else 23}" stroke="#222" stroke-width="{2 if big else 1.2}"/>'
        if big:
            body += f'<text x="{x}" y="42" font-family="Andika, sans-serif" font-size="13" text-anchor="middle">{v}</text>'
    return _svg(W, h, body)

def count_strip(values, w=40, h=30):
    return track([str(v) for v in values], w, h)

def hundred_square(cell=19, upto=100):
    body = ""
    for i in range(upto):
        c, r = i % 10, i // 10
        x, y = 2 + c * cell, 2 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#555" stroke-width="1"/>'
        body += f'<text x="{x+cell/2}" y="{y+cell/2+4}" font-family="Andika, sans-serif" font-size="10" text-anchor="middle">{i+1}</text>'
    rows = (upto + 9) // 10
    return _svg(4 + 10 * cell, 4 + rows * cell, body).replace('<svg ', '<svg data-hs="1" ', 1)

# ---------- fully redrawn replacements for WRM pictures ----------
def frames(full, extra, cell=24):
    """vertical ten frames (2 wide x 5 tall), like WRM: `full` full frames + one frame with `extra`."""
    body, x = "", 4
    total = full + (1 if extra else 0)
    for f in range(total):
        n = 10 if f < full else extra
        for i in range(10):
            c, r = i % 2, i // 2
            cx, cy = x + c * cell, 4 + r * cell
            body += f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="1.8"/>'
            if i < n:
                body += f'<circle cx="{cx+cell/2}" cy="{cy+cell/2}" r="{cell*0.37}" fill="#e63946" stroke="#222" stroke-width="1.3"/>'  # red counters, as the player's
        x += 2 * cell + 14
    return _svg(x, 5 * cell + 8, body)

def packs(tens, ones, loose="stick", per_row=5):
    W, H, g = 40, 46, 10
    body = ""
    rows = (tens + per_row - 1) // per_row if tens else 1
    for t in range(tens):
        x, y = 4 + (t % per_row) * (W + g), 4 + (t // per_row) * (H + g)
        body += (f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="4" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+W/2}" y="{y+H/2+8}" font-family="Andika, sans-serif" font-weight="700" font-size="21" text-anchor="middle">10</text>')
    lx = 4 + min(tens, per_row) * (W + g) + 6 if tens else 4
    ly = 4 + (rows - 1) * (H + g)
    for o in range(ones):
        x = lx + (o % 5) * (19 if loose == 'block' else 16)
        y = ly + (o // 5) * 24
        if loose == "stick":
            body += f'<rect x="{x}" y="{y+4}" width="7" height="38" rx="2" fill="white" stroke="#222" stroke-width="1.8"/>'
        elif loose == "block":
            body += f'<rect x="{x}" y="{y + (8 if ones > 5 else 20)}" width="15" height="15" fill="white" stroke="#222" stroke-width="1.8"/>'
        else:
            body += f'<circle cx="{x+6}" cy="{y + (14 if ones > 5 else 26)}" r="6.5" fill="white" stroke="#222" stroke-width="1.8"/>'  # 2 rows fit the pack's height
    w = max(lx + min(ones, 5) * 16 + 6, 4 + min(tens, per_row) * (W + g))
    return _svg(w, rows * (H + g) + 2, body)

def speech(name, words, w=230):
    lines = words.split("|")
    h = 26 + 20 * len(lines)
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="12" fill="white" stroke="#222" stroke-width="2"/>'
    body += f'<text x="14" y="22" font-family="Andika, sans-serif" font-weight="700" font-size="15">{name}:</text>'
    for i, ln in enumerate(lines):
        body += f'<text x="14" y="{42+i*20}" font-family="Andika, sans-serif" font-size="15">{ln}</text>'
    return _svg(w + 6, h + 6, body)

def side_by_side(*svgs, gap=18):
    import re
    parts, x, H = "", 0, 0
    for s in svgs:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        parts += f'<svg x="{x}" y="0" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        x += w + gap; H = max(H, h)
    return _svg(x - gap, H, parts)

def stack(*svgs, gap=10):
    import re
    parts, y, W = "", 0, 0
    for s in svgs:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        parts += f'<svg x="0" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap; W = max(W, w)
    return _svg(W, y - gap, parts)

def dot_rows(rows_list, per=3, r=10, gap=28):
    """groups of `per` dots: one block per entry (n rows), labeled '= ?' left blank."""
    blocks = []
    for n in rows_list:
        body = ""
        for rr in range(n):
            for c in range(per):
                body += f'<circle cx="{14+c*gap}" cy="{14+rr*gap}" r="{r}" fill="#222"/>'
        blocks.append(_svg(14 + per * gap, 4 + n * gap, body))
    return stack(*blocks, gap=26)

def frames_h(n, cell=22):
    """horizontal 5x2 frames holding n counters (multiples of 5 picture)."""
    body, x = "", 2
    left = n
    while left > 0:
        k = min(10, left)
        for i in range(10):
            c, r = i % 5, i // 5
            cx, cy = x + c * cell, 2 + r * cell
            body += f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="1.6"/>'
            if i < k:
                body += f'<circle cx="{cx+cell/2}" cy="{cy+cell/2}" r="{cell*0.36}" fill="#222"/>'
        left -= k; x += 5 * cell + 6
    return _svg(x, 2 * cell + 4, body)


# ---------- place value (hundreds, tens, ones) ----------
PV_COL = {"h": "#3f9b3a", "t": "#f2b705", "o": "#e04a3a"}       # WRM colours: 100 green, 10 yellow, 1 red
PV_HEAD = {"h": "#d6ecd0", "t": "#fdeebd", "o": "#f8cfca"}
_F = 'font-family="Andika, sans-serif"'

def _flat(x, y, s):
    b = f'<rect x="{x}" y="{y}" width="{10*s}" height="{10*s}" fill="#8cc63f" stroke="#222" stroke-width="1.6"/>'
    for i in range(1, 10):
        b += (f'<line x1="{x+i*s}" y1="{y}" x2="{x+i*s}" y2="{y+10*s}" stroke="#4d7a1c" stroke-width="0.7"/>'
              f'<line x1="{x}" y1="{y+i*s}" x2="{x+10*s}" y2="{y+i*s}" stroke="#4d7a1c" stroke-width="0.7"/>')
    return b

def _rod(x, y, s):
    b = f'<rect x="{x}" y="{y}" width="{s}" height="{10*s}" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
    for i in range(1, 10):
        b += f'<line x1="{x}" y1="{y+i*s}" x2="{x+s}" y2="{y+i*s}" stroke="#8a6d00" stroke-width="0.8"/>'
    return b

def base10_hto(h, t, o, s=7):
    """organized base-10: hundreds (flats), then tens (rods), then ones (cubes in pairs), left to right."""
    body, x = "", 4
    for _ in range(h):
        body += _flat(x, 4, s); x += 10 * s + 8
    if h: x += 8
    for _ in range(t):
        body += _rod(x, 4, s); x += s + 6
    if t: x += 8
    nc = max(2, -(-o // ((10 * s + 5) // (s + 5))))         # pairs; more columns once two would pass the top
    for i in range(o):
        cx, cy = x + (i % nc) * (s + 5), 4 + 10 * s - (i // nc + 1) * (s + 5) + 5
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
    if o: x += nc * (s + 5)
    return _svg(x + 2, 10 * s + 8, body)

def _counter(cx, cy, r, kind, label=True):
    v = {"h": "100", "t": "10", "o": "1"}[kind]
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PV_COL[kind]}" stroke="#222" stroke-width="1.5"/>'
    if label:
        fs = r * (0.78 if kind == "h" else 0.95)
        b += f'<text x="{cx}" y="{cy+fs*0.35}" {_F} font-weight="700" font-size="{fs:.1f}" fill="white" text-anchor="middle">{v}</text>'
    return b

def pv_counters(h, t, o, r=17, per_col=3, jumble=False):
    """place value counters (100, 10, 1). Grouped by value, or jumbled like WRM's 'parts in any order' picture."""
    items = ["h"] * h + ["t"] * t + ["o"] * o
    body = ""
    if jumble:
        import random
        rnd = random.Random(h * 100 + t * 10 + o); rnd.shuffle(items)
        cols = 6; d = 2 * r + 12
        for i, k in enumerate(items):
            cx = 4 + r + (i % cols) * d + (r * 0.6 if (i // cols) % 2 else 0)
            cy = 4 + r + (i // cols) * (2 * r + 6) + (6 if i % 2 else 0)
            body += _counter(cx, cy, r, k)
        rows = (len(items) + cols - 1) // cols
        return _svg(8 + 2 * r + (cols - 1) * d + r * 0.6, 14 + rows * (2 * r + 6), body)
    x = 4
    for k, n in (("h", h), ("t", t), ("o", o)):
        if not n: continue
        ncol = (n + per_col - 1) // per_col
        for i in range(n):
            body += _counter(x + r + (i // per_col) * (2 * r + 6), 4 + r + (i % per_col) * (2 * r + 6), r, k)
        x += ncol * (2 * r + 6) + 16
    return _svg(x - 12, 8 + per_col * (2 * r + 6) - 6, body)

def pv_chart(h, t, o, mode="counters", cw=120, r=11):
    """place value chart Hundreds | Tens | Ones. mode: counters (gray dots), digits, values, blank."""
    hh, rows = 30, 3
    body_h = 96 if mode == "counters" else 58
    body = ""
    for i, (k, name, n) in enumerate((("h", "Hundreds", h), ("t", "Tens", t), ("o", "Ones", o))):
        x = 2 + i * cw
        body += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{PV_HEAD[k]}" stroke="#222" stroke-width="1.5"/>'
                 f'<text x="{x+cw/2}" y="{2+hh/2+6}" {_F} font-size="17" text-anchor="middle">{name}</text>'
                 f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{body_h}" fill="white" stroke="#222" stroke-width="1.5"/>')
        if mode == "counters":
            per = 3 if n <= 9 else 4
            ncol = (n + per - 1) // per
            x0 = x + cw / 2 - (ncol - 1) * (2 * r + 6) / 2
            for j in range(n):
                cx = x0 + (j // per) * (2 * r + 6); cy = 2 + hh + 16 + (j % per) * (2 * r + 6)
                body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#8a8f98" stroke="#222" stroke-width="1.3"/>'
        elif mode in ("digits", "values"):
            txt = str(n) if mode == "digits" else str(n * {"h": 100, "t": 10, "o": 1}[k])
            body += f'<text x="{x+cw/2}" y="{2+hh+body_h/2+13}" {_F} font-weight="700" font-size="36" text-anchor="middle">{txt}</text>'
    return _svg(4 + 3 * cw, 4 + hh + body_h, body)

def part_whole(whole, parts, r=30, gap=18):
    """part-whole model: whole on top, parts below joined by lines. A part or whole of None is left empty to fill in."""
    n = len(parts)
    W = n * 2 * r + (n - 1) * gap + 8
    wx, wy = W / 2, 4 + r
    py = wy + 2.6 * r
    body = ""
    for i, p in enumerate(parts):
        px = 4 + r + i * (2 * r + gap)
        body += f'<line x1="{wx}" y1="{wy}" x2="{px}" y2="{py}" stroke="#222" stroke-width="2"/>'
    def circ(cx, cy, v, fill):
        fs = 22 if len(str(v)) <= 3 else 18
        t = f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#222" stroke-width="2"/>' + t
    body += circ(wx, wy, whole, "#fff8e1")
    for i, p in enumerate(parts):
        body += circ(4 + r + i * (2 * r + gap), py, p, "white")
    return _svg(W, py + r + 4, body).replace('<svg ', '<svg data-write="1" ', 1)

def digit_cards(digits, w=46, h=60):
    body = ""
    for i, d in enumerate(digits):
        x = 3 + i * (w + 12)
        body += (f'<rect x="{x}" y="3" width="{w}" height="{h}" rx="6" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+w/2}" y="{3+h/2+13}" {_F} font-weight="700" font-size="36" text-anchor="middle">{d}</text>')
    return _svg(len(digits) * (w + 12) - 6, h + 6, body)


# ---------------------------------------------------------------- warm-up pictures (spaced 4-box warm-up, 24 Nov)
import math as _m
import re as _re


def clock(h, m, r=62, label=False):
    """A plain analog clock face showing h:m (12 numbers, minute ticks, short hour hand, long minute hand)."""
    c = r + 6
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="#222" stroke-width="3"/>'
    for i in range(60):
        a = _m.radians(i * 6)
        r1 = r - (9 if i % 5 == 0 else 5)
        b += (f'<line x1="{c + r1 * _m.sin(a):.1f}" y1="{c - r1 * _m.cos(a):.1f}" x2="{c + (r - 2) * _m.sin(a):.1f}" '
              f'y2="{c - (r - 2) * _m.cos(a):.1f}" stroke="#222" stroke-width="{2 if i % 5 == 0 else 1}"/>')
    am = _m.radians(m * 6)
    ah = _m.radians((h % 12) * 30 + m * 0.5)
    b += f'<line x1="{c}" y1="{c}" x2="{c + r * .5 * _m.sin(ah):.1f}" y2="{c - r * .5 * _m.cos(ah):.1f}" stroke="#222" stroke-width="6" stroke-linecap="round"/>'
    b += f'<line x1="{c}" y1="{c}" x2="{c + r * .8 * _m.sin(am):.1f}" y2="{c - r * .8 * _m.cos(am):.1f}" stroke="#1f4e8c" stroke-width="4" stroke-linecap="round"/>'
    b += f'<circle cx="{c}" cy="{c}" r="5" fill="#222"/>'
    b += clock_numbers(c, c, r, 9)
    H = 2 * c
    if label:
        b += f'<text x="{c}" y="{H + 24}" {_F} font-size="22" font-weight="700" text-anchor="middle">{h}:{m:02d}</text>'
        H += 32
    return _svg(2 * c, H, b)


_NUM_TEXT = _re.compile(r'<text\b([^>]*)>\s*((?:[1-9]|1[0-2]|[1-5][05]|60|I{1,3}|IV|VI{0,3}|IX|XI{0,2}))\s*</text>')


def lift_numbers(body):
    """move a clock face's numbers (1-12, I-XII, and minute fives) to the end of the drawing, with a white edge, so
    the hands pass under them and never hide one."""
    found = _NUM_TEXT.findall(body)
    if not found:
        return body
    body = _NUM_TEXT.sub('', body)
    for attrs, t in found:
        if 'paint-order' not in attrs:
            fs = _re.search(r'font-size="([\d.]+)', attrs)
            w = float(fs.group(1)) * 0.2 if fs else 4
            attrs += f' stroke="white" stroke-width="{w:.1f}" stroke-linejoin="round" paint-order="stroke"'
        body += f'<text{attrs}>{t}</text>'
    return body


def clock_numbers(cx, cy, r, tick, fs=None):
    """the numbers 1 to 12 just inside the hour ticks, sized to the face so they never crowd, drawn over the hands
    with a white edge so a hand never hides a number (shared by the clock helpers)."""
    fs = fs or r * 0.24
    rn = r - tick - fs * 0.72 - 2
    out = ''
    for n in range(1, 13):
        a = _m.radians(n * 30)
        out += (f'<text x="{cx + rn * _m.sin(a):.1f}" y="{cy - rn * _m.cos(a) + fs * .36:.1f}" {_F} font-size="{fs:.0f}" '
                f'font-weight="700" fill="#222" stroke="white" stroke-width="{fs * .2:.1f}" stroke-linejoin="round" '
                f'paint-order="stroke" text-anchor="middle">{n}</text>')
    return out


def bar_model(parts, whole="?", unit=4.0, h=48, fs=22, fill="#d6ecd0"):
    """A bar model: the whole bar on top (with its label, "?" = unknown) and the parts below, sized by value.
    parts: list of numbers (a part may be given as (value, "?") to show "?" in it)."""
    vals = [p[0] if isinstance(p, tuple) else p for p in parts]
    W = sum(vals) * unit
    x0, y1, y2 = 6, 6, 6 + h + 10
    b = (f'<rect x="{x0}" y="{y1}" width="{W}" height="{h}" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
         f'<text x="{x0 + W / 2}" y="{y1 + h / 2 + fs * .36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{whole}</text>')
    x = x0
    for p, v in zip(parts, vals):
        t = p[1] if isinstance(p, tuple) else p
        b += (f'<rect x="{x}" y="{y2}" width="{v * unit}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>'
              f'<text x="{x + v * unit / 2}" y="{y2 + h / 2 + fs * .36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')
        x += v * unit
    return _svg(W + 12, y2 + h + 6, b)


def round_line(lo, hi, val, w=420, fs=22, fmt="{:,}"):
    """A number line from lo to hi (10 equal steps) with an arrow to val: for rounding to the nearer end."""
    x0 = 30
    X = lambda v: x0 + w * (v - lo) / (hi - lo)
    y = fs * 2.4 + 16
    b = f'<line x1="{x0 - 10}" y1="{y}" x2="{x0 + w + 10}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(11):
        x = x0 + w * i / 10
        big = i in (0, 5, 10)
        b += f'<line x1="{x:.1f}" y1="{y - (14 if big else 8)}" x2="{x:.1f}" y2="{y + (14 if big else 8)}" stroke="#222" stroke-width="{3 if i in (0, 10) else 1.6}"/>'
    for v in (lo, hi):
        b += f'<text x="{X(v):.1f}" y="{y + 22 + fs}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{fmt.format(v)}</text>'
    xv = X(val)
    b += (f'<text x="{xv:.1f}" y="{fs + 4}" {_F} font-size="{fs}" font-weight="700" fill="#c4560c" text-anchor="middle">{fmt.format(val)}</text>'
          f'<line x1="{xv:.1f}" y1="{fs + 12}" x2="{xv:.1f}" y2="{y - 14}" stroke="#c4560c" stroke-width="3"/>'
          f'<polygon points="{xv - 7:.1f},{y - 22} {xv + 7:.1f},{y - 22} {xv:.1f},{y - 8}" fill="#c4560c"/>')
    return _svg(w + 2 * x0, y + 30 + fs, b)


def right_angle_split(a, r=150, fs=22, show_b=False):
    """A right angle split into two angles by a ray: a° (labeled) and the other part "?" (90 − a)."""
    ox, oy = 20, r + 16
    rad = _m.radians(a)
    b = (f'<line x1="{ox}" y1="{oy}" x2="{ox + r}" y2="{oy}" stroke="#222" stroke-width="3"/>'
         f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - r}" stroke="#222" stroke-width="3"/>'
         f'<line x1="{ox}" y1="{oy}" x2="{ox + r * _m.cos(rad):.1f}" y2="{oy - r * _m.sin(rad):.1f}" stroke="#1f4e8c" stroke-width="3"/>'
         f'<rect x="{ox}" y="{oy - 16}" width="16" height="16" fill="none" stroke="#222" stroke-width="2"/>')
    m1, m2 = _m.radians(a / 2), _m.radians(a + (90 - a) / 2)
    rr = r * 0.62
    b += f'<text x="{ox + rr * _m.cos(m1):.1f}" y="{oy - rr * _m.sin(m1) + fs * .36:.1f}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{a}°</text>'
    b += f'<text x="{ox + rr * _m.cos(m2):.1f}" y="{oy - rr * _m.sin(m2) + fs * .36:.1f}" {_F} font-size="{fs}" font-weight="700" fill="#c4560c" text-anchor="middle">{90 - a if show_b else "?"}{"°" if show_b else ""}</text>'
    return _svg(ox + r + 10, oy + 8, b)


def dot_array(rows, cols, r=11, gap=30, color="#2f6fd1"):
    """An array of dots: rows by cols, in neat rows and columns."""
    b = "".join(f'<circle cx="{8 + r + c * gap}" cy="{8 + r + rr * gap}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.5"/>'
                for rr in range(rows) for c in range(cols))
    return _svg(16 + 2 * r + (cols - 1) * gap, 16 + 2 * r + (rows - 1) * gap, b)


def arc_head(cx, cy, x2, y2, col, L=13, W=7):
    """Arrowhead for a quadratic jump arc 'M x1 y1 Q cx cy x2 y2': the tip sits exactly on the end point (x2, y2) and
    the head points along the curve's own direction there (from the control point to the end), so it lines up with
    the arc and lands on the tick. Returns an SVG polygon."""
    import math
    dx, dy = x2 - cx, y2 - cy
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    bx, by = x2 - ux * L, y2 - uy * L
    px, py = -uy * W, ux * W
    return (f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'fill="{col}" stroke="{col}" stroke-width="1" stroke-linejoin="round"/>')
