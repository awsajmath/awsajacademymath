"""Answer normalizers for lesson tests and strand tests (handoff section 5.5). The same rules run in Apps Script
(Normalize.gs) so the Google Form, the paper key and the scorer accept the same answers.

Every item carries
    kind       number | text | choice | money | time | fraction | measure
    accept     every correct written form (the first is the printed answer)
    normalize  the rule names applied, in order, to the response and to every accept form before comparing

    matches(response, item) -> True when the response equals one accept form after normalizing
    derive(keys, circle, a)  -> (kind, accept, normalize) for an item from its answer boxes / circled choices

Rules
    strip            trim; drop a trailing full stop
    lowercase        a-z only
    collapse_spaces  runs of spaces to one space
    remove_commas    thousands commas inside numbers (4,240 -> 4240)
    number           spaces inside a number (4 240), leading zeros, 0.50 = 0.5, "+" spacing (300+40 = 300 + 40)
    fraction         ½ ¾ ⅓ ... and the fraction slash to a/b, spaces around /, 1½ -> 1 1/2
    money            QR 5, 5 QR, 5QR, 5 riyals -> 5 qr; 50 dh, 50dh, 50 dirhams -> 50 dh
    time             3:05, 3:05 pm -> 3:05 (o'clock -> :00); 3.05 only with time_dot
    time_dot         also read 3.05 as 3:05 (only where the item says so)
    units            cm, centimeters, centimetres -> cm (and m, km, mm, g, kg, l, ml, min, h, s, sq, cubic)
"""
import re
from decimal import Decimal, InvalidOperation

KINDS = ('number', 'text', 'choice', 'money', 'time', 'fraction', 'measure')
DEFAULT_RULES = {
    'number': ['strip', 'lowercase', 'remove_commas', 'number', 'collapse_spaces'],
    'text': ['strip', 'lowercase', 'collapse_spaces'],
    'choice': ['strip', 'lowercase', 'remove_commas', 'collapse_spaces'],
    'money': ['strip', 'lowercase', 'remove_commas', 'money', 'collapse_spaces'],
    'time': ['strip', 'lowercase', 'time', 'collapse_spaces'],
    'fraction': ['strip', 'lowercase', 'fraction', 'collapse_spaces'],
    'measure': ['strip', 'lowercase', 'remove_commas', 'units', 'collapse_spaces'],
}
VULGAR = {'½': '1/2', '⅓': '1/3', '⅔': '2/3', '¼': '1/4', '¾': '3/4', '⅕': '1/5', '⅖': '2/5', '⅗': '3/5', '⅘': '4/5',
          '⅙': '1/6', '⅚': '5/6', '⅛': '1/8', '⅜': '3/8', '⅝': '5/8', '⅞': '7/8', '⅐': '1/7', '⅑': '1/9', '⅒': '1/10'}
UNITS = [  # (pattern, canonical); longer words first
    (r'square\s+centimet(?:er|re)s?|sq\.?\s*cm|cm\s*(?:²|\^2|2\b)', 'sq cm'),
    (r'square\s+met(?:er|re)s?|sq\.?\s*m\b|m\s*(?:²|\^2|2\b)', 'sq m'),
    (r'cubic\s+centimet(?:er|re)s?|cu\.?\s*cm|cm\s*(?:³|\^3|3\b)', 'cubic cm'),
    (r'cubic\s+met(?:er|re)s?|m\s*(?:³|\^3)', 'cubic m'),
    (r'square\s+units?|sq\.?\s*units?', 'square units'), (r'cubic\s+units?', 'cubic units'),
    (r'kilomet(?:er|re)s?|km', 'km'), (r'centimet(?:er|re)s?|cm', 'cm'), (r'millimet(?:er|re)s?|mm', 'mm'),
    (r'millilit(?:er|re)s?|ml', 'ml'), (r'lit(?:er|re)s?|l', 'l'), (r'met(?:er|re)s?|m', 'm'),
    (r'kilograms?|kg', 'kg'), (r'grams?|g', 'g'),
    (r'minutes?|mins?', 'min'), (r'hours?|hrs?|h', 'h'), (r'seconds?|secs?|s', 's'), (r'days?', 'days'), (r'weeks?', 'weeks'),
]


def _strip(s): return s.strip().rstrip('.').strip()
def _lower(s): return s.lower()
def _collapse(s): return re.sub(r'\s+', ' ', s).strip()
def _commas(s): return re.sub(r'(?<=\d),(?=\d{3}\b)', '', s)


def _number(s):
    s = re.sub(r'(?<=\d) (?=\d{3}\b)', '', s)                      # 4 240 -> 4240
    s = re.sub(r'\s*([+=×x÷−-])\s*', r' \1 ', s).replace('−', '-')  # 300+40 -> 300 + 40
    def tidy(m):
        try:
            d = Decimal(m.group(0)).normalize()
            return format(d, 'f')
        except InvalidOperation:
            return m.group(0)
    return re.sub(r'(?<![\d.])\d+(?:\.\d+)?(?![\d.])', tidy, s)


def _fraction(s):
    s = s.replace('⁄', '/').replace('∕', '/')
    for k, v in VULGAR.items():
        s = re.sub(r'(\d)\s*' + k, r'\1 ' + v, s).replace(k, v)
    s = re.sub(r'\s*/\s*', '/', s)
    s = re.sub(r'(\d+)\s+and\s+(\d+/\d+)', r'\1 \2', s)            # 1 and 1/2 -> 1 1/2
    return s


def _money(s):
    s = re.sub(r'\briyals?\b|\bqar\b|\bq\.r\.?', 'qr', s)
    s = re.sub(r'\bdirhams?\b', 'dh', s)
    s = re.sub(r'\band\b|,', ' ', s)
    out = []
    for m in re.finditer(r'(qr|dh)\s*(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?)\s*(qr|dh)', s):
        unit, num = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
        out.append(f'{_number(num)} {unit}')
    return ' '.join(out) if out else s


def _time(s, dot=False):
    s = re.sub(r"\s*o['’]?\s*clock", ':00', s)
    if dot: s = re.sub(r'\b(\d{1,2})\.(\d{2})\b', r'\1:\2', s)
    s = re.sub(r'\b0(\d):', r'\1:', s)
    s = re.sub(r'\s*(a\.?m\.?|p\.?m\.?)$', lambda m: ' ' + m.group(1).replace('.', ''), s)
    return s


def _units(s):
    s = _number(s)
    for pat, canon in UNITS:
        s = re.sub(r'(?<=\d)\s*(?:' + pat + r')\b|(?<=\s)(?:' + pat + r')\b|(?<=\d)\s*(?:' + pat + r')(?=\s|$)',
                   ' ' + canon, s)
    return s


RULES = {'strip': _strip, 'lowercase': _lower, 'collapse_spaces': _collapse, 'remove_commas': _commas,
         'number': _number, 'fraction': _fraction, 'money': _money, 'time': _time,
         'time_dot': lambda s: _time(s, dot=True), 'units': _units}


def normalize(s, rules):
    s = str(s if s is not None else '')
    for r in rules:
        s = RULES[r](s)
    return s


def matches(response, item):
    rules = item.get('normalize') or DEFAULT_RULES[item.get('kind', 'text')]
    r = normalize(response, rules)
    return any(r == normalize(a, rules) for a in item.get('accept') or [])


# ------------------------------------------------------------------ derive kind / accept / normalize for an item
FRAC_HTML = re.compile(r'<span class="s?frac[^"]*"[^>]*>\s*<span[^>]*>([^<]*)</span>\s*<span[^>]*>([^<]*)</span>\s*</span>')


def plain(h):
    """an answer as typed text: stacked fraction markup to a/b, tags removed, entities decoded."""
    import html as H
    h = FRAC_HTML.sub(lambda m: f'{m.group(1).strip()}/{m.group(2).strip()}', str(h))
    h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', H.unescape(h)).strip()


def kind_of(a):
    a = a.lower()
    if re.search(r'\b(qr|dh)\b', a): return 'money'
    if re.fullmatch(r'\d{1,2}:\d{2}( ?[ap]m)?', a): return 'time'
    if re.search(r'\d\s*/\s*\d', a) and re.fullmatch(r'[\d\s/+=,]+', a): return 'fraction'
    if re.fullmatch(r'[\d,.\s]+(' + '|'.join(c for _p, c in UNITS) + r'|cm|square units|cubic units)', a): return 'measure'
    if re.fullmatch(r'[-−]?[\d,]+(\.\d+)?', a): return 'number'
    return 'text'


def _variants(a, kind):
    v = [a]
    if kind == 'number' and ',' in a: v.append(a.replace(',', ''))
    if kind == 'number' and a.startswith('0.'): v.append(a[1:])                  # .5 for 0.5
    if kind == 'money':
        m = re.fullmatch(r'(?:qr\s*)?([\d,.]+)\s*(qr|dh)?', a, re.I)
        if m:
            n, u = m.group(1), (m.group(2) or 'QR').upper().replace('DH', 'dh')
            v += [f'{n} {u}', f'{u} {n}', f'{n}{u}'] + ([f'{n} riyals'] if u == 'QR' else [f'{n} dirhams'])
    if kind == 'measure':
        m = re.fullmatch(r'([\d,.]+)\s*(.+)', a)
        if m:
            n, u = m.groups()
            full = {'cm': 'centimeters', 'm': 'meters', 'km': 'kilometers', 'mm': 'millimeters', 'g': 'grams',
                    'kg': 'kilograms', 'ml': 'milliliters', 'l': 'liters', 'min': 'minutes', 'h': 'hours',
                    'sq cm': 'square centimeters', 'sq m': 'square meters', 'cubic cm': 'cubic centimeters'}.get(u)
            v += [f'{n}{u}'] + ([f'{n} {full}'] if full else []) + [n]
    if kind == 'fraction' and '/' in a:
        v.append(a.replace('/', ' / '))
    out = []
    for x in v:
        if x not in out: out.append(x)
    return out


def derive(keys, circle, a=''):
    """kind, accept, normalize from an item's answer boxes (keys) and circled choices.
    One box: its forms. Several boxes: the answers in order, joined by ", " and by " " (a Form with one text box), and
    each box's forms are kept per part in items.json. Circled choices: kind choice."""
    keys = [plain(k) for k in keys or []]
    circle = [plain(c) for c in circle or []]
    if circle and not keys:
        return 'choice', [', '.join(circle)] + ([' '.join(circle)] if len(circle) > 1 else []), DEFAULT_RULES['choice']
    if not keys:
        k = kind_of(plain(a)); return k, _variants(plain(a), k), DEFAULT_RULES[k]
    kinds = {kind_of(k) for k in keys}
    kind = kinds.pop() if len(kinds) == 1 else 'text'
    if len(keys) == 1 and not circle:
        return kind, _variants(keys[0], kind), DEFAULT_RULES[kind]
    parts = keys + circle
    acc = [', '.join(parts), ' '.join(parts)]
    if kind == 'number' and any(',' in k for k in keys): acc.append(', '.join(k.replace(',', '') for k in parts))
    rules = DEFAULT_RULES[kind if kind != 'number' else 'text'] + (['remove_commas'] if kind == 'number' else [])
    return kind, list(dict.fromkeys(acc)), rules


def part_specs(keys):
    """per box: answer, kind, accept (for a Form with one question per box)."""
    out = []
    for k in keys or []:
        k = plain(k); kd = kind_of(k)
        out.append(dict(answer=k, kind=kd, accept=_variants(k, kd), normalize=DEFAULT_RULES[kd]))
    return out
