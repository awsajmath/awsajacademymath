"""Answer boxes that made a false number sentence (Tim, 22 Dec): "6 + 1" showed "1 + 7 = 7".

Cause: render_sheet2.annotate_answers gave a problem's boxes the answer's numbers by their place, after it took away the
numbers the question already prints ("6 + 1 = 7. 7 marbles" without the 6 is 1, 7, 7). It now checks every number
sentence it fills (_sums_ok). This file corrects the pages that were already built, in place (no re-render), and keeps
a check so a false sentence cannot come back.

    python3 fix_box_sums.py              corrects the pages and quiz answer lists of FIXES and lists the changed files
    python3 fix_box_sums.py --pdf        the same, then re-prints the PDF of each changed page (WeasyPrint 70.0)
    python3 fix_box_sums.py --check      lists every page whose filled boxes make a false number sentence (exit 1 if any)
"""
import html as H, json, os, re, subprocess, sys
from fractions import Fraction

B = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(B, '..', '..'))
sys.path.insert(0, B)

# (words of the question, the boxes as they were, the boxes as they are). A "Yes" goes in a plain box.
FIXES = [
    # Kindergarten addition stories, and the quizzes and assessments made from them
    ('Khadija has 2 stickers. Rashid has 4', '4 6 6', '2 4 6'),
    ('Mo has 4 cookies. Mo gets 3 more', '3 7 7', '4 3 7'),
    ('Amal has 3 cats. Bilal has 2 cats', '2 5 5', '3 2 5'),
    ('Rashid has 6 marbles in one hand and 1', '1 7 7', '6 1 7'),
    ('Saad has 3 stickers. Saad gets 4 more', '4 7 7', '3 4 7'),
    ('Dawood has 5 stickers. Fatima has 3', '3 8 8', '5 3 8'),
    ('Joud scores 7 points, then 2 points', '2 9 9', '7 2 9'),
    ('6 children are on a bus. Then 2 more', '2 8 8', '6 2 8'),
    ('5 children are on a bus. Then 3 more', '3 8 8', '5 3 8'),
    ('Dan has 4 stickers. Fay has 2', '2 6 6', '4 2 6'),
    ('Dan has 3 stickers. Fay has 2', '2 5 5', '3 2 5'),
    ('Dan has 6 stickers. Fay has 2', '2 8 8', '6 2 8'),
    ('2 sheep and 6 cows. Finish the facts', '8 8', '8 6'),
    ('10 cars in the parking lot. 2 cars leave', '2 8 8', '10 2 8'),
    ('Eman found 3 + 2, 4 + 1, 0 + 5', '2 5', '2 3'),
    ('Mo has 2 coins. Ben gives Mo 3 more', '5 3 5', '2 3 5'),
    ('Mo has 2 coins. Ben gives Mo 6 more', '8 6 8', '2 6 8'),
    ('Mo has 3 coins. Ben gives Mo 4 more', '7 4 7', '3 4 7'),
    ('Mo has 2 coins. Ben gives Mo 7 more', '9 7 9', '2 7 9'),
    ('Mo has 3 coins. Ben gives Mo 6 more', '9 6 9', '3 6 9'),
    ('Mo has 2 coins. Ben gives Mo 4 more', '6 4 6', '2 4 6'),
    ('Write the answer. 2 + 1 = 4 − 2 = 3 − 3 = 3 + 2 =', '0 3 2 5', '3 2 0 5'),
    ('Finish the facts. = 2 + 7 = 9 − 2', '7 9', '9 7'),
    ('Finish the facts. = 3 + 6 = 9 − 3', '6 9', '9 6'),
    ('Finish the 4 subtract facts. 9 − 6 = = 9 − 6 9 − 3 = = 9 − 3', '3 6 6 3', '3 3 6 6'),
    # Grade 1 and 2
    ('Complete 80 + ___ = 100', '10', '20'),
    ('The yellow is 50. Find the white', '100', '50'),
    ('Complete. 40 + = 100', '10', '60'),
    ('Show 9 kg 2 ways', '5 2 5 2 1 1 9', '5 2 2 5 2 1 1'),
    ('Amna says the missing number is 20', '3', '14'),
    ('Bilal has 10 cars. Saad has 4 more', '9', '14'),
    ('Work out 47 − 12', '68', '35'),
    ('How many cookies are there? 4 × 10', '20', '40'),
    ('Can you see 5 × 4 and 4 × 5', '5 20', '20 20'),
    ('4 equal groups of 3. Write the addition', '12 3 12', '12 4 12'),
    # Grade 3 to 5
    ('Find 5,203 − 1,189', '4,014 4,014 1,189', '4,014 4,014 5,203'),
    ('Find 6,004 − 729', '5,275 5,275 729', '5,275 5,275 6,004'),
    ('He spends QR 1,209', '2,258 1,149', '1,200 2,258'),
    ('Find 5 × 1 × 3', '5 3 15', '5 5 15'),
    ('13 × 6 = 13 × 3 ×', '2 2 78', '2 39 78'),
    ('4 × 6 = 4 × 3 ×', '2 2 24', '2 12 24'),
    ('7 boxes of 24 eggs', '24 168', '168 168'),
    ('4 children share 96 stickers', '96 24', '24 24'),
    ('A boat takes 8. 60 people ride', '7 4', '7 8'),
    ('Is 7 a factor of 56', '8 56', '7 8'),
    ('Ty has 15 cards. Al has 5', '5 10', '10 10'),
    ('Ty has 15 cards. Al has 5', '1 0', '10 10'),
    ('Find the area of the triangle', '9 6 2 27', '9 6 27 27'),
    ('Find the area of the triangle', '6 4 2 12', '6 4 12 12'),
    ('Find the area of the triangle', '12 5 2 30', '12 5 30 30'),
    ('Is 36 a common multiple of 4 and 9', '9 36', '9 4'),
    ('Circle the greater answer', '15 10', '10 15'),
    ('Is (7, 21) on this graph', '3 7 21', '3 3 21'),
    ('3 − 5 = −1 + 3 =', '2 2', '-2 2'),
    ('Faisal says 2 − 17 = 15 is in the fact family', '15', '2'),
    ('3 sheep and 5 cows. Finish the facts', '8 8', '8 5'),
    ('Write the fact family for 8, 6 and 14', '14 14 6 8', '6 8 6 8'),
    ('Write the fact family for 8, 7 and 15', '15 15 7 8', '7 8 7 8'),
    ('Work out 7 × 9. Use 7 × 10', '70 7 63', '70 70 63'),
    ("Use Jassim's way to work out 15 × 9", '150 15 135', '150 150 135'),
    ('Find 21 × 999', '21,000 21 20,979', '21,000 21,000 20,979'),
    ('Estimate 2,607 × 4', '10 428', '10,400 10,428'),
    # keys whose digits slid one box along ("5 × 4 = 2_", "02 − 6 = 14")
    ('5 bags of 4 oranges. 6 are eaten', '2 02 14', '20 20 14'),
    ('16 boys and 12 girls make teams of 4', '2 82 7', '28 28 7'),
    ('Count the groups. Complete. groups of 4', '5 2 0 20', '5 20 5 20'),
    ('Write the multiplications for the arrays', '1 01 20', '10 10 20'),
    ('Work out 2 × 5 × 7', '1 01 70', '10 10 70'),
    ('Check 84 for 6. Use two rules', '12 84 84 14', 'Yes 12 Yes Yes'),
    ('Explain why 32 × 25 = 8 × 100', '4 4 8', '4 4 800'),
]
# the same problems in the quiz answer lists (items.json: the on-screen paper player) and the keys' teacher notes:
# (words of the question, its boxes as printed in answer_line, the answer as it was, the answer as it is)
ITEMS = [
    ('7 boxes of 24 eggs', '24; 168', '168; 168'),
    ('4 children share 96 stickers', '96; 24', '24; 24'),
    ('A boat takes 8. 60 people ride', '7; 4', '7; 8'),
    ('Is 7 a factor of 56', '8; 56', '7; 8'),
    ('Ty has 15 cards. Al has 5', '1; 0', '10; 10'),
    ('2 sheep and 6 cows. Finish the facts', '1', '8; 6'),
    ('Finish the facts.', '1', '9; 6'),
    ('3 sheep and 5 cows. Finish the facts', '1', '8; 5'),
    ('Write the fact family for 8, 6 and 14', '1', '6; 8; 6; 8'),
    ('Write the fact family for 8, 7 and 15', '1', '7; 8; 7; 8'),
    ('5 bags of 4 oranges. 6 are eaten', '2; 0. 20; 14', '20; 20; 14'),
    ('16 boys and 12 girls make teams of 4', '2; 8. 28; 7', '28; 28; 7'),
    ('Write the multiplications for the arrays', '1; 0. 10; 20', '10; 10; 20'),
    ('Work out 2 × 5 × 7', '1; 0. 10; 70', '10; 10; 70'),
    ('Count the groups. Complete', '5; 2; 0. 5; 20', '5; 20; 5; 20'),
    ('4 equal groups of 3. Write the addition', '1; 2 · 4; 12', '12; 4; 12'),
]

_KD = r'(?:<span class="[jd][^"]*"[^>]*>(?:<span class="kd[^"]*"[^>]*>[^<]*</span>|[^<]*)</span>)*'
BOX = re.compile(rf'<span (?:data-an="[^"]*" )?class="(?:jbox|box(?: [^"]*)?)"[^>]*>(?:{_KD}|<span class="kan">[^<]*</span>)</span>')
SVG = re.compile(r'<svg\b.*?</svg>', re.S)


def val(b):
    m = re.search(r'data-an="([^"]*)"', b)
    if m: return m.group(1)
    return ''.join(re.findall(r'class="k(?:d[^"]*|an)"[^>]*>([^<]*)<', b))


def words(c):
    c = re.sub(r'<div class="answer".*?</div>|<span class="a">.*?</span>', ' ', SVG.sub(' ', c), flags=re.S)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', BOX.sub(' ', c)))).strip()


def swap(b, an, grade):
    """the box b drawn again for the answer an, at its own size and in its own style."""
    import render_html as RH, render_sheet2 as R2
    key = 'class="kd"' in b or 'class="kan"' in b
    if an == 'Yes':                                                    # a word: one plain box
        if 'jbox' in b:
            return ('<span class="sbox" data-an="Yes" style="display:inline-block;width:1.9em;height:1.2em;border:4px solid #111;'
                    'border-radius:8px;vertical-align:middle;margin:0 .12em;background:#fff"></span>')
        h = re.search(r'height:([0-9.]+)mm;width:([0-9.]+)mm', b)
        return f'<span class="box" data-an="Yes" style="width:{h.group(2)}mm;height:{h.group(1)}mm"></span>'
    if 'jbox' in b:
        if an.startswith('-'):                                         # as on the problem's own slide (answer_box_more.wbox)
            return re.sub(r'data-an="[^"]*"', f'data-an="{an}"', b.split('<span class="jd"')[0]) + (
                '<span class="jd" style="width:calc(var(--js) * 1.8)"><span class="kd ans" style="font-size:calc(var(--js) * .62)">'
                f'−{an[1:]}</span></span></span>')
        head = re.sub(r'data-an="[^"]*"', f'data-an="{an}"', re.match(r'<span [^>]*>', b).group(0))
        return head + RH.jbox(an, key).split('>', 1)[1]
    if 'dstrip' in b:
        d = re.search(r'--dsq:([0-9.]+)mm', b); dsq = float(d.group(1)); old = val(b)
        if b.count('class="dc"') == len(re.sub(r'\D', '', an)) and ',' not in old + an or re.sub(r'\d', '0', old) == re.sub(r'\d', '0', an):
            it = iter(re.sub(r'\D', '', an))                           # as many digits: only the digits change
            b = re.sub(r'(<span class="kd">)\d?', lambda m: m.group(1) + next(it), b)
            return re.sub(r'data-an="[^"]*"', f'data-an="{an}"', b)
        if grade: return R2.digit_strip(an, grade, key=key, k=dsq / R2.strip_sq(grade))
        if not an.isdigit(): raise ValueError(f'no grade for {an}')
        cell = '<span class="dc"><span class="kd">%s</span></span>' if key else '<span class="dc"></span>'
        return (f'<span class="box dstrip" data-an="{an}" data-nd="{len(an)}" style="height:{dsq:.2f}mm;width:{dsq * len(an):.2f}mm;'
                f'--dsq:{dsq:.2f}mm">' + ''.join(cell % c if key else cell for c in an) + '</span>')
    b = re.sub(r'data-an="[^"]*"', f'data-an="{an}"', b)                # an older single box
    return re.sub(r'(<span class="kan">)[^<]*', lambda m: m.group(1) + an, b)


def cells(h, slides):
    """[(start, end)] of the problems on a page."""
    at = [m.start() for m in re.finditer(r'<section |<li>|<div class="(?:wcell|acell|ccell|ecell)">|</section>' if slides
                                         else r'<div data-q="|<style>@media screen \{ \.knotes', h)]
    return list(zip(at, at[1:] + [len(h)]))


def fix_page(h, slides, grade):
    import answer_boxes as AB
    if grade is None:
        m = re.search(r'<body class="[^"]*\b(pk|k|g[1-5])\b', h); grade = AB.GRADE_OF.get(m.group(1)) if m else None
    n, done = 0, []
    for a, z in reversed(cells(h, slides)):
        c = h[a:z]
        bs = [m for m in BOX.finditer(SVG.sub(lambda m: ' ' * len(m.group(0)), c)) if val(m.group(0))]
        if not bs: continue
        old, w = ' '.join(val(m.group(0)) for m in bs), words(c)
        new = next((x[2].split() for x in FIXES if x[1] == old and re.sub(r'_+', '', x[0]).replace('  ', ' ') in re.sub(r'\s+', ' ', re.sub(r'_+', '', w))), None)
        if not new: continue
        for m, an in reversed(list(zip(bs, new))):
            if val(m.group(0)) != an: c = c[:m.start()] + swap(m.group(0), an, grade) + c[m.end():]
        h = h[:a] + c + h[z:]; n += 1; done.append((w[:70], old, ' '.join(new)))
    return h, n, done


def fix_notes(h):
    """the key's teacher notes: the answer and the accepted forms of the ITEMS problems."""
    i = h.find('class="knotes"')
    if i < 0: return h
    def row(m):
        r = m.group(0); w = re.sub(r'<[^>]+>', ' ', r)
        for q, old, new in ITEMS:
            if q in w:
                i = r.find('<td class="ans">')                          # the answer and the accepted forms, never the question's number
                k = [m.end() for m in re.finditer('</td>', r[i:])][1] + i
                forms = {new, new.replace(';', ',')}
                r = r[:i] + re.sub(r'(<td[^>]*>)([^<]*)(</td>)', lambda c: c.group(1) + (
                    new if c.group(2) == old or {x.strip() for x in c.group(2).split(' · ')} <= {old, old.replace(';', ',')} | forms else c.group(2)) + c.group(3), r[i:k]) + r[k:]
        return r
    return h[:i] + re.sub(r'<tr\b.*?</tr>', row, h[i:], flags=re.S)


def fix_items(s):
    d = json.loads(s); n = [0]
    def walk(o):
        if isinstance(o, dict):
            for q, old, new in ITEMS:
                if q in str(o.get('prompt') or '') and o.get('answer') == old:
                    o['answer'] = new; n[0] += 1
                    if 'accept' in o: o['accept'] = [new, new.replace(';', ',')]
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d)
    return d, n[0]


# ---------- the check ----------
_A = r'(?:\d[\d,]*(?:\.\d+)?)'
_T = rf'(?:\[{_A}\]|{_A})'
_S = rf'{_T}(?:\s*[+\-−×÷]\s*{_T})*'
_EQ = re.compile(rf'(?<![\d/.,\[+\-−×÷*(²)])(?<![+\-−×÷(] )({_S}(?:\s*=\s*{_S})+)'       # also "4 × 6 = 4 × 3 × 2 = 12 × 2"
                 r'(?!\s*[+\-−×÷/²³%(\[]|\s*r\b|[\d.,]*\d|\s*\?)')


def value(x):
    x = re.sub(r'[\[\],]', '', x).replace('×', '*').replace('÷', '/').replace('−', '-')
    return eval(re.sub(r'\d+(?:\.\d+)?', lambda m: f'Fraction("{m.group(0)}")', x), {'Fraction': Fraction, '__builtins__': {}})


def false_sums(line):
    """the number sentences of a line (its boxes as "[7]") that are false; only whole sentences of plain numbers."""
    out = []
    for m in _EQ.finditer(line):
        if '[' not in m.group(0) or not re.search(r'[+\-−×÷]', m.group(0)): continue
        if re.search(r'(?:[A-Za-z?]|\]|[+\-−×÷])\s*$', line[:m.start()]) and not re.search(r'\b(?:Yes|No|True|False|Check|or)\W*$', line[:m.start()]): continue
        if re.search(r'\d\s*$', line[:m.start()]): continue              # one digit of a number ("2[3] × 3 = 69")
        if re.match(r'\s*(?:tens?|ones?|hundreds?|thousands?|tenths?|hundredths?|thousandths?|halves|thirds?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|dh)\b', line[m.end():]): continue
        try:
            q = re.fullmatch(r'(\d+) ÷ (\d+) = \[(\d+)\]', m.group(0).replace(',', ''))
            if q and int(q[1]) % int(q[2]) and int(q[1]) // int(q[2]) == int(q[3]): continue   # the quotient of a problem with a remainder
            if len({value(x) for x in m.group(1).split('=')}) > 1: out.append(m.group(0))
        except ZeroDivisionError: out.append(m.group(0))
    return out


def page_lines(h):
    # (a stacked fraction is not a plain number: a letter takes its place, so its sentence is left out)
    h = re.sub(r'<style.*?</style>|<script.*?</script>', '\n', SVG.sub(' ', h), flags=re.S)
    h = re.sub(r'<b class="badge[^"]*">.*?</b>|<span class="(?:num|st|ccss[^"]*)">.*?</span>|<div class="answer".*?</div>|<span class="a">.*?</span>', '\n', h, flags=re.S)
    h = BOX.sub(lambda m: f'[{val(m.group(0))}]' if val(m.group(0)) else ' ? ', h)
    h = re.sub(r'<span class="sfrac.*?<span class="fd">.*?</span>\s*</span>', ' x ', h, flags=re.S)
    h = re.sub(r'</?p\b[^>]*>|<br[^>]*>|</?div[^>]*>|</?li[^>]*>|</?section[^>]*>|<span class="(?:yw|q|u[^"]*|prompt|spick)"[^>]*>|&nbsp; |(?:&nbsp;){2,}', '\n', h)
    t = H.unescape(re.sub(r'<[^>]+>', '', h)).replace('\xa0', ' ')
    t = re.sub(r'\s*\n\s*(?=[+\-−×÷] (?:\[|\d))', ' ', t)                              # a long sentence goes on, on the next line
    return re.sub(r'([=\[][^\n]*?)\s*\n\s*(?== [^\n]*\[)', r'\1 ', t).split('\n')


def pages():
    fs = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', 'lessons'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    fs = [f for f in dict.fromkeys(fs) if os.path.isfile(os.path.join(ROOT, f))]      # a page just printed counts, a page just taken away does not
    return [f for f in fs if (f.endswith('.html') or f.endswith('/items.json')) and '/_' not in f]


def check():
    bad = []
    for f in pages():
        if not f.endswith('.html'): continue
        h = open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read()
        if 'data-an' not in h and 'class="kd' not in h and 'class="kan' not in h: continue
        for ln in page_lines(h): bad += [(f, s, ln.strip()[:100]) for s in false_sums(ln)]
    return bad


def main(pdf=False, only=''):
    """only: one folder, as lessons/tests/quiz-g1-standard/."""
    import answer_boxes as AB
    changed = []
    for f in pages():
        if not f.startswith(only): continue
        p = os.path.join(ROOT, f); s = open(p, encoding='utf-8', newline='').read()
        if f.endswith('.json'):
            d, n = fix_items(s)
            if n:
                m = re.match(r'\{\n( +)', s)
                t = json.dumps(d, ensure_ascii=False, indent=len(m.group(1)) if m else None, separators=None if m else (',', ':'))
                open(p, 'w', encoding='utf-8', newline='').write(t + ('\n' if s.endswith('\n') else '')); print(f, n)
            continue
        slides = f.endswith('index.html') and '<section' in s
        t, n, done = fix_page(s, slides, None)
        if '-key.html' in f: t = fix_notes(t)
        if t == s: continue
        open(p, 'w', encoding='utf-8', newline='').write(t); changed.append(f)
        for d in done: print(f, '|', *d, sep='  ')
        if not done: print(f, '| teacher notes')
    if pdf: reprint(changed)
    return changed


def reprint(files):
    """the PDFs of the changed pages: the answer pages as answer_boxes.py --pdf prints them, and a key's teacher notes again."""
    import answer_boxes as AB, render_test as RT
    from pypdf import PdfReader, PdfWriter
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    for f in files:
        p = os.path.join(ROOT, f); pdf = p[:-5] + '.pdf'
        if f.endswith('index.html') or not os.path.exists(pdf): continue
        old, new = AB.reprint(p, fc)
        h = open(p, encoding='utf-8').read(); i = h.find(AB.NOTES_AT)
        if i >= 0:
            m = re.search(r'<div class="knotes">(.*)</div>\s*(?:<script[^>]*></script>\s*)*</body>', h[i:], re.S)
            n = len(PdfReader(p.replace('-key.html', '.pdf')).pages); tmp = pdf + '.n.tmp'
            RT.render_notes(m.group(1), tmp, fc)
            k = len(PdfReader(tmp).pages)                             # longer or shorter teacher notes may take a page more or less
            if k != new - n: print(f, 'teacher notes pages', new - n, '->', k); old = new = n + k
            w = PdfWriter(); w.append(pdf, pages=(0, n)); w.append(tmp); w.write(pdf + '.tmp'); os.replace(pdf + '.tmp', pdf); os.remove(tmp)
        print(f, old, new, 'OK' if old == new else 'PAGE COUNT CHANGED', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--check']:
        bad = check()
        for b in bad: print(*b, sep=' | ')
        print(len(bad), 'false number sentence(s)'); sys.exit(1 if bad else 0)
    ch = main('--pdf' in sys.argv)
