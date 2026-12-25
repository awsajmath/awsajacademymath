"""Unit-test items made from real lesson problems (Tim, 28 Nov: "every item comes from a real lesson in that unit,
using that lesson's exact picture/model with only the numbers changed").

How an item is made
    1. The source problem is a You Do or exit ticket problem of the lesson, read from the lesson's own def file
       (lessons/_kit/defs/<module>.py) as Python source (the dict(...) literal in L['youdo'] / L['exit']).
    2. Its numbers are found: numbers in the prompt, the answer line and the answer (text), and the numbers in the
       picture call (the helper the lesson calls, e.g. tenframe(7), J(47, 6), nl(63, 73, ...)). Layout numbers (sizes,
       gaps, font sizes: keyword arguments such as w=, s=, fs=) are never touched.
    3. Which numbers may change: every number the child reads, and every picture number tied to them (the same value,
       or a sum / difference / product / rounding of them). Fixed: 0, 1, 10, 100, 1,000 ..., 60, 90, 180, 360, the
       numbers in the lesson title ("3 times-table", "Numbers 4 and 5"), skip-count steps ("10s"), coin and note values,
       half past / quarter past minutes, data lists with repeats (a tally or line plot), small fraction denominators
       in K-G2 (halves and quarters only), and anything that is not linked to what the child reads.
    4. The relations that hold between the numbers in the lesson problem (a + b = c, a x b = c, c = a rounded,
       a + 1 = b along a number track) are kept: free numbers get new values (same number of digits, the ones digit
       kept for 2+ digit numbers so exchanges and crossings stay the same, the order of all numbers kept), the others
       are recomputed from them, and every relation is checked again.
    5. The changed source is evaluated in the lesson's own module, so the picture is drawn by the lesson's own helper.
    6. Checks after the change (independent of step 4): every number sentence in the text that was true is still true
       (and a false one, e.g. a True or False item, stays false); the visible numbers changed; an answer number that is
       not visible anywhere else must be recomputed from a relation, or the problem is not used.
A problem with no number to change (a shape name, a sort) is used as the lesson has it, with its choices in a new
order where the answer does not name a position; the key says so.
"""
import ast, copy, os, re, sys, random, html as H
from fractions import Fraction
from decimal import Decimal

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if KIT not in sys.path: sys.path.insert(0, KIT)

CONTENT_KW = {'n', 'labels', 'arrows', 'start', 'boxes', 'hide', 'ring', 'shaded', 'add', 'shade', 'rings', 'jumps',
              'label_list', 'blanks', 'lo', 'hi', 'red', 'marks', 'diff', 'split', 'top', 'given', 'take', 'back',
              'slots', 'circles', 'lab', 'ticks', 'a', 'b', 'cross', 'whole', 'dots', 'unknown', 'k', 'pts', 'mark',
              'num', 'missing', 'empty', 'extra', 'value', 'label', 'hops', 'frac', 'parts', 'n_in', 'maxv', 'div',
              'groups', 'pick', 'total', 'n2', 'nf', 'mid', 'frames', 'miss', 'offsets', 'digits', 'end', 'at', 'each',
              'rows', 'step', 'key', 'hot', 'answer', 'remainder', 'whole_lab', 'total_lab', 'frm', 'to', 'count',
              'tens', 'ones', 'hundreds', 'h_', 't', 'o', 'first', 'last', 'more', 'less', 'times', 'over'}
TOP_CONTENT = {'prompt', 'svg', 'work', 'a', 'q'}
TEXT_FUNCS = {'fr', 'frs', 'frame', 'big', 'choices', 'mc', 'lines', 'yes_no', 'tens_sentence', 'f', 'str', 'join',
              'format', 'eq', 'sent', 'ans', 'frame2', 'fr2', 'bigs', 'tf', 'TF', 'ch', 'opts_text', 'line', 'wline'}
OPTION_FN = {'mc', 'choices', 'cards', 'numcards', 'opts', 'options', 'ch', 'pick', 'choose', 'abcd', 'letters', 'mcq', 'circle_one', 'tf_choices'}
MONEY_FN = re.compile(r'coin|note|money|purse|wallet|riyal|dirham|^M$|^MN$|^QR', re.I)
CLOCK_FN = re.compile(r'clock|clk|watch|^tl|timeline|tline', re.I)
POW10 = {Fraction(10 ** k) for k in range(1, 8)}
FIXED_ALWAYS = {Fraction(0), Fraction(1), Fraction(60), Fraction(90), Fraction(180), Fraction(360)} | POW10
NUMWORDS = re.compile(r'\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|'
                      r'seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million)\b', re.I)
POS_WORDS = re.compile(r'\b(left|right|middle|first|second|third|top|bottom|[a-d]\))|^\s*[A-Da-d]\b', re.I)
TIME_WORDS = re.compile(r"o['’]clock|half past|quarter (?:past|to)", re.I)
# a number token in a string: digits with optional thousands commas and decimals, not inside a word ("3D", "x2", "10s")
TOK = re.compile(r'(?<![\w#.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\w²³]|,\d{3})')


def F(x, d=1): return Fraction(int(x) if isinstance(x, str) else x, d)


def gnum(g): return {'PK': -1, 'K': 0}.get(g, int(g[1]) if g[:1] == 'G' else 0)


# ------------------------------------------------------------------ source problems
_IDMOD = None


def idmod():
    """lesson id -> def module name (defs.<name>), from the loaded lessons."""
    global _IDMOD
    if _IDMOD is None:
        import lessons  # noqa: F401  (loads every def module)
        _IDMOD = {}
        for name, m in list(sys.modules.items()):
            if name.startswith('defs.') and not name[5:].startswith('_') and hasattr(m, 'L') and isinstance(m.L, dict):
                _IDMOD.setdefault(m.L.get('id'), name)
    return _IDMOD


_TREES = {}


def _tree(modname):
    if modname not in _TREES:
        p = os.path.join(KIT, *modname.split('.')) + '.py'
        src = open(p, encoding='utf-8').read()
        _TREES[modname] = (src, ast.parse(src))
    return _TREES[modname]


class Prob:
    """one source problem: kind (youdo / exit), index, its dict(...) node, its module."""
    def __init__(self, L, kind, idx, node, mod, src):
        self.L, self.kind, self.idx, self.node, self.mod, self.src = L, kind, idx, node, mod, src
        self.kw = {k.arg: k.value for k in node.keywords}
        self.orig, self.pos = None, None
        try:
            self.orig = evaluate(self, node)
        except Exception:
            return
        pubs = L.get(kind) or []
        # &nbsp; (the money amounts of _yb19 are kept on one line in the published lesson) reads as a space
        nb = lambda t: re.sub(r'\s+', ' ', str(t).replace('&nbsp;', ' ').replace('\u00a0', ' ')).strip()
        key = lambda d: (nb(d.get('prompt', '')), nb(d.get('a', '')))
        for j, d in enumerate(pubs):                       # the problem as the published lesson has it
            if isinstance(d, dict) and key(d) == key(self.orig): self.pos = j; break

    @property
    def stars(self):
        v = self.kw.get('stars')
        return v.value if isinstance(v, ast.Constant) else None

    @property
    def label(self):
        return f'{"You Do" if self.kind == "youdo" else "Exit ticket"} {(self.pos if self.pos is not None else self.idx) + 1}'


class MadeProb:
    """a problem of a lesson whose def makes its problems with functions (defs/_facts20.py), so there is no dict(...) to
    read: the def makes it again with new numbers (rec["remake"])."""
    node, kw = None, {}

    def __init__(self, L, kind, idx, mod, r):
        self.L, self.kind, self.idx, self.pos, self.mod, self.remake = L, kind, idx, idx, mod, r['remake']
        self.orig = {k: v for k, v in dict(r['prob'], a=r['test_a'], work=r.get('test_work') or r['prob'].get('work')).items() if k not in ('guide', 'notes')}
        self.stars = self.orig.get('stars')

    label = property(lambda self: Prob.label.fget(self))

    def new(self, seed, avoid):
        import random
        rng = random.Random(seed)
        for _ in range(60):
            r, a = self.remake(rng)
            d = {k: v for k, v in dict(r['prob'], a=a, work=r.get('test_work') or r['prob'].get('work')).items() if k not in ('guide', 'notes')}
            nums = [[int(x) for x in re.findall(r'(?<!\d)\d+(?!\d)', re.sub(r'<[^>]+>', ' ', f"{y.get('prompt')} | {y.get('svg')} | {y.get('work')}"))] for y in (self.orig, d)]
            key = {Fraction(x): Fraction(y) for x, y in zip(*nums) if x != y}
            if key and key not in avoid: return d, key
        return None, None


def problems(L):
    """the lesson's You Do and exit problems as source nodes (only dict(...) literals in its own def file)."""
    mod = idmod().get(L['id'])
    if not mod: return []
    recs = getattr(sys.modules[mod], 'L', {}).get('_recs')
    if recs and any(r.get('remake') for k in ('youdo', 'exit') for r in recs.get(k) or []):
        return [MadeProb(L, k, i, mod, r) for k in ('youdo', 'exit') for i, r in enumerate(recs[k]) if r.get('remake')]
    src, tree = _tree(mod)
    assigns = {n.targets[0].id: n.value for n in tree.body
               if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)}
    Ln = assigns.get('L')
    if not (isinstance(Ln, ast.Call) and getattr(Ln.func, 'id', '') == 'dict'): return []
    kw = {k.arg: k.value for k in Ln.keywords}
    out = []
    for kind in ('youdo', 'exit'):
        v = kw.get(kind)
        if isinstance(v, ast.Name): v = assigns.get(v.id)
        if not isinstance(v, ast.List): continue
        for i, e in enumerate(v.elts):
            if isinstance(e, ast.Call) and getattr(e.func, 'id', '') == 'dict':
                P = Prob(L, kind, i, e, mod, src)
                if P.orig is not None and P.pos is not None: out.append(P)
    return out


# ------------------------------------------------------------------ number slots
class Slot:
    __slots__ = ('node', 'kind', 'start', 'end', 'val', 'tok', 'region', 'fn', 'kwn', 'minute', 'dup', 'money', 'clock', 'listed', 'opt')

    def __init__(self, **k):
        for a in self.__slots__: setattr(self, a, k.get(a))


def _fn_name(call):
    f = call.func
    return f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else '')


def _num_of(tok):
    return Fraction(Decimal(tok.replace(',', '')))


def slots_of(node):
    """the number slots of a problem node, in walk order."""
    out = []

    def strslots(c, ctx):
        s = c.value
        if not isinstance(s, str) or not s: return
        if s.startswith('#') or re.fullmatch(r'[a-z_]+', s): return
        # skip numbers inside HTML tags and entities
        masked = re.sub(r'<[^>]*>', lambda m: ' ' * len(m.group(0)), s)
        masked = re.sub(r'&#?\w+;', lambda m: ' ' * len(m.group(0)), masked)
        for m in TOK.finditer(masked):
            tok = m.group(0)
            before = masked[:m.start()].rstrip()
            if ctx['region'] != 'ans' and re.match(r'\. [A-Z]', masked[m.end():m.end() + 3]) and (not before or before[-1] in '.!?:'): continue   # a step number: "2. Count"
            if re.match(r'\s*(?:different )?colou?rs?\b', masked[m.end():]): continue                  # "Use 3 colors"
            pre = masked[:m.start()].rstrip()
            minute = masked[m.start() - 1:m.start()] == ':' if m.start() else False
            out.append(Slot(node=c, kind='str', start=m.start(), end=m.end(), val=_num_of(tok), tok=tok, region=ctx['region'],
                            fn=ctx['fn'], kwn=ctx['kw'], minute=minute, dup=ctx['dup'], money=ctx['money'], clock=ctx['clock'],
                            listed=ctx['listed'], opt=ctx['opt']))

    def walk(n, ctx):
        if isinstance(n, ast.Constant):
            if isinstance(n.value, bool): return
            if isinstance(n.value, (int, float)):
                if ctx['layout']: return
                out.append(Slot(node=n, kind='num', val=Fraction(Decimal(repr(n.value))) if isinstance(n.value, float) else Fraction(n.value),
                                tok=repr(n.value), region=ctx['region'], fn=ctx['fn'], kwn=ctx['kw'], minute=False, dup=ctx['dup'],
                                money=ctx['money'], clock=ctx['clock'], listed=ctx['listed'], opt=ctx['opt']))
            elif isinstance(n.value, str):
                if ctx['layout']: return
                strslots(n, ctx)
            return
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return                                            # negative numbers: never changed
        if isinstance(n, ast.Call):
            fn = _fn_name(n)
            sub = dict(ctx, fn=fn)
            if ctx['region'] == 'text' and fn and fn not in TEXT_FUNCS: sub['region'] = 'svg'
            if MONEY_FN.search(fn or ''): sub['money'] = True
            if CLOCK_FN.search(fn or ''): sub['clock'] = True
            if fn in OPTION_FN: sub['opt'] = True
            walk(n.func, dict(sub, layout=True))
            for a in n.args: walk(a, dict(sub, kw=None))
            for k in n.keywords:
                if k.arg is None: walk(k.value, sub); continue
                walk(k.value, dict(sub, kw=k.arg, layout=ctx['layout'] or k.arg not in CONTENT_KW))
            return
        if isinstance(n, (ast.List, ast.Tuple, ast.Set)):
            vals = [e.value for e in n.elts if isinstance(e, ast.Constant) and isinstance(e.value, (int, float, str))
                    and not isinstance(e.value, bool) and (not isinstance(e.value, str) or re.fullmatch(r'\d+', e.value or ''))]
            dup = ctx['dup'] or (len(vals) >= 3 and len(set(map(str, vals))) < len(vals))
            for e in n.elts: walk(e, dict(ctx, dup=dup, listed=True))
            return
        if isinstance(n, ast.JoinedStr):
            for v in n.values: walk(v, ctx)
            return
        if isinstance(n, ast.FormattedValue):
            walk(n.value, ctx); return
        if isinstance(n, (ast.Name, ast.Attribute)): return
        if isinstance(n, ast.Subscript):
            walk(n.value, ctx); walk(n.slice, dict(ctx, layout=True)); return
        for c in ast.iter_child_nodes(n): walk(c, ctx)

    for k in node.keywords:
        if k.arg is None:                                   # **helper("6 + 4 + 7 =", "17"): the problem's text
            if isinstance(k.value, ast.Call):
                for a_ in k.value.args + [kk.value for kk in k.value.keywords]:
                    walk(a_, dict(region='text', fn=None, kw=None, layout=False, dup=False, money=False, clock=False, listed=False, opt=False))
            continue
        if k.arg not in TOP_CONTENT: continue
        region = {'svg': 'svg', 'a': 'ans'}.get(k.arg, 'text')
        walk(k.value, dict(region=region, fn=None, kw=None, layout=False, dup=False, money=False, clock=False, listed=False, opt=False))
    return out


# ------------------------------------------------------------------ relations
def _prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def _square(n):
    r = int(round(n ** 0.5)); return r * r == n


def _apply(op, x, y):
    if op == '+': return x + y
    if op == '*': return x * y
    if op == '-': return x - y
    if op == 'h': return (x + y) / 2
    if op == '/': return x / y if y else Fraction(-1)
    return _round(x, y, op[1])


def _round(a, p, how):
    if p <= 0: return Fraction(-1)
    if how == 'n': return (a + p / 2) // p * p
    if how == 'u': return -((-a) // p) * p
    return a // p * p


_EXPR_FN = {}


def _expr_val(tpl, vals):
    f = _EXPR_FN.get(tpl)
    if f is None:
        n = len(re.findall(r'\{\d+\}', tpl))
        f = _EXPR_FN[tpl] = eval('lambda ' + ', '.join(f'v{i}' for i in range(n)) + ': ' + tpl.format(*[f'v{i}' for i in range(n)]))
    try:
        return f(*vals)
    except ZeroDivisionError:
        return Fraction(-1)


NUM_RE = r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?'
UNIT_RE = r'(?:\s*(?:cm|mm|km|m|kg|g|mL|ml|L|l|dh|min|h|°|cm²|m²|cm³|m³|square units|cubes?))?'
TERM = rf'(?:QR\s*)?\(?\s*(?:{NUM_RE}){UNIT_RE}\s*\)?'
LEFT = rf'{TERM}(?:\s*[+\-−×÷]\s*{TERM})+'
EQN = re.compile(rf'(?<![\d.,/])({LEFT})\s*=\s*({NUM_RE})(?:\s*r\s*({NUM_RE}))?(?![\d.,]*\s*[+\-−×÷/])')
EXPR_ONLY = re.compile(rf'(?<![\d.,/=])({LEFT})(?!\s*=)(?![\d.,/])')
FRAC_TOK = re.compile(r'(?<![\d.,/])(\d+)\s*/\s*(\d+)(?![\d.,/])')


def _tpl(expr_text):
    """'6 + 2 + 6 + 2' -> ('{0} + {1} + {2} + {3}', [6, 2, 6, 2])"""
    nums = []
    def sub(m):
        nums.append(_num_of(m.group(0))); return '{%d}' % (len(nums) - 1)
    t = re.sub(NUM_RE, sub, expr_text).replace('−', '-').replace('×', '*').replace('÷', '/')
    t = re.sub(r'QR|square units|cubes?|[a-zA-Z²³°]+', '', t)
    if t.count('(') != t.count(')'): t = t.replace('(', '').replace(')', '')
    return t, nums


def equations_of(text):
    """the number sentences in a text, as constraints: (kind, template, operand values, right value(s))
    kind 'eq'  left = right (true or false as written: a True or False problem keeps its truth)
         'rem' a ÷ b = q r m  (a = b x q + m, m < b)
         'ex'  an expression with no '=' (its value is checked against the answer numbers by the caller)
         'fr'  n/d (a fraction token: equal decimals are tied to it)"""
    out = []
    t = text.replace('\u2009', ' ').replace('\xa0', ' ')
    for m in EQN.finditer(t):
        tpl, ops = _tpl(m.group(1))
        if len(ops) < 2: continue
        r = _num_of(m.group(2))
        if m.group(3):
            out.append(('rem', tpl, tuple(ops), (r, _num_of(m.group(3)))))
        else:
            out.append(('eq', tpl, tuple(ops), (r,)))
    for m in re.finditer(rf'(?<![\d.,/])({NUM_RE}) and ({NUM_RE}) (?:make|makes|is|are) ({NUM_RE})(?![\d.,/])', t):    # "3 and 3 make 6"
        out.append(('eq', '{0} + {1}', (_num_of(m.group(1)), _num_of(m.group(2))), (_num_of(m.group(3)),)))
    for m in re.finditer(rf'\b[Dd]ouble (?:of )?({NUM_RE}) (?:is|makes|=) ({NUM_RE})(?![\d.,/])', t):                 # "double 4 is 8"
        out.append(('eq', '{0} * 2', (_num_of(m.group(1)),), (_num_of(m.group(2)),)))
    for m in re.finditer(rf'\b[Hh]alf (?:of )?({NUM_RE}) (?:is|makes|=) ({NUM_RE})(?![\d.,/])', t):                   # "half of 8 is 4"
        out.append(('eq', '{0} / 2', (_num_of(m.group(1)),), (_num_of(m.group(2)),)))
    for m in EXPR_ONLY.finditer(t):
        tpl, ops = _tpl(m.group(1))
        if len(ops) >= 2: out.append(('ex', tpl, tuple(ops), ()))
    for m in FRAC_TOK.finditer(t):
        n, d = F(int(m.group(1))), F(int(m.group(2)))
        if d: out.append(('fr', '{0} / {1}', (n, d), ()))
    return out


def _holds(c, m):
    kind, tpl, ops, rs = c
    try:
        v = _expr_val(tpl, [m.get(o, o) for o in ops])
    except Exception:
        return None
    if kind == 'eq': return v == m.get(rs[0], rs[0])
    if kind == 'rem':
        a, b = [m.get(o, o) for o in ops[:2]]
        q, r = m.get(rs[0], rs[0]), m.get(rs[1], rs[1])
        return a == b * q + r and 0 <= r < b
    return v


WORDNUM = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen '
                                         'fifteen sixteen seventeen eighteen nineteen'.split())}
WORDNUM.update({w: 10 * (i + 2) for i, w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split())})
PART_WORDS = {'half': 2, 'halves': 2, 'halve': 2, 'double': 2, 'doubles': 2, 'twice': 2, 'third': 3, 'thirds': 3, 'triple': 3,
              'quarter': 4, 'quarters': 4, 'fourth': 4, 'fourths': 4, 'fifth': 5, 'fifths': 5, 'sixth': 6, 'sixths': 6,
              'eighth': 8, 'eighths': 8, 'tenth': 10, 'tenths': 10, 'hundredth': 100, 'hundredths': 100, 'dozen': 12,
              'thousandth': 1000, 'thousandths': 1000, 'pair': 2, 'pairs': 2}


def word_values(text):
    """the values of number words ("six hundred seventy" -> 670, "two" -> 2, "quarter" -> 4)."""
    out, cur, tot, any_ = set(), 0, 0, False
    for w in re.findall(r"[a-z]+|[^a-z\s]", text.lower().replace('-', ' ')):
        if w in PART_WORDS: out.add(PART_WORDS[w])
        if w in WORDNUM: cur += WORDNUM[w]; any_ = True
        elif w == 'hundred' and any_: cur *= 100
        elif w in ('thousand', 'million') and any_: tot += cur * (1000 if w == 'thousand' else 10 ** 6); cur = 0
        elif w in ('and', ',') and any_: continue
        else:
            if any_: out.add(tot + cur)
            cur, tot, any_ = 0, 0, False
    if any_: out.add(tot + cur)
    return {F(v) for v in out}


def _digits(v):
    """(integer digit count, decimal places) of a value as written."""
    d = Decimal(v.numerator) / Decimal(v.denominator)
    s = format(d.normalize(), 'f')
    ip, _, fp = s.partition('.')
    return len(ip.lstrip('-')), len(fp)


def candidates(v, places, rng):
    """new values for a free number: same digits; the ones digit kept for 2+ digit numbers, and the trailing zeros
    kept (300 -> 200, 400; 6,000 -> 5,000; 290 -> 390), so exchanges, crossings and multiples stay the same."""
    scale = 10 ** places
    n = int(v * scale)
    nd = len(str(n))
    tz = len(str(n)) - len(str(n).rstrip('0'))
    out = set()
    if nd == 1:
        for d in (-2, -1, 1, 2):
            m = n + d
            if m >= 2 or (places and m >= 1): out.add(m)
    else:
        lo = max(1, tz)
        for e in sorted({nd - 1, lo} | ({nd - 2} if nd >= 3 and nd - 2 >= lo else set())):
            for k in (-3, -2, -1, 1, 2, 3):
                m = n + k * 10 ** e
                if len(str(m)) == nd and m > 0 and len(str(m)) - len(str(m).rstrip('0')) == tz: out.add(m)
    out = sorted(F(m, scale) for m in out)
    rng.shuffle(out)
    return out


TIME_CTX = re.compile(r"minute|hour|o['’]clock|half past|quarter (?:past|to)|\d:\d\d|a\.m\.|p\.m\.|clock", re.I)
ANGLE_CTX = re.compile(r'°|angle|turn|degree', re.I)


def filled_text(d):
    """prompt + work (each box replaced by its answer where render_sheet2 can tell it) + answer, as plain text."""
    import render_sheet2 as R2
    p = R2.annotate_answers({k: d.get(k) for k in ('prompt', 'work', 'a', 'q') if d.get(k) is not None})
    w = str(p.get('work') or '')
    w = re.sub(r'<svg\b.*?</svg>', ' ', w, flags=re.S)
    w = re.sub(r'<span class="box[^"]*" data-an="([^"]*)"></span>', r' \1 ', w)
    q = re.sub(r'<svg\b.*?</svg>', ' ', str(d.get('prompt') or ''), flags=re.S)
    ma = main_answer(d.get('a'))
    blanks = len(re.findall(r'<span class="box[^"]*"(?! data-an)[^>]*></span>', w))
    if re.fullmatch(r'[\d,.]+', ma):
        if blanks == 1: w = re.sub(r'<span class="box[^"]*"(?! data-an)[^>]*></span>', f' {ma} ', w)
        elif blanks == 0 and re.search(r'=\s*(?:<[^>]+>\s*)*$', w.strip()): w = w.rstrip() + f' {ma} '
    t = ' '.join((q, w, ' ; ', str(d.get('a') or '')))
    return H.unescape(re.sub(r'<[^>]+>', ' ', t)).replace('\u2009', ' ').replace('\xa0', ' ')


class Plan:
    """what may change in one problem, and how (see the module notes)."""
    def __init__(self, P, grade, strand='', title=''):
        self.P, self.grade, self.gn = P, grade, gnum(grade)
        self.slots = slots_of(P.node)
        self.reason = None
        d = P.orig or {}
        self.text = visible_text(d)
        reg, optv, dat = {}, set(), set()
        for s in self.slots:
            reg.setdefault(s.val, set()).add(s.region)
            if s.opt: optv.add(s.val)
            elif s.region != 'ans': dat.add(s.val)
        self.reg = reg
        T = {v for v, r in reg.items() if 'text' in r}
        A = {v for v, r in reg.items() if 'ans' in r}
        S = {v for v, r in reg.items() if 'svg' in r}
        allv = T | A | S
        ans_only = {v for v, r in reg.items() if r == {'ans'}}
        self.ans_only = ans_only
        # fixed values (never changed)
        fixed = {F(0), F(1)} | {v for v in POW10 if v in T | S}
        ctx = self.text + ' ' + title
        if TIME_CTX.search(ctx) or any(s.clock for s in self.slots) or re.search(r'\b(day|week|month|year|second)s?\b', ctx, re.I):
            fixed |= {F(x) for x in (60, 24, 12, 30, 15, 45, 7, 28, 29, 31, 52, 365, 366)}
        if re.search(r'\b(inch|inches|foot|feet|yard)s?\b', ctx, re.I): fixed |= {F(12), F(3), F(36)}
        if re.search(r'\b(sides?|vertices|vertex|faces?|edges?|corners?|lines? of symmetry|right angles)\b', ctx, re.I):
            fixed |= {F(x) for x in (3, 4, 5, 6, 7, 8, 12)}
        if ANGLE_CTX.search(ctx): fixed |= {F(90), F(180), F(360), F(45), F(270)}
        fixed |= {F(x) for x in re.findall(r'(?<![\d.])\d+(?![\d.])', title.replace(',', ''))}
        fixed |= {F(int(x)) for x in re.findall(r'\b(\d+)s\b', ctx)}               # "count in 10s", "2s"
        if TIME_WORDS.search(self.text) or self.gn <= 1:
            fixed |= {s.val for s in self.slots if s.minute}
        fixed |= {s.val for s in self.slots if s.money or s.dup}
        frac_unit = 'fraction' in strand.lower() or re.search(r'fraction|half|halves|quarter|third|whole|part', title, re.I)
        if frac_unit and self.gn <= 2: fixed |= {v for v in reg if v <= 4}
        self.frac_sets = None
        if frac_unit and self.gn == 3: self.frac_sets = {F(x) for x in (2, 3, 4, 6, 8)}
        if frac_unit and self.gn == 4: self.frac_sets = {F(x) for x in (2, 3, 4, 5, 6, 8, 10, 12, 100)}
        fixed |= word_values(self.text)
        # a fraction a/b whose parts are drawn as shapes (a bar of b parts drawn from a list, not from the number b):
        # changing b in the words would leave the picture with the old number of parts ("Shade 2/3", bar of 5 parts)
        if d.get('svg'):
            for a_, b_ in re.findall(r'(?<![\d.])(\d+)\s*/\s*(\d+)(?![\d.])', self.text):
                if 2 <= int(b_) <= 12 and int(b_) != 10 and F(int(b_)) not in S:
                    fixed |= {F(int(a_)), F(int(b_))}           # (a reason here would keep every number: not set)
        low = ctx.lower()
        for w, n in (('triangle', 3), ('square', 4), ('rectangle', 4), ('quadrilateral', 4), ('pentagon', 5), ('hexagon', 6),
                     ('heptagon', 7), ('octagon', 8), ('cube', 6), ('week', 7)):
            if w in low: fixed.add(F(n))
        if re.search(r'\binch', low): fixed |= {F(x) for x in ('2.5', '2.54')} if False else {Fraction(5, 2), Fraction(127, 50), F(12)}
        if re.search(r'\b(hundred|thousand|million)\b', low): fixed |= {v for v in reg if v >= 100}
        for v in list(reg):
            for k in range(1, 8):
                if v == 10 ** k: fixed.add(F(k))                        # 1,000 = 10 to the 3: the 3 stays
        self.angle = bool(ANGLE_CTX.search(ctx))
        if re.search(r'\b(minute|hour) hand|hands? (?:point|show)|halfway between', low) and (TIME_CTX.search(ctx) or any(s.clock for s in self.slots)):
            fixed |= set(reg); self.reason = self.reason or 'clock hands: an hour number is also a minute position, so the numbers stay'
        if re.search(r'value of the \d|\bdigits?\b|has \d+ (?:ones|tens|hundreds|thousands|tenths|hundredths|thousandths)\b|in the (?:ones|tens|hundreds|thousands|tenths|hundredths|thousandths) place', low):
            fixed |= set(reg); self.reason = self.reason or 'a digit\'s value is asked: the digits stay'
        UNITS = (('mm', 'cm', 'm', 'km', 'inch', 'inches', 'feet', 'foot', 'yard', 'yards'), ('g', 'kg'), ('ml', 'l'),
                 ('second', 'seconds', 'minute', 'minutes', 'hour', 'hours', 'day', 'days', 'week', 'weeks'))
        used = set(m.group(1).lower() for m in re.finditer(r'\d\s*(mm|cm|km|m|kg|g|mL|ml|L|l|inch(?:es)?|feet|foot|yards?|seconds?|minutes?|hours?|days?|weeks?)\b', self.text + ' ' + str(d.get('a') or '')))
        for kind in UNITS:
            ks = {re.sub(r'(e?s)$', '', u) if u not in ('inches',) else 'inch' for u in used if u in kind}
            ks = {('inch' if u.startswith('inch') else 'foot' if u in ('feet', 'foot') else u.rstrip('s') if len(u) > 2 else u) for u in used if u in kind}
            if len(ks) >= 2:
                fixed |= set(reg); self.reason = self.reason or 'two units of the same measure (a conversion): the numbers stay'
        # explicit number sentences (prompt, answer line with its boxes filled, answer)
        C = equations_of(filled_text(d))
        # structural relations: rounding, x 10 / 100 / 1,000, number-track steps; and plain sums / products
        struct, plain = [], []
        V = sorted(allv)
        for z in V:
            for x in V:
                if x == z or z == 0: continue
                for k in (10, 100, 1000):
                    if x * k == z: struct.append(('*', x, F(k), z))
                for p in (F(10), F(100), F(1000), F(1), Fraction(1, 10), Fraction(1, 100)):
                    if z % p or abs(x - z) >= p: continue
                    for how in ('n', 'u', 'd'):
                        if _round(x, p, how) == z: struct.append(('r' + how, x, p, z)); break
        steps = set()
        for node in ast.walk(P.node):
            if isinstance(node, (ast.List, ast.Tuple)):
                vals = []
                for e in node.elts:
                    if isinstance(e, ast.Constant) and isinstance(e.value, int) and not isinstance(e.value, bool): vals.append(F(e.value))
                    elif isinstance(e, ast.Constant) and isinstance(e.value, str) and re.fullmatch(r'\d[\d,]*', e.value): vals.append(_num_of(e.value))
                    else: vals.append(None)
                nums = [v for v in vals if v is not None]
                if len(nums) < 3 or len(set(nums)) < len(nums): continue
                for i in range(len(vals) - 1):
                    a_, b_ = vals[i], vals[i + 1]
                    if a_ is not None and b_ is not None and b_ > a_ and (b_ - a_ <= 10 or (b_ - a_) in POW10):
                        st = b_ - a_
                        struct.append(('+', a_, st, b_))
                        if st not in allv: steps.add(st)
        for run in re.findall(rf'(?:(?:{NUM_RE})\s*,\s*){{2,}}(?:{NUM_RE})', self.text):   # "0, 2, 4, 6" in the text
            vals = [_num_of(x) for x in re.findall(NUM_RE, run)]
            if len(vals) < 3 or len(set(vals)) < len(vals): continue
            st = vals[1] - vals[0]
            if st > 0 and all(vals[i + 1] - vals[i] == st for i in range(len(vals) - 1)):
                for i in range(len(vals) - 1): struct.append(('+', vals[i], st, vals[i + 1]))
                if st not in allv: steps.add(st)
        for i, x in enumerate(V):
            for y in V[i:]:
                for z in V:
                    if x + y == z and z not in (x, y): plain.append(('+', x, y, z))
                    if x > 1 and y > 1 and x * y == z: plain.append(('*', x, y, z))
                    if x < z < y and x + y == 2 * z: plain.append(('h', x, y, z))          # halfway between x and y
        # an answer worked out from three of the numbers (a volume l x w x h, a perimeter 2 x (l + w) or a + b + c)
        explained = {r[3] for r in plain} | {v for c in C for v in c[3]}
        for z in sorted((ans_only | (A & fixed)) - explained):
            src = sorted((T | S) - optv - {z} - {F(0), F(1)})
            hit = None
            for i, x in enumerate(src):
                for j, y in enumerate(src[i:], i):
                    if x + y > 0 and 2 * (x + y) == z and x != y: hit = ('eq', '2 * ({0} + {1})', (x, y), (z,)); break
                    for w in src[j:]:
                        if x * y * w == z and min(x, y, w) > 1: hit = ('eq', '{0} * {1} * {2}', (x, y, w), (z,)); break
                        if x + y + w == z: hit = ('eq', '{0} + {1} + {2}', (x, y, w), (z,)); break
                    if hit: break
                if hit: break
            if hit: C.append(hit)
        # which numbers may change: the ones the child reads (not answer options), and picture numbers tied to them
        data = (T | S) - optv
        given = (T - optv) | ans_only | {v for v in A if v in data}
        linked = set(given)
        for op, x, y, z in struct + plain:
            vs = {x, y, z} - steps
            if vs & (T | A) and (vs & data or op[0] == 'r'): linked |= vs & allv
        for c in C:
            linked |= (set(c[2]) | set(c[3])) & allv
        # a reading on a scale (a ruler, an axis): an answer that is one of a picture's evenly spaced labels is not
        # tied to anything that moves with the labels
        for node in ast.walk(P.node):
            if isinstance(node, (ast.List, ast.Tuple)):
                vals = [F(e.value) if isinstance(e.value, int) else _num_of(e.value) for e in node.elts
                        if isinstance(e, ast.Constant) and not isinstance(e.value, bool) and (isinstance(e.value, int) or (isinstance(e.value, str) and re.fullmatch(r'\d[\d,]*', e.value)))]
                if len(vals) >= 3 and len(set(vals)) == len(vals):
                    st = vals[1] - vals[0]
                    if st > 0 and all(vals[i + 1] - vals[i] == st for i in range(len(vals) - 1)) and set(vals) & (A - T):
                        fixed |= set(vals)
        opt_only = optv - data - {v for c in C for v in set(c[2]) | set(c[3])}
        cnt_svg = {}
        for s in self.slots:
            if s.region == 'svg': cnt_svg[s.val] = cnt_svg.get(s.val, 0) + 1
        has_data = any(s.dup for s in self.slots)
        for v in A & S - T:
            if has_data and not any(v in set(c[2]) | set(c[3]) for c in C): fixed.add(v); continue
            if cnt_svg.get(v, 0) > 1 and not any(v in set(c[2]) | set(c[3]) for c in C): fixed.add(v)
        tied_opts = {v for v in opt_only if any(v in (x, y, z) and ({x, y, z} - {v}) & (data - optv) for op, x, y, z in struct + plain)}
        content = (linked & allv) - fixed - (opt_only - tied_opts)
        self.content = content
        self.present_fixed = allv - content
        okv = content | (self.present_fixed & (T | A)) | steps | {F(0), F(1), Fraction(1, 10), Fraction(1, 100)} | POW10
        good = lambda r: {r[1], r[2], r[3]} & content and all(x in okv or x in allv for x in (r[1], r[2], r[3]))   # a picture number pins a changed one
        self.struct = [r for r in struct if {r[1], r[2], r[3]} & content and all(x in allv or x in okv for x in (r[1], r[2], r[3]))]
        svgish = (S - T) | ans_only
        self.plain = [r for r in plain if good(r) and (True or {r[1], r[2], r[3]} & svgish & content
                                                       or (r[3] in self.present_fixed and r[3] in (T | A) and {r[1], r[2]} <= content))]
        self.pairs = self.struct + self.plain
        self.C = [c for c in C if (set(c[2]) | set(c[3])) & content and all(v in okv or v in fixed for v in c[2] + c[3])]
        # derivation (fixpoint): equations first, then structure, then plain sums for picture / answer numbers
        known = set(self.present_fixed) | steps
        self.derive, self.free = {}, []
        todo = sorted(content)
        def find(v):
            for c in self.C:
                if c[0] == 'eq' and c[3][0] == v and all(o in known for o in c[2]) and _holds(c, {}): return ('e', c[2], c[1])
                if c[0] == 'rem' and v == c[3][0] and all(o in known for o in c[2]): return ('q', c[2][0], c[2][1])
                if c[0] == 'rem' and v == c[3][1] and all(o in known for o in c[2]) and c[3][0] in known: return ('m', c[2][0], c[2][1], c[3][0])
            for op, x, y, z in self.struct:
                if z == v and x in known and y in known and x != v and (x in content or y in content): return (op, x, y)
            for op, x, y, z in self.plain:
                if z == v and x in known and y in known and v not in (x, y) and (x in content or y in content): return (op, x, y)
            for op, x, y, z in self.plain + self.struct:      # a part from the whole and the other part (69 - 4 = 65)
                if op not in '+*' or z not in known or z == v: continue
                o = y if x == v else x if y == v else None
                if o is None or o not in known or o == v or not (z in content or o in content): continue
                return ('-' if op == '+' else '/', z, o)
            return None
        while todo:
            prog = True
            while prog:
                prog = False
                for v in list(todo):
                    rel = find(v)
                    if rel: self.derive[v] = rel; known.add(v); todo.remove(v); prog = True
            if not todo: break
            # stuck: a number the child reads (an operand of a sentence first) becomes free; never an answer-only number
            opnds = {o for c in self.C for o in c[2]}
            pick = (next((v for v in todo if v in T and v in opnds), None) or next((v for v in todo if v in T), None)
                    or next((v for v in todo if v not in ans_only), None))
            if pick is None:
                if self.reason is None: self.reason = f'answer number {_fmt(todo[0])} is not worked out from the problem'
                self.free += todo; break
            self.free.append(pick); known.add(pick); todo.remove(pick)
        anch = S | A | {o for c in self.C for o in c[2]} | {x for r in self.pairs if {r[3]} & A or {r[1], r[2]} & A for x in r[1:]}
        anch |= {x for r in plain if r[3] in A for x in (r[1], r[2])}
        loose = [v for v in self.free if v not in anch]
        if loose:                                  # "Circle the shapes with 4 sides": 4 is not drawn or worked with
            for v in loose: self.free.remove(v); self.content.discard(v); self.present_fixed.add(v)
            if not self.free and self.reason is None: self.reason = None
        self.order = sorted(content | (self.present_fixed & (T | A | S)) | {F(0), F(1)} | ({F(90), F(180), F(360)} if self.angle else set()))
        self.vmax = max(allv) if allv else F(0)
        self.truth = [_holds(c, {}) for c in self.C]
        self.parity = bool(re.search(r'\b(odd|even)\b', ctx, re.I))
        self.mods = []
        if re.search(r'divisib|multiple|factor|prime|composite|÷\s*\d+\s*\?|remainder|times.table|square number|cube number', ctx, re.I):
            self.mods = sorted({int(v) for v in allv if v.denominator == 1 and 2 <= v <= 12} | {2, 3, 5})
        exs = [c for c in self.C if c[0] == 'ex']
        self.exs = exs
        vis = sorted((content | self.present_fixed) & (T | A))
        ev = [_holds(c, {}) for c in exs]
        self.ex_eq = [(i, j) for i in range(len(exs)) for j in range(i + 1, len(exs)) if ev[i] is not None and ev[i] == ev[j]]
        self.ex_ne = [(i, j) for i in range(len(exs)) for j in range(i + 1, len(exs)) if ev[i] is not None and ev[j] is not None and ev[i] != ev[j]]
        self.ex_num = [(i, v) for i in range(len(exs)) for v in vis if ev[i] is not None and ev[i] == v]

    def _derive(self, m):
        for v in self._dorder:
            r = self.derive[v]
            if r[0] == 'e': m[v] = _expr_val(r[2], [m.get(o, o) for o in r[1]])
            elif r[0] == 'q': a, b = m.get(r[1], r[1]), m.get(r[2], r[2]); m[v] = a // b
            elif r[0] == 'm': a, b = m.get(r[1], r[1]), m.get(r[2], r[2]); m[v] = a - b * m.get(r[3], r[3])
            else: m[v] = _apply(r[0], m.get(r[1], r[1]), m.get(r[2], r[2]))

    def solve(self, seed, avoid=(), tries=1500):
        """a mapping {old value: new value} keeping every relation and the order, or None."""
        if self.reason or not self.free: return None
        rng = random.Random(seed)
        cands = {v: candidates(v, _digits(v)[1], rng) for v in self.free}
        if any(not c for c in cands.values()): return None
        self._dorder = [v for v in self.derive]
        avoid = [frozenset(a.items()) for a in avoid]
        free = list(self.free)
        import itertools
        total = 1
        for v in free: total *= len(cands[v])
        if total <= tries:
            combos = list(itertools.product(*[cands[v] for v in free])); rng.shuffle(combos)
        else:
            combos = (tuple(rng.choice(cands[v]) for v in free) for _ in range(tries))
        base = {v: v for v in self.present_fixed}
        for combo in combos:
            m = dict(base)
            m.update(zip(free, combo))
            try:
                self._derive(m)
            except Exception:
                continue
            try:
                if not self._ok(m): continue
            except (ZeroDivisionError, TypeError, ValueError):
                continue
            mm = {k: v for k, v in m.items() if k in self.content}
            if frozenset(mm.items()) in avoid: continue
            if all(k == v for k, v in mm.items()): continue
            return mm
        return None

    def _ok(self, m):
        for op, x, y, z in self.pairs:
            if _apply(op, m.get(x, x), m.get(y, y)) != m.get(z, z): return False
        for c, t in zip(self.C, self.truth):
            if c[0] in ('eq', 'rem') and _holds(c, m) != t: return False
            if c[0] in ('ex', 'fr'):
                v0, v1 = _holds(c, {}), _holds(c, m)
                if v0 is None or v1 is None: continue
                if v0 in self.content or v0 in self.present_fixed:
                    if v1 != m.get(v0, v0): return False
                if v1 <= 0 or (v0.denominator == 1 and v1.denominator != 1): return False
        vals = [m.get(v, v) for v in self.order]
        for a, b in zip(vals, vals[1:]):
            if not a < b: return False
        if self.exs:
            ev = [_holds(c, m) for c in self.exs]
            for i, j in self.ex_eq:
                if ev[i] != ev[j]: return False
            for i, j in self.ex_ne:
                if ev[i] == ev[j]: return False
            for i, v in self.ex_num:
                if ev[i] != m.get(v, v): return False
        if self.parity:
            for v in self.content:
                if v.denominator == 1 and m[v] % 2 != v % 2: return False
        for k in self.mods:
            for v in self.content:
                if v.denominator == 1 and v > 12 and (m[v] % k == 0) != (v % k == 0): return False
        if self.mods:
            for v in self.content:                  # prime stays prime, square stays square
                if v.denominator == 1 and (_prime(int(v)) != _prime(int(m[v])) or _square(int(v)) != _square(int(m[v]))): return False
        for v in self.content:
            n = m[v]
            if n <= 0: return False
            if _digits(n) != _digits(v): return False
            if v.denominator == 1 and n.denominator != 1: return False
            if self.frac_sets and v in self.frac_sets and n not in self.frac_sets: return False
            if self.gn <= 0 and v <= 20 and n > 20: return False
            if self.gn <= 0 and n > self.vmax: return False        # PK and K: never past the problem's own biggest number
            if v <= 10 and n > 10: return False
            if self.gn <= 1 and v <= 20 and n > 20: return False
            if self.gn == 1 and v <= 120 and n > 120: return False       # Grade 1 counts to 120 (1.NBT.A.1)
        ints = [v for v in self.order if v >= 10 and v.denominator == 1 and v in self.content or (v >= 10 and v.denominator == 1 and v in self.present_fixed)]
        for i, x in enumerate(ints):                    # every column keeps its exchange: digit order and digit sums >= 10
            for y in ints[i + 1:]:
                if x not in self.content and y not in self.content: continue
                nx, ny = int(m.get(x, x)), int(m.get(y, y))
                ox, oy = int(x), int(y)
                for k in range(max(len(str(ox)), len(str(oy)))):
                    a0, b0 = ox // 10 ** k % 10, oy // 10 ** k % 10
                    a1, b1 = nx // 10 ** k % 10, ny // 10 ** k % 10
                    if (a0 > b0) != (a1 > b1) or (a0 == b0) != (a1 == b1) or (a0 + b0 >= 10) != (a1 + b1 >= 10): return False
        smalls = [v for v in self.order if 1 < v < 10 and v.denominator == 1]
        bigs = [v for v in self.order if v >= 10 and v.denominator == 1]
        for y in smalls:
            ny = m.get(y, y)
            for x in bigs:
                if x not in self.content and y not in self.content: continue
                nx = m.get(x, x)
                o0, o1 = x % 10, nx % 10
                if (y > o0) != (ny > o1) or (y + o0 >= 10) != (ny + o1 >= 10) or (y == o0) != (ny == o1): return False
        for s in self.slots:
            if s.val not in self.content: continue
            n = m[s.val]
            if s.minute and n >= 60: return False
            if s.clock and s.kind == 'num' and s.val <= 12 and n > 12: return False
        return True


def _fmt(v, like=None):
    """a value written like the original token (thousands commas, decimal places, leading zeros)."""
    places = 0
    if like and '.' in like: places = len(like.split('.')[1])
    d = Decimal(v.numerator) / Decimal(v.denominator)
    if places:
        s = f'{d:.{places}f}'
    else:
        s = str(int(d)) if v.denominator == 1 else format(d.normalize(), 'f')
    if like and ',' in like:
        ip, _, fp = s.partition('.')
        s = f'{int(ip):,}' + ('.' + fp if fp else '')
    if like and re.fullmatch(r'0\d+', like.split('.')[0]):
        s = s.zfill(len(like.split('.')[0]))
    return s


def apply_map(node, mapping):
    """a copy of the problem node with every slot whose value is in mapping rewritten."""
    nn = copy.deepcopy(node)
    sl = slots_of(nn)
    by_str = {}
    for s in sl:
        if s.val not in mapping: continue
        if s.kind == 'num':
            nv = mapping[s.val]
            s.node.value = int(nv) if isinstance(s.node.value, int) else float(Decimal(nv.numerator) / Decimal(nv.denominator))
        else:
            by_str.setdefault(id(s.node), (s.node, []))[1].append(s)
    for node_, ss in by_str.values():
        v = node_.value
        for s in sorted(ss, key=lambda s: -s.start):
            v = v[:s.start] + _fmt(mapping[s.val], s.tok) + v[s.end:]
        node_.value = v
    return nn


def reorder_choices(node, seed):
    """a copy with the first choices([...]) list of strings in a new order (no-number problems)."""
    nn = copy.deepcopy(node)
    for c in ast.walk(nn):
        if isinstance(c, ast.Call) and _fn_name(c) == 'choices' and c.args and isinstance(c.args[0], (ast.List, ast.Tuple)):
            el = c.args[0].elts
            if len(el) >= 2 and all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in el):
                rng = random.Random(seed)
                for _ in range(10):
                    new = el[:]; rng.shuffle(new)
                    if [e.value for e in new] != [e.value for e in el]: break
                c.args[0].elts = new
                return nn, True
    return nn, False


def evaluate(P, node):
    """the problem dict from a (changed) node, evaluated in the lesson's own module (its own picture helpers)."""
    import svg as _svg
    M = sys.modules[P.mod]
    ns = dict(vars(M)); ns.setdefault('svg', _svg)
    expr = ast.Expression(body=node)
    ast.fix_missing_locations(expr)
    d = eval(compile(expr, f'<{P.mod} {P.kind}[{P.idx}]>', 'eval'), ns)
    try:
        import check_arrows as _ca, unclip as _uc
        w = [d]; _ca.fix_strings(w); _uc.fix_strings(w); d = w[0]
    except Exception:
        pass
    return d


# ------------------------------------------------------------------ independent checks on the visible text
EQ = re.compile(r'((?:\d[\d,]*(?:\.\d+)?\s*[+\-−×x÷]\s*)+\d[\d,]*(?:\.\d+)?)\s*=\s*(\d[\d,]*(?:\.\d+)?)(?![\d.,]*\s*[+\-−×÷])')


def visible_text(d):
    t = ' '.join(str(d.get(k, '') or '') for k in ('prompt', 'work', 'a'))
    t = re.sub(r'<svg\b.*?</svg>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return H.unescape(t).replace(' ', ' ').replace('\xa0', ' ')


Q_TERM = r'(?:\d+\s+\d+/\d+|\d+/\d+|\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)'
Q_EXPR = rf'{Q_TERM}(?:\s*[+\-−×÷]\s*{Q_TERM})*'
Q_CHAIN = re.compile(rf'(?<![\d.,/])({Q_EXPR})((?:\s*=\s*{Q_EXPR})+)(?![\d.,/])')


def _qval(e):
    """the value of a plain expression with fractions and mixed numbers ('1/5 + 1/5', '4 1/2', '2,300 − 1.5')."""
    toks = re.findall(rf'{Q_TERM}|[+\-−×÷]', e)
    vals, ops = [], []
    for t in toks:
        if t in '+-−×÷': ops.append(t); continue
        t = t.replace(',', '')
        m = re.fullmatch(r'(\d+)\s+(\d+)/(\d+)', t)
        if m: v = Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
        elif '/' in t:
            n, d_ = t.split('/'); v = Fraction(int(n), int(d_)) if int(d_) else None
        else: v = Fraction(Decimal(t))
        if v is None: return None
        vals.append(v)
    if len(vals) != len(ops) + 1: return None
    # × and ÷ first
    i = 0
    while i < len(ops):
        if ops[i] in '×÷':
            if ops[i] == '÷' and vals[i + 1] == 0: return None
            vals[i] = vals[i] * vals[i + 1] if ops[i] == '×' else vals[i] / vals[i + 1]
            del vals[i + 1]; del ops[i]
        else: i += 1
    v = vals[0]
    for o, x in zip(ops, vals[1:]): v = v + x if o == '+' else v - x
    return v


def value_tokens(text):
    """the values of every number token in a text, fractions and mixed numbers as one value ('1 3/4' -> 7/4)."""
    out = []
    for m in re.finditer(r'(?<![\d.,/])(?:\d+\s+\d+/\d+|\d+/\d+|\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(?![\d.,/])', text):
        v = _qval(m.group(0))
        if v is not None: out.append(v)
    return out


def equations(text):
    """[(sentence, true?)] for every number sentence 'a op b = c (= d ...)' in the text, fractions and mixed numbers
    included; the independent check: a true sentence must stay true, a false one (True or False item) false."""
    out = []
    t = text.replace(' ', ' ').replace('\xa0', ' ')
    for m in Q_CHAIN.finditer(t):
        parts = [m.group(1)] + re.split(r'\s*=\s*', m.group(2).strip())[1:]
        vals = [_qval(x) for x in parts]
        if any(v is None for v in vals): continue
        if not any(re.search(r'[+\-−×÷]', x) for x in parts) and not any('/' in x for x in parts): continue
        out.append((m.group(0).strip(), all(v == vals[0] for v in vals)))
    return out


def visible_numbers(d):
    return sorted(m.group(0) for m in TOK.finditer(visible_text(d)))


def svg_numbers(d):
    s = str(d.get('svg') or '') + ''.join(re.findall(r'<svg\b.*?</svg>', str(d.get('work') or ''), flags=re.S))
    return sorted(re.findall(r'>\s*(\d[\d,.]*)\s*<', s))


MODEL_BOX_KW = {'boxes', 'box', 'blank', 'blanks', 'ask'}


def model_boxes(node, orig):
    """(node, True) with the picture's own answer boxes turned off when the problem also has an answer box below
    (curriculum lead: keep only the box below; the picture's boxes become part of the model)."""
    if '<span class="box' not in str(orig.get('work') or ''): return node, False
    nn = copy.deepcopy(node)
    hit = False
    for k in nn.keywords:
        if k.arg != 'svg': continue
        for c in ast.walk(k.value):
            if not isinstance(c, ast.Call): continue
            keep = []
            for kw in c.keywords:
                if kw.arg in ('arrows', 'jumps') and isinstance(kw.value, (ast.List, ast.Tuple)):
                    for e in kw.value.elts:          # (value, None) = a box to write in: the arrow only / the jump's size
                        if isinstance(e, ast.Tuple) and e.elts and isinstance(e.elts[-1], ast.Constant) and e.elts[-1].value is None:
                            if kw.arg == 'arrows': e.elts[-1] = ast.Constant(''); hit = True
                            elif len(e.elts) == 3 and all(isinstance(x, ast.Constant) and isinstance(x.value, (int, float)) for x in e.elts[:2]):
                                d_ = e.elts[1].value - e.elts[0].value
                                e.elts[-1] = ast.Constant(('+' if d_ >= 0 else '−') + f'{abs(d_):g}'); hit = True
                    keep.append(kw); continue
                if kw.arg == 'boxes' and isinstance(kw.value, (ast.List, ast.Tuple)) and kw.value.elts:
                    kw.value = ast.Tuple(elts=[], ctx=ast.Load()); hit = True; keep.append(kw); continue
                if kw.arg in MODEL_BOX_KW and isinstance(kw.value, ast.Constant) and kw.value.value is True:
                    kw.value = ast.Constant(False); hit = True
                elif kw.arg == 'ans' and isinstance(kw.value, ast.Constant) and kw.value.value == 'blank':
                    hit = True; continue
                keep.append(kw)
            c.keywords = keep
    return (nn, True) if hit else (node, False)
def _fact_check(d):
    """a fact the new numbers must still respect (found when the printed tests were checked): the value of a digit,
    a real clock time. None when fine, else why."""
    t = H.unescape(re.sub(r'<[^>]+>', ' ', ' '.join(str(d.get(k) or '') for k in ('prompt', 'work', 'a'))))
    for m in re.finditer(r'value of the (\d) in ([\d,]+(?:\.\d+)?)', t):
        dg, num = m.group(1), m.group(2).replace(',', '')
        whole, _, dec = num.partition('.')
        pos = [i for i, c in enumerate(whole) if c == dg]
        if len(pos) != 1 or '.' in num: continue
        val = int(dg) * 10 ** (len(whole) - 1 - pos[0])
        ans = re.sub(r'[,\s]', '', main_answer(d.get('a')))
        if not re.fullmatch(r'\d+', ans) or int(ans) != val: return f'the value of the {dg} in {m.group(2)} is {val:,}'
    for m in re.finditer(r'(?<![\d.,])(\d{1,2}):(\d{2})(?!\d)', t):
        if int(m.group(1)) > 23 or int(m.group(2)) > 59: return f'{m.group(0)} is not a time'
    return None


def _checked(P, orig, node, mapping):
    """(item dict, None) or (None, why) for one changed node."""
    node2, mb = model_boxes(node, orig)
    try:
        d = evaluate(P, node2)
        if mb:
            d0 = evaluate(P, node)          # the picture with its own boxes: turning them off must not print an answer
            new = set(svg_numbers(d)) - set(svg_numbers(d0))
            ans_nums = set(re.findall(r'\d[\d,.]*', re.sub(r'<[^>]+>', ' ', str(d.get('a') or ''))))
            if new & ans_nums: d = d0
            else: d = dict(d, model_boxes=True)
    except Exception:
        mb = False
        try:
            d = evaluate(P, node)
        except Exception as e:
            return None, f'picture helper failed: {type(e).__name__}: {e}'
    if not isinstance(d, dict): return None, 'not a problem dict'
    v0, v1 = value_tokens(filled_text(orig)), value_tokens(filled_text(d))
    if mapping and len(v0) != len(v1): return None, 'the number of numbers changed'
    if mapping:
        for i in range(len(v0)):
            for j in range(i + 1, len(v0)):
                if (v0[i] == v0[j]) != (v1[i] == v1[j]) or (v0[i] < v0[j]) != (v1[i] < v1[j]) and mapping == {}:
                    return None, 'two numbers that were equal (or not) changed: a fraction, mixed number or decimal no longer matches'
                if (v0[i] == v0[j]) != (v1[i] == v1[j]):
                    return None, 'two numbers that were equal (or not) changed'
    bad = _fact_check(d)
    if bad and mapping: return None, bad
    e0 = equations(filled_text(orig)); e1 = equations(filled_text(d))
    if [t for _x, t in e0] != [t for _x, t in e1]:
        return None, f'a number sentence changed truth: {e0} -> {e1}'
    if mapping:
        if visible_numbers(d) == visible_numbers(orig) and svg_numbers(d) == svg_numbers(orig):
            return None, 'nothing visible changed'
        so, sn = svg_numbers(orig), svg_numbers(d)
        for k, v in mapping.items():
            t0, t1 = _fmt(k), _fmt(v)
            if k != v and so.count(t0) and sn.count(t0) >= so.count(t0) and t1 not in sn and t1 not in so:
                return None, f'the picture still shows {t0} (it is drawn once, not from the numbers)'
        a0 = str(orig.get('a', ''))
        if re.search(r'\b[A-Za-z]+, [A-Za-z]+, [A-Za-z]+\b', re.sub(r'<[^>]+>', '', a0)):
            return None, 'the answer is a list of words (a pattern or a sort): its length depends on the picture'
        if a0 == str(d.get('a', '')) and not re.fullmatch(r'[\s<>=·,;.]*', re.sub(r'<[^>]+>', '', a0)):
            return None, 'the answer does not change with the numbers (it depends on the picture)'
    return d, None


# Problems whose new numbers passed the checks above but were wrong when the printed tests were checked by eye
# (assessment check, 28 Nov): a fact in the words was changed ("1 inch is about 2.5 cm", "half a million", "4 weeks",
# a 24-hour time, an angle's class), a number in the key's working was not recomputed, or the picture keeps
# numbers the helper draws on its own (jumps, bar parts, fraction parts, coins). These are used as the lesson has them.
KEEP_AS_LESSON = {
    ('K_Make_equal_groups_grouping', 'Exit ticket 2'): 'the words said 50, 40 or 60 counters, the picture still shows 30',
    ('G5_Fraction_line_plots', 'You Do 7'): 'all 8 cups, but 6 Xs, on a line cut into fifths',
    ('G2_Collect_and_represent_data', 'You Do 3'): 'the blue row ran out of the table',
    ('G4_Round_to_check_answers', 'You Do 5'): 'always 6,811 + 1,2_5 with only the wrong total changed',
    ('G1_Describe_movement', 'You Do 2'): 'the star moved below the grid, off the squares (keyed 4 or 5, the grid shows 3)',
    ('G1_Describe_movement', 'You Do 6'): 'the counter moved below the grid, so the squares up could not be counted',
    ('G1_Interpret_pictograms_1_1', 'You Do 6'): 'the number sentence changed (4 − 1, 7 − 1) but the picture graph still shows 6 yellow and 1 green',
    ('G2_Metres_centimetres_and_millimetres', 'Exit ticket 1'): "the key's working said 1 m = 140 cm",
    ('G2_Compare_lengths', 'Exit ticket 2'): '70 mm and 7 cm were both in the list (equal lengths to order)',
    ('G2_Add_and_subtract_on_a_number_line', 'You Do 1'): 'the picture keeps its own number of +10 jumps (2 jumps for + 30)',
    ('G2_Compare_units_inches_feet_yards_cm', 'You Do 4'): '3 inches keyed as about 9 cm (the rulers show about 7.6 cm)',
    ('G2_Pounds_and_pence', 'Exit ticket 2'): 'coins became 45 dh and 4 x 45 dh = 1 riyal',
    ('G3_Years_months_weeks_and_days', 'You Do 3'): "'a month is always 4 weeks' became 3 weeks, and the key said 3 weeks = 28 days",
    ('G3_Convert_from_the_24_hour_clock', 'You Do 4'): 'the 24-hour time became 40:50',
    ('G3_Understand_the_whole', 'You Do 1'): 'the key kept 1/6 while the picture has 4 or 8 parts',
    ('G3_Partition_shapes_into_equal_areas', 'You Do 1'): 'the key kept 1/6 while the picture has 4 or 8 parts',
    ('G4_Round_to_check_answers', 'Exit ticket 1'): "'the actual answer' was not the sum of the new numbers",
    ('G4_Inverse_operations_add_sub', 'Exit ticket 2'): 'the new part label does not fit its bar (clipped)',
    ('G4_Find_missing_numbers', 'You Do 1'): "the picture's 56 - 1 step no longer matched the new numbers",
    ('G4_Convert_between_metric_and_imperial_units', 'Exit ticket 1'): "'1 inch is about 2.5 cm' became 3.5 or 5.5 cm",
    ('G4_Measurement_word_problems', 'You Do 2'): 'the bar keeps 4 boxes while the words say 6 or 2 apples',
    ('G4_Convert_improper_fractions_to_mixed_numbers', 'You Do 1'): 'the words, the picture and the key used different denominators',
    ('G4_Multiply_a_unit_fraction_by_an_integer', 'You Do 2'): 'the key kept the denominator 7 while the bar has 8 parts',
    ('G4_Multiply_a_mixed_number_by_an_integer', 'You Do 1'): 'the picture kept 1 1/4 or 1 1/8 while the words say 1 1/6',
    ('G4_Find_the_whole', 'You Do 1'): "the bar's parts do not match the fraction in the words",
    ('G4_Multiplicative_comparison_times_as_many', 'You Do 2'): 'the key said 50 = 3 x 6',
    ('G4_Classify_angles', 'You Do 3'): 'angles became 320 degrees (keyed obtuse) and 500 degrees',
    ('G4_Perimeter_of_rectangles', 'You Do 2'): 'a 7 cm square keyed with perimeter 21 cm',
    ('G4_Numbers_to_1000000', 'Exit ticket 1'): "the number lost its 4 ('the value of the 4 in 215,812')",
    ('G4_Estimate_capacity', 'You Do 4'): "'a quarter full, 240 mL' keyed 1,600 mL = 1 L; the water level did not change",
    ('G4_Angles_are_additive', 'You Do 1'): 'the 10 degree label sits on the rays',
    ('G5_Numbers_to_1000000', 'Exit ticket 1'): 'the key changed but the number did not (the value of the 4 in 472,692 keyed 200,000)',
    ('G5_Numbers_to_10000000', 'Exit ticket 2'): 'the key changed but the number did not',
    ('G5_Read_and_write_numbers_to_10000000', 'Exit ticket 1'): "'half a million' keyed 600,000",
    ('G5_Place_value_within_1', 'You Do 5'): "the key's working said 0.703 has 4 thousandths",
    ('G5_Round_decimals', 'You Do 1'): '6.3 keyed as 5; the halfway mark not at the half',
    ('G5_Compare_and_order_numerator', 'Exit ticket 2'): '3 fractions to order but 2 or 5 answer boxes',
    ('G5_Add_and_subtract_any_two_fractions', 'You Do 3'): 'the words, the picture and the key used different fractions',
    ('G5_Add_mixed_numbers', 'You Do 3'): '1 1/2 + 2 1/4 keyed 5 5/4; the right sum not among the choices',
    ('G5_Mixed_questions_with_fractions', 'Exit ticket 2'): '3/3 + 3/3 x 4 keyed 3 3/3',
    ('G5_Divide_any_fraction_by_an_integer', 'Exit ticket 1'): '5/5 divided by 3',
    ('G5_Divide_a_fraction_by_an_integer', 'You Do 1'): '5/7 shared between 3 keyed 3/5',
    ('G5_Area_rectangle_fractional_sides', 'You Do 2'): 'the key 3/9 is not shown by the picture',
    ('G5_Fraction_of_an_amount_find_the_whole', 'Exit ticket 1'): 'the words say 1/3 while the bar has 4 or 5 parts',
    ('G5_The_mean', 'You Do 1'): 'the mean of the new bars is not a whole number (keyed 6)',
    ('G5_Line_graphs', 'You Do 4'): "the key's working reads the wrong points of the graph",
    ('G5_The_first_quadrant', 'You Do 3'): 'the points lost their letters D and E',
    ('G4_Multiplicative_comparison_times_as_many', 'Exit ticket 1'): 'the words said 40 = 8 x 3',
    ('G4_Numbers_to_1000000', 'You Do 6'): 'the chart and the key no longer agree (304,521 + 200,000 keyed 204,521)',
    ('G5_Round_decimals', 'You Do 2'): 'the number line ends became 3.6 and 5.7',
    ('G4_Estimate_capacity', 'Exit ticket 1'): "the key's working said 1,400 mL (1 L)",
    # 13 Dec: rounding riyals and dirhams is not a relation the number changer keeps (QR 5 and 90 dh keyed QR 9)
    ('G3_Estimate_with_money', 'You Do 1'): 'rounding QR and dh to the nearest riyal: new numbers broke the key',
    ('G3_Estimate_with_money', 'You Do 2'): 'rounding QR and dh to the nearest riyal: QR 5 and 90 dh keyed QR 9',
    ('G3_Estimate_with_money', 'You Do 5'): "'QR 4 and 70 dh is halfway' (only 50 dh is halfway)",
    ('G3_Estimate_with_money', 'Exit ticket 1'): 'rounding QR and dh to the nearest riyal: new numbers broke the key',
}


def _cubes_example(d):
    """G4 Cubic centimetres "Draw a solid with a volume of N unit cubes": the key's example is built from 4 by 2 layers of
    the new N (the number changer kept "a 4 by 2 layer and 3 cubes on top", which is 11, for 21 and 31: audit 13 Dec)."""
    m = re.search(r'volume of (\d+) unit cubes', str(d.get('prompt', '')))
    if not m: return d
    n = int(m.group(1)); q, r = divmod(n, 8)
    lay = 'a 4 by 2 layer' if q == 1 else f'{q} layers of 4 by 2'
    ex = lay + (f' and {r} cube{"s" if r != 1 else ""} on top' if r else '')
    return dict(d, a=f'Any solid of {n} cubes, e.g. {ex}.')


def _plates_for_groups(d):
    """G1 Make equal groups "Draw 2 equal groups of 6": the empty plates are drawn from a list, so the number changer
    made "Draw 3 equal groups of 7" over 2 plates (audit 13 Dec, G2 OA Q3). The plates and the key follow the new numbers."""
    m = re.search(r'Draw (\d+) equal groups of (\d+)', str(d.get('prompt', '')))
    if not m: return d
    g, n = int(m.group(1)), int(m.group(2))
    plates = getattr(sys.modules.get('defs.g1_make_equal_groups'), 'plates', None)
    if plates is None: return d
    return dict(d, svg=plates([0] * g, empty=True), a=f'{g} plates with {n} counters on each')


def _tens_ones_words(d):
    """G1 Compare objects exit 1: base ten blocks of 53 and 47 over the words "5 tens 3 ones _ 4 tens 7 ones". The number
    changer redrew the blocks (33, 27) but kept the words (audit 13 Dec, placement and step check G1 Q1): the words
    follow the numbers of the key."""
    nums = re.findall(r'\d+', str(d.get('a', '')))
    it = iter(nums)
    def one(m):
        v = next(it, None)
        if v is None: return m.group(0)
        t, o = int(v) // 10, int(v) % 10
        return f'{t} ten{"s" if t != 1 else ""} {o} one{"s" if o != 1 else ""}'
    return dict(d, work=re.sub(r'\d+ tens \d+ ones', one, str(d.get('work', ''))))


def _jump_line(d):
    """G2 Add and subtract on a number line "Find 86 − 34. Draw the jumps back.": the line was drawn 60 to 90 in the
    lesson, so the answer 52 was off it (re-audit 13 Dec, G2 MD exam Q4). The line runs from the ten below the smaller
    of the start and the answer to the ten above the larger, with the dot on the start."""
    m = re.search(r'Find (\d+) ([+−-]) (\d+)', str(d.get('prompt', '')))
    mod = sys.modules.get('defs.g2_add_subtract_number_line')
    if not m or mod is None: return d
    x, y = int(m.group(1)), int(m.group(3)); z = x + y if m.group(2) == '+' else x - y
    lo, hi = min(x, z) // 10 * 10, -(-max(x, z) // 10) * 10
    if hi - lo < 30: hi = lo + 30
    if x == hi: hi += 10
    return dict(d, svg=mod.half_line(lo, hi, x))


def _arrow_boxes(d):
    """G2 Number line to 100 "What numbers are the arrows pointing to?": the only box was "Each interval is worth", so
    the 3 numbers the question asks for had nowhere to go (re-audit 13 Dec, CPV placement G2 Q12). A box for each arrow
    comes first, in the order of the key, then the interval box."""
    if not str(d.get('prompt', '')).startswith('What numbers are the arrows pointing to'): return d
    nl = sys.modules.get('defs._g2_numberline'); L = sys.modules.get('lessons')
    if nl is None or L is None or 'Each interval is worth' not in str(d.get('work', '')): return d
    if str(d.get('work', '')).count(L.BOX) != 1: return d
    return dict(d, work=nl.frame(f'The arrows point to {L.BOX}, {L.BOX} and {L.BOX}.') + d['work'])


# the key (or picture) of a problem that the number changer cannot follow: rebuilt from the new numbers
ANSWER_FIX = {
    ('G4_Cubic_centimetres', 'Exit ticket 2'): _cubes_example,
    ('G1_Make_equal_groups', 'Exit ticket 2'): _plates_for_groups,
    ('G1_Compare_objects', 'Exit ticket 1'): _tens_ones_words,
    **{('G2_Number_line_to_100', f'You Do {k}'): _arrow_boxes for k in range(1, 13)},
    **{('G2_Number_line_to_100', f'Exit ticket {k}'): _arrow_boxes for k in (1, 2)},
    **{('G2_Add_and_subtract_on_a_number_line', lab): _jump_line for lab in
       ['Exit ticket 1', 'Exit ticket 2'] + [f'You Do {k}' for k in range(1, 13)] + [f'We Do {k}' for k in range(1, 6)]},
}


def _item_fix(P, d):
    """the fixes every test item of a lesson problem gets: ANSWER_FIX, and a bare calculation with no words a prompt
    of its own (G1 Add three 1-digit numbers exit 1 printed "8 + 5 + 2 =" under an empty prompt: audit 13 Dec)."""
    fx = ANSWER_FIX.get((P.L.get('id'), P.label))
    if fx: d = fx(d)
    if d.get('calc') and not re.sub(r'<[^>]+>|\s', '', str(d.get('prompt') or '')):
        d = dict(d, prompt='Work it out.')
    return d


def variant(P, grade, strand, title, form_seed, avoid=()):
    """(item dict, info) for one form of a problem, or (None, reason). info['how'] is 'numbers' (new numbers) or
    'as the lesson' (no number could be changed safely: the lesson problem as it is; info['why'] says why)."""
    if isinstance(P, MadeProb):
        d, key = P.new(form_seed, list(avoid))
        if d is None: return None, 'no new numbers left'
        return d, dict(mapping=key, how='numbers', derived=0, free=2, relations=1, equations=len(equations(filled_text(d))))
    plan = Plan(P, grade, strand, title)
    orig = P.orig
    if not orig: return None, 'no lesson item'
    info = dict(mapping=None, how='numbers', derived=len(plan.derive), free=len(plan.free), relations=len(plan.pairs) + len(plan.C))
    tried = list(avoid)
    why = plan.reason or ('no number to change' if not plan.content else None)
    keep = KEEP_AS_LESSON.get((P.L.get('id'), P.label))
    for k in range(0 if keep else 4):
        mapping = plan.solve(form_seed + 7919 * k, avoid=tried)
        if mapping is None:
            why = why or 'no new numbers keep every relation of the problem'
            break
        d, why2 = _checked(P, orig, apply_map(P.node, mapping), mapping)
        if d is not None:
            d = _item_fix(P, d)
            info.update(mapping=mapping, equations=len(equations(filled_text(d))))
            return d, info
        why = why2; tried.append(mapping)
    # the lesson problem as it is (choices reordered when the answer names no position)
    if POS_WORDS.search(str(orig.get('a', ''))): node, moved = copy.deepcopy(P.node), False
    else: node, moved = reorder_choices(P.node, form_seed)
    d, why2 = _checked(P, orig, node, {})
    if d is None: return None, why2
    d = _item_fix(P, d)
    info.update(how='as the lesson' + (' (choices in a new order)' if moved else ''), mapping={}, why=keep or why,
                equations=len(equations(filled_text(d))))
    return d, info


def main_answer(a):
    """the answer without the worked explanation: '3. 5 − 2 = 3' -> '3'; '2 (in the middle)' -> '2'."""
    a = H.unescape(re.sub(r'<[^>]+>', '', str(a or ''))).strip()
    a = re.split(r'\s+\(|(?<=[\w)])\.\s+(?=[A-Z0-9(])|\s+[·—]\s+', a)[0].strip()
    return a.rstrip('.').strip()
