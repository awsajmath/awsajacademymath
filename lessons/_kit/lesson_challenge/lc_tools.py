"""The Best tools of a challenge problem: up to 3, each with the numbers of its sample answer, or ready to use with no answer in it.

First the number sentence of the sample answer (its lines, else its steps): the tools of that operation and size. Then the
problem's own picture (a line, a clock, a grid). Then the tools the lesson uses for its other problems, without their numbers.
A tool that does not suit the problem is left out: 1 right tool is better than 3."""
import html as H, json, re

N = r'\d[\d,]*(?:\.\d+)?'
EQ = re.compile(rf'(?<![\d/.,\w(])(?<![+−×÷=] )({N}) ([+−×÷]) ({N}) = ({N})(?! ?[/%])(?![\d,.]*\d)(?! [+−×÷])')
FR = re.compile(r'(?<![\d/])(?:(\d+) )?(\d+)/(\d+)(?![\d/])')
OPS = {'+': '+', '−': '-', '×': 'x', '÷': '÷'}
num = lambda s: float(s.replace(',', '')) if '.' in s else int(s.replace(',', ''))
YOUNG, MID = ('PK4', 'Kindergarten'), ('Grade 1', 'Grade 2')


def filled(l): return re.sub(r'\s+', ' ', re.sub(r'\[([^\]]*)\]', r'\1', re.sub(r'\{([^{}]*)\}', r'\1', l)))


def equation(d):
    """(a, op, b, c) of the sample answer: its first line, else its last step with a number sentence"""
    for l in [filled(l) for l in d.get('lines') or []] + d['steps'][::-1]:
        for m in EQ.finditer(l):
            a, b, c = num(m[1]), num(m[3]), num(m[4]); r = {'+': a + b, '−': a - b, '×': a * b, '÷': a / b if b else None}[m[2]]
            if r is not None and abs(r - c) < 1e-6: return a, m[2], b, c
    return None


def nice(top):
    """a step for a number line from 0 to top: 10 to 20 marks at most"""
    for s in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000, 10000, 100000):
        if top / s <= 20: return s


def jump(a, c, lab, unit=''):
    top = max(a, c); s = nice(top)
    if s is None or a % s or c % s and s > 1: return None
    return {'k': 'numberline', 'from': 0, 'to': -(-top // s) * s or s, 'step': s, 'labels': 'all', 'jumps': [[a, c, lab]]}


def of_equation(a, op, b, c, grade):
    whole = all(isinstance(v, int) for v in (a, b, c)); s = lambda v: v if isinstance(v, int) else str(v)
    big = max(a, b, c); out = []
    if op in '+−':
        w, p = (c, [a, b]) if op == '+' else (a, [b, c])
        part = {'k': 'partwhole', 'whole': s(w), 'parts': [s(p[0]), s(p[1])]}
        bar = {'k': 'barmodel', 'mode': 'partwhole', 'whole': s(w), 'parts': [s(p[0]), s(p[1])]}
        line = jump(a, c, f'{op}{b}') if whole and b else None
        base = {'k': 'base10', 'a': s(a), 'b': s(b), 'op': OPS[op]}
        if not whole: return [base, bar, {'k': 'column', 'op': OPS[op], 'a': s(a), 'b': s(b)}] if big < 1000 else [{'k': 'column', 'op': OPS[op], 'a': s(a), 'b': s(b)}, bar]
        if grade in YOUNG or big <= 20: out = ([{'k': 'tenframe', 'count': a, 'count2': b, **({'frames': 2} if c > 10 else {})}] if op == '+' and c <= 20 else []) + [line, part]
        elif grade in MID or big <= 100: out = [base if big < 1000 else None, line if big <= 100 else None, part, bar]
        else: out = [base if big < 10000 else None, {'k': 'column', 'op': OPS[op], 'a': a, 'b': b, 'mode': 'steps'}, bar]
    elif op == '×':
        if not whole:
            if b in (10, 100, 1000): return [{'k': 'pvslide', 'n': s(a), 'op': '×', 'by': b}]
            return [{'k': 'column', 'op': 'x', 'a': s(a), 'b': s(b)}]
        if not a or not b: return []
        if a <= 12 and b <= 12: out = [{'k': 'array', 'rows': a, 'cols': b, 'showTotal': True}, {'k': 'equalgroups', 'groups': a, 'each': b, 'total': c}, {'k': 'multchart', 'col': b, 'row': a, 'hit': [a, b]} if grade not in MID + YOUNG else jump(0, c, '') and {'k': 'numberline', 'from': 0, 'to': c, 'step': b, 'labels': 'all', 'jumps': [[b * i, b * i + b, f'+{b}'] for i in range(a)]}]
        elif b in (10, 100, 1000) or a in (10, 100, 1000): out = [{'k': 'pvslide', 'n': a if b in (10, 100, 1000) else b, 'op': '×', 'by': b if b in (10, 100, 1000) else a}, {'k': 'column', 'op': 'x', 'a': max(a, b), 'b': min(a, b), 'mode': 'steps'}]
        else: out = [{'k': 'areamodel', 'a': a, 'b': b, 'split': 'place'} if big < 1000000 and a < 1000 and b < 1000 else None, {'k': 'column', 'op': 'x', 'a': max(a, b), 'b': min(a, b), 'mode': 'steps'},
                     {'k': 'barmodel', 'mode': 'equal', 'groups': min(a, b), 'each': max(a, b), 'total': c} if min(a, b) <= 10 else None]
    else:
        if not whole:
            if b in (10, 100, 1000): return [{'k': 'pvslide', 'n': s(a), 'op': '÷', 'by': b}]
            return [{'k': 'barmodel', 'mode': 'share', 'total': s(a), 'groups': b, 'each': s(c)}] if isinstance(b, int) and b <= 10 else []
        if a <= 144 and b <= 12 and c <= 12: out = [{'k': 'equalgroups', 'groups': b, 'each': c, 'total': a}, {'k': 'array', 'rows': b, 'cols': c, 'showTotal': True}, {'k': 'barmodel', 'mode': 'share', 'total': a, 'groups': b, 'each': c}]
        else: out = [{'k': 'pvslide', 'n': a, 'op': '÷', 'by': b} if b in (10, 100, 1000) else {'k': 'column', 'op': '÷', 'a': a, 'b': b, 'mode': 'steps'}, {'k': 'barmodel', 'mode': 'share', 'total': a, 'groups': b, 'each': c} if b <= 10 else None]
    return [x for x in out if x]


def of_picture(d):
    w = d.get('draw') or {}; out = []
    if 'line' in w and isinstance(w['line'], list) and len(w['line']) >= 3:
        a, b, s = w['line'][:3]
        if isinstance(a, int) and isinstance(b, int) and isinstance(s, int) and s and 0 < (b - a) / s <= 30: out.append({'k': 'numberline', 'from': a, 'to': b, 'step': s, 'labels': 'all' if (b - a) / s <= 12 else 'ends'})
    if 'clock' in w:
        t = re.search(r'\b(\d{1,2}:\d\d)\b', ' '.join(filled(l) for l in d.get('lines') or []) + ' '.join(d['steps'])); out.append({'k': 'clock', 'time': t[1] if t else '12:00'})
    if 'grid' in w and isinstance(w['grid'], list): out.append({'k': 'grid', 'cols': w['grid'][0], 'rows': w['grid'][1]})
    if 'dots' in w: out.append({'k': 'geoboard', 'size': 5})
    if 'tenframe' in w: out.append({'k': 'counters', 'n': 10, 'rows': 5})
    if 'boxes' in w: out.append({'k': 'counters', 'n': 12, 'rows': 6})
    if 'axes' in w: out.append({'k': 'coordgrid', 'xmax': 10, 'ymax': 10, 'points': [], 'plot': True})
    return out


KEEP = {'clock': (), 'geoboard': ('size',), 'grid': ('cols', 'rows'), 'ruler': ('unit',), 'numberline': ('from', 'to', 'step', 'den', 'decimals', 'labels'), 'hundred': (), 'fractionstrips': ('dens',), 'fractionlines': ('dens', 'to'),
        'convert': ('pair', 'from', 'to', 'factor', 'rows'), 'multchart': (), 'countingstick': ('step', 'from'), 'patternblocks': ('pieces',), 'protractor': (), 'shapes2d': ('shapes', 'shape'), 'shapes3d': ('shapes', 'shape'),
        'numcards': ('from', 'to'), 'coins': ('bills', 'coins', 'grade'), 'calendar': ('mode', 'year', 'month', 'start', 'days'), 'timeline': ('start', 'end', 'ticks'), 'numbertrack': ('from', 'to'), 'coordgrid': ('xmax', 'ymax')}


def of_lesson(d, grade, near):
    """the lesson's own tools for its other problems, with nothing of those problems left in them"""
    lines = ' '.join(filled(l) for l in d.get('lines') or []) or ' '.join(d['steps'])
    ns = [m[0] for m in re.finditer(rf'(?<![\w/.,:−]){N}(?![\w/:%°]|[.,]\d)', lines)]; f = FR.search(lines); out = []
    n = max((num(x) for x in ns), default=None)
    for h in near:
        for m in re.finditer(r'data-best="([^"]*)"', h[h.rfind('class="gbest"'):] if 'class="gbest"' in h else ''):
            for b in json.loads(H.unescape(m[1])):
                k = b['k']; v = None
                if k in KEEP and 'work' not in b and 'task' not in b and 'job' not in b or k in ('clock', 'geoboard', 'ruler', 'hundred', 'protractor', 'multchart', 'shapes2d', 'shapes3d'):
                    v = {'k': k, **{x: b[x] for x in KEEP[k] if x in b}}
                    if k == 'numberline':
                        if not all(isinstance(v.get(x), (int, float)) for x in ('from', 'to')) or any(not v['from'] <= num(x) <= v['to'] for x in ns): v = None
                    if k == 'numcards' and any(not b.get('from', 0) <= num(x) <= b.get('to', 0) for x in ns): v = None
                    if k in ('countingstick', 'convert', 'timeline') and (not ns and k != 'timeline'): v = None
                    if k == 'countingstick' and not any(isinstance(b.get('step'), int) and num(x) % (b['step'] or 1) == 0 for x in ns): v = None
                    if k == 'protractor': v['deg'] = next((int(x) for x in re.findall(r'(\d+)°', lines) if int(x) <= 180), 90)
                    if k == 'clock': t = re.search(r'\b(\d{1,2}:\d\d)\b', lines); v['time'] = t[1] if t and int(t[1].split(':')[0]) <= 12 else '12:00'
                    if k in ('hundred',) and n is not None and n > 100: v = None
                    if k == 'hundred' and v and n is not None and isinstance(n, int): v['shade'] = sorted({num(x) for x in ns if isinstance(num(x), int) and 0 < num(x) <= 100})[:10]
                elif k in ('pvchart',) and n is not None: v = {'k': k, 'digits': next(x for x in ns if num(x) == n), **({'cols': b['cols']} if b.get('cols') and len(b['cols']) >= len(re.sub(r'\D', '', str(n))) else {})}
                elif k in ('arrowcards', 'bundles', 'base10') and isinstance(n, int) and n >= 11:
                    v = {'k': k, 'n': n, 'split': True} if k == 'arrowcards' else {'k': k, 'tens': n // 10, 'ones': n % 10} if k == 'bundles' and n <= 100 else {'k': k, 'a': n} if k == 'base10' and n < 10000 else None
                elif k == 'counters' and (n is None or isinstance(n, int) and 0 < n <= 20): v = {'k': k, 'n': n or 10, 'rows': 5}
                elif k == 'tenframe' and isinstance(n, int) and 0 < n <= 20: v = {'k': k, 'count': n, **({'frames': 2} if n > 10 else {})}
                elif k == 'rekenrek' and isinstance(n, int) and 0 < n <= 20: v = {'k': k, 'beads': 20, 'show': n}
                elif k in ('fractionbar', 'fractioncircles') and f and not f[1] and int(f[2]) <= int(f[3]) <= 12: v = {'k': k, 'den': int(f[3]), 'shaded': int(f[2])}
                elif k == 'mixedfrac' and f and int(f[3]) <= 12: v = {'k': k, 'num': int(f[1] or 0) * int(f[3]) + int(f[2]), 'den': int(f[3])}
                elif k in ('percentgrid',) and re.search(r'(\d+)%', lines): v = {'k': k, 'shaded': min(100, int(re.search(r'(\d+)%', lines)[1]))}
                elif k == 'decimalgrid':
                    t = re.search(r'(?<![\d.])0\.(\d\d?)(?!\d)', lines)
                    if t: v = {'k': k, 'grid': 100, 'shaded': int(t[1].ljust(2, '0'))}
                elif k == 'compare' and len(ns) >= 2 and re.search(r'[<>]', lines) and all(isinstance(num(x), int) for x in ns[:2]): v = {'k': k, 'a': num(ns[0]), 'b': num(ns[1])}
                if v and not any(o['k'] == k for o in out): out.append(v)
    return out


def best(d, grade, near):
    e = equation(d); out = of_equation(*e, grade) if e else []
    if (d.get('draw') or {}).get('grid') and out: out = of_picture(d) + out
    if len(out) < 3: out += of_picture(d)
    if len(out) < 3: out += of_lesson(d, grade, near)
    got = []
    for x in out:
        if x['k'] not in [g['k'] for g in got]: got.append(x)
    return got[:3]
