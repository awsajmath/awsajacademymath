"""Algebra and Ratio bank (warmups-all; contract: bank/__init__.py). Owner: the algebra strand.

Lesson skills follow the lessons' own Check, I do, You do and Exit questions (lessons/_kit/defs/g4_follow_rule_*,
g5_order_of_operations, g5_substitution, g5_recipes, ...): the same question styles, number sizes, objects and words,
with our own numbers and drawings (algebra_pics.py). Question types are adapted, never copied, from White Rose
Flashback and Corbett 5-a-day styles.

Review domains (long-term recall on other strands' papers):
  patterns     PK and up: a repeating shape pattern (AB, ABB, ABC, AABB), what comes next
  missing      G1 and up: a missing number in an addition or subtraction sentence (7 + ? = 12)
  sequences    G3 and up: what comes next in a count, or follow a rule
  expressions  G4 and up: a missing factor, a multiplicative comparison, order of operations

Levels: Support = smaller numbers and a picture that shows the numbers; Core = the grade's numbers, a picture only
where the question needs it (a table, a bar model, a grid).
Every item carries `calc` (what the answer is worked from) and `steps` (one idea per step, the last one the answer).
solve() works the answer out again from calc with its own code, and counts the picture where it shows the numbers.
"""
import ast
import re
from fractions import Fraction

from .. import items as I
from . import algebra_pics as P

SKILLS = {
    'rule': 'follow a rule (add, subtract, multiply) to find a term of a number pattern',
    'brackets': 'work out an expression with ( ), [ ] and { } from the inside out',
    'orderops': 'order of operations: × and ÷ before + and −',
    'writeexpr': 'match words to a numerical expression; compare an expression with parentheses',
    'pairs': 'pairs of values for a + b = n or a × b = n',
    'formeq': 'pick the equation for a bar model, cubes and counters, or a think-of-a-number story',
    'formexpr': 'pick the expression for a story or for cubes and counters; simplify',
    'formula': 'use a formula (l = 8s, c = 9h + 3, A = lw)',
    'solve1': 'solve a 1-step equation',
    'solve2': 'solve a 2-step equation',
    'twounk': 'two unknowns: a sum and a difference, or a sum and double',
    'subst': 'substitute a value into an expression',
    'twoseq': 'two sequences from two rules: a missing term, or how many times as large',
    'ratiosym': 'write a ratio with the ratio symbol (order matters)',
    'ratiolang': 'for every ..., there are ...',
    'ratiofrac': 'ratio to fraction and fraction to ratio',
    'ratioprob': 'ratio problems: scale a ratio, or share a total',
    'recipe': 'scale a recipe up or down; the most a recipe can make',
    'proportion': 'unit cost and best buy style proportion problems in QR',
    'scaledraw': 'scale drawings on squared grids',
    'scalefactor': 'enlarge by a scale factor; find the scale factor',
    'powers': 'square and cube numbers',
}
REVIEW = {'patterns': 'PK', 'missing': 'G1', 'sequences': 'G3', 'expressions': 'G4'}
DOMAIN_NAME = {'patterns': 'Patterns', 'missing': 'Missing numbers', 'sequences': 'Number patterns',
               'expressions': 'Expressions'}

G = I.G_ORDER
_TITLE = [(r'given rule|number pattern|growing shape', 'rule'), (r'parenthes|brackets|braces', 'brackets'),
          (r'order of operations', 'orderops'), (r'numerical expression|words to expression', 'writeexpr'),
          (r'pairs of values', 'pairs'), (r'form equation', 'formeq'), (r'form expression', 'formexpr'),
          (r'formula', 'formula'), (r'1-step equation|one-step equation', 'solve1'),
          (r'2-step equation|two-step equation', 'solve2'), (r'two unknowns', 'twounk'), (r'substitution', 'subst'),
          (r'two sequences|two different rules', 'twoseq'), (r'ratio symbol', 'ratiosym'),
          (r'ratio language', 'ratiolang'), (r'ratio and fraction', 'ratiofrac'), (r'ratio problem', 'ratioprob'),
          (r'recipe', 'recipe'), (r'proportion', 'proportion'), (r'scale drawing', 'scaledraw'),
          (r'scale factor', 'scalefactor'), (r'square number|cube number|squared|cubed', 'powers'),
          (r'\bratio', 'ratiosym'), (r'equation', 'solve1'), (r'express', 'formexpr'), (r'sequence|pattern', 'rule')]


def skill_of(title, grade):
    t = title.lower()
    for pat, sk in _TITLE:
        if re.search(pat, t): return sk
    raise NotImplementedError(f'algebra: no skill for "{title}"')


# ---------------------------------------------------------------- item helpers
def S(text, change=''):
    return {'text': text, 'change': change}


def n_(v):
    """A number as printed: 1,200; 8.04 (money with cents kept); 7."""
    if isinstance(v, Fraction):
        if v.denominator == 1: v = int(v)
        else: return f'{float(v):.2f}'
    if isinstance(v, float):
        if v == int(v): v = int(v)
        else: return f'{v:.2f}'
    return f'{v:,}'


def spoken(s):
    s = re.sub(r'(\d)([a-z])\b', r'\1 \2', s)
    for a, b in (('×', ' times '), ('÷', ' divided by '), ('+', ' plus '), ('−', ' minus '), ('=', ' equals '),
                 ('?', ' what '), (' : ', ' to '), ('(', ' bracket '), (')', ' close parenthesis '), ('[', ' bracket '),
                 (']', ' close parenthesis '), ('{', ' brace '), ('}', ' close brace ')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def mk(skill, grade, level, prompt, answer, picture='', calc=None, steps=(), mistakes='', say='', stuck='', ell='',
       tier2='', read=None):
    it = I.item(skill, grade, level, prompt, answer, picture, focus=bool(picture), read=read or spoken(prompt),
                mistakes=mistakes, say=say, stuck=stuck, calc=calc or {})
    it['teacher']['ell'] = ell or 'Point to each number as you read it. Accept pointing or one word.'
    it['teacher']['tier2'] = tier2 or 'Build it with cubes or counters first, then write the number.'
    it['steps'] = [S(*s) if isinstance(s, tuple) else s for s in steps]
    if picture: it['min_h_mm'] = min_h_mm(picture)
    return it


def min_h_mm(pic):
    """The smallest print height (mm) at which the picture's smallest label is 3.5 mm tall (and an unlabelled token,
    taken as 24 units across, is 4 mm): viewBox height x 3.5 / smallest font size."""
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', pic)
    h = float(m.group(1)) if m else 100.0
    fs = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', pic)]
    if fs: return max(15, round(h * 3.5 / min(fs)))
    return max(15, round(h * 4 / 24))


def dig(v, unit=None, prefix=None):
    a = {'type': 'digits', 'value': n_(v)}
    if unit: a['unit'] = unit
    if prefix: a['prefix'] = prefix
    return a


def choice(rng, right, wrong):
    """A, B, C list: right + wrong (all different), shuffled with rng."""
    opts = [right] + [w for w in dict.fromkeys(wrong) if w != right]
    opts = opts[:3]
    rng.shuffle(opts)
    return {'type': 'choice', 'options': opts, 'right': opts.index(right)}


VARS = ['a', 'b', 'c', 'm', 'n', 'p', 'x', 'y']


# ---------------------------------------------------------------- lesson skills
def g_rule(grade, level, rng):
    sup = level == 'Support'
    kind = rng.choice(['add', 'sub'] if sup else ['add', 'sub', 'sub', 'add', 'mul', 'find'])
    if kind == 'mul':
        start, k = rng.randint(2, 5), rng.choice([2, 2, 3])
        seq = [start * k ** i for i in range(6)]
        op, opw = f'× {k}', f'multiply by {k}'
    else:
        d = rng.randint(2, 5) if sup else rng.randint(3, 9)
        if kind == 'sub' or (kind == 'find' and rng.random() < .5):
            start = rng.randint(5 * d + 5, 40 if sup else 99)
            seq = [start - i * d for i in range(6)]
            op, opw = f'− {d}', f'subtract {d}'
        else:
            start = rng.randint(1, 12 if sup else 40)
            seq = [start + i * d for i in range(6)]
            op, opw = f'+ {d}', f'add {d}'
    if sup:
        cells = [str(x) for x in seq[:3]] + ['?']
        ans = seq[3]
        return mk('rule', grade, level, 'What comes next?', dig(ans),
                  P.jump_track(cells, op), calc=dict(seq=seq[:3], op=op.split()[0], k=int(op.split()[1]), find=4),
                  steps=[(f'The rule is {opw}.', op), (f'Start at the last number, {seq[2]}.', str(seq[2])),
                         (f'{seq[2]} {op} = {ans}.', str(ans))],
                  mistakes=f'{seq[2] + (1 if "+" in op else -1)}: counted on 1, not {op.split()[1]}. {seq[2]}: wrote the last number again.',
                  say=f'Read the rule: {opw}. Do it to the last number.', stuck='Show the jumps on a number line, one jump for each step.',
                  ell=f'Point to each arrow and say "{opw}". Point to the ? box.', tier2='Use a number line or a hundred square to make each jump.')
    if kind == 'find':
        cells = [str(x) for x in seq[:4]] + ['?']
        ans = seq[4]
        dd = seq[1] - seq[0]
        return mk('rule', grade, level, 'Find the rule. What is the next number?', dig(ans), P.jump_track(cells),
                  calc=dict(seq=seq[:4], find=5),
                  steps=[(f'Find the jump: {seq[0]} to {seq[1]}.', f'{"+" if dd > 0 else "−"} {abs(dd)}'),
                         ('Check it with the next numbers.', f'{seq[1]} → {seq[2]} → {seq[3]}'),
                         (f'{seq[3]} {"+" if dd > 0 else "−"} {abs(dd)} = {ans}.', str(ans))],
                  mistakes=f'{seq[3] + (1 if dd > 0 else -1)}: counted on 1. {seq[3] - dd}: jumped the wrong way.',
                  say='How much does it change each time? Do the same again.', stuck='Write the jump over each pair of numbers.',
                  ell='Say "it goes up" or "it goes down" with a hand.', tier2='Use a number line to see the jump.')
    n = rng.choice([4, 5])
    cells = [str(seq[0])] + [''] * (n - 2) + ['?']
    ans = seq[n - 1]
    th = {4: '4th', 5: '5th'}[n]
    return mk('rule', grade, level, f'Start at {seq[0]} and {opw} each time. Find the {th} number.', dig(ans),
              P.jump_track(cells, op), calc=dict(seq=[seq[0]], op=op.split()[0], k=int(op.split()[1]), find=n),
              steps=[(f'Write the 1st number: {seq[0]}.', str(seq[0]))] + [(f'{opw.capitalize()} again.', f'{seq[i - 1]} {op} = {seq[i]}') for i in range(1, n)]
              + [(f'The {th} number is {ans}.', str(ans))],
              mistakes=f'{seq[n - 2]}: stopped one number early. {seq[n]}: one step too many.',
              say=f'Write each number in its box. Count the boxes to the {th}.', stuck='Make the jumps on a number line and write each number.',
              ell='Point to each box and say 1st, 2nd, 3rd ...', tier2='Use the Support paper: the first 3 numbers are written.')


# ---- expressions: a tiny evaluator that solve() uses (its own code path) and the generator never calls
def _ev(expr):
    s = expr.replace('×', '*').replace('÷', '/').replace('−', '-').replace('[', '(').replace(']', ')').replace('{', '(').replace('}', ')').replace(',', '')
    def go(n):
        if isinstance(n, ast.Expression): return go(n.body)
        if isinstance(n, ast.Constant): return Fraction(n.value)
        if isinstance(n, ast.BinOp):
            a, b = go(n.left), go(n.right)
            return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b, ast.Div: a / b if b else None}[type(n.op)]
        raise ValueError(expr)
    return go(ast.parse(s.strip(), mode='eval'))


def g_brackets(grade, level, rng):
    sup = level == 'Support'
    if sup:
        a, b, c = rng.randint(2, 6), rng.randint(1, 5), rng.randint(2, 4)
        e = f'({a} + {b}) × {c}'
        v1 = a + b; v = v1 * c
        st = [('Parentheses first.', f'{a} + {b} = {v1}'), ('Then multiply.', f'{v1} × {c} = {v}'), (f'The answer is {v}.', str(v))]
        mis = f'{a + b * c}: multiplied first and did not use the parentheses.'
    else:
        t = rng.choice(['sq', 'sq', 'brace'])
        if t == 'sq':
            a, b, c = rng.randint(2, 9), rng.randint(1, 8), rng.randint(2, 5)
            d = rng.randint(1, (a + b) * c - 1)
            e = f'[({a} + {b}) × {c}] − {d}'
            v1 = a + b; v2 = v1 * c; v = v2 - d
            st = [('Work out ( ) first.', f'{a} + {b} = {v1}'), ('Then [ ].', f'{v1} × {c} = {v2}'), ('Then the rest.', f'{v2} − {d} = {v}'),
                  (f'The answer is {v}.', str(v))]
            mis = f'{a + b * c - d}: did not work from the inside out.'
        else:
            g, h = rng.randint(1, 3), rng.randint(1, 3)
            f_ = rng.randint(2, 3)
            inner = f_ * (g + h)
            q = rng.randint(2, 5)
            e_ = inner * q
            i_ = rng.randint(1, 9)
            e = f'{{{e_} ÷ [{f_} × ({g} + {h})]}} + {i_}'
            v = q + i_
            st = [('Work out ( ) first.', f'{g} + {h} = {g + h}'), ('Then [ ].', f'{f_} × {g + h} = {inner}'),
                  ('Then { }.', f'{e_} ÷ {inner} = {q}'), ('Then the rest.', f'{q} + {i_} = {v}'), (f'The answer is {v}.', str(v))]
            mis = 'A wrong answer: worked from the left, not from the inside out.'
    return mk('brackets', grade, level, f'{e} =', dig(v), calc=dict(expr=e), steps=st, mistakes=mis,
              say='Start with the inside ( ). Then [ ]. Then { }. Rewrite the line after each step.',
              stuck='Cover everything but the ( ) with your hand. Work that out first.',
              ell='Point to each pair of parentheses: "this first".', tier2='Write the value of each layer above it.')


def g_orderops(grade, level, rng):
    sup = level == 'Support'
    if sup:
        a, r, c = rng.randint(1, 4), rng.randint(2, 3), rng.randint(2, 4)
        e = f'{a} + {r} × {c}'
        v = a + r * c
        return mk('orderops', grade, level, f'{e} =', dig(v), P.plus_array(a, r, c), calc=dict(expr=e, pic='plus_array'),
                  steps=[('× comes before +.', f'{r} × {c} = {r * c}'), (f'Then add {a}.', f'{a} + {r * c} = {v}'), (f'The answer is {v}.', str(v))],
                  mistakes=f'{(a + r) * c}: added first, then multiplied.',
                  say=f'Multiply first: {r} rows of {c}. Then add the {a} red.', stuck='Count the blue array first, then count on the red.',
                  ell='Point to the array: "times". Point to the red: "plus".', tier2='Build the array with counters.')
    t = rng.choice(['a+bc', 'a-bc', 'ab+cd', 'a+b/c'])
    if t == 'a+bc':
        a, b, c = rng.randint(10, 40), rng.randint(3, 9), rng.randint(3, 12)
        e = f'{a} + {b} × {c}'; m = b * c; v = a + m; wrong = (a + b) * c
        st = [('× before +.', f'{b} × {c} = {m}'), ('Then add.', f'{a} + {m} = {v}')]
    elif t == 'a-bc':
        b, c = rng.randint(2, 6), rng.randint(2, 9)
        a = b * c + rng.randint(3, 30)
        e = f'{a} − {b} × {c}'; m = b * c; v = a - m; wrong = (a - b) * c
        st = [('× before −.', f'{b} × {c} = {m}'), ('Then subtract.', f'{a} − {m} = {v}')]
    elif t == 'ab+cd':
        a, b, c, d = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 9)
        e = f'{a} × {b} + {c} × {d}'; v = a * b + c * d; wrong = (a * b + c) * d
        st = [('Do both × first.', f'{a} × {b} = {a * b}, {c} × {d} = {c * d}'), ('Then add.', f'{a * b} + {c * d} = {v}')]
    else:
        c = rng.randint(2, 9); q = rng.randint(2, 9); b = c * q; a = rng.randint(5, 50)
        e = f'{a} + {b} ÷ {c}'; v = a + q; wrong = (a + b) // c if (a + b) % c == 0 else a + b
        st = [('÷ before +.', f'{b} ÷ {c} = {q}'), ('Then add.', f'{a} + {q} = {v}')]
    st.append((f'The answer is {v}.', str(v)))
    return mk('orderops', grade, level, f'{e} =', dig(v), calc=dict(expr=e), steps=st,
              mistakes=f'{wrong}: worked from left to right.', say='× and ÷ come before + and −. Number the steps.',
              stuck='Underline the × or ÷ part. Work it out and rewrite the line.',
              ell='Point to × and say "first".', tier2='Draw the × part as an array of dots.')


def g_writeexpr(grade, level, rng):
    sup = level == 'Support'
    if sup:
        a, b, m = rng.randint(1, 3), rng.randint(1, 3), rng.randint(2, 3)
        v = (a + b) * m
        return mk('writeexpr', grade, level, f'Add {a} and {b}, then multiply by {m}.', dig(v),
                  P.groups_sum(m, a, b), calc=dict(form='addmul_v', a=a, b=b, m=m),
                  steps=[(f'Add {a} and {b} first: parentheses.', f'({a} + {b}) = {a + b}'), (f'Then multiply by {m}.', f'{m} × {a + b} = {v}'),
                         (f'{m} × ({a} + {b}) = {v}.', str(v))],
                  mistakes=f'{a + b * m}: multiplied only the {b}. {a * m + b}: multiplied only the {a}.',
                  say=f'{m} groups. Each group has {a} red and {b} blue.', stuck='Circle one group. Count it. Then count the groups.',
                  ell='Point: "add" then "times".', tier2='Build the groups with counters.')
    t = rng.choice(['addmul', 'submul', 'times'])
    if t == 'times':
        x, y, m = rng.randint(1200, 19999), rng.randint(100, 999), rng.randint(2, 9)
        prompt = f'{m} × ({x:,} + {y}) is how many times as large as {x:,} + {y}?'
        return mk('writeexpr', grade, level, prompt, dig(m), calc=dict(form='times', m=m, x=x, y=y),
                  steps=[(f'Both have ({x:,} + {y}).', f'{x:,} + {y}'), (f'The first one is that, {m} times.', f'{m} × ( )'),
                         (f'It is {m} times as large.', str(m))],
                  mistakes='A very big number: worked it out instead of looking at the expression.',
                  say='Do not work it out. What is the same? What is different?', stuck='Put a hand over the parentheses: "this part". How many of them?',
                  ell='Say "times as large" together.', tier2='Use small numbers: 2 × (3 + 1) and 3 + 1.')
    a, b = rng.randint(4, 20), rng.randint(2, 15)
    m = rng.randint(2, 9)
    if t == 'addmul':
        words = f'add {a} and {b}, then multiply by {m}'
        right = f'{m} × ({a} + {b})'
        wrong = [f'{m} × {a} + {b}', f'{a} + {b} × {m}', f'({a} × {b}) + {m}']
    else:
        if b >= a: a, b = b + 3, a
        words = f'subtract {b} from {a}, then multiply by {m}'
        right = f'{m} × ({a} − {b})'
        wrong = [f'{m} × ({b} − {a})', f'{m} × {a} − {b}', f'{a} − {b} × {m}']
    a_ = choice(rng, right, wrong[:2])
    return mk('writeexpr', grade, level, f'Which expression means: {words}?', a_, calc=dict(form=t, a=a, b=b, m=m, opts=a_['options']),
              steps=[('Find the first step in the words.', words.split(',')[0]), ('Put it in parentheses.', right.split(' × ')[1]),
                     (f'Then multiply by {m}.', right), (f'The answer is {right}.', right)],
              mistakes=f'No parentheses: the × happens first. {"The numbers in the wrong order: subtract " + str(b) + " from " + str(a) + " is " + str(a) + " − " + str(b) + "." if t == "submul" else ""}'.strip(),
              say='What do we do first? That part goes in parentheses.', stuck='Underline "then". The part before it goes in parentheses.',
              ell='Read the words with the student, one part at a time.', tier2='Use the Support paper: the groups show the parentheses.')


def g_pairs(grade, level, rng):
    sup = level == 'Support'
    if sup:
        n = rng.randint(6, 10); a = rng.randint(2, n - 2); b = n - a
        x, y = rng.sample(['a', 'b', 'x', 'y', 'p', 'q'], 2) if False else ('a', 'b')
        return mk('pairs', grade, level, f'a + b = {n}. Find b.', dig(b, prefix='b ='),
                  P.bar([(a, str(a), '#d6ecd0'), (b, 'b', '#fdeebd')], str(n), 1), calc=dict(op='+', n=n, a=a),
                  steps=[(f'The whole is {n}. One part is {a}.', f'{n} = {a} + b'), (f'Take {a} from {n}.', f'{n} − {a} = {b}'), (f'b = {b}.', str(b))],
                  mistakes=f'{n + a}: added instead of finding the other part.',
                  say=f'The bar is {n}. One part is {a}. What is the other part?', stuck=f'Count on from {a} to {n} on your fingers or a number line.',
                  ell='Point to the whole bar, then to each part.', tier2='Use cubes: make a tower of the whole, break off a part.')
    t = rng.choice(['sum', 'prod', 'count', 'pick'])
    if t == 'sum':
        n = rng.randint(10, 30); a = rng.randint(2, n - 2); b = n - a
        return mk('pairs', grade, level, f'x + y = {n} and x = {a}. Find y.', dig(b, prefix='y ='), calc=dict(op='+', n=n, a=a),
                  steps=[(f'Put {a} in for x.', f'{a} + y = {n}'), (f'Take {a} from {n}.', f'{n} − {a} = {b}'), (f'y = {b}.', str(b))],
                  mistakes=f'{n + a}: added {a} instead of subtracting.', say='Put the number in for x. What makes the total?',
                  stuck='Draw a bar: the whole, one part known.')
    if t == 'prod':
        a, b = rng.randint(2, 9), rng.randint(2, 9)
        n = a * b
        return mk('pairs', grade, level, f'a × b = {n} and a = {a}. Find b.', dig(b, prefix='b ='), calc=dict(op='×', n=n, a=a),
                  steps=[(f'Put {a} in for a.', f'{a} × b = {n}'), (f'Divide {n} by {a}.', f'{n} ÷ {a} = {b}'), (f'b = {b}.', str(b))],
                  mistakes=f'{n - a}: subtracted instead of dividing.', say=f'{a} times what is {n}?',
                  stuck=f'Count in {a}s to {n}. Count the jumps.')
    if t == 'count':
        n = rng.randint(4, 9)
        return mk('pairs', grade, level, f'How many pairs of whole numbers make a + b = {n}?', dig(n + 1), calc=dict(op='count+', n=n),
                  steps=[('Start with a = 0.', f'0 + {n}'), ('Count up a by 1 each time.', f'1 + {n - 1}, 2 + {n - 2} …'),
                         (f'The last pair is {n} + 0.', f'{n} + 0'), (f'a goes 0 to {n}: {n + 1} pairs.', str(n + 1))],
                  mistakes=f'{n}: forgot the pair with 0. {(n + 2) // 2}: counted 3 + 2 and 2 + 3 as one pair.',
                  say='Work in order: a = 0, 1, 2 … so you do not miss one.', stuck='Make a table: a in one column, b in the other.')
    d = rng.randint(3, 9); q = rng.randint(2, 9); p = q + d
    a_ = choice(rng, f'p = {p}, q = {q}', [f'p = {q}, q = {p}', f'p = {d - 1}, q = 1' if d > 2 else f'p = {d + 4}, q = 2'])
    return mk('pairs', grade, level, f'Which pair makes p − q = {d}?', a_, calc=dict(op='pick−', d=d, opts=a_['options']),
              steps=[('Try each pair in p − q.', ''), (f'{p} − {q} = {d}.', f'{p} − {q} = {d}'), (f'The answer is p = {p}, q = {q}.', f'p = {p}, q = {q}')],
              mistakes='p and q the wrong way round: q − p. Or a pair that adds, not subtracts.',
              say='Put each pair into p − q. Which one makes the number?', stuck='Write p − q under each pair and work it out.')


def g_formeq(grade, level, rng):
    sup = level == 'Support'
    if sup:
        k, c = rng.sample(range(1, 4), 2)
        x = rng.randint(2, 5); tot = k * x + c
        eq = f'?x + {c} = {tot}'
        return mk('formeq', grade, level, eq, dig(k), P.cubes_counters(k, c),
                  calc=dict(form='cubes_d', k=k, c=c), read=f'What number goes before x? Question x plus {c} equals {tot}.',
                  steps=[('Each cube is x. Count the cubes.', f'{k} cubes'), (f'{k} cubes is {k}x.', f'{k}x + {c} = {tot}'), (f'The answer is {k}.', str(k))],
                  mistakes=f'{c}: counted the counters, not the cubes. {k + c}: counted everything.',
                  say='Each cube is x. Each counter is 1. How many cubes?', stuck='Sort the cubes and the counters into two groups first.',
                  ell='Point: "cube, x". Point: "counter, 1".', tier2='Use real cubes and counters.')
    t = rng.choice(['bags', 'think'])
    v = rng.choice(VARS)
    if t == 'bags':
        k, x = rng.randint(3, 6), rng.randint(4, 12); tot = k * x
        right = f'{k}{v} = {tot}'
        a_ = choice(rng, right, [f'{v} + {k} = {tot}', f'{tot}{v} = {k}'])
        return mk('formeq', grade, level, f'{k} bags hold {v} dates each. There are {tot} dates. Which equation is it?', a_,
                  calc=dict(form='bar', k=k, tot=tot, v=v, opts=a_['options']),
                  steps=[(f'There are {k} bags. Each bag is {v}.', f'{k} × {v}'), (f'{k} × {v} is written {k}{v}.', f'{k}{v}'),
                         (f'The whole is {tot}.', f'{k}{v} = {tot}'), (f'The answer is {right}.', right)],
                  mistakes=f'{v} + {k}: added the number of bags. {tot}{v} = {k}: swapped the numbers.',
                  say=f'How many bags? Each bag is {v}.', stuck='Draw a bar with one box for each bag.')
    k, c = rng.randint(2, 6), rng.randint(2, 9); x = rng.randint(2, 9); tot = k * x + c
    right = f'{k}{v} + {c} = {tot}'
    a_ = choice(rng, right, [f'{k} + {c}{v} = {tot}', f'{v} + {k} + {c} = {tot}'])
    return mk('formeq', grade, level, f'{v} times {k}, then add {c}, is {tot}. Which equation is it?', a_,
              calc=dict(form='think', k=k, c=c, tot=tot, v=v, opts=a_['options']),
              steps=[(f'Multiply {v} by {k}.', f'{k}{v}'), (f'Then add {c}.', f'{k}{v} + {c}'), (f'It equals {tot}.', f'= {tot}'),
                     (f'The answer is {right}.', right)],
              mistakes=f'{v} + {k} + {c}: added {k} instead of multiplying.', say='Write each step in order.',
              stuck=f'Start with {v}. Write × {k}. Then + {c}.')


def g_formexpr(grade, level, rng):
    sup = level == 'Support'
    if sup:
        k, c = rng.sample(range(1, 4), 2)
        ask = rng.choice(['k', 'c'])
        ex = f'?x + {c}' if ask == 'k' else (f'{k}x + ?' if k > 1 else 'x + ?')
        ans = k if ask == 'k' else c
        return mk('formexpr', grade, level, ex, dig(ans), P.cubes_counters(k, c),
                  calc=dict(form='cubes_d', k=k, c=c, ask=ask),
                  read=f'Each cube is x. Each counter is 1. What number goes in the question mark? {spoken(ex)}',
                  steps=[(f'Count the cubes: {k}.', f'{k}x' if k > 1 else 'x'), (f'Count the counters: {c}.', f'+ {c}'),
                         (f'The expression is {k}x + {c}. The answer is {ans}.', str(ans))],
                  mistakes=f'{c if ask == "k" else k}: mixed up cubes and counters. {k + c}: counted everything.',
                  say='Each cube is x. Each counter is 1.', stuck='Sort the cubes and the counters first.',
                  ell='Point: "cube, x". Point: "counter, 1".', tier2='Use real cubes and counters.')
    t = rng.choice(['more', 'times', 'simplify', 'less'])
    v = rng.choice(['s', 'h', 'n', 'm', 'y'])
    who = rng.choice(['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Omar', 'Aisha', 'Hamad'])
    if t == 'more':
        d = rng.randint(2, 9)
        right = f'{v} + {d}'
        a_ = choice(rng, right, [f'{d}{v}', f'{v} − {d}'])
        st = [(f'{who} has {v}.', v), (f'{d} more: add {d}.', f'+ {d}'), (f'The answer is {right}.', right)]
        pr = f'{who} has {v} stickers and gets {d} more. Which expression is it?'
        mis = f'{d}{v}: multiplied, not added.'
    elif t == 'less':
        d = rng.randint(2, 9)
        right = f'{v} − {d}'
        a_ = choice(rng, right, [f'{d} − {v}', f'{v} + {d}'])
        st = [(f'{who} has {v}.', v), (f'Gives away {d}: subtract {d}.', f'− {d}'), (f'The answer is {right}.', right)]
        pr = f'{who} has {v} dates and gives away {d}. Which expression is it?'
        mis = f'{d} − {v}: the numbers in the wrong order.'
    elif t == 'times':
        k = rng.randint(2, 9)
        right = f'{k}{v}'
        a_ = choice(rng, right, [f'{v} + {k}', f'{v} − {k}'])
        st = [(f'{k} times {v}.', f'{k} × {v}'), (f'We write {k} × {v} as {k}{v}.', f'{k}{v}'), (f'The answer is {right}.', right)]
        pr = f'Which expression means {k} times {v}?'
        mis = f'{v} + {k}: added, not multiplied.'
    else:
        a, b, c = rng.randint(2, 6), rng.randint(2, 6), rng.randint(1, 9)
        right = f'{a + b}{v} + {c}'
        a_ = choice(rng, right, [f'{a + b + c}{v}', f'{a * b}{v} + {c}', f'{a + b}{v}'])
        st = [(f'Add the {v} terms: {a}{v} + {b}{v}.', f'{a + b}{v}'), (f'Keep the {c}: it is not a {v}.', f'+ {c}'), (f'The answer is {right}.', right)]
        pr = f'Simplify {a}{v} + {b}{v} + {c}.'
        mis = f'{a + b + c}{v}: added the {c} to the {v} terms. {a * b}{v} + {c}: multiplied. {a + b}{v}: lost the {c}.'
    return mk('formexpr', grade, level, pr, a_, calc=dict(form=t, opts=a_['options'], **({'a': a, 'b': b, 'c': c} if t == 'simplify' else {})),
              steps=st, mistakes=mis, say='Which operation do the words tell you?', stuck='Use cubes for the unknown and counters for 1s.')


def g_formula(grade, level, rng):
    sup = level == 'Support'
    if sup:
        s_n, per = rng.randint(2, 5), rng.choice([2, 2, 3, 4])
        c = s_n * per
        return mk('formula', grade, level, f'c = {per}s. Find c when s = {s_n}.', dig(c, prefix='c ='),
                  P.squares_with_circles(s_n, per), calc=dict(form='ks', k=per, s=s_n, pic='sqc'),
                  steps=[(f'Each square has {per} circles: c = {per}s.', f'c = {per} × s'), (f'Put {s_n} in for s.', f'c = {per} × {s_n}'),
                         (f'c = {c}.', str(c))],
                  mistakes=f'{per + s_n}: added, not multiplied. {per}{s_n}: wrote the digits side by side.',
                  say=f'{per}s means {per} times s.', stuck='Count the circles in one square. Count in that number for each square.',
                  ell='Point to a square: "s". Point to the circles: "c".', tier2='Use counters on paper squares.')
    t = rng.choice(['ks', 'kh+c', 'lw', 'money'])
    if t == 'ks':
        k, s_ = rng.choice([(8, 'spiders'), (6, 'ants'), (4, 'cats'), (3, 'stools')]), rng.randint(3, 9)
        (k, what) = k
        v = k * s_
        return mk('formula', grade, level, f'l = {k}s. Find l when s = {s_}.', dig(v, prefix='l ='), calc=dict(form='ks', k=k, s=s_),
                  steps=[(f'{k}s means {k} × s.', f'l = {k} × s'), (f'Put {s_} in for s.', f'{k} × {s_}'), (f'l = {v}.', str(v))],
                  mistakes=f'{k}{s_}: wrote the digits side by side. {k + s_}: added.', say=f'{k}s means {k} times s.',
                  stuck=f'Say it in words: {k} legs for each of the {what}.')
    if t == 'lw':
        l, w = rng.randint(4, 12), rng.randint(2, 9)
        v = l * w
        return mk('formula', grade, level, f'A = l × w. Find A when l = {l} cm and w = {w} cm.', dig(v, unit='cm²'), calc=dict(form='lw', l=l, w=w),
                  steps=[('A = l × w.', 'A = l × w'), ('Put in the numbers.', f'A = {l} × {w}'), (f'A = {v} cm².', f'{v} cm²')],
                  mistakes=f'{2 * (l + w)}: found the perimeter. {l + w}: added.', say='Area: length times width.',
                  stuck='Draw the rectangle on squared paper and count the squares.')
    k, c, h = rng.randint(2, 9), rng.randint(1, 9), rng.randint(2, 8)
    v = k * h + c
    if t == 'money':
        return mk('formula', grade, level, f'A bike costs c = {k}h + {c} riyals for h hours. Find c when h = {h}.', dig(v, prefix='QR'),
                  calc=dict(form='kh+c', k=k, c=c, h=h),
                  steps=[(f'Put {h} in for h.', f'{k} × {h} + {c}'), ('Multiply first.', f'{k} × {h} = {k * h}'), (f'Then add {c}.', f'{k * h} + {c} = {v}'),
                         (f'c = QR {v}.', f'QR {v}')],
                  mistakes=f'{k * h}: forgot to add {c}. {k * (h + c)}: added before multiplying.', say='Put the number in for h. Multiply first, then add.',
                  stuck='Write the formula again with the number in place of h.')
    return mk('formula', grade, level, f'y = {k}x + {c}. Find y when x = {h}.', dig(v, prefix='y ='), calc=dict(form='kh+c', k=k, c=c, h=h),
              steps=[(f'Put {h} in for x.', f'{k} × {h} + {c}'), ('Multiply first.', f'{k} × {h} = {k * h}'), (f'Then add {c}.', f'{k * h} + {c} = {v}'), (f'y = {v}.', str(v))],
              mistakes=f'{k * h}: forgot + {c}. {k * (h + c)}: added first.', say='Substitute, then × before +.',
              stuck='Write the formula again with the number in place of x.')


def g_solve1(grade, level, rng):
    sup = level == 'Support'
    v = rng.choice(['x', 'a', 'c', 'm', 'n', 'y'])
    if sup:
        t = rng.choice(['add', 'mul'])
        if t == 'add':
            a, x = rng.randint(2, 6), rng.randint(2, 9); b = a + x
            eq = f'{v} + {a} = {b}'
            pic = P.bar([(x, v, '#d6ecd0'), (a, str(a), '#fdeebd')], str(b), 1)
            st = [(f'{b} is the whole. {a} is one part.', f'{v} + {a} = {b}'), (f'Undo + {a}: subtract {a}.', f'{b} − {a} = {x}'), (f'{v} = {x}.', str(x))]
            mis = f'{a + b}: added, not subtracted.'
        else:
            k, x = rng.randint(2, 4), rng.randint(2, 6); b = k * x
            eq = f'{k}{v} = {b}'
            pic = P.bar([(1, v, '#d6ecd0')] * k, str(b), 1)
            st = [(f'{k}{v} means {k} equal parts make {b}.', f'{k} × {v} = {b}'), (f'Undo × {k}: divide by {k}.', f'{b} ÷ {k} = {x}'), (f'{v} = {x}.', str(x))]
            mis = f'{b - k}: subtracted, not divided.'
        return mk('solve1', grade, level, f'Solve {eq}.', dig(x, prefix=f'{v} ='), pic, calc=dict(eq=eq, v=v), steps=st, mistakes=mis,
                  say='What undoes it? Do the inverse.', stuck='Use the bar: the whole and the part you know.',
                  ell='Point to the whole bar, then to the part to find.', tier2='Use cubes in cups: the same number in each cup.')
    t = rng.choice(['add', 'sub', 'mul', 'div'])
    if t == 'add':
        a, x = rng.randint(3, 30), rng.randint(2, 40); eq = f'{v} + {a} = {a + x}'; st = [(f'Undo + {a}: subtract {a}.', f'{a + x} − {a} = {x}')]; mis = f'{2 * a + x}: added {a}, not subtracted.'
    elif t == 'sub':
        a, x = rng.randint(2, 20), rng.randint(5, 40); x = max(x, a + 1); eq = f'{v} − {a} = {x - a}'; st = [(f'Undo − {a}: add {a}.', f'{x - a} + {a} = {x}')]; mis = f'{x - 2 * a}: subtracted again, not added.'
    elif t == 'mul':
        k, x = rng.randint(2, 9), rng.randint(2, 12); eq = f'{k}{v} = {k * x}'; st = [(f'Undo × {k}: divide by {k}.', f'{k * x} ÷ {k} = {x}')]; mis = f'{k * x - k}: subtracted, not divided.'
    else:
        k, x0 = rng.randint(2, 9), rng.randint(2, 9); x = k * x0; eq = f'{v} ÷ {k} = {x0}'; st = [(f'Undo ÷ {k}: multiply by {k}.', f'{x0} × {k} = {x}')]; mis = f'{x0 // k if x0 >= k else x0}: divided again, not multiplied.'
    st = [('What is done to ' + v + '?', eq)] + st + [(f'{v} = {x}.', str(x))]
    return mk('solve1', grade, level, f'Solve {eq}.', dig(x, prefix=f'{v} ='), calc=dict(eq=eq, v=v), steps=st, mistakes=mis,
              say='Do the inverse to both sides. Then check.', stuck='Draw a bar model: the whole and the parts.')


def g_solve2(grade, level, rng):
    sup = level == 'Support'
    v = rng.choice(['x', 'a', 'b', 'n', 't'])
    if sup:
        k, x, c = rng.randint(2, 3), rng.randint(2, 6), rng.randint(1, 9)
        tot = k * x + c
        eq = f'{k}{v} + {c} = {tot}'
        unit = 400 / tot
        pic = P.bar([(x, v, '#d6ecd0')] * k + [(c, str(c), '#fdeebd')], str(tot), unit)
        st = [(f'Take away the {c}.', f'{tot} − {c} = {tot - c}'), (f'{k} equal parts make {tot - c}.', f'{k}{v} = {tot - c}'),
              (f'Divide by {k}.', f'{tot - c} ÷ {k} = {x}'), (f'{v} = {x}.', str(x))]
        return mk('solve2', grade, level, f'Solve {eq}.', dig(x, prefix=f'{v} ='), pic, calc=dict(eq=eq, v=v), steps=st,
                  mistakes=f'{tot - c}: stopped after the first step. {(tot // k)}: divided before taking away {c}.',
                  say=f'First take away the {c}. Then share into {k} equal parts.', stuck='Cover the part you know on the bar.',
                  ell='Point: "take away", then "share".', tier2='Use cups and counters: same number in each cup.')
    t = rng.choice(['plus', 'minus', 'flip'])
    k, x = rng.randint(2, 9), rng.randint(2, 12); c = rng.randint(1, 20)
    if t == 'minus':
        tot = k * x - c
        if tot <= 0: c = k; tot = k * x - c
        eq = f'{k}{v} − {c} = {tot}'
        st = [(f'Undo − {c}: add {c}.', f'{tot} + {c} = {k * x}')]
    else:
        tot = k * x + c
        eq = f'{k}{v} + {c} = {tot}' if t == 'plus' else f'{tot} = {k}{v} + {c}'
        st = [(f'Undo + {c}: subtract {c}.', f'{tot} − {c} = {k * x}')]
    st += [(f'Undo × {k}: divide by {k}.', f'{k * x} ÷ {k} = {x}'), (f'Check: {k} × {x} {"−" if t == "minus" else "+"} {c} = {tot}.', '✓'), (f'{v} = {x}.', str(x))]
    return mk('solve2', grade, level, f'Solve {eq}.', dig(x, prefix=f'{v} ='), calc=dict(eq=eq, v=v), steps=st,
              mistakes=f'{k * x}: stopped after the first step. Divided first: undo the + or − first.',
              say='Two steps: undo the + or − first, then the ×.', stuck='Draw a bar: the equal parts and the extra part.')


def g_twounk(grade, level, rng):
    sup = level == 'Support'
    if sup:
        b, d = rng.randint(2, 6), rng.randint(1, 4)
        tot = 2 * b + d
        return mk('twounk', grade, level, f'a is {d} more than b. Find b.', dig(b, prefix='b ='),
                  P.two_bars(b, d, tot), calc=dict(form='diff', tot=tot, d=d, want='b'),
                  steps=[(f'Take away the extra {d}.', f'{tot} − {d} = {tot - d}'), ('Now the 2 bars are equal. Halve.', f'{tot - d} ÷ 2 = {b}'), (f'b = {b}.', str(b))],
                  mistakes=f'{(tot) // 2}: halved first. {b + d}: found a, not b.',
                  say=f'Cover the extra {d}. Then the 2 bars are the same.', stuck='Use cubes: two towers, one has extra cubes.',
                  ell='Point to bar a, then bar b. Say "more".', tier2='Build both bars with cubes.')
    t = rng.choice(['diff', 'double', 'half'])
    if t == 'diff':
        b, d = rng.randint(4, 20), rng.randint(2, 12)
        tot = 2 * b + d
        want = rng.choice(['a', 'b'])
        ans = b if want == 'b' else b + d
        return mk('twounk', grade, level, f'a + b = {tot} and a is {d} more than b. Find {want}.', dig(ans, prefix=f'{want} ='),
                  calc=dict(form='diff', tot=tot, d=d, want=want),
                  steps=[(f'Take away the extra {d}.', f'{tot} − {d} = {tot - d}'), ('Halve to find b.', f'{tot - d} ÷ 2 = {b}'),
                         *([(f'a is {d} more.', f'{b} + {d} = {b + d}')] if want == 'a' else []), (f'{want} = {ans}.', str(ans))],
                  mistakes=f'{tot // 2}: halved the total. {b if want == "a" else b + d}: found the other number.',
                  say='Draw two bars: a is longer by the difference.', stuck='Subtract the difference, then halve.')
    p = rng.randint(3, 15)
    if t == 'double':
        tot = 3 * p
        want = rng.choice(['p', 'q'])
        ans = p if want == 'p' else 2 * p
        return mk('twounk', grade, level, f'p + q = {tot} and q is double p. Find {want}.', dig(ans, prefix=f'{want} ='),
                  calc=dict(form='mult', tot=tot, k=2, want=want, small='p'),
                  steps=[('p is 1 box. q is 2 boxes. That is 3 boxes.', '1 + 2 = 3'), ('Divide the total by 3.', f'{tot} ÷ 3 = {p}'),
                         *([('q is double.', f'2 × {p} = {2 * p}')] if want == 'q' else []), (f'{want} = {ans}.', str(ans))],
                  mistakes=f'{tot // 2}: halved the total. {2 * p if want == "p" else p}: found the other one.',
                  say='Draw p as 1 box and q as 2 boxes.', stuck='Count the boxes. Share the total into them.')
    tot = 3 * p
    want = rng.choice(['r', 's'])
    ans = p if want == 's' else 2 * p
    return mk('twounk', grade, level, f'r + s = {tot} and s is half of r. Find {want}.', dig(ans, prefix=f'{want} ='),
              calc=dict(form='mult', tot=tot, k=2, want=want, small='s'),
              steps=[('s is 1 box. r is 2 boxes. That is 3 boxes.', '1 + 2 = 3'), ('Divide the total by 3.', f'{tot} ÷ 3 = {p}'),
                     *([('r is double s.', f'2 × {p} = {2 * p}')] if want == 'r' else []), (f'{want} = {ans}.', str(ans))],
              mistakes=f'{tot // 2}: halved the total.', say='s is half of r, so r is 2 boxes and s is 1 box.',
              stuck='Draw the boxes. Share the total into them.')


def g_subst(grade, level, rng):
    sup = level == 'Support'
    if sup:
        a, k, c = rng.randint(2, 6), rng.randint(2, 3), rng.randint(1, 4)
        v = k * a + c
        return mk('subst', grade, level, f'a = {a}. Find {k}a + {c}.', dig(v), P.cubes_counters(k, c, label='a', key=f'Each cube a = {a}'),
                  calc=dict(expr=f'{k}a + {c}', vals={'a': a}, pic='cubes'),
                  steps=[(f'{k}a means {k} cubes. Each is {a}.', f'{k} × {a} = {k * a}'), (f'Add the {c}.', f'{k * a} + {c} = {v}'), (f'The answer is {v}.', str(v))],
                  mistakes=f'{k}{a} + {c}: wrote {k}a as the digits {k}{a}. {k + a + c}: added the {k}.',
                  say=f'Each cube is worth {a}. Count in {a}s.', stuck=f'Write {a} on each cube. Add them up.',
                  ell='Point to a cube and say its value.', tier2='Put a sticky note with the number on each cube.')
    t = rng.choice(['one', 'one', 'two'])
    if t == 'one':
        a, k, c = rng.randint(2, 12), rng.randint(2, 9), rng.randint(1, 15)
        sign = rng.choice(['+', '−']) if k * a > c else '+'
        e = f'{k}a {sign} {c}'
        v = k * a + c if sign == '+' else k * a - c
        return mk('subst', grade, level, f'a = {a}. Find the value of {e}.', dig(v), calc=dict(expr=e, vals={'a': a}),
                  steps=[(f'Put {a} in for a.', f'{k} × {a} {sign} {c}'), ('Multiply first.', f'{k} × {a} = {k * a}'), (f'Then {sign} {c}.', f'{k * a} {sign} {c} = {v}'), (f'The answer is {v}.', str(v))],
                  mistakes=f'{k}{a} {sign} {c}: wrote the digits side by side.', say=f'{k}a means {k} × a.', stuck='Write the expression again with the number in place of a.')
    a, b = rng.randint(2, 9), rng.randint(5, 15)
    j, k = rng.randint(2, 4), rng.randint(2, 5)
    if j * b > k * a:
        e = f'{j}b − {k}a' if rng.random() < .5 else f'{j}b + {k}a'
    else:
        e = f'{k}a + {j}b'
    v = j * b - k * a if '−' in e else j * b + k * a
    return mk('subst', grade, level, f'a = {a} and b = {b}. Find {e}.', dig(v), calc=dict(expr=e, vals={'a': a, 'b': b}),
              steps=[('Put the numbers in.', e.replace('a', f' × {a}').replace('b', f' × {b}')), ('Multiply each part.', f'{k} × {a} = {k * a}, {j} × {b} = {j * b}'),
                     ('Then add or subtract.', f'= {v}'), (f'The answer is {v}.', str(v))],
              mistakes='Mixed up a and b, or wrote the digits side by side.', say='Put each number in its place. Multiply, then add or subtract.',
              stuck='Write the expression again with the numbers in place of a and b.')


def g_twoseq(grade, level, rng):
    sup = level == 'Support'
    k1 = rng.randint(2, 4) if sup else rng.randint(2, 9)
    m = rng.randint(2, 3) if sup else rng.randint(2, 4)
    k2 = k1 * m
    n = 4
    A = [k1 * i for i in range(n)]
    B = [k2 * i for i in range(n)]
    if sup or rng.random() < .4:
        cells_b = [str(x) for x in B[:-1]] + ['?']
        return mk('twoseq', grade, level, 'What goes in the ? box?', dig(B[-1]),
                  P.two_rows([(f'Add {k1}', [str(x) for x in A]), (f'Add {k2}', cells_b)]), calc=dict(form='next', k1=k1, k2=k2, n=n),
                  steps=[(f'The bottom rule is add {k2}.', f'+ {k2}'), (f'{B[-2]} + {k2} = {B[-1]}.', str(B[-1])), (f'The answer is {B[-1]}.', str(B[-1]))],
                  mistakes=f'{B[-2] + k1}: used the top rule. {A[-1]}: copied the top row.',
                  say=f'Look at the bottom row only. Add {k2}.', stuck=f'Count in {k2}s from 0.',
                  ell='Point to the bottom row. Say "add".', tier2='Use a hundred square to count in jumps.')
    return mk('twoseq', grade, level, f'Each Add {k2} number is ? times the Add {k1} number.', dig(m),
              P.two_rows([(f'Add {k1}', [str(x) for x in A]), (f'Add {k2}', [str(x) for x in B])]), calc=dict(form='times', k1=k1, k2=k2, n=n),
              steps=[('Look at one column.', f'{A[1]} and {B[1]}'), (f'{A[1]} × ? = {B[1]}.', f'{A[1]} × {m} = {B[1]}'),
                     ('Check another column.', f'{A[2]} × {m} = {B[2]}'), (f'The answer is {m}.', str(m))],
              mistakes=f'{k2 - k1}: found the difference, not how many times.', say='Compare the numbers in the same column.',
              stuck=f'{A[1]} × 2? {A[1]} × 3? Try each one.')


SHAPES = [('circle', 'red', 'circles'), ('square', 'blue', 'squares'), ('triangle', 'green', 'triangles'), ('star', 'yellow', 'stars')]


def g_ratiosym(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .35:
        (k1, c1, n1), (k2, c2, n2) = rng.sample(SHAPES, 2)
        a, b = rng.sample(range(1, 7 if sup else 9), 2)
        ask = rng.choice([0, 1])
        ex = f'{n1} : {n2} = ' + (f'? : {b}' if ask == 0 else f'{a} : ?')
        ans = (a, b)[ask]
        right = f'{a} : {b}'
        return mk('ratiosym', grade, level, ex, dig(ans), P.token_rows([(k1, c1, a), (k2, c2, b)]),
                  calc=dict(form='pic', first=k1, second=k2, ask=ask),
                  steps=[(f'Count the {n1}.', str(a)), (f'Count the {n2}.', str(b)), (f'{n1} first, then {n2}.', right), (f'The answer is {ans}.', str(ans))],
                  mistakes=f'{(b, a)[ask]}: counted the other shape (the wrong order). {a + b}: counted all the shapes.',
                  say=f'{n1} first, {n2} second. The order matters.', stuck='Count each row. Write the first one first.',
                  ell=f'Point to each row: "{n1}", "{n2}".', tier2='Use real counters in two rows.')
    a, b = rng.sample(range(1, 10), 2)
    c1, c2 = rng.sample(['red', 'blue', 'yellow', 'green'], 2)
    right = f'{b} : {a}'
    a_ = choice(rng, right, [f'{a} : {b}', f'{b} : {a + b}'])
    return mk('ratiosym', grade, level, f'For every {a} {c1} there are {b} {c2}. Write {c2} : {c1}.', a_,
              calc=dict(form='words', a=a, b=b, opts=a_['options']),
              steps=[(f'{c2} comes first.', str(b)), (f'{c1} comes second.', str(a)), (f'The answer is {right}.', right)],
              mistakes=f'{a} : {b}: wrote them in the order of the sentence, not the order asked.',
              say='Read the ratio asked for. The first word is the first number.', stuck='Write the words first, then the numbers under them.')


def g_ratiolang(grade, level, rng):
    sup = level == 'Support'
    if sup:
        g = rng.randint(2, 3); per = rng.randint(2, 3)
        return mk('ratiolang', grade, level, 'For every 1 star, how many circles?', dig(per),
                  P.ratio_groups(g, [('star', 1), ('circle', per)], cols=('yellow', 'red')), calc=dict(form='pic'),
                  steps=[('Look at one group.', '1 star'), ('Count the circles in it.', f'{per} circles'), (f'For every 1 star, there are {per} circles.', str(per))],
                  mistakes=f'{g * per}: counted all the circles.', say='Look at one group only.', stuck='Put a finger on 1 star. Count the circles next to it.',
                  ell='Say "for every" together.', tier2='Make the groups with real counters.')
    t = rng.choice(['simplify', 'scale'])
    if t == 'simplify':
        per = rng.randint(2, 5); n = rng.randint(3, 8)
        return mk('ratiolang', grade, level, f'There are {per * n} squares and {n} circles. For every 1 circle, how many squares?', dig(per),
                  calc=dict(form='simplify', big=per * n, small=n),
                  steps=[(f'Divide both by {n}.', f'{per * n} ÷ {n} = {per}, {n} ÷ {n} = 1'), (f'For every 1 circle, there are {per} squares.', str(per))],
                  mistakes=f'{per * n - n}: subtracted, not divided.', say='Make groups: 1 circle in each group.',
                  stuck='Draw the circles. Share the squares out to them.')
    per = rng.randint(2, 6); r = rng.randint(2, 8)
    return mk('ratiolang', grade, level, f'For every red cube there are {per} green cubes. There are {per * r} green. How many red?', dig(r),
              calc=dict(form='scale', per=per, total=per * r),
              steps=[(f'1 red goes with {per} green.', f'1 : {per}'), (f'How many groups of {per} in {per * r}?', f'{per * r} ÷ {per} = {r}'),
                     (f'There are {r} red cubes.', str(r))],
              mistakes=f'{per * r * per}: multiplied, not divided.', say=f'Each red has {per} green. How many groups?',
              stuck='Draw 1 red and its green cubes. Keep drawing groups.')


def g_ratiofrac(grade, level, rng):
    sup = level == 'Support'
    if sup:
        a, b = rng.randint(1, 4), rng.randint(1, 4)
        if a == b: b += 1
        return mk('ratiofrac', grade, level, 'What fraction of the bar is blue?', {'type': 'fraction', 'value': f'{a}/{a + b}'},
                  P.ratio_bar(a, b), calc=dict(form='pic'),
                  steps=[('Count all the parts.', f'{a} + {b} = {a + b}'), ('Count the blue parts.', str(a)), (f'Blue is {a} out of {a + b}.', f'{a}/{a + b}')],
                  mistakes=f'{a}/{b}: put the green parts on the bottom, not all the parts.',
                  say='The bottom number is ALL the parts.', stuck='Touch and count every part. Then count the blue.',
                  ell='Point: "blue parts", "all the parts".', tier2='Use cubes: make the bar with two colors.')
    t = rng.choice(['tofrac', 'toratio'])
    a, b = rng.randint(1, 7), rng.randint(2, 8)
    if a == b: b += 1
    if t == 'tofrac':
        c1, c2 = rng.choice([('blue', 'green'), ('boys', 'girls'), ('red', 'yellow')])
        ask = rng.choice([0, 1])
        top = a if ask == 0 else b
        return mk('ratiofrac', grade, level, f'{c1} : {c2} = {a} : {b}. What fraction are {c1 if ask == 0 else c2}?',
                  {'type': 'fraction', 'value': f'{top}/{a + b}'}, calc=dict(form='tofrac', a=a, b=b, ask=ask),
                  steps=[('Add the parts.', f'{a} + {b} = {a + b}'), (f'{c1 if ask == 0 else c2} is {top} of the parts.', str(top)),
                         (f'The fraction is {top}/{a + b}.', f'{top}/{a + b}')],
                  mistakes=f'{top}/{b if ask == 0 else a}: used the other part, not the total, as the bottom number.',
                  say='A ratio compares part to part. A fraction compares part to whole.', stuck='Draw the bar: one box for each part.')
    n = a + b
    return mk('ratiofrac', grade, level, f'{a}/{n} are apples, the rest pears. apples : pears = {a} : ?', dig(b),
              calc=dict(form='toratio', a=a, n=n),
              steps=[(f'{n} parts in all. {a} are apples.', f'{a}/{n}'), ('The rest are pears.', f'{n} − {a} = {b}'), (f'apples : pears = {a} : {b}.', str(b))],
              mistakes=f'{n}: wrote the total, not the pears.', say='Find the rest first.', stuck=f'Draw {n} boxes. Color {a}. Count the rest.')


def g_ratioprob(grade, level, rng):
    sup = level == 'Support'
    if sup:
        per, g = rng.randint(2, 4), rng.randint(2, 4)
        return mk('ratioprob', grade, level, f'Find the students for {g} teachers.',
                  dig(per * g), P.ratio_table(['teachers', 'students'], [['1', str(per)], [str(g), '?']], arrow=f'× {g}'),
                  calc=dict(form='scale', a=1, b=per, have=g),
                  steps=[(f'1 teacher has {per} students.', f'1 : {per}'), (f'{g} teachers: multiply both by {g}.', f'× {g}'),
                         (f'{per} × {g} = {per * g}.', str(per * g))],
                  mistakes=f'{per + g}: added, not multiplied.', say='Do the same to both sides of the table.',
                  stuck=f'Draw {g} teachers, each with {per} students. Count the students.',
                  ell='Point to each column: "teachers", "students".', tier2='Use counters: one group for each teacher.')
    t = rng.choice(['scale', 'scale', 'share'])
    a, b = rng.sample(range(1, 8), 2)
    if t == 'scale':
        k = rng.randint(2, 6)
        x1, x2 = rng.choice([('red beads', 'blue beads'), ('cows', 'sheep'), ('pens', 'pencils')])
        return mk('ratioprob', grade, level, f'For every {a} {x1} there are {b} {x2}. Find the {x2}.', dig(b * k),
                  P.ratio_table([x1, x2], [[str(a), str(b)], [str(a * k), '?']]), calc=dict(form='scale', a=a, b=b, have=a * k),
                  steps=[(f'{a} → {a * k}: what is the multiplier?', f'× {k}'), ('Do the same to the other side.', f'{b} × {k} = {b * k}'),
                         (f'There are {b * k} {x2}.', str(b * k))],
                  mistakes=f'{b + a * k - a}: added the difference, not multiplied.', say='Same multiplier on both sides.',
                  stuck='Draw arrows on both sides of the table with the same × number.')
    k = rng.randint(2, 6)
    tot = (a + b) * k
    x1, x2 = rng.choice([('cows', 'sheep'), ('boys', 'girls'), ('red counters', 'blue counters')])
    return mk('ratioprob', grade, level, f'{x1} : {x2} = {a} : {b}. There are {tot} in all. How many {x1}?', dig(a * k),
              calc=dict(form='share', a=a, b=b, tot=tot),
              steps=[('Add the parts.', f'{a} + {b} = {a + b}'), ('Find 1 part.', f'{tot} ÷ {a + b} = {k}'), (f'{x1} have {a} parts.', f'{a} × {k} = {a * k}'),
                     (f'There are {a * k} {x1}.', str(a * k))],
              mistakes=f'{tot // a if tot % a == 0 else tot - b}: did not find 1 part first. {b * k}: found the other one.',
              say='How many parts in all? What is 1 part worth?', stuck='Draw a bar with one box for each part. Share the total.')


FOODS = [('Hummus', 'chickpeas', 'g', 'uses'), ('Rice', 'rice', 'g', 'uses'), ('Pancakes', 'flour', 'g', 'use'),
         ('Date cookies', 'dates', 'g', 'use'), ('Soup', 'water', 'mL', 'uses')]


def g_recipe(grade, level, rng):
    sup = level == 'Support'
    dish, what, u, verb = rng.choice(FOODS)
    if sup:
        p0 = rng.choice([1, 2]); k = rng.randint(2, 3); amt = rng.choice([50, 100, 100, 200])
        p1 = p0 * k
        return mk('recipe', grade, level, f'{dish}: find the {what} for {p1} people.', dig(amt * k, unit=u),
                  P.ratio_table(['people', what], [[str(p0), f'{amt} {u}'], [str(p1), '?']], arrow=f'× {k}'),
                  calc=dict(form='scale', p0=p0, amt=amt, p1=p1),
                  steps=[(f'{p0} → {p1} people: × {k}.', f'× {k}'), (f'Multiply the {what} by {k} too.', f'{amt} × {k} = {amt * k}'), (f'{amt * k} {u}.', f'{amt * k} {u}')],
                  mistakes=f'{amt + p1 - p0}: added, not multiplied. Every amount is multiplied by the same number.',
                  say='Every ingredient is multiplied by the same number.', stuck=f'Count in {amt}s, once for each group of {p0}.',
                  ell='Point to the arrows: "times".', tier2='Use the table and a multiplication chart.')
    t = rng.choice(['up', 'down', 'mixed', 'most'])
    if t == 'up':
        p0 = rng.choice([2, 4, 5]); k = rng.randint(2, 4); amt = rng.choice([30, 40, 60, 120, 150, 250, 300])
        p1 = p0 * k; ans = amt * k
        st = [(f'{p0} → {p1}: × {k}.', f'× {k}'), (f'{amt} × {k} = {ans}.', f'{ans} {u}')]
    elif t == 'down':
        k = rng.randint(2, 4); p1 = rng.choice([2, 3, 5]); p0 = p1 * k; ans = rng.choice([20, 25, 30, 40, 60, 90]); amt = ans * k
        st = [(f'{p0} → {p1}: ÷ {k}.', f'÷ {k}'), (f'{amt} ÷ {k} = {ans}.', f'{ans} {u}')]
    elif t == 'mixed':
        p0 = 4; p1 = rng.choice([6, 10, 14]); amt = rng.choice([100, 200, 400, 120]); one = amt // 4
        ans = one * p1
        st = [(f'Find 1 person: {amt} ÷ 4.', f'{one} {u}'), (f'× {p1} for {p1} people.', f'{one} × {p1} = {ans}')]
    else:
        n = rng.choice([4, 6, 8]); amt = rng.choice([30, 50, 60]); k = rng.randint(2, 5); have = amt * k
        ans = n * k
        return mk('recipe', grade, level, f'{n} date cookies use {amt} g of dates. How many cookies can {have} g make?', dig(ans),
                  calc=dict(form='most', n=n, amt=amt, have=have),
                  steps=[(f'How many {amt} g in {have} g?', f'{have} ÷ {amt} = {k}'), (f'Make the recipe {k} times.', f'{n} × {k} = {ans}'),
                         (f'{ans} cookies.', str(ans))],
                  mistakes=f'{k}: found how many times, not how many cookies.', say='How many times does the recipe fit?',
                  stuck=f'Count in {amt}s up to {have}.')
    st.append((f'The answer is {ans} {u}.', f'{ans} {u}'))
    return mk('recipe', grade, level, f'{dish} for {p0} people {verb} {amt} {u} of {what}. Find the {what} for {p1} people.', dig(ans, unit=u),
              calc=dict(form='scale', p0=p0, amt=amt, p1=p1), steps=st,
              mistakes=f'{amt + p1 - p0}: added the extra people, not multiplied.', say='Multiply or divide every amount by the same number.',
              stuck='Find the amount for 1 person first.' if t == 'mixed' else 'Make a ratio table with arrows on both sides.')


ITEMS = [('pens', 'pen'), ('notebooks', 'notebook'), ('juices', 'juice'), ('tickets', 'ticket'), ('bread rolls', 'roll')]


def g_proportion(grade, level, rng):
    sup = level == 'Support'
    if sup:
        n, p = rng.randint(3, 5), rng.randint(2, 6)
        return mk('proportion', grade, level, f'Find the cost of {n} notebooks.', dig(n * p, prefix='QR'),
                  P.notebooks(n, p), calc=dict(form='unit', n0=1, c0=p * 100, n1=n, pic='books'),
                  steps=[(f'Each notebook is QR {p}.', f'QR {p}'), (f'{n} notebooks: × {n}.', f'{p} × {n} = {n * p}'), (f'QR {n * p}.', f'QR {n * p}')],
                  mistakes=f'{n + p}: added, not multiplied.', say=f'Count in {p}s, once for each notebook.',
                  stuck='Touch each notebook and count in its price.', ell='Point to each price tag.', tier2='Use play money: QR coins.')
    many, one = rng.choice(ITEMS)
    t = rng.choice(['int', 'int', 'dec'])
    n0 = rng.randint(2, 5)
    if t == 'int':
        unit_c = rng.randint(2, 15) * 100
    else:
        unit_c = rng.choice([25, 35, 45, 55, 60, 67, 75, 80, 85, 95, 120, 150])
    c0 = unit_c * n0
    n1 = rng.choice([x for x in range(2, 16) if x != n0 and (x % n0 == 0 or n0 % x == 0 or t == 'int')])
    c1 = unit_c * n1
    f0, f1 = n_(Fraction(c0, 100)), n_(Fraction(c1, 100))
    if t == 'dec':
        f0, f1 = f'{c0 / 100:.2f}', f'{c1 / 100:.2f}'
    return mk('proportion', grade, level, f'{n0} {many} cost QR {f0}. Find the cost of {n1} {many}.', {'type': 'digits', 'value': f1, 'prefix': 'QR'},
              calc=dict(form='unit', n0=n0, c0=c0, n1=n1, dec=t == 'dec'),
              steps=[(f'Find 1 {one}: ÷ {n0}.', f'QR {f0} ÷ {n0} = QR {unit_c / 100:.2f}' if t == 'dec' else f'{f0} ÷ {n0} = {unit_c // 100}'),
                     (f'Then × {n1}.', f'× {n1}'), (f'{n1} {many} cost QR {f1}.', f'QR {f1}')],
              mistakes='Added the extra items, not multiplied. Or forgot to find 1 first.', say='Find the cost of 1 first. Then multiply.',
              stuck='Make a ratio table: items and cost.')


def g_scaledraw(grade, level, rng):
    sup = level == 'Support'
    if sup:
        k = rng.choice([2, 3, 5]); L = rng.randint(3, 7)
        return mk('scaledraw', grade, level, 'How long is the real line?', dig(k * L, unit='cm'),
                  P.grid_line(L + 2, L, f'1 square = {k} cm', cell=34), calc=dict(form='line', k=k, pic='line'),
                  steps=[('Count the squares under the line.', f'{L} squares'), (f'Each square is {k} cm.', f'{L} × {k}'), (f'The line is {k * L} cm.', f'{k * L} cm')],
                  mistakes=f'{L}: counted the squares only.', say=f'Count the squares. Each one is {k} cm.',
                  stuck=f'Write {k} in each square along the line. Count in {k}s.', ell='Point to each square as you count.', tier2='Count in steps with a number line.')
    t = rng.choice(['plan', 'plan', 'back'])
    k = rng.choice([2, 4, 5, 10])
    if t == 'plan':
        L, W = rng.randint(4, 8), rng.randint(2, 4)
        side = rng.choice(['length', 'width'])
        n = L if side == 'length' else W
        return mk('scaledraw', grade, level, f'This is a plan of a room. Find the real {side}.', dig(k * n, unit='m'),
                  P.grid_rect(L + 2, W + 2, L, W, f'1 square = {k} m', cell=34), calc=dict(form='plan', k=k, side=side, pic='rect'),
                  steps=[(f'Count the squares along the {side}.', f'{n} squares'), (f'Each square is {k} m.', f'{n} × {k}'), (f'The {side} is {k * n} m.', f'{k * n} m')],
                  mistakes=f'{n}: counted squares and did not multiply. {k * (L if side == "width" else W)}: used the other side.',
                  say='Count the squares on one side. Multiply by the scale.', stuck=f'Count in {k}s along the side.')
    n = rng.randint(3, 9)
    return mk('scaledraw', grade, level, f'Each square is {k} m. How many squares show a wall {k * n} m long?', dig(n, unit='squares'),
              calc=dict(form='back', k=k, real=k * n),
              steps=[(f'How many {k}s in {k * n}?', f'{k * n} ÷ {k}'), (f'{k * n} ÷ {k} = {n}.', str(n)), (f'{n} squares.', f'{n} squares')],
              mistakes=f'{k * n * k}: multiplied, not divided.', say=f'Each square is {k} m. Share the length into {k}s.',
              stuck=f'Count in {k}s to {k * n}. Count the jumps.')


def g_scalefactor(grade, level, rng):
    sup = level == 'Support'
    if sup:
        a, b = rng.randint(2, 3), rng.randint(1, 2); k = 2
        return mk('scalefactor', grade, level, 'Scale factor 2: find the new long side.', dig(a * k, unit='squares'),
                  P.grid_rect(a + 3, b + 2, a, b, cell=40), calc=dict(form='enlarge', k=k, pic='rect', side='length'),
                  steps=[('Count the long side.', f'{a} squares'), ('Scale factor 2: double it.', f'{a} × 2 = {a * 2}'), (f'{a * 2} squares.', f'{a * 2} squares')],
                  mistakes=f'{a + 2}: added 2, not multiplied by 2.', say='Scale factor 2: every side is 2 times as long.',
                  stuck='Build it with cubes, then build one twice as long.', ell='Say "2 times as long".', tier2='Draw it on squared paper.')
    t = rng.choice(['enlarge', 'find', 'back'])
    if t == 'enlarge':
        L, W, k = rng.randint(3, 9), rng.randint(2, 6), rng.randint(2, 5)
        if W >= L: L, W = W + 1, L
        side = rng.choice(['long', 'short'])
        n = L if side == 'long' else W
        return mk('scalefactor', grade, level, f'Enlarge the rectangle by scale factor {k}. Find the new {side} side.', dig(n * k, unit='cm'),
                  P.labelled_rect(L, W), calc=dict(form='enlarge', k=k, pic='rect', side='length' if side == 'long' else 'width'),
                  steps=[(f'The {side} side is {n} cm.', f'{n} cm'), (f'Multiply by {k}.', f'{n} × {k} = {n * k}'), (f'The new {side} side is {n * k} cm.', f'{n * k} cm')],
                  mistakes=f'{n + k}: added {k}, not multiplied.', say=f'Scale factor {k}: every side is {k} times as long.',
                  stuck='Write × k next to each side.')
    if t == 'find':
        a, b, k = rng.randint(1, 3), rng.randint(1, 2), rng.randint(2, 3)
        return mk('scalefactor', grade, level, 'P is enlarged to make Q. Find the scale factor.', dig(k),
                  P.two_shapes(a, b, k), calc=dict(form='find', pic='PQ'),
                  steps=[('Count a side of P.', f'{a} squares'), ('Count the same side of Q.', f'{a * k} squares'), (f'{a} × ? = {a * k}.', f'{a} × {k} = {a * k}'),
                         (f'The scale factor is {k}.', str(k))],
                  mistakes=f'{a * k - a}: found the difference, not how many times.', say='How many times as long is each side?',
                  stuck='Count the squares on the same side of each shape.')
    n, k = rng.randint(2, 9), rng.randint(2, 5)
    return mk('scalefactor', grade, level, f'A shape was enlarged by scale factor {k}. A new side is {n * k} cm. Find the old side.', dig(n, unit='cm'),
              calc=dict(form='back', k=k, new=n * k),
              steps=[('Go back: divide by the scale factor.', f'÷ {k}'), (f'{n * k} ÷ {k} = {n}.', str(n)), (f'The old side was {n} cm.', f'{n} cm')],
              mistakes=f'{n * k * k}: multiplied again, not divided.', say='Going back to the small shape: divide.', stuck='Draw both shapes. Which is smaller?')


def g_powers(grade, level, rng):
    sup = level == 'Support'
    if sup or rng.random() < .6:
        n = rng.randint(2, 5 if sup else 12)
        return mk('powers', grade, level, f'{n}² =', dig(n * n), I.svg.dot_array(n, n, 10, 28) if sup else '', calc=dict(n=n, p=2),
                  steps=[(f'{n}² means {n} × {n}.', f'{n} × {n}'), (f'{n} × {n} = {n * n}.', str(n * n))],
                  mistakes=f'{2 * n}: did {n} × 2, not {n} × {n}.', say=f'Squared: {n} rows of {n}.', stuck='Draw the square of dots and count.')
    n = rng.randint(2, 5)
    return mk('powers', grade, level, f'{n}³ =', dig(n ** 3), calc=dict(n=n, p=3),
              steps=[(f'{n}³ means {n} × {n} × {n}.', f'{n} × {n} × {n}'), (f'{n} × {n} = {n * n}.', str(n * n)), (f'{n * n} × {n} = {n ** 3}.', str(n ** 3))],
              mistakes=f'{3 * n}: did {n} × 3.', say=f'Cubed: {n} × {n} × {n}.', stuck='Build a cube with linking cubes.')


GEN = {'rule': g_rule, 'brackets': g_brackets, 'orderops': g_orderops, 'writeexpr': g_writeexpr, 'pairs': g_pairs,
       'formeq': g_formeq, 'formexpr': g_formexpr, 'formula': g_formula, 'solve1': g_solve1, 'solve2': g_solve2,
       'twounk': g_twounk, 'subst': g_subst, 'twoseq': g_twoseq, 'ratiosym': g_ratiosym, 'ratiolang': g_ratiolang,
       'ratiofrac': g_ratiofrac, 'ratioprob': g_ratioprob, 'recipe': g_recipe, 'proportion': g_proportion,
       'scaledraw': g_scaledraw, 'scalefactor': g_scalefactor, 'powers': g_powers}


def make(skill, grade, level, rng, title=''):
    if skill not in GEN: raise NotImplementedError(skill)
    return GEN[skill](grade, level, rng)


# ---------------------------------------------------------------- review domains
PAT_UNITS = {'PK': ['AB'], 'K': ['AB', 'ABC', 'ABB'], 'G1': ['ABC', 'ABB', 'AABB', 'AAB'], 'G2': ['ABB', 'AABB', 'ABC', 'ABBC']}
PAT_SHAPES = [('circle', 'red'), ('square', 'blue'), ('triangle', 'green'), ('star', 'yellow'), ('diamond', 'purple')]
PAT_NAME = {'circle': 'circle', 'square': 'square', 'triangle': 'triangle', 'star': 'star', 'diamond': 'diamond'}


def r_patterns(grade, level, rng):
    """Circle the row with the right shape in the box: 3 rows of the same pattern, each with a different shape in the
    dashed "next" box (the shape that repeats, a shape from the pattern in the wrong place, a new shape). The rows are
    the same size, stacked at one scale (the choices ARE the question)."""
    sup = level == 'Support'
    units = PAT_UNITS.get(grade, PAT_UNITS['G2'])
    u = rng.choice(units[:2] if sup else units)
    letters = sorted(set(u))
    pick = rng.sample(PAT_SHAPES, len(letters) + 1)
    m = dict(zip(letters, pick))
    L = len(u)
    reps = 2
    n_shown = min(6, L * reps + (rng.randint(0, L - 1) if not sup else 0))
    shown = (u * 4)[:n_shown]
    nxt = u[len(shown) % L]
    seq = [m[c] for c in shown]
    right = m[nxt]
    wrong = [m[c] for c in letters if c != nxt] + [pick[-1]]
    cands = [right] + wrong[:2]
    rng.shuffle(cands)
    opts = [P.pattern_row(seq, r=24, cand=cd) for cd in cands]
    name = lambda c: PAT_NAME[m[c][0]]
    return mk('patterns', grade, level, 'Circle the row that is right.',
              {'type': 'circle', 'options': opts, 'right': cands.index(right), 'stack': True},
              calc=dict(unit=u, shown=len(shown)),
              read='Say the pattern. Which shape comes next in the box? Circle the row that is right.',
              steps=[('Say the pattern out loud.', ', '.join(name(c) for c in u) + ' …'),
                     (f'The part that repeats is {", ".join(name(c) for c in u)}.', u),
                     ('What came last? What comes after it?', name(shown[-1]) + ' → ?'),
                     (f'Next is the {name(nxt)}. Circle that row.', name(nxt))],
              mistakes='A row with the same shape as the last one: did not see the repeat. A row with a new shape: the pattern only uses its own shapes.',
              say='Read the pattern with me, touching each shape. Then check the box in each row.',
              stuck='Clap or say the pattern. Build it with shape blocks.',
              ell='Say the shape names together; accept pointing to a row.', tier2='Build the pattern with real shapes, then add the next one.')


def r_missing(grade, level, rng):
    sup = level == 'Support'
    gi = G.index(grade)
    t = rng.choice(['add', 'add', 'sub'])
    if sup or gi <= 2:
        tot = rng.randint(6, 10) if sup else rng.randint(8, 20)
        a = rng.randint(2, tot - 2)
    elif gi == 3:
        tot = rng.randint(30, 100); a = rng.randint(10, tot - 5)
    else:
        tot = rng.randint(200, 1000); a = rng.randint(50, tot - 20)
    b = tot - a
    pic = ''
    if t == 'add':
        pr = f'{a} + ? = {tot}'
        if sup: pic = P.frame_missing(a, tot, cell=44 if tot <= 10 else 38)
        st = [(f'Start at {a}. Count on to {tot}.', f'{a} → {tot}'), (f'{tot} − {a} = {b}.', str(b)), (f'{a} + {b} = {tot}. The answer is {b}.', str(b))]
        mis = f'{tot + a}: added the two numbers.'
    else:
        pr = f'{tot} − ? = {a}'
        if sup: pic = P.frame_take(tot, b, cell=44 if tot <= 10 else 38)
        st = [(f'{tot} take away some leaves {a}.', f'{tot} − ? = {a}'), (f'Count from {a} up to {tot}.', f'{tot} − {a} = {b}'), (f'The answer is {b}.', str(b))]
        mis = f'{tot + a}: added. {a}: copied the answer.'
    return mk('missing', grade, level, f'{pr}', dig(b), pic, calc=dict(eq=pr, pic='frames' if sup else ''),
              read=f'{pr.replace("?", "what").replace("+", "plus").replace("−", "minus").replace("=", "equals")}?',
              steps=st, mistakes=mis, say='What number makes it true? Count on from the smaller number.',
              stuck='Use a ten frame: fill the first number, count the empty spaces to the total.',
              ell='Point to the ? and say "what number?"', tier2='Use counters and a ten frame.')


def r_sequences(grade, level, rng):
    sup = level == 'Support'
    gi = G.index(grade)
    if sup:
        d = rng.choice([2, 5, 10]); start = d * rng.randint(1, 4)
        seq = [start + i * d for i in range(4)]
    elif gi <= 3:
        d = rng.choice([3, 4, 8, 50, 100]); start = d * rng.randint(1, 5)
        back = rng.random() < .3
        seq = [start + d * 5 - i * d for i in range(4)] if back else [start + i * d for i in range(4)]
    else:
        d = rng.choice([6, 7, 9, 11, 12, 25, 250]); start = rng.randint(1, 50)
        back = rng.random() < .4
        seq = [start + d * 6 - i * d for i in range(4)] if back else [start + i * d for i in range(4)]
    dd = seq[1] - seq[0]
    cells = [f'{x:,}' for x in seq[:3]] + ['?']
    return mk('sequences', grade, level, 'What comes next?', dig(seq[3]), P.jump_track(cells, cw=96 if seq[3] >= 1000 else 84),
              calc=dict(seq=seq[:3], find=4),
              steps=[(f'Find the jump: {seq[0]:,} to {seq[1]:,}.', f'{"+" if dd > 0 else "−"} {abs(dd)}'), ('The jump is the same each time.', f'{seq[1]:,} → {seq[2]:,}'),
                     (f'{seq[2]:,} {"+" if dd > 0 else "−"} {abs(dd)} = {seq[3]:,}.', f'{seq[3]:,}')],
              mistakes=f'{seq[2] + (1 if dd > 0 else -1):,}: counted on 1. {seq[2] - dd:,}: jumped the wrong way.',
              say='How much does it jump each time?', stuck='Write the jump between each pair of numbers.',
              ell='Point to each number. Say "jump".', tier2='Use a number line or hundred square.')


def r_expressions(grade, level, rng):
    sup = level == 'Support'
    gi = G.index(grade)
    t = rng.choice(['factor', 'compare'] if gi <= 4 or sup else ['factor', 'ops', 'brackets'])
    if t == 'factor':
        a, x = rng.randint(2, 5 if sup else 9), rng.randint(2, 5 if sup else 9)
        pr = f'{a} × ? = {a * x}'
        return mk('expressions', grade, level, pr, dig(x), I.svg.dot_array(a, x, 11, 30) if sup else '', calc=dict(eq=pr),
                  read=f'{a} times what equals {a * x}?',
                  steps=[(f'Count in {a}s to {a * x}.', ', '.join(str(a * i) for i in range(1, x + 1))), (f'That is {x} jumps.', str(x)), (f'{a} × {x} = {a * x}. The answer is {x}.', str(x))],
                  mistakes=f'{a * x - a}: subtracted, not divided.', say=f'{a} times what is {a * x}?', stuck=f'Count in {a}s on your fingers.',
                  ell='Point to the ?: "what number?"', tier2='Use the array: count the dots in one row.')
    if t == 'compare':
        a, k = rng.randint(3, 9), rng.randint(2, 6)
        pr = f'{a * k} is {k} times as many as ?'
        return mk('expressions', grade, level, pr, dig(a), calc=dict(eq=f'{k} × ? = {a * k}'),
                  read=f'{a * k} is {k} times as many as what?',
                  steps=[(f'{k} times what makes {a * k}?', f'{k} × ? = {a * k}'), (f'Divide: {a * k} ÷ {k}.', f'= {a}'), (f'The answer is {a}.', str(a))],
                  mistakes=f'{a * k * k}: multiplied, not divided.', say='Times as many: draw the bars.',
                  stuck=f'Draw 1 bar for ?, and {k} bars that make {a * k}.')
    if t == 'ops':
        a, b, c = rng.randint(2, 20), rng.randint(2, 9), rng.randint(2, 9)
        e = f'{a} + {b} × {c}'
        v = a + b * c
        return mk('expressions', grade, level, f'{e} =', dig(v), calc=dict(expr=e),
                  steps=[('× before +.', f'{b} × {c} = {b * c}'), ('Then add.', f'{a} + {b * c} = {v}'), (f'The answer is {v}.', str(v))],
                  mistakes=f'{(a + b) * c}: worked from left to right.', say='× and ÷ before + and −.', stuck='Underline the × part. Do it first.')
    a, b, c = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 6)
    e = f'({a} + {b}) × {c}'
    v = (a + b) * c
    return mk('expressions', grade, level, f'{e} =', dig(v), calc=dict(expr=e),
              steps=[('Parentheses first.', f'{a} + {b} = {a + b}'), ('Then multiply.', f'{a + b} × {c} = {v}'), (f'The answer is {v}.', str(v))],
              mistakes=f'{a + b * c}: did not do the parentheses first.', say='Parentheses first.', stuck='Cover everything but the parentheses.')


RGEN = {'patterns': r_patterns, 'missing': r_missing, 'sequences': r_sequences, 'expressions': r_expressions}


def review(domain, grade, level, rng):
    if domain not in RGEN: raise NotImplementedError(domain)
    it = RGEN[domain](grade, level, rng)
    it['domain'] = domain
    return it


# ---------------------------------------------------------------- solve: the answer again, from calc and the picture
def _count(pic, k):
    return len(re.findall(rf'data-k="{re.escape(k)}"', pic or ''))


def _eq_solve(eq, v='?'):
    """Solve a linear equation in one unknown: g(x) = left - right is A x + B, so x = -B / A (two evaluations)."""
    l, r = eq.split('=')
    def val(side, x):
        if v == '?': return _ev(side.replace('?', f'({x})'))
        s = re.sub(rf'(\d)\s*{v}\b', rf'\1 × ({x})', side)
        return _ev(re.sub(rf'\b{v}\b', f'({x})', s))
    g0 = val(l, 0) - val(r, 0)
    g1 = val(l, 1) - val(r, 1)
    return -g0 / (g1 - g0)


def _opt_right(it, value):
    return it['answer']['options'].index(value)


def solve(it):
    c, sk, pic = it['calc'], it['skill'], it.get('picture', '')
    a = it['answer']
    if sk in ('rule', 'sequences'):
        seq = c['seq']
        if len(seq) >= 2:
            d = seq[1] - seq[0]
            if len(seq) >= 3 and seq[2] - seq[1] != d: raise ValueError('not a constant jump')
            nxt = seq[-1]
            for _ in range(c['find'] - len(seq)): nxt += d
            if pic: assert _count(pic, 'cell') == c['find'], 'track cells'
            return n_(nxt)
        x = seq[0]
        for _ in range(c['find'] - 1):
            x = x + c['k'] if c['op'] == '+' else x - c['k'] if c['op'] == '−' else x * c['k']
        return n_(x)
    if sk in ('brackets', 'orderops') or (sk == 'expressions' and 'expr' in c):
        if c.get('pic') == 'plus_array':
            add, dots = _count(pic, 'add'), _count(pic, 'dot')
            rows = len(set(re.findall(r'data-row="(\d+)"', pic)))
            m = re.match(r'(\d+) \+ (\d+) × (\d+)', c['expr'])
            assert (add, rows, dots) == (int(m.group(1)), int(m.group(2)), int(m.group(2)) * int(m.group(3))), 'picture counts'
            return n_(add + dots)
        return n_(_ev(c['expr']))
    if sk == 'expressions' or sk == 'missing':
        if c.get('pic') == 'frames':
            have, need = _count(pic, 'have'), _count(pic, 'need')
            left, gone = _count(pic, 'left'), _count(pic, 'gone')
            return n_(need if '+' in c['eq'] else gone)
        return n_(_eq_solve(c['eq']))
    if sk == 'writeexpr':
        if c['form'] == 'times': return n_(c['m'])
        if c['form'] == 'addmul_v':
            red, blue = _count(pic, 'red'), _count(pic, 'blue')
            groups = len(re.findall(r'stroke-dasharray="6 4"', pic))
            assert (red, blue, groups) == (c['a'] * c['m'], c['b'] * c['m'], c['m'])
            return n_(red + blue)
        if c['form'] in ('addmul', 'submul'):
            if c['form'] == 'addmul' and pic:
                assert _count(pic, 'red') == c['a'] * c['m'] and _count(pic, 'blue') == c['b'] * c['m']
            target = (c['a'] + c['b']) * c['m'] if c['form'] == 'addmul' else (c['a'] - c['b']) * c['m']
            hits = [i for i, o in enumerate(c['opts']) if _ev(o) == target and '(' in o]
            return hits[0]
    if sk == 'pairs':
        if c['op'] == '+': return n_(c['n'] - c['a'])
        if c['op'] == '×': return n_(Fraction(c['n'], c['a']))
        if c['op'] == 'count+': return n_(len([(x, c['n'] - x) for x in range(c['n'] + 1)]))
        if c['op'] == 'pick−':
            for i, o in enumerate(c['opts']):
                p, q = map(int, re.findall(r'-?\d+', o))
                if p - q == c['d']: return i
    if sk in ('formeq', 'formexpr'):
        if c['form'] == 'cubes_d':
            k, cc = _count(pic, 'cube'), _count(pic, 'one')
            if sk == 'formeq': return n_(k)
            return n_(k if c['ask'] == 'k' else cc)
        if c['form'] == 'cubes':
            k, cc = (_count(pic, 'cube'), _count(pic, 'one'))
            assert (k, cc) == (c['k'], c['c'])
            want = (f'{k}x' if k > 1 or sk == 'formeq' else 'x') + f' + {cc}' + (f' = {c["tot"]}' if sk == 'formeq' else '')
            return c['opts'].index(want)
        if c['form'] == 'bar':
            if pic: assert _count(pic, 'part') == c['k']
            return c['opts'].index(f'{c["k"]}{c["v"]} = {c["tot"]}')
        if c['form'] == 'think':
            return c['opts'].index(f'{c["k"]}{c["v"]} + {c["c"]} = {c["tot"]}')
        if c['form'] == 'simplify':
            return c['opts'].index(f'{c["a"] + c["b"]}' + re.search(r'[a-z]', a['options'][0]).group(0) + f' + {c["c"]}')
        # words: test each option with the story numbers (v = 10)
        nums = [int(x) for x in re.findall(r'\d+', it['prompt'])]
        d = nums[-1] if nums else 0
        target = {'more': 10 + d, 'less': 10 - d, 'times': d * 10}[c['form']]
        hits = [i for i, o in enumerate(c['opts']) if _ev(re.sub(r'(\d)([a-z])', r'\1 × \2', o).replace(re.search(r'[a-z]', o).group(0), '10')) == target]
        assert len(hits) == 1, hits
        return hits[0]
    if sk == 'formula':
        if c.get('pic') == 'sqc':
            assert _count(pic, 'sq') == c['s']
            return n_(_count(pic, 'dot'))
        if c['form'] == 'ks': return n_(c['k'] * c['s'])
        if c['form'] == 'lw': return n_(c['l'] * c['w'])
        return n_(c['k'] * c['h'] + c['c'])
    if sk in ('solve1', 'solve2'):
        return n_(_eq_solve(c['eq'], c['v']))
    if sk == 'twounk':
        if c['form'] == 'diff':
            b = Fraction(c['tot'] - c['d'], 2)
            return n_(b if c['want'] == 'b' else b + c['d'])
        unit = Fraction(c['tot'], c['k'] + 1)
        return n_(unit if c['want'] == c['small'] else unit * c['k'])
    if sk == 'subst':
        e = c['expr']
        if c.get('pic') == 'cubes':
            k, ones = _count(pic, 'cube'), _count(pic, 'one')
            key = int(re.search(r'a = (\d+)', pic).group(1))
            return n_(k * key + ones)
        for var, val in c['vals'].items():
            e = re.sub(rf'(\d){var}', rf'\1 × {val}', e)
        return n_(_ev(e))
    if sk == 'twoseq':
        A = [c['k1'] * i for i in range(c['n'])]
        B = [c['k2'] * i for i in range(c['n'])]
        if c['form'] == 'next': return n_(B[-1])
        ratios = {Fraction(y, x) for x, y in zip(A[1:], B[1:])}
        assert len(ratios) == 1
        return n_(ratios.pop())
    if sk == 'ratiosym':
        if c['form'] == 'pic':
            return n_((_count(pic, c['first']), _count(pic, c['second']))[c['ask']])
        return c['opts'].index(f'{c["b"]} : {c["a"]}')
    if sk == 'ratiolang':
        if c['form'] == 'pic': return n_(Fraction(_count(pic, 'circle'), _count(pic, 'star')))
        if c['form'] == 'simplify': return n_(Fraction(c['big'], c['small']))
        return n_(Fraction(c['total'], c['per']))
    if sk == 'ratiofrac':
        if c['form'] == 'pic':
            fb = Fraction(_count(pic, 'blue'), _count(pic, 'blue') + _count(pic, 'green'))
            return f'{_count(pic, "blue")}/{_count(pic, "blue") + _count(pic, "green")}'
        if c['form'] == 'tofrac':
            return f'{(c["a"], c["b"])[c["ask"]]}/{c["a"] + c["b"]}'
        return n_(c['n'] - c['a'])
    if sk == 'ratioprob':
        if c['form'] == 'scale': return n_(Fraction(c['b'] * c['have'], c['a']))
        return n_(Fraction(c['tot'] * c['a'], c['a'] + c['b']))
    if sk == 'recipe':
        if c['form'] == 'most': return n_(Fraction(c['have'], c['amt']) * c['n'])
        return n_(Fraction(c['amt'], c['p0']) * c['p1'])
    if sk == 'proportion':
        if c.get('pic') == 'books':
            n = _count(pic, 'book')
            p = int(re.search(r'QR (\d+)', pic).group(1))
            return n_(n * p)
        cents = Fraction(c['c0'], c['n0']) * c['n1']
        return f'{cents / 100:.2f}' if c.get('dec') else n_(cents / 100)
    if sk == 'scaledraw':
        if c.get('pic') == 'line':
            return n_(int(re.search(r'data-len="(\d+)"', pic).group(1)) * c['k'])
        if c.get('pic') == 'rect':
            m = re.search(r'data-w="(\d+)" data-h="(\d+)"', pic)
            return n_(int(m.group(1 if c['side'] == 'length' else 2)) * c['k'])
        return n_(Fraction(c['real'], c['k']))
    if sk == 'scalefactor':
        if c['form'] == 'enlarge':
            m = re.search(r'data-w="(\d+)" data-h="(\d+)"', pic)
            return n_(int(m.group(1 if c['side'] == 'length' else 2)) * c['k'])
        if c['form'] == 'find':
            p = re.search(r'data-k="P" data-w="(\d+)" data-h="(\d+)"', pic)
            q = re.search(r'data-k="Q" data-w="(\d+)" data-h="(\d+)"', pic)
            k1, k2 = Fraction(int(q.group(1)), int(p.group(1))), Fraction(int(q.group(2)), int(p.group(2)))
            assert k1 == k2
            return n_(k1)
        return n_(Fraction(c['new'], c['k']))
    if sk == 'powers':
        return n_(c['n'] ** c['p'])
    if sk == 'patterns':
        # read the shapes of each row; the next shape repeats the first L shapes of the pattern
        L = len(c['unit'])
        good = []
        for i, o in enumerate(a['options']):
            shapes = re.findall(r'data-k="([a-z]+)-[a-z]+"', o)
            cand = re.search(r'data-k="cand-([a-z]+)"', o).group(1)
            shapes = [x for x in shapes if x != 'cand']
            assert len(shapes) == c['shown'] and all(shapes[j] == shapes[j % L] for j in range(len(shapes)))
            if cand == shapes[len(shapes) % L]: good.append(i)
        assert len(good) == 1, good
        return good[0]
    raise KeyError(sk)
