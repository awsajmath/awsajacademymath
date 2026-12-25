"""Small black-and-white pictures for No-pencil word cards (handoff/team/NOPENCIL.md, Tim for K-G2: "word cards get a
small picture beside the word", because children who cannot read yet need to see what the word means).
wordpic(word) -> the inner SVG for a 0 0 100 100 viewBox, or '' when there is no picture for that word.
lessons._np_pics puts them in e["pics"]: the board's tiles and cards.pdf draw them."""
import math

S = 'stroke="#111" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'


def _glass(level):
    """a glass with water up to level (0 to 1)."""
    h = 70 * level
    w = f'<rect x="30" y="{85 - h:.0f}" width="40" height="{h:.0f}" fill="#9cc9f0"/>' if level else ''
    return w + f'<path d="M28 15 L28 85 L72 85 L72 15" fill="none" {S}/>'


def _arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - 14 * math.cos(a - 0.5), y2 - 14 * math.sin(a - 0.5)), (x2 - 14 * math.cos(a + 0.5), y2 - 14 * math.sin(a + 0.5))]
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {S}/>'
            f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="#111"/>')


def _turn(frac):
    """a turn: a pie piece of frac of a circle, with an arrow round it."""
    if frac >= 1:
        return f'<circle cx="50" cy="50" r="32" fill="#ddd" {S}/>' + _arrow(50, 50, 50, 22)
    a = 2 * math.pi * frac
    x, y = 50 + 32 * math.sin(a), 50 - 32 * math.cos(a)
    big = 1 if frac > 0.5 else 0
    return (f'<path d="M50 50 L50 18 A32 32 0 {big} 1 {x:.1f} {y:.1f} Z" fill="#ddd" {S}/>'
            f'<circle cx="50" cy="50" r="32" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="4 4"/>')


def _dots(n):
    return ''.join(f'<circle cx="{20 + (i % 5) * 15}" cy="{38 + (i // 5) * 22}" r="6" fill="#111"/>' for i in range(n))


def _bars(a, b, vertical=False):
    """two bars: a and b long (out of 80); the first one is the one the word is about."""
    if vertical:
        return (f'<rect x="22" y="{90 - a}" width="22" height="{a}" fill="#111"/>'
                f'<rect x="56" y="{90 - b}" width="22" height="{b}" fill="none" {S}/>')
    return (f'<rect x="10" y="26" width="{a}" height="16" fill="#111"/>'
            f'<rect x="10" y="60" width="{b}" height="16" fill="none" {S}/>')


def _scale(tip):
    """a balance: tip = 1 the left pan (dark) is down, -1 up, 0 level."""
    d = 14 * tip
    return (f'<line x1="50" y1="30" x2="50" y2="88" {S}/><line x1="34" y1="88" x2="66" y2="88" {S}/>'
            f'<line x1="14" y1="{30 + d}" x2="86" y2="{30 - d}" {S}/>'
            f'<rect x="8" y="{14 + d}" width="20" height="16" fill="#111"/>'
            f'<rect x="72" y="{14 - d}" width="20" height="16" fill="none" {S}/>')


def _sun(up):
    y = 46 if up else 70
    rays = ''.join(f'<line x1="{50 + 22 * math.cos(t):.0f}" y1="{y + 22 * math.sin(t):.0f}" x2="{50 + 30 * math.cos(t):.0f}" '
                   f'y2="{y + 30 * math.sin(t):.0f}" {S}/>' for t in [i * math.pi / 4 for i in range(8)] if up or math.sin(t) < 0.1)
    return f'<circle cx="50" cy="{y}" r="15" fill="{"#fff" if up else "#888"}" {S}/>{rays}<line x1="8" y1="78" x2="92" y2="78" {S}/>'


def _clock(hand_min):
    return (f'<circle cx="50" cy="50" r="36" fill="white" {S}/><line x1="50" y1="50" x2="50" y2="26" {S}/>'
            + (f'<line x1="50" y1="50" x2="{50 + 28 * math.sin(hand_min):.0f}" y2="{50 - 28 * math.cos(hand_min):.0f}" {S}/>'))


BOX = f'<rect x="38" y="56" width="24" height="24" fill="none" {S}/>'
STAR = '<polygon points="50,8 56,24 73,24 59,34 64,50 50,40 36,50 41,34 27,24 44,24" fill="#111"/>'
TABLE = f'<line x1="14" y1="58" x2="86" y2="58" {S}/><line x1="22" y1="58" x2="22" y2="90" {S}/><line x1="78" y1="58" x2="78" y2="90" {S}/>'

PICS = {
    'full': _glass(1), 'empty': _glass(0), 'half full': _glass(0.5), 'nearly full': _glass(0.85), 'nearly empty': _glass(0.12),
    'heavy': _scale(1), 'heavier': _scale(1), 'light': _scale(-1), 'lighter': _scale(-1),
    'long': _bars(80, 40), 'longer': _bars(80, 40), 'short': _bars(30, 70), 'shorter': _bars(30, 70),
    'tall': _bars(80, 40, True), 'taller': _bars(80, 40, True),
    'big': f'<circle cx="50" cy="50" r="36" fill="#111"/>', 'bigger': f'<circle cx="36" cy="50" r="30" fill="#111"/><circle cx="82" cy="62" r="12" fill="none" {S}/>',
    'small': f'<circle cx="50" cy="56" r="12" fill="#111"/>', 'smaller': f'<circle cx="24" cy="62" r="12" fill="#111"/><circle cx="66" cy="50" r="28" fill="none" {S}/>',
    'greater': _dots(8), 'more': _dots(8), 'less': _dots(2), 'fewer': _dots(2),
    'same': f'<circle cx="28" cy="50" r="18" fill="none" {S}/><circle cx="72" cy="50" r="18" fill="none" {S}/>',
    'different': f'<circle cx="28" cy="50" r="18" fill="none" {S}/><polygon points="72,30 92,68 52,68" fill="none" {S}/>',
    'above': STAR + BOX, 'below': BOX.replace('y="56"', 'y="12"') + f'<g transform="translate(0 44)">{STAR}</g>',
    'on': TABLE + '<rect x="40" y="36" width="22" height="22" fill="#111"/>',
    'under': TABLE + '<rect x="40" y="66" width="22" height="22" fill="#111"/>',
    'up': _arrow(50, 88, 50, 14), 'down': _arrow(50, 12, 50, 86), 'left': _arrow(88, 50, 12, 50), 'right': _arrow(12, 50, 88, 50),
    'forward': _arrow(14, 50, 86, 50) + '<rect x="14" y="62" width="30" height="16" rx="5" fill="#111"/>',
    'backward': _arrow(86, 50, 14, 50) + '<rect x="56" y="62" width="30" height="16" rx="5" fill="#111"/>',
    'before': '<circle cx="22" cy="50" r="14" fill="#111"/>' + _arrow(42, 50, 66, 50) + f'<circle cx="82" cy="50" r="12" fill="none" {S}/>',
    'after': f'<circle cx="18" cy="50" r="12" fill="none" {S}/>' + _arrow(34, 50, 58, 50) + '<circle cx="78" cy="50" r="14" fill="#111"/>',
    'first': '<rect x="8" y="40" width="22" height="22" fill="#111"/>' + ''.join(f'<rect x="{38 + i * 20}" y="44" width="14" height="14" fill="none" {S}/>' for i in range(3)),
    'last': ''.join(f'<rect x="{8 + i * 20}" y="44" width="14" height="14" fill="none" {S}/>' for i in range(3)) + '<rect x="70" y="40" width="22" height="22" fill="#111"/>',
    'morning': _sun(True), 'afternoon': _sun(True), 'evening': _sun(False),
    'quarter turn': _turn(0.25), 'half turn': _turn(0.5), 'three-quarter turn': _turn(0.75), 'full turn': _turn(1),
    'seconds': _clock(0.5), 'minutes': _clock(1.6), 'hours': _clock(3.1),
    'yes': '<path d="M18 52 L42 76 L84 26" fill="none" stroke="#111" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
    'no': '<path d="M24 24 L76 76 M76 24 L24 76" fill="none" stroke="#111" stroke-width="12" stroke-linecap="round"/>',
}
# ---- more word-card pictures (Tim, 29 Nov: shapes, signs, odd / even, equal parts, turn directions, units, times of day)
def _poly(n, r=34, cx=50, cy=52, rot=-90):
    pts = ' '.join(f'{cx + r * math.cos(math.radians(rot + i * 360 / n)):.0f},{cy + r * math.sin(math.radians(rot + i * 360 / n)):.0f}' for i in range(n))
    return f'<polygon points="{pts}" fill="none" {S}/>'


def _spin(cw):
    """clockwise / counterclockwise: a clock face (12 at the top, 4 tick marks) with a thick curved arrow round it, its head
    pointing the way the hands go (clockwise) or the other way."""
    import math as _m
    r, cx, cy = 40, 50, 50
    face = (f'<circle cx="{cx}" cy="{cy}" r="27" fill="white" stroke="#111" stroke-width="3"/>'
            + ''.join(f'<line x1="{cx + 21 * _m.sin(t):.1f}" y1="{cy - 21 * _m.cos(t):.1f}" x2="{cx + 27 * _m.sin(t):.1f}" y2="{cy - 27 * _m.cos(t):.1f}" stroke="#111" stroke-width="3"/>'
                      for t in (0, _m.pi / 2, _m.pi, 3 * _m.pi / 2))
            + f'<text x="{cx}" y="{cy - 9}" font-size="11" font-weight="700" text-anchor="middle" font-family="sans-serif">12</text>'
            + f'<circle cx="{cx}" cy="{cy}" r="3" fill="#111"/>')
    # the arrow: from 10 o'clock round to 8 o'clock (clockwise) or the mirror
    a0, a1 = (-60, 200) if cw else (60, -200)            # degrees from 12, clockwise positive
    P = lambda a: (cx + r * _m.sin(_m.radians(a)), cy - r * _m.cos(_m.radians(a)))
    (x0, y0), (x1, y1) = P(a0), P(a1)
    arc = f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 1 {1 if cw else 0} {x1:.1f} {y1:.1f}" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round"/>'
    d = 1 if cw else -1                                   # the way round at the end of the arc
    t = _m.radians(a1)
    tx, ty = d * _m.cos(t), d * _m.sin(t)                 # tangent (screen coordinates)
    nx, ny = _m.sin(t), -_m.cos(t)                        # outward normal
    tip = (x1 + 13 * tx, y1 + 13 * ty)
    b1 = (x1 - 3 * tx + 10 * nx, y1 - 3 * ty + 10 * ny); b2 = (x1 - 3 * tx - 10 * nx, y1 - 3 * ty - 10 * ny)
    head = f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="#111"/>'
    return face + arc + head


def _sign(sym):
    """the sign between a small and a big group of dots (or two equal groups)."""
    a, b = {'<': (2, 5), '>': (5, 2), '=': (3, 3)}[sym]
    d = lambda n, x: ''.join(f'<circle cx="{x + (i % 2) * 14}" cy="{36 + (i // 2) * 14}" r="6" fill="#111"/>' for i in range(n))
    return d(a, 9) + f'<text x="50" y="66" font-size="40" font-weight="700" text-anchor="middle" font-family="sans-serif">{sym}</text>' + d(b, 77)


def _pairs(n):
    """n dots in pairs: odd leaves one on its own."""
    return ''.join(f'<circle cx="{18 + (i // 2) * 22}" cy="{38 + (i % 2) * 22}" r="7" fill="#111"/>' for i in range(n))


def _parts(equal):
    if equal:
        return f'<rect x="14" y="24" width="72" height="52" fill="none" {S}/><line x1="50" y1="24" x2="50" y2="76" {S}/>'
    return f'<rect x="14" y="24" width="72" height="52" fill="none" {S}/><line x1="34" y1="24" x2="34" y2="76" {S}/>'


def _ruler(lab):
    ticks = ''.join(f'<line x1="{12 + i * 19}" y1="40" x2="{12 + i * 19}" y2="{54 if i % 2 == 0 else 48}" {S}/>' for i in range(5))
    return (f'<rect x="8" y="40" width="84" height="26" fill="none" {S}/>{ticks}'
            f'<text x="50" y="88" font-size="18" font-weight="700" text-anchor="middle" font-family="sans-serif">{lab}</text>')


def _ccw(svg):
    """the same turn the other way round (a mirror image)."""
    return f'<g transform="translate(100 0) scale(-1 1)">{svg}</g>'


MOON = '<circle cx="46" cy="50" r="30" fill="#555"/><circle cx="60" cy="42" r="26" fill="white"/>'
PICS.update({
    'triangle': _poly(3), 'square': f'<rect x="20" y="20" width="60" height="60" fill="none" {S}/>',
    'rectangle': f'<rect x="10" y="30" width="80" height="44" fill="none" {S}/>', 'circle': f'<circle cx="50" cy="50" r="34" fill="none" {S}/>',
    'oval': f'<ellipse cx="50" cy="50" rx="40" ry="26" fill="none" {S}/>', 'pentagon': _poly(5), 'hexagon': _poly(6, rot=0), 'octagon': _poly(8, rot=22.5),
    'kite': f'<polygon points="50,10 74,40 50,90 26,40" fill="none" {S}/>', 'trapezoid': f'<polygon points="30,28 70,28 90,76 10,76" fill="none" {S}/>',
    'rhombus': f'<polygon points="50,12 80,50 50,88 20,50" fill="none" {S}/>',
    'cube': f'<rect x="18" y="34" width="46" height="46" fill="none" {S}/><path d="M18 34 L36 18 L82 18 L64 34 M82 18 L82 64 L64 80" fill="none" {S}/>',
    'cuboid': f'<rect x="8" y="40" width="62" height="38" fill="none" {S}/><path d="M8 40 L24 24 L92 24 L70 40 M92 24 L92 62 L70 78" fill="none" {S}/>',
    'sphere': f'<circle cx="50" cy="50" r="34" fill="none" {S}/><ellipse cx="50" cy="50" rx="34" ry="10" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="4 4"/>',
    'cone': f'<path d="M50 12 L22 76 M50 12 L78 76" fill="none" {S}/><ellipse cx="50" cy="76" rx="28" ry="9" fill="none" {S}/>',
    'cylinder': f'<ellipse cx="50" cy="22" rx="26" ry="8" fill="none" {S}/><path d="M24 22 L24 78 M76 22 L76 78" fill="none" {S}/><path d="M24 78 A26 8 0 0 0 76 78" fill="none" {S}/>',
    'pyramid': f'<path d="M50 12 L18 74 L62 86 L50 12 L84 70 L62 86" fill="none" {S}/>',
    '<': _sign('<'), '>': _sign('>'), '=': _sign('='), 'less than': _sign('<'), 'greater than': _sign('>'), 'equal to': _sign('='),
    'odd': _pairs(5), 'even': _pairs(6), 'equal': _parts(True), 'unequal': _parts(False), 'not equal': _parts(False),
    'clockwise': _spin(True), 'counterclockwise': _spin(False), 'anticlockwise': _spin(False),
    'quarter turn clockwise': _turn(0.25), 'half turn clockwise': _turn(0.5), 'quarter turn counterclockwise': _ccw(_turn(0.25)),
    'half turn counterclockwise': _ccw(_turn(0.5)), 'three-quarter turn clockwise': _turn(0.75), 'three-quarter turn counterclockwise': _ccw(_turn(0.75)),
    'whole turn': _turn(1), 'turn left': _arrow(70, 80, 70, 40) + _arrow(70, 40, 20, 40), 'turn right': _arrow(30, 80, 30, 40) + _arrow(30, 40, 80, 40),
    'left of': '<rect x="10" y="40" width="22" height="22" fill="#111"/>' + f'<rect x="64" y="40" width="22" height="22" fill="none" {S}/>',
    'right of': f'<rect x="10" y="40" width="22" height="22" fill="none" {S}/>' + '<rect x="64" y="40" width="22" height="22" fill="#111"/>',
    'behind': f'<rect x="40" y="20" width="40" height="40" fill="#888" {S}/><rect x="20" y="40" width="40" height="40" fill="white" {S}/>',
    'in front of': f'<rect x="40" y="20" width="40" height="40" fill="white" {S}/><rect x="20" y="40" width="40" height="40" fill="#888" {S}/>',
    'add': f'<line x1="50" y1="20" x2="50" y2="80" {S}/><line x1="20" y1="50" x2="80" y2="50" {S}/>',
    'subtract': f'<line x1="20" y1="50" x2="80" y2="50" {S}/>',
    'part': f'<rect x="10" y="36" width="80" height="28" fill="none" {S}/><rect x="10" y="36" width="30" height="28" fill="#111"/>',
    'whole': '<rect x="10" y="36" width="80" height="28" fill="#111"/>',
    'half': _parts(True).replace('fill="none"', 'fill="none"', 1) + '<rect x="14" y="24" width="36" height="52" fill="#111"/>',
    'halves': _parts(True), 'thirds': f'<rect x="10" y="30" width="80" height="40" fill="none" {S}/><line x1="37" y1="30" x2="37" y2="70" {S}/><line x1="63" y1="30" x2="63" y2="70" {S}/>',
    'fourths': f'<rect x="10" y="30" width="80" height="40" fill="none" {S}/>' + ''.join(f'<line x1="{10 + 20 * i}" y1="30" x2="{10 + 20 * i}" y2="70" {S}/>' for i in (1, 2, 3)),
    'quarters': f'<rect x="10" y="30" width="80" height="40" fill="none" {S}/>' + ''.join(f'<line x1="{10 + 20 * i}" y1="30" x2="{10 + 20 * i}" y2="70" {S}/>' for i in (1, 2, 3)),
    'quarter': f'<rect x="10" y="30" width="80" height="40" fill="none" {S}/><rect x="10" y="30" width="20" height="40" fill="#111"/>' + ''.join(f'<line x1="{10 + 20 * i}" y1="30" x2="{10 + 20 * i}" y2="70" {S}/>' for i in (1, 2, 3)),
    'acute': f'<path d="M14 80 L88 80 M14 80 L70 30" fill="none" {S}/>', 'obtuse': f'<path d="M40 80 L90 80 M40 80 L10 30" fill="none" {S}/>',
    'right angle': f'<path d="M20 80 L86 80 M20 80 L20 14" fill="none" {S}/><rect x="20" y="66" width="14" height="14" fill="none" stroke="#111" stroke-width="3"/>',
    'cm': _ruler('cm'), 'm': _ruler('m'), '1 cm': _ruler('1 cm'), '1 m': _ruler('1 m'), 'mm': _ruler('mm'),
    'kg': _scale(1), 'g': _scale(-1), 'ml': _glass(0.2), 'l': _glass(0.9),
    '1 minute': _clock(1.6), '1 hour': _clock(3.1), 'minute': _clock(1.6), 'hour': _clock(3.1), 'second': _clock(0.5),
    'noon': _sun(True), 'midnight': MOON, 'sun up': _sun(True), 'moon up': MOON, 'a.m.': _sun(True), 'p.m.': MOON, 'p.m': MOON, 'night': MOON, 'day': _sun(True),
    '1st': '<rect x="8" y="40" width="22" height="22" fill="#111"/>' + ''.join(f'<rect x="{38 + i * 20}" y="44" width="14" height="14" fill="none" {S}/>' for i in range(3)),
    '2nd': f'<rect x="8" y="44" width="14" height="14" fill="none" {S}/><rect x="28" y="40" width="22" height="22" fill="#111"/>' + ''.join(f'<rect x="{58 + i * 20}" y="44" width="14" height="14" fill="none" {S}/>' for i in range(2)),
    '3rd': ''.join(f'<rect x="{8 + i * 20}" y="44" width="14" height="14" fill="none" {S}/>' for i in range(2)) + '<rect x="48" y="40" width="22" height="22" fill="#111"/>' + f'<rect x="78" y="44" width="14" height="14" fill="none" {S}/>',
    'second place': '', 'heaviest': _scale(1), 'lightest': _scale(-1), 'longest': _bars(80, 40), 'shortest': _bars(30, 70), 'tallest': _bars(80, 40, True),
    'hotter': '<rect x="44" y="14" width="12" height="62" rx="6" fill="none" stroke="#111" stroke-width="4"/><rect x="46" y="22" width="8" height="56" fill="#111"/><circle cx="50" cy="80" r="11" fill="#111"/>',
    'colder': '<rect x="44" y="14" width="12" height="62" rx="6" fill="none" stroke="#111" stroke-width="4"/><rect x="46" y="66" width="8" height="12" fill="#111"/><circle cx="50" cy="80" r="11" fill="#111"/>',
})
PICS['hot'] = PICS['hotter']; PICS['cold'] = PICS['colder']; PICS['warmer'] = PICS['hotter']
PICS['triangles'] = PICS['triangle']; PICS['squares'] = PICS['square']; PICS['circles'] = PICS['circle']


NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']


def wordpic(w):
    w = str(w).strip().lower()
    if w in PICS: return PICS[w]
    if w.rstrip('s') in PICS and len(w) > 3: return PICS[w.rstrip('s')]
    if w in NUMW: return _dots(NUMW.index(w)) or f'<circle cx="50" cy="50" r="20" fill="none" {S}/>'
    return ''
