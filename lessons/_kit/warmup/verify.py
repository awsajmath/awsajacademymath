"""Recompute every answer on every warm-up and homework paper with code, and check the words (warmups-all).

python3 -m warmup.verify [--grade G2] [--bank measure] [slug ...]
For each lesson, level (Core, Support) and paper (warm-up, homework), straight from the scheduler (the same items the
render writes):
  facts     the Quick facts: the expression is worked out again (+, −, ×, ÷ in its three forms, ½ of, counts, counts on);
  bank      every bank item: bank.solve(item) (from item['calc'], code apart from the generator) must equal the answer;
  check     the lesson's Check: its answer is lesson data; it is recomputed when the question is plain arithmetic
            (a + b, a − b, a × b, a ÷ b, < > =), else counted as "lesson data";
  shape     choice/circle: the right index is in range, the options differ; digits: the value has only digits , . : -;
  words     no em dash, "test", "TA", "rung", and no UK spellings in anything a student or teacher reads.
Prints the counts and every failure; exit 1 when anything fails. Fallback items (a bank not written yet) are counted.
"""
import re
import sys
from collections import Counter
from fractions import Fraction

from . import bank as B
from . import catalog as C
from . import checkcard as K
from . import scheduler as S
from . import fit as FIT
from . import fluency as F
from . import render as R

UK = re.compile(r'\b(colour|centre|metre|litre|grey|favourite|recognise|organise|realise|practise|neighbour|behaviour|'
                r'programme|maths|millimetre|centimetre|kilometre|millilitre|travelled|labelled|cheque|analyse|'
                r'pence|pound|tonne|autumn|rubbish|trolley|holiday|aeroplane)\w*', re.I)
BAD = [(re.compile('—'), 'em dash'), (re.compile(r'\btests?\b', re.I), '"test"'), (re.compile(r'\bTA\b'), '"TA"'),
       (re.compile(r'\brungs?\b', re.I), '"rung"'), UK and (UK, 'UK spelling')]


def num(s):
    s = str(s).replace(',', '').replace('−', '-').strip()
    if ' ' in s and '/' in s:
        w, f = s.split(' '); return int(w) + Fraction(f)
    if '/' in s: return Fraction(s)
    return Fraction(s)


def chk_eval(src):
    """Work out a mental item's chk: + - * / on numbers, cmp(a, b) -> '<' '>' '=', rnd(v, to) (half up),
    frac(n, d), words(n) -> n after checking the printed words spell n. Nothing else is allowed."""
    import ast, operator as op
    ops = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv, ast.USub: op.neg}
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return Fraction(str(n.value))
        if isinstance(n, ast.BinOp) and type(n.op) in ops: return ops[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in ops: return ops[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            a = [ev(x) for x in n.args]
            if n.func.id == 'cmp': return '<' if a[0] < a[1] else '>' if a[0] > a[1] else '='
            if n.func.id == 'rnd':
                q = a[0] / a[1]; return (q.numerator * 2 + q.denominator) // (2 * q.denominator) * a[1]
            if n.func.id == 'frac': return a[0] / a[1]
            if n.func.id == 'words': return a[0]
        raise ValueError(ast.dump(n))
    return ev(ast.parse(src, mode='eval'))


def fact_answer(f):
    e, form = f['expr'], f.get('form', '')
    if 'chk' in f:
        v = chk_eval(f['chk'])
        if f['chk'].startswith('words('):
            from .cpv_words import words
            if words(int(v)) not in e: raise ValueError('the words do not spell the answer')
        return v
    if form == 'count': return Fraction(f['pic'][1])
    if isinstance(e, (tuple, list)): return Fraction(e[0]) / Fraction(e[1])
    if form == 'seq':
        n = [num(x) for x in e.strip(',').split(',')]; return n[-1] + (n[1] - n[0])
    if e.startswith('½ of'): return num(e[4:]) / 2
    for op, fn in ((' + ', lambda a, b: a + b), (' − ', lambda a, b: a - b), (' × ', lambda a, b: a * b), (' ÷ ', lambda a, b: a / b)):
        if op in e:
            a, b = e.split(op); return fn(num(a), num(b))
    raise ValueError(e)


def plain(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(h or ''))).strip()


def check_recompute(it):
    """A Check whose question is plain arithmetic or a comparison: work it out. None when it is not."""
    a = it['answer']
    t = plain(it['prompt'] + ' ' + re.sub(r'<svg\b.*?</svg>', ' ', a['work'], flags=re.S)).replace('___', '?')
    m = re.search(r'(-?[\d,.]+)\s*([+−×÷-])\s*(-?[\d,.]+)\s*=\s*\?', t)
    if m and len(a.get('box_answers') or []) == 1:
        x, op, y = num(m.group(1)), m.group(2), num(m.group(3))
        v = {'+': x + y, '−': x - y, '-': x - y, '×': x * y, '÷': x / y if y else None}[op]
        return v == num(a['box_answers'][0]) if re.fullmatch(r'-?[\d,.]+', a['box_answers'][0]) else None
    m = re.search(r'(-?[\d,.]+)\s*\?\s*(-?[\d,.]+)', t)
    if m and a['value'] in '<>=' and a['value']:
        x, y = num(m.group(1)), num(m.group(2))
        return a['value'] == ('<' if x < y else '>' if x > y else '=')
    return None


def item_answer(it):
    a = it['answer']
    return a['right'] if a['type'] in ('choice', 'circle') else a['value']


def words(it):
    t = ' '.join([it.get('prompt', ''), it.get('read_aloud', ''), it.get('mistakes', '') if isinstance(it.get('mistakes'), str) else '',
                  ' '.join(str(v) for v in (it.get('teacher') or {}).values()),
                  ' '.join(plain(o) for o in it['answer'].get('options', []) if not str(o).lstrip().startswith('<svg'))])
    if re.search(r'\bounces?\b|\boz\b|\blb\b', t): t = re.sub(r'\bpounds?\b', 'lb', t)     # US customary weight (pounds and ounces), not UK money
    return [w for p, w in BAD if p.search(t)]


def check_item(it, where, cnt, fails):
    a = it['answer']; t = a['type']
    for w in words(it): fails.append(f'{where}: {w} in "{it["prompt"][:50]}"')
    if t in ('choice', 'circle'):
        opts = a['options']
        if not 0 <= a['right'] < len(opts): fails.append(f'{where}: right index {a["right"]} of {len(opts)}')
        if len(set(map(str, opts))) != len(opts): fails.append(f'{where}: two options are the same')
    if t == 'digits' and not re.fullmatch(r'-?[\d,.:]+', a['value']): fails.append(f'{where}: box value {a["value"]!r}')
    if t == 'fraction' and not re.fullmatch(r'(\d+ )?\d+/\d+', a['value']): fails.append(f'{where}: fraction {a["value"]!r}')
    if it.get('fallback'):
        cnt['fallback (bank not written)'] += 1; return
    if it.get('bank') == 'check':
        r = check_recompute(it)
        if r is None: cnt['check: lesson data'] += 1
        elif r: cnt['check: recomputed'] += 1
        else: fails.append(f'{where}: Check answer {a["value"]!r} does not work out')
        return
    bk = B.get(it.get('bank'))
    try:
        v = bk.solve(it)
    except NotImplementedError:
        cnt['no solve'] += 1; fails.append(f'{where}: {it.get("bank")} has no solve'); return
    except Exception as e:
        fails.append(f'{where}: solve failed {type(e).__name__}: {e}'); return
    if str(v) != str(item_answer(it)):
        fails.append(f'{where}: {it.get("bank")}/{it.get("skill")} "{it["prompt"][:40]}" answer {item_answer(it)!r}, recomputed {v!r}')
    else:
        cnt['bank: recomputed'] += 1


def run(slugs):
    cnt, fails = Counter(), []
    for s in slugs:
        for lv in ('Core', 'Support'):
            W, H = S.warmup(s, lv), S.homework(s, lv)
            for kind, P, items in (('warm', W, W['cards']), ('home', H, H['this_year'] + H['before'])):
                cnt['papers'] += 1
                # the facts grid reads in number order in the paper player (4 and 3 to a row)
                errs = FIT.gf_order_errors(R.paper_json('warm-up' if kind == 'warm' else 'homework', P, s))
                for e in errs: fails.append(f'{s} {kind} {lv} facts out of order: {e}')
                if not errs: cnt['facts in number order'] += 1
                for i, f in enumerate(P['facts']):
                    try:
                        v = fact_answer(f)
                        ok = v == f['answer'] if isinstance(v, str) else v == num(f['answer'])
                    except Exception as e:
                        ok = False
                    cnt['facts'] += 1
                    if not ok: fails.append(f'{s} {kind} {lv} fact {i + 1}: {f["expr"]} = {f["answer"]}?')
                n_want = (3 if lv == 'Support' else 3) if kind == 'warm' else None
                if kind == 'warm' and len(items) < 3: fails.append(f'{s} warm {lv}: {len(items)} review cards (want 3 or 4)')
                if kind == 'home':
                    # Facts, This year, Before: Core 8 + 3 + 3, Support 6 + 3 + 2; PK4 and K Core 5 + 3 + 1 = 9, Support 2 + 3 + 2 = 7
                    want_f, want_b = F.paper_n(P['grade'], 'home', lv == 'Support'), S.n_before(P['grade'], lv == 'Support')
                    if len(P['facts']) != want_f: fails.append(f'{s} home {lv}: {len(P["facts"])} facts (want {want_f})')
                    if len(H['before']) != want_b: fails.append(f'{s} home {lv}: {len(H["before"])} Before (want {want_b})')
                    if len(H['this_year']) != 3: fails.append(f'{s} home {lv}: {len(H["this_year"])} This year (want 3)')
                    if P['grade'] in ('PK', 'K') and len(P['facts']) + len(H['this_year']) + len(H['before']) != (7 if lv == 'Support' else 9):
                        fails.append(f'{s} home {lv}: {len(P["facts"]) + len(H["this_year"]) + len(H["before"])} questions (PK4 and K want 9 Core, 7 Support)')
                for j, it in enumerate(items):
                    cnt['items'] += 1
                    check_item(it, f'{s} {kind} {lv} card {j + 1}', cnt, fails)
    return cnt, fails


def main(argv):
    grade = bank = None; slugs = []
    it = iter(argv)
    for a in it:
        if a == '--grade': grade = next(it)
        elif a == '--bank': bank = next(it)
        else: slugs.append(a)
    slugs = slugs or C.slugs(grade, bank)
    cnt, fails = run(slugs)
    print(f'lessons {len(slugs)}; ' + '; '.join(f'{k} {v}' for k, v in sorted(cnt.items())) + f'; FAILURES {len(fails)}')
    for f in fails[:200]: print('  ', f)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
