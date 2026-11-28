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
    'forwards': _arrow(14, 50, 86, 50) + '<rect x="14" y="62" width="30" height="16" rx="5" fill="#111"/>',
    'backwards': _arrow(86, 50, 14, 50) + '<rect x="56" y="62" width="30" height="16" rx="5" fill="#111"/>',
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
NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']


def wordpic(w):
    w = str(w).strip().lower()
    if w in PICS: return PICS[w]
    if w in NUMW: return _dots(NUMW.index(w)) or f'<circle cx="50" cy="50" r="20" fill="none" {S}/>'
    return ''
