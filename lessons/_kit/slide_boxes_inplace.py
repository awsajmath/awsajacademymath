"""Joined answer boxes on published slides that the slide builder cannot replace (their wording was edited after
publishing, so rollout_boxes.py keeps them as they are). The published words stay; only the boxes change.

  Warm-up and Check slides: each cell's single boxes take the numbers of the cell's value on the answers slide
  ("= 100 cm. 200 cm." -> 100, 200), when the cell has exactly as many boxes as the value has numbers and the value is
  only numbers and unit words. The answers slide gets the same boxes with the digits in red.
  Other slides: a slide with one box and an "Answer:" that is one number.

    python3 lessons/_kit/slide_boxes_inplace.py g2- [g1- ...]      (prints each lesson changed, with its box count)
"""
import contextlib, glob, html, io, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import render_html as R
SITE = os.path.abspath(os.path.join(B, '..'))
GRADES = {'pk': 'PK4', 'k': 'Kindergarten', 'g1': 'Grade 1', 'g2': 'Grade 2', 'g3': 'Grade 3', 'g4': 'Grade 4', 'g5': 'Grade 5'}
SBOX = re.compile(r'<span class="sbox"[^>]*></span>')
NUM = r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:[.:]\d+)?'
UNITS = set('cm m km mm g kg ml l dh dirhams minutes minute hours hour days weeks months years o clock am pm a.m. p.m. '
            'cents tens ones hundreds vertices sides faces edges corners'.split())


def clean(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()


def numbers(v):
    """the numbers of an answer value made of numbers and unit words only, else None"""
    v = clean(v).lstrip('= ').strip()
    words = re.sub(NUM, ' ', v)
    if any(w.strip('.,;()').lower() not in UNITS for w in words.split() if w.strip('.,;()')): return None
    ns = re.findall(NUM, v)
    return ns if ns and all(R.is_num_answer(n) for n in ns) else None


def boxes(part, ns, key):
    it = iter(ns)
    return SBOX.sub(lambda m: f'⟦{"!" if key else ""}{next(it)}⟧', part)


def finish(sec_html):
    """markers -> joined boxes, with the box styles, as render_html.slide does"""
    head, inner = re.match(r'(<section data-sec="[^"]*">)(.*)</section>$', sec_html, re.S).groups()
    dec = bool(re.search(r"\d\.\d", re.sub(r"<[^>]+>", "", re.sub(r"<svg\b.*?</svg>|<style\b.*?</style>", " ", inner, flags=re.S))))
    inner = R.MARK_RE.sub(lambda m: R.jbox(m.group(2), key=bool(m.group(1)), dec=dec), inner)
    if '.jbox{' not in inner: inner = f"<style>{R.JBOX_CSS}</style>" + inner
    if '.wtxt:has(.jbox)' not in inner:
        inner = "<style>.frame:has(.jbox),.frame:has(.sbox),.ctxt:has(.jbox),.wtxt:has(.jbox){white-space:nowrap}</style>" + inner
    return head + inner + '</section>'


def lesson(path, grade):
    R.GRADE = grade
    s = open(path, encoding='utf-8').read()
    secs = list(re.finditer(r'<section data-sec="([^"]*)">(.*?)</section>', s, re.S))
    new = {}
    for i, m in enumerate(secs):
        sec, b = m.group(1), m.group(2)
        if 'class="sbox"' not in b or i in new: continue
        bar = clean((re.search(r'class="bar"[^>]*><span>(.*?)</span>', b) or [0, ''])[1])
        if sec in ('Warm-up', 'Check') and 'answers' not in bar.lower() and i + 1 < len(secs):
            a = secs[i + 1].group(2)
            qcells = re.split(r'(?=<div class="[wc]cell)', b)
            acells = re.split(r'(?=<div class="acell)', a)
            if len(acells) - 1 != len(qcells) - 1: continue
            q2, a2, n = [qcells[0]], [acells[0]], 0
            for qc, ac in zip(qcells[1:], acells[1:]):
                v = re.search(r'class="aval">(.*?)</div>', ac, re.S)
                ns = numbers(v.group(1)) if v else None
                k = len(SBOX.findall(qc))
                if ns and k and len(ns) == k and len(SBOX.findall(ac)) in (0, k):
                    qc, ac, n = boxes(qc, ns, False), boxes(ac, ns, True), n + k
                q2.append(qc); a2.append(ac)
            if n:
                new[i] = finish(f'<section data-sec="{sec}">' + ''.join(q2) + '</section>')
                new[i + 1] = finish(f'<section data-sec="{secs[i + 1].group(1)}">' + ''.join(a2) + '</section>')
        elif len(SBOX.findall(b)) == 1:
            a = re.search(r'class="answer[^"]*"[^>]*>\s*Answer:(.*?)</div>', b, re.S)
            ns = numbers(a.group(1)) if a else None
            if ns and len(ns) == 1:
                new[i] = finish(f'<section data-sec="{sec}">' + boxes(b, ns, False) + '</section>')
    if not new: return 0
    out, pos = [], 0
    for i, m in enumerate(secs):
        out.append(s[pos:m.start()]); out.append(new.get(i, m.group(0))); pos = m.end()
    out.append(s[pos:])
    t = ''.join(out)
    open(path, 'w', encoding='utf-8').write(t)
    return t.count('class="jbox"') - s.count('class="jbox"')


if __name__ == '__main__':
    tot = 0
    for pre in sys.argv[1:]:
        g = GRADES[pre.split('-')[0]]
        for f in sorted(glob.glob(os.path.join(SITE, pre + '*', 'index.html'))):
            n = lesson(f, g)
            if n: print(f.split(os.sep)[-2], n); tot += n
    print(tot, 'boxes joined')
