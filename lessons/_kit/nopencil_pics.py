"""Small pictures for No-pencil word cards (handoff/team/NOPENCIL.md, Tim: "word cards get a small picture beside the
word"): a clock face for a time ("half past 3", "4:15"), a bar in equal parts with the fraction stacked under it
("3 quarters", never a slash), a note or coin for money ("QR 4 and 35 dh", "60 dh"), a check mark / cross for true / false.
lessons._np_pics calls pic(word); the board's tiles and cards.pdf draw what it returns (None = word only)."""
import math, re

DEN = {'half': 2, 'halves': 2, 'third': 3, 'thirds': 3, 'quarter': 4, 'quarters': 4, 'fourth': 4, 'fourths': 4,
       'fifth': 5, 'fifths': 5, 'sixth': 6, 'sixths': 6, 'seventh': 7, 'sevenths': 7, 'eighth': 8, 'eighths': 8,
       'ninth': 9, 'ninths': 9, 'tenth': 10, 'tenths': 10, 'twelfth': 12, 'twelfths': 12}
TIME = re.compile(r"(?:(half|quarter|\d+)(?: minutes)? (past|to) (\d+)|(\d+) o'clock|(\d+):(\d\d)(?:\s*[ap]\.?m\.?)?)", re.I)


def _svg(body): return f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def clock(h, m):
    from clock import clock_svg                         # the one shared clock (Tim, 4 Dec)
    return clock_svg(h, m, size=100).replace('width="100px" height="100px"', '')
    b = '<circle cx="50" cy="50" r="45" fill="white" stroke="#111" stroke-width="4"/>'
    for i in range(12):
        a = math.radians(i * 30); r1 = 38 if i % 3 else 33
        b += (f'<line x1="{50 + r1 * math.sin(a):.1f}" y1="{50 - r1 * math.cos(a):.1f}" x2="{50 + 42 * math.sin(a):.1f}" '
              f'y2="{50 - 42 * math.cos(a):.1f}" stroke="#111" stroke-width="{3 if i % 3 == 0 else 1.6}"/>')
    am = math.radians(m * 6); ah = math.radians((h % 12) * 30 + m * 0.5)
    # hour hand clearly shorter and thicker than the minute hand (audit G2: the two hands read as the same length)
    b += f'<line x1="50" y1="50" x2="{50 + 37 * math.sin(am):.1f}" y2="{50 - 37 * math.cos(am):.1f}" stroke="#111" stroke-width="3.5" stroke-linecap="round"/>'
    b += f'<line x1="50" y1="50" x2="{50 + 19 * math.sin(ah):.1f}" y2="{50 - 19 * math.cos(ah):.1f}" stroke="#111" stroke-width="8" stroke-linecap="round"/>'
    return _svg(b + '<circle cx="50" cy="50" r="4" fill="#111"/>')


def bar(n, d):
    w = 90 / d
    b = ''.join(f'<rect x="{5 + i * w:.2f}" y="8" width="{w:.2f}" height="34" fill="{"#7b4bb7" if i < n else "white"}" stroke="#111" stroke-width="2.5"/>'
                for i in range(d))
    b += (f'<text x="50" y="66" font-size="22" font-weight="700" text-anchor="middle" font-family="sans-serif">{n}</text>'
          f'<line x1="38" y1="73" x2="62" y2="73" stroke="#111" stroke-width="3"/>'
          f'<text x="50" y="95" font-size="22" font-weight="700" text-anchor="middle" font-family="sans-serif">{d}</text>')
    return _svg(b)


def money(qr):
    if qr:
        return _svg('<rect x="6" y="26" width="88" height="48" rx="6" fill="#dff0d8" stroke="#111" stroke-width="3.5"/>'
                    '<circle cx="50" cy="50" r="14" fill="none" stroke="#111" stroke-width="2.5"/>'
                    '<text x="50" y="57" font-size="18" font-weight="700" text-anchor="middle" font-family="sans-serif">QR</text>')
    return _svg('<circle cx="50" cy="50" r="40" fill="#f3e2a9" stroke="#111" stroke-width="4"/>'
                '<circle cx="50" cy="50" r="31" fill="none" stroke="#111" stroke-width="2"/>'
                '<text x="50" y="59" font-size="26" font-weight="700" text-anchor="middle" font-family="sans-serif">dh</text>')


def circles(n, half=False):
    """n picture graph circles in rows (up to 5 a row when small, 8 a row when many), then a half circle when half."""
    k = n + (1 if half else 0)
    per = 5 if k <= 10 else 8
    rows = -(-k // per); r = min(8.0, 40 / per, 40 / max(rows, 1))
    gap = 2 * r + 2; x0 = 50 - (min(k, per) - 1) * gap / 2; y0 = 50 - (rows - 1) * gap / 2
    b = ''
    for i in range(k):
        cx, cy = x0 + (i % per) * gap, y0 + (i // per) * gap
        if half and i == k - 1:
            b += f'<path d="M{cx:.1f} {cy - r:.1f} A{r:.1f} {r:.1f} 0 0 0 {cx:.1f} {cy + r:.1f} Z" fill="#2f6fd1" stroke="#111" stroke-width="1.5"/>'
        else:
            b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#2f6fd1" stroke="#111" stroke-width="1.5"/>'
    return _svg(b)


def tick(ok):
    if ok: return _svg('<path d="M18 52 L42 76 L84 26" fill="none" stroke="#111" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    return _svg('<path d="M24 24 L76 76 M76 24 L24 76" fill="none" stroke="#111" stroke-width="12" stroke-linecap="round"/>')


def pic(word):
    w = str(word).strip()
    lw = w.lower()
    if lw in ('true', 'false'): return tick(lw == 'true')
    m = TIME.fullmatch(lw)
    if m:
        if m.group(4): return clock(int(m.group(4)), 0)
        if m.group(5): return clock(int(m.group(5)), int(m.group(6)))
        q, pt, h = m.group(1), m.group(2), int(m.group(3))
        mm = 30 if q == 'half' else 15 if q == 'quarter' else int(q)
        return clock(h - 1, 60 - mm) if pt == 'to' else clock(h, mm)
    m = re.fullmatch(r'(\d+|a|an|one) (\w+)', lw)
    if m and m.group(2) in DEN:
        n = 1 if m.group(1) in ('a', 'an', 'one') else int(m.group(1)); d = DEN[m.group(2)]
        if 0 <= n <= d: return bar(n, d)
    if lw in ('cube', 'cubes'):                                              # a 3D cube, not a flat square (picture audit G1)
        return _svg('<path d="M22 36 L50 22 L78 36 L50 50 Z" fill="#f28c8c" stroke="#111" stroke-width="3.5" stroke-linejoin="round"/>'
                    '<path d="M22 36 L50 50 L50 84 L22 70 Z" fill="#d62828" stroke="#111" stroke-width="3.5" stroke-linejoin="round"/>'
                    '<path d="M50 50 L78 36 L78 70 L50 84 Z" fill="#a61e1e" stroke="#111" stroke-width="3.5" stroke-linejoin="round"/>')
    if lw in ('half circle', 'half circles', 'semicircle'):                 # not a whole circle (picture audit G1)
        return _svg('<path d="M8 66 A42 42 0 0 1 92 66 Z" fill="#f08a24" stroke="#111" stroke-width="4"/>')
    if lw in ('quarter circle', 'quarter circles'):
        return _svg('<path d="M20 84 L20 20 A64 64 0 0 1 84 84 Z" fill="#7b4bb7" stroke="#111" stroke-width="4"/>')
    m = re.fullmatch(r'(\d+)( and a half)? circles?', lw)        # picture graph symbols: that many circles (a half is a half circle)
    if m and 0 < int(m.group(1)) <= 40: return circles(int(m.group(1)), bool(m.group(2)))
    # a note or coin only when the amount IS one note or coin: one plain coin beside "52 dirhams" or "QR 4 and 35 dh"
    # does not show the amount (audit G2 complements-to-100 cards), so those stay words only
    m = re.fullmatch(r'qr (\d+)', lw)
    if m and int(m.group(1)) in (1, 5, 10, 50, 100, 200, 500): return money(True)
    m = re.fullmatch(r'(\d+) (dh|dirhams?)', lw)
    if m and int(m.group(1)) in (1, 5, 10, 25, 50): return money(False)
    return None
