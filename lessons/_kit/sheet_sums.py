"""Keep a sum on one line on the printed pages ("Work out 62 −" / "29" split over 2 lines is hard to read).
Text only: the spaces around + − × ÷ and inside "<, > or =" become fixed spaces, outside pictures and answer boxes.
    python3 lessons/_kit/sheet_sums.py [--check] lessons/<slug>/sheet.html ...   then reprint_text.py --remap on them
"""
import re, sys
NB = '\u00a0'
NUM = r'(?:\d[\d,.]*|_{2,}|□)'
SKIP = re.compile(r'(<svg.*?</svg>|<style.*?</style>|<script.*?</script>|<head.*?</head>|<[^>]+>)', re.S)


def text(t):
    t = re.sub(r'(&lt;|<), (&gt;|>) or =', lambda m: f'{m[1]},{NB}{m[2]}{NB}or{NB}=', t)
    t = re.sub(r'(&lt;|<) or (&gt;|>)', lambda m: f'{m[1]}{NB}or{NB}{m[2]}', t)

    def chain(m):
        s = m[0]
        if len(re.findall(r'[+−×÷]', s)) == 1: return s.replace(' ', NB)
        return re.sub(r'([+−×÷]) ', r'\1' + NB, s)
    t = re.sub(rf'{NUM}(?: [+−×÷] {NUM})+', chain, t)
    t = re.sub(r'(?<=[ \w]) ([+−×÷]) (?=QR|\d|_)', lambda m: f' {m[1]}{NB}', t)
    return re.sub(r'(double|so|one) ([×÷]) (?=\d|fact)', rf'\1 \2{NB}', t)


def fix(h):
    if '<body' not in h: return h
    i = h.index('<body'); parts = SKIP.split(h[i:])
    return h[:i] + ''.join(p if k % 2 else text(p) for k, p in enumerate(parts))


if __name__ == '__main__':
    check = '--check' in sys.argv; n = 0
    for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
        a = open(f, encoding='utf-8').read(); b = fix(a)
        if a != b:
            n += 1
            if not check: open(f, 'w', encoding='utf-8').write(b)
    print(n, 'files', 'to change' if check else 'changed')
