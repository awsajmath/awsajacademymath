"""Single (not joined) boxes left on lesson slides where the answer is a number with 2 or more digits.
Warm-up and Check cells: the answer is the cell's value on the answers slide ("= 369"); other slides: the slide's own
"Answer:" when the slide has exactly one box.    python3 lessons/_kit/scan_slide_boxes.py g2- [g1- ...]"""
import glob, html, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
NUM = re.compile(r'\d{2,}|\d{1,3}(?:,\d{3})+|\d+[.:]\d+')
def clean(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
tot = 0
for pre in sys.argv[1:]:
    n = 0
    for f in sorted(glob.glob(os.path.join(R, pre + '*', 'index.html'))):
        sl = f.split(os.sep)[-2]; s = open(f, encoding='utf-8').read()
        secs = re.findall(r'<section data-sec="([^"]*)">(.*?)</section>', s, re.S)
        for i, (sec, b) in enumerate(secs):
            if 'class="sbox"' not in b: continue
            bar = clean((re.search(r'class="bar"[^>]*><span>(.*?)</span>', b) or [0, ''])[1])
            if sec in ('Warm-up', 'Check') and 'answers' not in bar and i + 1 < len(secs):
                cells = re.split(r'<div class="[wc]cell', b)[1:]
                vals = re.findall(r'class="aval">=?\s*(.*?)</div>', secs[i + 1][1], re.S)
                for k, c in enumerate(cells):
                    if 'class="sbox"' in c and k < len(vals) and c.count('class="sbox"') == 1:
                        v = clean(vals[k])
                        if re.fullmatch(r'[\d,.:]+', v) and NUM.fullmatch(v):
                            n += 1; print(f'{sl} slide {i + 1} {sec} cell {k + 1}: {v}')
            elif b.count('class="sbox"') == 1:
                a = re.search(r'class="answer"[^>]*>(?:\s*Answer:)?(.*?)</div>', b, re.S)
                v = clean(a.group(1)) if a else ''
                if re.fullmatch(r'[\d,.:]+', v) and NUM.fullmatch(v):
                    n += 1; print(f'{sl} slide {i + 1} {sec}: {v}')
    print(pre, n, 'single boxes with a 2+ digit answer'); tot += n
