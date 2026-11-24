"""Small SVG drawings for problems WRM has no picture for."""

def _svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'

def dots(n, per_row=5, r=11, gap=30):
    rows = (n + per_row - 1) // per_row
    body = ""
    for i in range(n):
        x = 16 + (i % per_row) * gap
        y = 16 + (i // per_row) * gap
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#222"/>'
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
    for o in range(ones):
        cx, cy = x + (o % 2) * (s + 6), 4 + 10 * s - (o // 2 + 1) * (s + 6) + 6
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
    w = x + 2 * (s + 6) + 4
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
                body += f'<circle cx="{cx+cell/2}" cy="{cy+cell/2}" r="{cell*0.37}" fill="#222"/>'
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
            body += f'<rect x="{x}" y="{y+20}" width="15" height="15" fill="white" stroke="#222" stroke-width="1.8"/>'
        else:
            body += f'<circle cx="{x+6}" cy="{y+26}" r="6.5" fill="white" stroke="#222" stroke-width="1.8"/>'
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
    """groups of `per` dots: one block per entry (n rows), labelled '= ?' left blank."""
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
    """organised base-10: hundreds (flats), then tens (rods), then ones (cubes in pairs), left to right."""
    body, x = "", 4
    for _ in range(h):
        body += _flat(x, 4, s); x += 10 * s + 8
    if h: x += 8
    for _ in range(t):
        body += _rod(x, 4, s); x += s + 6
    if t: x += 8
    for i in range(o):
        cx, cy = x + (i % 2) * (s + 5), 4 + 10 * s - (i // 2 + 1) * (s + 5) + 5
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
    if o: x += 2 * (s + 5)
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
    """place value chart Hundreds | Tens | Ones. mode: counters (grey dots), digits, values, blank."""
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
