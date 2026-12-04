"""Answer normalizers for scoring (HANDOFF_STREAMS 5.5). The same rules are in Apps Script Normalize.gs
(apps-script/Normalize.gs; Node tests in apps-script/test/). Pure functions, no data.

norm(text, kind) turns what a child wrote into a comparable form; correct(text, item) says whether it matches the
item's answer or any of its accept forms.
"""
import re

FRACS = {'½': '1/2', '⅓': '1/3', '⅔': '2/3', '¼': '1/4', '¾': '3/4', '⅕': '1/5', '⅖': '2/5', '⅗': '3/5', '⅘': '4/5',
         '⅙': '1/6', '⅚': '5/6', '⅛': '1/8', '⅜': '3/8', '⅝': '5/8', '⅞': '7/8'}
UNITS = {'centimeters': 'cm', 'centimeter': 'cm', 'meters': 'm', 'meter': 'm', 'kilometers': 'km', 'kilometer': 'km',
         'millimeters': 'mm', 'grams': 'g', 'gram': 'g', 'kilograms': 'kg', 'liters': 'l', 'liter': 'l',
         'milliliters': 'ml', 'milliliter': 'ml', 'riyals': 'qr', 'riyal': 'qr', 'dirhams': 'dh', 'dirham': 'dh',
         'minutes': 'min', 'minute': 'min', 'mins': 'min', 'hours': 'h', 'hour': 'h', 'hr': 'h', 'degrees': '°'}


def norm(s, kind='text'):
    s = str(s or '')
    for k, v in FRACS.items(): s = s.replace(k, ' ' + v)
    s = s.strip().lower().replace('×', 'x').replace('−', '-').replace('–', '-')
    s = re.sub(r'(?<=\d),(?=\d{3}\b)', '', s)              # thousands commas
    s = re.sub(r'(?<=\d) (?=\d{3}\b)', '', s)               # thousands spaces ("6 948")
    s = re.sub(r'\s*/\s*', '/', s)                          # "3 / 4" -> "3/4"
    s = re.sub(r'\s+', ' ', s)
    if kind in ('measure', 'money', 'time'):
        for k, v in UNITS.items(): s = re.sub(rf'\b{k}\b', v, s)
        s = re.sub(r'(?<=\d)\s*(?=[a-z°²³])', ' ', s)       # "9cm" -> "9 cm"
    if kind == 'money':
        m = re.fullmatch(r'(?:qr\s*)?([\d.]+)(?:\s*qr)?', s)  # "QR 5", "5 QR", "5QR" -> "5"
        if m: s = m.group(1)
    s = s.rstrip('.').strip()
    return s


def correct(text, item):
    k = item.get('kind', 'text')
    got = norm(text, k)
    if not got: return False
    forms = [item['answer']] + list(item.get('accept') or [])
    return any(got == norm(f, k) for f in forms)
