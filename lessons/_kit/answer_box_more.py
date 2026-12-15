#!/usr/bin/env python3
"""Last answer-box fixes from handoff/answer-boxes-fix/still-to-check.tsv (Ana, 11 Dec).
 - division frames get their remainder box: "26 ÷ 4 = [6]" -> "26 ÷ 4 = [6] r [2]" (as in the answer line)
 - a few boxes that showed the wrong number (negatives without the minus, a step copied from the line above)
    python3 -I lessons/_kit/answer_box_more.py"""
import contextlib, io, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(B, '..'))
sys.path.insert(0, B)
import check_answer_boxes as C
from answer_box_words import section_edit, wbox
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import render_html as R

# lesson -> slide -> (dividend, divisor): a remainder box goes after box 1
REM = {
    'g4-multi-step-word-problems-divide-and-interpret-the-remainder':
        {7: (26, 4), 8: (32, 6), 9: (30, 4), 11: (130, 40), 14: (22, 6), 15: (17, 3), 19: (51, 6), 21: (60, 8)},
    'g4-solve-problems-with-multiplication-and-division':
        {9: (615, 4), 11: (150, 8), 16: (30, 4), 21: (47, 5), 23: (243, 5)},
}
# lesson -> slide -> {box number: (old value, new value)}
FIX = {
    'g1-add-across-a-10': {20: {3: ('80', '80'), 4: ('80', '4'), 5: ('4', '84')}},
    'g5-negative-numbers': {7: {1: ('3', '-3')}, 15: {1: ('2', '-2')}, 21: {1: ('4', '-4')}},
    'g5-powers-of-10': {12: {2: ('240', '24,000'), 3: ('10', '240')}, 20: {2: ('240', '24,000'), 3: ('10', '240')}},
    'g5-multiply-decimals-by-decimals': {15: {1: ('0.18', '18')}},
}


def box(v, old):
    st = re.search(r'style="[^"]*"', old).group(0)
    if v.startswith('-'):  # one wide box, so the minus sits inside it next to the digit
        return wbox('−' + v[1:], st).replace('data-an="−', 'data-an="-', 1)
    return re.sub(r'style="[^"]*"', st, R.jbox(v), count=1)


def main():
    for slug in sorted(set(REM) | set(FIX)):
        p = os.path.join(SITE, slug, 'index.html')
        s = open(p, encoding='utf-8').read()
        R.GRADE = 'Grade ' + slug[1]
        for n, (a, b) in REM.get(slug, {}).items():
            def fn(body, a=a, b=b, n=n):
                m = next(C.JBOX.finditer(body))
                assert C.JBOX.findall(body)[0] == str(a // b), (slug, n)
                if body[m.end():m.end() + 3] == ' r ':
                    return body
                return body[:m.end()] + ' r ' + box(str(a % b), m.group(0)) + body[m.end():]
            s = section_edit(s, n, fn)
        for n, boxes in FIX.get(slug, {}).items():
            def fn(body, boxes=boxes, n=n):
                k = [0]
                def rep(m):
                    k[0] += 1
                    if k[0] not in boxes:
                        return m.group(0)
                    old, new = boxes[k[0]]
                    cur = m.group(1) if m.groups() else re.search(r'data-an="([^"]*)"', m.group(0)).group(1)
                    if cur == new:
                        return m.group(0)
                    assert cur == old, (slug, n, k[0], cur)
                    return box(new, m.group(0))
                return C.JBOX.sub(rep, body)
            s = section_edit(s, n, fn)
        open(p, 'w', encoding='utf-8').write(s)
        print('fixed', slug)


if __name__ == '__main__':
    main()
