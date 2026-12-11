#!/usr/bin/env python3
"""Find (and fix) slide answer boxes whose data-an does not fit the problem.

For every slide with joined answer boxes (<span class="jbox" data-an="...">):
  1. MATCH: each line of the slide's frame (boxes as gaps) is matched against the slide's own "Answer:" text
     ("23 ÷ 5 = [] r []" against "... 23 ÷ 5 = 4 r 3."). Values found there are the right ones.
  2. SUM: a line that is only numbers, + − × ÷ and = is worked out with the box values; a false line is wrong.
     When one box is unknown, the value that makes it true is used if that number is in the Answer text.
  3. NOT IN ANSWER: a box value that is not a number of the Answer text (report only).
Warm-up / Check cells are checked the same way against the answers slide's value for the cell.

    python3 -I lessons/_kit/check_answer_boxes.py            report  -> stdout (TSV)
    python3 -I lessons/_kit/check_answer_boxes.py --fix      rewrite the boxes found by MATCH or SUM
"""
import contextlib, glob, html, io, json, os, re, sys
from fractions import Fraction

B = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(B, '..'))
sys.path.insert(0, B)
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import render_html as R
ANS_NUMS = set()
GRADES = {'pk': 'PK4', 'k': 'Kindergarten', 'g1': 'Grade 1', 'g2': 'Grade 2', 'g3': 'Grade 3', 'g4': 'Grade 4', 'g5': 'Grade 5'}

JBOX = re.compile(r'<span class="jbox" data-an="([^"]*)"[^>]*>(?:<span class="j[dsp][^"]*"[^>]*>(?:<span class="kd[^"]*">[^<]*</span>)?</span>)*</span>')
NUM = r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?'


# Checked by hand (Ana's list, 11 Dec): lesson -> {slide: {box number: value}}. Applied with --fix.
HAND = {
    'g2-measure-in-centimetres-and-millimetres': {24: {1: '4', 2: '9'}},
    'g2-draw-pictograms': {12: {1: '20', 2: '5'}, 17: {1: '21', 2: '5'}, 20: {1: '20', 2: '5'}},
    'g2-reasoning-with-fractions-of-an-amount': {9: {1: '60'}},
    'g2-multiples-of-2': {24: {1: '2', 3: '10'}},
    'g2-multiples-of-5-and-10': {18: {1: '470'}},
    'g2-show-measurement-data-on-a-line-plot': {17: {1: '2'}},
    'g2-solve-two-step-word-problems-identifying-both-operations': {8: {2: '35', 3: '15'}},
    'g2-order-numbers-to-1000': {24: {3: '909', 4: '990'}},
    'g2-represent-numbers-to-100': {23: {2: '10'}},
    'g2-solve-one-step-word-problems-using-bar-models': {25: {1: '44', 2: '19', 3: '63'}},
    'g3-divide-a-3-digit-number-by-a-1-digit-number': {21: {3: '317'}},
    'g3-checking-strategies': {22: {3: '5,203'}},
    'g3-round-to-the-nearest-10': {26: {1: '54'}},
    'g3-round-to-the-nearest-100': {25: {2: '100'}},
    'g3-make-a-whole-with-tenths': {17: {2: '1', 3: '9'}},
    'g3-years-months-weeks-and-days': {20: {3: '24'}},
    'g3-number-line-to-1000': {9: {1: '350', 2: '550'}, 21: {1: '250'}},
    'g3-number-line-to-10000': {15: {1: '500'}, 23: {1: '10'}},
    'g4-find-emergent-features-e-g-units-digit-cycle': {13: {1: '22'}, 22: {1: '0'}},
    'g4-count-through-zero-in-1s': {20: {1: '-4'}},
    'g4-multi-step-addition-and-subtraction-problems': {18: {1: '53', 2: '98', 4: '1,700'}},
    'g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier': {23: {3: '7'}},
    'g4-multi-step-word-problems-divide-and-interpret-the-remainder': {21: {2: '8'}},
    'g4-solve-problems-with-multiplication-and-division': {22: {2: '136'}},
    'g4-round-to-the-nearest-10-100-or-1000': {10: {1: '100'}, 27: {1: '0'}},
    'g4-round-within-1000000': {27: {3: '9'}},
    'g4-square-numbers': {20: {4: '6', 6: '36'}},
    'g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number': {11: {1: '6', 2: '6', 3: '3', 4: '9'}},
}


def clean(t):
    t = re.sub(r'<svg\b.*?</svg>|<style\b.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<b class="gdp">\.</b>', '.', t)    # a decimal point drawn bold ("2<b class=gdp>.</b>55") is still 2.55
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)).replace(' ', ' ').replace('−', '-').replace('–', '-')
    return re.sub(r'\s+', ' ', t).strip()


def nums_in(t):
    return [n.replace(',', '') for n in re.findall(NUM, t)]


def val(x):
    x = x.replace(',', '')
    return Fraction(x)


def evaluate(expr):
    """value of a sum like '3 × 4 + 2' (numbers and + - × ÷ only), else None"""
    e = expr.strip()
    if not e or not re.fullmatch(r'[\d.,\s+\-×÷x*/()]+', e):
        return None
    e = e.replace(',', '').replace('×', '*').replace('x', '*').replace('÷', '/')
    if not re.search(r'\d', e) or re.search(r'\d\s+\d', e):
        return None
    try:
        toks = re.findall(r'\d+(?:\.\d+)?|[+\-*/()]', e)
        py = ''.join('Fraction("%s")' % t if t[0].isdigit() else t for t in toks)
        return eval(py, {'Fraction': Fraction, '__builtins__': {}})
    except Exception:
        return None


def line_parts(frame_html):
    """frame -> lines; each line = (text with ⟦i⟧ gaps, [box index...])"""
    k = [0]
    ans = []

    def mark(m):
        ans.append(m.group(1))
        k[0] += 1
        return ' ⟦%d⟧ ' % (k[0] - 1)
    marked = JBOX.sub(mark, frame_html)
    lines = []
    for part in re.split(r'<br\s*/?>|</div>\s*<div[^>]*>|</p>\s*<p[^>]*>', marked):
        t = clean(part)
        ids = [int(x) for x in re.findall(r'⟦(\d+)⟧', t)]
        if ids:
            lines.append((t, ids))
    return lines, ans


def match_answer(line, answer):
    """values for the gaps of a line, read from the answer text by the words around them"""
    ids = [int(x) for x in re.findall(r'⟦(\d+)⟧', line)]
    pieces = re.split(r'\s*⟦\d+⟧\s*', line)
    # keep only short context next to the gaps, so long frame words need not repeat in the answer
    rx = ''
    for i, p in enumerate(pieces):
        p = p.strip()
        if i == 0:
            p = p[-14:]
        elif i == len(pieces) - 1:
            p = p[:14]
        if p:
            esc = re.escape(p).replace(r'\ ', r'\s*')
            esc = esc.replace('×', '[×x]').replace(r'\-', '[-−–]')
            rx += r'\s*' + esc + r'\s*'
        if i < len(ids):
            rx += r'(' + NUM + r')'
    if not re.search(r'[\d=×÷+\-]', ''.join(pieces)) and len(''.join(pieces).strip()) < 3:
        return None
    vals = []
    for m in re.finditer(rx, answer):
        if m.groups() not in vals:
            vals.append(m.groups())
    if len(vals) != 1:
        return None  # not found, or found twice with different numbers: unsure
    return dict(zip(ids, vals[0]))


def check_sum(line, an):
    """(ok, fixes) for a line that is only a sum with gaps; fixes = [(gap, value)] that make it true, one gap changed."""
    t = line
    if t.count('=') != 1 or '?' in t:
        return None, None
    # only plain sums: no words or units (a leading 'So' / 'Check:' is fine), no sign just before a gap
    if re.search(r'[A-Za-z]', re.sub(r'^\s*(?:So|Check|Answer)\b:?', '', t).replace(' r ', ' ').replace('×', '')):
        return None, None
    if re.search(r'[-−]\s*⟦', t.split('=')[1]) or re.search(r'(?:^|[=(])\s*[-−]\s*\d', t):
        return None, None
    lhs, rhs = t.split('=')
    lhs = re.sub(r'^.*?(?=[\d⟦(])', '', lhs, count=1)
    rem = None
    mr = re.fullmatch(r'\s*(⟦\d+⟧|\d+)\s*r\s*(⟦\d+⟧|\d+)(?!\d).*', rhs)
    if mr:
        rhs, rem = mr.group(1), mr.group(2)
        if '÷' not in lhs:
            return None, None
    rhs = re.sub(r'(?<=[\d⟧)])\s*[A-Za-z?].*$', '', rhs.strip())
    for x in (lhs, rhs):
        if not re.fullmatch(r'[\d.,\s+\-×÷x*/()⟦⟧]+', x) or not re.search(r'[\d⟦]', x):
            return None, None
    gaps = [int(x) for x in re.findall(r'⟦(\d+)⟧', lhs + rhs + (rem or ''))]
    if not gaps or any(not re.fullmatch(NUM, an[i]) for i in gaps):
        return None, None

    def diff(vals):
        sub = lambda x: re.sub(r'⟦(\d+)⟧', lambda m: str(vals.get(int(m.group(1)), an[int(m.group(1))])).replace(',', ''), x)
        if rem is not None:
            d = re.fullmatch(r'\s*([\d.,]+)\s*÷\s*([\d.,]+)\s*', sub(lhs))
            if not d:
                return None
            a_, b_ = val(d.group(1)), val(d.group(2))
            q, r = evaluate(sub(rhs)), evaluate(sub(rem))
            if q is None or r is None or b_ == 0:
                return None
            # true when q and r are the quotient and remainder
            return (a_ - b_ * q - r) if r < b_ and r >= 0 else (Fraction(10**9) if r >= b_ else Fraction(-10**9))
        a, b = evaluate(sub(lhs)), evaluate(sub(rhs))
        return None if a is None or b is None else a - b
    d0 = diff({})
    if d0 is None:
        return None, None
    if d0 == 0:
        return True, None
    fixes = []
    for g in dict.fromkeys(gaps):
        if rem is not None:
            m_ = re.fullmatch(r'\s*([\d.,]+)\s*÷\s*([\d.,]+)\s*', re.sub(r'⟦(\d+)⟧', lambda m: an[int(m.group(1))], lhs))
            if m_ and ('⟦%d⟧' % g) in rhs + rem:
                a_, b_ = int(val(m_.group(1))), int(val(m_.group(2)))
                if b_:
                    q, r = divmod(a_, b_)
                    fixes.append((g, Fraction(q if ('⟦%d⟧' % g) in rhs else r)))
            continue
        try:
            f0, f1, f2 = diff({g: 0}), diff({g: 1}), diff({g: 2})
        except ZeroDivisionError:
            continue
        if None in (f0, f1, f2) or f1 == f0 or (f2 - f1) != (f1 - f0):
            continue
        x = -f0 / (f1 - f0)
        if x >= 0:
            fixes.append((g, x))
    return False, fixes


def fmt(v, like):
    if v.denominator != 1:
        d = len(like.split('.')[1]) if '.' in like else 2
        s = ('%.' + str(d) + 'f') % float(v)
    else:
        s = str(v.numerator)
    if ',' in like or (len(s) > 4 and '.' not in s and ',' in like):
        s = '{:,}'.format(int(s)) if '.' not in s else s
    return s


def strong(t, cur, got, an):
    """is a value read from the answer text safe to use?"""
    if re.search(r'⟧\s*⟦', t) and cur is None:
        return False          # boxes side by side (fractions, place value digits)
    if re.search(r'(?<![\d,.])\d+ \d+(?![\d,.])', re.sub(r'⟦\d+⟧', ' ', t).replace(' = ', '=')):
        return False          # stacked fractions read as '1 2'
    if cur is False or re.fullmatch(r'[^A-Za-z]*', t.replace('×', '')):
        new = dict((i, v) for i, v in enumerate(an))
        new.update(got)
        ok, _ = check_sum(t, new)
        return ok is True
    if re.search(r'⟧\s*[×÷+\-]\s*⟦', t):
        return True           # 'b = [ ] × [ ]' read from 'b = 5 × 4'
    # a sentence: need real words or a number right before the first box
    left = re.split(r'⟦\d+⟧', t)[0].strip()
    right = re.split(r'⟦\d+⟧', t)[-1].strip()
    if len(got) == 1 and re.match(r"[A-Za-z]{3,}", right) and len(ANS_NUMS) and \
            an[list(got)[0]].replace(',', '') not in ANS_NUMS:
        return True           # '[ ] more', '[ ] boxes', '[ ] °C': the number right before the same word
    return len(re.sub(r'[^A-Za-z0-9]', '', left)) >= 4


def check_slide(sec, body, answer_text):
    out = []  # (box index, old, new or None, how)
    fr = re.search(r'<div class="(?:frame|ctxt|wtxt)[^"]*"[^>]*>(.*?)</div>\s*(?=<div class="answer|<div class="pvis|$)', body, re.S)
    frame = fr.group(1) if fr else re.sub(r'<div class="answer.*', '', body, flags=re.S)
    lines, an = line_parts(frame)
    if not an:
        return [], an
    ans = clean(answer_text)
    ans = re.sub(r'^Answer:\s*', '', ans)
    global ANS_NUMS
    ANS_NUMS = set(nums_in(ans))
    seen = set()
    for t, ids in lines:
        cur, _ = check_sum(t, an)
        if cur is True:
            seen.update(ids)
            continue
        tms = [tm for tm in re.finditer(r'([\d,]+) is ⟦(\d+)⟧ times as (?:many|much|long|heavy|tall) as ([\d,]+)', t)
               if val(tm.group(3)) and (val(tm.group(1)) / val(tm.group(3))).denominator == 1]
        for tm in tms:
            i, v = int(tm.group(2)), str(val(tm.group(1)) / val(tm.group(3)))
            seen.add(i)
            if an[i] != v:
                out.append((i, an[i], v, 'SUM', t))
        if tms and len(tms) == len(ids):
            continue
        got = match_answer(t, ans) if ans else None
        if got and not strong(t, cur, got, an):
            got = None
        if got:
            for i, v in got.items():
                seen.add(i)
                if v.replace(',', '') != an[i].replace(',', ''):
                    out.append((i, an[i], v, 'MATCH', t))
            continue
        ok, fixes = check_sum(t, an)
        if ok is False:
            an_n = nums_in(ans)
            good = [(g, fmt(v, an[g])) for g, v in fixes or []]
            good = [(g, v) for g, v in good if v.replace(',', '') in an_n and an[g].replace(',', '') != v.replace(',', '')]
            # remainder lines: both boxes may need to change
            if good and ' r ' in t and len(fixes) > 1:
                for g, v in [(g, fmt(v, an[g])) for g, v in fixes]:
                    if an[g].replace(',', '') != v.replace(',', ''):
                        out.append((g, an[g], v, 'SUM', t))
            elif len(good) >= 1:
                # prefer the gap whose current value is not in the answer
                good.sort(key=lambda gv: an[gv[0]].replace(',', '') in an_n)
                g, v = good[0]
                out.append((g, an[g], v, 'SUM', t))
            else:
                out.append((ids[0], an[ids[0]], None, 'SUM-FALSE', t))
            for i in ids:
                seen.add(i)
    an_nums = set(nums_in(ans))
    for t, ids in lines:
        for i in ids:
            if i in seen or not ans:
                continue
            if re.fullmatch(NUM, an[i]) and an[i].replace(',', '') not in an_nums and 'Answer' in answer_text:
                out.append((i, an[i], None, 'NOT-IN-ANSWER', t))
    return out, an


def scan(path, fix=False):
    s = open(path, encoding='utf-8').read()
    slug = os.path.basename(os.path.dirname(path))
    R.GRADE = GRADES.get(slug.split('-')[0], 'Grade 3')
    secs = list(re.finditer(r'<section data-sec="([^"]*)">(.*?)</section>', s, re.S))
    found = []
    edits = []  # (section index, box index, new)
    for i, m in enumerate(secs):
        sec, b = m.group(1), m.group(2)
        if 'class="jbox"' not in b:
            continue
        if sec in ('Warm-up', 'Check'):
            # cells: each cell's boxes against the answers slide's value for the same badge
            ansb = b if 'class="aval"' in b or 'class=aval' in b else (secs[i + 1].group(2) if i + 1 < len(secs) else '')
            avals = {}
            for c in re.split(r'(?=<div class="[ac]cell)', ansb)[1:]:
                bn = re.search(r'class="badge">(\d+)<', c)
                av = re.search(r'<div class="?aval"?>(.*?)</div>', c, re.S)
                if bn and av:
                    avals[bn.group(1)] = av.group(1)
            parts = re.split(r'(?=<div class="[wac]cell)', b)
            before = 0
            for c in parts:
                nb = len(JBOX.findall(c))
                bn = re.search(r'class="badge">(\d+)<', c)
                if nb and bn and bn.group(1) in avals:
                    frag = re.sub(r'<div class="?aval"?>.*?</div>', '', c, flags=re.S)
                    res, an = check_slide(sec, '<div class="frame">' + frag + '</div>', 'Answer: ' + avals[bn.group(1)])
                    for (bi, old, new, how, t) in res:
                        found.append((slug, i + 1, sec + ' ' + bn.group(1), before + bi + 1, old, new or '', how, t))
                        if fix and new and how in ('MATCH', 'SUM'):
                            edits.append((i, before + bi, new))
                before += nb
            continue
        if '<span class="a">' in b and '<li>' in b:
            # an answers list: each item's boxes against the item's own answer line
            before = 0
            for c in re.split(r'(?=<li>)', b):
                nb = len(JBOX.findall(c))
                a = re.search(r'<span class="a">(.*?)</span>\s*</li>', c, re.S)
                bn = re.search(r'class="badge">(\d+)<', c)
                if nb and a:
                    frag = re.sub(r'<span class="a">.*', '', c, flags=re.S)
                    frag = re.sub(r'^.*?<span class="yw">', '', frag, flags=re.S)
                    res, an = check_slide(sec, '<div class="frame">' + frag + '</div>', 'Answer: ' + a.group(1))
                    for (bi, old, new, how, t) in res:
                        found.append((slug, i + 1, sec + ' answers ' + (bn.group(1) if bn else ''), before + bi + 1, old, new or '', how, t))
                        if fix and new and how in ('MATCH', 'SUM'):
                            edits.append((i, before + bi, new))
                before += nb
            continue
        a = re.search(r'<div class="answer[^"]*"[^>]*>(.*?)</div>', b, re.S)
        res, an = check_slide(sec, b, a.group(1) if a else '')
        for (bi, old, new, how, t) in res:
            found.append((slug, i + 1, sec, bi + 1, old, new or '', how, t))
            if fix and new and how in ('MATCH', 'SUM'):
                edits.append((i, bi, new))
    for sn, boxes in HAND.get(slug, {}).items():
        for bn, v in boxes.items():
            body = secs[sn - 1].group(2)
            cur = JBOX.findall(body)
            if bn - 1 < len(cur) and cur[bn - 1] != v:
                found.append((slug, sn, secs[sn - 1].group(1), bn, cur[bn - 1], v, 'HAND', ''))
                if fix:
                    edits.append((sn - 1, bn - 1, v))
    if fix and edits:
        out = s
        # apply per section, from the end so offsets stay right
        by = {}
        for i, bi, new in edits:
            by.setdefault(i, {})[bi] = new
        for i in sorted(by, reverse=True):
            m = secs[i]
            body = m.group(2)
            k = [-1]

            def rep(mm):
                k[0] += 1
                if k[0] in by[i]:
                    key = 'kd ans' not in mm.group(0) and 'class="kd"' in mm.group(0)
                    dec = '.' in by[i][k[0]]
                    return R.jbox(by[i][k[0]], key=key, dec=dec).replace(
                        re.search(r'style="[^"]*"', R.jbox('1')).group(0), re.search(r'style="[^"]*"', mm.group(0)).group(0))
                return mm.group(0)
            body2 = JBOX.sub(rep, body)
            out = out[:m.start(2)] + body2 + out[m.end(2):]
        open(path, 'w', encoding='utf-8').write(out)
    return found


def main():
    fix = '--fix' in sys.argv
    pres = [a for a in sys.argv[1:] if not a.startswith('--')] or ['pk-', 'k-', 'g1-', 'g2-', 'g3-', 'g4-', 'g5-']
    tot = {}
    print('lesson\tslide\tsection\tbox\tnow\tshould be\thow\tline')
    for pre in pres:
        for f in sorted(glob.glob(os.path.join(SITE, pre + '*', 'index.html'))):
            for r in scan(f, fix):
                tot[r[6]] = tot.get(r[6], 0) + 1
                print('\t'.join(str(x) for x in r))
    print(tot, file=sys.stderr)


if __name__ == '__main__':
    main()
