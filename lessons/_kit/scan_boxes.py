"""Scan published pages for answer boxes that are still ONE plain box where the answer is a number (Tim, 4 Dec: every
number answer with a known answer in the joined digit box).

    python3 lessons/_kit/scan_boxes.py PREFIX ...      e.g.  g4-   (lesson folders; tests/<folder> works too)

For each lesson the answers come from the lesson's defs (render_sheet2.annotate_answers on each problem); a box counts
as left when its problem's answer gives a number for it. Prints the count per file and the first few, with the reason
a box is plain on purpose (<, > or =; a remainder; a fraction part; an open answer).
"""
import os, re, sys, io, contextlib

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
SITE = os.path.abspath(os.path.join(B, '..'))
PLAIN = re.compile(r'<span class="(?:box(?! dstrip)[^"]*|sbox)"(?![^>]*data-an="\d)[^>]*>')


def answers_of(p):
    import render_sheet2 as R2
    q = R2.annotate_answers(p)
    return [a for a in re.findall(r'data-an="([^"]*)"', str(q.get('work', '')) + str(q.get('q', ''))) if R2.is_strip(a)]


def main(prefixes):
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        import render_site as RS, render_html as RH
        from lessons import LESSONS
    by = {RS.slug(L): L for L in LESSONS}
    total = known = 0
    for d in sorted(os.listdir(SITE)):
        if not any(d.startswith(x) or d == x for x in prefixes) or not os.path.exists(os.path.join(SITE, d, 'sheet.html')): continue
        L = by.get(d)
        items = {}
        if L:
            for i, w in enumerate(RH.warm4(L)): items[f'warm-{i}'] = w
            for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
                for i, p in enumerate(L[k]): items[f'{"pre" if k == "prereq" else k}-{i}'] = p
        for f in ('sheet.html', 'extra.html'):
            fp = os.path.join(SITE, d, f)
            if not os.path.exists(fp): continue
            body = open(fp, encoding='utf-8').read(); body = body[body.find('<body'):]
            ms = list(re.finditer(r'<div data-q="([^"]+)"[^>]*\bclass="[^"]*\bcell\b', body))
            for k, m in enumerate(ms):
                c = body[m.start():ms[k + 1].start() if k + 1 < len(ms) else len(body)]
                n = len(PLAIN.findall(c))
                if not n: continue
                total += n
                p = items.get(m.group(1))
                if p and answers_of(p):
                    known += n; print(f'{d}/{f} {m.group(1)}: {n} plain box(es); answers {answers_of(p)}')
        ip = os.path.join(SITE, d, 'index.html')
        if os.path.exists(ip):
            h = open(ip, encoding='utf-8').read()
            for s in re.findall(r'<section data-sec="(?:I Do|We Do|You Do|Exit)">.*?</section>', h, re.S):
                n = s.count('class="sbox"')
                if n and re.search(r'Answer: [\d,.:]+</div>', s):
                    known += n; print(f'{d}/index.html: a slide with {n} blank(s), number answer {re.search(r"Answer: ([^<]*)<", s).group(1)}')
    print(f'{total} plain boxes in the sheets; {known} where the answer is a known number')


if __name__ == '__main__':
    main(sys.argv[1:])
