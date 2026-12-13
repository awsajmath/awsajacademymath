#!/usr/bin/env python3
"""Answer boxes that hold a WORD, a letter or a mixed number (Ana, 11 Dec; handoff/answer-boxes-fix/REPORT.md).
A joined number box cannot hold "squares" or "2 1/2", so these slides get one wide answer box showing the word
(red when the answer is shown, like the number boxes), and two frames get their missing remainder box.
    python3 -I lessons/_kit/answer_box_words.py"""
import contextlib, io, math, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(B, '..'))
sys.path.insert(0, B)
import check_answer_boxes as C
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import render_html as R


def wbox(word, style):
    """one wide box for a word answer; same border and red answer text as the joined number boxes"""
    w = max(1.0, math.ceil(len(word) * 0.62 * 10) / 10 + 0.5)
    return (f'<span class="jbox" data-an="{word}" {style}><span class="jd" style="width:calc(var(--js) * {w})">'
            f'<span class="kd ans" style="font-size:calc(var(--js) * .62)">{word}</span></span></span>')


# lesson -> slide -> list of (box number -> word) or ('frame', old regex, new html builder)
WORDS = {
    'g2-recognise-and-describe-3d-shapes': {15: {1: 'squares'}},
    'g3-compare-amounts-of-money': {11: {1: 'B', 2: 'D', 3: 'A', 4: 'C'}},
    'g4-compare-calculations': {23: {1: 'less'}},
    'g4-understand-and-use-degrees': {23: {1: 'full'}},
    'g4-numbers-to-10000': {25: {1: 'hundreds'}},
    'g4-multi-step-word-problems-divide-and-interpret-the-remainder': {10: {2: '2 ½'}, 16: {2: '3 ½'}},
}
# a remainder box after the first box ("5 ÷ 2 = [2]" -> "5 ÷ 2 = [2] r [1]")
REMAINDER = {'g4-multi-step-word-problems-divide-and-interpret-the-remainder': {10: '1', 16: '1'}}


def section_edit(s, n, fn):
    secs = list(re.finditer(r'<section data-sec="[^"]*">(.*?)</section>', s, re.S))
    m = secs[n - 1]
    return s[:m.start(1)] + fn(m.group(1)) + s[m.end(1):]


def main():
    for slug in sorted(set(WORDS) | set(REMAINDER) | {'g2-solve-one-step-word-problems-using-bar-models'}):
        p = os.path.join(SITE, slug, 'index.html')
        s = open(p, encoding='utf-8').read()
        R.GRADE = {'g2': 'Grade 2', 'g3': 'Grade 3', 'g4': 'Grade 4'}[slug[:2]]
        for n, boxes in WORDS.get(slug, {}).items():
            def fn(body, boxes=boxes, n=n):
                k = [0]
                def rep(m):
                    k[0] += 1
                    if k[0] in boxes:
                        st = re.search(r'style="[^"]*"', m.group(0)).group(0)
                        if k[0] == 1 and slug in REMAINDER and n in REMAINDER[slug]:
                            pass
                        return wbox(boxes[k[0]], st)
                    if k[0] == 1 and slug in REMAINDER and n in REMAINDER[slug]:
                        st = re.search(r'style="[^"]*"', m.group(0)).group(0)
                        return m.group(0) + ' r ' + R.jbox(REMAINDER[slug][n]).replace(re.search(r'style="[^"]*"', R.jbox('1')).group(0), st)
                    return m.group(0)
                return C.JBOX.sub(rep, body)
            s = section_edit(s, n, fn)
        if slug == 'g2-solve-one-step-word-problems-using-bar-models':
            def bar(body):
                bx = C.JBOX.findall(body)
                if bx[:4] != ['28', '63', '28', '35']:
                    return body
                ms = list(C.JBOX.finditer(body))
                st = re.search(r'style="[^"]*"', ms[0].group(0)).group(0)
                mk = lambda v: R.jbox(v).replace(re.search(r'style="[^"]*"', R.jbox('1')).group(0), st)
                return body[:ms[0].start()] + mk('63') + ' − ' + mk('28') + body[ms[2].end():]
            s = section_edit(s, 18, bar)
        open(p, 'w', encoding='utf-8').write(s)
        print('fixed', slug)


if __name__ == '__main__':
    main()
